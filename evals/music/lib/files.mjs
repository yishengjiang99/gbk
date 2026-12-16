// Find a song's final files in an artist song folder, and summarize gate reports for the scripts.
import { readdirSync, existsSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

export const REPO_ROOT = join(dirname(fileURLToPath(import.meta.url)), "..", "..", "..");
export const DEFAULT_TARGETS = join(REPO_ROOT, "artists", "gate-targets.json");

/**
 * Resolve { projectPath, midiPath, audioPath } for a song folder. Explicit paths win. When a folder holds
 * several candidates (draft renders, stems) the caller must pass the final one explicitly.
 */
export function discoverSongFiles(dir, explicit = {}) {
  const files = dir && existsSync(dir) ? readdirSync(dir) : [];
  const pick = (label, flag, preds) => {
    if (explicit[flag]) return explicit[flag];
    for (const pred of preds) {
      const hits = files.filter(pred);
      if (hits.length === 1) return join(dir, hits[0]);
      if (hits.length > 1) throw new Error("several " + label + " files in " + dir + " (" + hits.join(", ") + "); pass --" + flag + " with the final one");
    }
    return null;
  };
  return {
    projectPath: pick("project", "project", [(f) => f === "project.json", (f) => f.endsWith(".share.json")]),
    midiPath: pick("MIDI", "midi", [(f) => /\.(mid|midi)$/i.test(f)]),
    audioPath: pick("render", "audio", [(f) => /\.mp3$/i.test(f), (f) => /\.wav$/i.test(f)]),
  };
}

/** One line per check for humans (stderr). */
export function summarize(report) {
  const lines = [(report.ok ? "PASS" : "FAIL") + "  " + report.artist + " (" + report.genre + ")  score " + report.score + (report.hardFails.length ? "  hard fails: " + report.hardFails.join(", ") : "")];
  for (const c of report.checks) {
    const mark = c.status === "pass" ? "ok  " : c.status === "warn" ? "warn" : "FAIL";
    lines.push("  " + mark + " " + c.id.padEnd(15) + JSON.stringify(c.value) + (c.detail ? "  -> " + c.detail : ""));
  }
  return lines.join("\n");
}

/** Compact measured values per check, for drafts.json. */
export function checkValues(report) {
  return Object.fromEntries(report.checks.map((c) => [c.id, { status: c.status, value: c.value }]));
}
