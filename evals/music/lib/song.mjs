// Song model shared by the gate checks: one normalized view of a gbk project (preferred) or a MIDI file.
import { tickToSeconds } from "./midi.mjs";

const DRUM_CHANNEL = 9;

function barTicks(ppq, timeSig) {
  return ((ppq * 4) / timeSig.denominator) * timeSig.numerator;
}

function finish(song, sectionHints, markers) {
  const all = song.tracks.flatMap((t) => t.notes);
  song.endTick = all.reduce((m, n) => Math.max(m, n.tick + n.duration), 0);
  song.bar = barTicks(song.ppq, song.timeSig);
  song.beat = (song.ppq * 4) / song.timeSig.denominator;
  song.durationSec = tickToSeconds(song.endTick, song.ppq, song.tempos);
  song.sections = buildSections(song, sectionHints, markers);
  return song;
}

function buildSections(song, hints, markers) {
  const end = song.endTick;
  if (Array.isArray(hints) && hints.length >= 2) {
    const out = [];
    for (const s of hints) {
      const startBar = Number(s.startBar), bars = Number(s.bars);
      if (!Number.isFinite(startBar) || !Number.isFinite(bars) || bars <= 0) continue;
      const a = (startBar - 1) * song.bar, b = Math.min(end, a + bars * song.bar);
      if (b > a) out.push({ name: String(s.name ?? "section"), startTick: a, endTick: b });
    }
    if (out.length >= 2) return { source: "project.meta.sections", list: out };
  }
  if (Array.isArray(markers) && markers.length >= 3) {
    const ms = [...markers].sort((x, y) => x.tick - y.tick);
    const list = ms.map((m, i) => ({ name: m.text, startTick: m.tick, endTick: i + 1 < ms.length ? ms[i + 1].tick : end })).filter((s) => s.endTick > s.startTick);
    if (list.length >= 2) return { source: "midi markers", list };
  }
  const w = 8 * song.bar, list = [];
  for (let a = 0, i = 0; a < end; a += w, i++) list.push({ name: "bars " + (i * 8 + 1) + "-" + (i * 8 + 8), startTick: a, endTick: Math.min(end, a + w) });
  return { source: "8-bar windows", list };
}

const isDrumTrack = (name, channel) => channel === DRUM_CHANNEL || /timpani/i.test(name || "");

/** Build the song model from gbk project JSON (the body published to POST /api/shares). */
export function songFromProject(project) {
  if (!project || !Array.isArray(project.tracks) || !Array.isArray(project.notes)) throw new Error("project JSON needs tracks[] and notes[]");
  const ppq = Number(project.ppq) || 480;
  const ts = (project.timeSigs && project.timeSigs[0]) || { numerator: 4, denominator: 4 };
  const byTrack = new Map(project.tracks.map((t) => [t.id, []]));
  for (const n of project.notes) {
    if (!byTrack.has(n.trackId)) byTrack.set(n.trackId, []);
    byTrack.get(n.trackId).push({ tick: n.tick, duration: Math.max(1, n.duration), pitch: n.pitch, velocity: n.velocity ?? 64, channel: n.channel });
  }
  const tracks = project.tracks.map((t) => {
    const notes = byTrack.get(t.id).sort((a, b) => a.tick - b.tick || a.pitch - b.pitch);
    const channel = t.channel ?? notes[0]?.channel ?? 0;
    return { id: t.id, name: t.name || t.id, channel, role: t.role, drum: isDrumTrack(t.name, channel) || notes.some((n) => n.channel === DRUM_CHANNEL), notes };
  });
  return finish({ source: "project", ppq, tempos: (project.tempos || []).map((t) => ({ tick: t.tick, microPerQuarter: t.microPerQuarter })), timeSig: { numerator: ts.numerator, denominator: ts.denominator }, tracks }, project.meta?.sections, null);
}

/** Build the song model from a parsed MIDI file (parseMidi output). Empty MIDI tracks are dropped. */
export function songFromMidi(midi) {
  const ts = midi.timeSigs[0] || { numerator: 4, denominator: 4 };
  const tracks = midi.tracks.filter((t) => t.notes.length).map((t, i) => ({ id: "midi" + i, name: t.name, channel: t.notes[0].channel, drum: isDrumTrack(t.name, t.notes[0].channel) || t.notes.some((n) => n.channel === DRUM_CHANNEL), notes: t.notes }));
  return finish({ source: "midi", ppq: midi.ppq, tempos: midi.tempos, timeSig: { numerator: ts.numerator, denominator: ts.denominator }, tracks }, null, midi.markers);
}
