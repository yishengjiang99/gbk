import test from "node:test";
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { readdirSync, readFileSync } from "node:fs";

test("Python bytecode is git-ignored (was committed twice: 1a64cb5, 257acd0)", () => {
  for (const p of ["docs/asc/scripts/__pycache__/push_listing.cpython-312.pyc", "ios/scripts/__pycache__/check-asc-versioncpython-313.pyc"]) {
    const r = spawnSync("git", ["check-ignore", "-q", "--no-index", p]);
    assert.equal(r.status, 0, `${p} is not ignored; add it to .gitignore`);
  }
});

const fixture = new URL("./fixtures/simctl-devices.json", import.meta.url).pathname;
const pickSimulator = new URL("../ios/scripts/pick-simulator", import.meta.url).pathname;

test("pick-simulator takes an iPhone on the newest plain iOS runtime, not a device-family runtime (#257)", () => {
  const pick = (...prefixes: string[]) => { const r = spawnSync(pickSimulator, ["--json", fixture, ...prefixes], { encoding: "utf8" }); return r.stdout.trim() || r.stderr; };
  assert.equal(pick(), "NEW-IPHONE");
  assert.equal(pick("iPad Pro 13", "iPad"), "NEW-IPAD-PRO");
  assert.equal(pick("iPad"), "NEW-IPAD-PRO");
  assert.match(pick("Vision"), /no simulator/);
});

test("workflows pick the simulator with ios/scripts/pick-simulator, not their own parser (the #257 fix landed in two copies)", () => {
  const dir = new URL("../.github/workflows/", import.meta.url);
  for (const f of readdirSync(dir)) assert.doesNotMatch(readFileSync(new URL(f, dir), "utf8"), /simctl list devices[^\n]*-j/, `${f} parses simctl itself; call scripts/pick-simulator`);
});
