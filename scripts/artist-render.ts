#!/usr/bin/env node
// Render an AI artist song with gbk's own engine and export master chain: the render listeners hear and the one
// scripts/artist-publish.mjs gates. Tone shelves, bass mono below 120 Hz, true-peak limiter, -16 LUFS at <= -1 dBTP
// (src/audio/master-chain.ts). Don't master it again afterwards (no fluidsynth, loudnorm or extra EQ).
//   node --import tsx/esm scripts/artist-render.ts <song dir | project.json> [--out <song dir>/song.wav]
// Prints the loudness/master report as JSON on stdout.
import { readFileSync, writeFileSync, existsSync, statSync, readdirSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { parseSoundFont } from "../src/audio/soundfont-loader.ts";
import { renderProjectOffline, type RenderResult } from "../src/audio/offline-renderer.ts";
import { nodeOfflineEnv } from "../src/audio/node-offline-env.ts";

const ROOT = resolve(dirname(new URL(import.meta.url).pathname), "..");
export const DEFAULT_SF2 = join(ROOT, "public/static/GeneralUser-GS.sf2");

/** The project JSON in a song folder: project.json, else the only *.project.json / *.share.json. */
export function findProject(input: string): string {
  if (!statSync(input).isDirectory()) return input;
  if (existsSync(join(input, "project.json"))) return join(input, "project.json");
  const c = readdirSync(input).filter((f) => /\.(project|share)\.json$/.test(f));
  if (c.length !== 1) throw new Error("no single project JSON in " + input + " (found " + (c.join(", ") || "none") + ")");
  return join(input, c[0]);
}

export async function renderArtistSong(projectPath: string, outPath: string, sf2 = DEFAULT_SF2): Promise<RenderResult> {
  const j = JSON.parse(readFileSync(projectPath, "utf8"));
  const project = j.project && j.project.tracks ? j.project : j;
  const sf = parseSoundFont(new Uint8Array(readFileSync(sf2)), "local", sf2.split("/").pop()!);
  const r = await renderProjectOffline(project, { sampleRate: 44100, channels: 2, format: "pcm16", normalize: "loudness", tailSeconds: 3 }, undefined, undefined, { soundFont: sf, offlineEnv: nodeOfflineEnv() });
  writeFileSync(outPath, r.bytes);
  return r;
}

if (process.argv[1] && resolve(process.argv[1]) === resolve(new URL(import.meta.url).pathname)) {
  const args = process.argv.slice(2);
  let out: string | undefined, input: string | undefined;
  for (let i = 0; i < args.length; i++) { if (args[i] === "--out") out = args[++i]; else if (!input) input = args[i]; }
  if (!input) { console.error("usage: node --import tsx/esm scripts/artist-render.ts <song dir | project.json> [--out song.wav]"); process.exit(2); }
  const projectPath = findProject(input);
  const outPath = out ?? join(statSync(input).isDirectory() ? input : dirname(input), "song.wav");
  const r = await renderArtistSong(projectPath, outPath);
  console.log(JSON.stringify({ out: outPath, durationSeconds: r.durationSeconds, loudness: r.loudness, warnings: r.warnings }, null, 1));
}
