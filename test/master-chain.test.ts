// Export master chain (src/audio/master-chain.ts): limiter + loudness land peaky material on -16 LUFS at <= -1 dBTP,
// the tone shelves move the spectrum by the stated amounts, bass mono shrinks the low side without touching the mid.
import test from "node:test";
import assert from "node:assert/strict";
import { Buffer } from "node:buffer";
import { applyMasterTone, applyBassMono, masterInPlace, lowSideMidDb, limiterGain, truePeakEnvelope } from "../src/audio/master-chain.ts";
import { LoudnessMeter, chooseGain } from "../src/audio/loudness.ts";

const SR = 44100;
function measure(L: Float32Array, R: Float32Array, channels: 1 | 2 = 2) { const m = new LoudnessMeter(SR, channels); m.push(L, R, L.length); return { m, s: m.result() }; }
/** Seeded LCG noise in [-1, 1). */
function rng(seed: number) { let x = seed >>> 0; return () => ((x = (Math.imul(x, 1664525) + 1013904223) >>> 0) / 2 ** 31) - 1; }

/** 12 s "peaky" mix: soft bass + pad around -22 dBFS RMS and loud drum-like transients near full scale. */
function peaky() {
  const n = SR * 12, L = new Float32Array(n), R = new Float32Array(n), r = rng(7);
  for (let i = 0; i < n; i++) {
    const t = i / SR;
    const pad = 0.07 * Math.sin(2 * Math.PI * 220 * t) + 0.05 * Math.sin(2 * Math.PI * 330 * t + 1) + 0.09 * Math.sin(2 * Math.PI * 70 * t);
    const ph = t % 0.5, hit = ph < 0.03 ? 0.95 * Math.exp(-ph * 120) * r() : 0;
    L[i] = pad + hit; R[i] = pad * 0.9 + hit;
  }
  return { L, R };
}
function finalize(L: Float32Array, R: Float32Array, limit: boolean) {
  const master = limit ? masterInPlace(L, R, L.length, SR, 2, { limit: true }) : null;
  const { m, s } = measure(L, R);
  const g = chooseGain("loudness", s, -16, -1, m);
  for (let i = 0; i < L.length; i++) { L[i] *= g.gainLinear; R[i] *= g.gainLinear; }
  return { g, out: measure(L, R).s, master };
}

test("peaky mix: without the limiter the -1 dBTP cap leaves it well under -16 LUFS", () => {
  const { L, R } = peaky();
  const { out, g } = finalize(L, R, false);
  assert.equal(g.limitedBy, "truePeak");
  assert.ok(out.integratedLufs < -18, String(out.integratedLufs));
});

test("peaky mix: master chain lands -16 +/- 0.5 LUFS with true peak <= -1 dBTP", () => {
  const { L, R } = peaky();
  const { out, master } = finalize(L, R, true);
  assert.ok(master?.limiter, "limiter engaged");
  console.log("peaky:", out.integratedLufs.toFixed(2), "LUFS", out.truePeakDbTP.toFixed(2), "dBTP", JSON.stringify(master!.limiter));
  assert.ok(Math.abs(out.integratedLufs + 16) <= 0.5, "lufs " + out.integratedLufs);
  assert.ok(out.truePeakDbTP <= -1.0, "tp " + out.truePeakDbTP);
  assert.ok(master!.limiter!.maxGainReductionDb > 3 && master!.limiter!.maxGainReductionDb <= 12, JSON.stringify(master));
});

test("limiter gain curve: ramps over the 2 ms lookahead (no per-sample step over 1/88) and holds every true peak under the threshold", () => {
  const { L, R } = peaky();
  const tp = truePeakEnvelope(L, R, L.length), thr = 0.2;
  const g = limiterGain(tp, L.length, thr, SR);
  let maxStep = 0;
  for (let i = 0; i < L.length; i++) {
    assert.ok(tp[i] * g[i] <= thr * 1.0001, "frame " + i);
    if (i) maxStep = Math.max(maxStep, Math.abs(g[i] - g[i - 1]));
  }
  assert.ok(maxStep <= 1 / Math.round(0.002 * SR) + 1e-6, "step " + maxStep);
});

test("quiet, unpeaky material is not limited", () => {
  const n = SR * 6, L = new Float32Array(n), R = new Float32Array(n);
  for (let i = 0; i < n; i++) L[i] = R[i] = 0.05 * Math.sin(2 * Math.PI * 440 * i / SR);
  assert.equal(masterInPlace(L, R, n, SR, 2, { limit: true }).limiter, null);
});

function sineGainDb(f: number) {
  const n = SR * 2, L = new Float32Array(n), R = new Float32Array(n);
  for (let i = 0; i < n; i++) L[i] = R[i] = 0.25 * Math.sin(2 * Math.PI * f * i / SR);
  const rms = (x: Float32Array) => { let e = 0; for (let i = n / 2; i < n; i++) e += x[i] * x[i]; return Math.sqrt(e / (n / 2)); };
  const before = rms(L); applyMasterTone(L, R, n, SR); return 20 * Math.log10(rms(L) / before);
}
test("tone shelves: +3 dB lows, -2.5 dB highs, mids untouched", () => {
  const lo = sineGainDb(40), mid = sineGainDb(1000), hi = sineGainDb(14000);
  assert.ok(Math.abs(lo - 3) < 0.2, "40 Hz " + lo);
  assert.ok(Math.abs(mid) < 0.35, "1 kHz " + mid);
  assert.ok(Math.abs(hi + 2.5) < 0.2, "14 kHz " + hi);
  assert.ok(sineGainDb(120) > 1 && sineGainDb(4500) < -0.8, "half gain near the corners");
});

test("bass mono: low side/mid drops by > 20 dB, the mid is unchanged and the side above 120 Hz keeps its level", () => {
  const n = SR * 4, L = new Float32Array(n), R = new Float32Array(n);
  for (let i = 0; i < n; i++) {
    const t = i / SR, mid = 0.3 * Math.sin(2 * Math.PI * 55 * t) + 0.1 * Math.sin(2 * Math.PI * 900 * t);
    const side = 0.2 * Math.sin(2 * Math.PI * 60 * t + 0.7) + 0.1 * Math.sin(2 * Math.PI * 2000 * t); // wide bass + wide top
    L[i] = mid + side; R[i] = mid - side;
  }
  const midBefore = L.map((x, i) => (x + R[i]) / 2);
  const before = lowSideMidDb(L, R, SR);
  applyBassMono(L, R, n, SR);
  const after = lowSideMidDb(L, R, SR);
  assert.ok(before > -6, "before " + before);
  assert.ok(after < before - 20, before + " -> " + after);
  let dm = 0; for (let i = 0; i < n; i++) dm = Math.max(dm, Math.abs((L[i] + R[i]) / 2 - midBefore[i]));
  assert.ok(dm < 1e-6, "mid changed by " + dm);
  let hs = 0, hs0 = 0;
  for (let i = n / 4; i < (3 * n) / 4; i++) { const s = (L[i] - R[i]) / 2; hs += s * s; hs0 += (0.1 * Math.sin(2 * Math.PI * 2000 * i / SR)) ** 2; }
  assert.ok(Math.abs(10 * Math.log10(hs / hs0)) < 0.2, "2 kHz side level moved " + 10 * Math.log10(hs / hs0));
});

test("master chain is deterministic", () => {
  const a = peaky(), b = peaky();
  finalize(a.L, a.R, true); finalize(b.L, b.R, true);
  assert.deepEqual(Buffer.from(a.L.buffer), Buffer.from(b.L.buffer));
  assert.deepEqual(Buffer.from(a.R.buffer), Buffer.from(b.R.buffer));
});
