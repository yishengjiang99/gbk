// Song-metrics feedback for AI artists: one flat metric vector per song (named after the fields
// scripts/artist-gate.mjs reports), a rejection penalty that down-scores drafts close to songs the owner
// rated 1 star, and a recalibration of per-artist gate targets from owner ratings (1 star vs higher).
// Plain ESM with no dependencies so the gate (node .mjs), the server (TS) and tests can all import it.
// Contract of the summary it reads: docs/social-api.md "Artist feedback".

/** Every metric the feedback loop knows. Names match the gate report's check values. */
export const METRIC_KEYS = [
  "pctNoteTimeAtOrAboveC5", "medianPitch", "motif3Recurrence", "literalShare", "variedShare", "unrelatedShare",
  "densityContrast", "activeTrackRange", "velocityContrast", "lufs", "truePeakDb", "lowBandShare", "centroidHz",
  "durationSec", "emptyTracks", "gateScore", "bpm", "introSec", "hookSec", "fullTextureSec",
];

/** One "unit" of difference per metric, used to normalize distances between songs. */
export const METRIC_SCALES = {
  pctNoteTimeAtOrAboveC5: 8, motif3Recurrence: 0.15, literalShare: 0.2, variedShare: 0.2, unrelatedShare: 0.2,
  densityContrast: 0.25, activeTrackRange: 1.5, lufs: 1.5, truePeakDb: 1.5, lowBandShare: 0.08, centroidHz: 250, durationSec: 30, bpm: 15, introSec: 4,
};

const num = (v) => (typeof v === "number" && Number.isFinite(v) ? v : undefined);
const round = (x, d = 3) => Math.round(x * 10 ** d) / 10 ** d;

/** Keep only known numeric metrics (drops anything else a client sent). */
export function cleanMetrics(m) {
  const out = {};
  if (!m || typeof m !== "object") return out;
  for (const k of METRIC_KEYS) { const v = num(m[k]); if (v !== undefined) out[k] = v; }
  return out;
}

/** Flatten a gate report ({ checks: [{ id, value }], score }) into the metric vector. Unknown shapes give {}. */
export function flattenGateReport(report) {
  if (!report || typeof report !== "object" || !Array.isArray(report.checks)) return {};
  const v = (id) => { const c = report.checks.find((x) => x && x.id === id); return c && c.value && typeof c.value === "object" ? c.value : {}; };
  const reg = v("register"), mo = v("motif"), tr = v("thematicReturn"), tx = v("texture"), ln = v("length"), intro = v("intro");
  const empty = report.checks.find((x) => x && x.id === "emptyTracks");
  return cleanMetrics({
    pctNoteTimeAtOrAboveC5: reg.pctNoteTimeAtOrAboveC5, medianPitch: reg.medianPitch,
    motif3Recurrence: mo.motif3Recurrence ?? tr.motif3Recurrence, literalShare: mo.literalShare, variedShare: mo.variedShare, unrelatedShare: mo.unrelatedShare ?? tr.unrelatedShare,
    densityContrast: tx.densityContrast, activeTrackRange: tx.activeTrackRange, velocityContrast: tx.velocityContrast,
    lufs: v("loudness").lufs, truePeakDb: v("truePeak").truePeakDb, lowBandShare: v("lowBand").lowBandShare, centroidHz: v("brightness").centroidHz,
    durationSec: ln.durationSec, emptyTracks: empty && Array.isArray(empty.value) ? empty.value.length : undefined, gateScore: report.score,
    bpm: intro.bpm, introSec: intro.introSec, fullTextureSec: intro.fullTextureSec, hookSec: intro.leadEntrySec,
  });
}

const C5 = 72;
const tempoMap = (tempos) => (Array.isArray(tempos) ? tempos : []).filter((t) => t && Number.isFinite(t.tick) && Number(t.microPerQuarter) > 0).sort((a, b) => a.tick - b.tick);
/** Seconds at a tick through the tempo map (default 120 bpm). */
export function tickToSec(tick, ppq, tempos) {
  let sec = 0, at = 0, mpq = 500000;
  for (const t of tempoMap(tempos)) { if (t.tick >= tick) break; sec += ((t.tick - at) / ppq) * (mpq / 1e6); at = t.tick; mpq = Number(t.microPerQuarter); }
  return sec + ((tick - at) / ppq) * (mpq / 1e6);
}

/**
 * Intro length of a song model { ppq, tempos, timeSig, tracks: [{ notes: [{ tick, duration }] }] }:
 * fullTextureSec = start of the first bar where at least 60% of the busiest bar's tracks sound,
 * leadEntrySec = first note of the lead track (pass leadIndex), introSec = the earlier of the two.
 */
export function introStats(song, leadIndex = -1) {
  const ppq = Number(song?.ppq) || 480, ts = song?.timeSig || { numerator: 4, denominator: 4 };
  const bar = Math.max(1, Math.round(((ppq * 4) / (ts.denominator || 4)) * (ts.numerator || 4)));
  const tracks = (song?.tracks || []).filter((t) => t && Array.isArray(t.notes) && t.notes.length);
  if (!tracks.length) return {};
  const perBar = new Map();
  tracks.forEach((t, i) => { for (const n of t.notes) { const a = Math.floor(n.tick / bar), b = Math.floor((n.tick + Math.max(1, n.duration || 1) - 1) / bar); for (let k = a; k <= Math.min(b, a + 64); k++) (perBar.get(k) ?? perBar.set(k, new Set()).get(k)).add(i); } });
  const max = Math.max(...[...perBar.values()].map((s) => s.size));
  const need = Math.max(1, Math.ceil(max * 0.6));
  const first = Math.min(...[...perBar.entries()].filter(([, s]) => s.size >= need).map(([k]) => k));
  const fullTextureSec = Math.round(tickToSec(first * bar, ppq, song.tempos) * 10) / 10;
  const lead = song.tracks?.[leadIndex];
  const leadEntrySec = lead && lead.notes?.length ? Math.round(tickToSec(Math.min(...lead.notes.map((n) => n.tick)), ppq, song.tempos) * 10) / 10 : undefined;
  const t0 = tempoMap(song.tempos)[0];
  return { fullTextureSec, leadEntrySec, introSec: leadEntrySec === undefined ? fullTextureSec : Math.min(fullTextureSec, leadEntrySec), bpm: Math.round((60e6 / (t0 ? Number(t0.microPerQuarter) : 500000)) * 10) / 10 };
}

/** What the server can measure from a gbk project JSON alone (register, length, empty tracks, tempo, intro). Same rules as the gate. */
export function projectMetrics(project) {
  if (!project || !Array.isArray(project.tracks) || !Array.isArray(project.notes)) return {};
  const ppq = Number(project.ppq) || 480;
  const drumTrack = new Set(project.tracks.filter((t) => t && (t.channel === 9 || /drum|perc|kit/i.test(String(t.name ?? "")))).map((t) => t.id));
  const byTrack = new Map(project.tracks.map((t) => [t.id, []]));
  let tot = 0, high = 0, endTick = 0;
  for (const n of project.notes) {
    if (!n || typeof n.pitch !== "number" || typeof n.tick !== "number") continue;
    const d = Math.max(1, Number(n.duration) || 1);
    (byTrack.get(n.trackId) ?? byTrack.set(n.trackId, []).get(n.trackId)).push({ tick: n.tick, duration: d });
    endTick = Math.max(endTick, n.tick + d);
    if (drumTrack.has(n.trackId) || n.channel === 9) continue;
    tot += d; if (n.pitch >= C5) high += d;
  }
  const ts = (Array.isArray(project.timeSigs) && project.timeSigs[0]) || { numerator: 4, denominator: 4 };
  const intro = introStats({ ppq, tempos: project.tempos, timeSig: ts, tracks: [...byTrack.values()].map((notes) => ({ notes })) });
  return cleanMetrics({
    pctNoteTimeAtOrAboveC5: tot ? Math.round((1000 * high) / tot) / 10 : undefined,
    durationSec: endTick ? Math.round(tickToSec(endTick, ppq, project.tempos) * 10) / 10 : undefined,
    emptyTracks: [...byTrack.values()].filter((n) => n.length === 0).length,
    bpm: intro.bpm, fullTextureSec: intro.fullTextureSec, introSec: intro.fullTextureSec,
  });
}

/** Non-numeric song facts the feedback summary shows next to the metrics. */
export function projectInfo(project) {
  const key = project?.meta?.key;
  return { key: typeof key === "string" && key.length <= 24 ? key : null };
}

/** Normalized RMS distance over the metrics both songs have. null when fewer than minShared overlap. */
export function metricDistance(a, b, minShared = 3) {
  let s = 0, n = 0;
  for (const [k, scale] of Object.entries(METRIC_SCALES)) {
    const x = num(a?.[k]), y = num(b?.[k]);
    if (x === undefined || y === undefined) continue;
    s += ((x - y) / scale) ** 2; n++;
  }
  return n >= minShared ? { distance: round(Math.sqrt(s / n)), shared: n } : null;
}

const itemsOf = (feedback) => (Array.isArray(feedback) ? feedback : feedback?.rejected?.items ?? []);

/**
 * How close a draft sits to the artist's rejected songs. similarity = 1 - distance/radius (0 when far);
 * penalty = maxPenalty * similarity of the nearest rejected song, in gate score points (0-100 scale).
 * @param {object} draft flat metrics or a gate report
 * @param {object|object[]} feedback the GET /api/artists/:handle/rejected body, or its rejected.items
 */
export function rejectionPenalty(draft, feedback, { radius = 1, maxPenalty = 20, minShared = 3 } = {}) {
  const m = Array.isArray(draft?.checks) ? flattenGateReport(draft) : cleanMetrics(draft);
  let best = null;
  for (const it of itemsOf(feedback)) {
    const d = metricDistance(m, it?.metrics, minShared);
    if (d && (!best || d.distance < best.distance)) best = { slug: it.slug ?? null, title: it.title ?? null, ...d };
  }
  const similarity = best ? round(Math.max(0, 1 - best.distance / radius)) : 0;
  return { penalty: round(maxPenalty * similarity, 1), similarity, nearest: best };
}

/** The gate report with its score lowered by the rejection penalty (hard fails untouched). Logs what it did in report.feedback. */
export function adjustGateScore(report, feedback, opts) {
  const p = rejectionPenalty(report, feedback, opts);
  const base = Number(report?.score) || 0;
  return { ...report, score: round(Math.max(0, base - p.penalty), 1), feedback: { baseScore: base, ...p } };
}

/** Targets that recalibration may move: target path, the metric it bounds, and its direction. */
export const RECAL_RULES = [
  { path: ["registerPctAtOrAboveC5Max"], metric: "pctNoteTimeAtOrAboveC5", kind: "max", digits: 1 },
  { path: ["centroidHzMax"], metric: "centroidHz", kind: "max", digits: 0 },
  { path: ["lowBandShareMin"], metric: "lowBandShare", kind: "min", digits: 3 },
  { path: ["lengthMinSec"], metric: "durationSec", kind: "min", digits: 0 },
  { path: ["texture", "densityContrastMin"], metric: "densityContrast", kind: "min", digits: 2 },
  { path: ["motif", "motif3RecurrenceMin"], metric: "motif3Recurrence", kind: "min", digits: 2 },
  { path: ["motif", "literalShareMax"], metric: "literalShare", kind: "max", digits: 2 },
  { path: ["introMaxSec"], metric: "introSec", kind: "max", digits: 1 },
];

const isObj = (v) => v && typeof v === "object" && !Array.isArray(v);
const merge = (a, b) => { const o = { ...a }; for (const [k, v] of Object.entries(b || {})) o[k] = isObj(v) && isObj(a?.[k]) ? merge(a[k], v) : v; return o; };
const get = (o, p) => p.reduce((x, k) => (x == null ? undefined : x[k]), o);
const mean = (xs) => xs.reduce((s, x) => s + x, 0) / xs.length;

/**
 * Tighten one artist's gate targets from owner ratings. Bad = stars <= badMaxStars (1), good = stars >= goodMinStars (2).
 * A target moves only when the bad songs sit on the wrong side of the good ones; it moves to the midpoint of the two
 * means, by at most maxStep (25%) of its value per run, and never loosens. Needs minSamples of each.
 * Returns the changes and a new config (the input is not modified); write it back to artists/gate-targets.json.
 */
export function recalibrateTargets(config, artist, rated, { minSamples = 2, maxStep = 0.25, badMaxStars = 1, goodMinStars = 2 } = {}) {
  const a = config?.artists?.[artist] ?? {};
  const current = merge(merge(config?.defaults ?? {}, config?.genres?.[a.genre] ?? {}), a);
  const rows = (Array.isArray(rated) ? rated : rated?.rated?.items ?? []).filter((r) => r && Number.isInteger(r.stars));
  const bad = rows.filter((r) => r.stars <= badMaxStars), good = rows.filter((r) => r.stars >= goodMinStars);
  const changes = [], skipped = [];
  const next = structuredClone(config ?? {}); next.artists ??= {}; next.artists[artist] ??= {};
  for (const rule of RECAL_RULES) {
    const cur = num(get(current, rule.path));
    const bv = bad.map((r) => num(r.metrics?.[rule.metric])).filter((x) => x !== undefined);
    const gv = good.map((r) => num(r.metrics?.[rule.metric])).filter((x) => x !== undefined);
    if (cur === undefined) { skipped.push({ path: rule.path.join("."), why: "no current target" }); continue; }
    if (bv.length < minSamples || gv.length < minSamples) { skipped.push({ path: rule.path.join("."), why: "need " + minSamples + "+ bad and good songs with " + rule.metric, nBad: bv.length, nGood: gv.length }); continue; }
    const mb = mean(bv), mg = mean(gv), mid = (mb + mg) / 2;
    const wrongSide = rule.kind === "max" ? mb > mg && mid < cur : mb < mg && mid > cur;
    if (!wrongSide) { skipped.push({ path: rule.path.join("."), why: "bad songs are not on the wrong side of this target", badMean: round(mb), goodMean: round(mg) }); continue; }
    const step = Math.abs(cur) * maxStep;
    const raw = rule.kind === "max" ? Math.max(mid, cur - step) : Math.min(mid, cur + step);
    const to = round(raw, rule.digits);
    if (to === cur) continue;
    let o = next.artists[artist];
    for (const k of rule.path.slice(0, -1)) { o[k] = isObj(o[k]) ? { ...o[k] } : {}; o = o[k]; }
    o[rule.path[rule.path.length - 1]] = to;
    changes.push({ path: rule.path.join("."), metric: rule.metric, from: cur, to, badMean: round(mb), goodMean: round(mg), nBad: bv.length, nGood: gv.length });
  }
  return { artist, changes, skipped, config: next };
}

// ---------------------------------------------------------------------------------------------------------------
// Usage feedback (docs/social-api.md "Usage feedback"): per-song score from listening, ratings and owner stars.

/** Scoring constants. Changing them changes every score; the formula is documented in docs/social-api.md. */
export const USAGE = {
  /** pseudo-observations pulling a song toward its artist's mean */ kSong: 10,
  /** pseudo-observations pulling an artist toward the global mean */ kArtist: 30,
  /** one listener rating counts as this many impressions */ ratingWeight: 3,
  /** owner stars (2-5) share of the final score */ ownerWeight: 0.7,
  /** evidence (impressions + weighted ratings) a song needs for top/bottom, unless the owner rated it */ minSamples: 8,
  /** fallback global mean when there is no data at all */ globalPrior: 0.3,
};

/**
 * Value of one feed impression in [0, 1]: under 2 s = 0 (skip), under 10 s = 0.2, else 0.4 + 0.6 * listen-through;
 * completed, replayed, liked or shared = 1. Action-only rows (no dwell) count only for like/share.
 */
export function impressionValue(i) {
  const acts = Array.isArray(i.actions) ? i.actions : [];
  if (acts.includes("like") || acts.includes("share")) return 1;
  if (!(i.dwell_ms > 0)) return null;
  if (i.completed || i.replay) return 1;
  if (i.dwell_ms < 2000) return 0;
  if (i.dwell_ms < 10000) return 0.2;
  return Math.min(1, 0.4 + 0.6 * Math.min(1, Math.max(0, Number(i.listen_ratio) || 0)));
}

/**
 * Score every song. Input: songs [{ id, artist, values: number[] (impressionValue), ratings: number[] (listener stars),
 * ownerStars: number|null, rejected: boolean }]. Smoothing: song mean -> artist mean (kSong) -> global mean (kArtist).
 * Owner stars 2-5 take ownerWeight of the score; an owner 1 star or a rejection is score 0. Scores are 0-100.
 */
export function scoreSongs(songs, opts = {}) {
  const o = { ...USAGE, ...opts };
  const obs = (s) => [...s.values, ...s.ratings.flatMap((r) => Array(o.ratingWeight).fill((r - 1) / 4))];
  const all = songs.flatMap(obs);
  const global = all.length ? all.reduce((a, b) => a + b, 0) / all.length : o.globalPrior;
  const byArtist = new Map();
  for (const s of songs) { const a = byArtist.get(s.artist) ?? { sum: 0, n: 0 }; for (const v of obs(s)) { a.sum += v; a.n++; } byArtist.set(s.artist, a); }
  const artistPrior = new Map([...byArtist].map(([k, a]) => [k, (a.sum + o.kArtist * global) / (a.n + o.kArtist)]));
  return songs.map((s) => {
    const x = obs(s), prior = artistPrior.get(s.artist) ?? global;
    const usage = (x.reduce((a, b) => a + b, 0) + o.kSong * prior) / (x.length + o.kSong);
    const evidence = s.values.length + o.ratingWeight * s.ratings.length;
    const owner = Number.isInteger(s.ownerStars) ? s.ownerStars : null;
    const rejected = !!s.rejected || owner === 1;
    const final = rejected ? 0 : owner ? o.ownerWeight * ((owner - 1) / 4) + (1 - o.ownerWeight) * usage : usage;
    return { id: s.id, score: round(100 * final, 1), usage_score: round(100 * usage, 1), prior: round(100 * prior, 1), evidence, owner_stars: owner, rejected, eligible: rejected || owner !== null || evidence >= o.minSamples };
  });
}

/** Top and bottom songs of one artist from scored rows (eligible only, no overlap, rejected listed separately). */
export function topBottom(scored, n = 5) {
  const ok = scored.filter((s) => s.eligible && !s.rejected).sort((a, b) => b.score - a.score || a.id.localeCompare(b.id));
  const top = ok.slice(0, Math.min(n, Math.ceil(ok.length / 2)));
  const bottom = ok.slice(top.length).reverse().slice(0, n);
  return { top, bottom, rejected: scored.filter((s) => s.rejected), insufficient: scored.filter((s) => !s.eligible).length };
}

const nearest = (m, items, minShared) => {
  let best = null;
  for (const it of items || []) { const d = metricDistance(m, it?.metrics, minShared); if (d && (!best || d.distance < best.distance)) best = { slug: it.slug ?? null, ...d }; }
  return best;
};

/**
 * Draft-picker term from usage feedback (GET /api/artists/:handle/feedback): + up to good points for closeness to the
 * artist's top songs, - up to bad points for closeness to its bottom songs, - up to rejected points for its 1-star
 * rejects. Bounded to [-rejected - bad, +good]; deterministic (no randomness, ties by order).
 */
export function usageTerm(draft, feedback, { radius = 1, good = 8, bad = 8, rejected = 20, minShared = 3 } = {}) {
  const m = Array.isArray(draft?.checks) ? flattenGateReport(draft) : cleanMetrics(draft);
  const sim = (x) => (x ? round(Math.max(0, 1 - x.distance / radius)) : 0);
  const rej = feedback?.rejected; const rejItems = Array.isArray(rej) ? rej : rej?.items ?? [];
  const ng = nearest(m, feedback?.top, minShared), nb = nearest(m, feedback?.bottom, minShared), nr = nearest(m, rejItems, minShared);
  const term = round(good * sim(ng) - bad * sim(nb) - rejected * sim(nr), 1);
  return { term, nearestTop: ng, nearestBottom: nb, nearestRejected: nr };
}

/** Gate report adjusted by usage feedback; report.feedback logs base score, the term and the nearest songs. */
export function adjustForFeedback(report, feedback, opts) {
  const u = usageTerm(report, feedback, opts);
  const base = Number(report?.score) || 0;
  return { ...report, score: round(Math.min(100, Math.max(0, base + u.term)), 1), feedback: { baseScore: base, ...u } };
}

/**
 * Weekly per-artist target recompute from a usage feedback summary. good = top songs, bad = bottom + rejected.
 * Tightens a target when the bad songs sit on its wrong side (to the midpoint, at most maxStep per run). Loosens it
 * when the good songs themselves break it and the bad ones don't, toward the good mean, at most maxStep, and never past
 * config.defaults. Every change has a reason. Returns { changes, skipped, config } (the input is not modified).
 */
export function recomputeTargets(config, artist, feedback, { minSamples = 2, maxStep = 0.25 } = {}) {
  const a = config?.artists?.[artist] ?? {};
  const current = merge(merge(config?.defaults ?? {}, config?.genres?.[a.genre] ?? {}), a);
  const rej = feedback?.rejected; const rejItems = Array.isArray(rej) ? rej : rej?.items ?? [];
  const good = feedback?.top ?? [], bad = [...(feedback?.bottom ?? []), ...rejItems];
  const changes = [], skipped = [];
  const next = structuredClone(config ?? {}); next.artists ??= {}; next.artists[artist] ??= {};
  for (const rule of RECAL_RULES) {
    const path = rule.path.join(".");
    const cur = num(get(current, rule.path)), def = num(get(config?.defaults ?? {}, rule.path));
    const gv = good.map((r) => num(r.metrics?.[rule.metric])).filter((x) => x !== undefined);
    const bv = bad.map((r) => num(r.metrics?.[rule.metric])).filter((x) => x !== undefined);
    if (cur === undefined) { skipped.push({ path, why: "no current target" }); continue; }
    if (gv.length < minSamples) { skipped.push({ path, why: "need " + minSamples + "+ top songs with " + rule.metric, nGood: gv.length, nBad: bv.length }); continue; }
    const mg = mean(gv), mb = bv.length >= minSamples ? mean(bv) : undefined;
    const step = Math.abs(cur) * maxStep;
    const breaks = (v) => (rule.kind === "max" ? v > cur : v < cur);
    let to, reason;
    if (mb !== undefined && (rule.kind === "max" ? mb > mg : mb < mg)) {
      const mid = (mb + mg) / 2;
      if (rule.kind === "max" ? mid < cur : mid > cur) { to = rule.kind === "max" ? Math.max(mid, cur - step) : Math.min(mid, cur + step); reason = "poor/rejected songs average " + round(mb) + " vs top songs " + round(mg) + ": tighten toward the midpoint"; }
    }
    if (to === undefined && breaks(mg) && (mb === undefined || !breaks(mb) || (rule.kind === "max" ? mb <= mg : mb >= mg))) {
      let raw = rule.kind === "max" ? Math.min(mg, cur + step) : Math.max(mg, cur - step);
      if (def !== undefined) raw = rule.kind === "max" ? Math.min(raw, Math.max(def, cur)) : Math.max(raw, Math.min(def, cur));
      to = raw; reason = "top songs average " + round(mg) + ", past the target, and poor songs don't: loosen (never past the default " + def + ")";
    }
    if (to === undefined) { skipped.push({ path, why: "no clear difference between top and poor songs", goodMean: round(mg), badMean: mb === undefined ? null : round(mb) }); continue; }
    to = round(to, rule.digits);
    if (to === cur) { skipped.push({ path, why: "already at the bound", goodMean: round(mg) }); continue; }
    let o = next.artists[artist];
    for (const k of rule.path.slice(0, -1)) { o[k] = isObj(o[k]) ? { ...o[k] } : {}; o = o[k]; }
    o[rule.path[rule.path.length - 1]] = to;
    changes.push({ path, metric: rule.metric, from: cur, to, reason, goodMean: round(mg), badMean: mb === undefined ? null : round(mb), nGood: gv.length, nBad: bv.length });
  }
  return { artist, changes, skipped, config: next };
}
