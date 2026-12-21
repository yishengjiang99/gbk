#!/usr/bin/env node
// Note-data pre-check for AI artist drafts: register, planned length and hook-return variation, measured
// from the project/MIDI alone — no render needed. Run it on Day 1 (and on every revision) BEFORE rendering,
// so the failures that don't need audio are fixed while they are still cheap. It is not the gate:
// scripts/artist-gate.mjs on the final render stays the publish authority.
//   node scripts/artist-precheck.mjs --artist pixelquest --dir <draft folder>
//   node scripts/artist-precheck.mjs --artist pixelquest --project project.json --midi song.mid [--out precheck.json]
// Prints the JSON report on stdout and a per-check summary on stderr.
// Exit codes: 0 = no hard pre-check fails (warnings allowed), 1 = a hard pre-check failed, 2 = usage error.
import { parseArgs } from "node:util";
import { writeFileSync } from "node:fs";
import { precheckFiles } from "../evals/music/lib/precheck.mjs";
import { discoverSongFiles, DEFAULT_TARGETS } from "../evals/music/lib/files.mjs";

let args;
try {
  args = parseArgs({
    options: {
      artist: { type: "string" }, genre: { type: "string" }, dir: { type: "string" },
      project: { type: "string" }, midi: { type: "string" },
      targets: { type: "string" }, out: { type: "string" }, quiet: { type: "boolean" }, help: { type: "boolean" },
    },
  }).values;
} catch (e) {
  console.error(e.message);
  process.exit(2);
}
if (args.help || !args.artist || (!args.dir && !args.project && !args.midi)) {
  console.error("usage: artist-precheck.mjs --artist <handle> (--dir <song folder> | --project p.json --midi m.mid) [--genre g] [--targets t.json] [--out report.json] [--quiet]");
  process.exit(2);
}
let report;
try {
  // The audio placeholder keeps discoverSongFiles from scanning for a render: the pre-check reads notes only.
  const files = discoverSongFiles(args.dir, { project: args.project, midi: args.midi, audio: "(none)" });
  report = precheckFiles({ artist: args.artist, genre: args.genre, configPath: args.targets || DEFAULT_TARGETS, projectPath: files.projectPath, midiPath: files.midiPath });
} catch (e) {
  console.error("artist-precheck: " + e.message);
  process.exit(2);
}
if (!report) { console.error("artist-precheck: no project or MIDI found"); process.exit(2); }
const json = JSON.stringify(report, null, 2);
if (args.out) writeFileSync(args.out, json + "\n");
if (!args.quiet) console.log(json);
console.error("PRE-CHECK (note data only — not the gate; the full gate on the final render decides publishing)");
console.error((report.ok ? "PASS" : "FAIL") + "  " + report.artist + " (" + report.genre + ")" + (report.hardFails.length ? "  hard fails: " + report.hardFails.join(", ") : ""));
for (const c of report.checks) {
  const mark = c.status === "pass" ? "ok  " : c.status === "warn" ? "warn" : "FAIL";
  console.error("  " + mark + " " + c.id.padEnd(15) + JSON.stringify(c.value) + (c.detail ? "  -> " + c.detail : ""));
}
process.exit(report.ok ? 0 : 1);
