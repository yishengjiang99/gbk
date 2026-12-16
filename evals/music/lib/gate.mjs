// The artist pre-publish gate: deterministic checks (no LLM judge) on the final render, the MIDI and the project.
// Every check reports what it measured; hard checks that fail block publishing.
import { readFileSync, existsSync } from "node:fs";
import { parseMidi, MidiParseError } from "./midi.mjs";
import { songFromProject, songFromMidi } from "./song.mjs";
import { registerStats, motifStats, textureStats, emptyTracks, leadLine, leadDynamics } from "./composition.mjs";
import { introStats } from "../../../shared/music-feedback.mjs";
import { analyzeAudio, decodeAudioFile } from "./audio.mjs";

export const CHECK_IDS = ["project", "midi", "audio", "emptyTracks", "length", "register", "thematicReturn", "motif", "texture", "dynamics", "intro", "loudness", "truePeak", "lowBand", "brightness"];

const clamp01 = (x) => Math.max(0, Math.min(1, x));
const isObj = (v) => v && typeof v === "object" && !Array.isArray(v);
function deepMerge(a, b) {
  const out = { ...a };
  for (const [k, v] of Object.entries(b || {})) out[k] = isObj(v) && isObj(a?.[k]) ? deepMerge(a[k], v) : v;
  return out;
}

/** Resolve targets for an artist: defaults <- genre <- artist overrides. */
export function resolveTargets(config, artist, genreOverride) {
  const a = config.artists?.[artist] || {};
  const genre = genreOverride || a.genre || "default";
  if (genre !== "default" && !config.genres?.[genre]) throw new Error("unknown genre '" + genre + "' (known: " + Object.keys(config.genres || {}).join(", ") + ")");
  const { genre: _g, ...artistOverrides } = a;
  return { genre, targets: deepMerge(deepMerge(config.defaults, config.genres?.[genre] || {}), artistOverrides) };
}

/**
 * Run the gate on already-loaded inputs.
 * @param {{ artist: string, genre?: string, config: object, project?: object|null, midiBytes?: Uint8Array|null, audio?: {sampleRate:number, channels:Float32Array[]}|null, audioError?: string, projectError?: string }} input
 */
export function runGate({ artist, genre, config, project, midiBytes, audio, audioError, projectError }) {
  const { genre: g, targets: t } = resolveTargets(config, artist, genre);
  const hardSet = new Set(t.hardChecks || []);
  const checks = [];
  const add = (id, status, value, target, detail, score) => {
    const hard = hardSet.has(id);
    const s = status === "fail" && !hard ? "warn" : status;
    checks.push({ id, hard, status: s, value, target, ...(detail ? { detail } : {}), score: score ?? (s === "pass" ? 1 : s === "warn" ? 0.5 : 0) });
  };
  const below = (v, max, scale) => (v <= max ? 1 : clamp01(1 - (v - max) / scale));
  const above = (v, min, scale) => (v >= min ? 1 : clamp01(1 - (min - v) / scale));

  // inputs
  let song = null, midiSong = null;
  if (project) {
    try { song = songFromProject(project); } catch (e) { projectError = e.message; }
  }
  add("project", song ? "pass" : "fail", song ? { tracks: song.tracks.length, notes: song.tracks.reduce((a, x) => a + x.notes.length, 0) } : null, "gbk project JSON with tracks[] and notes[]", song ? null : projectError || "missing project JSON");

  if (!midiBytes) add("midi", "fail", null, "a MIDI file of the final song", "missing MIDI file");
  else {
    try {
      midiSong = songFromMidi(parseMidi(midiBytes));
      const notes = midiSong.tracks.reduce((a, x) => a + x.notes.length, 0);
      add("midi", notes > 0 ? "pass" : "fail", { notes, tracks: midiSong.tracks.length }, "parses and has notes", notes > 0 ? null : "MIDI file has no notes");
    } catch (e) {
      add("midi", "fail", null, "parses and has notes", e instanceof MidiParseError ? "MIDI file does not parse: " + e.message : String(e.message));
    }
  }
  song = song || midiSong;

  let a = null;
  if (audio) a = analyzeAudio(audio);
  add("audio", a ? (a.durationSec > 0 ? "pass" : "fail") : "fail", a ? { durationSec: a.durationSec, sampleRate: a.sampleRate } : null, "the final gbk render (MP3 or WAV)", a ? null : audioError || "missing render");

  const measured = { audio: a };
  if (song) {
    const empty = project && song.source === "project" ? emptyTracks(song) : [];
    add("emptyTracks", empty.length ? "fail" : "pass", empty, "no tracks without notes", empty.length ? "delete or fill: " + empty.join(", ") : null);

    const durationSec = a ? a.durationSec : Math.round(song.durationSec * 10) / 10;
    add("length", durationSec >= t.lengthMinSec ? "pass" : "fail", { durationSec, from: a ? "render" : "midi" }, { minSec: t.lengthMinSec }, null, above(durationSec, t.lengthMinSec, t.lengthMinSec / 2));

    const reg = registerStats(song);
    measured.register = reg;
    const regOk = reg.pctNoteTimeAtOrAboveC5 <= t.registerPctAtOrAboveC5Max;
    add("register", regOk ? "pass" : "fail", { pctNoteTimeAtOrAboveC5: reg.pctNoteTimeAtOrAboveC5, pctNoteTimeBelowC3: reg.pctNoteTimeBelowC3, medianPitch: reg.medianPitch, maxPitch: reg.maxPitch },
      { pctNoteTimeAtOrAboveC5Max: t.registerPctAtOrAboveC5Max },
      regOk ? null : "too high for " + g + ". Shift whole tracks down an octave: " + reg.highTracks.map((x) => x.track + " (median " + x.medianPitch + ")").join(", "),
      below(reg.pctNoteTimeAtOrAboveC5, t.registerPctAtOrAboveC5Max, 30));

    const mo = motifStats(song);
    measured.motif = mo;
    const tr = t.thematicReturn;
    const noReturn = mo.phrases2bar >= 4 && mo.unrelatedShare >= tr.unrelatedShareFailAt && mo.motif3Recurrence < tr.motif3RecurrenceFailBelow;
    add("thematicReturn", noReturn ? "fail" : "pass", { motif3Recurrence: mo.motif3Recurrence, unrelatedShare: mo.unrelatedShare, lead: mo.lead }, { failWhen: "unrelatedShare >= " + tr.unrelatedShareFailAt + " and motif3Recurrence < " + tr.motif3RecurrenceFailBelow },
      noReturn ? "the hook never comes back. Plan a hook and bring it back varied (see artists/CRAFT.md)" : null);

    const m = t.motif, issues = [];
    if (mo.motif3Recurrence < m.motif3RecurrenceMin) issues.push("motif3Recurrence " + mo.motif3Recurrence + " < " + m.motif3RecurrenceMin);
    if (mo.variedShare != null && mo.variedShare < m.variedShareMin) issues.push("variedShare " + mo.variedShare + " < " + m.variedShareMin + " (returns are copies or unrelated)");
    if (mo.literalShare != null && mo.literalShare > m.literalShareMax) issues.push("literalShare " + mo.literalShare + " > " + m.literalShareMax + " (vary the returns)");
    if (mo.unrelatedShare != null && mo.unrelatedShare > m.unrelatedShareMax) issues.push("unrelatedShare " + mo.unrelatedShare + " > " + m.unrelatedShareMax + " (too little recurring material)");
    add("motif", issues.length ? "fail" : "pass", { motif3Recurrence: mo.motif3Recurrence, literalShare: mo.literalShare, variedShare: mo.variedShare, unrelatedShare: mo.unrelatedShare, phrases2bar: mo.phrases2bar }, m, issues.join("; ") || null, 1 - issues.length / 4);

    const tx = textureStats(song);
    measured.texture = tx;
    const txOk = tx.densityContrast >= t.texture.densityContrastMin || tx.activeTrackRange >= t.texture.activeTrackRangeMin;
    add("texture", txOk ? "pass" : "fail", { densityContrast: tx.densityContrast, activeTrackRange: tx.activeTrackRange, velocityContrast: tx.velocityContrast, sections: tx.sections.length, sectionSource: tx.sectionSource },
      { passWhen: "densityContrast >= " + t.texture.densityContrastMin + " or activeTrackRange >= " + t.texture.activeTrackRangeMin },
      txOk ? null : "sections differ only in velocity. Change parts, density or register between sections",
      Math.max(above(tx.densityContrast, t.texture.densityContrastMin, t.texture.densityContrastMin), above(tx.activeTrackRange, t.texture.activeTrackRangeMin, t.texture.activeTrackRangeMin)));

    const dy = leadDynamics(song);
    measured.dynamics = dy;
    const dMin = t.dynamics?.leadVelocitySdMin ?? 6;
    const dOk = dy.velocitySd == null || dy.velocitySd >= dMin;
    add("dynamics", dOk ? "pass" : "fail", { lead: dy.lead, velocitySd: dy.velocitySd, velocityRange: dy.velocityRange }, { leadVelocitySdMin: dMin },
      dOk ? null : "flat lead: vary velocity by phrase and accent (sd >= " + dMin + "), not one value for every note",
      dy.velocitySd == null ? 1 : above(dy.velocitySd, dMin, dMin));
    // Intro (warning only, docs/social-api.md "Intro check"): the lead or the full texture should arrive early.
    const lead = leadLine(song).name, li = song.tracks.findIndex((x) => x.name === lead && x.notes.length);
    const it = introStats(song, li);
    measured.intro = it;
    const maxIntro = t.introMaxSec ?? 8;
    const introOk = it.introSec === undefined || it.introSec <= maxIntro;
    add("intro", introOk ? "pass" : "fail", { introSec: it.introSec ?? null, leadEntrySec: it.leadEntrySec ?? null, fullTextureSec: it.fullTextureSec ?? null, bpm: it.bpm ?? null }, { introMaxSec: maxIntro },
      introOk ? null : "long intro: bring in the lead or the full texture within " + maxIntro + " s (most feed skips happen in the first seconds)", it.introSec === undefined ? 1 : below(it.introSec, maxIntro, maxIntro));
  } else {
    for (const id of ["emptyTracks", "length", "register", "thematicReturn", "motif", "texture", "dynamics", "intro"]) add(id, "fail", null, null, "no readable project or MIDI");
  }

  if (a) {
    const L = t.lufs, lOk = a.lufs >= L.min && a.lufs <= L.max;
    add("loudness", lOk ? "pass" : "fail", { lufs: a.lufs }, L, lOk ? null : "master to -16 LUFS integrated", lOk ? 1 : clamp01(1 - Math.min(Math.abs(a.lufs - L.min), Math.abs(a.lufs - L.max)) / 6));
    add("truePeak", a.truePeakDb <= t.truePeakMaxDb ? "pass" : "fail", { truePeakDb: a.truePeakDb, samplePeakDb: a.samplePeakDb }, { maxDb: t.truePeakMaxDb }, a.truePeakDb <= t.truePeakMaxDb ? null : "limit to -1 dBTP or lower", below(a.truePeakDb, t.truePeakMaxDb, 3));
    add("lowBand", a.lowBandShare >= t.lowBandShareMin ? "pass" : "fail", { lowBandShare: a.lowBandShare, subShare: a.subShare }, { min: t.lowBandShareMin }, a.lowBandShare >= t.lowBandShareMin ? null : "thin low end: more bass in 60-250 Hz (parts lower, bass louder), not more sub", above(a.lowBandShare, t.lowBandShareMin, t.lowBandShareMin));
    add("brightness", a.centroidHz <= t.centroidHzMax ? "pass" : "fail", { centroidHz: a.centroidHz, presenceShare: a.presenceShare, airShare: a.airShare }, { centroidHzMax: t.centroidHzMax }, a.centroidHz <= t.centroidHzMax ? null : "bright mix: darker lead timbre, low-pass/high-shelf the master (pitch can be fine while timbre is bright)", below(a.centroidHz, t.centroidHzMax, t.centroidHzMax));
  } else {
    for (const id of ["loudness", "truePeak", "lowBand", "brightness"]) add(id, "fail", null, null, "no decodable render");
  }

  const hardFails = checks.filter((c) => c.hard && c.status === "fail").map((c) => c.id);
  const warnings = checks.filter((c) => c.status === "warn").map((c) => c.id);
  // Score 0-100: weighted mean of per-check scores (hard checks count double). Used to pick between drafts.
  const wsum = checks.reduce((s, c) => s + (c.hard ? 2 : 1), 0);
  const score = Math.round((10000 * checks.reduce((s, c) => s + (c.hard ? 2 : 1) * c.score, 0)) / wsum) / 100;
  return { ok: hardFails.length === 0, score, hardFails, warnings, artist, genre: g, targets: t, checks, measured };
}

/** Load inputs from disk and run the gate. Missing files become failed checks, not exceptions. */
export function gateFiles({ artist, genre, configPath, projectPath, midiPath, audioPath }) {
  const config = JSON.parse(readFileSync(configPath, "utf8"));
  let project = null, projectError, midiBytes = null, audio = null, audioError;
  if (projectPath && existsSync(projectPath)) {
    try {
      const j = JSON.parse(readFileSync(projectPath, "utf8"));
      project = j.project && j.project.tracks ? j.project : j; // accept a share/export wrapper too
    } catch (e) { projectError = "project JSON does not parse: " + e.message; }
  } else projectError = projectPath ? "project file not found: " + projectPath : "missing project JSON";
  if (midiPath && existsSync(midiPath)) midiBytes = new Uint8Array(readFileSync(midiPath));
  if (audioPath && existsSync(audioPath)) {
    try { audio = decodeAudioFile(audioPath); } catch (e) { audioError = e.message; }
  } else audioError = audioPath ? "render not found: " + audioPath : "missing render";
  const report = runGate({ artist, genre, config, project, midiBytes, audio, audioError, projectError });
  report.inputs = { project: projectPath || null, midi: midiPath || null, audio: audioPath || null };
  return report;
}
