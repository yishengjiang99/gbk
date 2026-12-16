// Song-metrics feedback for AI artists: one flat metric vector per song (named after the fields
// scripts/artist-gate.mjs reports), a rejection penalty that down-scores drafts close to songs the owner
// rated 1 star, and a recalibration of per-artist gate targets from owner ratings (1 star vs higher).
// Plain ESM with no dependencies so the gate (node .mjs), the server (TS) and tests can all import it.
// Contract of the summary it reads: docs/social-api.md "Artist feedback".

/** Every metric the feedback loop knows. Names match the gate report's check values. */
export const METRIC_KEYS = [
  "pctNoteTimeAtOrAboveC5", "medianPitch", "motif3Recurrence", "literalShare", "variedShare", "unrelatedShare",
  "densityContrast", "activeTrackRange", "velocityContrast", "lufs", "truePeakDb", "lowBandShare", "centroidHz",
  "durationSec", "emptyTracks", "gateScore",
];

/** One "unit" of difference per metric, used to normalize distances between songs. */
export const METRIC_SCALES = {
  pctNoteTimeAtOrAboveC5: 8, motif3Recurrence: 0.15, literalShare: 0.2, variedShare: 0.2, unrelatedShare: 0.2,
  densityContrast: 0.25, activeTrackRange: 1.5, lufs: 1.5, truePeakDb: 1.5, lowBandShare: 0.08, centroidHz: 250, durationSec: 30,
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
  const reg = v("register"), mo = v("motif"), tr = v("thematicReturn"), tx = v("texture"), ln = v("length");
  const empty = report.checks.find((x) => x && x.id === "emptyTracks");
  return cleanMetrics({
    pctNoteTimeAtOrAboveC5: reg.pctNoteTimeAtOrAboveC5, medianPitch: reg.medianPitch,
    motif3Recurrence: mo.motif3Recurrence ?? tr.motif3Recurrence, literalShare: mo.literalShare, variedShare: mo.variedShare, unrelatedShare: mo.unrelatedShare ?? tr.unrelatedShare,
    densityContrast: tx.densityContrast, activeTrackRange: tx.activeTrackRange, velocityContrast: tx.velocityContrast,
    lufs: v("loudness").lufs, truePeakDb: v("truePeak").truePeakDb, lowBandShare: v("lowBand").lowBandShare, centroidHz: v("brightness").centroidHz,
    durationSec: ln.durationSec, emptyTracks: empty && Array.isArray(empty.value) ? empty.value.length : undefined, gateScore: report.score,
  });
}

const C5 = 72;
/** What the server can measure from a gbk project JSON alone (register, length, empty tracks). Same rules as the gate. */
export function projectMetrics(project) {
  if (!project || !Array.isArray(project.tracks) || !Array.isArray(project.notes)) return {};
  const ppq = Number(project.ppq) || 480;
  const drumTrack = new Set(project.tracks.filter((t) => t && (t.channel === 9 || /drum|perc|kit/i.test(String(t.name ?? "")))).map((t) => t.id));
  const counts = new Map(project.tracks.map((t) => [t.id, 0]));
  let tot = 0, high = 0, endTick = 0;
  for (const n of project.notes) {
    if (!n || typeof n.pitch !== "number" || typeof n.tick !== "number") continue;
    const d = Math.max(1, Number(n.duration) || 1);
    counts.set(n.trackId, (counts.get(n.trackId) ?? 0) + 1);
    endTick = Math.max(endTick, n.tick + d);
    if (drumTrack.has(n.trackId) || n.channel === 9) continue;
    tot += d; if (n.pitch >= C5) high += d;
  }
  // tick -> seconds through the tempo map (default 120 bpm)
  const tempos = (Array.isArray(project.tempos) ? project.tempos : []).filter((t) => t && Number.isFinite(t.tick) && Number(t.microPerQuarter) > 0).sort((a, b) => a.tick - b.tick);
  let sec = 0, at = 0, mpq = 500000;
  for (const t of tempos) { if (t.tick >= endTick) break; sec += ((t.tick - at) / ppq) * (mpq / 1e6); at = t.tick; mpq = Number(t.microPerQuarter); }
  sec += ((endTick - at) / ppq) * (mpq / 1e6);
  return cleanMetrics({
    pctNoteTimeAtOrAboveC5: tot ? Math.round((1000 * high) / tot) / 10 : undefined,
    durationSec: endTick ? Math.round(sec * 10) / 10 : undefined,
    emptyTracks: [...counts.values()].filter((c) => c === 0).length,
  });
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
