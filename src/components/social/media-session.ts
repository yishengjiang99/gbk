// Media Session API for the feed view: lock-screen / notification metadata and play, pause, next, previous.
export interface SessionSong { title: string; artist: string }
export interface SessionHandlers { play: () => void; pause: () => void; next: () => void; prev: () => void }

type MS = { metadata: unknown; playbackState: string; setActionHandler(a: string, h: (() => void) | null): void };
const ms = (): MS | null => (typeof navigator !== "undefined" && "mediaSession" in navigator ? (navigator as unknown as { mediaSession: MS }).mediaSession : null);

export function bindMediaSession(h: SessionHandlers): () => void {
  const m = ms(); if (!m) return () => {};
  const set = (a: string, f: (() => void) | null) => { try { m.setActionHandler(a, f); } catch { /* unsupported action */ } };
  if (typeof window !== "undefined") (window as unknown as { __gbkMediaSession?: object }).__gbkMediaSession = { play: h.play, pause: h.pause, nexttrack: h.next, previoustrack: h.prev };
  set("play", h.play); set("pause", h.pause); set("nexttrack", h.next); set("previoustrack", h.prev); set("stop", h.pause);
  return () => { for (const a of ["play", "pause", "nexttrack", "previoustrack", "stop"]) set(a, null); try { m.metadata = null; m.playbackState = "none"; } catch { /* ignore */ } };
}

export function setMediaSessionSong(song: SessionSong | null, artworkSrc: string) {
  const m = ms(); if (!m) return;
  const MM = (globalThis as unknown as { MediaMetadata?: new (o: unknown) => unknown }).MediaMetadata;
  if (!song) { try { m.metadata = null; } catch { /* ignore */ } return; }
  if (!MM) return;
  try { m.metadata = new MM({ title: song.title, artist: song.artist, album: "gbk", artwork: [{ src: artworkSrc, sizes: "512x512", type: "image/png" }] }); } catch { /* ignore */ }
}

export function setMediaSessionPlayback(state: "playing" | "paused" | "none") {
  const m = ms(); if (!m) return;
  try { m.playbackState = state; } catch { /* ignore */ }
}
