import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { advanceTarget, afterLoadMore } from "../src/components/social/feed-advance.ts";

test("ended advances to the next song", () => {
  assert.deepEqual(advanceTarget(0, 5, true, 1), { kind: "index", index: 1 });
  assert.deepEqual(advanceTarget(3, 5, false, 1), { kind: "index", index: 4 });
});

test("the end of a loaded page fetches the next cursor", () => {
  assert.deepEqual(advanceTarget(9, 10, true, 1), { kind: "loadMore" });
  assert.equal(afterLoadMore(10, 20), 10);
});

test("the end of the list wraps to the start; previous wraps to the end", () => {
  assert.deepEqual(advanceTarget(9, 10, false, 1), { kind: "index", index: 0 });
  assert.equal(afterLoadMore(10, 10), 0); // next page came back empty
  assert.deepEqual(advanceTarget(0, 10, false, -1), { kind: "index", index: 9 });
  assert.deepEqual(advanceTarget(4, 10, true, -1), { kind: "index", index: 3 });
  assert.deepEqual(advanceTarget(0, 0, false, 1), { kind: "none" });
});

test("no auto-stop on hide: the feed never stops playback on visibilitychange", () => {
  const app = readFileSync(new URL("../src/components/social/SocialApp.tsx", import.meta.url), "utf8");
  assert.doesNotMatch(app, /document\.hidden\) x\.stop\(\)/);
  assert.doesNotMatch(app, /visibilitychange[^\n]*stop\(/);
});

test("no sleep timer / still-listening auto-stop in the players", () => {
  for (const f of ["../src/components/social/SocialApp.tsx", "../src/components/social/crossfade.ts", "../src/components/social/live-song.ts", "../src/midireader.tsx"]) {
    const s = readFileSync(new URL(f, import.meta.url), "utf8");
    assert.doesNotMatch(s, /still listening|sleep timer/i, f);
  }
});
