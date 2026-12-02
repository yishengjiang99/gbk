// The feed view's visualization picker on WebKit iPhone (real Composer server): piano by default; the rail chip opens a
// small radio menu (16px, never over the "Swipe up" cue, closes on Escape / outside tap); every mode switches every card
// and survives a reload; the rail never overlaps the meta or the cue on short screens. Seeds two public songs, deletes them after.
import { test, expect, type APIRequestContext, type Page } from "@playwright/test";
import { readFileSync } from "node:fs";

const project = JSON.parse(readFileSync(new URL("../fixtures/social-song.json", import.meta.url), "utf8"));
const SHOTS = process.env.GBK_FEED_VIZ_SHOTS ?? "/workspace";
const KEY = "gbk_feed_viz_mode";
// Test-traffic marker: excluded from analytics.
test.use({ extraHTTPHeaders: { "X-GBK-Test": "1" } });
test.beforeEach(async ({ page }) => {
  test.skip(test.info().project.name !== "mobile-webkit", "WebKit iPhone only");
  // Headless Linux WebKit has no audio output: stand in a silent media element (as feed-scroll-cue.spec does) whose
  // clock advances while "playing", so the playing card's visualization moves.
  await page.addInitScript(() => {
    const w = window as unknown as Record<string, unknown>; delete w.AudioContext; delete w.webkitAudioContext;
    const off = new WeakSet<HTMLMediaElement>(); const on = new WeakSet<HTMLMediaElement>();
    const base = new WeakMap<HTMLMediaElement, number>(); const since = new WeakMap<HTMLMediaElement, number>();
    const now = (el: HTMLMediaElement) => (base.get(el) ?? 0) + (since.has(el) ? (performance.now() - since.get(el)!) / 1000 : 0);
    Object.defineProperty(HTMLMediaElement.prototype, "paused", { configurable: true, get(this: HTMLMediaElement) { return !on.has(this) || off.has(this); } });
    Object.defineProperty(HTMLMediaElement.prototype, "duration", { configurable: true, get() { return 30; } });
    Object.defineProperty(HTMLMediaElement.prototype, "currentTime", { configurable: true, get(this: HTMLMediaElement) { return now(this); }, set(this: HTMLMediaElement, v: number) { base.set(this, Number(v) || 0); if (since.has(this)) since.set(this, performance.now()); } });
    HTMLMediaElement.prototype.play = function (this: HTMLMediaElement) { if (!since.has(this)) since.set(this, performance.now()); on.add(this); off.delete(this); return Promise.resolve(); };
    HTMLMediaElement.prototype.pause = function (this: HTMLMediaElement) { base.set(this, now(this)); since.delete(this); off.add(this); };
    const srcs = new WeakMap<HTMLMediaElement, string>();
    Object.defineProperty(HTMLMediaElement.prototype, "src", { configurable: true, get(this: HTMLMediaElement) { return srcs.get(this) ?? ""; }, set(this: HTMLMediaElement, v: string) { srcs.set(this, v); } });
    HTMLMediaElement.prototype.load = function () { /* no media pipeline */ };
  });
});

async function apiLogin(req: APIRequestContext, base: string, code: string) {
  const csrf = (await (await req.get("/api/session")).json()).csrf as string;
  const r = await req.post("/api/login", { headers: { origin: base, "x-gbk-csrf": csrf }, data: { code } }); expect(r.ok()).toBeTruthy();
  return { origin: base, "x-gbk-csrf": (await r.json()).csrf as string };
}
function silentWav(sec = 6, rate = 8000) {
  const n = sec * rate, b = Buffer.alloc(44 + n * 2);
  b.write("RIFF", 0); b.writeUInt32LE(36 + n * 2, 4); b.write("WAVE", 8); b.write("fmt ", 12); b.writeUInt32LE(16, 16); b.writeUInt16LE(1, 20); b.writeUInt16LE(1, 22);
  b.writeUInt32LE(rate, 24); b.writeUInt32LE(rate * 2, 28); b.writeUInt16LE(2, 32); b.writeUInt16LE(16, 34); b.write("data", 36); b.writeUInt32LE(n * 2, 40); return b;
}
/** Two public songs at the top of /feed?sort=new (card 2 has an HTML-looking track name); returns a cleanup. */
async function seed(page: Page, baseURL: string, label: string) {
  const base = new URL(baseURL).origin;
  const owner = await page.context().browser()!.newContext({ baseURL, extraHTTPHeaders: { "X-GBK-Test": "1" } }); const oh = await apiLogin(owner.request, base, "e2e-code");
  const slugs: string[] = [];
  const hostile = { ...project, tracks: project.tracks.map((t: { name: string }, i: number) => (i ? t : { ...t, name: "<img src=x onerror=alert(1)>" })) };
  for (const [t, proj] of [["Viz Two", hostile], ["Viz One", project]] as const) {
    const r = await owner.request.post("/api/shares", { headers: oh, data: { title: `${t} ${label} ${Date.now() % 100000}`, project: proj, public: true } });
    expect(r.ok(), `POST /api/shares -> ${r.status()}`).toBeTruthy(); const { slug } = await r.json() as { slug: string };
    expect((await owner.request.put(`/api/shares/${slug}/media/wav`, { headers: { ...oh, "content-type": "audio/wav" }, data: silentWav() })).ok()).toBeTruthy();
    slugs.push(slug);
  }
  return async () => { for (const s of slugs) await owner.request.delete(`/api/shares/${s}`, { headers: oh }); await owner.close(); };
}
const noOverflow = (page: Page) => page.evaluate(() => document.scrollingElement!.scrollWidth <= innerWidth);
const modes = (page: Page) => page.getByTestId("card-pianoroll").evaluateAll((cs) => cs.map((c) => c.getAttribute("data-viz-mode")));
/** Distinct colors in a coarse sample of the canvas (a blank or flat canvas has 1-2). */
const colorCount = (page: Page, i = 0) => page.getByTestId("card-pianoroll").nth(i).evaluate((el) => {
  const c = el as HTMLCanvasElement, d = c.getContext("2d")!.getImageData(0, 0, c.width, c.height).data, set = new Set<number>();
  for (let y = 0; y < c.height; y += 7) for (let x = 0; x < c.width; x += 7) { const k = (y * c.width + x) * 4; set.add((d[k] << 16) | (d[k + 1] << 8) | d[k + 2]); }
  return set.size;
});
async function openFeed(page: Page) {
  await page.goto("/feed?sort=new");
  await expect(page.getByTestId("feed-card").nth(1)).toBeAttached({ timeout: 30_000 });
  await expect(page.getByTestId("feed-scroll-cue")).toBeVisible({ timeout: 30_000 });
}
const intersects = (a: { x: number; y: number; width: number; height: number }, b: { x: number; y: number; width: number; height: number }) =>
  a.x < b.x + b.width && b.x < a.x + a.width && a.y < b.y + b.height && b.y < a.y + a.height;

test("iphone feed view viz: piano by default, picker picks falling for every card, survives reload", async ({ page, baseURL }) => {
  const cleanup = await seed(page, baseURL!, "fall");
  try {
    await openFeed(page);
    const card = page.getByTestId("feed-card").first();
    expect(await modes(page)).toEqual(expect.arrayContaining(["piano"])); expect(new Set(await modes(page))).toEqual(new Set(["piano"]));
    await expect(card.getByTestId("card-pianoroll")).toHaveAttribute("aria-label", "piano-roll and spectrum");
    expect(await page.evaluate((k) => localStorage.getItem(k), KEY)).toBeNull();
    // the chip matches the rail
    const chip = card.getByTestId("card-viz"); await expect(chip).toHaveAttribute("aria-label", "Visualization");
    const box = (await chip.boundingBox())!; expect(Math.round(box.width)).toBe(46); expect(Math.round(box.height)).toBe(46);
    // open: radios, 16px, piano checked, inside the viewport, clear of the cue
    await chip.tap();
    const menu = card.getByTestId("viz-menu"); await expect(menu).toBeVisible();
    await expect(menu.getByRole("radio")).toHaveText(["Piano", "Falling", "Waveform", "Lanes", "Radial", "Particles"]);
    await expect(menu.getByRole("radio", { name: "Piano" })).toHaveAttribute("aria-checked", "true");
    for (const fs of await menu.getByRole("radio").evaluateAll((bs) => bs.map((b) => getComputedStyle(b).fontSize))) expect(fs).toBe("16px");
    const cue = card.getByTestId("feed-scroll-cue"); await expect(cue).toBeVisible();
    expect(intersects((await menu.boundingBox())!, (await cue.boundingBox())!)).toBe(false);
    const mb = (await menu.boundingBox())!; expect(mb.x).toBeGreaterThanOrEqual(0); expect(mb.x + mb.width).toBeLessThanOrEqual(page.viewportSize()!.width);
    expect(await noOverflow(page)).toBe(true);
    // Escape closes; a tap outside closes
    await page.keyboard.press("Escape"); await expect(menu).toHaveCount(0);
    await chip.tap(); await expect(menu).toBeVisible();
    await card.getByTestId("card-title").tap(); await expect(menu).toHaveCount(0);
    // pick Falling: every card switches live, saved on the device
    await chip.tap(); await menu.getByRole("radio", { name: "Falling" }).tap();
    await expect(menu).toHaveCount(0);
    await expect.poll(() => modes(page)).toEqual(["falling", "falling"]);
    await expect(card.getByTestId("card-pianoroll")).toHaveAttribute("aria-label", "falling notes");
    expect(await page.evaluate((k) => localStorage.getItem(k), KEY)).toBe("falling");
    await expect(card).toHaveAttribute("data-playing", "1", { timeout: 30_000 }); // the first tap unlocked audio
    await page.waitForTimeout(1_500);
    expect(await colorCount(page)).toBeGreaterThan(4);
    await expect(cue).toBeVisible(); // the cue still shows
    expect(await noOverflow(page)).toBe(true);
    await page.screenshot({ path: `${SHOTS}/feed-viz-falling.png` });
    // reload: still falling
    await page.reload();
    await expect(page.getByTestId("feed-card").nth(1)).toBeAttached({ timeout: 30_000 });
    await expect.poll(() => modes(page)).toEqual(["falling", "falling"]);
    await page.getByTestId("feed-card").first().getByTestId("card-viz").tap();
    await expect(page.getByTestId("viz-menu").getByRole("radio", { name: "Falling" })).toHaveAttribute("aria-checked", "true");
  } finally { await cleanup(); }
});

test("iphone feed view viz: lanes draws a row per track, names stay text on the canvas", async ({ page, baseURL }) => {
  const cleanup = await seed(page, baseURL!, "lanes");
  try {
    await openFeed(page);
    const card = page.getByTestId("feed-card").first();
    await card.getByTestId("card-viz").tap();
    await card.getByTestId("viz-menu").getByRole("radio", { name: "Lanes" }).tap();
    await expect.poll(() => modes(page)).toEqual(["lanes", "lanes"]);
    await expect(card.getByTestId("card-pianoroll")).toHaveAttribute("aria-label", "instrument lanes");
    expect(await page.evaluate((k) => localStorage.getItem(k), KEY)).toBe("lanes");
    await expect(card).toHaveAttribute("data-playing", "1", { timeout: 30_000 });
    await page.waitForTimeout(1_500);
    expect(await colorCount(page)).toBeGreaterThan(4);
    expect(await colorCount(page, 1)).toBeGreaterThan(4); // paused card 2: lanes overview
    expect(await page.locator("[data-testid=feed] img").count()).toBe(0); // the HTML-looking track name never became markup
    await expect(card.getByTestId("feed-scroll-cue")).toBeVisible();
    expect(await noOverflow(page)).toBe(true);
    await page.screenshot({ path: `${SHOTS}/feed-viz-lanes.png` });
  } finally { await cleanup(); }
});

for (const [mode, label, aria] of [["waveform", "Waveform", "waveform and spectrum"], ["radial", "Radial", "circle of fifths"], ["particles", "Particles", "note particles"]] as const) {
  test(`iphone feed view viz: ${mode} draws on every card, survives reload`, async ({ page, baseURL }) => {
    const cleanup = await seed(page, baseURL!, mode);
    try {
      await openFeed(page);
      const card = page.getByTestId("feed-card").first();
      await card.getByTestId("card-viz").tap();
      const menu = card.getByTestId("viz-menu");
      expect(intersects((await menu.boundingBox())!, (await card.getByTestId("feed-scroll-cue").boundingBox())!)).toBe(false);
      await menu.getByRole("radio", { name: label }).tap();
      await expect.poll(() => modes(page)).toEqual([mode, mode]);
      await expect(card.getByTestId("card-pianoroll")).toHaveAttribute("aria-label", aria);
      expect(await page.evaluate((k) => localStorage.getItem(k), KEY)).toBe(mode);
      await expect(card).toHaveAttribute("data-playing", "1", { timeout: 30_000 });
      await page.waitForTimeout(mode === "particles" ? 2_500 : 1_500);
      expect(await colorCount(page)).toBeGreaterThan(4);
      expect(await colorCount(page, 1)).toBeGreaterThan(2); // paused card 2 has its overview
      await expect(card.getByTestId("feed-scroll-cue")).toBeVisible();
      expect(await noOverflow(page)).toBe(true);
      await page.screenshot({ path: `${SHOTS}/feed-viz-${mode}.png` });
      await page.reload();
      await expect(page.getByTestId("feed-card").nth(1)).toBeAttached({ timeout: 30_000 });
      await expect.poll(() => modes(page)).toEqual([mode, mode]);
      await page.getByTestId("feed-card").first().getByTestId("card-viz").tap();
      await expect(page.getByTestId("viz-menu").getByRole("radio", { name: label })).toHaveAttribute("aria-checked", "true");
    } finally { await cleanup(); }
  });
}

test("iphone feed view viz: the rail never overlaps the meta or the cue on short screens", async ({ page, baseURL }) => {
  const cleanup = await seed(page, baseURL!, "rail");
  try {
    for (const vp of [{ width: 390, height: 664 }, { width: 375, height: 667 }, { width: 375, height: 600 }, { width: 375, height: 540 }]) {
      await page.setViewportSize(vp);
      await openFeed(page);
      const card = page.getByTestId("feed-card").first(), rail = card.getByTestId("card-rail");
      await expect(rail.locator(":scope > button, :scope > .so-vizpick > button")).toHaveCount(6);
      const geo = await card.evaluate((c) => {
        const r = (s: string) => { const b = c.querySelector(s)!.getBoundingClientRect(); return { x: b.x, y: b.y, width: b.width, height: b.height, bottom: b.bottom }; };
        return { rail: r(".so-side"), meta: r(".so-meta"), roll: r(".so-rollwrap"), cue: r("[data-testid=feed-scroll-cue]"), level: c.querySelector(".so-side")!.getAttribute("data-rail") };
      });
      const tag = `${vp.width}x${vp.height} rail level ${geo.level}`;
      expect(geo.rail.bottom, tag).toBeLessThanOrEqual(geo.roll.bottom);
      expect(geo.rail.bottom, tag).toBeLessThanOrEqual(geo.meta.y);
      expect(intersects(geo.rail, geo.meta), tag).toBe(false);
      expect(intersects(geo.rail, geo.cue), tag).toBe(false);
      expect(geo.rail.x, tag).toBeGreaterThanOrEqual(0);
      expect(await noOverflow(page), tag).toBe(true);
      // the menu still opens inside the card, clear of the cue
      await card.getByTestId("card-viz").tap();
      const mb = (await card.getByTestId("viz-menu").boundingBox())!, cb = (await card.boundingBox())!;
      expect(mb.y, tag).toBeGreaterThanOrEqual(cb.y); expect(mb.x, tag).toBeGreaterThanOrEqual(0);
      expect(intersects(mb, geo.cue), tag).toBe(false);
      await page.keyboard.press("Escape");
      if (vp.height === 600) await page.screenshot({ path: `${SHOTS}/feed-viz-rail-375x600.png` });
    }
  } finally { await cleanup(); }
});
