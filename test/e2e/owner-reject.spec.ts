// Owner rejection (docs/social-api.md "Owner rejection"): on the iPhone feed view the owner's 1 star asks first,
// cancel keeps the song, confirm removes the card and the song (404). Seeds one song via the API and cleans it up
// (restore, then the artist deletes it).
import { test, expect, type APIRequestContext } from "@playwright/test";
import { readFileSync } from "node:fs";

const project = JSON.parse(readFileSync(new URL("../fixtures/social-song.json", import.meta.url), "utf8"));
async function apiLogin(req: APIRequestContext, base: string, code: string) {
  const csrf = (await (await req.get("/api/session")).json()).csrf as string;
  const r = await req.post("/api/login", { headers: { origin: base, "x-gbk-csrf": csrf }, data: { code } }); expect(r.ok()).toBeTruthy();
  return { origin: base, "x-gbk-csrf": (await r.json()).csrf as string, "x-gbk-test": "1" };
}

test("iphone owner reject: the owner's 1 star asks first, then removes the song", async ({ page, browser, baseURL }) => {
  const base = new URL(baseURL!).origin;
  const artist = await browser.newContext({ baseURL }); const ah = await apiLogin(artist.request, base, "e2e-code");
  const title = "Owner Reject E2E " + (Date.now() % 100000);
  const cr = await artist.request.post("/api/shares", { headers: ah, data: { title, project, public: true } }); expect(cr.ok(), await cr.text()).toBeTruthy();
  const slug = (await cr.json()).slug as string;
  const oh = await apiLogin(page.request, base, "e2e-code-7");
  try {
    const hs = await page.request.patch("/api/me/settings", { headers: oh, data: { handle: "yishengjiang" } });
    expect([200, 403]).toContain(hs.status()); // 403: handle already set on a reused data dir
    expect((await (await page.request.get("/api/me")).json()).is_owner).toBe(true);
    await page.goto("/feed?sort=new");
    const card = page.getByTestId("feed-card").filter({ hasText: title }).first();
    await expect(card).toBeVisible();
    await expect(card.getByTestId("stars")).toHaveAttribute("data-owner", "1");
    // cancel: nothing happens
    let asked = "";
    page.once("dialog", (d) => { asked = d.message(); void d.dismiss(); });
    await card.getByTestId("star-1").click();
    await expect.poll(() => asked).toContain("remove this song");
    await expect(card).toBeVisible();
    expect((await page.request.get("/api/songs/" + slug)).status()).toBe(200);
    // confirm: the card goes and the song is gone everywhere
    page.once("dialog", (d) => void d.accept());
    await card.getByTestId("star-1").click();
    await expect(page.getByTestId("feed-card").filter({ hasText: title })).toHaveCount(0);
    expect((await page.request.get("/api/songs/" + slug)).status()).toBe(404);
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    expect(overflow).toBeLessThanOrEqual(0);
  } finally {
    await page.request.post("/api/admin/rejections/" + slug + "/restore", { headers: oh, data: {} });
    await artist.request.delete("/api/shares/" + slug, { headers: ah });
    await artist.close();
  }
});
