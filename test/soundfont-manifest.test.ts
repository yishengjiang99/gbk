import test from "node:test";
import assert from "node:assert/strict";
import { fetchSoundfontManifest } from "../src/audio/soundfont-loader.ts";

const reply = (body: string, status = 200) => (async () => new Response(body, { status })) as unknown as typeof fetch;

// Regression: dev servers and e2e have no generated manifest and answer with index.html (200). That used to throw
// "Unexpected token '<'" from r.json() and get reported to /api/client-errors on every page load.
test("fetchSoundfontManifest: returns entries, and null (never throws) for HTML, empty, 404 or junk", async () => {
  assert.deepEqual(await fetchSoundfontManifest(reply('[{"id":"a","path":"static/a.sf2"}]')), [{ id: "a", path: "static/a.sf2" }]);
  assert.equal(await fetchSoundfontManifest(reply("<!doctype html><html></html>")), null);
  assert.equal(await fetchSoundfontManifest(reply("[]")), null);
  assert.equal(await fetchSoundfontManifest(reply("{}")), null);
  assert.equal(await fetchSoundfontManifest(reply("", 404)), null);
});
