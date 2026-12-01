// The feed card's right rail compacts on short screens so it always ends above the bottom of the visualization
// (never over the song's title/meta or the "Swipe up" cue). Levels, tightest last; data-rail on .so-side picks the CSS.
export const RAIL_LEVELS = [
  { chip: 46, gap: 10, cols: 1 }, // default
  { chip: 40, gap: 6, cols: 1 },
  { chip: 36, gap: 4, cols: 1 },
  { chip: 36, gap: 4, cols: 2 },  // two columns, growing to the left
] as const;
export const railHeight = (n: number, level: number) => { const l = RAIL_LEVELS[level], rows = Math.ceil(n / l.cols); return rows * l.chip + Math.max(0, rows - 1) * l.gap; };
/** The loosest level whose rail of n chips fits in `avail` px (the tightest one when none does). */
export function railLevel(n: number, avail: number): number {
  for (let i = 0; i < RAIL_LEVELS.length; i++) if (railHeight(n, i) <= avail) return i;
  return RAIL_LEVELS.length - 1;
}
