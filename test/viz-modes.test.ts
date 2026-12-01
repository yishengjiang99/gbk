// Feed view visualization modes: saved choice, falling-notes layout math, lanes layout + name fallback.
import test from "node:test";
import assert from "node:assert/strict";
import { VIZ_MODES, PICKER_MODES, VIZ_MODE_KEY, getVizMode, setVizMode, parseVizMode, effectiveVizMode, resetVizModeMemory } from "../src/components/social/viz-mode.ts";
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

test("mode ids are in plan order; PR1 picker offers piano, falling, lanes", () => {
  assert.deepEqual([...VIZ_MODES], ["piano", "falling", "waveform", "lanes", "radial", "particles"]);
  assert.deepEqual([...PICKER_MODES], ["piano", "falling", "lanes"]);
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

test("reserved PR2 ids draw as piano until they ship", () => {
  assert.equal(effectiveVizMode("waveform"), "piano"); assert.equal(effectiveVizMode("radial"), "piano"); assert.equal(effectiveVizMode("particles"), "piano");
  assert.equal(effectiveVizMode("falling"), "falling"); assert.equal(effectiveVizMode("lanes"), "lanes");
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
