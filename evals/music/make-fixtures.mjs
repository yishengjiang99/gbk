#!/usr/bin/env node
// Rebuild the small real-song fixtures in evals/music/fixtures/ from published songs.
// Usage: node evals/music/make-fixtures.mjs <dir with <artist>__<slug>.share.json/.mid/.mp3> [excerptStartSec]
// Each fixture keeps only what the gate reads: a slimmed project (gzipped), the real MIDI and, for one song,
// a 4 s mono 22.05 kHz excerpt of the real render (tests tile it to song length).
import { readFileSync, writeFileSync, copyFileSync, mkdirSync } from "node:fs";
import { gzipSync } from "node:zlib";
import { spawnSync } from "node:child_process";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const out = join(here, "fixtures");
const src = process.argv[2];
if (!src) { console.error("usage: make-fixtures.mjs <source dir> [excerptStartSec]"); process.exit(2); }
const start = Number(process.argv[3] || 208); // 208 s: a 4 s window whose low band (0.49) and centroid (1452 Hz) match the whole song
mkdirSync(out, { recursive: true });

export function slimProject(p) {
  return {
    schemaVersion: p.schemaVersion, name: p.name, ppq: p.ppq, tempos: p.tempos, timeSigs: p.timeSigs,
    tracks: p.tracks.map((t) => ({ id: t.id, name: t.name, channel: t.channel, ...(t.role ? { role: t.role } : {}) })),
    notes: p.notes.map((n) => ({ trackId: n.trackId, tick: n.tick, duration: n.duration, pitch: n.pitch, velocity: n.velocity, channel: n.channel })),
    meta: { sections: p.meta?.sections || [] },
  };
}

const songs = [
  ["juniperblue__undertow-hours-fg7nv4vm", "undertow-hours", true],
  ["clarakeys__ballade-in-b-minor-the-ropewalk-in-winter-p7xbr2ax", "ropewalk-ballade", false],
];
for (const [base, name, withAudio] of songs) {
  const share = JSON.parse(readFileSync(join(src, base + ".share.json"), "utf8"));
  writeFileSync(join(out, name + ".project.json.gz"), gzipSync(JSON.stringify(slimProject(share.project)), { level: 9 }));
  copyFileSync(join(src, base + ".mid"), join(out, name + ".mid"));
  if (withAudio) {
    const r = spawnSync("ffmpeg", ["-v", "error", "-nostdin", "-y", "-ss", String(start), "-t", "4", "-i", join(src, base + ".mp3"), "-ac", "1", "-ar", "22050", "-c:a", "pcm_s16le", join(out, name + ".excerpt.wav")]);
    if (r.status !== 0) throw new Error(String(r.stderr));
  }
  console.log("wrote", name);
}
