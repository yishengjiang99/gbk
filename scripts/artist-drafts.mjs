#!/usr/bin/env node
// The 3-draft loop, scored by the artist gate. Writes drafts.json next to the song.
//   Pick:   node scripts/artist-drafts.mjs pick --artist lofiluna --out <song>/drafts.json \
//             --draft d1=<draft1 folder> --draft d2=<p.json>,<m.mid>,<a.wav> --draft d3=... [--feedback artists/<handle>/rejected.json] [--usage artists/<handle>/feedback.json]
//           Scores are down-scored by closeness to the owner's rejected songs when that file exists (artists/FEEDBACK.md).
//   Revise: node scripts/artist-drafts.mjs revise --artist lofiluna --out <song>/drafts.json --name r1 \
//             --before d2=<folder or files> --after r1=<folder or files> --note "lead down an octave"
// pick exits 1 when no draft passes the hard checks; revise exits 1 when the revised song fails them.
// Every draft/revision also gets the note-data pre-check (scripts/artist-precheck.mjs: register, planned
// length, hook variation) printed next to its gate result and stored in drafts.json under "precheck".
import { parseArgs } from "node:util";
import { gateFiles } from "../evals/music/lib/gate.mjs";
import { precheckFiles, precheckLine } from "../evals/music/lib/precheck.mjs";
import { discoverSongFiles, DEFAULT_TARGETS } from "../evals/music/lib/files.mjs";
import { parseDraftSpec, writeDraftPick, appendRevision } from "../evals/music/lib/drafts.mjs";
import { existsSync, readFileSync } from "node:fs";
import { adjustGateScore, adjustForFeedback } from "../shared/music-feedback.mjs";

const [cmd, ...rest] = process.argv.slice(2);
let a;
try {
  a = parseArgs({ args: rest, options: {
    artist: { type: "string" }, genre: { type: "string" }, targets: { type: "string" }, out: { type: "string" },
    draft: { type: "string", multiple: true }, feedback: { type: "string" }, usage: { type: "string" }, name: { type: "string" }, before: { type: "string" }, after: { type: "string" }, note: { type: "string" },
  } }).values;
} catch (e) { console.error(e.message); process.exit(2); }

const usage = () => { console.error("usage: artist-drafts.mjs pick|revise --artist <handle> --out drafts.json ... (see the header of this file)"); process.exit(2); };
if (!a.artist || !a.out || (cmd !== "pick" && cmd !== "revise")) usage();

const gate = (spec) => {
  const d = parseDraftSpec(spec);
  const files = d.dir ? discoverSongFiles(d.dir) : { projectPath: d.project, midiPath: d.midi, audioPath: d.audio };
  const report = gateFiles({ artist: a.artist, genre: a.genre, configPath: a.targets || DEFAULT_TARGETS, ...files });
  // Note-data pre-check on the same files (register, planned length, hook variation): the failures that
  // don't need audio, shown next to the gate result and stored in drafts.json. Not a gate replacement.
  const pre = precheckFiles({ artist: a.artist, genre: a.genre, configPath: a.targets || DEFAULT_TARGETS, projectPath: files.projectPath, midiPath: files.midiPath });
  if (pre) report.precheck = { ok: pre.ok, hardFails: pre.hardFails, warnings: pre.warnings, checks: pre.checks.map((c) => ({ id: c.id, hard: c.hard, status: c.status, value: c.value, target: c.target })) };
  return { name: d.name, report };
};

try {
  if (cmd === "pick") {
    if (!a.draft || a.draft.length < 2) { console.error("pick needs at least 2 --draft specs"); process.exit(2); }
    // Owner rejections (artists/FEEDBACK.md): drafts close to a rejected song lose up to 20 points before the pick.
    const fbPath = a.feedback || "artists/" + a.artist + "/rejected.json";
    const fb = existsSync(fbPath) ? JSON.parse(readFileSync(fbPath, "utf8")) : null;
    if (a.feedback && !fb) { console.error("no feedback file at " + a.feedback); process.exit(2); }
    // Usage feedback (feedback.json): toward the artist's top songs, away from its bottom songs and rejects. It carries
    // the rejected songs too, so it replaces the rejected-only penalty when present. Bounded, deterministic, logged per draft.
    const usPath = a.usage || "artists/" + a.artist + "/feedback.json";
    const us = existsSync(usPath) ? JSON.parse(readFileSync(usPath, "utf8")) : null;
    if (a.usage && !us) { console.error("no usage feedback file at " + a.usage); process.exit(2); }
    const scored = a.draft.map(gate).map((d) => (us ? { ...d, report: adjustForFeedback(d.report, us) } : fb ? { ...d, report: adjustGateScore(d.report, fb) } : d));
    if (us) console.error("usage feedback: " + usPath + " (top " + (us.top?.length ?? 0) + ", bottom " + (us.bottom?.length ?? 0) + ", rejected " + (us.rejected?.length ?? 0) + ")");
    else if (fb) console.error("feedback: " + fbPath + " (" + (fb.rejected?.count ?? 0) + " rejected songs)");
    for (const d of scored) if (d.report.precheck) console.error(precheckLine(d.name, d.report.precheck));
    const doc = writeDraftPick(a.out, { artist: a.artist, genre: scored[0].report.genre, scored });
    for (const d of doc.drafts) console.error((d.name === doc.picked ? "* " : "  ") + d.name.padEnd(8) + (d.ok ? "PASS" : "FAIL") + "  score " + d.score + (d.hardFails.length ? "  hard fails: " + d.hardFails.join(", ") : "") + (d.warnings.length ? "  warn: " + d.warnings.join(", ") : ""));
    console.error(doc.picked ? "picked " + doc.picked + " -> " + a.out : "no draft passes the gate; revise one (see artists/CRAFT.md)");
    process.exit(doc.picked ? 0 : 1);
  } else {
    if (!a.name || !a.before || !a.after) usage();
    const before = gate(a.before).report, after = gate(a.after).report;
    if (before.precheck) console.error(precheckLine("before", before.precheck));
    if (after.precheck) console.error(precheckLine("after", after.precheck));
    const rev = appendRevision(a.out, { name: a.name, note: a.note, before, after });
    console.error(a.name + ": score " + rev.before.score + " -> " + rev.after.score + (after.ok ? "  PASS" : "  FAIL: " + after.hardFails.join(", ")));
    for (const c of rev.changed) console.error("  " + c.metric.padEnd(36) + c.before + " -> " + c.after);
    process.exit(after.ok ? 0 : 1);
  }
} catch (e) {
  console.error("artist-drafts: " + e.message);
  process.exit(2);
}
