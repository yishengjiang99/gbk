// Feed view visualization drawers. Every mode draws one frame on the card's canvas from the same inputs (preview
// notes, playback clock, track colors/names, theme, optional analyser); LiveRoll owns the canvas, sizing and rAF loop.
// The piano drawer is the original issue #108 roll + spectrum overlay, unchanged.
import { VIZ, VIZ_PALETTE } from "./viz-constants.ts";
import type { VizMode } from "./viz-mode.ts";

/** [trackIndex, start 0..1000, length 0..1000, pitch] (piano-roll-preview.ts). */
export type PreviewNote = [number, number, number, number];
export type VizPal = Record<keyof typeof VIZ_PALETTE.light, string>;
export interface VizTheme extends VizPal { keyWhite: string; keyBlack: string; text: string; label: string; specFrom: string; specTo: string }
export const VIZ_THEME_EXTRA = {
  light: { keyWhite: "#f7f7f7", keyBlack: "#3a3f4a", text: "#16324a", label: "rgba(255,255,255,.82)", specFrom: "#39b2ef", specTo: "#ef3976" },
  dark: { keyWhite: "#c9d1d9", keyBlack: "#21262d", text: "#e6f0f8", label: "rgba(15,29,42,.82)", specFrom: "#4cbaf0", specTo: "#f25f90" },
} as const;

export interface VizFrame {
  notes: PreviewNote[]; lo: number; hi: number;
  /** Track colors by track index. */ colors: string[];
  /** Track display names by track index (may be shorter than colors or empty: old cached previews). */ trackNames: string[];
  timeSec: number; durationSec: number; playing: boolean;
  theme: VizTheme; analyser?: AnalyserNode | null; reducedMotion: boolean;
  W: number; H: number; dpr: number; nowMs: number;
  /** The song's hook (ms from the start), null when unknown. */ hookMs?: number | null;
  /** Real audio duration if this song has played before (paused cards), else null. */ knownDurationSec?: number | null;
}
export interface VizDrawer { draw(ctx: CanvasRenderingContext2D, f: VizFrame): void }

export const lighten = (hex: string, k: number) => { const h = hex.replace("#", ""); const n = h.length === 3 ? h.split("").map((c) => c + c).join("") : h.slice(0, 6); const c = [0, 2, 4].map((i) => parseInt(n.slice(i, i + 2), 16)); return `rgb(${c.map((x) => Math.round(x + (255 - x) * k)).join(",")})`; };
export const isBlack = (p: number) => [1, 3, 6, 8, 10].includes(p % 12);
const FALLBACK_COLOR = "#90a4ae";
const FONT = `"SF Mono",Menlo,Monaco,Consolas,"Liberation Mono",monospace`;

// ---------- piano (issue #108) ----------
interface RollInput { notes: PreviewNote[]; lo: number; hi: number; tracks: string[] }
// win/ph default to the playing window; the paused overview passes dur = win = 1, ph = 0 (whole song, no playhead).
export function drawRoll(ctx: CanvasRenderingContext2D, p: RollInput, t: number, dur: number, W: number, H: number, pal: VizPal, win: number = VIZ.windowSec, ph: number = VIZ.playheadFrac) {
  ctx.fillStyle = pal.bg; ctx.fillRect(0, 0, W, H);
  const ps = p.notes.map((n) => n[3]), pLo = ps.length ? Math.min(...ps) : p.lo, pHi = ps.length ? Math.max(...ps) : p.hi;
  const lo = pLo - VIZ.pitchPad, hi = Math.max(pHi + VIZ.pitchPad, lo + VIZ.minPitchSpan - 1), rows = hi - lo + 1, rh = H / rows;
  for (let q = lo; q <= hi; q++) if (isBlack(q)) { ctx.fillStyle = pal.row; ctx.fillRect(0, H - (q - lo + 1) * rh, W, rh); }
  const pps = W / win, hx = W * ph, u = dur / 1000; // preview units -> seconds
  for (const [tr, s, l, pitch] of p.notes) {
    const t0 = s * u, t1 = (s + l) * u, x0 = hx + (t0 - t) * pps, x1 = hx + (t1 - t) * pps;
    if (x1 < 0 || x0 > W) continue;
    const on = t0 <= t && t1 > t, col = p.tracks[tr] ?? FALLBACK_COLOR, y = H - (pitch - lo + 1) * rh + VIZ.noteGapPx / 2;
    const w = Math.max(VIZ.minNoteW, x1 - x0 - VIZ.noteGapPx), h = Math.max(VIZ.minNoteH, rh - VIZ.noteGapPx);
    ctx.globalAlpha = on ? 1 : t1 <= t ? VIZ.pastAlpha : VIZ.upcomingAlpha;
    ctx.fillStyle = on ? lighten(col, VIZ.activeLighten) : col; ctx.fillRect(x0, y, w, h);
    if (on) { ctx.strokeStyle = pal.head; ctx.lineWidth = 1; ctx.strokeRect(x0 + 0.5, y + 0.5, w - 1, h - 1); }
  }
  ctx.globalAlpha = 1; if (ph > 0) { ctx.fillStyle = pal.head; ctx.fillRect(Math.round(hx) - 1, 0, 2, H); }
}

/** Piano roll + log-spaced spectrum bars + waveform overlaid on the bottom 38% (stateful: bar decay). */
export function createPianoDrawer(): VizDrawer {
  const levels = new Float32Array(VIZ.bars); let freq: Uint8Array<ArrayBuffer> | null = null; let wave: Float32Array<ArrayBuffer> | null = null;
  let last = performance.now();
  return {
    draw(ctx, f) {
      const { W, H, theme: pal } = f; const p = { notes: f.notes, lo: f.lo, hi: f.hi, tracks: f.colors };
      const sH = Math.round(H * VIZ.overlayFrac), mid = H - sH / 2;
      if (!f.playing) { // paused: whole-song overview at full height + faint idle line
        ctx.save(); drawRoll(ctx, p, 0, 1, W, H, pal, 1, 0); ctx.restore();
        ctx.globalAlpha = VIZ.idleAlpha; ctx.fillStyle = pal.dim; ctx.fillRect(0, Math.round(mid), W, 1); ctx.globalAlpha = 1; return;
      }
      const analyser = f.analyser ?? null;
      ctx.save(); drawRoll(ctx, p, f.timeSec, f.durationSec, W, H, pal); ctx.restore();
      const dt = Math.min(100, f.nowMs - last); last = f.nowMs; const fall = Math.exp(-dt / VIZ.decayMs);
      if (analyser) {
        if (!freq || freq.length !== analyser.frequencyBinCount) freq = new Uint8Array(analyser.frequencyBinCount);
        if (!wave || wave.length !== analyser.fftSize) wave = new Float32Array(analyser.fftSize);
        analyser.getByteFrequencyData(freq); analyser.getFloatTimeDomainData(wave);
        const ny = analyser.context.sampleRate / 2, n = freq.length;
        for (let b = 0; b < VIZ.bars; b++) {
          const f0 = VIZ.fMin * Math.pow(VIZ.fMax / VIZ.fMin, b / VIZ.bars), f1 = VIZ.fMin * Math.pow(VIZ.fMax / VIZ.fMin, (b + 1) / VIZ.bars);
          const i0 = Math.min(n - 1, Math.floor((f0 / ny) * n)), i1 = Math.min(n, Math.max(i0 + 1, Math.ceil((f1 / ny) * n)));
          let m = 0; for (let i = i0; i < i1; i++) m = Math.max(m, freq[i]); const v = m / 255;
          levels[b] = v >= levels[b] ? v : levels[b] * fall;
        }
      } else for (let b = 0; b < VIZ.bars; b++) levels[b] *= fall;
      const bw = W / VIZ.bars; ctx.fillStyle = analyser ? pal.bar : pal.dim; ctx.globalAlpha = VIZ.barAlpha;
      for (let b = 0; b < VIZ.bars; b++) { const h = Math.max(1, levels[b] * (sH - 4)); ctx.fillRect(b * bw + 1, H - h, Math.max(1, bw - 2), h); }
      ctx.globalAlpha = VIZ.waveAlpha; ctx.strokeStyle = analyser ? pal.wave : pal.dim; ctx.lineWidth = Math.max(1, H / 200); ctx.beginPath();
      for (let k = 0; k < VIZ.waveSamples; k++) { const s = wave && analyser ? wave[Math.floor((k / VIZ.waveSamples) * wave.length)] : 0; const x = (k / (VIZ.waveSamples - 1)) * W, y = mid - s * (sH / 2 - 2); if (k) ctx.lineTo(x, y); else ctx.moveTo(x, y); }
      ctx.stroke(); ctx.globalAlpha = 1;
    },
  };
}

// ---------- falling (Synthesia-style) ----------
export const FALL = {
  fallSec: 2.0,        // a note takes 2 s to fall from the top of the card to the keyboard
  keyboardFrac: 0.18,  // keyboard height, bottom of the card
  pitchPad: 1, minSpan: 25, // at least two octaves of keys
  blackW: 0.62, blackH: 0.62, // black key width (of a white key) and height (of the keyboard)
  upcomingAlpha: 0.9, litLighten: 0.25, noteInsetPx: 1,
} as const;

/** Keyboard range: the song's pitch span plus a key of padding, at least FALL.minSpan keys, ends snapped to white keys. */
export function keyboardRange(pitches: number[]): { lo: number; hi: number } {
  let lo = pitches.length ? Math.min(...pitches) : 60, hi = pitches.length ? Math.max(...pitches) : 72;
  lo -= FALL.pitchPad; hi += FALL.pitchPad;
  const short = FALL.minSpan - (hi - lo + 1);
  if (short > 0) { lo -= Math.floor(short / 2); hi += Math.ceil(short / 2); }
  if (lo < 0) { hi -= lo; lo = 0; } if (hi > 127) { lo = Math.max(0, lo - (hi - 127)); hi = 127; }
  while (lo > 0 && isBlack(lo)) lo--; while (hi < 127 && isBlack(hi)) hi++;
  return { lo, hi };
}
export function whiteKeyCount(lo: number, hi: number): number { let n = 0; for (let p = lo; p <= hi; p++) if (!isBlack(p)) n++; return n; }
/** Index of the white key at or just below p, counting from lo (lo is white). */
export function whiteIndex(p: number, lo: number): number { let n = -1; for (let q = lo; q <= p; q++) if (!isBlack(q)) n++; return n; }
/** Horizontal extent of a key: white keys tile the width; a black key straddles the boundary after its white neighbour. */
export function keyRect(p: number, lo: number, hi: number, W: number): { x: number; w: number; black: boolean } {
  const ww = W / whiteKeyCount(lo, hi), black = isBlack(p), i = whiteIndex(p, lo);
  return black ? { x: (i + 1) * ww - (ww * FALL.blackW) / 2, w: ww * FALL.blackW, black } : { x: i * ww, w: ww, black };
}
/** y (canvas px) of a moment `at` seconds while the clock reads t: at == t sits on the keyboard (fallH), at == t + fallSec at the top (0). */
export const fallY = (at: number, t: number, fallH: number, fallSec: number = FALL.fallSec) => fallH * (1 - (at - t) / fallSec);
export const keyboardHeight = (H: number) => Math.round(H * FALL.keyboardFrac);

export function createFallingDrawer(): VizDrawer {
  return {
    draw(ctx, f) {
      const { W, H, theme } = f; const kh = keyboardHeight(H), fh = H - kh;
      const { lo, hi } = keyboardRange(f.notes.map((n) => n[3]));
      // Paused: the whole song stacked above the keyboard (like the piano roll's overview); nothing lit.
      const t = f.playing ? f.timeSec : 0, dur = f.playing ? f.durationSec : 1, span = f.playing ? FALL.fallSec : 1, u = dur / 1000;
      ctx.fillStyle = theme.bg; ctx.fillRect(0, 0, W, H);
      const ww = W / whiteKeyCount(lo, hi);
      ctx.fillStyle = theme.grid; // guide line at every C
      for (let p = lo; p <= hi; p++) if (p % 12 === 0) ctx.fillRect(Math.round(whiteIndex(p, lo) * ww), 0, 1, fh);
      const lit = new Map<number, string>();
      for (const [tr, s, l, pitch] of f.notes) {
        const t0 = s * u, t1 = (s + l) * u, col = f.colors[tr] ?? FALLBACK_COLOR;
        const on = f.playing && t0 <= t && t1 > t; if (on) lit.set(pitch, col);
        if (f.reducedMotion && f.playing) continue; // static current state: keys only (columns below)
        if (t1 < t || t0 > t + span) continue;
        const yb = Math.min(fh, fallY(t0, t, fh, span)), yt = Math.max(0, fallY(t1, t, fh, span)); if (yb <= yt) continue;
        const k = keyRect(pitch, lo, hi, W), ins = FALL.noteInsetPx * f.dpr;
        ctx.globalAlpha = on ? 1 : FALL.upcomingAlpha; ctx.fillStyle = on ? lighten(col, VIZ.activeLighten) : col;
        ctx.fillRect(k.x + ins, yt, Math.max(1, k.w - 2 * ins), Math.max(VIZ.minNoteH, yb - yt - ins));
      }
      if (f.reducedMotion && f.playing) for (const [pitch, col] of lit) { const k = keyRect(pitch, lo, hi, W); ctx.globalAlpha = 0.28; ctx.fillStyle = col; ctx.fillRect(k.x + 1, 0, Math.max(1, k.w - 2), fh); }
      ctx.globalAlpha = 1;
      // keyboard: white keys, then black keys on top; lit keys take the sounding note's track color
      for (let p = lo; p <= hi; p++) if (!isBlack(p)) {
        const k = keyRect(p, lo, hi, W); const c = lit.get(p);
        ctx.fillStyle = c ? lighten(c, FALL.litLighten) : theme.keyWhite; ctx.fillRect(k.x, fh, k.w, kh);
        ctx.fillStyle = theme.grid; ctx.fillRect(Math.round(k.x), fh, 1, kh);
      }
      for (let p = lo; p <= hi; p++) if (isBlack(p)) {
        const k = keyRect(p, lo, hi, W); const c = lit.get(p);
        ctx.fillStyle = c ?? theme.keyBlack; ctx.fillRect(k.x, fh, k.w, kh * FALL.blackH);
      }
      ctx.fillStyle = theme.head; ctx.fillRect(0, fh - 1, W, 2); // the hit line
    },
  };
}

// ---------- lanes ----------
export const LANES = {
  padPx: 8, gapPx: 4, labelPx: 12, accentPx: 4,
  windowSec: 4, playheadFrac: 0.25, // same window as the piano roll
  pulseSec: 0.35, // a note's pulse decays with this time constant from its start
  restAlpha: 0.08, pulseAlpha: 0.32, minPitchSpan: 6,
} as const;
/** Display name for track i: its own name, else "Track N" (old cached previews carry no names). */
export const laneName = (names: readonly string[] | undefined, i: number) => (names?.[i] ?? "").trim() || `Track ${i + 1}`;
/** Track indices that get a lane: tracks with notes, in track order. */
export function laneTracks(notes: readonly PreviewNote[]): number[] { return [...new Set(notes.map((n) => n[0]))].sort((a, b) => a - b); }
/** Equal-height rows filling H with outer padding and gaps (canvas px). */
export function laneRows(n: number, H: number, dpr = 1): { y: number; h: number }[] {
  if (n <= 0) return [];
  const pad = LANES.padPx * dpr, gap = LANES.gapPx * dpr, h = Math.max(1, (H - 2 * pad - (n - 1) * gap) / n);
  return Array.from({ length: n }, (_, i) => ({ y: pad + i * (h + gap), h }));
}
/** Lane level 0..1 from that track's sounding notes (never the mixed analyser): a fresh note hits 1 and decays to a
 *  0.35 floor while it holds; reduced motion is a steady 1 while anything sounds. */
export function laneLevel(notes: readonly PreviewNote[], track: number, t: number, durationSec: number, reducedMotion: boolean): number {
  const u = durationSec / 1000; let m = 0;
  for (const [tr, s, l] of notes) {
    if (tr !== track) continue; const t0 = s * u, t1 = (s + l) * u; if (!(t0 <= t && t1 > t)) continue;
    if (reducedMotion) return 1;
    m = Math.max(m, 0.35 + 0.65 * Math.exp(-(t - t0) / LANES.pulseSec));
  }
  return m;
}

export function createLanesDrawer(): VizDrawer {
  return {
    draw(ctx, f) {
      const { W, H, theme, dpr } = f;
      ctx.fillStyle = theme.bg; ctx.fillRect(0, 0, W, H);
      const tracks = laneTracks(f.notes), rows = laneRows(tracks.length, H, dpr);
      const t = f.playing ? f.timeSec : 0, dur = f.playing ? f.durationSec : 1, win = f.playing ? LANES.windowSec : 1, ph = f.playing ? LANES.playheadFrac : 0;
      const pps = W / win, hx = W * ph, u = dur / 1000;
      const range = new Map<number, [number, number]>();
      for (const [tr, , , p] of f.notes) { const r = range.get(tr); if (r) { r[0] = Math.min(r[0], p); r[1] = Math.max(r[1], p); } else range.set(tr, [p, p]); }
      tracks.forEach((tr, i) => {
        const { y, h } = rows[i], col = f.colors[tr] ?? FALLBACK_COLOR;
        const level = f.playing ? laneLevel(f.notes, tr, t, dur, f.reducedMotion) : 0;
        ctx.fillStyle = theme.row; ctx.fillRect(0, y, W, h);
        ctx.globalAlpha = LANES.restAlpha + LANES.pulseAlpha * level; ctx.fillStyle = col; ctx.fillRect(0, y, W, h);
        ctx.globalAlpha = 0.45 + 0.55 * level; ctx.fillRect(0, y, LANES.accentPx * dpr, h); ctx.globalAlpha = 1;
        const [pLo, pHi0] = range.get(tr)!; const pHi = Math.max(pHi0, pLo + LANES.minPitchSpan - 1), rh = (h - 4 * dpr) / (pHi - pLo + 1);
        for (const [ntr, s, l, pitch] of f.notes) {
          if (ntr !== tr) continue;
          const t0 = s * u, t1 = (s + l) * u, x0 = hx + (t0 - t) * pps, x1 = hx + (t1 - t) * pps; if (x1 < 0 || x0 > W) continue;
          const on = f.playing && t0 <= t && t1 > t;
          ctx.globalAlpha = on ? 1 : f.playing && t1 <= t ? VIZ.pastAlpha : VIZ.upcomingAlpha;
          ctx.fillStyle = on ? lighten(col, VIZ.activeLighten) : col;
          ctx.fillRect(x0, y + 2 * dpr + (pHi - pitch) * rh, Math.max(VIZ.minNoteW, x1 - x0 - VIZ.noteGapPx), Math.max(VIZ.minNoteH, rh - VIZ.noteGapPx));
        }
        ctx.globalAlpha = 1;
        // label: canvas text only (track names are user content; never HTML)
        const fs = Math.round(Math.min(LANES.labelPx * dpr, Math.max(8 * dpr, h * 0.5))); ctx.font = `600 ${fs}px ${FONT}`; ctx.textBaseline = "top";
        const name = laneName(f.trackNames, tr), lx = (LANES.accentPx + 6) * dpr, ly = y + 3 * dpr, tw = Math.min(ctx.measureText(name).width, W * 0.6);
        ctx.fillStyle = theme.label; ctx.fillRect(lx - 3 * dpr, ly - 2 * dpr, tw + 6 * dpr, fs + 4 * dpr);
        ctx.fillStyle = theme.text; ctx.fillText(name, lx, ly, W * 0.6);
      });
      if (ph > 0) { ctx.fillStyle = theme.head; ctx.fillRect(Math.round(hx) - 1, 0, 2, H); }
    },
  };
}

// ---------- waveform (full card) ----------
export const WAVE = {
  stripTopPx: 12, stripPx: 4, markerW: 3, markerOverPx: 5, // timeline strip at the top with the hook marker
  barsTopFrac: 0.12, barAlpha: 0.85, idleAlpha: 0.35,
  waveMidFrac: 0.56, waveAmpFrac: 0.26, lineW: 2,
  calmAttackMs: 140, calmDecayMs: 700, calmWaveLerp: 0.15, // reduced motion: slow, smooth, never flashing
  noteDecaySec: 0.3, // note-driven fallback (no analyser): a note's bar decays to 0.4 with this time constant
} as const;
/** x (canvas px) of the hook marker on the timeline strip; null when the hook or the duration is unknown. */
export function hookMarkerX(hookMs: number | null | undefined, durationSec: number | null | undefined, W: number): number | null {
  if (hookMs == null || !Number.isFinite(hookMs) || !durationSec || !(durationSec > 0)) return null;
  return Math.min(1, Math.max(0, hookMs / 1000 / durationSec)) * W;
}
/** Which of the 48 log-spaced bars (VIZ.fMin..fMax) a MIDI pitch's fundamental falls in. */
export function pitchToBar(p: number, bars: number = VIZ.bars): number {
  const f = 440 * Math.pow(2, (p - 69) / 12);
  return Math.max(0, Math.min(bars - 1, Math.floor((bars * Math.log(f / VIZ.fMin)) / Math.log(VIZ.fMax / VIZ.fMin))));
}
/** Bar levels from sounding notes, for when there is no analyser (and for the paused overview's shape). */
export function noteBarLevels(notes: readonly PreviewNote[], t: number, durationSec: number, bars: number = VIZ.bars): Float32Array {
  const out = new Float32Array(bars), u = durationSec / 1000;
  for (const [, s, l, p] of notes) {
    const t0 = s * u, t1 = (s + l) * u; if (!(t0 <= t && t1 > t)) continue;
    const v = 0.4 + 0.6 * Math.exp(-(t - t0) / WAVE.noteDecaySec), b = pitchToBar(p, bars);
    out[b] = Math.max(out[b], v); if (b > 0) out[b - 1] = Math.max(out[b - 1], v * 0.5); if (b < bars - 1) out[b + 1] = Math.max(out[b + 1], v * 0.5);
  }
  return out;
}

export function createWaveformDrawer(): VizDrawer {
  const levels = new Float32Array(VIZ.bars), shown = new Float32Array(VIZ.waveSamples);
  let freq: Uint8Array<ArrayBuffer> | null = null; let wave: Float32Array<ArrayBuffer> | null = null; let last = performance.now();
  return {
    draw(ctx, f) {
      const { W, H, dpr, theme } = f; const rm = f.reducedMotion;
      ctx.fillStyle = theme.bg; ctx.fillRect(0, 0, W, H);
      const top = Math.round(H * WAVE.barsTopFrac), areaH = H - top, mid = Math.round(H * WAVE.waveMidFrac), amp = H * WAVE.waveAmpFrac;
      const dt = Math.min(100, f.nowMs - last); last = f.nowMs;
      let target: Float32Array;
      if (!f.playing) { // paused: the song's pitch spread as a faint silhouette
        target = new Float32Array(VIZ.bars); for (const n of f.notes) target[pitchToBar(n[3])] += 1;
        const m = Math.max(1, ...target); for (let b = 0; b < VIZ.bars; b++) target[b] = 0.15 + 0.6 * (target[b] / m) * (target[b] > 0 ? 1 : 0);
        levels.set(target); shown.fill(0);
      } else {
        const an = f.analyser ?? null;
        if (an) {
          if (!freq || freq.length !== an.frequencyBinCount) freq = new Uint8Array(an.frequencyBinCount);
          if (!wave || wave.length !== an.fftSize) wave = new Float32Array(an.fftSize);
          an.getByteFrequencyData(freq); an.getFloatTimeDomainData(wave);
          const ny = an.context.sampleRate / 2, n = freq.length; target = new Float32Array(VIZ.bars);
          for (let b = 0; b < VIZ.bars; b++) {
            const f0 = VIZ.fMin * Math.pow(VIZ.fMax / VIZ.fMin, b / VIZ.bars), f1 = VIZ.fMin * Math.pow(VIZ.fMax / VIZ.fMin, (b + 1) / VIZ.bars);
            const i0 = Math.min(n - 1, Math.floor((f0 / ny) * n)), i1 = Math.min(n, Math.max(i0 + 1, Math.ceil((f1 / ny) * n)));
            let m = 0; for (let i = i0; i < i1; i++) m = Math.max(m, freq[i]); target[b] = m / 255;
          }
        } else target = noteBarLevels(f.notes, f.timeSec, f.durationSec);
        const up = rm ? 1 - Math.exp(-dt / WAVE.calmAttackMs) : 1, down = Math.exp(-dt / (rm ? WAVE.calmDecayMs : VIZ.decayMs));
        for (let b = 0; b < VIZ.bars; b++) levels[b] = target[b] >= levels[b] ? levels[b] + (target[b] - levels[b]) * up : levels[b] * down;
        // waveform: the analyser's, else a calm sum of the sounding pitches
        const u = f.durationSec / 1000, on = an ? [] : f.notes.filter(([, s, l]) => s * u <= f.timeSec && (s + l) * u > f.timeSec).slice(0, 6);
        const phase = rm ? 0 : f.timeSec * Math.PI;
        for (let k = 0; k < VIZ.waveSamples; k++) {
          let v = 0;
          if (an && wave) v = wave[Math.floor((k / VIZ.waveSamples) * wave.length)];
          else if (on.length) { const x = k / (VIZ.waveSamples - 1); for (const n of on) v += Math.sin(2 * Math.PI * (2 + (n[3] % 24) / 3) * x + phase); v = (v / on.length) * 0.5; }
          shown[k] = rm ? shown[k] + (v - shown[k]) * WAVE.calmWaveLerp : v;
        }
      }
      // bars: full card, spectrum gradient
      const g = ctx.createLinearGradient(0, H, 0, top); g.addColorStop(0, theme.specFrom); g.addColorStop(1, theme.specTo);
      const bw = W / VIZ.bars; ctx.fillStyle = g; ctx.globalAlpha = f.playing ? WAVE.barAlpha : WAVE.idleAlpha;
      for (let b = 0; b < VIZ.bars; b++) { const h = Math.max(dpr, levels[b] * (areaH - 4 * dpr)); ctx.fillRect(b * bw + dpr, H - h, Math.max(1, bw - 2 * dpr), h); }
      ctx.globalAlpha = 1; ctx.strokeStyle = f.playing ? theme.wave : theme.dim; ctx.lineWidth = WAVE.lineW * dpr; ctx.beginPath();
      for (let k = 0; k < VIZ.waveSamples; k++) { const x = (k / (VIZ.waveSamples - 1)) * W, y = mid - shown[k] * amp; if (k) ctx.lineTo(x, y); else ctx.moveTo(x, y); }
      ctx.stroke();
      // timeline strip: progress + hook marker
      const sy = WAVE.stripTopPx * dpr, sh = WAVE.stripPx * dpr, dur = f.knownDurationSec ?? null; // only a real duration places the hook
      ctx.fillStyle = theme.grid; ctx.fillRect(0, sy, W, sh);
      if (f.playing && dur) { ctx.fillStyle = theme.bar; ctx.fillRect(0, sy, Math.min(1, f.timeSec / dur) * W, sh); }
      const hx = hookMarkerX(f.hookMs, dur, W);
      if (hx != null) { const mw = WAVE.markerW * dpr, o = WAVE.markerOverPx * dpr; ctx.fillStyle = theme.head; ctx.fillRect(Math.min(W - mw, Math.max(0, hx - mw / 2)), sy - o, mw, sh + 2 * o); }
    },
  };
}

// ---------- radial (circle of fifths) ----------
export const FIFTHS = ["C", "G", "D", "A", "E", "B", "F#", "C#", "G#", "D#", "A#", "F"] as const;
export const RADIAL = { railPx: 72, cyFrac: 0.47, rFrac: 0.34, nodeFrac: 0.085, bloomSec: 0.35, bloomK: 0.9, releaseSec: 0.5 } as const;
/** Position of pitch class pc on the circle of fifths (C = 0, G = 1, … F = 11). */
export const fifthsIndex = (p: number) => ((((p % 12) + 12) % 12) * 7) % 12;
/** Angle (radians, canvas coords): C at 12 o'clock, clockwise by fifths, 30° apart. */
export const fifthsAngle = (p: number) => -Math.PI / 2 + (fifthsIndex(p) * Math.PI) / 6;
/** Circle centered in the part of the card left of the action rail (railPx css px on the right). */
export function radialLayout(W: number, H: number, dpr = 1) { const uw = Math.max(W * 0.6, W - RADIAL.railPx * dpr); return { cx: uw / 2, cy: H * RADIAL.cyFrac, r: Math.min(uw, H) * RADIAL.rFrac }; }
export function nodePos(p: number, l: { cx: number; cy: number; r: number }, k = 1) { const a = fifthsAngle(p); return { x: l.cx + Math.cos(a) * l.r * k, y: l.cy + Math.sin(a) * l.r * k }; }
/** Bloom scale for a node whose latest note started `age` s ago (reduced motion: a steady highlight). */
export const bloomScale = (age: number, reducedMotion: boolean) => (reducedMotion ? 1.3 : 1.3 + RADIAL.bloomK * Math.exp(-Math.max(0, age) / RADIAL.bloomSec));

export function createRadialDrawer(): VizDrawer {
  return {
    draw(ctx, f) {
      const { W, H, dpr, theme } = f; const L = radialLayout(W, H, dpr), base = L.r * RADIAL.nodeFrac * 2.4;
      ctx.fillStyle = theme.bg; ctx.fillRect(0, 0, W, H);
      ctx.strokeStyle = theme.grid; ctx.lineWidth = 2 * dpr; ctx.beginPath(); ctx.arc(L.cx, L.cy, L.r, 0, Math.PI * 2); ctx.stroke();
      const t = f.timeSec, u = f.durationSec / 1000;
      // pitch class -> { color, onset } of its latest sounding note; recently released ones fade (not under reduced motion)
      const on = new Map<number, { col: string; t0: number }>(), rel = new Map<number, { col: string; a: number }>();
      const count = new Array(12).fill(0) as number[];
      for (const [tr, s, l, p] of f.notes) {
        const pc = ((p % 12) + 12) % 12; count[pc]++;
        if (!f.playing) continue;
        const t0 = s * u, t1 = (s + l) * u, col = f.colors[tr] ?? FALLBACK_COLOR;
        if (t0 <= t && t1 > t) { const c = on.get(pc); if (!c || t0 > c.t0) on.set(pc, { col, t0 }); }
        else if (!f.reducedMotion && t1 <= t && t - t1 < RADIAL.releaseSec) { const a = 1 - (t - t1) / RADIAL.releaseSec; if ((rel.get(pc)?.a ?? 0) < a) rel.set(pc, { col, a }); }
      }
      // chord shape: polygon through the sounding pitch classes in circle order
      const shape = f.playing ? [...on.keys()] : (() => { const m = Math.max(1, ...count); return count.map((c, pc) => (c >= m * 0.5 ? pc : -1)).filter((pc) => pc >= 0); })();
      if (shape.length >= 2) {
        const pts = shape.sort((a, b) => fifthsIndex(a) - fifthsIndex(b)).map((pc) => nodePos(pc, L));
        const latest = f.playing ? [...on.values()].sort((a, b) => b.t0 - a.t0)[0].col : theme.head;
        ctx.beginPath(); pts.forEach((q, i) => (i ? ctx.lineTo(q.x, q.y) : ctx.moveTo(q.x, q.y))); ctx.closePath();
        ctx.globalAlpha = 0.18; ctx.fillStyle = latest; ctx.fill(); ctx.globalAlpha = 0.75; ctx.strokeStyle = latest; ctx.lineWidth = 2 * dpr; ctx.stroke(); ctx.globalAlpha = 1;
      }
      const fs = Math.round(Math.max(10 * dpr, Math.min(14 * dpr, base * 0.7))); ctx.font = `600 ${fs}px ${FONT}`; ctx.textAlign = "center"; ctx.textBaseline = "middle";
      const maxCount = Math.max(1, ...count);
      for (let pc = 0; pc < 12; pc++) {
        const q = nodePos(pc, L), o = on.get(pc), r0 = rel.get(pc);
        ctx.fillStyle = theme.row; ctx.beginPath(); ctx.arc(q.x, q.y, base, 0, Math.PI * 2); ctx.fill();
        ctx.strokeStyle = theme.grid; ctx.lineWidth = dpr; ctx.stroke();
        if (o) {
          const k = bloomScale(t - o.t0, f.reducedMotion);
          if (!f.reducedMotion) { ctx.globalAlpha = 0.22; ctx.fillStyle = o.col; ctx.beginPath(); ctx.arc(q.x, q.y, base * k * 1.5, 0, Math.PI * 2); ctx.fill(); }
          ctx.globalAlpha = 1; ctx.fillStyle = o.col; ctx.beginPath(); ctx.arc(q.x, q.y, base * k, 0, Math.PI * 2); ctx.fill();
          ctx.strokeStyle = theme.head; ctx.lineWidth = 1.5 * dpr; ctx.stroke();
        } else if (r0) { ctx.globalAlpha = 0.6 * r0.a; ctx.fillStyle = r0.col; ctx.beginPath(); ctx.arc(q.x, q.y, base * (1 + 0.3 * r0.a), 0, Math.PI * 2); ctx.fill(); ctx.globalAlpha = 1; }
        else if (!f.playing && count[pc]) { ctx.globalAlpha = 0.25 + 0.55 * (count[pc] / maxCount); ctx.fillStyle = theme.bar; ctx.beginPath(); ctx.arc(q.x, q.y, base * (0.6 + 0.5 * (count[pc] / maxCount)), 0, Math.PI * 2); ctx.fill(); ctx.globalAlpha = 1; }
        ctx.globalAlpha = 1; ctx.fillStyle = o ? theme.text : theme.dim; ctx.fillText(FIFTHS[fifthsIndex(pc)], q.x, q.y); // label on the node
      }
      ctx.textAlign = "start"; ctx.textBaseline = "alphabetic";
    },
  };
}

// ---------- particles ----------
export const PARTICLES = { max: 200, lifeSec: 2.4, riseFrac: 0.45, driftFrac: 0.08, baseR: 5, maxR: 11, backlogSec: 0.5, spawnY: [0.7, 0.9] as const, xLo: 0.08, xHi: 0.76 /* left of the action rail */, staticAlpha: 0.85 } as const;
/** Positions are normalized (0..1 of the canvas); a particle's position is a pure function of its age. */
export interface Orb { x0: number; y0: number; vx: number; vy: number; r: number; color: string; born: number }
const hash = (i: number) => { const v = Math.sin(i * 12.9898 + 78.233) * 43758.5453; return v - Math.floor(v); };
/** Where note i (pitch p) appears: x by pitch across lo..hi, y jittered in the lower band. */
export function orbHome(i: number, p: number, lo: number, hi: number) {
  const span = Math.max(1, hi - lo), x = PARTICLES.xLo + (PARTICLES.xHi - PARTICLES.xLo) * Math.min(1, Math.max(0, (p - lo) / span));
  return { x, y: PARTICLES.spawnY[0] + (PARTICLES.spawnY[1] - PARTICLES.spawnY[0]) * hash(i) };
}
/** Spawn one orb per note-on in (prevT, t]; a jump (seek, first frame, stall over backlogSec) spawns nothing. Keeps the newest `max`. */
export function spawnOrbs(orbs: Orb[], notes: readonly PreviewNote[], prevT: number | null, t: number, durationSec: number, nowSec: number, colors: readonly string[], lo: number, hi: number): Orb[] {
  if (prevT == null || t <= prevT || t - prevT > PARTICLES.backlogSec) return orbs;
  const u = durationSec / 1000;
  notes.forEach(([tr, s, l, p], i) => {
    const t0 = s * u; if (!(t0 > prevT && t0 <= t)) return;
    const h = orbHome(i, p, lo, hi);
    orbs.push({ x0: h.x, y0: h.y, vx: (hash(i + 7) - 0.5) * 2 * PARTICLES.driftFrac, vy: -PARTICLES.riseFrac, r: Math.min(PARTICLES.maxR, PARTICLES.baseR + l * u * 2), color: colors[tr] ?? FALLBACK_COLOR, born: nowSec });
  });
  if (orbs.length > PARTICLES.max) orbs.splice(0, orbs.length - PARTICLES.max);
  return orbs;
}
/** Drop orbs older than lifeSec. */
export function liveOrbs(orbs: Orb[], nowSec: number): Orb[] { return orbs.filter((o) => nowSec - o.born < PARTICLES.lifeSec); }
/** Normalized position and alpha of an orb at age a (s): drifts up/sideways, fades out linearly over lifeSec. */
export function orbAt(o: Orb, a: number) { const k = Math.min(1, Math.max(0, a / PARTICLES.lifeSec)); return { x: o.x0 + o.vx * k, y: o.y0 + o.vy * k, alpha: 1 - k, scale: 1 + 0.4 * k }; }

export function createParticlesDrawer(): VizDrawer {
  let orbs: Orb[] = []; let prevT: number | null = null;
  return {
    draw(ctx, f) {
      const { W, H, dpr, theme } = f; const now = f.nowMs / 1000;
      ctx.fillStyle = theme.bg; ctx.fillRect(0, 0, W, H);
      const ps = f.notes.map((n) => n[3]), lo = ps.length ? Math.min(...ps) : f.lo, hi = ps.length ? Math.max(...ps) : f.hi;
      const dot = (x: number, y: number, r: number, col: string, a: number, glow: boolean) => {
        if (glow) { ctx.globalAlpha = a * 0.25; ctx.fillStyle = col; ctx.beginPath(); ctx.arc(x, y, r * 2.2, 0, Math.PI * 2); ctx.fill(); }
        ctx.globalAlpha = a; ctx.fillStyle = col; ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fill();
      };
      if (!f.playing) { // paused: the song as a still constellation (x = time, y = pitch)
        orbs = []; prevT = null; const span = Math.max(1, hi - lo), step = Math.max(1, Math.ceil(f.notes.length / 600));
        for (let i = 0; i < f.notes.length; i += step) { const [tr, s, , p] = f.notes[i]; dot((0.04 + 0.74 * (s / 1000)) * W, (0.88 - 0.76 * ((p - lo) / span)) * H, 2.5 * dpr, f.colors[tr] ?? FALLBACK_COLOR, 0.55, false); }
        ctx.globalAlpha = 1; return;
      }
      if (f.reducedMotion) { // no drift: the sounding notes as static dots at their home positions
        orbs = []; prevT = f.timeSec; const u = f.durationSec / 1000;
        f.notes.forEach(([tr, s, l, p], i) => { if (!(s * u <= f.timeSec && (s + l) * u > f.timeSec)) return; const h = orbHome(i, p, lo, hi); dot(h.x * W, h.y * H, PARTICLES.baseR * 1.4 * dpr, f.colors[tr] ?? FALLBACK_COLOR, PARTICLES.staticAlpha, false); });
        ctx.globalAlpha = 1; return;
      }
      orbs = liveOrbs(spawnOrbs(orbs, f.notes, prevT, f.timeSec, f.durationSec, now, f.colors, lo, hi), now); prevT = f.timeSec;
      for (const o of orbs) { const q = orbAt(o, now - o.born); dot(q.x * W, q.y * H, o.r * q.scale * dpr, o.color, q.alpha, true); }
      ctx.globalAlpha = 1;
    },
  };
}

const FACTORIES: Record<VizMode, () => VizDrawer> = { piano: createPianoDrawer, falling: createFallingDrawer, waveform: createWaveformDrawer, lanes: createLanesDrawer, radial: createRadialDrawer, particles: createParticlesDrawer };
/** A fresh drawer for the mode. */
export const createDrawer = (m: VizMode): VizDrawer => (FACTORIES[m] ?? createPianoDrawer)();
export const VIZ_ARIA: Record<VizMode, string> = { piano: "piano-roll and spectrum", falling: "falling notes", waveform: "waveform and spectrum", lanes: "instrument lanes", radial: "circle of fifths", particles: "note particles" };
