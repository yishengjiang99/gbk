#!/usr/bin/env node
// Pre-publish gate for AI artist songs. Deterministic, no LLM judge. Run on the FINAL render, MIDI and project.
//   node scripts/artist-gate.mjs --artist lofiluna --dir artists/lofiluna/2026-12-11-slow-sunday
//   node scripts/artist-gate.mjs --artist clarakeys --project project.json --midi song.mid --audio song.mp3 [--out gate-report.json]
// Prints the JSON report on stdout and a per-check summary on stderr.
// Exit codes: 0 = pass (warnings allowed), 1 = a hard check failed (do not publish), 2 = usage error.
// Targets: artists/gate-targets.json (defaults <- genre <- artist). Guide: artists/CRAFT.md.
import { parseArgs } from "node:util";
import { writeFileSync } from "node:fs";
import { gateFiles } from "../evals/music/lib/gate.mjs";
import { discoverSongFiles, summarize, DEFAULT_TARGETS } from "../evals/music/lib/files.mjs";

let args;
try {
  args = parseArgs({
    options: {
      artist: { type: "string" }, genre: { type: "string" }, dir: { type: "string" },
      project: { type: "string" }, midi: { type: "string" }, audio: { type: "string" },
      targets: { type: "string" }, out: { type: "string" }, quiet: { type: "boolean" }, help: { type: "boolean" },
    },
  }).values;
} catch (e) {
  console.error(e.message);
  process.exit(2);
}
if (args.help || !args.artist || (!args.dir && !args.project && !args.midi && !args.audio)) {
  console.error("usage: artist-gate.mjs --artist <handle> (--dir <song folder> | --project p.json --midi m.mid --audio a.mp3) [--genre g] [--targets t.json] [--out report.json] [--quiet]");
  process.exit(2);
}
let report;
try {
  const files = discoverSongFiles(args.dir, { project: args.project, midi: args.midi, audio: args.audio });
  report = gateFiles({ artist: args.artist, genre: args.genre, configPath: args.targets || DEFAULT_TARGETS, ...files });
} catch (e) {
  console.error("artist-gate: " + e.message);
  process.exit(2);
}
const json = JSON.stringify(report, null, 2);
if (args.out) writeFileSync(args.out, json + "\n");
if (!args.quiet) console.log(json);
console.error(summarize(report));
process.exit(report.ok ? 0 : 1);
