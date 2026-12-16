// Audio measurements for the artist gate: integrated loudness (ITU-R BS.1770-4 / EBU R128), true peak
// (4x oversampled), low-band (60-250 Hz) energy share and spectral centroid. Pure JS; MP3 and other
// compressed formats are decoded with ffmpeg (on PATH on the box), WAV is parsed directly.
import { spawnSync } from "node:child_process";
import { readFileSync } from "node:fs";

const round = (x, d = 1) => (x == null || !Number.isFinite(x) ? null : Math.round(x * 10 ** d) / 10 ** d);

/** Parse a RIFF/WAVE buffer (PCM 16/24/32-bit or float32) into { sampleRate, channels: Float32Array[] }. */
export function parseWav(buf) {
  const dv = new DataView(buf.buffer, buf.byteOffset, buf.byteLength);
  const tag = (o) => String.fromCharCode(buf[o], buf[o + 1], buf[o + 2], buf[o + 3]);
  if (tag(0) !== "RIFF" || tag(8) !== "WAVE") throw new Error("not a WAV file");
  let o = 12, fmt = null;
  while (o + 8 <= buf.length) {
    const id = tag(o), len = dv.getUint32(o + 4, true), body = o + 8;
    if (id === "fmt ") fmt = { format: dv.getUint16(body, true), channels: dv.getUint16(body + 2, true), sampleRate: dv.getUint32(body + 4, true), bits: dv.getUint16(body + 14, true) };
    if (id === "data") {
      if (!fmt) throw new Error("WAV data before fmt chunk");
      const { channels: nc, bits } = fmt;
      const isFloat = fmt.format === 3 || (fmt.format === 0xfffe && bits === 32 && false);
      const bps = bits / 8, frames = Math.floor(Math.min(len, buf.length - body) / (bps * nc));
      const ch = Array.from({ length: nc }, () => new Float32Array(frames));
      for (let i = 0; i < frames; i++) {
        for (let c = 0; c < nc; c++) {
          const p = body + (i * nc + c) * bps;
          let v;
          if (isFloat && bits === 32) v = dv.getFloat32(p, true);
          else if (bits === 16) v = dv.getInt16(p, true) / 32768;
          else if (bits === 24) v = ((buf[p] | (buf[p + 1] << 8) | (buf[p + 2] << 16)) << 8 >> 8) / 8388608;
          else if (bits === 32) v = dv.getInt32(p, true) / 2147483648;
          else throw new Error("unsupported WAV bit depth " + bits);
          ch[c][i] = v;
        }
      }
      return { sampleRate: fmt.sampleRate, channels: ch };
    }
    o = body + len + (len & 1);
  }
  throw new Error("WAV has no data chunk");
}

/** Encode { sampleRate, channels } as a 16-bit PCM WAV (used by the eval harness). */
export function encodeWav16({ sampleRate, channels }) {
  const nc = channels.length, frames = channels[0].length;
  const buf = new Uint8Array(44 + frames * nc * 2), dv = new DataView(buf.buffer);
  const w = (o, s) => { for (let i = 0; i < 4; i++) buf[o + i] = s.charCodeAt(i); };
  w(0, "RIFF"); dv.setUint32(4, 36 + frames * nc * 2, true); w(8, "WAVE"); w(12, "fmt ");
  dv.setUint32(16, 16, true); dv.setUint16(20, 1, true); dv.setUint16(22, nc, true); dv.setUint32(24, sampleRate, true);
  dv.setUint32(28, sampleRate * nc * 2, true); dv.setUint16(32, nc * 2, true); dv.setUint16(34, 16, true); w(36, "data"); dv.setUint32(40, frames * nc * 2, true);
  for (let i = 0; i < frames; i++) for (let c = 0; c < nc; c++) dv.setInt16(44 + (i * nc + c) * 2, Math.max(-32768, Math.min(32767, Math.round(channels[c][i] * 32767))), true);
  return buf;
}

/** Decode an audio file. WAV in JS; anything else (MP3, ...) via ffmpeg to 44.1 kHz stereo float. */
export function decodeAudioFile(path) {
  const buf = new Uint8Array(readFileSync(path));
  if (buf.length >= 12 && String.fromCharCode(...buf.subarray(0, 4)) === "RIFF") return parseWav(buf);
  const r = spawnSync("ffmpeg", ["-v", "error", "-nostdin", "-i", path, "-f", "f32le", "-ac", "2", "-ar", "44100", "pipe:1"], { maxBuffer: 1 << 30 });
  if (r.error) throw new Error("ffmpeg is needed to decode " + path + " (" + r.error.message + ")");
  if (r.status !== 0) throw new Error("ffmpeg failed to decode " + path + ": " + String(r.stderr).slice(0, 300));
  const out = r.stdout, n = Math.floor(out.length / 8);
  const f = new Float32Array(out.buffer, out.byteOffset, Math.floor(out.length / 4));
  const L = new Float32Array(n), R = new Float32Array(n);
  for (let i = 0; i < n; i++) { L[i] = f[2 * i]; R[i] = f[2 * i + 1]; }
  return { sampleRate: 44100, channels: [L, R] };
}

// ---------- loudness ----------
function biquad(x, b, a) {
  const y = new Float64Array(x.length);
  let x1 = 0, x2 = 0, y1 = 0, y2 = 0;
  for (let i = 0; i < x.length; i++) {
    const v = b[0] * x[i] + b[1] * x1 + b[2] * x2 - a[1] * y1 - a[2] * y2;
    x2 = x1; x1 = x[i]; y2 = y1; y1 = v; y[i] = v;
  }
  return y;
}

function kWeight(x, fs) {
  // Coefficients for any sample rate (same derivation as libebur128).
  let f0 = 1681.974450955533, G = 3.999843853973347, Q = 0.7071752369554196;
  let K = Math.tan((Math.PI * f0) / fs);
  const Vh = 10 ** (G / 20), Vb = Vh ** 0.4996667741545416, a0 = 1 + K / Q + K * K;
  const s1b = [(Vh + (Vb * K) / Q + K * K) / a0, (2 * (K * K - Vh)) / a0, (Vh - (Vb * K) / Q + K * K) / a0];
  const s1a = [1, (2 * (K * K - 1)) / a0, (1 - K / Q + K * K) / a0];
  f0 = 38.13547087602444; Q = 0.5003270373238773; K = Math.tan((Math.PI * f0) / fs);
  const d = 1 + K / Q + K * K;
  const s2a = [1, (2 * (K * K - 1)) / d, (1 - K / Q + K * K) / d];
  return biquad(biquad(x, s1b, s1a), [1, -2, 1], s2a);
}

/** Integrated loudness in LUFS (gated). Returns -Infinity for silence. */
export function integratedLoudness({ sampleRate: fs, channels }) {
  const n = channels[0].length;
  const block = Math.round(0.4 * fs), step = Math.round(0.1 * fs);
  if (n < block) return -Infinity;
  const cums = channels.slice(0, 2).map((c) => {
    const y = kWeight(c, fs), cum = new Float64Array(n + 1);
    for (let i = 0; i < n; i++) cum[i + 1] = cum[i] + y[i] * y[i];
    return cum;
  });
  const z = [];
  for (let s = 0; s + block <= n; s += step) z.push(cums.reduce((a, c) => a + (c[s + block] - c[s]) / block, 0));
  const lk = (p) => -0.691 + 10 * Math.log10(p);
  const abs = z.filter((p) => lk(p) > -70);
  if (!abs.length) return -Infinity;
  const relThresh = lk(abs.reduce((a, b) => a + b, 0) / abs.length) - 10;
  const rel = abs.filter((p) => lk(p) > relThresh);
  return lk(rel.reduce((a, b) => a + b, 0) / rel.length);
}

// 4x oversampling interpolator: 3 fractional phases of a Hann-windowed sinc, 24 taps each.
const TAPS = 24;
const PHASES = [1, 2, 3].map((p) => {
  const frac = p / 4, h = new Float64Array(TAPS);
  for (let k = 0; k < TAPS; k++) {
    const t = k - TAPS / 2 + 1 - frac; // offset from x[i] to the target point i+frac
    const sinc = t === 0 ? 1 : Math.sin(Math.PI * t) / (Math.PI * t);
    const w = 0.5 + 0.5 * Math.cos((Math.PI * t) / (TAPS / 2 + 1));
    h[k] = sinc * w;
  }
  return h;
});

/** Sample peak and true peak in dBFS / dBTP. */
export function peaks({ channels }) {
  let sp = 0;
  for (const c of channels) for (let i = 0; i < c.length; i++) { const a = Math.abs(c[i]); if (a > sp) sp = a; }
  let tp = sp;
  const thresh = sp * 0.5;
  for (const c of channels) {
    for (let i = TAPS / 2; i + TAPS / 2 < c.length; i++) {
      if (Math.abs(c[i]) < thresh && Math.abs(c[i + 1]) < thresh) continue;
      for (const h of PHASES) {
        let v = 0;
        for (let k = 0; k < TAPS; k++) v += c[i - TAPS / 2 + 1 + k] * h[k];
        const a = Math.abs(v);
        if (a > tp) tp = a;
      }
    }
  }
  const db = (x) => (x > 0 ? 20 * Math.log10(x) : -Infinity);
  return { samplePeakDb: db(sp), truePeakDb: db(tp) };
}

// ---------- spectrum ----------
function fftInPlace(re, im) {
  const n = re.length;
  for (let i = 1, j = 0; i < n; i++) {
    let bit = n >> 1;
    for (; j & bit; bit >>= 1) j ^= bit;
    j ^= bit;
    if (i < j) { [re[i], re[j]] = [re[j], re[i]]; [im[i], im[j]] = [im[j], im[i]]; }
  }
  for (let len = 2; len <= n; len <<= 1) {
    const ang = (-2 * Math.PI) / len, wr = Math.cos(ang), wi = Math.sin(ang);
    for (let i = 0; i < n; i += len) {
      let cr = 1, ci = 0;
      for (let k = 0; k < len / 2; k++) {
        const a = i + k, b = a + len / 2;
        const tr = re[b] * cr - im[b] * ci, ti = re[b] * ci + im[b] * cr;
        re[b] = re[a] - tr; im[b] = im[a] - ti; re[a] += tr; im[a] += ti;
        const ncr = cr * wr - ci * wi; ci = cr * wi + ci * wr; cr = ncr;
      }
    }
  }
}

/** Low-band (60-250 Hz) share of spectral energy, other band shares, and mean spectral centroid (Hz). */
export function spectrum({ sampleRate: fs, channels }, { nfft = 4096, hop = 2048 } = {}) {
  const n = channels[0].length, mono = new Float32Array(n);
  for (const c of channels) for (let i = 0; i < n; i++) mono[i] += c[i] / channels.length;
  const win = new Float64Array(nfft).map((_, i) => 0.5 - 0.5 * Math.cos((2 * Math.PI * i) / nfft));
  const bins = nfft / 2 + 1, energy = new Float64Array(bins);
  const re = new Float64Array(nfft), im = new Float64Array(nfft);
  let centroidSum = 0, frames = 0;
  for (let s = 0; s + nfft <= n; s += hop) {
    for (let i = 0; i < nfft; i++) { re[i] = mono[s + i] * win[i]; im[i] = 0; }
    fftInPlace(re, im);
    let magSum = 0, wSum = 0;
    for (let k = 0; k < bins; k++) {
      const p = re[k] * re[k] + im[k] * im[k];
      energy[k] += p;
      const m = Math.sqrt(p), f = (k * fs) / nfft;
      magSum += m; wSum += m * f;
    }
    if (magSum > 1e-6) { centroidSum += wSum / magSum; frames++; }
  }
  const total = energy.reduce((a, b) => a + b, 0) || 1;
  const band = (lo, hi) => { let e = 0; for (let k = 0; k < bins; k++) { const f = (k * fs) / nfft; if (f >= lo && f < hi) e += energy[k]; } return e / total; };
  return {
    lowBandShare: round(band(60, 250), 3),
    subShare: round(band(0, 60), 3),
    presenceShare: round(band(2000, 6000), 3),
    airShare: round(band(6000, fs / 2 + 1), 3),
    centroidHz: frames ? Math.round(centroidSum / frames) : null,
  };
}

/** Everything the gate needs from a render. */
export function analyzeAudio(audio) {
  const { samplePeakDb, truePeakDb } = peaks(audio);
  return {
    durationSec: round(audio.channels[0].length / audio.sampleRate, 1),
    sampleRate: audio.sampleRate,
    lufs: round(integratedLoudness(audio), 1),
    samplePeakDb: round(samplePeakDb, 1),
    truePeakDb: round(truePeakDb, 1),
    ...spectrum(audio),
  };
}
