// soundfonts/catalog.json rules (formerly prose in AGENTS.md "Adding a SoundFont").
import test from "node:test";
import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import { execFileSync } from "node:child_process";

const root = new URL("../", import.meta.url);
const read = (p: string) => readFileSync(new URL(p, root), "utf8");
type Font = {
  id: string; label: string; file: string; description: string; bytes: number; sha256: string;
  source: string; sourceRef: string; url?: string; vendored?: string; license: string;
  delivery: "bundled" | "server"; serverPath?: string; default?: boolean;
};
const fonts: Font[] = JSON.parse(read("soundfonts/catalog.json")).fonts;
// Fetched from a branch URL before this check existed; content is still pinned by sha256.
const BRANCH_URL_GRANDFATHERED = new Set(["fluidr3-gm"]);

test("every font has the required fields with valid shapes", () => {
  for (const f of fonts) {
    for (const k of ["id", "label", "file", "description", "source", "sourceRef", "license", "delivery"] as const) {
      assert.ok(typeof f[k] === "string" && f[k].length > 0, `${f.id}: ${k}`);
    }
    assert.match(f.id, /^[a-z0-9]+(-[a-z0-9]+)*$/, `${f.id}: id must be kebab-case`);
    assert.match(f.file, /\.sf2$/i, `${f.id}: SF2 only (SF3 samples are not decoded)`);
    assert.match(f.sha256, /^[0-9a-f]{64}$/, `${f.id}: sha256`);
    assert.ok(Number.isInteger(f.bytes) && f.bytes > 0, `${f.id}: bytes`);
    assert.ok(["bundled", "server"].includes(f.delivery), `${f.id}: delivery`);
  }
  assert.equal(new Set(fonts.map((f) => f.id)).size, fonts.length, "ids unique");
  assert.equal(new Set(fonts.map((f) => f.file)).size, fonts.length, "files unique");
});

test("exactly one default font, and server priming + compose example name it", () => {
  const defaults = fonts.filter((f) => f.default === true);
  assert.equal(defaults.length, 1);
  const file = defaults[0].file;
  assert.ok(read("server/src/mcp/service.ts").includes(file), `server/src/mcp/service.ts must prime ${file}`);
  assert.ok(read("deploy/compose.env.example").includes(`GBK_SOUNDFONT_PATH=`) && read("deploy/compose.env.example").includes(file),
    `deploy/compose.env.example GBK_SOUNDFONT_PATH must point at ${file}`);
});

test("downloads are pinned to a commit; vendored fonts are committed under soundfonts/vendor", () => {
  for (const f of fonts) {
    if (f.vendored !== undefined) {
      assert.equal(f.url, undefined, `${f.id}: vendored fonts have no url`);
      assert.ok(f.vendored.startsWith("soundfonts/vendor/") && existsSync(new URL(f.vendored, root)), `${f.id}: ${f.vendored} exists`);
      continue;
    }
    assert.match(f.sourceRef, /^[0-9a-f]{7,40}\b/, `${f.id}: sourceRef must be a commit SHA, not a branch`);
    assert.ok(f.url?.startsWith("https://"), `${f.id}: https url`);
    if (!BRANCH_URL_GRANDFATHERED.has(f.id)) {
      assert.doesNotMatch(f.url!, /\/(main|master|HEAD)\//, `${f.id}: url must use the pinned ref, not a branch`);
    }
  }
});

test("every downloaded font ships a license file", () => {
  for (const f of fonts) {
    if (f.vendored !== undefined) continue;
    const m = f.license.match(/licenses\/[\w.-]+/);
    assert.ok(m, `${f.id}: license must reference soundfonts/licenses/<file>`);
    const p = m![0];
    assert.ok(existsSync(new URL(`soundfonts/${p}`, root)) || existsSync(new URL(`soundfonts/${p}.txt`, root)), `${f.id}: soundfonts/${p} exists`);
  }
});

test("delivery rules: bundled <= 35 MB, server fonts carry /soundfonts/<file>", () => {
  for (const f of fonts) {
    if (f.delivery === "bundled") assert.ok(f.bytes <= 35 * 1024 * 1024, `${f.id}: ${f.bytes} bytes is too big to bundle; use delivery=server`);
    else assert.equal(f.serverPath, `/soundfonts/${f.file}`, `${f.id}: serverPath`);
  }
});

test("no committed .sf2 binaries outside soundfonts/vendor (GeneralUser-GS predates the catalog)", () => {
  const tracked = execFileSync("git", ["ls-files", "*.sf2", "*.SF2"], { cwd: root, encoding: "utf8" }).split("\n").filter(Boolean);
  const stray = tracked.filter((p) => !p.startsWith("soundfonts/vendor/") && p !== "public/static/GeneralUser-GS.sf2");
  assert.deepEqual(stray, []);
});
