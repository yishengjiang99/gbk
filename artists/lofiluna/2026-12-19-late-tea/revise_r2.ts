import { writeFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const PPQ = 480;
const BAR = PPQ * 4;
const X = PPQ / 4;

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
  filterCents?: number;
};

type Section = { name: string; startBar: number; bars: number; energy: number };
type ChordDef = { root: number; vo: number[] };
type PhraseNote = [number, number, number, number, number];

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
    body.push(0x00, 0xff, 0x2f, 0x00);
    return [...strBytes("MTrk"), ...u32(body.length), ...body];
  };

  const microPerQuarter = Math.round(60_000_000 / bpm);
  const tempoTrack = mkTrackChunk([
    { tick: 0, bytes: [0xff, 0x51, 0x03, (microPerQuarter >>> 16) & 0xff, (microPerQuarter >>> 8) & 0xff, microPerQuarter & 0xff] },
    { tick: 0, bytes: [0xff, 0x58, 0x04, 4, 2, 24, 8] },
  ]);

  const chunks: number[] = [
    ...strBytes("MThd"), ...u32(6), ...u16(1), ...u16(1 + tracks.length), ...u16(PPQ), ...tempoTrack,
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

const SECTIONS: Section[] = [
  { name: "Intro", startBar: 1, bars: 4, energy: 0.35 },
  { name: "A", startBar: 5, bars: 16, energy: 0.6 },
  { name: "B", startBar: 21, bars: 16, energy: 0.8 },
  { name: "A2", startBar: 37, bars: 16, energy: 0.68 },
  { name: "Outro", startBar: 53, bars: 4, energy: 0.3 },
];

const CHORDS: Record<string, ChordDef> = {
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
};

const introProg = ["Gmaj9", "Em9", "Cmaj9", "D13sus4"];
const aProg = ["Gmaj9", "Em9", "Am9", "D13", "Bm7", "E7b9", "Am9", "D13sus4"];
const bProg = [
  "Cmaj9", "Bm7", "Am9", "Gmaj9", "Fsm7b5", "B7b9", "Em9", "A13",
  "Am9", "D13", "Bm7", "E7b9", "Am9", "D13sus4", "Gmaj9", "D13sus4",
];
const outroProg = ["Cmaj9", "D13sus4", "Gmaj9", "Gmaj9"];

const tracks: TrackSpec[] = [
  { key: "comp",  name: "Jazz Guitar",   channel: 0, program: 26, volume: 68,  pan: 44, color: "#4fc3f7", filterCents: centsForHz(2400) },
  { key: "pad",   name: "Warm Pad",      channel: 1, program: 89, volume: 32,  pan: 82, color: "#ffb74d", filterCents: centsForHz(1500) },
  { key: "bass",  name: "Fingered Bass", channel: 2, program: 33, volume: 114, pan: 64, color: "#81c784", filterCents: centsForHz(1350) },
  { key: "lead",  name: "Muted Trumpet", channel: 3, program: 59, volume: 112, pan: 58, color: "#e57373", filterCents: centsForHz(2600) },
  { key: "drums", name: "Lo-fi Rim Kit", channel: 9, program: 0,  volume: 86,  pan: 64, color: "#ba68c8" },
  { key: "ctr",   name: "Cello",         channel: 4, program: 42, volume: 82,  pan: 74, color: "#fff176", filterCents: centsForHz(1950) },
];

const BPM = 82;
const SWING = 26;
const rng = makeRng(121911);
const randInt = (lo: number, hi: number) => lo + Math.floor(rng() * (hi - lo + 1));

const lastBar = 56;
const secOf = (bar: number): Section => SECTIONS.find((s) => bar >= s.startBar && bar < s.startBar + s.bars) || SECTIONS[SECTIONS.length - 1];
const chordNameOf = (bar: number): string => {
  const s = secOf(bar);
  const rel = bar - s.startBar;
  if (s.name === "Intro") return introProg[rel % introProg.length];
  if (s.name === "Outro") return outroProg[rel % outroProg.length];
  if (s.name === "B") return bProg[rel % bProg.length];
  return aProg[rel % aProg.length];
};

const trackIds: Record<string, string> = {};
const trackByKey: Record<string, TrackSpec> = {};
for (const t of tracks) {
  trackIds[t.key] = "trk_r1_" + t.key;
  trackByKey[t.key] = t;
}

const notesByKey: Record<string, Note[]> = { comp: [], pad: [], bass: [], lead: [], drums: [], ctr: [] };
let noteSeq = 0;

const add = (k: TrackSpec["key"], bar: number, step16: number, dur16: number, pitch: number, vel: number, swing = true) => {
  let t = Math.round(step16 * X);
  if (swing && Math.round(step16) % 2 === 1) t += SWING;
  notesByKey[k].push({
    id: "n_r1_" + (++noteSeq),
    trackId: trackIds[k],
    channel: trackByKey[k].channel,
    tick: (bar - 1) * BAR + t,
    duration: Math.max(30, Math.round(dur16 * X)),
    pitch: Math.round(pitch),
    velocity: Math.max(1, Math.min(127, Math.round(vel))),
  });
};

const emitPhrase = (k: TrackSpec["key"], startBar: number, notes: PhraseNote[], velShift = 0) => {
  for (const [bOff, st, dur, p, v] of notes) add(k, startBar + bOff, st, dur, p, v + velShift, true);
};

// 1. PAD
for (let b = 1; b <= lastBar; b++) {
  const s = secOf(b);
  const ch = CHORDS[chordNameOf(b)];
  if (s.name === "A2" && b - s.startBar < 2) continue;
  const baseVel = s.name === "Intro" ? 54 : s.name === "B" ? 58 : s.name === "Outro" ? 48 : 46;
  for (const p of ch.vo.slice(0, 3)) add("pad", b, 0, b === lastBar ? 15.5 : 15.6, p, baseVel + randInt(-2, 2), false);
}

// 2. COMP (Jazz Guitar: warm strums in Intro/A/A2, fingerpicked arps in B)
const strum = (b: number, step16: number, pitches: number[], vel: number, gap16: number, dur16: number) => {
  pitches.forEach((p, i) => add("comp", b, step16 + i * gap16, Math.max(1, dur16 - i * gap16), p, vel - i * 2 + randInt(-2, 2), false));
};
for (let b = 1; b <= lastBar; b++) {
  const s = secOf(b);
  const rel = b - s.startBar;
  const vo = CHORDS[chordNameOf(b)].vo;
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
  if (s.name === "B") {
    const pat = [vo[0], vo[1], vo[2], vo[3], vo[1], vo[2], vo[3], vo[1]];
    pat.forEach((p, i) => add("comp", b, i * 2, 2.6, p, baseVel - 5 - (i % 2) * 6 + randInt(-2, 2), true));
  } else {
    strum(b, 0, vo, baseVel, 0.18, 6.5);
    strum(b, 6.5, vo.slice(1), baseVel - 10, 0.14, 3.5);
    if (rel % 2 === 1) strum(b, 11, vo.slice(1), baseVel - 14, 0.12, 3);
  }
}

// 3. BASS (enters on bar 5 with drums for wider section texture contrast: Intro 3 -> A 5 -> B/A2 6)
for (let b = 1; b <= lastBar; b++) {
  const s = secOf(b);
  const rel = b - s.startBar;
  if (s.name === "Intro") continue;
  const ch = CHORDS[chordNameOf(b)];
  const nxtCh = CHORDS[chordNameOf(Math.min(b + 1, lastBar))];
  let r = ch.root; while (r < 35) r += 12; while (r > 47) r -= 12;
  let nr = nxtCh.root; while (nr < 35) nr += 12; while (nr > 47) nr -= 12;
  const fifth = r + 7 <= 50 ? r + 7 : r - 5;
  const approach = Math.abs(nr - 1 - r) < 7 ? nr - 1 : nr + 1;

  if (s.name === "Outro") {
    if (b === lastBar) add("bass", b, 0, 15.5, r, 86, false);
    else { add("bass", b, 0, 7.5, r, 82, false); add("bass", b, 8, 6.5, fifth, 72, false); }
    continue;
  }
  if (s.name === "B") {
    const third = (ch.vo[1] % 12) + Math.floor(r / 12) * 12;
    const walk3 = third > 52 ? third - 12 : third < 36 ? third + 12 : third;
    add("bass", b, 0, 3.7, r, 94 + randInt(-3, 3), false);
    add("bass", b, 4, 3.7, walk3, 84 + randInt(-3, 3), false);
    add("bass", b, 8, 3.7, fifth, 86 + randInt(-3, 3), false);
    add("bass", b, 12, 3.7, approach, 82 + randInt(-3, 3), false);
  } else {
    add("bass", b, 0, 6.5, r, 98 + randInt(-3, 3), false);
    add("bass", b, 6.5, 3.0, r, 84 + randInt(-3, 3), true);
    add("bass", b, 10, 3.5, fifth, 86 + randInt(-3, 3), false);
    add("bass", b, 14, 1.8, approach, 80 + randInt(-3, 3), true);
  }
}

// 4. DRUMS
for (let b = 1; b <= lastBar; b++) {
  const s = secOf(b);
  const rel = b - s.startBar;
  if (s.name === "Intro") continue;
  if (s.name === "Outro") {
    if (b < lastBar) {
      add("drums", b, 0, 1.5, 36, 70, false);
      add("drums", b, 4, 0.8, 42, 34, false);
      add("drums", b, 8, 1.5, 36, 58, false);
      add("drums", b, 12, 0.8, 42, 32, false);
    } else {
      add("drums", b, 0, 2.0, 36, 66, false);
    }
    continue;
  }
  if (s.name === "A2" && rel < 2) {
    add("drums", b, 0, 1.5, 36, 72, false);
    for (let st = 0; st < 16; st += 2) add("drums", b, st, 0.6, 42, st % 4 === 0 ? 40 : 28, true);
    continue;
  }
  const isB = s.name === "B";
  const backbeat = isB ? 38 : 37;
  const bbVel = isB ? 66 : 62;
  add("drums", b, 0, 1.5, 36, 94 + randInt(-3, 3), false);
  add("drums", b, 7, 1.2, 36, 72 + randInt(-3, 3), true);
  add("drums", b, 10, 1.5, 36, 86 + randInt(-3, 3), false);
  if (rel % 2 === 1) add("drums", b, 15, 1.0, 36, 62 + randInt(-3, 3), true);
  add("drums", b, 4, 1.0, backbeat, bbVel + randInt(-4, 4), false);
  add("drums", b, 12, 1.0, backbeat, bbVel + 2 + randInt(-4, 4), false);
  if (isB || rel % 4 === 3) add("drums", b, 15, 0.7, 37, 36 + randInt(-3, 3), true);
  for (let st = 0; st < 16; st += 2) {
    add("drums", b, st, 0.5, 42, (st % 4 === 0 ? 40 : 26) + (isB ? 4 : 0) + randInt(-3, 3), true);
  }
}

// 5. LEAD (Muted Trumpet — revised with distinct varied returns at bars 17, 33, 41, 49)
const H_intro: PhraseNote[] = [
  [0, 2, 2.5, 71, 66], [0, 5, 2, 69, 60], [0, 8, 5, 67, 74], [0, 14, 2, 64, 56],
  [1, 0, 5, 62, 52],
];
const H_base: PhraseNote[] = [
  [0, 0, 2.5, 71, 88], [0, 3, 2, 69, 76], [0, 6, 4.5, 67, 96], [0, 11, 2, 64, 68], [0, 13.5, 2.2, 67, 80],
  [1, 0, 3, 69, 90], [1, 3.5, 2.5, 67, 74], [1, 6.5, 2.5, 64, 68], [1, 9.5, 5.5, 62, 58],
];
const H_ans1: PhraseNote[] = [
  [0, 0, 2.5, 69, 84], [0, 3, 2, 67, 72], [0, 6, 4.5, 66, 90], [0, 11, 2, 62, 66], [0, 13.5, 2.2, 64, 76],
  [1, 0, 3, 67, 88], [1, 3.5, 2.5, 64, 72], [1, 6.5, 2.5, 62, 66], [1, 9.5, 5.5, 59, 56],
];
const H_orn: PhraseNote[] = [
  [0, 0, 2.5, 71, 90], [0, 3, 2, 69, 78], [0, 6, 2, 67, 96], [0, 8, 1.5, 69, 74], [0, 9.5, 1.5, 67, 82], [0, 11.5, 2, 64, 70], [0, 14, 1.8, 67, 82],
  [1, 0, 3, 69, 92], [1, 3.5, 2, 71, 84], [1, 6, 2.5, 67, 74], [1, 9, 6, 62, 60],
];
// NEW bar 17: cadence tag leading into B (Cmaj9)
const H_tag: PhraseNote[] = [
  [0, 0, 2.5, 69, 82], [0, 3, 2, 67, 74], [0, 6, 4.5, 66, 86], [0, 11, 2, 62, 68], [0, 13.5, 2.2, 64, 74],
  [1, 0, 3, 67, 84], [1, 3.5, 2.5, 64, 72], [1, 6.5, 2.5, 62, 66], [1, 9.5, 5.5, 64, 58],
];
const B_1: PhraseNote[] = [
  [0, 0, 3, 67, 88], [0, 3.5, 2, 69, 80], [0, 6, 4.5, 71, 98], [0, 11, 2, 69, 76], [0, 13.5, 2, 67, 82],
  [1, 0, 3.5, 66, 90], [1, 4, 2, 67, 78], [1, 6.5, 3, 69, 86], [1, 10, 5, 64, 64],
];
const B_2: PhraseNote[] = [
  [0, 0, 2.5, 69, 92], [0, 3, 2, 67, 78], [0, 6, 4.5, 66, 94], [0, 11, 2, 64, 72], [0, 13.5, 2, 62, 76],
  [1, 0, 3, 64, 88], [1, 3.5, 2.5, 66, 80], [1, 6.5, 3, 67, 92], [1, 10, 5, 69, 72],
];
const B_peak: PhraseNote[] = [
  [0, 0, 2.5, 71, 96], [0, 3, 2, 69, 84], [0, 6, 4, 67, 100], [0, 10.5, 2, 69, 86], [0, 13, 2.5, 71, 94],
  [1, 0, 3, 69, 92], [1, 3.5, 2.5, 67, 80], [1, 6.5, 2.5, 64, 74], [1, 9.5, 5.5, 67, 68],
];
// NEW bar 33: warm resolution out of B back to A2
const H_b_out: PhraseNote[] = [
  [0, 0, 2.5, 71, 88], [0, 3, 2, 69, 78], [0, 6, 4.5, 67, 94], [0, 11, 2, 64, 72], [0, 13.5, 2.2, 67, 80],
  [1, 0, 3, 69, 86], [1, 3.5, 2.5, 67, 74], [1, 6.5, 2.5, 64, 68], [1, 9.5, 5.5, 59, 58],
];
const H_fill: PhraseNote[] = [
  [0, 0, 2, 71, 92], [0, 2.5, 1.5, 69, 76], [0, 4.5, 1.5, 67, 84], [0, 6.5, 3.5, 67, 96], [0, 10.5, 1.5, 66, 70], [0, 12, 1.5, 64, 68], [0, 14, 1.8, 67, 82],
  [1, 0, 2.5, 69, 90], [1, 3, 1.5, 67, 76], [1, 5, 2, 64, 70], [1, 7.5, 2, 62, 64], [1, 10, 5, 67, 64],
];
// NEW bar 41: ornamented answer in A2
const H_ans_orn: PhraseNote[] = [
  [0, 0, 2.5, 69, 86], [0, 3, 2, 67, 74], [0, 6, 2, 66, 92], [0, 8, 1.5, 67, 76], [0, 9.5, 1.5, 66, 80], [0, 11.5, 2, 62, 68], [0, 14, 1.8, 64, 76],
  [1, 0, 3, 67, 88], [1, 3.5, 2.5, 64, 74], [1, 6.5, 2.5, 62, 66], [1, 9.5, 5.5, 59, 58],
];
const H_shift: PhraseNote[] = [
  [0, 2, 2.5, 71, 94], [0, 5, 2, 69, 80], [0, 8, 4, 67, 98], [0, 12.5, 1.8, 64, 72], [0, 14.5, 1.5, 67, 84],
  [1, 2, 3, 69, 90], [1, 5.5, 2.5, 67, 76], [1, 8.5, 2.5, 64, 68], [1, 11.5, 4, 62, 60],
];
// NEW bar 49: gentle settling return before Outro
const H_final: PhraseNote[] = [
  [0, 0, 2.5, 71, 82], [0, 3, 2, 69, 72], [0, 6, 4.5, 67, 88], [0, 11, 2, 64, 68], [0, 13.5, 2.2, 67, 76],
  [1, 0, 3, 69, 82], [1, 3.5, 2.5, 67, 68], [1, 6.5, 2.5, 64, 62], [1, 9.5, 5.5, 62, 54],
];
const H_outro: PhraseNote[] = [
  [0, 0, 3, 71, 70], [0, 3.5, 2.5, 69, 62], [0, 6.5, 5, 67, 74], [0, 12, 3.5, 64, 56],
  [1, 0, 4, 62, 60], [1, 5, 9, 59, 50],
];

emitPhrase("lead", 2, H_intro);
emitPhrase("lead", 5, H_base);
emitPhrase("lead", 9, H_ans1);
emitPhrase("lead", 13, H_orn);
emitPhrase("lead", 17, H_tag);
emitPhrase("lead", 21, B_1);
emitPhrase("lead", 25, B_2);
emitPhrase("lead", 29, B_peak);
emitPhrase("lead", 33, H_b_out);
emitPhrase("lead", 37, H_fill);
emitPhrase("lead", 41, H_ans_orn);
emitPhrase("lead", 45, H_shift);
emitPhrase("lead", 49, H_final);
emitPhrase("lead", 53, H_outro);

// 6. COUNTER (Cello — enters in B and A2, answering in the gaps + warm Outro pedal)
const ansA: PhraseNote[] = [
  [0, 2, 3, 55, 66], [0, 6, 3, 57, 72], [0, 10, 5, 59, 68],
  [1, 0, 4, 57, 64], [1, 5, 7, 54, 56],
];
const ansB: PhraseNote[] = [
  [0, 0, 4, 52, 70], [0, 5, 3, 55, 74], [0, 9, 6, 57, 76],
  [1, 0, 4, 59, 78], [1, 5, 6, 55, 64],
];
emitPhrase("ctr", 23, ansB);
emitPhrase("ctr", 27, ansA, 4);
emitPhrase("ctr", 31, ansB, 4);
emitPhrase("ctr", 35, ansA);
emitPhrase("ctr", 39, ansA);
emitPhrase("ctr", 43, ansB, -2);
emitPhrase("ctr", 47, ansA, 2);
emitPhrase("ctr", 51, ansA, -4);
add("ctr", 55, 0, 15, 50, 56, false);
add("ctr", 56, 0, 15, 43, 52, false);

const allNotes: Note[] = [];
for (const k of ["comp", "pad", "bass", "lead", "drums", "ctr"] as const) {
  notesByKey[k].sort((a, b) => a.tick - b.tick);
  allNotes.push(...notesByKey[k]);
}
allNotes.sort((a, b) => a.tick - b.tick);

const soundTracks: Record<string, { gen: number; mode: string; value: number }[]> = {};
for (const t of tracks) {
  if (t.filterCents !== undefined) soundTracks[trackIds[t.key]] = [{ gen: 8, mode: "set", value: t.filterCents }];
}

const outDir = "/workspace/lofiluna/2026-12-19-drafts/r2";
mkdirSync(outDir, { recursive: true });
const project = {
  schemaVersion: 1,
  id: "proj_late_tea_r2",
  revision: 3,
  name: "Late Tea",
  ppq: PPQ,
  format: 1,
  tracks: tracks.map((t) => ({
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
  programs: tracks.map((t) => ({
    id: "pg_r1_" + t.key,
    trackId: trackIds[t.key],
    channel: t.channel,
    tick: 0,
    program: t.program,
    bankMsb: 0,
    bankLsb: 0,
  })),
  tempos: [{ tick: 0, microPerQuarter: Math.round(60_000_000 / BPM) }],
  timeSigs: [{ tick: 0, numerator: 4, denominator: 4 }],
  raw: [],
  endTick: lastBar * BAR,
  selection: { noteIds: [] },
  loop: { enabled: false, startTick: 0, endTick: lastBar * BAR },
  meta: {
    owner: "agent",
    createdAt: Date.now(),
    key: "G major",
    descriptors: { form: "intro-A-B-A2-outro", style: "lofiluna-chillhop" },
    sections: SECTIONS,
  },
  sound: {
    tracks: soundTracks,
    effects: {
      enabled: true,
      roomSize: 0.58,
      damping: 0.68,
      reverbLevel: 0.24,
      chorusLevel: 0.04,
      chorusDepthMs: 1,
      chorusRateHz: 0.25,
      chorusDelayMs: 10,
    },
  },
};

writeFileSync(join(outDir, "project.json"), JSON.stringify(project, null, 2));
writeMidi(
  join(outDir, "late_tea.mid"),
  BPM,
  tracks.map((t) => ({ name: t.name, channel: t.channel, program: t.program, volume: t.volume, pan: t.pan, notes: notesByKey[t.key] }))
);

const leadNotes = notesByKey.lead;
const meanV = leadNotes.reduce((s, n) => s + n.velocity, 0) / leadNotes.length;
const sdV = Math.sqrt(leadNotes.reduce((s, n) => s + (n.velocity - meanV) ** 2, 0) / leadNotes.length);
console.log("[r2] Late Tea revised: " + allNotes.length + " notes, leadSD=" + sdV.toFixed(1));
