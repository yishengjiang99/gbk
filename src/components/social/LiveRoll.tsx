// Feed now-playing card visualization (issue #108 + the feed view visualization modes). One canvas per card; the
// selected mode's drawer (viz-drawers.ts) paints each frame. Piano mode is the original roll: whole song when paused,
// windowed roll under a fixed playhead when playing, spectrum bars + waveform from the feed AnalyserNode on the bottom
// 38%. Only the playing card runs a rAF loop, and only while on screen.
// Constants are shared with GBK iOS; keep them in sync with issue #108.
import { useEffect, useRef } from "react";
import type { PianoRollPreview } from "../../agent/piano-roll-preview.ts";
import { VIZ, VIZ_PALETTE as DEF } from "./viz-constants.ts";
import { VIZ_ARIA, VIZ_THEME_EXTRA, createDrawer, type VizTheme } from "./viz-drawers.ts";
import { DEFAULT_VIZ_MODE, type VizMode } from "./viz-mode.ts";
export { VIZ };
export { drawRoll } from "./viz-drawers.ts";

function palette(el: Element): VizTheme {
  const dark = matchMedia("(prefers-color-scheme: dark)").matches; const d = dark ? DEF.dark : DEF.light; const x = dark ? VIZ_THEME_EXTRA.dark : VIZ_THEME_EXTRA.light;
  const cs = getComputedStyle(el); const v = (k: string, f: string) => cs.getPropertyValue(k).trim() || f;
  return { bg: v("--viz-bg", d.bg), grid: v("--viz-grid", d.grid), row: v("--viz-row", d.row), head: v("--viz-head", d.head), bar: v("--viz-bar", d.bar), wave: v("--viz-wave", d.wave), dim: v("--viz-dim", d.dim),
    keyWhite: v("--so-key-white", x.keyWhite), keyBlack: v("--so-key-black", x.keyBlack), text: v("--so-text", x.text), label: v("--so-overlay", x.label), specFrom: v("--so-spec-from", x.specFrom), specTo: v("--so-spec-to", x.specTo) };
}

/** Real audio durations seen while a song played, so a paused card can still place its hook marker. */
const knownDur = new WeakMap<PianoRollPreview, number>();

export interface VizSource { el: HTMLAudioElement | null; analyser: AnalyserNode | null }

export function LiveRoll({ p, playing, source, mode = DEFAULT_VIZ_MODE, hookMs = null }: { p: PianoRollPreview; playing: boolean; source: () => VizSource; mode?: VizMode; hookMs?: number | null }) {
  const ref = useRef<HTMLCanvasElement | null>(null);
  useEffect(() => {
    const c = ref.current!; const ctx = c.getContext("2d")!; let raf = 0, visible = true;
    const drawer = createDrawer(mode); const rm = matchMedia("(prefers-reduced-motion: reduce)");
    const size = () => { const r = c.getBoundingClientRect(), d = Math.min(3, devicePixelRatio || 1); const w = Math.max(1, Math.round(r.width * d)), h = Math.max(1, Math.round(r.height * d)); if (c.width !== w || c.height !== h) { c.width = w; c.height = h; } return { W: w, H: h, dpr: d }; };
    const frame = (now: number) => {
      const { W, H, dpr } = size();
      const { el, analyser } = playing ? source() : { el: null, analyser: null };
      const real = el && isFinite(el.duration) && el.duration > 0 ? el.duration : null; if (real) knownDur.set(p, real);
      const durationSec = real ?? 30; const timeSec = el ? el.currentTime : 0;
      drawer.draw(ctx, { notes: p.notes, lo: p.lo, hi: p.hi, colors: p.tracks, trackNames: p.trackNames ?? [], timeSec, durationSec, playing, theme: palette(c), analyser, reducedMotion: rm.matches, W, H, dpr, nowMs: now, hookMs, knownDurationSec: knownDur.get(p) ?? null });
      if (playing && visible) raf = requestAnimationFrame(frame); else raf = 0;
    };
    const kick = () => { if (!raf) raf = requestAnimationFrame(frame); };
    const io = new IntersectionObserver(([e]) => { visible = e.isIntersecting; if (visible) kick(); }); io.observe(c);
    const ro = new ResizeObserver(kick); ro.observe(c);
    const mq = matchMedia("(prefers-color-scheme: dark)"); mq.addEventListener("change", kick); rm.addEventListener("change", kick);
    kick();
    return () => { cancelAnimationFrame(raf); io.disconnect(); ro.disconnect(); mq.removeEventListener("change", kick); rm.removeEventListener("change", kick); };
  }, [p, playing, source, mode, hookMs]);
  return <canvas ref={ref} className="so-liveroll" data-testid="card-pianoroll" data-viz-mode={mode} data-live={playing ? "1" : "0"} role="img" aria-label={VIZ_ARIA[mode]} />;
}
