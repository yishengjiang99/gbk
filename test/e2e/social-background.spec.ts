// Background playback + auto-advance for the feed view (social). Runs on desktop Chrome and WebKit iPhone (audio stubbed).
import { test, expect, type APIRequestContext, type Page } from "@playwright/test";
import { readFileSync } from "node:fs";

const project = JSON.parse(readFileSync(new URL("../fixtures/social-song.json", import.meta.url), "utf8"));
function silentWav(sec = 2, rate = 8000) {
  const n = sec * rate, b = Buffer.alloc(44 + n * 2);
  b.write("RIFF", 0); b.writeUInt32LE(36 + n * 2, 4); b.write("WAVE", 8); b.write("fmt ", 12); b.writeUInt32LE(16, 16); b.writeUInt16LE(1, 20); b.writeUInt16LE(1, 22);
  b.writeUInt32LE(rate, 24); b.writeUInt32LE(rate * 2, 28); b.writeUInt16LE(2, 32); b.writeUInt16LE(16, 34); b.write("data", 36); b.writeUInt32LE(n * 2, 40); return b;
}
async function apiLogin(req: APIRequestContext, base: string, code: string) {
  const csrf = (await (await req.get("/api/session")).json()).csrf as string;
  const r = await req.post("/api/login", { headers: { origin: base, "x-gbk-csrf": csrf }, data: { code } }); expect(r.ok()).toBeTruthy();
  return { origin: base, "x-gbk-csrf": (await r.json()).csrf as string };
}
type FA = { __gbkFeedAudio: { playing: () => number; output: () => { paused: boolean; stream: boolean } | null; ctxState: () => string | null; wants: () => boolean }; __gbkFeedEnded?: () => void };
const playing = (page: Page) => page.evaluate(() => (window as unknown as FA).__gbkFeedAudio.playing());
const output = (page: Page) => page.evaluate(() => (window as unknown as FA).__gbkFeedAudio.output());
const playingSlug = (page: Page) => page.locator('[data-testid=feed-card][data-playing="1"]').first().getAttribute("data-slug");

async function seed(owner: { request: APIRequestContext }, oh: Record<string, string>, n: number, tag: string) {
  const slugs: string[] = [];
  for (let i = 0; i < n; i++) {
    const r = await owner.request.post("/api/shares", { headers: oh, data: { title: `BG ${i} ${Date.now() % 100000}`, project, public: true } });
    expect(r.ok(), await r.text()).toBeTruthy();
    const sh = (await r.json()) as { slug: string };
    expect((await owner.request.put(`/api/shares/${sh.slug}/media/wav`, { headers: { ...oh, "content-type": "audio/wav" }, data: silentWav() })).ok()).toBeTruthy();
    expect((await owner.request.patch(`/api/songs/${sh.slug}/meta`, { headers: oh, data: { tags: [tag] } })).ok()).toBeTruthy();
    slugs.unshift(sh.slug); // newest first
  }
  return slugs;
}

async function hide(page: Page) {
  await page.evaluate(() => {
    Object.defineProperty(document, "hidden", { configurable: true, get: () => true });
    Object.defineProperty(document, "visibilityState", { configurable: true, get: () => "hidden" });
    document.dispatchEvent(new Event("visibilitychange"));
    window.dispatchEvent(new Event("pagehide"));
  });
}
async function show(page: Page) {
  await page.evaluate(() => {
    Object.defineProperty(document, "hidden", { configurable: true, get: () => false });
    Object.defineProperty(document, "visibilityState", { configurable: true, get: () => "visible" });
    document.dispatchEvent(new Event("visibilitychange"));
    window.dispatchEvent(new Event("pageshow"));
  });
}

test("social background: hiding the page (visibilitychange + pagehide) keeps the feed playing through the media element", async ({ page, browser, baseURL }) => {
  const base = new URL(baseURL!).origin;
  const owner = await browser.newContext({ baseURL }); const oh = await apiLogin(owner.request, base, "e2e-code");
  const tag = `bg${Date.now() % 1000000}`;
  const slugs = await seed(owner, oh, 2, tag);
  try {
    await page.goto(`/t/${tag}`);
    await expect(page.getByTestId("feed-card").first()).toHaveAttribute("data-slug", slugs[0]);
    await page.getByTestId("tap-to-play").click();
    await expect.poll(() => playing(page)).toBe(1);
    // the mix is routed to a media element fed by a MediaStream
    await expect.poll(() => output(page)).toEqual({ paused: false, stream: true });
    // no <audio> is connected straight to the speakers as well: only the output element plays
    expect(await page.getByTestId("feed-audio").evaluate((h) => [...h.querySelectorAll("audio")].filter((a) => !a.paused && a.dataset.testid !== "bg-audio").length)).toBe(0);
    await hide(page);
    await page.waitForTimeout(1500);
    expect(await playing(page)).toBe(1);
    expect((await output(page))?.paused).toBe(false);
    await expect(page.locator('[data-testid=feed-card]').first()).toHaveAttribute("data-playing", "1");
    // return: still playing, context running
    await show(page);
    await expect.poll(() => page.evaluate(() => (window as unknown as FA).__gbkFeedAudio.ctxState())).toBe("running");
    expect(await playing(page)).toBe(1);
    expect((await output(page))?.paused).toBe(false);
  } finally { for (const s of slugs) await owner.request.delete(`/api/shares/${s}`, { headers: oh }); await owner.close(); }
});

test("social auto-advance: a song ending plays the next card, Media Session next/previous move, the end wraps to the start", async ({ page, browser, baseURL }) => {
  const base = new URL(baseURL!).origin;
  const owner = await browser.newContext({ baseURL }); const oh = await apiLogin(owner.request, base, "e2e-code");
  const tag = `adv${Date.now() % 1000000}`;
  const slugs = await seed(owner, oh, 3, tag);
  try {
    await page.goto(`/t/${tag}`);
    const cards = page.getByTestId("feed-card");
    await expect(cards).toHaveCount(3);
    await page.getByTestId("tap-to-play").click();
    await expect.poll(() => playingSlug(page)).toBe(slugs[0]);
    // end the song while hidden: advances to the next song in the background
    await hide(page);
    await page.evaluate(() => (window as unknown as FA).__gbkFeedEnded!());
    await expect.poll(() => playingSlug(page)).toBe(slugs[1]);
    await expect(page.getByTestId("feed")).toHaveAttribute("data-active", "1");
    await show(page);
    // Media Session handlers: next, previous
    const ms = (a: string) => page.evaluate((x) => (window as unknown as { __gbkMediaSession?: Record<string, () => void> }).__gbkMediaSession?.[x]?.(), a);
    await ms("nexttrack");
    await expect.poll(() => playingSlug(page)).toBe(slugs[2]);
    await ms("nexttrack"); // end of the list (only 3 tagged songs, no next page) wraps
    await expect.poll(() => playingSlug(page)).toBe(slugs[0]);
    await ms("previoustrack");
    await expect.poll(() => playingSlug(page)).toBe(slugs[2]);
    // natural end (song plays once, ~4 s + tail): advances by itself, never loops or stops
    await expect.poll(() => playingSlug(page), { timeout: 20_000 }).toBe(slugs[0]);
    expect(await playing(page)).toBe(1);
  } finally { for (const s of slugs) await owner.request.delete(`/api/shares/${s}`, { headers: oh }); await owner.close(); }
});

test("social auto-advance: the end of a loaded page fetches the next cursor page", async ({ page, browser, baseURL }) => {
  const base = new URL(baseURL!).origin;
  const owner = await browser.newContext({ baseURL }); const oh = await apiLogin(owner.request, base, "e2e-code");
  const tag = `pg${Date.now() % 1000000}`;
  const slugs = await seed(owner, oh, 12, tag);
  try {
    await page.goto(`/t/${tag}`);
    const cards = page.getByTestId("feed-card");
    await expect(cards).toHaveCount(10);
    await page.getByTestId("tap-to-play").click();
    await expect.poll(() => playing(page)).toBe(1);
    // jump to the last loaded card via Media Session next x9
    for (let i = 0; i < 9; i++) { await page.evaluate(() => (window as unknown as { __gbkMediaSession?: Record<string, () => void> }).__gbkMediaSession?.nexttrack?.()); await page.waitForTimeout(150); }
    await expect.poll(() => playingSlug(page)).toBe(slugs[9]);
    const req = page.waitForRequest((r) => r.url().includes("/api/feed") && r.url().includes("cursor="));
    await page.evaluate(() => (window as unknown as FA).__gbkFeedEnded!());
    await req;
    await expect(cards).toHaveCount(12);
    await expect.poll(() => playingSlug(page)).toBe(slugs[10]);
  } finally { for (const s of slugs) await owner.request.delete(`/api/shares/${s}`, { headers: oh }); await owner.close(); }
});
