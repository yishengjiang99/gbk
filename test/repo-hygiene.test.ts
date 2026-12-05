import test from "node:test";
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";

test("Python bytecode is git-ignored (was committed twice: 1a64cb5, 257acd0)", () => {
  for (const p of ["docs/asc/scripts/__pycache__/push_listing.cpython-312.pyc", "ios/scripts/__pycache__/check-asc-versioncpython-313.pyc"]) {
    const r = spawnSync("git", ["check-ignore", "-q", "--no-index", p]);
    assert.equal(r.status, 0, `${p} is not ignored; add it to .gitignore`);
  }
});
