// The feed viz modes are drawn twice (web canvas, iOS Canvas). Constants and mode lists are copied by hand,
// so each Swift value is read from its source file and compared with the web one.
import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { VIZ_MODES, VIZ_MODE_LABELS, VIZ_MODE_KEY, DEFAULT_VIZ_MODE } from "../src/components/social/viz-mode.ts";
import { VIZ } from "../src/components/social/viz-constants.ts";
import { FALL, LANES, WAVE, RADIAL, PARTICLES, FIFTHS, VIZ_ARIA } from "../src/components/social/viz-drawers.ts";
import { RAIL_LEVELS } from "../src/components/social/rail-fit.ts";

const swift = (p: string) => readFileSync(new URL(`../ios/GBKComposer/${p}`, import.meta.url), "utf8").replace(/\/\/.*$/gm, "");
const MATH = swift("Features/Feed/Visuals/FeedVizMath.swift");
const VISUALS = swift("Core/Audio/VisualizerMath.swift");
const num = (s: string) => Number(s.replace(/_/g, ""));

function enumBody(src: string, name: string): string {
  const open = src.search(new RegExp(`enum ${name}\\b`));
  assert.ok(open >= 0, `enum ${name} not found in Swift`);
  let depth = 0;
  for (let i = src.indexOf("{", open); i < src.length; i++) {
    if (src[i] === "{") depth++;
    if (src[i] === "}" && --depth === 0) return src.slice(src.indexOf("{", open) + 1, i);
  }
  throw new Error(`enum ${name} is not closed`);
}
const swiftNumbers = (body: string) => Object.fromEntries([...body.matchAll(/\b(\w+)(?::\s*\w+)?\s*=\s*(-?[\d_.]+)\s*(?=[,\n]|$)/gm)].map((m) => [m[1], num(m[2])]));

for (const [name, web] of Object.entries({ FALL, LANES, WAVE, RADIAL, PARTICLES })) {
  test(`${name}: the iOS constants equal the web ones`, () => {
    const ios = swiftNumbers(enumBody(MATH, name));
    const expected = Object.fromEntries(Object.entries(web).filter(([, v]) => typeof v === "number"));
    assert.deepEqual(ios, expected, `change src/components/social/viz-drawers.ts and ios/.../FeedVizMath.swift ${name} together`);
  });
}

test("PARTICLES.spawnY matches iOS", () => {
  const m = enumBody(MATH, "PARTICLES").match(/spawnY[^=]*=\s*\(([\d.]+),\s*([\d.]+)\)/);
  assert.deepEqual([num(m![1]), num(m![2])], [...PARTICLES.spawnY]);
});

test("viz modes: ids, order, labels, aria, storage key and default match iOS", () => {
  const ios = enumBody(MATH, "FeedVizMode");
  assert.deepEqual(ios.match(/case ([\w, ]+)\n/)![1].split(",").map((s) => s.trim()), [...VIZ_MODES]);
  const pairs = (fn: string) => [...ios.slice(ios.indexOf(`var ${fn}`)).matchAll(/case \.(\w+): "([^"]+)"/g)].slice(0, VIZ_MODES.length).map((m) => [m[1], m[2]]);
  assert.deepEqual(pairs("label"), VIZ_MODES.map((m) => [m, VIZ_MODE_LABELS[m]]));
  assert.deepEqual(pairs("vizDescription"), VIZ_MODES.map((m) => [m, VIZ_ARIA[m]]));
  assert.equal(ios.match(/storageKey = "([^"]+)"/)![1], VIZ_MODE_KEY);
  assert.equal(ios.match(/defaultMode: FeedVizMode = \.(\w+)/)![1], DEFAULT_VIZ_MODE);
});

test("circle of fifths order matches iOS", () => {
  assert.deepEqual([...MATH.match(/static let fifths = \[([^\]]+)\]/)![1].matchAll(/"([^"]+)"/g)].map((m) => m[1]), [...FIFTHS]);
});

test("rail-fit levels match iOS", () => {
  const ios = [...enumBody(MATH, "RailFit").matchAll(/Level\(chip: (\d+), gap: (\d+), cols: (\d+)\)/g)].map((m) => ({ chip: +m[1], gap: +m[2], cols: +m[3] }));
  assert.deepEqual(ios, RAIL_LEVELS.map((l) => ({ ...l })));
});

test("piano-roll constants (VIZ) match iOS FeedVisuals", () => {
  const ios = swiftNumbers(enumBody(VISUALS, "FeedVisuals"));
  const pairs: Record<string, number> = {
    windowSeconds: VIZ.windowSec, playheadFraction: VIZ.playheadFrac, overlayFraction: VIZ.overlayFrac, waveAlpha: VIZ.waveAlpha,
    idleAlpha: VIZ.idleAlpha, pitchPad: VIZ.pitchPad, minPitchSpan: VIZ.minPitchSpan, noteGap: VIZ.noteGapPx, minNoteSize: VIZ.minNoteW,
    fftSize: VIZ.fftSize, barCount: VIZ.bars, minHz: VIZ.fMin, maxHz: VIZ.fMax, decaySeconds: VIZ.decayMs / 1000, barAlpha: VIZ.barAlpha,
    waveformPoints: VIZ.waveSamples, activeBrighten: VIZ.activeLighten, pastAlpha: VIZ.pastAlpha, upcomingAlpha: VIZ.upcomingAlpha,
  };
  for (const [k, v] of Object.entries(pairs)) assert.equal(ios[k], v, `FeedVisuals.${k} vs web VIZ`);
});
