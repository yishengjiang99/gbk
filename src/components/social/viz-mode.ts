// The feed view's visualization mode: one choice for every card, saved on the device (works for guests too).
// Order and ids are the plan's; PR1 ships piano, falling and lanes in the picker. waveform, radial and particles
// are reserved ids (PR2) and render as piano until their drawers land.
import { useSyncExternalStore } from "react";

export const VIZ_MODES = ["piano", "falling", "waveform", "lanes", "radial", "particles"] as const;
export type VizMode = (typeof VIZ_MODES)[number];
/** Modes the picker offers today, in display order. */
export const PICKER_MODES: readonly VizMode[] = ["piano", "falling", "lanes"];
export const VIZ_MODE_LABELS: Record<VizMode, string> = { piano: "Piano", falling: "Falling", waveform: "Waveform", lanes: "Lanes", radial: "Radial", particles: "Particles" };
export const VIZ_MODE_KEY = "gbk_feed_viz_mode";
export const DEFAULT_VIZ_MODE: VizMode = "piano";

export const parseVizMode = (v: unknown): VizMode => (VIZ_MODES as readonly unknown[]).includes(v) ? (v as VizMode) : DEFAULT_VIZ_MODE;
/** The mode a card actually draws: a saved id the picker doesn't offer yet falls back to piano. */
export const effectiveVizMode = (m: VizMode): VizMode => (PICKER_MODES.includes(m) ? m : DEFAULT_VIZ_MODE);

let mem: VizMode | null = null; // fallback when localStorage throws (private mode, blocked storage)
const subs = new Set<() => void>();
const emit = () => { for (const f of subs) f(); };

export function getVizMode(): VizMode {
  if (mem) return mem;
  try { return parseVizMode(localStorage.getItem(VIZ_MODE_KEY)); } catch { return DEFAULT_VIZ_MODE; }
}
export function setVizMode(m: VizMode): void {
  mem = parseVizMode(m);
  try { localStorage.setItem(VIZ_MODE_KEY, mem); } catch { /* memory only */ }
  emit();
}
/** Test hook: forget the in-memory choice. */
export function resetVizModeMemory(): void { mem = null; }

function subscribe(f: () => void) {
  subs.add(f);
  const onStorage = (e: StorageEvent) => { if (e.key === VIZ_MODE_KEY) { mem = parseVizMode(e.newValue); f(); } };
  if (typeof window !== "undefined") window.addEventListener("storage", onStorage);
  return () => { subs.delete(f); if (typeof window !== "undefined") window.removeEventListener("storage", onStorage); };
}
/** Current mode for every card; setVizMode updates all mounted cards live (and other tabs via "storage"). */
export function useVizMode(): VizMode {
  return useSyncExternalStore(subscribe, getVizMode, () => DEFAULT_VIZ_MODE);
}
