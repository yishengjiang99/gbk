// Export master chain, run on the whole rendered mix before the WAV is encoded (offline-renderer.ts):
//   1. tone: +3 dB low shelf at 120 Hz, -2.5 dB high shelf at 4.5 kHz (warmer, less harsh; "less high, more bass")
//   2. bass mono below 120 Hz, phase-safe: L/R -> M/S, zero-phase (forward-backward) high-pass on S only, M/S -> L/R.
//      Mid is untouched and the side keeps its phase above the cutoff, so nothing but the low side changes.
//   3. true-peak limiter (4x-oversampled peak detection, 2 ms lookahead with a smooth attack ramp, 120 ms release)
//      sized so the loudness gain that follows lands the file on the target (-16 LUFS) at <= -1 dBTP.
//   4. one whole-file loudness gain (loudness.ts chooseGain), unchanged.
// Pure float math in a fixed order: the same input always gives the same bytes.
import { LoudnessMeter, truePeakKernel, TP_TAPS, TRUE_PEAK_CEILING_DBTP, LOUDNESS_TARGET_LUFS } from "./loudness.ts";

export const MASTER_TONE = { lowShelfHz: 120, lowShelfDb: 3, highShelfHz: 4500, highShelfDb: -2.5 } as const;
export const BASS_MONO_HZ = 120;
/** Limiter ceiling sits 0.2 dB under the export ceiling so inter-sample overs between gain steps stay under -1 dBTP. */
export const LIMITER_MARGIN_DB = 0.2;
export const LIMITER_LOOKAHEAD_S = 0.002;
export const LIMITER_RELEASE_S = 0.12;
/** Most gain reduction the limiter may apply; past this a very peaky song lands under the loudness target instead. */
export const LIMITER_MAX_GR_DB = 12;

interface Biquad { b0: number; b1: number; b2: number; a1: number; a2: number }

/** RBJ cookbook shelf (S = 1). */
export function shelf(kind: "low" | "high", f0: number, gainDb: number, sr: number): Biquad {
  const A = Math.pow(10, gainDb / 40), w = (2 * Math.PI * f0) / sr, cs = Math.cos(w), sn = Math.sin(w);
  const alpha = (sn / 2) * Math.SQRT2, sq = 2 * Math.sqrt(A) * alpha;
  let b0, b1, b2, a0, a1, a2;
  if (kind === "low") {
    b0 = A * ((A + 1) - (A - 1) * cs + sq); b1 = 2 * A * ((A - 1) - (A + 1) * cs); b2 = A * ((A + 1) - (A - 1) * cs - sq);
    a0 = (A + 1) + (A - 1) * cs + sq; a1 = -2 * ((A - 1) + (A + 1) * cs); a2 = (A + 1) + (A - 1) * cs - sq;
  } else {
    b0 = A * ((A + 1) + (A - 1) * cs + sq); b1 = -2 * A * ((A - 1) + (A + 1) * cs); b2 = A * ((A + 1) + (A - 1) * cs - sq);
    a0 = (A + 1) - (A - 1) * cs + sq; a1 = 2 * ((A - 1) - (A + 1) * cs); a2 = (A + 1) - (A - 1) * cs - sq;
  }
  return { b0: b0 / a0, b1: b1 / a0, b2: b2 / a0, a1: a1 / a0, a2: a2 / a0 };
}

/** 2nd-order Butterworth high-pass. */
export function highpass(f0: number, sr: number): Biquad {
  const w = (2 * Math.PI * f0) / sr, cs = Math.cos(w), alpha = Math.sin(w) / Math.SQRT2, a0 = 1 + alpha;
  return { b0: (1 + cs) / 2 / a0, b1: -(1 + cs) / a0, b2: (1 + cs) / 2 / a0, a1: (-2 * cs) / a0, a2: (1 - alpha) / a0 };
}

/** In-place biquad (transposed direct form II, float64 state), forward or backward over x[0..n). */
function runBiquad(x: Float32Array, n: number, c: Biquad, backward = false) {
  let z1 = 0, z2 = 0;
  const step = (i: number) => { const v = x[i]; const y = c.b0 * v + z1; z1 = c.b1 * v - c.a1 * y + z2; z2 = c.b2 * v - c.a2 * y; x[i] = y; };
  if (backward) for (let i = n - 1; i >= 0; i--) step(i); else for (let i = 0; i < n; i++) step(i);
}

/** Stage 1: low shelf +3 dB at 120 Hz, high shelf -2.5 dB at 4.5 kHz, in place on both channels. */
export function applyMasterTone(L: Float32Array, R: Float32Array, n: number, sr: number) {
  const lo = shelf("low", MASTER_TONE.lowShelfHz, MASTER_TONE.lowShelfDb, sr), hi = shelf("high", MASTER_TONE.highShelfHz, MASTER_TONE.highShelfDb, sr);
  for (const ch of L === R ? [L] : [L, R]) { runBiquad(ch, n, lo); runBiquad(ch, n, hi); }
}

/** Stage 2: mono below fc. L/R -> M/S in place, zero-phase 4th-order high-pass on S (2nd-order Butterworth run forward
 *  then backward), back to L/R. The mid channel is exactly what it was. */
export function applyBassMono(L: Float32Array, R: Float32Array, n: number, sr: number, fc = BASS_MONO_HZ) {
  if (L === R) return;
  for (let i = 0; i < n; i++) { const m = (L[i] + R[i]) * 0.5, s = (L[i] - R[i]) * 0.5; L[i] = m; R[i] = s; }
  const hp = highpass(fc, sr);
  runBiquad(R, n, hp); runBiquad(R, n, hp, true);
  for (let i = 0; i < n; i++) { const m = L[i], s = R[i]; L[i] = m + s; R[i] = m - s; }
}

/** Per-frame true peak (max over channels of |x| and the 4x-interpolated points next to the frame). */
export function truePeakEnvelope(L: Float32Array, R: Float32Array, n: number): Float32Array {
  const env = new Float32Array(n), kern = truePeakKernel(), half = TP_TAPS / 2;
  const [k1, k2, k3] = kern;
  for (const ch of L === R ? [L] : [L, R]) {
    for (let i = 0; i < n; i++) { const a = Math.abs(ch[i]); if (a > env[i]) env[i] = a; }
    // The interpolated points between frames j and j+1 use taps j-7 .. j+8 (zero outside the file).
    const pad = new Float32Array(n + TP_TAPS);
    for (let i = 0; i < n; i++) pad[i + half - 1] = ch[i];
    for (let j = 0; j + 1 < n; j++) {
      let s1 = 0, s2 = 0, s3 = 0;
      for (let t = 0; t < TP_TAPS; t++) { const v = pad[j + t]; s1 += k1[t] * v; s2 += k2[t] * v; s3 += k3[t] * v; }
      const pk = Math.max(Math.abs(s1), Math.abs(s2), Math.abs(s3));
      if (pk > env[j]) env[j] = pk;
      if (pk > env[j + 1]) env[j + 1] = pk;
    }
  }
  return env;
}

/**
 * Stage 3 gain curve for a linear ceiling thr. Per frame: the gain that keeps that frame's true peak at thr, the
 * minimum over the lookahead window, an exponential release back toward 1, then a lookahead-long moving average (the
 * smooth attack). An average of window minima never exceeds the gain a peak needs, so every peak holds.
 */
export function limiterGain(tp: Float32Array, n: number, thr: number, sr: number, out = new Float32Array(n)): Float32Array {
  const W = Math.max(1, Math.round(LIMITER_LOOKAHEAD_S * sr));
  const req = (i: number) => (tp[i] > thr ? thr / tp[i] : 1);
  // Sliding minimum over [i, i + W - 1]: monotonic deque of indices in a ring (it never holds more than W + 1).
  const Q = W + 2, dq = new Int32Array(Q); let head = 0, size = 0, next = 0;
  for (let i = 0; i < n; i++) {
    const end = Math.min(n - 1, i + W - 1);
    while (next <= end) {
      const v = req(next);
      while (size > 0 && req(dq[(head + size - 1) % Q]) >= v) size--;
      dq[(head + size) % Q] = next++; size++;
    }
    while (dq[head] < i) { head = (head + 1) % Q; size--; }
    out[i] = req(dq[head]);
  }
  // Release: recover toward unity with a one-pole, never above the held minimum.
  const a = Math.exp(-1 / (LIMITER_RELEASE_S * sr));
  let g = 1;
  for (let i = 0; i < n; i++) { g = 1 - (1 - g) * a; if (out[i] < g) g = out[i]; out[i] = g; }
  // Attack: causal moving average over the last W frames (in place, with a ring of the pre-average values).
  // Frames before 0 hold the first frame's gain, so the opening peaks are covered too.
  const g0 = n ? out[0] : 1, ring = new Float64Array(W).fill(g0); let sum = W * g0, ri = 0;
  for (let i = 0; i < n; i++) { sum += out[i] - ring[ri]; ring[ri] = out[i]; ri = (ri + 1) % W; out[i] = sum / W; }
  return out;
}

export interface MasterReport {
  tone: typeof MASTER_TONE; bassMonoHz: number;
  limiter: { ceilingDbTP: number; thresholdDbTP: number; maxGainReductionDb: number; limitedFraction: number; iterations: number } | null;
}

/**
 * Run tone + bass mono (and, when opts.limit, the limiter sized for the loudness target) in place on the rendered mix.
 * The loudness gain itself stays in chooseGain. channels is the encoded channel count (mono = (L+R)/2).
 */
export function masterInPlace(L: Float32Array, R: Float32Array, n: number, sr: number, channels: 1 | 2, opts: { limit: boolean; targetLufs?: number; ceilingDbTP?: number }): MasterReport {
  applyMasterTone(L, R, n, sr);
  applyBassMono(L, R, n, sr);
  const report: MasterReport = { tone: MASTER_TONE, bassMonoHz: BASS_MONO_HZ, limiter: null };
  if (!opts.limit || n === 0) return report;
  const target = opts.targetLufs ?? LOUDNESS_TARGET_LUFS, ceiling = (opts.ceilingDbTP ?? TRUE_PEAK_CEILING_DBTP) - LIMITER_MARGIN_DB;
  let tp: Float32Array;
  if (channels === 1 && L !== R) { const mono = new Float32Array(n); for (let i = 0; i < n; i++) mono[i] = (L[i] + R[i]) * 0.5; tp = truePeakEnvelope(mono, mono, n); }
  else tp = truePeakEnvelope(L, R, n);
  let tpMax = 0; for (let i = 0; i < n; i++) if (tp[i] > tpMax) tpMax = tp[i];
  if (!(tpMax > 0)) return report;
  const measure = (g: Float32Array | null) => {
    const m = new LoudnessMeter(sr, channels, false), C = 8192, bl = new Float32Array(C), br = new Float32Array(C);
    for (let i = 0; i < n; i += C) {
      const k = Math.min(C, n - i);
      for (let j = 0; j < k; j++) { const gg = g ? g[i + j] : 1; bl[j] = L[i + j] * gg; br[j] = R[i + j] * gg; }
      m.push(bl, br, k);
    }
    return m;
  };
  const meter0 = measure(null);
  if (!Number.isFinite(meter0.result().integratedLufs)) return report;
  // The gain the loudness stage will want, re-gated like chooseGain.
  const wantFor = (m: LoudnessMeter) => { let w = target - m.result().integratedLufs; for (let k = 0; k < 8; k++) { const e = target - m.integratedAt(w); if (!Number.isFinite(e) || Math.abs(e) < 0.005) break; w += e; } return w; };
  let want = wantFor(meter0);
  let thr = Math.pow(10, (ceiling - want) / 20);
  if (thr >= tpMax) return report; // already fits under the ceiling at the target: no limiting
  const floorThr = tpMax * Math.pow(10, -LIMITER_MAX_GR_DB / 20);
  const g = new Float32Array(n);
  let iterations = 0;
  for (; iterations < 6; iterations++) {
    thr = Math.max(floorThr, Math.pow(10, (ceiling - want) / 20));
    limiterGain(tp, n, thr, sr, g);
    const w2 = wantFor(measure(g));
    if (w2 - want < 0.02 || thr === floorThr) break;
    want = w2;
  }
  let minG = 1, limited = 0;
  for (let i = 0; i < n; i++) { const gg = g[i]; if (gg < minG) minG = gg; if (gg < 0.9999) limited++; L[i] *= gg; if (R !== L) R[i] *= gg; }
  const r2 = (x: number) => Math.round(x * 100) / 100;
  report.limiter = { ceilingDbTP: r2(ceiling), thresholdDbTP: r2(20 * Math.log10(thr)), maxGainReductionDb: r2(-20 * Math.log10(minG)), limitedFraction: Math.round((limited / n) * 1e4) / 1e4, iterations: iterations + 1 };
  return report;
}

/** Low-band side/mid energy ratio in dB (stereo width of the bass; lower = more mono): zero-phase 4th-order low-pass
 *  at fc on M and S. Used by tests and the before/after report; -Infinity for a mono signal. */
export function lowSideMidDb(L: Float32Array, R: Float32Array, sr: number, fc = 150): number {
  const n = L.length, m = new Float32Array(n), s = new Float32Array(n);
  for (let i = 0; i < n; i++) { m[i] = (L[i] + R[i]) * 0.5; s[i] = (L[i] - R[i]) * 0.5; }
  const w = (2 * Math.PI * fc) / sr, cs = Math.cos(w), alpha = Math.sin(w) / Math.SQRT2, a0 = 1 + alpha;
  const lp: Biquad = { b0: (1 - cs) / 2 / a0, b1: (1 - cs) / a0, b2: (1 - cs) / 2 / a0, a1: (-2 * cs) / a0, a2: (1 - alpha) / a0 };
  const energy = (x: Float32Array) => { runBiquad(x, n, lp); runBiquad(x, n, lp, true); let e = 0; for (let i = 0; i < n; i++) e += x[i] * x[i]; return e; };
  const em = energy(m), es = energy(s);
  return es > 0 && em > 0 ? 10 * Math.log10(es / em) : -Infinity;
}
