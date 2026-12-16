#!/usr/bin/env node
// Gate, then publish an AI artist song (docs/social/artist-publishing.md). Nothing is sent when the gate fails.
//   node scripts/artist-publish.mjs --artist lofiluna --dir artists/lofiluna/2026-12-11-slow-sunday \
//     --title "Slow Sunday" --labels lofi --tags chill,study --prompt artists/lofiluna/2026-12-11-slow-sunday/prompt.md
// Options: --project/--midi/--audio (explicit final files), --private, --dry-run (gate only), --base <url>.
// Token: $GBK_ARTIST_TOKEN or /home/box/gbk-artists/<handle>.token. The token is never printed.
// Writes gate-report.json (always) and share-url.txt (on success) into --dir, and attaches the gate numbers to the song.
// Exit codes: 0 published (or dry run passed), 1 gate failed (nothing published), 2 usage, 3 an API call failed.
import { parseArgs } from "node:util";
import { readFileSync, writeFileSync, existsSync } from "node:fs";
import { join, extname } from "node:path";
import { pathToFileURL } from "node:url";
import { gateFiles } from "../evals/music/lib/gate.mjs";
import { discoverSongFiles, summarize, DEFAULT_TARGETS } from "../evals/music/lib/files.mjs";

export class PublishError extends Error {
  constructor(message, code) { super(message); this.code = code; }
}

const defaultToken = (artist) => {
  if (process.env.GBK_ARTIST_TOKEN) return process.env.GBK_ARTIST_TOKEN.trim();
  const p = "/home/box/gbk-artists/" + artist + ".token";
  if (!existsSync(p)) throw new PublishError("no token: set GBK_ARTIST_TOKEN or provision " + p + " (scripts/artist.sh create)", 2);
  return readFileSync(p, "utf8").trim();
};

/**
 * Run the gate on the final files and, only if it passes, publish with the 3-call API (+ MIDI attach).
 * @returns {Promise<{ report: object, published: null | { slug: string, url: string } }>}
 */
export async function publishSong(opts, { fetchImpl = fetch, readToken = defaultToken, log = (s) => console.error(s) } = {}) {
  const { artist, dir, title, labels = [], tags = [], promptText, isPublic = true, dryRun = false, base = "https://compose.grepawk.com", targets = DEFAULT_TARGETS, genre } = opts;
  if (!artist || !title) throw new PublishError("--artist and --title are required", 2);
  const files = discoverSongFiles(dir, { project: opts.project, midi: opts.midi, audio: opts.audio });
  const report = gateFiles({ artist, genre, configPath: targets, ...files });
  if (dir) writeFileSync(join(dir, "gate-report.json"), JSON.stringify(report, null, 2) + "\n");
  log(summarize(report));
  if (!report.ok) { log("gate failed: not publishing. Fix the hard fails (artists/CRAFT.md) and run again."); return { report, published: null }; }
  if (dryRun) { log("dry run: gate passed, nothing sent"); return { report, published: null }; }

  const token = readToken(artist);
  const call = async (method, path, body, contentType) => {
    const headers = { authorization: "Bearer " + token };
    if (contentType) headers["content-type"] = contentType;
    const res = await fetchImpl(base + path, { method, headers, body });
    const text = await res.text();
    if (!res.ok) throw new PublishError(method + " " + path + " -> " + res.status + " " + text.slice(0, 300), 3);
    log(method + " " + path + " -> " + res.status);
    return text ? JSON.parse(text) : null;
  };
  const project = JSON.parse(readFileSync(files.projectPath, "utf8"));
  const created = await call("POST", "/api/shares", JSON.stringify({ title, project: project.project && project.project.tracks ? project.project : project, public: isPublic }), "application/json");
  const slug = created.slug;
  const ext = extname(files.audioPath).toLowerCase();
  const [kind, ctype] = ext === ".wav" ? ["wav", "audio/wav"] : ["mp3", "audio/mpeg"];
  await call("PUT", "/api/shares/" + encodeURIComponent(slug) + "/media/" + kind, readFileSync(files.audioPath), ctype);
  await call("PUT", "/api/shares/" + encodeURIComponent(slug) + "/media/midi", readFileSync(files.midiPath), "audio/midi");
  const meta = { labels, tags, ...(promptText ? { prompt_shared: true, prompt_text: promptText } : {}) };
  if (labels.length || tags.length || promptText) await call("PATCH", "/api/songs/" + encodeURIComponent(slug) + "/meta", JSON.stringify(meta), "application/json");
  // Feedback loop (artists/FEEDBACK.md): attach the gate's numbers so an owner 1-star rejection is logged with them.
  // Best effort: the song is already published, so a failure here only logs.
  try { await call("PUT", "/api/shares/" + encodeURIComponent(slug) + "/metrics", JSON.stringify({ gate: { ok: report.ok, score: report.score, checks: report.checks.map(({ id, value }) => ({ id, value })) } }), "application/json"); }
  catch (e) { log("metrics not attached (song is published): " + e.message); }
  if (dir) writeFileSync(join(dir, "share-url.txt"), created.url + "\n");
  log("published " + created.url);
  return { report, published: { slug, url: created.url } };
}

const isMain = process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href;
if (isMain) {
  let a;
  try {
    a = parseArgs({ options: {
      artist: { type: "string" }, genre: { type: "string" }, dir: { type: "string" }, title: { type: "string" },
      labels: { type: "string" }, tags: { type: "string" }, prompt: { type: "string" },
      project: { type: "string" }, midi: { type: "string" }, audio: { type: "string" }, targets: { type: "string" },
      private: { type: "boolean" }, "dry-run": { type: "boolean" }, base: { type: "string" },
    } }).values;
  } catch (e) { console.error(e.message); process.exit(2); }
  const list = (s) => (s ? s.split(",").map((x) => x.trim()).filter(Boolean) : []);
  try {
    const { report, published } = await publishSong({
      artist: a.artist, genre: a.genre, dir: a.dir, title: a.title, labels: list(a.labels), tags: list(a.tags),
      promptText: a.prompt ? readFileSync(a.prompt, "utf8") : undefined, isPublic: !a.private, dryRun: a["dry-run"],
      base: a.base, targets: a.targets, project: a.project, midi: a.midi, audio: a.audio,
    });
    if (published) console.log(JSON.stringify(published));
    process.exit(report.ok ? 0 : 1);
  } catch (e) {
    console.error("artist-publish: " + e.message);
    process.exit(e instanceof PublishError ? e.code : 2);
  }
}
