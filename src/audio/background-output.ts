// Background playback output. iOS Safari and mobile Chrome suspend a bare Web Audio graph when the page goes to the
// background or the screen locks, but keep an <audio>/<video> media element playing. So instead of sending the mix to
// ctx.destination, route it into a MediaStreamAudioDestinationNode and play that stream through a hidden media element.
// The element is started inside the first user gesture (iOS autoplay rules) and kept playing while playback is wanted.

export interface BackgroundOutput {
  /** Node the mix should connect to (the stream destination, or ctx.destination when unsupported). */
  node: AudioNode;
  /** The media element carrying the stream, or null when falling back to ctx.destination. */
  el: HTMLMediaElement | null;
  /** Start the element (call inside a user gesture the first time). */
  play(): void;
  /** Pause the element (user pause / stop). */
  pause(): void;
  dispose(): void;
}

const outs = new WeakMap<BaseAudioContext, BackgroundOutput>();

export function backgroundOutputSupported(ctx: BaseAudioContext): boolean {
  return typeof (ctx as AudioContext).createMediaStreamDestination === "function" && typeof HTMLMediaElement !== "undefined" && "srcObject" in HTMLMediaElement.prototype;
}

/** One background output per AudioContext. */
export function backgroundOutput(ctx: AudioContext, host?: HTMLElement | null): BackgroundOutput {
  const had = outs.get(ctx); if (had) return had;
  let out: BackgroundOutput;
  if (!backgroundOutputSupported(ctx)) {
    out = { node: ctx.destination, el: null, play() {}, pause() {}, dispose() { outs.delete(ctx); } };
  } else {
    const dest = ctx.createMediaStreamDestination();
    const el = document.createElement("audio");
    el.setAttribute("playsinline", ""); el.setAttribute("webkit-playsinline", ""); el.preload = "auto";
    el.dataset.testid = "bg-audio"; el.hidden = true;
    el.srcObject = dest.stream;
    (host ?? document.body).appendChild(el);
    out = {
      node: dest, el,
      play() { if (el.paused) { const p = el.play(); void p?.catch(() => undefined); } },
      pause() { if (!el.paused) el.pause(); },
      dispose() { el.pause(); el.srcObject = null; el.remove(); outs.delete(ctx); },
    };
  }
  outs.set(ctx, out);
  return out;
}

/**
 * Keep playback alive across backgrounding: when the context becomes suspended/interrupted while playback should be
 * running, resume it; when the page returns (visible, pageshow, focus) resume too, and restart the media element if the
 * OS paused it. `shouldPlay` says whether playback is meant to be running right now.
 */
export function keepAudioAlive(getCtx: () => AudioContext | null, shouldPlay: () => boolean, getEl?: () => HTMLMediaElement | null): () => void {
  const revive = () => {
    if (!shouldPlay()) return;
    const ctx = getCtx();
    if (ctx && ctx.state !== "running" && ctx.state !== "closed") void ctx.resume().catch(() => undefined);
    const el = getEl?.(); if (el && el.paused) { const p = el.play(); void p?.catch(() => undefined); }
  };
  const onVis = () => { if (document.visibilityState === "visible") revive(); };
  let bound: AudioContext | null = null;
  const bind = () => { const ctx = getCtx(); if (ctx && ctx !== bound) { if (bound) bound.removeEventListener("statechange", revive); bound = ctx; ctx.addEventListener("statechange", revive); } };
  bind();
  const onAny = () => { bind(); revive(); };
  document.addEventListener("visibilitychange", onVis); window.addEventListener("pageshow", onAny); window.addEventListener("focus", onAny);
  document.addEventListener("resume", onAny);
  // A gesture is the one moment iOS always lets us resume; cheap to retry then.
  window.addEventListener("pointerup", onAny, true); window.addEventListener("touchend", onAny, true);
  const poll = setInterval(bind, 2000);
  return () => {
    clearInterval(poll); if (bound) bound.removeEventListener("statechange", revive);
    document.removeEventListener("visibilitychange", onVis); window.removeEventListener("pageshow", onAny); window.removeEventListener("focus", onAny);
    document.removeEventListener("resume", onAny); window.removeEventListener("pointerup", onAny, true); window.removeEventListener("touchend", onAny, true);
  };
}
