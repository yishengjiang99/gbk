// Note-data pre-check for artist drafts: the gate checks that need no audio (register, planned length,
// hook-return variation), computed from the project/MIDI alone so a draft can be screened on Day 1,
// before it is rendered. This is NOT the gate and never replaces it: scripts/artist-gate.mjs on the
// final render stays the publish authority (it also measures loudness, true peak, low band, brightness).
// Every number comes from the same functions the gate uses (composition.mjs) against the same resolved
// targets (gate.mjs resolveTargets), so a pre-check value equals the gate's note-data value for the
// same song. One difference by design: length here is the note-data duration; the gate measures the
// render, which adds the renderer's ~3 s tail.
import { readFileSync, existsSync } from "node:fs";
import { parseMidi } from "./midi.mjs";
import { songFromProject, songFromMidi } from "./song.mjs";
import { registerStats, motifStats } from "./composition.mjs";
import { resolveTargets } from "./gate.mjs";

/**
 * Run the pre-check on already-loaded inputs (same input shape as runGate, minus audio).
 * @param {{ artist: string, genre?: string, config: object, project?: object|null, midiBytes?: Uint8Array|null, projectError?: string }} input
 */
export function runPrecheck({ artist, genre, config, project, midiBytes, projectError }) {
  const { genre: g, targets: t } = resolveTargets(config, artist, genre);
  let song = null;
  if (project) {
    try { song = songFromProject(project); } catch (e) { projectError = e.message; }
  }
  if (!song && midiBytes) {
    try { song = songFromMidi(parseMidi(midiBytes)); } catch { /* no readable note data */ }
  }
  const checks = [];
  const add = (id, hard, status, value, target, detail) => {
    checks.push({ id, hard, status, value, target, ...(detail ? { detail } : {}) });
  };
  if (!song) {
    for (const id of ["register", "length", "hookVariation"]) add(id, id !== "hookVariation", "fail", null, null, projectError || "no readable project or MIDI");
  } else {
    const reg = registerStats(song);
    const regOk = reg.pctNoteTimeAtOrAboveC5 <= t.registerPctAtOrAboveC5Max;
    add("register", true, regOk ? "pass" : "fail",
      { pctNoteTimeAtOrAboveC5: reg.pctNoteTimeAtOrAboveC5, pctNoteTimeBelowC3: reg.pctNoteTimeBelowC3, medianPitch: reg.medianPitch, maxPitch: reg.maxPitch },
      { pctNoteTimeAtOrAboveC5Max: t.registerPctAtOrAboveC5Max },
      regOk ? null : "too high for " + g + ". Shift whole tracks down an octave: " + reg.highTracks.map((x) => x.track + " (median " + x.medianPitch + ")").join(", "));

    const durationSec = Math.round(song.durationSec * 10) / 10;
    const lenOk = durationSec >= t.lengthMinSec;
    add("length", true, lenOk ? "pass" : "fail",
      { durationSec, from: "notes" },
      { minSec: t.lengthMinSec },
      lenOk ? null : "the notes run " + durationSec + " s and the render adds only ~3 s of tail, so this stays under the " + t.lengthMinSec + " s floor. Add bars in the plan (see artists/CRAFT.md section 1).");

    const mo = motifStats(song);
    const m = t.motif, issues = [];
    if (mo.variedShare != null && mo.variedShare < m.variedShareMin) issues.push("variedShare " + mo.variedShare + " < " + m.variedShareMin + " (returns are copies or unrelated)");
    if (mo.literalShare != null && mo.literalShare > m.literalShareMax) issues.push("literalShare " + mo.literalShare + " > " + m.literalShareMax + " (vary the returns)");
    add("hookVariation", false, issues.length ? "warn" : "pass",
      { motif3Recurrence: mo.motif3Recurrence, literalShare: mo.literalShare, variedShare: mo.variedShare, unrelatedShare: mo.unrelatedShare, phrases2bar: mo.phrases2bar, lead: mo.lead },
      m,
      issues.join("; ") || null);
  }
  const hardFails = checks.filter((c) => c.hard && c.status === "fail").map((c) => c.id);
  const warnings = checks.filter((c) => c.status === "warn").map((c) => c.id);
  return { precheck: true, ok: hardFails.length === 0, hardFails, warnings, artist, genre: g, targets: t, checks };
}

/** Load the project/MIDI from disk and run the pre-check. Returns null when neither file was given. */
export function precheckFiles({ artist, genre, configPath, projectPath, midiPath }) {
  if (!projectPath && !midiPath) return null;
  const config = JSON.parse(readFileSync(configPath, "utf8"));
  let project = null, projectError, midiBytes = null;
  if (projectPath && existsSync(projectPath)) {
    try {
      const j = JSON.parse(readFileSync(projectPath, "utf8"));
      project = j.project && j.project.tracks ? j.project : j; // accept a share/export wrapper too
    } catch (e) { projectError = "project JSON does not parse: " + e.message; }
  } else projectError = projectPath ? "project file not found: " + projectPath : "missing project JSON";
  if (midiPath && existsSync(midiPath)) midiBytes = new Uint8Array(readFileSync(midiPath));
  const report = runPrecheck({ artist, genre, config, project, midiBytes, projectError });
  report.inputs = { project: projectPath || null, midi: midiPath || null };
  return report;
}

/** One-line human summary of a pre-check report (for drafts output). */
export function precheckLine(name, pre) {
  const c = Object.fromEntries(pre.checks.map((x) => [x.id, x]));
  const bits = [
    "register " + (c.register?.value ? c.register.value.pctNoteTimeAtOrAboveC5 + "% ≥C5 (max " + c.register.target.pctNoteTimeAtOrAboveC5Max + "%)" : "?"),
    "length " + (c.length?.value ? c.length.value.durationSec + " s (min " + c.length.target.minSec + " s)" : "?"),
    "variedShare " + (c.hookVariation?.value ? c.hookVariation.value.variedShare : "?"),
  ];
  return "  pre-check " + String(name).padEnd(8) + (pre.ok ? "ok  " : "HARD FAIL: " + pre.hardFails.join(", ") + "  ") + bits.join(" · ") + (pre.warnings.length ? "  warn: " + pre.warnings.join(", ") : "");
}
