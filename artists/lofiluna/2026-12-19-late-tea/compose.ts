import { writeFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const PPQ = 480;
const BAR = PPQ * 4; // 1920
const X = PPQ / 4;   // 120 (16th note)

type Note = {
  id: string;
  trackId: string;
  channel: number;
  tick: number;
  duration: number;
  pitch: number;
  velocity: number;
};

type TrackSpec = {
  key: "comp" | "pad" | "bass" | "lead" | "drums" | "ctr";
  name: string;
  channel: number;
  program: number;
  volume: number;
  pan: number;
  color: string;
  filterCents?: number; // SF2 gen 8 initialFilterFc
};

type Section = { name: string; startBar: number; bars: number; energy: number };
type ChordDef = { root: number; vo: number[] };

// Deterministic PRNG (Mulberry32)
function makeRng(seed: number) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function centsForHz(hz: number): number {
  return Math.round(1200 * Math.log2(hz / 8.175798915643707));
}

// Write standard Type 1 SMF MIDI file
function writeMidi(
  outPath: string,
  bpm: number,
  tracks: { name: string; channel: number; program: number; volume: number; pan: number; notes: Note[] }[]
) {
  const vlq = (n: number): number[] => {
    const out: number[] = [];
    let v = Math.max(0, Math.floor(n));
    out.push(v & 0x7f);
    while ((v >>= 7) > 0) out.push((v & 0x7f) | 0x80);
    return out.reverse();
  };
  const u32 = (n: number) => [(n >>> 24) & 0xff, (n >>> 16) & 0xff, (n >>> 8) & 0xff, n & 0xff];
  const u16 = (n: number) => [(n >>> 8) & 0xff, n & 0xff];
  const strBytes = (s: string) => Array.from(Buffer.from(s, "ascii"));

  const mkTrackChunk = (events: { tick: number; bytes: number[] }[]): number[] => {
    events.sort((a, b) => a.tick - b.tick);
    const body: number[] = [];
    let last = 0;
    for (const ev of events) {
      const dt = Math.max(0, ev.tick - last);
      last = ev.tick;
      body.push(...vlq(dt), ...ev.bytes);
    }
    body.push(0x00, 0xff, 0x2f, 0x00); // End of Track
    return [...strBytes("MTrk"), ...u32(body.length), ...body];
  };

  const microPerQuarter = Math.round(60_000_000 / bpm);
  const tempoTrack = mkTrackChunk([
    { tick: 0, bytes: [0xff, 0x51, 0x03, (microPerQuarter >>> 16) & 0xff, (microPerQuarter >>> 8) & 0xff, microPerQuarter & 0xff] },
    { tick: 0, bytes: [0xff, 0x58, 0x04, 4, 2, 24, 8] },
  ]);

  const chunks: number[] = [
    ...strBytes("MThd"),
    ...u32(6),
    ...u16(1),
    ...u16(1 + tracks.length),
    ...u16(PPQ),
    ...tempoTrack,
  ];

  for (const tr of tracks) {
    const ch = tr.channel & 0x0f;
    const evs: { tick: number; bytes: number[] }[] = [
      { tick: 0, bytes: [0xff, 0x03, tr.name.length, ...strBytes(tr.name)] },
      { tick: 0, bytes: [0xc0 | ch, tr.program & 0x7f] },
      { tick: 0, bytes: [0xb0 | ch, 7, tr.volume & 0x7f] },
      { tick: 0, bytes: [0xb0 | ch, 10, tr.pan & 0x7f] },
    ];
    for (const n of tr.notes) {
      evs.push({ tick: n.tick, bytes: [0x90 | ch, n.pitch & 0x7f, Math.max(1, n.velocity & 0x7f)] });
      evs.push({ tick: n.tick + n.duration, bytes: [0x80 | ch, n.pitch & 0x7f, 0] });
    }
    chunks.push(...mkTrackChunk(evs));
  }

  writeFileSync(outPath, Uint8Array.from(chunks));
}

// Helper for lead phrase notes: [barOffset (0 or 1), step16 (0..15), dur16, pitch, vel]
type PhraseNote = [number, number, number, number, number];

interface DraftConfig {
  id: string;
  slug: string;
  title: string;
  key: string;
  bpm: number;
  swing: number;
  seed: number;
  sections: Section[];
  chords: Record<string, ChordDef>;
  introProg: string[];
  aProg: string[];
  bProg: string[];
  outroProg: string[];
  tracks: TrackSpec[];
  compStyleA: "strum" | "keys" | "vibes";
  compStyleB: "arp" | "roll" | "sync";
  bassStyleA: "two" | "groove" | "walk";
  bassStyleB: "walk" | "groove" | "two";
  drumFlavor: "lofi_rim" | "boom_soft" | "brush";
  reverb: { roomSize: number; damping: number; reverbLevel: number; chorusLevel: number };
  buildLead: (add: (k: TrackSpec["key"], bar: number, step16: number, dur16: number, pitch: number, vel: number, swing?: boolean) => void) => void;
  buildCounter: (add: (k: TrackSpec["key"], bar: number, step16: number, dur16: number, pitch: number, vel: number, swing?: boolean) => void) => void;
}

function generateDraft(cfg: DraftConfig, outDir: string) {
  mkdirSync(outDir, { recursive: true });
  const rng = makeRng(cfg.seed);
  const randInt = (lo: number, hi: number) => lo + Math.floor(rng() * (hi - lo + 1));

  const lastBar = cfg.sections[cfg.sections.length - 1].startBar + cfg.sections[cfg.sections.length - 1].bars - 1;
  const secOf = (bar: number): Section => {
    for (const s of cfg.sections) {
      if (bar >= s.startBar && bar < s.startBar + s.bars) return s;
    }
    return cfg.sections[cfg.sections.length - 1];
  };
  const chordNameOf = (bar: number): string => {
    const s = secOf(bar);
    const rel = bar - s.startBar;
    if (s.name === "Intro") return cfg.introProg[rel % cfg.introProg.length];
    if (s.name === "Outro") return cfg.outroProg[rel % cfg.outroProg.length];
    if (s.name === "B") return cfg.bProg[rel % cfg.bProg.length];
    return cfg.aProg[rel % cfg.aProg.length];
  };

  const trackIds: Record<string, string> = {};
  const trackByKey: Record<string, TrackSpec> = {};
  for (const t of cfg.tracks) {
    trackIds[t.key] = "trk_" + cfg.id + "_" + t.key;
    trackByKey[t.key] = t;
  }

  const notesByKey: Record<string, Note[]> = { comp: [], pad: [], bass: [], lead: [], drums: [], ctr: [] };
  let noteSeq = 0;

  const add = (
    k: TrackSpec["key"],
    bar: number,
    step16: number,
    dur16: number,
    pitch: number,
    vel: number,
    swing = true
  ) => {
    let t = Math.round(step16 * X);
    if (swing && Math.round(step16) % 2 === 1) t += cfg.swing;
    const tick = (bar - 1) * BAR + t;
    const duration = Math.max(30, Math.round(dur16 * X));
    const velocity = Math.max(1, Math.min(127, Math.round(vel)));
    notesByKey[k].push({
      id: "n_" + cfg.id + "_" + (++noteSeq),
      trackId: trackIds[k],
      channel: trackByKey[k].channel,
      tick,
      duration,
      pitch: Math.round(pitch),
      velocity,
    });
  };

  // 1. PAD
  for (let b = 1; b <= lastBar; b++) {
    const s = secOf(b);
    const ch = cfg.chords[chordNameOf(b)];
    if (s.name === "A2" && b - s.startBar < 2) continue;
    const baseVel = s.name === "Intro" ? 54 : s.name === "B" ? 58 : s.name === "Outro" ? 48 : 46;
    const dur16 = b === lastBar ? 15.5 : 15.6;
    for (const p of ch.vo.slice(0, 3)) {
      add("pad", b, 0, dur16, p, baseVel + randInt(-2, 2), false);
    }
  }

  // 2. COMP
  const strum = (b: number, step16: number, pitches: number[], vel: number, gap16: number, dur16: number) => {
    pitches.forEach((p, i) => {
      add("comp", b, step16 + i * gap16, Math.max(1, dur16 - i * gap16), p, vel - i * 2 + randInt(-2, 2), false);
    });
  };

  for (let b = 1; b <= lastBar; b++) {
    const s = secOf(b);
    const rel = b - s.startBar;
    const ch = cfg.chords[chordNameOf(b)];
    const vo = ch.vo;
    const baseVel = s.name === "Intro" ? 64 : s.name === "B" ? 72 : s.name === "Outro" ? 58 : 66;

    if (s.name === "Outro" || b === lastBar) {
      strum(b, 0, vo, baseVel, 0.25, b === lastBar ? 15 : 13);
      continue;
    }
    if (s.name === "Intro") {
      strum(b, 0, vo, baseVel, 0.22, 10);
      if (rel % 2 === 1) strum(b, 10, vo.slice(1), baseVel - 12, 0.15, 4);
      continue;
    }

    const style = s.name === "B" ? cfg.compStyleB : cfg.compStyleA;
    if (style === "strum") {
      strum(b, 0, vo, baseVel, 0.18, 6.5);
      strum(b, 6.5, vo.slice(1), baseVel - 10, 0.14, 3.5);
      if (rel % 2 === 1) strum(b, 11, vo.slice(1), baseVel - 14, 0.12, 3);
    } else if (style === "keys") {
      strum(b, 0, vo, baseVel, 0.06, 7.5);
      strum(b, 7.5, vo, baseVel - 9, 0.06, 4.5);
      if (rel % 4 === 3) strum(b, 13.5, vo.slice(1), baseVel - 12, 0.05, 2);
    } else if (style === "vibes") {
      strum(b, 0, vo, baseVel - 2, 0.08, 6);
      strum(b, 6, vo.slice(1), baseVel - 10, 0.08, 4);
      strum(b, 12, vo.slice(0, 3), baseVel - 12, 0.08, 3);
    } else if (style === "arp") {
      const pat = [vo[0], vo[1], vo[2], vo[3] ?? vo[2], vo[1], vo[2], vo[3] ?? vo[2], vo[1]];
      pat.forEach((p, i) => add("comp", b, i * 2, 2.6, p, baseVel - 6 - (i % 2) * 6 + randInt(-2, 2), true));
    } else if (style === "roll") {
      const pat = [vo[0], vo[2], vo[1], vo[3] ?? vo[2], vo[0], vo[2], vo[3] ?? vo[2], vo[2]];
      pat.forEach((p, i) => add("comp", b, i * 2, 2.8, p, baseVel - 4 - (i % 2) * 5 + randInt(-2, 2), true));
    } else if (style === "sync") {
      strum(b, 0, vo, baseVel, 0.06, 4.5);
      strum(b, 5, vo.slice(1), baseVel - 8, 0.06, 3.5);
      strum(b, 10, vo, baseVel - 6, 0.06, 4.5);
      if (rel % 2 === 1) strum(b, 14.5, vo.slice(1), baseVel - 12, 0.05, 1.5);
    }
  }

  // 3. BASS
  for (let b = 1; b <= lastBar; b++) {
    const s = secOf(b);
    const rel = b - s.startBar;
    const ch = cfg.chords[chordNameOf(b)];
    const nxtCh = cfg.chords[chordNameOf(Math.min(b + 1, lastBar))];
    let r = ch.root;
    while (r < 35) r += 12;
    while (r > 47) r -= 12;
    let nr = nxtCh.root;
    while (nr < 35) nr += 12;
    while (nr > 47) nr -= 12;
    const fifth = r + 7 <= 50 ? r + 7 : r - 5;
    const approach = Math.abs(nr - 1 - r) < 7 ? nr - 1 : nr + 1;

    if (s.name === "Intro") {
      if (rel < 2) continue;
      add("bass", b, 0, 7.5, r, 86, false);
      add("bass", b, 8, 7.0, fifth, 76, false);
      continue;
    }
    if (s.name === "Outro") {
      if (b === lastBar) {
        add("bass", b, 0, 15.5, r, 88, false);
      } else {
        add("bass", b, 0, 7.5, r, 84, false);
        add("bass", b, 8, 6.5, fifth, 74, false);
      }
      continue;
    }

    const style = s.name === "B" ? cfg.bassStyleB : cfg.bassStyleA;
    if (style === "two") {
      add("bass", b, 0, 7.5, r, 98 + randInt(-3, 3), false);
      add("bass", b, 8, 4.5, fifth, 86 + randInt(-3, 3), false);
      if (rel % 2 === 1) {
        add("bass", b, 13, 2.5, approach, 82 + randInt(-3, 3), true);
      } else {
        add("bass", b, 12.5, 3.0, r, 80 + randInt(-3, 3), true);
      }
    } else if (style === "groove") {
      add("bass", b, 0, 6.5, r, 100 + randInt(-3, 3), false);
      add("bass", b, 6.5, 3.0, r, 86 + randInt(-3, 3), true);
      add("bass", b, 10, 3.5, fifth, 88 + randInt(-3, 3), false);
      add("bass", b, 14, 1.8, approach, 82 + randInt(-3, 3), true);
    } else if (style === "walk") {
      const third = ch.vo[1] ? (ch.vo[1] % 12) + Math.floor(r / 12) * 12 : r + 3;
      const walk3 = third > 52 ? third - 12 : third < 36 ? third + 12 : third;
      add("bass", b, 0, 3.7, r, 96 + randInt(-3, 3), false);
      add("bass", b, 4, 3.7, walk3, 86 + randInt(-3, 3), false);
      add("bass", b, 8, 3.7, fifth, 88 + randInt(-3, 3), false);
      add("bass", b, 12, 3.7, approach, 84 + randInt(-3, 3), false);
    }
  }

  // 4. DRUMS
  for (let b = 1; b <= lastBar; b++) {
    const s = secOf(b);
    const rel = b - s.startBar;
    if (s.name === "Intro") continue;
    if (s.name === "Outro") {
      if (b < lastBar) {
        add("drums", b, 0, 1.5, 36, 72, false);
        add("drums", b, 4, 0.8, 42, 34, false);
        add("drums", b, 8, 1.5, 36, 60, false);
        add("drums", b, 12, 0.8, 42, 32, false);
      } else {
        add("drums", b, 0, 2.0, 36, 68, false);
      }
      continue;
    }
    if (s.name === "A2" && rel < 2) {
      add("drums", b, 0, 1.5, 36, 74, false);
      for (let st = 0; st < 16; st += 2) {
        add("drums", b, st, 0.6, 42, st % 4 === 0 ? 40 : 28, true);
      }
      continue;
    }

    const isB = s.name === "B";
    const backbeat = isB ? 38 : 37;
    const bbVel = isB ? 66 : 62;

    if (cfg.drumFlavor === "lofi_rim") {
      add("drums", b, 0, 1.5, 36, 94 + randInt(-3, 3), false);
      add("drums", b, 7, 1.2, 36, 72 + randInt(-3, 3), true);
      add("drums", b, 10, 1.5, 36, 86 + randInt(-3, 3), false);
      if (rel % 2 === 1) add("drums", b, 15, 1.0, 36, 62 + randInt(-3, 3), true);
    } else if (cfg.drumFlavor === "boom_soft") {
      add("drums", b, 0, 1.5, 36, 98 + randInt(-3, 3), false);
      add("drums", b, 6, 1.2, 36, 76 + randInt(-3, 3), false);
      add("drums", b, 10, 1.5, 36, 90 + randInt(-3, 3), false);
      if (isB && rel % 2 === 1) add("drums", b, 14, 1.0, 36, 70, false);
    } else {
      add("drums", b, 0, 1.5, 36, 90 + randInt(-3, 3), false);
      add("drums", b, 7, 1.2, 36, 70 + randInt(-3, 3), true);
      add("drums", b, 10, 1.5, 36, 82 + randInt(-3, 3), false);
    }

    add("drums", b, 4, 1.0, backbeat, bbVel + randInt(-4, 4), false);
    add("drums", b, 12, 1.0, backbeat, bbVel + 2 + randInt(-4, 4), false);
    if (isB || rel % 4 === 3) {
      add("drums", b, 15, 0.7, 37, 36 + randInt(-3, 3), true);
    }

    for (let st = 0; st < 16; st += 2) {
      const accent = st % 4 === 0 ? 40 : 26;
      const v = accent + (isB ? 4 : 0) + randInt(-3, 3);
      add("drums", b, st, 0.5, 42, v, true);
    }
  }

  // 5. LEAD & COUNTER
  cfg.buildLead(add);
  cfg.buildCounter(add);

  const allNotes: Note[] = [];
  for (const k of ["comp", "pad", "bass", "lead", "drums", "ctr"] as const) {
    notesByKey[k].sort((a, b) => a.tick - b.tick);
    allNotes.push(...notesByKey[k]);
  }
  allNotes.sort((a, b) => a.tick - b.tick);

  const endTick = lastBar * BAR;
  const microPerQuarter = Math.round(60_000_000 / cfg.bpm);

  const soundTracks: Record<string, { gen: number; mode: string; value: number }[]> = {};
  for (const t of cfg.tracks) {
    if (t.filterCents !== undefined) {
      soundTracks[trackIds[t.key]] = [{ gen: 8, mode: "set", value: t.filterCents }];
    }
  }

  const project = {
    schemaVersion: 1,
    id: "proj_" + cfg.id,
    revision: 1,
    name: cfg.title,
    ppq: PPQ,
    format: 1,
    tracks: cfg.tracks.map((t) => ({
      id: trackIds[t.key],
      name: t.name,
      channel: t.channel,
      color: t.color,
      visible: true,
      mix: { volume: t.volume, pan: t.pan, expression: 127, mute: false, solo: false },
    })),
    notes: allNotes,
    ccs: [],
    pitchBends: [],
    channelPressure: [],
    polyPressure: [],
    programs: cfg.tracks.map((t) => ({
      id: "pg_" + cfg.id + "_" + t.key,
      trackId: trackIds[t.key],
      channel: t.channel,
      tick: 0,
      program: t.program,
      bankMsb: 0,
      bankLsb: 0,
    })),
    tempos: [{ tick: 0, microPerQuarter }],
    timeSigs: [{ tick: 0, numerator: 4, denominator: 4 }],
    raw: [],
    endTick,
    selection: { noteIds: [] },
    loop: { enabled: false, startTick: 0, endTick },
    meta: {
      owner: "agent",
      createdAt: Date.now(),
      key: cfg.key,
      descriptors: { form: "intro-A-B-A2-outro", style: "lofiluna-chillhop" },
      sections: cfg.sections,
    },
    sound: {
      tracks: soundTracks,
      effects: {
        enabled: true,
        roomSize: cfg.reverb.roomSize,
        damping: cfg.reverb.damping,
        reverbLevel: cfg.reverb.reverbLevel,
        chorusLevel: cfg.reverb.chorusLevel,
        chorusDepthMs: 1,
        chorusRateHz: 0.25,
        chorusDelayMs: 10,
      },
    },
  };

  writeFileSync(join(outDir, "project.json"), JSON.stringify(project, null, 2));
  writeMidi(
    join(outDir, cfg.slug + ".mid"),
    cfg.bpm,
    cfg.tracks.map((t) => ({
      name: t.name,
      channel: t.channel,
      program: t.program,
      volume: t.volume,
      pan: t.pan,
      notes: notesByKey[t.key],
    }))
  );

  const leadNotes = notesByKey.lead;
  const meanV = leadNotes.reduce((s, n) => s + n.velocity, 0) / leadNotes.length;
  const sdV = Math.sqrt(leadNotes.reduce((s, n) => s + (n.velocity - meanV) ** 2, 0) / leadNotes.length);
  const pitches = allNotes.filter((n) => n.channel !== 9);
  const highDur = pitches.filter((n) => n.pitch >= 72).reduce((s, n) => s + n.duration, 0);
  const totDur = pitches.reduce((s, n) => s + n.duration, 0);
  console.log(
    "[" + cfg.id + "] " + cfg.title + " (" + cfg.key + ", " + cfg.bpm + " BPM): " +
    allNotes.length + " notes, leadSD=" + sdV.toFixed(1) + ", pct>=C5=" + ((100 * highDur) / totDur).toFixed(2) + "%"
  );
}

const SECTIONS: Section[] = [
  { name: "Intro", startBar: 1, bars: 4, energy: 0.35 },
  { name: "A", startBar: 5, bars: 16, energy: 0.6 },
  { name: "B", startBar: 21, bars: 16, energy: 0.8 },
  { name: "A2", startBar: 37, bars: 16, energy: 0.68 },
  { name: "Outro", startBar: 53, bars: 4, energy: 0.3 },
];

function emitPhrase(
  add: (k: TrackSpec["key"], bar: number, step16: number, dur16: number, pitch: number, vel: number, swing?: boolean) => void,
  k: TrackSpec["key"],
  startBar: number,
  notes: PhraseNote[],
  velShift = 0
) {
  for (const [bOff, st, dur, p, v] of notes) {
    add(k, startBar + bOff, st, dur, p, v + velShift, true);
  }
}

// DRAFT 1: "Late Tea" — G major, 82 BPM
const d1: DraftConfig = {
  id: "d1",
  slug: "late_tea",
  title: "Late Tea",
  key: "G major",
  bpm: 82,
  swing: 26,
  seed: 121901,
  sections: SECTIONS,
  chords: {
    Gmaj9:   { root: 43, vo: [50, 54, 57, 59] },
    Em9:     { root: 40, vo: [50, 54, 55, 59] },
    Cmaj9:   { root: 36, vo: [48, 52, 55, 59] },
    Am9:     { root: 45, vo: [48, 52, 55, 59] },
    D13sus4: { root: 38, vo: [48, 52, 55, 57] },
    D13:     { root: 38, vo: [48, 52, 54, 59] },
    Bm7:     { root: 47, vo: [50, 54, 57, 59] },
    E7b9:    { root: 40, vo: [50, 53, 56, 59] },
    Fsm7b5:  { root: 42, vo: [48, 52, 54, 57] },
    B7b9:    { root: 47, vo: [48, 51, 54, 57] },
    A13:     { root: 45, vo: [49, 52, 55, 59] },
  },
  introProg: ["Gmaj9", "Em9", "Cmaj9", "D13sus4"],
  aProg: ["Gmaj9", "Em9", "Am9", "D13", "Bm7", "E7b9", "Am9", "D13sus4"],
  bProg: [
    "Cmaj9", "Bm7", "Am9", "Gmaj9", "Fsm7b5", "B7b9", "Em9", "A13",
    "Am9", "D13", "Bm7", "E7b9", "Am9", "D13sus4", "Gmaj9", "D13sus4",
  ],
  outroProg: ["Cmaj9", "D13sus4", "Gmaj9", "Gmaj9"],
  tracks: [
    { key: "comp",  name: "Jazz Guitar",   channel: 0, program: 26, volume: 64,  pan: 44, color: "#4fc3f7", filterCents: centsForHz(1900) },
    { key: "pad",   name: "Warm Pad",      channel: 1, program: 89, volume: 32,  pan: 82, color: "#ffb74d", filterCents: centsForHz(1400) },
    { key: "bass",  name: "Fingered Bass", channel: 2, program: 33, volume: 122, pan: 64, color: "#81c784", filterCents: centsForHz(1200) },
    { key: "lead",  name: "Muted Trumpet", channel: 3, program: 59, volume: 108, pan: 58, color: "#e57373", filterCents: centsForHz(2100) },
    { key: "drums", name: "Lo-fi Rim Kit", channel: 9, program: 0,  volume: 86,  pan: 64, color: "#ba68c8" },
    { key: "ctr",   name: "Cello",         channel: 4, program: 42, volume: 78,  pan: 74, color: "#fff176", filterCents: centsForHz(1600) },
  ],
  compStyleA: "strum",
  compStyleB: "arp",
  bassStyleA: "groove",
  bassStyleB: "walk",
  drumFlavor: "lofi_rim",
  reverb: { roomSize: 0.58, damping: 0.68, reverbLevel: 0.24, chorusLevel: 0.04 },
  buildLead(add) {
    const H_base: PhraseNote[] = [
      [0, 0, 2.5, 71, 86], [0, 3, 2, 69, 76], [0, 6, 4.5, 67, 94], [0, 11, 2, 64, 68], [0, 13.5, 2.2, 67, 80],
      [1, 0, 3, 69, 88], [1, 3.5, 2.5, 67, 74], [1, 6.5, 2.5, 64, 68], [1, 9.5, 5.5, 62, 60],
    ];
    const H_intro: PhraseNote[] = [
      [0, 2, 2.5, 71, 66], [0, 5, 2, 69, 60], [0, 8, 5, 67, 72], [0, 14, 2, 64, 56],
      [1, 0, 5, 62, 54],
    ];
    const H_orn: PhraseNote[] = [
      [0, 0, 2.5, 71, 90], [0, 3, 2, 69, 78], [0, 6, 2, 67, 96], [0, 8, 1.5, 69, 74], [0, 9.5, 1.5, 67, 82], [0, 11.5, 2, 64, 70], [0, 14, 1.8, 67, 82],
      [1, 0, 3, 69, 92], [1, 3.5, 2, 71, 84], [1, 6, 2.5, 67, 74], [1, 9, 6, 62, 62],
    ];
    const H_ans1: PhraseNote[] = [
      [0, 0, 2.5, 69, 84], [0, 3, 2, 67, 72], [0, 6, 4.5, 66, 90], [0, 11, 2, 62, 66], [0, 13.5, 2.2, 64, 76],
      [1, 0, 3, 67, 88], [1, 3.5, 2.5, 64, 72], [1, 6.5, 2.5, 62, 66], [1, 9.5, 5.5, 59, 58],
    ];
    const H_fill: PhraseNote[] = [
      [0, 0, 2, 71, 92], [0, 2.5, 1.5, 69, 76], [0, 4.5, 1.5, 67, 84], [0, 6.5, 3.5, 67, 96], [0, 10.5, 1.5, 66, 70], [0, 12, 1.5, 64, 68], [0, 14, 1.8, 67, 82],
      [1, 0, 2.5, 69, 90], [1, 3, 1.5, 67, 76], [1, 5, 2, 64, 70], [1, 7.5, 2, 62, 64], [1, 10, 5, 67, 66],
    ];
    const H_shift: PhraseNote[] = [
      [0, 2, 2.5, 71, 94], [0, 5, 2, 69, 80], [0, 8, 4, 67, 98], [0, 12.5, 1.8, 64, 72], [0, 14.5, 1.5, 67, 84],
      [1, 2, 3, 69, 90], [1, 5.5, 2.5, 67, 76], [1, 8.5, 2.5, 64, 68], [1, 11.5, 4, 62, 62],
    ];
    const B_1: PhraseNote[] = [
      [0, 0, 3, 67, 88], [0, 3.5, 2, 69, 80], [0, 6, 4.5, 71, 98], [0, 11, 2, 69, 76], [0, 13.5, 2, 67, 82],
      [1, 0, 3.5, 66, 90], [1, 4, 2, 67, 78], [1, 6.5, 3, 69, 86], [1, 10, 5, 64, 66],
    ];
    const B_2: PhraseNote[] = [
      [0, 0, 2.5, 69, 92], [0, 3, 2, 67, 78], [0, 6, 4.5, 66, 94], [0, 11, 2, 64, 72], [0, 13.5, 2, 62, 76],
      [1, 0, 3, 64, 88], [1, 3.5, 2.5, 66, 80], [1, 6.5, 3, 67, 92], [1, 10, 5, 69, 74],
    ];
    const B_peak: PhraseNote[] = [
      [0, 0, 2.5, 71, 96], [0, 3, 2, 69, 84], [0, 6, 4, 67, 100], [0, 10.5, 2, 69, 86], [0, 13, 2.5, 71, 94],
      [1, 0, 3, 69, 92], [1, 3.5, 2.5, 67, 80], [1, 6.5, 2.5, 64, 74], [1, 9.5, 5.5, 67, 70],
    ];
    const H_outro: PhraseNote[] = [
      [0, 0, 3, 71, 72], [0, 3.5, 2.5, 69, 64], [0, 6.5, 5, 67, 76], [0, 12, 3.5, 64, 58],
      [1, 0, 4, 62, 62], [1, 5, 9, 59, 52],
    ];

    emitPhrase(add, "lead", 2, H_intro);
    emitPhrase(add, "lead", 5, H_base);
    emitPhrase(add, "lead", 9, H_ans1);
    emitPhrase(add, "lead", 13, H_orn);
    emitPhrase(add, "lead", 17, H_ans1, -4);
    emitPhrase(add, "lead", 21, B_1);
    emitPhrase(add, "lead", 25, B_2);
    emitPhrase(add, "lead", 29, B_peak);
    emitPhrase(add, "lead", 33, H_ans1, 2);
    emitPhrase(add, "lead", 37, H_fill);
    emitPhrase(add, "lead", 41, H_ans1, 2);
    emitPhrase(add, "lead", 45, H_shift);
    emitPhrase(add, "lead", 49, H_orn, -6);
    emitPhrase(add, "lead", 53, H_outro);
  },
  buildCounter(add) {
    const ansA: PhraseNote[] = [
      [0, 2, 3, 55, 64], [0, 6, 3, 57, 70], [0, 10, 5, 59, 66],
      [1, 0, 4, 57, 62], [1, 5, 7, 54, 56],
    ];
    const ansB: PhraseNote[] = [
      [0, 0, 4, 52, 68], [0, 5, 3, 55, 72], [0, 9, 6, 57, 74],
      [1, 0, 4, 59, 76], [1, 5, 6, 55, 64],
    ];
    emitPhrase(add, "ctr", 23, ansB);
    emitPhrase(add, "ctr", 27, ansA, 4);
    emitPhrase(add, "ctr", 31, ansB, 4);
    emitPhrase(add, "ctr", 35, ansA);
    emitPhrase(add, "ctr", 39, ansA);
    emitPhrase(add, "ctr", 43, ansB, -2);
    emitPhrase(add, "ctr", 47, ansA, 2);
    emitPhrase(add, "ctr", 51, ansA, -4);
    add("ctr", 55, 0, 15, 50, 56, false);
    add("ctr", 56, 0, 15, 43, 52, false);
  },
};

// DRAFT 2: "Corner Seat" — F minor, 78 BPM
const d2: DraftConfig = {
  id: "d2",
  slug: "corner_seat",
  title: "Corner Seat",
  key: "F minor",
  bpm: 78,
  swing: 28,
  seed: 121902,
  sections: SECTIONS,
  chords: {
    Fm9:    { root: 41, vo: [48, 51, 55, 56] },
    Bbm9:   { root: 46, vo: [48, 53, 56, 58] },
    Eb13:   { root: 39, vo: [48, 53, 55, 58] },
    Abmaj9: { root: 44, vo: [48, 51, 55, 58] },
    Dbmaj9: { root: 37, vo: [48, 51, 53, 56] },
    Gm7b5:  { root: 43, vo: [49, 53, 55, 58] },
    C7b9:   { root: 36, vo: [49, 52, 55, 58] },
    C7alt:  { root: 36, vo: [49, 52, 56, 58] },
    Cm7:    { root: 36, vo: [48, 51, 55, 58] },
  },
  introProg: ["Fm9", "Dbmaj9", "Bbm9", "C7alt"],
  aProg: ["Fm9", "Bbm9", "Eb13", "Abmaj9", "Dbmaj9", "Gm7b5", "C7b9", "Fm9"],
  bProg: [
    "Bbm9", "Eb13", "Abmaj9", "Dbmaj9", "Gm7b5", "C7b9", "Fm9", "Cm7",
    "Bbm9", "Eb13", "Cm7", "Fm9", "Dbmaj9", "Gm7b5", "C7alt", "C7b9",
  ],
  outroProg: ["Dbmaj9", "C7b9", "Fm9", "Fm9"],
  tracks: [
    { key: "comp",  name: "Warm Rhodes",   channel: 0, program: 5,  volume: 66,  pan: 46, color: "#4fc3f7", filterCents: centsForHz(1800) },
    { key: "pad",   name: "Slow Strings",  channel: 1, program: 49, volume: 30,  pan: 82, color: "#ffb74d", filterCents: centsForHz(1350) },
    { key: "bass",  name: "Fretless Bass", channel: 2, program: 35, volume: 124, pan: 64, color: "#81c784", filterCents: centsForHz(1150) },
    { key: "lead",  name: "Clarinet",      channel: 3, program: 71, volume: 106, pan: 58, color: "#e57373", filterCents: centsForHz(1950) },
    { key: "drums", name: "Soft Boom Kit", channel: 9, program: 0,  volume: 86,  pan: 64, color: "#ba68c8" },
    { key: "ctr",   name: "French Horn",   channel: 4, program: 60, volume: 76,  pan: 74, color: "#fff176", filterCents: centsForHz(1550) },
  ],
  compStyleA: "keys",
  compStyleB: "roll",
  bassStyleA: "two",
  bassStyleB: "groove",
  drumFlavor: "boom_soft",
  reverb: { roomSize: 0.62, damping: 0.70, reverbLevel: 0.26, chorusLevel: 0.05 },
  buildLead(add) {
    const H_base: PhraseNote[] = [
      [0, 0, 2.5, 60, 80], [0, 3, 2, 63, 76], [0, 6, 4.5, 65, 96], [0, 11, 2, 67, 84], [0, 13.5, 2.2, 65, 76],
      [1, 0, 2.5, 63, 86], [1, 3, 2, 61, 72], [1, 5.5, 2.5, 60, 74], [1, 8.5, 2, 58, 64], [1, 11, 4.5, 60, 60],
    ];
    const H_intro: PhraseNote[] = [
      [0, 2, 2.5, 60, 62], [0, 5, 2, 63, 66], [0, 8, 5, 65, 74], [0, 13.5, 2, 63, 58],
      [1, 0, 5.5, 60, 54],
    ];
    const H_ans: PhraseNote[] = [
      [0, 0, 2.5, 65, 86], [0, 3, 2, 63, 74], [0, 6, 4.5, 61, 90], [0, 11, 2, 60, 70], [0, 13.5, 2.2, 58, 66],
      [1, 0, 3, 60, 84], [1, 3.5, 2, 63, 76], [1, 6, 2.5, 61, 70], [1, 9, 6, 60, 58],
    ];
    const H_orn: PhraseNote[] = [
      [0, 0, 2.5, 60, 84], [0, 3, 2, 63, 78], [0, 6, 2, 65, 96], [0, 8, 1.5, 67, 82], [0, 9.5, 1.5, 65, 84], [0, 11.5, 2, 68, 92], [0, 14, 1.8, 65, 76],
      [1, 0, 2.5, 63, 88], [1, 3, 2, 61, 72], [1, 5.5, 2.5, 60, 74], [1, 8.5, 2, 58, 64], [1, 11, 4.5, 60, 62],
    ];
    const B_1: PhraseNote[] = [
      [0, 0, 2.5, 63, 86], [0, 3, 2, 65, 80], [0, 6, 4.5, 68, 98], [0, 11, 2, 70, 92], [0, 13.5, 2, 68, 82],
      [1, 0, 3, 67, 90], [1, 3.5, 2, 65, 78], [1, 6, 3, 63, 74], [1, 9.5, 5.5, 60, 64],
    ];
    const B_2: PhraseNote[] = [
      [0, 0, 2.5, 67, 90], [0, 3, 2, 65, 78], [0, 6, 4.5, 63, 92], [0, 11, 2, 61, 74], [0, 13.5, 2, 60, 76],
      [1, 0, 3, 63, 86], [1, 3.5, 2, 65, 82], [1, 6, 3, 67, 94], [1, 9.5, 5.5, 65, 72],
    ];
    const H_fill: PhraseNote[] = [
      [0, 0, 2, 60, 86], [0, 2.5, 1.5, 62, 74], [0, 4.5, 1.5, 63, 82], [0, 6.5, 3.5, 65, 98], [0, 10.5, 1.5, 67, 86], [0, 12.5, 1.5, 68, 90], [0, 14.5, 1.5, 65, 78],
      [1, 0, 2.5, 63, 88], [1, 3, 1.5, 61, 72], [1, 5, 2, 60, 74], [1, 7.5, 2, 58, 66], [1, 10, 5, 60, 64],
    ];
    const H_shift: PhraseNote[] = [
      [0, 2, 2.5, 60, 86], [0, 5, 2, 63, 80], [0, 8, 4, 65, 98], [0, 12.5, 1.8, 67, 86], [0, 14.5, 1.5, 65, 78],
      [1, 2, 2.5, 63, 86], [1, 5, 2, 61, 74], [1, 7.5, 2.5, 60, 72], [1, 10.5, 4.5, 58, 60],
    ];
    const H_outro: PhraseNote[] = [
      [0, 0, 3, 60, 68], [0, 3.5, 2.5, 63, 66], [0, 6.5, 5, 65, 74], [0, 12, 3.5, 63, 60],
      [1, 0, 4, 61, 58], [1, 5, 9, 60, 50],
    ];

    emitPhrase(add, "lead", 2, H_intro);
    emitPhrase(add, "lead", 5, H_base);
    emitPhrase(add, "lead", 9, H_ans);
    emitPhrase(add, "lead", 13, H_orn);
    emitPhrase(add, "lead", 17, H_ans, -4);
    emitPhrase(add, "lead", 21, B_1);
    emitPhrase(add, "lead", 25, B_2);
    emitPhrase(add, "lead", 29, B_1, 3);
    emitPhrase(add, "lead", 33, H_ans, 2);
    emitPhrase(add, "lead", 37, H_fill);
    emitPhrase(add, "lead", 41, H_ans, 2);
    emitPhrase(add, "lead", 45, H_shift);
    emitPhrase(add, "lead", 49, H_orn, -6);
    emitPhrase(add, "lead", 53, H_outro);
  },
  buildCounter(add) {
    const horn1: PhraseNote[] = [
      [0, 2, 4, 53, 66], [0, 7, 3, 56, 72], [0, 11, 4.5, 58, 70],
      [1, 0, 5, 56, 66], [1, 6, 7, 53, 58],
    ];
    const horn2: PhraseNote[] = [
      [0, 0, 4, 55, 70], [0, 5, 4, 58, 74], [0, 10, 5, 60, 76],
      [1, 0, 4.5, 58, 68], [1, 5.5, 7, 55, 60],
    ];
    emitPhrase(add, "ctr", 23, horn1);
    emitPhrase(add, "ctr", 27, horn2);
    emitPhrase(add, "ctr", 31, horn1, 4);
    emitPhrase(add, "ctr", 35, horn2, -2);
    emitPhrase(add, "ctr", 39, horn1);
    emitPhrase(add, "ctr", 43, horn2, -2);
    emitPhrase(add, "ctr", 47, horn1, 2);
    emitPhrase(add, "ctr", 51, horn1, -4);
    add("ctr", 55, 0, 15, 53, 56, false);
    add("ctr", 56, 0, 15, 48, 52, false);
  },
};

// DRAFT 3: "Soft Light" — D major, 86 BPM
const d3: DraftConfig = {
  id: "d3",
  slug: "soft_light",
  title: "Soft Light",
  key: "D major",
  bpm: 86,
  swing: 24,
  seed: 121903,
  sections: SECTIONS,
  chords: {
    Dmaj9:   { root: 38, vo: [49, 52, 54, 57] },
    Bm9:     { root: 47, vo: [49, 54, 57, 59] },
    Gmaj9:   { root: 43, vo: [50, 54, 57, 59] },
    Em9:     { root: 40, vo: [50, 54, 55, 59] },
    A13sus4: { root: 45, vo: [50, 54, 55, 57] },
    A13:     { root: 45, vo: [49, 54, 55, 59] },
    Fsm7:    { root: 42, vo: [49, 52, 54, 57] },
    B7b9:    { root: 47, vo: [48, 51, 54, 57] },
    Csm7b5:  { root: 37, vo: [49, 52, 55, 59] },
    Fs7b9:   { root: 42, vo: [49, 52, 55, 58] },
    E13:     { root: 40, vo: [50, 54, 56, 59] },
  },
  introProg: ["Dmaj9", "Bm9", "Gmaj9", "A13sus4"],
  aProg: ["Dmaj9", "Bm9", "Em9", "A13", "Fsm7", "B7b9", "Em9", "A13sus4"],
  bProg: [
    "Gmaj9", "Fsm7", "Em9", "Dmaj9", "Csm7b5", "Fs7b9", "Bm9", "E13",
    "Em9", "A13", "Fsm7", "B7b9", "Em9", "A13sus4", "Dmaj9", "A13sus4",
  ],
  outroProg: ["Gmaj9", "A13sus4", "Dmaj9", "Dmaj9"],
  tracks: [
    { key: "comp",  name: "Vibraphone",    channel: 0, program: 11, volume: 62,  pan: 44, color: "#4fc3f7", filterCents: centsForHz(1750) },
    { key: "pad",   name: "Warm Pad",      channel: 1, program: 89, volume: 30,  pan: 82, color: "#ffb74d", filterCents: centsForHz(1350) },
    { key: "bass",  name: "Upright Bass",  channel: 2, program: 32, volume: 124, pan: 64, color: "#81c784", filterCents: centsForHz(1200) },
    { key: "lead",  name: "Nylon Guitar",  channel: 3, program: 24, volume: 110, pan: 58, color: "#e57373", filterCents: centsForHz(2100) },
    { key: "drums", name: "Brush Kit",     channel: 9, program: 40, volume: 88,  pan: 64, color: "#ba68c8" },
    { key: "ctr",   name: "Baritone Sax",  channel: 4, program: 67, volume: 78,  pan: 74, color: "#fff176", filterCents: centsForHz(1550) },
  ],
  compStyleA: "vibes",
  compStyleB: "sync",
  bassStyleA: "two",
  bassStyleB: "walk",
  drumFlavor: "brush",
  reverb: { roomSize: 0.56, damping: 0.66, reverbLevel: 0.24, chorusLevel: 0.04 },
  buildLead(add) {
    const H_base: PhraseNote[] = [
      [0, 0, 2.5, 66, 84], [0, 3, 2, 69, 88], [0, 6, 4.5, 71, 98], [0, 11, 2, 69, 80], [0, 13.5, 2.2, 66, 74],
      [1, 0, 3, 64, 86], [1, 3.5, 2.5, 62, 74], [1, 6.5, 2.5, 59, 66], [1, 9.5, 5.5, 62, 62],
    ];
    const H_intro: PhraseNote[] = [
      [0, 2, 2.5, 66, 66], [0, 5, 2, 69, 70], [0, 8, 5, 71, 78], [0, 13.5, 2, 69, 62],
      [1, 0, 5, 66, 56],
    ];
    const H_ans: PhraseNote[] = [
      [0, 0, 2.5, 64, 82], [0, 3, 2, 66, 84], [0, 6, 4.5, 69, 92], [0, 11, 2, 66, 74], [0, 13.5, 2.2, 64, 70],
      [1, 0, 3, 62, 84], [1, 3.5, 2.5, 59, 70], [1, 6.5, 2.5, 57, 64], [1, 9.5, 5.5, 61, 60],
    ];
    const H_orn: PhraseNote[] = [
      [0, 0, 2.5, 66, 88], [0, 3, 2, 69, 90], [0, 6, 2, 71, 98], [0, 8, 1.5, 69, 78], [0, 9.5, 1.5, 71, 86], [0, 11.5, 2, 69, 78], [0, 14, 1.8, 66, 74],
      [1, 0, 3, 64, 88], [1, 3.5, 2, 66, 78], [1, 6, 2.5, 62, 70], [1, 9, 6, 62, 60],
    ];
    const B_1: PhraseNote[] = [
      [0, 0, 2.5, 67, 88], [0, 3, 2, 69, 90], [0, 6, 4.5, 71, 100], [0, 11, 2, 69, 82], [0, 13.5, 2, 67, 78],
      [1, 0, 3, 66, 90], [1, 3.5, 2.5, 64, 78], [1, 6.5, 3, 62, 72], [1, 10, 5, 66, 68],
    ];
    const B_2: PhraseNote[] = [
      [0, 0, 2.5, 69, 92], [0, 3, 2, 67, 80], [0, 6, 4.5, 66, 94], [0, 11, 2, 64, 74], [0, 13.5, 2, 62, 76],
      [1, 0, 3, 64, 86], [1, 3.5, 2, 66, 82], [1, 6, 3, 69, 94], [1, 9.5, 5.5, 66, 70],
    ];
    const H_fill: PhraseNote[] = [
      [0, 0, 2, 66, 88], [0, 2.5, 1.5, 67, 76], [0, 4.5, 1.5, 69, 86], [0, 6.5, 3.5, 71, 98], [0, 10.5, 1.5, 69, 82], [0, 12.5, 1.5, 67, 76], [0, 14.5, 1.5, 66, 74],
      [1, 0, 2.5, 64, 88], [1, 3, 2, 62, 76], [1, 5.5, 2, 59, 68], [1, 8, 2, 61, 64], [1, 10.5, 5, 62, 64],
    ];
    const H_shift: PhraseNote[] = [
      [0, 2, 2.5, 66, 90], [0, 5, 2, 69, 88], [0, 8, 4, 71, 100], [0, 12.5, 1.8, 69, 82], [0, 14.5, 1.5, 66, 76],
      [1, 2, 3, 64, 88], [1, 5.5, 2.5, 62, 76], [1, 8.5, 2.5, 59, 68], [1, 11.5, 4, 62, 62],
    ];
    const H_outro: PhraseNote[] = [
      [0, 0, 3, 66, 72], [0, 3.5, 2.5, 69, 70], [0, 6.5, 5, 71, 78], [0, 12, 3.5, 69, 62],
      [1, 0, 4, 64, 60], [1, 5, 9, 62, 52],
    ];

    emitPhrase(add, "lead", 2, H_intro);
    emitPhrase(add, "lead", 5, H_base);
    emitPhrase(add, "lead", 9, H_ans);
    emitPhrase(add, "lead", 13, H_orn);
    emitPhrase(add, "lead", 17, H_ans, -4);
    emitPhrase(add, "lead", 21, B_1);
    emitPhrase(add, "lead", 25, B_2);
    emitPhrase(add, "lead", 29, B_1, 3);
    emitPhrase(add, "lead", 33, H_ans, 2);
    emitPhrase(add, "lead", 37, H_fill);
    emitPhrase(add, "lead", 41, H_ans, 2);
    emitPhrase(add, "lead", 45, H_shift);
    emitPhrase(add, "lead", 49, H_orn, -6);
    emitPhrase(add, "lead", 53, H_outro);
  },
  buildCounter(add) {
    const bari1: PhraseNote[] = [
      [0, 2, 4, 47, 68], [0, 7, 3, 50, 74], [0, 11, 4.5, 52, 72],
      [1, 0, 5, 50, 66], [1, 6, 7, 45, 58],
    ];
    const bari2: PhraseNote[] = [
      [0, 0, 4, 49, 70], [0, 5, 4, 52, 74], [0, 10, 5, 54, 76],
      [1, 0, 4.5, 52, 68], [1, 5.5, 7, 47, 60],
    ];
    emitPhrase(add, "ctr", 23, bari1);
    emitPhrase(add, "ctr", 27, bari2);
    emitPhrase(add, "ctr", 31, bari1, 4);
    emitPhrase(add, "ctr", 35, bari2, -2);
    emitPhrase(add, "ctr", 39, bari1);
    emitPhrase(add, "ctr", 43, bari2, -2);
    emitPhrase(add, "ctr", 47, bari1, 2);
    emitPhrase(add, "ctr", 51, bari1, -4);
    add("ctr", 55, 0, 15, 45, 58, false);
    add("ctr", 56, 0, 15, 38, 54, false);
  },
};

const base = "/workspace/lofiluna/2026-12-19-drafts";
generateDraft(d1, join(base, "d1"));
generateDraft(d2, join(base, "d2"));
generateDraft(d3, join(base, "d3"));
