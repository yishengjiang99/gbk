// Usage feedback scoring, the draft-picker term, the weekly target recompute and intro measurement (docs/social-api.md "Usage feedback").
import test from "node:test";
import assert from "node:assert/strict";
import { impressionValue, scoreSongs, topBottom, usageTerm, adjustForFeedback, recomputeTargets, introStats, projectMetrics, USAGE } from "../shared/music-feedback.mjs";

test("impressionValue: skips, short listens, listen-through, completion/replay and like/share", () => {
  assert.equal(impressionValue({ dwell_ms: 900 }), 0);
  assert.equal(impressionValue({ dwell_ms: 5000, listen_ratio: 0.9 }), 0.2);
  assert.equal(impressionValue({ dwell_ms: 20000, listen_ratio: 0.5 }), 0.7);
  assert.equal(impressionValue({ dwell_ms: 20000, listen_ratio: 7 }), 1, "ratio clamped");
  assert.equal(impressionValue({ dwell_ms: 1500, replay: 1 }), 1);
  assert.equal(impressionValue({ dwell_ms: 30000, completed: 1 }), 1);
  assert.equal(impressionValue({ dwell_ms: 0, actions: ["like"] }), 1, "action-only like");
  assert.equal(impressionValue({ dwell_ms: 0, actions: ["share"] }), 1);
  assert.equal(impressionValue({ dwell_ms: 0, actions: ["comment"] }), null, "action-only rows without like/share are ignored");
});

const song = (id: string, artist: string, values: number[], o: { ratings?: number[]; ownerStars?: number | null; rejected?: boolean } = {}) => ({ id, artist, values, ratings: o.ratings ?? [], ownerStars: o.ownerStars ?? null, rejected: !!o.rejected });

test("scoreSongs: smoothed toward the artist and global means; one play can't swing it; owner stars weigh most; 1 star = 0", () => {
  const rows = [song("hit", "a", Array(20).fill(1)), song("flop", "a", Array(20).fill(0)), song("one", "a", [1]), song("b1", "b", Array(10).fill(0.5)),
    song("owner5", "a", [0, 0], { ownerStars: 5 }), song("owner1", "a", Array(30).fill(1), { ownerStars: 1 }), song("rej", "b", [1, 1], { rejected: true }), song("rated", "b", [], { ratings: [5, 5, 5] })];
  const s = Object.fromEntries(scoreSongs(rows).map((r) => [r.id, r]));
  assert.ok(s.hit.score > 60 && s.hit.score < 100, "smoothed below 100: " + s.hit.score);
  assert.ok(s.flop.score > 0 && s.flop.score < 25, "smoothed above 0: " + s.flop.score);
  // a single perfect play barely moves off the artist prior and is not eligible for top/bottom
  assert.ok(Math.abs(s.one.score - s.one.prior) < 10, JSON.stringify(s.one)); assert.equal(s.one.eligible, false); assert.equal(s.one.evidence, 1);
  // owner 5 stars dominates two skips; owner 1 star or rejection = 0 whatever the usage
  assert.ok(s.owner5.score >= 70, String(s.owner5.score)); assert.equal(s.owner5.eligible, true);
  assert.equal(s.owner1.score, 0); assert.equal(s.owner1.rejected, true); assert.equal(s.rej.score, 0);
  // listener ratings count as ratingWeight observations each
  assert.equal(s.rated.evidence, 3 * USAGE.ratingWeight); assert.equal(s.rated.eligible, true); assert.ok(s.rated.usage_score > s.b1.usage_score);
  // deterministic
  assert.deepEqual(scoreSongs(rows), scoreSongs(rows));
  assert.deepEqual(scoreSongs([]), []);
});

test("topBottom: eligible songs only, top and bottom don't overlap, rejects listed apart", () => {
  const sc = scoreSongs([song("a1", "a", Array(12).fill(1)), song("a2", "a", Array(12).fill(0.6)), song("a3", "a", Array(12).fill(0)), song("a4", "a", [1]), song("a5", "a", [], { rejected: true })]);
  const tb = topBottom(sc, 5);
  assert.deepEqual(tb.top.map((x) => x.id), ["a1", "a2"]); assert.deepEqual(tb.bottom.map((x) => x.id), ["a3"]);
  assert.deepEqual(tb.rejected.map((x) => x.id), ["a5"]); assert.equal(tb.insufficient, 1);
  assert.deepEqual(topBottom(sc, 1).top.map((x) => x.id), ["a1"]);
});

const M = (reg: number, cen: number, low: number, lufs: number) => ({ pctNoteTimeAtOrAboveC5: reg, centroidHz: cen, lowBandShare: low, lufs, motif3Recurrence: null, introSec: null });
const FB = { top: [{ slug: "warm", metrics: M(4, 1200, 0.2, -15) }], bottom: [{ slug: "thin", metrics: M(20, 2200, 0.05, -15) }], rejected: [{ slug: "shrill", metrics: M(35, 2600, 0.04, -14) }] };

test("usageTerm: toward top songs, away from bottom songs and rejects; bounded and deterministic; null metrics ignored", () => {
  const nearTop = usageTerm(M(4.5, 1220, 0.19, -15), FB), nearRej = usageTerm(M(34, 2580, 0.04, -14), FB), far = usageTerm(M(12, 1700, 0.12, -30), FB);
  assert.ok(nearTop.term > 6 && nearTop.term <= 8, JSON.stringify(nearTop)); assert.equal(nearTop.nearestTop?.slug, "warm");
  assert.ok(nearRej.term < -15 && nearRej.term >= -28, JSON.stringify(nearRej)); assert.equal(nearRej.nearestRejected?.slug, "shrill");
  assert.ok(Math.abs(far.term) < 8);
  assert.deepEqual(usageTerm(M(4.5, 1220, 0.19, -15), FB), nearTop);
  assert.equal(usageTerm({ lufs: -15 }, FB).term, 0, "too few shared metrics: no term");
  assert.equal(usageTerm(M(4, 1200, 0.2, -15), {}).term, 0, "no feedback: no term");
  // rejected may also be the /rejected shape ({ items })
  assert.ok(usageTerm(M(35, 2600, 0.04, -14), { rejected: { items: FB.rejected } }).term <= -19);
  const rep = { ok: true, score: 95, checks: [{ id: "register", value: { pctNoteTimeAtOrAboveC5: 4 } }, { id: "brightness", value: { centroidHz: 1200 } }, { id: "lowBand", value: { lowBandShare: 0.2 } }, { id: "loudness", value: { lufs: -15 } }] };
  const adj = adjustForFeedback(rep, FB);
  assert.equal(adj.score, 100, "clamped at 100"); assert.equal(adj.feedback.baseScore, 95); assert.equal(adj.feedback.term, 8); assert.deepEqual(adj.checks, rep.checks);
  assert.equal(adjustForFeedback({ ...rep, score: 5, checks: [{ id: "register", value: { pctNoteTimeAtOrAboveC5: 35 } }, { id: "brightness", value: { centroidHz: 2600 } }, { id: "lowBand", value: { lowBandShare: 0.04 } }, { id: "loudness", value: { lufs: -14 } }] }, FB).score, 0, "clamped at 0");
});

const cfg = { defaults: { registerPctAtOrAboveC5Max: 12, centroidHzMax: 1600, lowBandShareMin: 0.15, introMaxSec: 8, lengthMinSec: 90 },
  genres: { classical: { registerPctAtOrAboveC5Max: 10, centroidHzMax: 1400 } }, artists: { clarakeys: { genre: "classical", lengthMinSec: 60 } } };

test("recomputeTargets: tightens where poor/rejected songs sit wrong, loosens only up to the defaults, every change has a reason", () => {
  const fb = { top: [{ metrics: { pctNoteTimeAtOrAboveC5: 3, centroidHz: 1550, introSec: 2, durationSec: 100 } }, { metrics: { pctNoteTimeAtOrAboveC5: 5, centroidHz: 1650, introSec: 4, durationSec: 110 } }],
    bottom: [{ metrics: { pctNoteTimeAtOrAboveC5: 14, centroidHz: 1300, introSec: 16, durationSec: null } }], rejected: [{ metrics: { pctNoteTimeAtOrAboveC5: 16, centroidHz: 1250, introSec: 20 } }] };
  const r = recomputeTargets(cfg, "clarakeys", fb);
  const by = Object.fromEntries(r.changes.map((c) => [c.path, c]));
  // register: bad 15 vs good 4 -> midpoint 9.5 (within 25% of 10)
  assert.equal(by.registerPctAtOrAboveC5Max.from, 10); assert.equal(by.registerPctAtOrAboveC5Max.to, 9.5); assert.match(by.registerPctAtOrAboveC5Max.reason, /tighten/);
  // intro: bad 18 vs good 3 -> midpoint 10.5 is looser than 8 -> no tighten; good songs don't break 8 -> skipped
  assert.equal(by.introMaxSec, undefined);
  // centroid: top songs (1600 avg) break the classical 1400 and poor songs sit below -> loosen, capped at the default 1600 and 25%
  assert.equal(by.centroidHzMax.from, 1400); assert.equal(by.centroidHzMax.to, 1600); assert.match(by.centroidHzMax.reason, /loosen.*1600/);
  for (const c of r.changes) assert.ok(c.reason.length > 10 && c.from !== c.to);
  assert.equal((cfg.artists.clarakeys as Record<string, unknown>).centroidHzMax, undefined, "input not mutated");
  assert.equal(r.config.artists.clarakeys.registerPctAtOrAboveC5Max, 9.5);
  // never past the defaults: top songs far above the default still stop at 1600
  const hi = recomputeTargets(cfg, "lofiluna", { top: [{ metrics: { centroidHz: 3000 } }, { metrics: { centroidHz: 3200 } }], bottom: [] });
  assert.equal(hi.changes.length, 0, JSON.stringify(hi.changes));
  // intro tightens when slow-intro songs are the poor ones
  const intro = recomputeTargets(cfg, "lofiluna", { top: [{ metrics: { introSec: 1 } }, { metrics: { introSec: 3 } }], bottom: [{ metrics: { introSec: 9 } }, { metrics: { introSec: 11 } }] });
  assert.deepEqual(intro.changes.map((c) => [c.path, c.from, c.to]), [["introMaxSec", 8, 6]]);
  // too little data: nothing moves
  assert.equal(recomputeTargets(cfg, "clarakeys", { top: [{ metrics: { centroidHz: 900 } }], bottom: [{ metrics: { centroidHz: 3000 } }] }).changes.length, 0);
});

test("introStats / projectMetrics: full texture = first bar with 60% of the busiest bar's tracks; lead entry; bpm", () => {
  const ppq = 480, bar = ppq * 4;
  const n = (trackId: string, b: number) => ({ trackId, tick: b * bar, duration: bar, pitch: 60 });
  const notes = [n("pad", 0), n("pad", 1), n("pad", 2), n("bass", 2), n("lead", 3), n("drums", 3), n("pad", 3), n("bass", 3)];
  const ids = ["pad", "lead", "bass", "drums"], tempos = [{ tick: 0, microPerQuarter: 600000 }];
  const s = introStats({ ppq, tempos, tracks: ids.map((id) => ({ notes: notes.filter((x) => x.trackId === id) })) }, 1);
  assert.equal(s.bpm, 100);
  // busiest bar 3 has 4 tracks -> 60% = 3 tracks; bar 3 starts at 3 bars * 4 beats * 0.6 s = 7.2 s; the lead enters there too
  assert.deepEqual(s, { fullTextureSec: 7.2, leadEntrySec: 7.2, introSec: 7.2, bpm: 100 });
  const pm = projectMetrics({ ppq, tempos, tracks: ids.map((id) => ({ id, name: id })), notes });
  assert.equal(pm.introSec, 7.2); assert.equal(pm.fullTextureSec, 7.2); assert.equal(pm.bpm, 100);
  assert.deepEqual(introStats({ tracks: [] }), {});
});
