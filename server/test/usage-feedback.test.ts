// Usage feedback loop (docs/social-api.md "Usage feedback"): per-artist summary, admin intro stats, weekly run, play exclusion.
import test from "node:test";
import assert from "node:assert/strict";
import { ScriptModel, reply } from "./helpers.ts";
import { startServer, login } from "./ws-helpers.ts";
import { UsageFeedbackStore, isoWeek, cleanImpressions } from "../src/persistence/usage-feedback.ts";
import { ShareStore } from "../src/persistence/shares.ts";
import { EventStore } from "../src/persistence/events.ts";
import { SocialStore } from "../src/persistence/social.ts";
import { METRIC_KEYS } from "../../shared/music-feedback.mjs";
import { WorkstationController } from "../../src/workstation/controller.ts";
import { buildAllTools } from "../../src/webmcp/registry.ts";
import { runTool } from "../../src/webmcp/tools.ts";

type Who = { cookie: string; csrf: string };
const H = (a: Who) => ({ "content-type": "application/json", origin: "http://composer.test", "x-gbk-csrf": a.csrf, cookie: a.cookie + "; gbk_csrf=" + a.csrf, "x-gbk-test": "1" });
const UA = "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1";
let base: unknown = null;
async function project(name: string) {
  if (!base) { const c = new WorkstationController(); c.host.checkpoint = async () => {}; const tools = new Map(buildAllTools(c).map((t) => [t.name, t])); const sig = new AbortController().signal;
    await runTool(c, tools.get("gbk_create_project")!, { name }, sig); await runTool(c, tools.get("gbk_generate_arrangement")!, { style: "baroque", bars: 2, seed: 1 }, sig); base = c.project; }
  return { ...(base as object), name };
}

test("usage feedback: summary auth + escaping-safe JSON + null metrics, admin intro stats, weekly run once per week, plays exclude bots/tests", async () => {
  const s = await startServer(new ScriptModel([() => reply("x")]), { COMPOSER_ADMIN_USERS: "carol", COMPOSER_ACCESS_CODES: "alice:code-a,bob:code-b,carol:code-c" });
  try {
    const alice = await login(s.base, "code-a"), bob = await login(s.base, "code-b"), carol = await login(s.base, "code-c");
    const mk = async (t: string) => { const r = await fetch(s.base + "/api/shares", { method: "POST", headers: H(alice), body: JSON.stringify({ title: t, project: await project(t), public: true }) }); assert.equal(r.status, 200); return (await r.json()).slug as string; };
    const hit = await mk("Hit <script>alert(1)</script>"), flop = await mk("Flop"), lone = await mk("Lone"), mid = await mk("Middle");
    // 10 anonymous listeners (real, non-test, non-bot posts): the hit is listened through, the flop skipped in 1 s
    for (let k = 0; k < 10; k++) {
      const events = [{ song: hit, dwell_ms: 40000, listen_ratio: 0.9, completed: k % 2 === 0, position: 0, feed: "for_you" }, { song: flop, dwell_ms: 1000, listen_ratio: 0.02, position: 1, feed: "for_you" },
        { song: mid, dwell_ms: k < 5 ? 6000 : 25000, listen_ratio: 0.4, position: 2, feed: "for_you" }];
      if (k === 0) events.push({ song: lone, dwell_ms: 50000, listen_ratio: 1, position: 3, feed: "for_you", completed: true } as never, { song: hit, dwell_ms: 0, listen_ratio: 0, position: -1, feed: "for_you", actions: ["share"] } as never);
      const r = await fetch(s.base + "/api/events", { method: "POST", headers: { "content-type": "application/json", "user-agent": UA, "x-gbk-install": "listener-install-" + k }, body: JSON.stringify({ session: "sess-" + k + "-abcdef", events }) });
      assert.equal((await r.json()).accepted, events.length);
    }
    // test-marked and crawler events are not stored
    for (const h of [{ "x-gbk-test": "1", "user-agent": UA }, { "user-agent": "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)" }] as Record<string, string>[])
      assert.equal((await (await fetch(s.base + "/api/events", { method: "POST", headers: { "content-type": "application/json", "x-gbk-install": "intruder-install-1", ...h }, body: JSON.stringify({ events: [{ song: flop, dwell_ms: 90000, completed: true }] }) })).json()).accepted, 0);

    const handle = (await (await fetch(s.base + "/api/me", { headers: H(alice) })).json()).handle as string; assert.ok(handle);
    s.shares.database.prepare("UPDATE profiles SET badge = 'AI artist' WHERE handle = ?").run(handle);
    const url = s.base + "/api/artists/" + handle + "/feedback";
    assert.equal((await fetch(url)).status, 401);
    assert.equal((await fetch(url, { headers: H(bob) })).status, 404, "another user's feedback is hidden");
    assert.equal((await fetch(s.base + "/api/artists/nobody-here/feedback", { headers: H(carol) })).status, 404);
    const r = await fetch(url, { headers: H(alice) }); assert.equal(r.status, 200); assert.match(r.headers.get("content-type") ?? "", /json/);
    const fb = await r.json();
    assert.equal(fb.schema, "gbk.usage-feedback.v1"); assert.equal(fb.artist.handle, handle); assert.equal(fb.totals.songs, 4);
    assert.deepEqual(fb.top.map((x: { slug: string }) => x.slug), [hit, mid]); assert.deepEqual(fb.bottom.map((x: { slug: string }) => x.slug), [flop]);
    assert.equal(fb.totals.insufficient_evidence, 1, "one play can't place a song");
    const top = fb.top[0];
    assert.equal(top.title, "Hit <script>alert(1)</script>", "raw in JSON; clients escape"); assert.equal(top.usage.impressions, 10); assert.equal(top.usage.shares, 1); assert.equal(top.usage.completed, 5); assert.equal(top.usage.skip_under_2s, 0);
    assert.equal(fb.bottom[0].usage.skip_under_2s, 1); assert.ok(top.score > fb.top[1].score && fb.top[1].score > fb.bottom[0].score);
    assert.deepEqual(Object.keys(top.metrics).sort(), [...METRIC_KEYS].sort(), "every metric present");
    assert.equal(top.metrics.lufs, null, "not measurable server-side: null"); assert.equal(typeof top.metrics.bpm, "number"); assert.ok(top.metrics.durationSec > 0); assert.equal(typeof top.metrics.introSec, "number");
    assert.equal(top.metrics_source, "server");
    // admin (carol) may read it; limit is clamped
    assert.equal((await (await fetch(url + "?limit=1", { headers: H(carol) })).json()).top.length, 1);

    // admin: intro stats + weekly run (idempotent per week, never touching targets)
    assert.equal((await fetch(s.base + "/api/admin/usage-feedback", { headers: H(bob) })).status, 403);
    assert.equal((await fetch(s.base + "/api/admin/usage-feedback")).status, 401);
    const st = await (await fetch(s.base + "/api/admin/usage-feedback", { headers: H(carol) })).json();
    assert.equal(st.intro.all.impressions, 31); assert.equal(st.intro.ai_artists.impressions, 31); assert.equal(st.intro.all.under_2s, 0.323); assert.equal(st.intro.all.under_10s, 0.484); assert.equal(st.runs.week, null);
    assert.equal((await fetch(s.base + "/api/admin/usage-feedback/run", { method: "POST", headers: H(bob), body: "{}" })).status, 403);
    const run = await (await fetch(s.base + "/api/admin/usage-feedback/run", { method: "POST", headers: H(carol), body: "{}" })).json();
    assert.deepEqual(run, { week: isoWeek(Date.now()), ran: true, artists: 1 });
    const st2 = await (await fetch(s.base + "/api/admin/usage-feedback?week=" + run.week, { headers: H(carol) })).json();
    assert.deepEqual(st2.runs.rows.map((x: { artist: string }) => x.artist), ["*", handle]);
    const ar = st2.runs.rows[1]; assert.deepEqual(ar.top.map((x: [string, number]) => x[0]), [hit, mid]); assert.ok(Array.isArray(ar.changes) && Array.isArray(ar.skipped));
    assert.equal(st2.runs.rows[0].intro.all.impressions, 31);

    // plays: crawler and X-GBK-Test plays are answered but not counted
    const play = (h: Record<string, string>) => fetch(s.base + "/api/shares/" + lone + "/play", { method: "POST", headers: h }).then((x) => x.json());
    assert.equal((await play({ "user-agent": "Twitterbot/1.0" })).play_count, 0);
    assert.equal((await play({ "user-agent": UA, "x-gbk-test": "1" })).play_count, 0);
    assert.equal((await play({ "user-agent": UA })).play_count, 1);

    // rate limit on the summary (30/min per user)
    let last = 200; for (let i = 0; i < 40 && last !== 429; i++) last = (await fetch(url, { headers: H(alice) })).status;
    assert.equal(last, 429);
  } finally { await s.app.close(); }
});

test("store: weekly run skips a week already done; window and self-impressions; bursts dropped", () => {
  let now = Date.UTC(2026, 11, 14, 4, 5); // Monday
  const shares = new ShareStore(":memory:"); const ev = new EventStore(shares.database);
  const u = new UsageFeedbackStore(shares.database, () => now);
  const social = new SocialStore(shares.database); social.ensureProfile("u1", "A");
  shares.database.prepare("UPDATE profiles SET badge = 'AI artist' WHERE user_id = 'u1'").run();
  const row = shares.create({ owner: "u1", title: "S", projectJson: JSON.stringify({ name: "S", ppq: 480, tracks: [{ id: "t", name: "Piano" }], notes: [{ trackId: "t", tick: 0, duration: 480, pitch: 60 }], tempos: [] }), public: true });
  const imp = (actor: string, at: number) => ({ actor, session: "s", share_id: row.id, dwell_ms: 30000, listen_ratio: 1, completed: true, fast_skip: false, replay: false, actions: [], position: 0, feed: "for_you", model_version: "v", client: "web", ts: at, scroll_v: null });
  ev.insert([imp("u1", now), imp("gid:x", now)]); shares.database.prepare("UPDATE impressions SET created_at = ?").run(now);
  const st = u.introStats(30); assert.equal(st.all.impressions, 1, "the artist's own listens are excluded");
  assert.equal(u.weeklyRun({ defaults: {} }, null, () => null).ran, true);
  assert.equal(u.weeklyRun({ defaults: {} }, null, () => null).ran, false, "once per ISO week");
  now += 7 * 86_400_000; assert.equal(u.weeklyRun({ defaults: {} }, null, () => null).week, "2026-W52");
  assert.equal(isoWeek(Date.UTC(2026, 0, 1)), "2026-W01"); assert.equal(isoWeek(Date.UTC(2027, 0, 1)), "2026-W53");
  // a scripted burst (20+ rows in a few seconds in one session) is dropped
  const burst = Array.from({ length: 25 }, (_, k) => ({ actor: "gid:bot", session: "b", client: "web", created_at: now + k * 100 }));
  assert.equal(cleanImpressions([...burst, { actor: "gid:ok", session: "c", client: "web", created_at: now }]).length, 1);
});
