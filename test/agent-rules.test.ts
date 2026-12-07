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

test("soundfont-loader.ts identifiers use SoundFont (capital F), not Soundfont", () => {
  const src = read("src/audio/soundfont-loader.ts");
  const hits = [...src.matchAll(/\b[A-Za-z]*Soundfont[A-Za-z]*\b/g)].map((m) => m[0]);
  assert.deepEqual(hits, [], "use SoundFont (capital F), e.g. fetchSoundFontManifest, loadSoundFont, LoadedSoundFont");
});

test("composer e2e does not waitForTimeout when asserting client-error reports", () => {
  const src = read("test/e2e/composer.spec.ts");
  const tests = src.split(/^(?:test|test\.skip)\(/m).slice(1);
  const mentionsReports = (t: string) => /client-errors|client-\?errors?|__gbkErrorReporter/i.test(t);
  const bad = tests.filter((t) => mentionsReports(t) && /waitForTimeout\s*\(/.test(t));
  assert.equal(bad.length, 0, "flush __gbkErrorReporter instead of waitForTimeout; a short sleep missed reports on fast runners (#264)");
});
