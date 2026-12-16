// scripts/artist-render.ts: the one render every artist publishes (gbk engine + export master chain).
import test from "node:test";
import assert from "node:assert/strict";
import { mkdtempSync, writeFileSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { findProject, renderArtistSong } from "../scripts/artist-render.ts";
import { parseWavHeader } from "../src/audio/audio-validation.ts";
import { emptyProject } from "../src/workstation/model.ts";
import { applyOps } from "../src/workstation/ops.ts";

test("artist-render: song folder -> mastered song.wav at -16 LUFS, <= -1 dBTP, with the master report", async () => {
  const dir = mkdtempSync(join(tmpdir(), "gbk-artist-render-"));
  try {
    const p = applyOps(emptyProject("render"), [
      { op: "addTrack", id: "b", name: "Bass", channel: 0 },
      { op: "setProgram", trackId: "b", program: 33, bankMsb: 0, bankLsb: 0 },
      { op: "addNotes", notes: [0, 1, 2, 3].map((k) => ({ trackId: "b", channel: 0, tick: k * 960, duration: 900, pitch: 36 + (k % 2) * 7, velocity: 110 })) },
    ]);
    writeFileSync(join(dir, "project.json"), JSON.stringify({ project: p }));
    const projectPath = findProject(dir);
    assert.equal(projectPath, join(dir, "project.json"));
    const r = await renderArtistSong(projectPath, join(dir, "song.wav"));
    const h = parseWavHeader(new Uint8Array(readFileSync(join(dir, "song.wav"))));
    assert.equal(h.sampleRate, 44100);
    assert.equal(h.channels, 2);
    assert.equal(r.loudness?.mode, "loudness");
    assert.ok(r.loudness!.master, "master chain ran");
    assert.equal(r.loudness!.master!.bassMonoHz, 120);
    assert.ok(r.loudness!.outputTruePeakDbTP <= -1, String(r.loudness!.outputTruePeakDbTP));
    if (r.loudness!.limitedBy === "loudness") assert.ok(Math.abs(r.loudness!.outputLufs + 16) < 0.05, String(r.loudness!.outputLufs));
  } finally { rmSync(dir, { recursive: true, force: true }); }
});
