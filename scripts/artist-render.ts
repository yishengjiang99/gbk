#!/usr/bin/env node
// Render an AI artist song with gbk's own engine and export master chain: the render listeners hear and the one
// scripts/artist-publish.mjs gates. Tone shelves, bass mono below 120 Hz, true-peak limiter, one loudness gain
// at <= -1 dBTP (src/audio/master-chain.ts). Don't master it again afterwards (no fluidsynth, loudnorm or extra EQ).
//   node --import tsx/esm scripts/artist-render.ts [--artist <handle>] <song dir | project.json> [--out <song dir>/song.wav] [--target-lufs <db>]
// With --artist, the loudness gain aims at the middle of that artist's gate window (artists/gate-targets.json)
// instead of the global -16 LUFS default, which sits only 0.5 dB above the floor of the -16.5..-14.5 window
// (pixelquest, maestroaria). Prints the loudness/master report as JSON on stdout.
import { readFileSync, writeFileSync, existsSync, statSync, readdirSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { parseSoundFont } from "../src/audio/soundfont-loader.ts";
import { renderProjectOffline, type RenderResult } from "../src/audio/offline-renderer.ts";
import { nodeOfflineEnv } from "../src/audio/node-offline-env.ts";
import { LOUDNESS_TARGET_LUFS } from "../src/audio/loudness.ts";

const ROOT = resolve(dirname(new URL(import.meta.url).pathname), "..");
export const DEFAULT_SF2 = join(ROOT, "public/static/GeneralUser-GS.sf2");
export const GATE_TARGETS = join(ROOT, "artists", "gate-targets.json");

/**
 * The loudness target for an artist: the middle of its gate LUFS window, resolved from gate-targets.json
 * the same way the gate resolves it (defaults <- genre <- artist; only the lufs field is read here —
 * evals/music/lib/gate.mjs resolveTargets stays the canonical resolver). Null for an unknown handle.
 */
export function artistLufsTarget(artist: string, targetsPath = GATE_TARGETS): { targetLufs: number; window: { min: number; max: number }; genre: string } | null {
  const config = JSON.parse(readFileSync(targetsPath, "utf8"));
  const a = config.artists?.[artist];
  if (!a) return null;
  const genre = a.genre || "default";
  const win = { ...(config.defaults?.lufs || {}), ...(config.genres?.[genre]?.lufs || {}), ...(a.lufs || {}) };
  if (!Number.isFinite(win.min) || !Number.isFinite(win.max)) return null;
  return { targetLufs: Math.round(((win.min + win.max) / 2) * 10) / 10, window: { min: win.min, max: win.max }, genre };
}

/** The project JSON in a song folder: project.json, else the only *.project.json / *.share.json. */
export function findProject(input: string): string {
  if (!statSync(input).isDirectory()) return input;
  if (existsSync(join(input, "project.json"))) return join(input, "project.json");
  const c = readdirSync(input).filter((f) => /\.(project|share)\.json$/.test(f));
  if (c.length !== 1) throw new Error("no single project JSON in " + input + " (found " + (c.join(", ") || "none") + ")");
  return join(input, c[0]);
}

export async function renderArtistSong(projectPath: string, outPath: string, sf2 = DEFAULT_SF2, opts: { targetLufs?: number } = {}): Promise<RenderResult> {
  const j = JSON.parse(readFileSync(projectPath, "utf8"));
  const project = j.project && j.project.tracks ? j.project : j;
  const sf = parseSoundFont(new Uint8Array(readFileSync(sf2)), "local", sf2.split("/").pop()!);
  const r = await renderProjectOffline(project, { sampleRate: 44100, channels: 2, format: "pcm16", normalize: "loudness", tailSeconds: 3, ...(opts.targetLufs !== undefined ? { targetLufs: opts.targetLufs } : {}) }, undefined, undefined, { soundFont: sf, offlineEnv: nodeOfflineEnv() });
  writeFileSync(outPath, r.bytes);
  return r;
}

if (process.argv[1] && resolve(process.argv[1]) === resolve(new URL(import.meta.url).pathname)) {
  const args = process.argv.slice(2);
  let out: string | undefined, input: string | undefined, artist: string | undefined, targetArg: string | undefined;
  for (let i = 0; i < args.length; i++) {
    if (args[i] === "--out") out = args[++i];
    else if (args[i] === "--artist") artist = args[++i];
    else if (args[i] === "--target-lufs") targetArg = args[++i];
    else if (!input) input = args[i];
  }
  if (!input) { console.error("usage: node --import tsx/esm scripts/artist-render.ts [--artist <handle>] <song dir | project.json> [--out song.wav] [--target-lufs <db>]"); process.exit(2); }
  let targetLufs: number | undefined, window: { min: number; max: number } | undefined;
  if (artist) {
    const t = artistLufsTarget(artist);
    if (!t) { console.error("artist-render: unknown artist '" + artist + "' in artists/gate-targets.json"); process.exit(2); }
    targetLufs = t.targetLufs; window = t.window;
  }
  if (targetArg !== undefined) {
    targetLufs = Number(targetArg);
    if (!Number.isFinite(targetLufs)) { console.error("artist-render: --target-lufs must be a number"); process.exit(2); }
  }
  const projectPath = findProject(input);
  const outPath = out ?? join(statSync(input).isDirectory() ? input : dirname(input), "song.wav");
  const r = await renderArtistSong(projectPath, outPath, undefined, { targetLufs });
  const inWindow = window ? r.loudness.outputLufs >= window.min && r.loudness.outputLufs <= window.max : undefined;
  if (window && inWindow === false) console.error("artist-render: WARNING output " + r.loudness.outputLufs + " LUFS is outside " + artist + "'s gate window " + window.min + ".." + window.max + " (limitedBy: " + r.loudness.limitedBy + ") — fix the peaks/mix, don't add a mastering stage");
  console.log(JSON.stringify({ out: outPath, durationSeconds: r.durationSeconds, ...(artist ? { artist, targetLufs: targetLufs ?? LOUDNESS_TARGET_LUFS, lufsWindow: window, inWindow } : {}), loudness: r.loudness, warnings: r.warnings }, null, 1));
}
