// Feed view visualization modes: saved choice, falling-notes layout math, lanes layout + name fallback.
import test from "node:test";
import assert from "node:assert/strict";
import { VIZ_MODES, PICKER_MODES, VIZ_MODE_KEY, getVizMode, setVizMode, parseVizMode, effectiveVizMode, resetVizModeMemory } from "../src/components/social/viz-mode.ts";
import { createDrawer, VIZ_ARIA, hookMarkerX, pitchToBar, noteBarLevels, FIFTHS, fifthsIndex, fifthsAngle, nodePos, radialLayout, bloomScale, RADIAL, PARTICLES, spawnOrbs, liveOrbs, orbAt, orbHome, type Orb } from "../src/components/social/viz-drawers.ts";
import { RAIL_LEVELS, railHeight, railLevel } from "../src/components/social/rail-fit.ts";
import { FALL, LANES, fallY, keyboardRange, keyboardHeight, keyRect, whiteIndex, whiteKeyCount, laneName, laneRows, laneTracks, laneLevel, isBlack, type PreviewNote } from "../src/components/social/viz-drawers.ts";
import { buildPreview } from "../src/agent/piano-roll-preview.ts";

const g = globalThis as unknown as { localStorage?: Storage };
function withStorage(store: Map<string, string> | "throws", fn: () => void) {
  const prev = Object.getOwnPropertyDescriptor(g, "localStorage");
  const ls = store === "throws"
    ? new Proxy({}, { get() { throw new Error("SecurityError"); } })
    : { getItem: (k: string) => store.get(k) ?? null, setItem: (k: string, v: string) => void store.set(k, String(v)), removeItem: (k: string) => void store.delete(k) };
  Object.defineProperty(g, "localStorage", { configurable: true, get: () => { if (store === "throws") throw new Error("SecurityError"); return ls; } });
  resetVizModeMemory();
  try { fn(); } finally { resetVizModeMemory(); if (prev) Object.defineProperty(g, "localStorage", prev); else delete g.localStorage; }
}

test("mode ids are in plan order; the picker offers all six in that order", () => {
  assert.deepEqual([...VIZ_MODES], ["piano", "falling", "waveform", "lanes", "radial", "particles"]);
  assert.deepEqual([...PICKER_MODES], ["piano", "falling", "waveform", "lanes", "radial", "particles"]);
});

test("storage: piano by default, saved choice round-trips under gbk_feed_viz_mode", () => {
  const m = new Map<string, string>();
  withStorage(m, () => {
    assert.equal(getVizMode(), "piano");
    setVizMode("falling");
    assert.equal(m.get(VIZ_MODE_KEY), "falling");
    resetVizModeMemory(); assert.equal(getVizMode(), "falling", "read back from storage");
    setVizMode("lanes"); resetVizModeMemory(); assert.equal(getVizMode(), "lanes");
  });
});

test("storage: unknown or junk values become piano", () => {
  for (const v of ["", "PIANO", "spectrogram", "<script>", "null"]) withStorage(new Map([[VIZ_MODE_KEY, v]]), () => assert.equal(getVizMode(), "piano", v));
  assert.equal(parseVizMode(undefined), "piano"); assert.equal(parseVizMode(42), "piano"); assert.equal(parseVizMode("radial"), "radial");
});

test("storage: memory fallback when localStorage throws", () => {
  withStorage("throws", () => {
    assert.equal(getVizMode(), "piano");
    setVizMode("lanes");
    assert.equal(getVizMode(), "lanes");
  });
});

test("every mode draws as itself, with its own drawer and label", () => {
  for (const m of VIZ_MODES) { assert.equal(effectiveVizMode(m), m); assert.equal(typeof createDrawer(m).draw, "function"); }
  assert.equal(new Set(VIZ_MODES.map((m) => VIZ_ARIA[m])).size, 6, "distinct aria labels");
  assert.equal(VIZ_ARIA.waveform, "waveform and spectrum"); assert.equal(VIZ_ARIA.radial, "circle of fifths"); assert.equal(VIZ_ARIA.particles, "note particles");
});

test("falling: y from time — on the keyboard now, at the top 2.0 s ahead, linear between", () => {
  const fh = 820;
  assert.equal(FALL.fallSec, 2.0);
  assert.equal(fallY(10, 10, fh), fh);
  assert.equal(fallY(12, 10, fh), 0);
  assert.equal(fallY(11, 10, fh), fh / 2);
  assert.ok(fallY(9.5, 10, fh) > fh, "past notes are below the hit line");
  assert.equal(keyboardHeight(1000), 180);
});

test("falling: keyboard range fits the song's pitch span, ends on white keys, at least two octaves", () => {
  const r = keyboardRange([48, 84]); // C3..C6
  assert.ok(r.lo <= 48 && r.hi >= 84); assert.ok(!isBlack(r.lo) && !isBlack(r.hi));
  assert.ok(r.lo >= 46 && r.hi <= 86, "no more than a key of padding past the span");
  const narrow = keyboardRange([60, 64]);
  assert.ok(narrow.hi - narrow.lo + 1 >= FALL.minSpan); assert.ok(narrow.lo <= 60 && narrow.hi >= 64);
  const edge = keyboardRange([0, 3]); assert.equal(edge.lo, 0); assert.ok(edge.hi <= 127);
  const top = keyboardRange([125, 127]); assert.equal(top.hi, 127);
  const empty = keyboardRange([]); assert.ok(empty.lo <= 60 && empty.hi >= 72);
});

test("falling: key index and rects — white keys tile the width, black keys straddle a boundary", () => {
  const lo = 60, hi = 71 + 1; // C4..C5
  assert.equal(whiteKeyCount(lo, hi), 8);
  assert.equal(whiteIndex(60, lo), 0); assert.equal(whiteIndex(62, lo), 1); assert.equal(whiteIndex(64, lo), 2); assert.equal(whiteIndex(65, lo), 3); assert.equal(whiteIndex(72, lo), 7);
  const W = 800, ww = W / 8;
  assert.deepEqual(keyRect(60, lo, hi, W), { x: 0, w: ww, black: false });
  assert.deepEqual(keyRect(72, lo, hi, W), { x: 7 * ww, w: ww, black: false });
  const cs = keyRect(61, lo, hi, W); assert.equal(cs.black, true); assert.equal(cs.x + cs.w / 2, ww); assert.equal(cs.w, ww * FALL.blackW);
  const fs = keyRect(66, lo, hi, W); assert.equal(fs.x + fs.w / 2, 4 * ww);
});

test("lanes: one row per track with notes, rows fill the height with padding and gaps", () => {
  const notes: PreviewNote[] = [[2, 0, 10, 60], [0, 5, 10, 64], [2, 50, 10, 62]];
  assert.deepEqual(laneTracks(notes), [0, 2]);
  const rows = laneRows(3, 300, 1);
  assert.equal(rows.length, 3); assert.equal(rows[0].y, LANES.padPx);
  const last = rows[2]; assert.ok(Math.abs(last.y + last.h - (300 - LANES.padPx)) < 1e-9);
  assert.ok(Math.abs(rows[1].y - (rows[0].y + rows[0].h + LANES.gapPx)) < 1e-9);
  const hi = laneRows(2, 600, 2); assert.equal(hi[0].y, LANES.padPx * 2);
  assert.deepEqual(laneRows(0, 300), []);
});

test("lanes: names fall back to Track N (old cached previews have none)", () => {
  assert.equal(laneName(["Violin", "", "  "], 0), "Violin");
  assert.equal(laneName(["Violin", ""], 1), "Track 2");
  assert.equal(laneName(["Violin"], 2), "Track 3");
  assert.equal(laneName(undefined, 0), "Track 1");
});

test("lanes: level pulses from the track's own sounding notes; reduced motion is steady", () => {
  const notes: PreviewNote[] = [[0, 100, 100, 60], [1, 0, 50, 40]]; // 30 s song: track 0 sounds 3.0–6.0 s
  assert.equal(laneLevel(notes, 0, 2.9, 30, false), 0);
  assert.ok(Math.abs(laneLevel(notes, 0, 3.0, 30, false) - 1) < 1e-9);
  const later = laneLevel(notes, 0, 5.5, 30, false); assert.ok(later > 0.35 && later < 0.5, `decays toward the floor: ${later}`);
  assert.equal(laneLevel(notes, 0, 5.5, 30, true), 1);
  assert.equal(laneLevel(notes, 1, 5.5, 30, false), 0, "other tracks don't light this lane");
});

test("preview carries track names when the project has them, and omits them otherwise", () => {
  const notes = [{ trackId: "a", tick: 0, duration: 10, pitch: 60 }, { trackId: "b", tick: 0, duration: 10, pitch: 40 }];
  const named = buildPreview({ tracks: [{ id: "a", name: "  Lead\tSax  " }, { id: "b", name: "" }], notes });
  assert.deepEqual(named.trackNames, ["Lead Sax", ""]);
  const long = buildPreview({ tracks: [{ id: "a", name: "x".repeat(200) }], notes });
  assert.equal(long.trackNames![0].length, 40);
  assert.equal("trackNames" in buildPreview({ tracks: [{ id: "a" }, { id: "b" }], notes }), false);
  assert.equal(buildPreview({ tracks: [{ id: "a", instrument: "Cello" }], notes }).trackNames![0], "Cello");
});

test("waveform: hook marker x is hook / duration across the width, clamped; none when unknown", () => {
  assert.equal(hookMarkerX(15_000, 60, 1000), 250);
  assert.equal(hookMarkerX(0, 60, 1000), 0);
  assert.equal(hookMarkerX(90_000, 60, 1000), 1000, "past the end clamps to the right edge");
  assert.equal(hookMarkerX(null, 60, 1000), null); assert.equal(hookMarkerX(undefined, 60, 1000), null);
  assert.equal(hookMarkerX(5_000, null, 1000), null); assert.equal(hookMarkerX(5_000, 0, 1000), null); assert.equal(hookMarkerX(Number.NaN, 60, 1000), null);
});

test("waveform: pitches land in the 48 log bars in order; sounding notes light their bar", () => {
  assert.equal(pitchToBar(0), 0); assert.equal(pitchToBar(127), 46, "G9 (12.5 kHz) is just under the top bar"); assert.equal(pitchToBar(140), 47, "clamped");
  assert.ok(pitchToBar(69) > pitchToBar(57) && pitchToBar(81) > pitchToBar(69));
  const a4 = pitchToBar(69), expected = Math.floor((48 * Math.log(440 / 40)) / Math.log(16000 / 40)); assert.equal(a4, expected);
  const lv = noteBarLevels([[0, 100, 100, 69]], 3.0, 30); // 30 s song, note 3–6 s
  assert.ok(Math.abs(lv[a4] - 1) < 1e-9); assert.ok(Math.abs(lv[a4 + 1] - 0.5) < 1e-9);
  assert.equal(noteBarLevels([[0, 100, 100, 69]], 7, 30)[a4], 0);
});

test("radial: circle of fifths — C at 12 o'clock, G at 1, F at 11, 30 degrees apart", () => {
  assert.deepEqual(FIFTHS.slice(0, 3), ["C", "G", "D"]);
  assert.equal(fifthsIndex(60), 0); assert.equal(fifthsIndex(67), 1); assert.equal(fifthsIndex(62), 2); assert.equal(fifthsIndex(65), 11); assert.equal(fifthsIndex(66), 6);
  const deg = (p: number) => Math.round((fifthsAngle(p) * 180) / Math.PI);
  assert.equal(deg(60), -90); assert.equal(deg(67), -60); assert.equal(deg(65), 240); assert.equal(deg(66), 90, "F# at 6 o'clock");
  assert.equal(fifthsIndex(48), fifthsIndex(72), "octaves share a node");
  const L = radialLayout(1000, 2000, 2); assert.equal(L.cx, (1000 - RADIAL.railPx * 2) / 2, "centered left of the rail"); assert.equal(L.r, (1000 - RADIAL.railPx * 2) * RADIAL.rFrac);
  const c = nodePos(60, L); assert.ok(Math.abs(c.x - L.cx) < 1e-9 && Math.abs(c.y - (L.cy - L.r)) < 1e-9);
  const fs = nodePos(66, L); assert.ok(Math.abs(fs.y - (L.cy + L.r)) < 1e-9);
});

test("radial: bloom decays toward a steady highlight; reduced motion has no bloom", () => {
  assert.ok(Math.abs(bloomScale(0, false) - (1.3 + RADIAL.bloomK)) < 1e-9);
  assert.ok(bloomScale(2, false) < 1.31);
  assert.equal(bloomScale(0, true), 1.3); assert.equal(bloomScale(5, true), 1.3);
});

test("particles: one orb per note-on in the frame, capped at 200 newest", () => {
  const notes: PreviewNote[] = Array.from({ length: 500 }, (_, i) => [i % 3, 100, 50, 40 + (i % 40)]);
  const orbs = spawnOrbs([], notes, 2.9, 3.1, 30, 10, ["#ff0000", "#00ff00", "#0000ff"], 40, 79);
  assert.equal(orbs.length, PARTICLES.max); assert.equal(PARTICLES.max, 200);
  assert.equal(orbs[0].color, ["#ff0000", "#00ff00", "#0000ff"][300 % 3], "oldest dropped first: keeps notes 300..499");
  assert.equal(spawnOrbs([], notes, 3.0, 3.1, 30, 10, [], 40, 79).length, 0, "note-on before the frame window");
  assert.equal(spawnOrbs([], notes, null, 3.1, 30, 10, [], 40, 79).length, 0, "first frame spawns nothing");
  assert.equal(spawnOrbs([], notes, 1.0, 3.1, 30, 10, [], 40, 79).length, 0, "a seek/jump spawns no backlog");
  assert.equal(spawnOrbs([], notes, 3.5, 3.1, 30, 10, [], 40, 79).length, 0, "backwards seek");
});

test("particles: orbs drift up and fade over their lifetime, then are dropped", () => {
  const o: Orb = { x0: 0.5, y0: 0.8, vx: 0.05, vy: -PARTICLES.riseFrac, r: 5, color: "#fff", born: 10 };
  const a0 = orbAt(o, 0), mid = orbAt(o, PARTICLES.lifeSec / 2), end = orbAt(o, PARTICLES.lifeSec);
  assert.equal(a0.alpha, 1); assert.equal(a0.y, 0.8);
  assert.ok(Math.abs(mid.alpha - 0.5) < 1e-9); assert.ok(mid.y < 0.8 && mid.x > 0.5);
  assert.equal(end.alpha, 0);
  assert.equal(liveOrbs([o], 10 + PARTICLES.lifeSec - 0.01).length, 1);
  assert.equal(liveOrbs([o], 10 + PARTICLES.lifeSec).length, 0);
  const h = orbHome(3, 40, 40, 80), h2 = orbHome(3, 80, 40, 80);
  assert.equal(h.x, PARTICLES.xLo); assert.ok(Math.abs(h2.x - PARTICLES.xHi) < 1e-9); assert.ok(h.y >= 0.7 && h.y <= 0.9);
  assert.deepEqual(orbHome(3, 60, 40, 80), orbHome(3, 60, 40, 80), "deterministic home");
});

test("rail: compacts on short cards, loosest level that fits", () => {
  assert.equal(railHeight(6, 0), 6 * 46 + 5 * 10);
  assert.equal(railLevel(6, 400), 0);
  assert.equal(railLevel(6, 300), 1);
  assert.equal(railLevel(6, 240), 2);
  assert.equal(railLevel(6, 150), 3); assert.equal(railHeight(6, 3), 3 * 36 + 2 * 4);
  assert.equal(railLevel(6, 10), RAIL_LEVELS.length - 1, "tightest when nothing fits");
});
