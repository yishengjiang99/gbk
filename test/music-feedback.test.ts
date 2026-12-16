import test from "node:test";
import assert from "node:assert/strict";
import { flattenGateReport, projectMetrics, rejectionPenalty, adjustGateScore, recalibrateTargets, metricDistance, cleanMetrics } from "../shared/music-feedback.mjs";

const report = (o: { reg: number; lufs: number; low: number; cen: number; mot: number; dur: number; score?: number }) => ({ ok: true, score: o.score ?? 80, checks: [
  { id: "register", value: { pctNoteTimeAtOrAboveC5: o.reg, medianPitch: 64 } }, { id: "motif", value: { motif3Recurrence: o.mot, literalShare: 0.3, variedShare: 0.3, unrelatedShare: 0.4 } },
  { id: "texture", value: { densityContrast: 0.6, activeTrackRange: 2 } }, { id: "loudness", value: { lufs: o.lufs } }, { id: "truePeak", value: { truePeakDb: -1.2 } },
  { id: "lowBand", value: { lowBandShare: o.low } }, { id: "brightness", value: { centroidHz: o.cen } }, { id: "length", value: { durationSec: o.dur } }, { id: "emptyTracks", value: ["Pad"] }] });

test("flattenGateReport reads the gate's check values into one metric vector", () => {
  const m = flattenGateReport(report({ reg: 22, lufs: -15, low: 0.1, cen: 2100, mot: 0.2, dur: 100, score: 71 }));
  assert.deepEqual(m, { pctNoteTimeAtOrAboveC5: 22, medianPitch: 64, motif3Recurrence: 0.2, literalShare: 0.3, variedShare: 0.3, unrelatedShare: 0.4, densityContrast: 0.6, activeTrackRange: 2, lufs: -15, truePeakDb: -1.2, lowBandShare: 0.1, centroidHz: 2100, durationSec: 100, emptyTracks: 1, gateScore: 71 });
  assert.deepEqual(flattenGateReport(null), {}); assert.deepEqual(flattenGateReport({ checks: "x" }), {});
  assert.deepEqual(cleanMetrics({ lufs: -14, evil: 1, centroidHz: "2000", durationSec: NaN }), { lufs: -14 });
});

test("projectMetrics: register share by note time (drums excluded), length through the tempo map, empty tracks", () => {
  const p = { ppq: 480, tracks: [{ id: "a", name: "Lead" }, { id: "d", name: "Drums", channel: 9 }, { id: "e", name: "Empty" }],
    notes: [{ trackId: "a", tick: 0, duration: 480, pitch: 72 }, { trackId: "a", tick: 480, duration: 1440, pitch: 60 }, { trackId: "d", tick: 0, duration: 4000, pitch: 90 }],
    tempos: [{ tick: 0, microPerQuarter: 500000 }, { tick: 1920, microPerQuarter: 1000000 }] };
  // 4000 ticks: 1920 at 120 bpm (2 s) + 2080 at 60 bpm (4.333 s)
  assert.deepEqual(projectMetrics(p), { pctNoteTimeAtOrAboveC5: 25, durationSec: 6.3, emptyTracks: 1, bpm: 120, introSec: 0, fullTextureSec: 0 });
  assert.deepEqual(projectMetrics({}), {});
});

const bad = { rejected: { items: [{ slug: "shrill", title: "Shrill", metrics: { pctNoteTimeAtOrAboveC5: 35, lufs: -15, lowBandShare: 0.08, centroidHz: 2400, motif3Recurrence: 0.1, durationSec: 70 } }] } };

test("a draft close to a rejected song is down-scored; a different one is not", () => {
  const near = report({ reg: 33, lufs: -15.2, low: 0.09, cen: 2350, mot: 0.12, dur: 75 });
  const far = report({ reg: 6, lufs: -16, low: 0.3, cen: 1200, mot: 0.4, dur: 140 });
  const pn = rejectionPenalty(near, bad), pf = rejectionPenalty(far, bad);
  assert.equal(pn.nearest?.slug, "shrill"); assert.ok(pn.similarity > 0.7, JSON.stringify(pn)); assert.ok(pn.penalty > 14 && pn.penalty <= 20);
  assert.equal(pf.penalty, 0); assert.equal(pf.similarity, 0);
  const adj = adjustGateScore(near, bad); assert.equal(adj.feedback.baseScore, 80); assert.equal(adj.score, Math.round((80 - pn.penalty) * 10) / 10); assert.deepEqual(adj.checks, near.checks);
  // picking by adjusted score prefers the far draft even when its raw score is a bit lower
  const farLow = { ...far, score: 75 };
  assert.ok(adjustGateScore(farLow, bad).score > adjustGateScore(near, bad).score);
  // no rejected songs, or too few shared metrics: no penalty
  assert.equal(rejectionPenalty(near, { rejected: { items: [] } }).penalty, 0);
  assert.equal(rejectionPenalty({ lufs: -15 }, bad).penalty, 0);
  assert.equal(metricDistance({ lufs: -15, centroidHz: 2400, lowBandShare: 0.08 }, bad.rejected.items[0].metrics)?.distance, 0);
});

const cfg = { defaults: { lengthMinSec: 90, registerPctAtOrAboveC5Max: 12, lowBandShareMin: 0.15, centroidHzMax: 1600, texture: { densityContrastMin: 0.5, activeTrackRangeMin: 2 }, motif: { motif3RecurrenceMin: 0.3, literalShareMax: 0.6 } },
  genres: { classical: { registerPctAtOrAboveC5Max: 10, centroidHzMax: 1400 } }, artists: { clarakeys: { genre: "classical", lengthMinSec: 60 } } };

test("recalibration tightens only targets the 1-star songs sit on the wrong side of, bounded per run", () => {
  const rated = { rated: { items: [
    { stars: 1, metrics: { pctNoteTimeAtOrAboveC5: 14, centroidHz: 1500, lowBandShare: 0.2 } }, { stars: 1, metrics: { pctNoteTimeAtOrAboveC5: 10, centroidHz: 1300, lowBandShare: 0.22 } },
    { stars: 4, metrics: { pctNoteTimeAtOrAboveC5: 4, centroidHz: 1250, lowBandShare: 0.18 } }, { stars: 5, metrics: { pctNoteTimeAtOrAboveC5: 2, centroidHz: 1150, lowBandShare: 0.2 } }] } };
  const res = recalibrateTargets(cfg, "clarakeys", rated);
  const by = Object.fromEntries(res.changes.map((c) => [c.path, c]));
  // register: bad mean 12, good mean 3 -> midpoint 7.5, but at most 25% of 10 per run -> 7.5
  assert.equal(by.registerPctAtOrAboveC5Max.from, 10); assert.equal(by.registerPctAtOrAboveC5Max.to, 7.5);
  // centroid: bad 1400, good 1200 -> midpoint 1300 (within 25%)
  assert.equal(by.centroidHzMax.to, 1300);
  // low band: 1-star songs are not thinner than the good ones -> untouched
  assert.equal(by.lowBandShareMin, undefined);
  assert.deepEqual(res.config.artists.clarakeys, { genre: "classical", lengthMinSec: 60, registerPctAtOrAboveC5Max: 7.5, centroidHzMax: 1300 });
  assert.equal(cfg.artists.clarakeys.lengthMinSec, 60); assert.equal((cfg.artists.clarakeys as Record<string, unknown>).centroidHzMax, undefined, "input not mutated");
  // the step bound: midpoint 800 is far below 1600, so it moves 25% (to 1200)
  const steep = recalibrateTargets(cfg, "lofiluna", [{ stars: 1, metrics: { centroidHz: 1500 } }, { stars: 1, metrics: { centroidHz: 1500 } }, { stars: 5, metrics: { centroidHz: 100 } }, { stars: 4, metrics: { centroidHz: 100 } }]);
  assert.equal(steep.changes[0].to, 1200);
  // too few ratings: nothing moves
  assert.equal(recalibrateTargets(cfg, "clarakeys", [{ stars: 1, metrics: { centroidHz: 3000 } }, { stars: 5, metrics: { centroidHz: 900 } }]).changes.length, 0);
});
