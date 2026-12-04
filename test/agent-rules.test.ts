// Rules that used to be prose in AGENTS.md, now checked.
import test from "node:test";
import assert from "node:assert/strict";
import { existsSync, readFileSync, readdirSync } from "node:fs";

const root = new URL("../", import.meta.url);
const read = (p: string) => readFileSync(new URL(p, root), "utf8");

test("public/static/midi-manifest.json is the generator's output (never hand-edit it)", () => {
  const names = readdirSync(new URL("public/static/", root), { withFileTypes: true })
    .filter((e) => e.isFile() && /\.mid(i)?$/i.test(e.name)).map((e) => e.name).sort((a, b) => a.localeCompare(b));
  const expected = JSON.stringify(names.map((name) => ({ name, path: `static/${encodeURIComponent(name)}` })), null, 2) + "\n";
  assert.equal(read("public/static/midi-manifest.json"), expected, "run `npm run gen:midi-manifest`");
});

test("the synth, MIDI scheduler and SF2 engine stay in-repo (no third-party synth packages)", () => {
  const pkg = JSON.parse(read("package.json"));
  const deps = Object.keys({ ...pkg.dependencies, ...pkg.devDependencies });
  const banned = /^(tone|soundfont-player|smplr|js-synthesizer|spessasynth.*|fluidsynth.*|webaudiofont|@tonejs\/.*|midi-player-js|midicube|sf2-synth.*|timidity.*)$/;
  assert.deepEqual(deps.filter((d) => banned.test(d)), []);
});

test("AGENTS.md stays small and every repo path it names exists", () => {
  const text = read("AGENTS.md");
  assert.ok(Buffer.byteLength(text) <= 4096, `AGENTS.md is ${Buffer.byteLength(text)} bytes; move checkable rules into tests`);
  assert.doesNotMatch(text, /\/Users\//, "no absolute machine paths");
  const paths = [...text.matchAll(/`([\w.\-/]+\.(?:ts|tsx|js|mjs|json|md|html|css))`/g)].map((m) => m[1]);
  for (const p of paths) assert.ok(existsSync(new URL(p, root)), `AGENTS.md names missing file ${p}`);
});
