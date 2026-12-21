// Tests for the note-data pre-check (evals/music/lib/precheck.mjs, scripts/artist-precheck.mjs):
// it must flag the register / length / hook-variation failures the full gate finds, from notes alone,
// and its values must equal the gate's note-data values for the same song.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { gunzipSync } from "node:zlib";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { runPrecheck, precheckFiles } from "./lib/precheck.mjs";
import { runGate } from "./lib/gate.mjs";

const here = dirname(fileURLToPath(import.meta.url));
const fx = (f) => join(here, "fixtures", f);
const config = JSON.parse(readFileSync(join(here, "..", "..", "artists", "gate-targets.json"), "utf8"));
const loadProject = (name) => JSON.parse(gunzipSync(readFileSync(fx(name + ".project.json.gz"))).toString("utf8"));
const loadMidi = (name) => new Uint8Array(readFileSync(fx(name + ".mid")));
const check = (report, id) => report.checks.find((c) => c.id === id);

/** A short, high, literal-copy song: every note at or above C5, ~14 s long, hook phrases copied verbatim. */
function shrillProject() {
  const notes = [];
  for (let p = 0; p < 4; p++) {
    const base = p * 3840; // 2 bars at ppq 480, 4/4
    [[0, 72], [480, 74], [960, 76], [1440, 79], [1920, 76]].forEach(([dt, pitch]) =>
      notes.push({ trackId: "lead", tick: base + dt, duration: 400, pitch, velocity: 100, channel: 0 }));
  }
  return {
    ppq: 480, tempos: [{ tick: 0, microPerQuarter: 500000 }], timeSigs: [{ numerator: 4, denominator: 4 }],
    tracks: [{ id: "lead", name: "Square Lead", channel: 0 }], notes,
  };
}

test("precheck passes the note-data checks of a real passing song", () => {
  const r = runPrecheck({ artist: "juniperblue", config, project: loadProject("undertow-hours"), midiBytes: loadMidi("undertow-hours") });
  assert.equal(r.ok, true);
  assert.equal(check(r, "register").status, "pass");
  assert.equal(check(r, "length").status, "pass");
});

test("precheck flags register, length and literal hook returns from notes alone", () => {
  const r = runPrecheck({ artist: "pixelquest", config, project: shrillProject(), midiBytes: null });
  assert.equal(r.ok, false);
  assert.deepEqual(r.hardFails, ["register", "length"]);
  assert.equal(check(r, "register").value.pctNoteTimeAtOrAboveC5, 100);
  assert.equal(check(r, "length").value.from, "notes");
  const hv = check(r, "hookVariation");
  assert.equal(hv.status, "warn"); // variation is a warning, never a hard fail — same as the gate's motif check
  assert.equal(hv.value.variedShare, 0);
  assert.equal(hv.value.literalShare, 1);
  assert.deepEqual(r.warnings, ["hookVariation"]);
});

test("precheck values equal the gate's note-data values for the same song", () => {
  const input = { artist: "juniperblue", config, project: loadProject("undertow-hours"), midiBytes: loadMidi("undertow-hours") };
  const pre = runPrecheck(input);
  const gate = runGate({ ...input, audio: null }); // no audio: the gate falls back to note-data duration
  assert.equal(check(pre, "register").value.pctNoteTimeAtOrAboveC5, check(gate, "register").value.pctNoteTimeAtOrAboveC5);
  assert.equal(check(pre, "length").value.durationSec, check(gate, "length").value.durationSec);
  assert.equal(check(pre, "hookVariation").value.variedShare, check(gate, "motif").value.variedShare);
  assert.equal(check(pre, "hookVariation").value.literalShare, check(gate, "motif").value.literalShare);
});

test("precheckFiles returns null without note data and fails closed with unreadable data", () => {
  assert.equal(precheckFiles({ artist: "pixelquest", configPath: join(here, "..", "..", "artists", "gate-targets.json"), projectPath: null, midiPath: null }), null);
  const r = precheckFiles({ artist: "pixelquest", configPath: join(here, "..", "..", "artists", "gate-targets.json"), projectPath: join(here, "no-such-project.json"), midiPath: null });
  assert.equal(r.ok, false);
  assert.deepEqual(r.hardFails, ["register", "length"]);
});
