// Per-track stem analysis with gbk's engine (normalize off, no master): power, 60-250 Hz share, centroid per track,
// and the predicted mix lowBand. Usage: node --import tsx/esm stems.ts <project.json>
import { readFileSync } from "node:fs";
import { parseSoundFont } from "../../../src/audio/soundfont-loader.ts";
import { renderProjectOffline } from "../../../src/audio/offline-renderer.ts";
import { nodeOfflineEnv } from "../../../src/audio/node-offline-env.ts";
import { parseWav, spectrum, integratedLoudness } from "../../../evals/music/lib/audio.mjs";
const proj = JSON.parse(readFileSync(process.argv[2], "utf8"));
const sf2 = "public/static/GeneralUser-GS.sf2";
const sf = parseSoundFont(new Uint8Array(readFileSync(sf2)), "local", "GeneralUser-GS.sf2");
const rows: any[] = [];
for (const t of proj.tracks) {
  const p = JSON.parse(JSON.stringify(proj));
  for (const x of p.tracks) x.mix.mute = x.id !== t.id;
  p.notes = p.notes.filter((n: any) => n.trackId === t.id);
  const r = await renderProjectOffline(p, { sampleRate: 44100, channels: 2, format: "pcm16", normalize: "off", tailSeconds: 1 }, undefined, undefined, { soundFont: sf, offlineEnv: nodeOfflineEnv() });
  const a = parseWav(r.bytes); (await import("node:fs")).writeFileSync("/tmp/jb-stem-" + t.name.replace(/\W/g, "") + ".wav", r.bytes);
  let e = 0; const c = a.channels[0]; for (let i = 0; i < c.length; i++) e += c[i] * c[i];
  const sp = spectrum(a); const lu = integratedLoudness(a);
  rows.push({ lufs: typeof lu === "number" ? lu : (lu as any)?.lufs ?? lu, name: t.name, vol: t.mix.volume, power: e, rmsDb: 10 * Math.log10(e / c.length + 1e-12), low: sp.lowBandShare, centroid: sp.centroidHz });
}
const tot = rows.reduce((s, r) => s + r.power, 0);
for (const r of rows) console.log(r.name.padEnd(14), "vol", String(r.vol).padStart(3), "rms", r.rmsDb.toFixed(1), "dB  share", (100 * r.power / tot).toFixed(1) + "%", " low", r.low, " cent", r.centroid, " LUFS", JSON.stringify(r.lufs));
console.log("predicted mix lowBand", (rows.reduce((s, r) => s + r.power * r.low, 0) / tot).toFixed(3));
