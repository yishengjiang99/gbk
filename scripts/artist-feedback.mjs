#!/usr/bin/env node
// Artist feedback loop CLI (docs/social-api.md "Artist feedback"; module: shared/music-feedback.mjs).
//   pull        node scripts/artist-feedback.mjs pull --artist clarakeys [--out artists/clarakeys/rejected.json] [--origin https://compose.grepawk.com]
//               Reads GET /api/artists/<handle>/rejected -> artists/<handle>/rejected.json and GET /api/artists/<handle>/feedback ->
//               artists/<handle>/feedback.json, with the artist's bearer token from $GBK_TOKEN or --token-file
//               (default /home/box/gbk-artists/<handle>.token). The token is never printed.
//   recompute   node scripts/artist-feedback.mjs recompute (--all | --artist clarakeys) [--pull] [--targets artists/gate-targets.json] [--write]
//               The weekly target recompute from usage feedback (top vs poor/rejected songs). Logs every change (old -> new,
//               reason) to artists/recompute-log/<date>.json (git-ignored). Dry run unless --write; nothing is ever committed.
//   score       node scripts/artist-feedback.mjs score --report gate-report.json --feedback artists/clarakeys/rejected.json
//               Prints the gate report with its score down-scored by closeness to rejected songs (report.feedback says why).
//   recalibrate node scripts/artist-feedback.mjs recalibrate --artist clarakeys --feedback artists/clarakeys/rejected.json [--targets artists/gate-targets.json] [--write]
//               Tightens that artist's gate targets from owner ratings (1 star vs higher). Dry run unless --write.
import { parseArgs } from "node:util";
import { readFileSync, writeFileSync, mkdirSync, existsSync } from "node:fs";
import { dirname, join } from "node:path";
import { readdirSync } from "node:fs";
import { adjustGateScore, recalibrateTargets, recomputeTargets } from "../shared/music-feedback.mjs";

const HANDLE = /^[a-z0-9_]{3,20}$/;
const usage = () => { console.error("usage: artist-feedback.mjs pull|score|recalibrate [options] (see the header of this file)"); process.exit(2); };
const [cmd, ...rest] = process.argv.slice(2);
let a;
try { a = parseArgs({ args: rest, options: { artist: { type: "string" }, out: { type: "string" }, all: { type: "boolean" }, pull: { type: "boolean" }, log: { type: "string" }, origin: { type: "string" }, "token-file": { type: "string" }, report: { type: "string" }, feedback: { type: "string" }, targets: { type: "string" }, write: { type: "boolean" } } }).values; } catch (e) { console.error(e.message); usage(); }
const readJson = (p) => JSON.parse(readFileSync(p, "utf8"));

async function pull(artist) {
  const tokenFile = a["token-file"] || "/home/box/gbk-artists/" + artist + ".token";
  const token = process.env.GBK_TOKEN || (existsSync(tokenFile) ? readFileSync(tokenFile, "utf8").trim() : "");
  if (!token) { console.error("no token for " + artist + ": set GBK_TOKEN or --token-file"); process.exit(2); }
  const origin = (a.origin || "https://compose.grepawk.com").replace(/\/$/, "");
  const get = async (what) => { const r = await fetch(origin + "/api/artists/" + artist + "/" + what, { headers: { authorization: "Bearer " + token } }); if (!r.ok) { console.error("GET " + what + ": HTTP " + r.status); process.exit(1); } return r.json(); };
  const rej = await get("rejected?limit=200"), fb = await get("feedback?limit=10");
  const out = a.out || "artists/" + artist + "/rejected.json", fbOut = join(dirname(out), "feedback.json");
  mkdirSync(dirname(out), { recursive: true }); writeFileSync(out, JSON.stringify(rej, null, 2) + "\n"); writeFileSync(fbOut, JSON.stringify(fb, null, 2) + "\n");
  console.error(artist + ": " + rej.rejected.count + " rejected, " + rej.rated.count + " owner-rated -> " + out + "; top " + fb.top.length + ", bottom " + fb.bottom.length + " -> " + fbOut);
  return fb;
}

if (cmd === "pull") {
  if (!a.artist || !HANDLE.test(a.artist)) usage();
  await pull(a.artist);
} else if (cmd === "score") {
  if (!a.report || !a.feedback) usage();
  const adj = adjustGateScore(readJson(a.report), readJson(a.feedback));
  console.log(JSON.stringify(adj, null, 2));
  console.error("score " + adj.feedback.baseScore + " -> " + adj.score + (adj.feedback.nearest ? " (nearest rejected: " + adj.feedback.nearest.slug + ", distance " + adj.feedback.nearest.distance + ")" : " (no comparable rejected songs)"));
} else if (cmd === "recalibrate") {
  if (!a.artist || !a.feedback) usage();
  const targetsPath = a.targets || "artists/gate-targets.json";
  if (!existsSync(targetsPath)) { console.error("no targets file at " + targetsPath + " (it comes with scripts/artist-gate.mjs)"); process.exit(2); }
  const res = recalibrateTargets(readJson(targetsPath), a.artist, readJson(a.feedback));
  for (const c of res.changes) console.error(c.path + ": " + c.from + " -> " + c.to + " (1-star mean " + c.badMean + ", higher-rated mean " + c.goodMean + ")");
  if (!res.changes.length) console.error("no changes (" + res.skipped.length + " targets skipped; see JSON)");
  console.log(JSON.stringify({ artist: res.artist, changes: res.changes, skipped: res.skipped }, null, 2));
  if (a.write && res.changes.length) { writeFileSync(targetsPath, JSON.stringify(res.config, null, 2) + "\n"); console.error("wrote " + targetsPath); }
} else if (cmd === "recompute") {
  const targetsPath = a.targets || "artists/gate-targets.json";
  if (!existsSync(targetsPath)) { console.error("no targets file at " + targetsPath); process.exit(2); }
  const artists = a.all ? readdirSync("artists", { withFileTypes: true }).filter((d) => d.isDirectory() && HANDLE.test(d.name)).map((d) => d.name).sort() : [a.artist];
  if (!artists.length || artists.some((x) => !x || !HANDLE.test(x))) usage();
  let config = JSON.parse(readFileSync(targetsPath, "utf8"));
  const log = { at: new Date().toISOString(), targets: targetsPath, wrote: !!a.write, artists: [] };
  for (const artist of artists) {
    const fbPath = "artists/" + artist + "/feedback.json";
    const fb = a.pull ? await pull(artist) : existsSync(fbPath) ? JSON.parse(readFileSync(fbPath, "utf8")) : null;
    if (!fb) { log.artists.push({ artist, skipped: "no " + fbPath + " (run with --pull)" }); continue; }
    const res = recomputeTargets(config, artist, fb);
    for (const c of res.changes) console.error(artist + " " + c.path + ": " + c.from + " -> " + c.to + " (" + c.reason + ")");
    log.artists.push({ artist, changes: res.changes, skipped: res.skipped });
    config = res.config;
  }
  const logPath = a.log || "artists/recompute-log/" + log.at.slice(0, 10) + ".json";
  mkdirSync(dirname(logPath), { recursive: true }); writeFileSync(logPath, JSON.stringify(log, null, 2) + "\n");
  const n = log.artists.reduce((s, x) => s + (x.changes?.length ?? 0), 0);
  if (a.write && n) writeFileSync(targetsPath, JSON.stringify(config, null, 2) + "\n");
  console.error(n + " change(s) across " + artists.length + " artist(s); log " + logPath + (a.write && n ? "; wrote " + targetsPath + " (review and commit by hand)" : "; dry run"));
} else usage();
