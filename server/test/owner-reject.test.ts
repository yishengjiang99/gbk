// Owner 1-star rejection + artist feedback loop (docs/social-api.md "Owner rejection" / "Artist feedback").
import test from "node:test";
import assert from "node:assert/strict";
import { ScriptModel, reply } from "./helpers.ts";
import { startServer, login } from "./ws-helpers.ts";
import { WorkstationController } from "../../src/workstation/controller.ts";
import { buildAllTools } from "../../src/webmcp/registry.ts";
import { runTool } from "../../src/webmcp/tools.ts";
import { mkdtempSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import Fastify from "fastify";
import { ShareStore } from "../src/persistence/shares.ts";
import { SocialStore } from "../src/persistence/social.ts";
import { FeedbackStore } from "../src/persistence/feedback.ts";
import { seoRoutes } from "../src/routes/seo.ts";
import type { Config } from "../src/config.ts";

type Who = { cookie: string; csrf: string };
const H = (a: Who) => ({ "content-type": "application/json", origin: "http://composer.test", "x-gbk-csrf": a.csrf, cookie: a.cookie + "; gbk_csrf=" + a.csrf, "x-gbk-test": "1" });
let base: unknown = null;
async function project(name: string) {
  if (!base) { const c = new WorkstationController(); c.host.checkpoint = async () => {}; const tools = new Map(buildAllTools(c).map((t) => [t.name, t])); const sig = new AbortController().signal;
    await runTool(c, tools.get("gbk_create_project")!, { name }, sig); await runTool(c, tools.get("gbk_generate_arrangement")!, { style: "baroque", bars: 2, seed: 1 }, sig); base = c.project; }
  return { ...(base as object), name };
}
const GATE = { ok: true, score: 81.5, checks: [
  { id: "register", value: { pctNoteTimeAtOrAboveC5: 31.2, medianPitch: 70 } }, { id: "motif", value: { motif3Recurrence: 0.12, literalShare: 0.7, variedShare: 0.1, unrelatedShare: 0.2 } },
  { id: "texture", value: { densityContrast: 0.2, activeTrackRange: 1 } }, { id: "loudness", value: { lufs: -15.1 } }, { id: "truePeak", value: { truePeakDb: -1.4 } },
  { id: "lowBand", value: { lowBandShare: 0.09 } }, { id: "brightness", value: { centroidHz: 2300 } }, { id: "length", value: { durationSec: 95 } }, { id: "emptyTracks", value: [] }] };

test("owner 1 star removes a song everywhere, archives it, and feeds the artist's rejected summary", async () => {
  const s = await startServer(new ScriptModel([() => reply("x")]), { COMPOSER_ADMIN_USERS: "carol", COMPOSER_ACCESS_CODES: "alice:code-a,bob:code-b,carol:code-c,yj:code-y" });
  try {
    const alice = await login(s.base, "code-a"), bob = await login(s.base, "code-b"), carol = await login(s.base, "code-c"), yj = await login(s.base, "code-y");
    // carol (an admin) is not the owner; yj takes the owner handle
    assert.equal((await (await fetch(s.base + "/api/me/settings", { method: "PATCH", headers: H(yj), body: JSON.stringify({ handle: "yishengjiang" }) })).json()).handle_changed, true);
    assert.equal((await (await fetch(s.base + "/api/me", { headers: H(yj) })).json()).is_owner, true);
    assert.equal((await (await fetch(s.base + "/api/me", { headers: H(carol) })).json()).is_owner, false);
    const mk = async (t: string) => { const r = await fetch(s.base + "/api/shares", { method: "POST", headers: H(alice), body: JSON.stringify({ title: t, project: await project(t), public: true }) }); assert.equal(r.status, 200); return (await r.json()).slug as string; };
    const a = await mk("Fugue <b>One</b>"), b = await mk("Keeper Two"), c = await mk("Gated Three");
    await fetch(s.base + "/api/songs/" + a + "/meta", { method: "PATCH", headers: H(alice), body: JSON.stringify({ tags: ["fugue"] }) });
    const rate = (who: Who, slug: string, stars: number) => fetch(s.base + "/api/shares/" + slug + "/rating", { method: "PUT", headers: H(who), body: JSON.stringify({ stars }) });
    const inFeed = async (slug: string, q = "?sort=new") => (await (await fetch(s.base + "/api/feed" + q)).json()).items.some((i: { slug: string }) => i.slug === slug);

    // listener and admin 1 stars are ordinary ratings
    for (const who of [bob, carol]) { const r = await rate(who, a, 1); assert.equal(r.status, 200); const j = await r.json(); assert.equal(j.rejected, undefined); }
    assert.equal(await inFeed(a), true); assert.equal((await fetch(s.base + "/api/songs/" + a)).status, 200);
    // the owner's 2-5 stars are ordinary too (and count in the public average, as before)
    let r = await rate(yj, b, 5); assert.deepEqual(await r.json(), { rating_avg: 5, rating_count: 1, my_rating: 5 });

    // artist attaches its gate report to c; strangers can't
    assert.equal((await fetch(s.base + "/api/shares/" + c + "/metrics", { method: "PUT", headers: H(bob), body: JSON.stringify({ gate: GATE }) })).status, 404);
    assert.equal((await fetch(s.base + "/api/shares/" + c + "/metrics", { method: "PUT", headers: H(alice), body: JSON.stringify({ metrics: { nope: 1 } }) })).status, 422);
    r = await fetch(s.base + "/api/shares/" + c + "/metrics", { method: "PUT", headers: H(alice), body: JSON.stringify({ gate: GATE }) });
    assert.equal(r.status, 200); const put = await r.json(); assert.equal(put.source, "gate"); assert.equal(put.metrics.centroidHz, 2300); assert.equal(put.gate_score, 81.5);

    // owner 1 star = delete
    r = await rate(yj, a, 1); assert.equal(r.status, 200); const rj = await r.json(); assert.equal(rj.rejected, true); assert.equal(rj.removed, true);
    assert.equal((await rate(yj, a, 1)).status, 200, "idempotent");
    assert.equal((await rate(yj, c, 1)).status, 200);

    // gone from every surface
    assert.equal(await inFeed(a), false); assert.equal(await inFeed(a, ""), false); assert.equal(await inFeed(a, "?sort=top"), false);
    assert.equal((await (await fetch(s.base + "/api/tags/fugue")).json()).items.length, 0);
    assert.ok(!(await (await fetch(s.base + "/api/tags/top")).json()).tags.some((t: { tag: string }) => t.tag === "fugue"));
    const prof = await (await fetch(s.base + "/api/users/alice")).json(); assert.deepEqual(prof.songs.map((x: { slug: string }) => x.slug), [b]); assert.equal(prof.user.song_count, 1);
    for (const who of [null, alice, yj]) {
      const hd = who ? H(who) : {};
      assert.equal((await fetch(s.base + "/api/songs/" + a, { headers: hd })).status, 404);
      assert.equal((await fetch(s.base + "/api/shares/" + a, { headers: hd })).status, 404);
      assert.equal((await fetch(s.base + "/api/shares/" + a + "/media/midi", { headers: hd })).status, 404);
      assert.equal((await fetch(s.base + "/api/shares/" + a + "/comments", { headers: hd })).status, 404);
    }
    assert.ok(!(await (await fetch(s.base + "/sitemap-songs-1.xml")).text()).includes(a));
    assert.ok(!(await (await fetch(s.base + "/api/shares")).json()).shares.some((x: { slug: string }) => x.slug === a));
    assert.ok(!(await (await fetch(s.base + "/api/shares?mine=1", { headers: H(alice) })).json()).shares.some((x: { slug: string }) => x.slug === a));
    // the artist can't republish, edit or delete the archived song
    assert.equal((await fetch(s.base + "/api/shares/" + a, { method: "PATCH", headers: H(alice), body: JSON.stringify({ public: true }) })).status, 404);
    assert.equal((await fetch(s.base + "/api/shares/" + a, { method: "DELETE", headers: (({ "content-type": _ct, ...h }) => h)(H(alice)) })).status, 404);
    assert.equal((await fetch(s.base + "/api/songs/" + a + "/meta", { method: "PATCH", headers: H(alice), body: JSON.stringify({ tags: ["x1"] }) })).status, 404);

    // private archive: share row + media kept, one rejection record with project and MIDI snapshot
    const db = s.shares.database;
    const row = db.prepare("SELECT public, rejected_at, midi IS NOT NULL AS hm FROM shares WHERE slug = ?").get(a) as { public: number; rejected_at: number | null; hm: number };
    assert.equal(row.public, 0); assert.ok(row.rejected_at); assert.equal(row.hm, 1);
    const arch = db.prepare("SELECT COUNT(*) AS n, MAX(reason) AS reason, MAX(stars) AS stars, MAX(midi IS NOT NULL) AS hm, MAX(length(project_json)) AS pj FROM song_rejections WHERE slug = ?").get(a) as { n: number; reason: string; stars: number; hm: number; pj: number };
    assert.deepEqual({ n: arch.n, reason: arch.reason, stars: arch.stars, hm: arch.hm }, { n: 1, reason: "owner_1_star", stars: 1, hm: 1 }); assert.ok(arch.pj > 100);

    // rejected summary: the artist, the owner and admins; nobody else
    const url = s.base + "/api/artists/alice/rejected";
    assert.equal((await fetch(url)).status, 401);
    assert.equal((await fetch(url, { headers: H(bob) })).status, 404);
    for (const who of [carol, yj]) assert.equal((await fetch(url, { headers: H(who) })).status, 200);
    const tok = decodeURIComponent(alice.cookie.split(";").map((x) => x.trim()).find((x) => x.startsWith("gbk_cs="))!.split("=")[1]);
    const sum = await (await fetch(url, { headers: { authorization: "Bearer " + tok } })).json();
    assert.equal(sum.schema, "gbk.feedback.v1"); assert.equal(sum.artist.handle, "alice"); assert.equal(sum.rejected.count, 2);
    const ra = sum.rejected.items.find((x: { slug: string }) => x.slug === a), rc = sum.rejected.items.find((x: { slug: string }) => x.slug === c);
    assert.equal(ra.title, "Fugue <b>One</b>", "JSON carries raw text; clients escape"); assert.equal(ra.metrics_source, "server");
    assert.equal(typeof ra.metrics.pctNoteTimeAtOrAboveC5, "number"); assert.ok(ra.metrics.durationSec > 0); assert.equal(ra.metrics.emptyTracks, 0);
    assert.equal(rc.metrics_source, "gate"); assert.equal(rc.metrics.lufs, -15.1); assert.equal(rc.metrics.lowBandShare, 0.09); assert.equal(rc.metrics.motif3Recurrence, 0.12);
    assert.equal(rc.metrics.durationSec, 95, "the gate's render length wins over the server's MIDI estimate");
    assert.equal(sum.rejected.metrics_mean.centroidHz, 2300);
    assert.deepEqual(sum.rated.items.map((x: { slug: string; stars: number; rejected: boolean }) => [x.slug, x.stars, x.rejected]).sort(), [[a, 1, true], [b, 5, false], [c, 1, true]].sort());

    // restore (nice-to-have): owner/admin only; the song comes back and the owner's 1 star is cleared
    assert.equal((await fetch(s.base + "/api/admin/rejections/" + a + "/restore", { method: "POST", body: "{}", headers: H(alice) })).status, 403);
    assert.equal((await fetch(s.base + "/api/admin/rejections/" + b + "/restore", { method: "POST", body: "{}", headers: H(yj) })).status, 404);
    r = await fetch(s.base + "/api/admin/rejections/" + a + "/restore", { method: "POST", body: "{}", headers: H(yj) }); assert.equal(r.status, 200);
    assert.equal(await inFeed(a), true); const back = await (await fetch(s.base + "/api/songs/" + a, { headers: H(yj) })).json(); assert.equal(back.my_rating, null); assert.equal(back.rating_count, 2);
    assert.equal((await (await fetch(url, { headers: H(yj) })).json()).rejected.count, 1);
    // ...and a second owner 1 star rejects it again
    assert.equal((await (await rate(yj, a, 1)).json()).rejected, true); assert.equal(await inFeed(a), false);
    assert.equal((await (await fetch(url, { headers: H(yj) })).json()).rejected.count, 2);

    // rate limit on the summary
    let last = 200; for (let i = 0; i < 40 && last !== 429; i++) last = (await fetch(url, { headers: H(carol) })).status;
    assert.equal(last, 429);
  } finally { await s.app.close(); }
});

test("store: a rejected song stays archived (no republish, autosave forks a new row, project delete spares it); /s/<slug> is a 404", async () => {
  const shares = new ShareStore(":memory:"); const social = new SocialStore(shares.database); const fb = new FeedbackStore(shares.database);
  social.ensureProfile("u1", "Alice");
  const proj = JSON.stringify({ name: "x", tracks: [{ id: "t1", name: "Piano" }, { id: "t2", name: "Empty" }], notes: [{ trackId: "t1", tick: 0, duration: 960, pitch: 76 }, { trackId: "t1", tick: 960, duration: 2880, pitch: 48 }], tempos: [{ tick: 0, microPerQuarter: 500000 }], ppq: 480 });
  const { row } = shares.upsertAutosave({ owner: "u1", projectId: "p1", title: "Song", projectJson: proj });
  shares.setPublic(row.slug, true);
  const m = fb.measure(row.id, "u1", proj)!; assert.deepEqual(m.metrics, { pctNoteTimeAtOrAboveC5: 25, durationSec: 4, emptyTracks: 1, bpm: 120, introSec: 0, fullTextureSec: 0 }); assert.equal(m.source, "server");
  assert.equal(shares.reject(row.id), true); assert.equal(shares.reject(row.id), false, "idempotent");
  assert.equal(fb.reject({ shareId: row.id, slug: row.slug, owner: "u1", title: "Song", stars: 1, ratedBy: "yj", reason: "owner_1_star", projectJson: proj, midi: null, metrics: m }), true);
  assert.equal(fb.reject({ shareId: row.id, slug: row.slug, owner: "u1", title: "Song", stars: 1, ratedBy: "yj", reason: "owner_1_star", projectJson: proj, midi: null, metrics: m }), false, "second record ignored");
  shares.setPublic(row.slug, true); assert.equal(shares.byId(row.id)!.public, 0, "no republish");
  const again = shares.upsertAutosave({ owner: "u1", projectId: "p1", title: "Song", projectJson: proj }); assert.equal(again.created, true); assert.notEqual(again.row.id, row.id);
  shares.deleteByProject("u1", "p1"); assert.ok(shares.byId(row.id), "archive kept"); assert.equal(shares.byId(again.row.id), null);
  assert.equal(shares.list({ owner: "u1", limit: 10, offset: 0 }).length, 0);
  // /s/<slug>: the rejected song is "Song not found" (404); an ordinary private song keeps the 200 shell
  const dir = mkdtempSync(join(tmpdir(), "rej-")); const shellFile = join(dir, "index.html"); writeFileSync(shellFile, "<!doctype html><html><head><title>Generic</title></head><body><div id=root></div></body></html>");
  const app = Fastify(); seoRoutes(app, { publicOrigin: "https://compose.test" } as Config, shares.database, { shellFile, ogDir: join(dir, "og") }); await app.ready();
  const priv = shares.create({ owner: "u1", title: "Private", projectJson: proj, public: false });
  assert.equal((await app.inject("/s/" + row.slug)).statusCode, 404);
  assert.equal((await app.inject("/s/" + priv.slug)).statusCode, 200);
  // restore re-publishes; account deletion clears the archive with the rows
  shares.unreject(row.id); assert.equal(shares.byId(row.id)!.public, 1); fb.restore(row.id, "yj"); assert.equal(fb.rejections("u1", 10).count, 0);
  shares.deleteOwner("u1"); assert.equal(fb.rejection(row.id), null); assert.equal(fb.metrics(row.id), null);
  await app.close();
});
