#!/usr/bin/env node
import { mkdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const PPQ = 480;
const BEATS_PER_BAR = 5;
const TICKS_PER_BAR = PPQ * BEATS_PER_BAR; // 2400
const SLUG = "capriccio-of-the-windmill-sails";
const OUT_DIR = "/workspace/maestro-wip/" + SLUG + "/drafts/r1";

// Standard Type-1 MIDI encoder
function writeVarLen(val) {
  let v = val >>> 0;
  const bytes = [v & 0x7f];
  while ((v >>= 7) > 0) bytes.unshift((v & 0x7f) | 0x80);
  return bytes;
}
function u16(n) { return [(n >> 8) & 0xff, n & 0xff]; }
function u32(n) { return [(n >>> 24) & 0xff, (n >>> 16) & 0xff, (n >>> 8) & 0xff, n & 0xff]; }
function strBytes(s) { return Array.from(Buffer.from(s, "ascii")); }

function encodeTrackEvents(evs) {
  const body = [];
  let lastTick = 0;
  for (const e of evs) {
    const dt = Math.max(0, e.tick - lastTick);
    lastTick = e.tick;
    body.push(...writeVarLen(dt), ...e.data);
  }
  body.push(0x00, 0xff, 0x2f, 0x00);
  return [...strBytes("MTrk"), ...u32(body.length), ...body];
}

function buildMidiBuffer(project) {
  const tracksOut = [];
  const metaEvents = [];
  metaEvents.push({ tick: 0, data: [0xff, 0x03, ...writeVarLen(project.name.length), ...strBytes(project.name)] });
  for (const ts of project.timeSigs) {
    const denomPow = Math.round(Math.log2(ts.denominator));
    metaEvents.push({ tick: ts.tick, data: [0xff, 0x58, 0x04, ts.numerator, denomPow, 24, 8] });
  }
  for (const tp of project.tempos) {
    const mpq = tp.microPerQuarter;
    metaEvents.push({ tick: tp.tick, data: [0xff, 0x51, 0x03, (mpq >> 16) & 0xff, (mpq >> 8) & 0xff, mpq & 0xff] });
  }
  metaEvents.sort((a, b) => a.tick - b.tick);
  tracksOut.push(encodeTrackEvents(metaEvents));

  for (const trk of project.tracks) {
    const evs = [];
    const ch = trk.channel & 0x0f;
    evs.push({ tick: 0, order: 0, data: [0xff, 0x03, ...writeVarLen(trk.name.length), ...strBytes(trk.name)] });
    for (const pg of project.programs.filter(p => p.trackId === trk.id)) {
      evs.push({ tick: pg.tick, order: 1, data: [0xc0 | ch, pg.program & 0x7f] });
    }
    for (const cc of project.ccs.filter(c => c.trackId === trk.id)) {
      evs.push({ tick: cc.tick, order: 2, data: [0xb0 | ch, cc.controller & 0x7f, cc.value & 0x7f] });
    }
    for (const n of project.notes.filter(x => x.trackId === trk.id)) {
      const p = Math.max(0, Math.min(127, Math.round(n.pitch)));
      const v = Math.max(1, Math.min(127, Math.round(n.velocity)));
      const t0 = Math.max(0, Math.round(n.tick));
      const t1 = Math.max(t0 + 1, Math.round(n.tick + n.duration));
      evs.push({ tick: t0, order: 4, data: [0x90 | ch, p, v] });
      evs.push({ tick: t1, order: 3, data: [0x80 | ch, p, 0] });
    }
    evs.sort((a, b) => (a.tick - b.tick) || (a.order - b.order));
    tracksOut.push(encodeTrackEvents(evs));
  }

  const header = [
    ...strBytes("MThd"),
    ...u32(6),
    ...u16(1),
    ...u16(tracksOut.length),
    ...u16(project.ppq),
  ];
  return Buffer.from([...header, ...tracksOut.flat()]);
}

function makeTracks(prefix, mixOverrides = {}, leadTrackName = "Horns") {
  const defs = [
    { key: "bassoons",     name: "Bassoons",     ch: 0,  prog: 70, vol: 98,  pan: 68, role: "harmony", color: "#8d6e63" },
    { key: "clarinets",    name: "Clarinets",    ch: 1,  prog: 71, vol: 86,  pan: 48, role: "harmony", color: "#7986cb" },
    { key: "englishHorn",  name: "English Horn", ch: 2,  prog: 69, vol: 90,  pan: 56, role: "harmony", color: "#a1887f" },
    { key: "horns",        name: "Horns",        ch: 3,  prog: 60, vol: 112, pan: 42, role: "harmony", color: "#ffb74d" },
    { key: "trombones",    name: "Trombones",    ch: 4,  prog: 57, vol: 104, pan: 86, role: "harmony", color: "#e57373" },
    { key: "tuba",         name: "Tuba",         ch: 5,  prog: 58, vol: 116, pan: 94, role: "bass",    color: "#b71c1c" },
    { key: "timpani",      name: "Timpani",      ch: 6,  prog: 47, vol: 108, pan: 64, role: "drums",   color: "#90a4ae" },
    { key: "harp",         name: "Harp",         ch: 7,  prog: 46, vol: 82,  pan: 34, role: "harmony", color: "#4db6ac" },
    { key: "pizzicato",    name: "Pizzicato",    ch: 8,  prog: 45, vol: 90,  pan: 74, role: "harmony", color: "#aed581" },
    { key: "violas",       name: "Violas",       ch: 10, prog: 41, vol: 96,  pan: 54, role: "harmony", color: "#ba68c8" },
    { key: "slowStrings",  name: "Slow Strings", ch: 11, prog: 49, vol: 90,  pan: 62, role: "harmony", color: "#64b5f6" },
    { key: "cellos",       name: "Cellos",       ch: 12, prog: 42, vol: 106, pan: 78, role: "harmony", color: "#ff8a65" },
    { key: "contrabasses", name: "Contrabasses", ch: 13, prog: 43, vol: 124, pan: 84, role: "bass",    color: "#5d4037" },
  ];

  const tracks = [];
  const programs = [];
  const ccs = [];
  const byKey = {};
  let ccIdx = 0;

  defs.forEach((d, i) => {
    const id = `trk_${prefix}_${i}`;
    const ov = mixOverrides[d.key] || {};
    const vol = ov.vol ?? d.vol;
    const pan = ov.pan ?? d.pan;
    const role = (d.name === leadTrackName) ? "lead" : d.role;
    const trk = {
      id,
      name: d.name,
      channel: d.ch,
      color: d.color,
      visible: true,
      mix: { volume: vol, pan, expression: 127, mute: false, solo: false },
      role,
    };
    tracks.push(trk);
    byKey[d.key] = trk;
    programs.push({ id: `pg_${i}`, trackId: id, channel: d.ch, tick: 0, program: d.prog, bankMsb: 0, bankLsb: 0 });
    ccs.push({ id: `cc_${ccIdx++}`, trackId: id, channel: d.ch, controller: 7, tick: 0, value: vol });
    ccs.push({ id: `cc_${ccIdx++}`, trackId: id, channel: d.ch, controller: 10, tick: 0, value: pan });
    ccs.push({ id: `cc_${ccIdx++}`, trackId: id, channel: d.ch, controller: 11, tick: 0, value: 114 });
    ccs.push({ id: `cc_${ccIdx++}`, trackId: id, channel: d.ch, controller: 91, tick: 0, value: d.role === "bass" ? 28 : 44 });
  });

  function addCC(trackKey, bar1, beat, controller, value) {
    const trk = byKey[trackKey];
    const tick = Math.max(0, Math.round(((bar1 - 1) * BEATS_PER_BAR + beat) * PPQ));
    const v = Math.max(1, Math.min(127, Math.round(value)));
    ccs.push({ id: `cc_${ccIdx++}`, trackId: trk.id, channel: trk.channel, controller, tick, value: v });
  }

  function addExpressionRamp(trackKey, startBar, startBeat, endBar, endBeat, vStart, vEnd, steps = 8) {
    const t0 = ((startBar - 1) * BEATS_PER_BAR + startBeat);
    const t1 = ((endBar - 1) * BEATS_PER_BAR + endBeat);
    for (let i = 0; i <= steps; i++) {
      const frac = i / steps;
      const bt = t0 + (t1 - t0) * frac;
      const b1 = Math.floor(bt / BEATS_PER_BAR) + 1;
      const bIn = bt % BEATS_PER_BAR;
      addCC(trackKey, b1, bIn, 11, vStart + (vEnd - vStart) * frac);
    }
  }

  return { tracks, programs, ccs, byKey, addCC, addExpressionRamp };
}

function createScore(byKey) {
  const notes = [];
  let nid = 0;
  function add(trackKey, bar1, beat, durBeats, pitch, vel) {
    const trk = byKey[trackKey];
    const tick = Math.round(((bar1 - 1) * BEATS_PER_BAR + beat) * PPQ);
    const duration = Math.max(60, Math.round(durBeats * PPQ));
    // Clamp strictly below C5 (72) to uphold Yisheng's low-register rule
    let p = Math.round(pitch);
    while (p >= 71) p -= 12;
    const v = Math.max(26, Math.min(124, Math.round(vel)));
    notes.push({ id: `n_${nid++}`, trackId: trk.id, channel: trk.channel, tick, duration, pitch: p, velocity: v });
  }
  function addChord(trackKey, bar1, beat, durBeats, pitches, vel) {
    for (const p of pitches) add(trackKey, bar1, beat, durBeats, p, vel);
  }
  function addLine(trackKey, startBar1, events, transpose = 0, velScale = 1, velBias = 0) {
    for (const [bOff, beat, dur, pitch, vel] of events) {
      add(trackKey, startBar1 + bOff, beat, dur, pitch + transpose, vel * velScale + velBias);
    }
  }
  return { notes, add, addChord, addLine };
}

// =========================================================================
// HOOK & VARIATIONS (Every return is genuinely varied — zero exact repeats)
// =========================================================================
const HOOK_BASE = [
  [0, 0.0, 0.88, 53, 94],
  [0, 1.0, 0.44, 56, 78],
  [0, 1.5, 0.44, 58, 84],
  [0, 2.0, 0.90, 60, 96],
  [0, 3.0, 0.92, 61, 108],
  [0, 4.0, 0.88, 60, 88],
  [1, 0.0, 0.88, 58, 92],
  [1, 1.0, 0.44, 56, 78],
  [1, 1.5, 0.44, 55, 74],
  [1, 2.0, 0.90, 53, 86],
  [1, 3.0, 0.85, 55, 92],
  [1, 4.0, 0.85, 48, 72],
];

const HOOK_ORN = [
  [0, 0.0, 0.85, 53, 96],
  [0, 1.0, 0.24, 56, 80],
  [0, 1.25, 0.24, 58, 84],
  [0, 1.5, 0.24, 56, 76],
  [0, 1.75, 0.24, 58, 86],
  [0, 2.0, 0.88, 60, 100],
  [0, 3.0, 0.46, 61, 112],
  [0, 3.5, 0.46, 63, 104],
  [0, 4.0, 0.88, 60, 90],
  [1, 0.0, 0.88, 58, 96],
  [1, 1.0, 0.44, 56, 80],
  [1, 1.5, 0.44, 55, 74],
  [1, 2.0, 0.88, 53, 90],
  [1, 3.0, 0.44, 55, 94],
  [1, 3.5, 0.44, 56, 86],
  [1, 4.0, 0.88, 53, 76],
];

// New for Iter 2: Bar 13-14 intensified drive into A2 (chromatic E3 -> F3 push)
const HOOK_ORN_DRIVE = [
  [0, 0.0, 0.46, 53, 100],
  [0, 0.5, 0.44, 56, 88],
  [0, 1.0, 0.44, 58, 92],
  [0, 1.5, 0.44, 60, 98],
  [0, 2.0, 0.88, 61, 106],
  [0, 3.0, 0.46, 63, 114], // Eb4 gust peak
  [0, 3.5, 0.46, 61, 104],
  [0, 4.0, 0.88, 60, 94],
  [1, 0.0, 0.88, 58, 98],
  [1, 1.0, 0.44, 56, 86],
  [1, 1.5, 0.44, 55, 82],
  [1, 2.0, 0.88, 53, 92],
  [1, 3.0, 0.46, 52, 96], // E3 natural leading tone!
  [1, 3.5, 0.46, 55, 102],
  [1, 4.0, 0.88, 52, 98], // sharp V7 pull into bar 15 Fm
];

const HOOK_FILL = [
  [0, 0.0, 0.46, 53, 98],
  [0, 0.5, 0.46, 55, 82],
  [0, 1.0, 0.46, 56, 86],
  [0, 1.5, 0.46, 58, 90],
  [0, 2.0, 0.46, 60, 102],
  [0, 2.5, 0.46, 58, 86],
  [0, 3.0, 0.90, 61, 114],
  [0, 4.0, 0.46, 60, 94],
  [0, 4.5, 0.46, 58, 86],
  [1, 0.0, 0.86, 58, 98],
  [1, 1.0, 0.46, 56, 84],
  [1, 1.5, 0.46, 55, 78],
  [1, 2.0, 0.46, 53, 90],
  [1, 2.5, 0.46, 55, 82],
  [1, 3.0, 0.88, 56, 98],
  [1, 4.0, 0.86, 55, 78],
];

const HOOK_SHIFT = [
  [0, 0.5, 0.46, 53, 88],
  [0, 1.0, 0.46, 56, 92],
  [0, 1.5, 0.46, 58, 96],
  [0, 2.0, 0.46, 60, 104],
  [0, 2.5, 1.35, 61, 116],
  [0, 4.0, 0.88, 60, 92],
  [1, 0.5, 0.46, 58, 94],
  [1, 1.0, 0.46, 56, 84],
  [1, 1.5, 0.46, 55, 78],
  [1, 2.0, 0.90, 53, 92],
  [1, 3.0, 0.88, 55, 100],
  [1, 4.0, 0.86, 53, 80],
];

const HOOK_CADENCE = [
  [0, 0.0, 0.88, 53, 96],
  [0, 1.0, 0.44, 56, 84],
  [0, 1.5, 0.44, 58, 88],
  [0, 2.0, 0.88, 60, 100],
  [0, 3.0, 0.92, 61, 110],
  [0, 4.0, 0.88, 60, 92],
  [1, 0.0, 0.88, 61, 102],
  [1, 1.0, 0.44, 60, 88],
  [1, 1.5, 0.44, 58, 82],
  [1, 2.0, 0.90, 56, 88],
  [1, 3.0, 1.75, 55, 96],
];

// New for Iter 2: A2 opening variation (broad dotted stride)
const HOOK_A2_STRIDE = [
  [0, 0.0, 1.35, 53, 104],
  [0, 1.5, 0.44, 56, 88],
  [0, 2.0, 0.46, 58, 94],
  [0, 2.5, 0.46, 60, 102],
  [0, 3.0, 0.92, 61, 114],
  [0, 4.0, 0.46, 63, 104],
  [0, 4.5, 0.44, 60, 94],
  [1, 0.0, 0.88, 58, 100],
  [1, 1.0, 0.44, 56, 86],
  [1, 1.5, 0.44, 55, 82],
  [1, 2.0, 0.90, 53, 94],
  [1, 3.0, 0.88, 56, 98],
  [1, 4.0, 0.86, 55, 86],
];

// Pastoral B section in Ab major — 4 distinct lyrical phrases + transition
const HOOK_AB_LYRIC = [
  [0, 0.0, 0.96, 56, 72],
  [0, 1.0, 0.48, 60, 66],
  [0, 1.5, 0.48, 61, 70],
  [0, 2.0, 0.96, 63, 80],
  [0, 3.0, 1.40, 65, 86],
  [0, 4.5, 0.48, 63, 74],
  [1, 0.0, 0.96, 61, 78],
  [1, 1.0, 0.48, 60, 70],
  [1, 1.5, 0.48, 58, 66],
  [1, 2.0, 0.96, 56, 72],
  [1, 3.0, 1.75, 58, 64],
];

const HOOK_AB_ORN = [
  [0, 0.0, 0.94, 56, 74],
  [0, 1.0, 0.46, 60, 70],
  [0, 1.5, 0.46, 61, 74],
  [0, 2.0, 0.46, 63, 82],
  [0, 2.5, 0.46, 65, 86],
  [0, 3.0, 0.94, 68, 90],
  [0, 4.0, 0.94, 65, 78],
  [1, 0.0, 0.94, 63, 82],
  [1, 1.0, 0.46, 61, 72],
  [1, 1.5, 0.46, 60, 68],
  [1, 2.0, 0.96, 58, 74],
  [1, 3.0, 1.75, 56, 66],
];

// New for Iter 2: Bar 29-30 blooming Ab phrase
const HOOK_AB_BLOOM = [
  [0, 0.0, 1.42, 60, 78],  // C4 warm sigh
  [0, 1.5, 0.48, 61, 74],  // Db4
  [0, 2.0, 0.96, 63, 84],  // Eb4
  [0, 3.0, 0.96, 65, 90],  // F4
  [0, 4.0, 0.94, 63, 78],  // Eb4
  [1, 0.0, 0.96, 61, 82],  // Db4
  [1, 1.0, 0.48, 63, 76],  // Eb4
  [1, 1.5, 0.48, 61, 72],  // Db4
  [1, 2.0, 0.96, 60, 78],  // C4
  [1, 3.0, 1.75, 58, 70],  // Bb3 -> Eb
];

// New for Iter 2: Bar 31-32 gentle descending answer
const HOOK_AB_SIGH = [
  [0, 0.0, 0.96, 65, 82],  // F4
  [0, 1.0, 0.48, 63, 76],  // Eb4
  [0, 1.5, 0.48, 61, 74],  // Db4
  [0, 2.0, 0.96, 60, 78],  // C4
  [0, 3.0, 1.40, 61, 84],  // Db4 tender suspension
  [0, 4.5, 0.46, 60, 72],  // C4
  [1, 0.0, 0.96, 58, 76],  // Bb3
  [1, 1.0, 0.94, 56, 70],  // Ab3
  [1, 2.0, 0.96, 58, 74],  // Bb3
  [1, 3.0, 1.75, 55, 68],  // G3 leading toward Fm/C7
];

// Stealthy C episode (Db Lydian / C minor) — 4 distinct gust phrases
const HOOK_C_GUST = [
  [0, 0.0, 0.86, 49, 78],
  [0, 1.0, 0.86, 53, 84],
  [0, 2.0, 0.45, 55, 88],  // G3 Lydian #4
  [0, 2.5, 0.45, 56, 92],
  [0, 3.0, 0.88, 58, 96],
  [0, 4.0, 0.86, 56, 82],
  [1, 0.0, 0.86, 55, 88],
  [1, 1.0, 0.45, 53, 78],
  [1, 1.5, 0.45, 51, 74],
  [1, 2.0, 0.88, 50, 82],
  [1, 3.0, 0.86, 51, 86],
  [1, 4.0, 0.86, 48, 74],
];

// New for Iter 2: Bar 37-38 chromatic counter-gust (Db Lydian -> G7)
const HOOK_C_COUNTERGUST = [
  [0, 0.0, 0.45, 49, 82],
  [0, 0.5, 0.45, 53, 86],
  [0, 1.0, 0.45, 55, 90],
  [0, 1.5, 0.45, 54, 84],  // Gb3 chromatic slip
  [0, 2.0, 0.86, 53, 92],  // F3
  [0, 3.0, 0.88, 56, 98],  // Ab3
  [0, 4.0, 0.86, 55, 88],  // G3
  [1, 0.0, 0.86, 55, 94],  // G3 over G7
  [1, 1.0, 0.45, 53, 84],  // F3
  [1, 1.5, 0.45, 52, 82],  // E3 chromatic
  [1, 2.0, 0.88, 50, 88],  // D3
  [1, 3.0, 0.86, 47, 92],  // B2 leading tone to C minor!
  [1, 4.0, 0.86, 50, 84],  // D3
];

const HOOK_C_SURGE = [
  [0, 0.0, 0.46, 48, 86],
  [0, 0.5, 0.46, 50, 82],
  [0, 1.0, 0.46, 51, 88],
  [0, 1.5, 0.46, 53, 92],
  [0, 2.0, 0.88, 55, 98],
  [0, 3.0, 0.88, 56, 104],
  [0, 4.0, 0.88, 55, 92],
  [1, 0.0, 0.88, 53, 98],
  [1, 1.0, 0.46, 51, 88],
  [1, 1.5, 0.46, 53, 92],
  [1, 2.0, 0.88, 56, 102],
  [1, 3.0, 0.88, 58, 106],
  [1, 4.0, 0.88, 56, 96],
];

// New for Iter 2: Bar 41-42 stormy dominant squall into A3 tutti
const HOOK_C_SQUALL = [
  [0, 0.0, 0.86, 53, 98],  // F3 over Db
  [0, 1.0, 0.46, 55, 94],  // G3
  [0, 1.5, 0.46, 56, 98],  // Ab3
  [0, 2.0, 0.88, 58, 104], // Bb3
  [0, 3.0, 0.90, 61, 112], // Db4 crest
  [0, 4.0, 0.86, 60, 102], // C4
  [1, 0.0, 0.46, 58, 104], // Bb3 over C7
  [1, 0.5, 0.46, 56, 98],  // Ab3
  [1, 1.0, 0.46, 55, 102], // G3
  [1, 1.5, 0.46, 58, 106], // Bb3
  [1, 2.0, 0.88, 60, 110], // C4
  [1, 3.0, 0.88, 58, 112], // Bb3
  [1, 4.0, 0.86, 55, 108], // G3 -> Fm tutti!
];

const HOOK_FINAL = [
  [0, 0.0, 0.86, 53, 112],
  [0, 1.0, 0.46, 56, 98],
  [0, 1.5, 0.46, 58, 104],
  [0, 2.0, 0.46, 60, 112],
  [0, 2.5, 0.46, 61, 114],
  [0, 3.0, 0.90, 65, 120],
  [0, 4.0, 0.88, 63, 106],
  [1, 0.0, 0.88, 61, 112],
  [1, 1.0, 0.46, 60, 100],
  [1, 1.5, 0.46, 58, 96],
  [1, 2.0, 0.88, 56, 106],
  [1, 3.0, 0.88, 55, 112],
  [1, 4.0, 0.88, 53, 104],
];

// New for Iter 2: Bar 49-50 driving tutti into luftpause before F-major Coda!
// Note beat 4.0 duration shortened to 0.46 so beat 4.5..5.0 is a crisp eighth-note breath!
const HOOK_A3_PRECODA = [
  [0, 0.0, 0.46, 53, 112],
  [0, 0.5, 0.46, 56, 102],
  [0, 1.0, 0.46, 58, 106],
  [0, 1.5, 0.46, 60, 112],
  [0, 2.0, 0.88, 61, 116],
  [0, 3.0, 0.90, 63, 120], // Eb4
  [0, 4.0, 0.88, 61, 108], // Db4
  [1, 0.0, 0.88, 60, 114], // C4 over C7
  [1, 1.0, 0.46, 58, 104],
  [1, 1.5, 0.46, 56, 100],
  [1, 2.0, 0.88, 55, 112], // G3
  [1, 3.0, 0.88, 58, 116], // Bb3
  [1, 4.0, 0.44, 60, 118], // C4 clipped at 4.44 -> dramatic eighth-note luftpause!
];

// Bright F major Coda hooks (two distinct statements)
const HOOK_MAJOR = [
  [0, 0.0, 0.88, 53, 108],
  [0, 1.0, 0.45, 57, 94],
  [0, 1.5, 0.45, 58, 98],
  [0, 2.0, 0.88, 60, 108],
  [0, 3.0, 0.92, 62, 116],
  [0, 4.0, 0.88, 60, 102],
  [1, 0.0, 0.88, 58, 104],
  [1, 1.0, 0.45, 57, 92],
  [1, 1.5, 0.45, 55, 88],
  [1, 2.0, 0.88, 53, 102],
  [1, 3.0, 0.88, 57, 108],
  [1, 4.0, 0.88, 53, 98],
];

// New for Iter 2: Bar 53-54 triumphant soaring F-major variation
const HOOK_MAJOR_TRIUMPH = [
  [0, 0.0, 0.88, 53, 112], // F3
  [0, 1.0, 0.45, 57, 100], // A3
  [0, 1.5, 0.45, 60, 106], // C4
  [0, 2.0, 0.88, 62, 114], // D4
  [0, 3.0, 0.94, 65, 122], // F4 radiant triumph crest!
  [0, 4.0, 0.88, 64, 110], // E4
  [1, 0.0, 0.88, 62, 112], // D4
  [1, 1.0, 0.45, 60, 102], // C4
  [1, 1.5, 0.45, 58, 98],  // Bb3
  [1, 2.0, 0.88, 57, 108], // A3
  [1, 3.0, 0.88, 55, 110], // G3
  [1, 4.0, 0.88, 57, 106], // A3 -> broad cadence
];

// =========================================================================
// CONTINUOUS 4-BAR ARCHING COUNTERMELODIES (Contrary motion to horn/cello)
// =========================================================================
// A2 Bars 15-18 (4 bars): descends smoothly as hook rises, then arcs up on C7
const COUNTER_A2_ARCH1 = [
  // Bar 15 (Fm): contrary descent C4 -> Bb3 -> Ab3 -> G3
  [0, 0.0, 1.40, 60, 84],
  [0, 1.5, 0.46, 58, 78],
  [0, 2.0, 0.92, 56, 86],
  [0, 3.0, 0.92, 55, 92],
  [0, 4.0, 0.88, 56, 82],
  // Bar 16 (Eb): warm stepwise arch G3 -> Bb3 -> Ab3 -> G3
  [1, 0.0, 0.92, 55, 86],
  [1, 1.0, 0.92, 58, 88],
  [1, 2.0, 0.92, 56, 82],
  [1, 3.0, 1.75, 55, 86],
  // Bar 17 (Db): climbs to F4 while lead dips
  [2, 0.0, 0.92, 56, 88],
  [2, 1.0, 0.46, 58, 84],
  [2, 1.5, 0.46, 60, 88],
  [2, 2.0, 0.92, 61, 94],
  [2, 3.0, 0.92, 65, 98],
  [2, 4.0, 0.88, 63, 88],
  // Bar 18 (C7): resolves gracefully through E3/G3
  [3, 0.0, 0.92, 61, 92],
  [3, 1.0, 0.92, 60, 88],
  [3, 2.0, 0.92, 58, 84],
  [3, 3.0, 0.92, 55, 90],
  [3, 4.0, 0.88, 52, 82],
];

// A2 Bars 19-22 (4 bars): soaring inner voice through Fm -> Bbm -> Eb -> Ab
const COUNTER_A2_ARCH2 = [
  // Bar 19 (Fm)
  [0, 0.0, 0.92, 53, 86],
  [0, 1.0, 0.92, 56, 88],
  [0, 2.0, 0.92, 60, 94],
  [0, 3.0, 0.92, 58, 96],
  [0, 4.0, 0.88, 56, 86],
  // Bar 20 (Bbm)
  [1, 0.0, 1.40, 58, 92],
  [1, 1.5, 0.46, 60, 86],
  [1, 2.0, 0.92, 61, 94],
  [1, 3.0, 0.92, 60, 96],
  [1, 4.0, 0.88, 58, 88],
  // Bar 21 (Eb)
  [2, 0.0, 0.92, 58, 92],
  [2, 1.0, 0.46, 60, 88],
  [2, 1.5, 0.46, 61, 92],
  [2, 2.0, 0.92, 63, 98],
  [2, 3.0, 0.92, 61, 96],
  [2, 4.0, 0.88, 58, 88],
  // Bar 22 (Ab)
  [3, 0.0, 0.92, 60, 96],
  [3, 1.0, 0.92, 63, 94],
  [3, 2.0, 0.92, 61, 90],
  [3, 3.0, 1.75, 60, 92],
];

// A3 Bars 47-48 (2 bars): heroic contrary apex under HOOK_FINAL
const COUNTER_A3_APEX = [
  [0, 0.0, 0.90, 60, 102],
  [0, 1.0, 0.90, 58, 96],
  [0, 2.0, 0.90, 56, 100],
  [0, 3.0, 0.90, 53, 106], // dips to F3 as lead peaks on F4 -> wide contrary motion!
  [0, 4.0, 0.88, 56, 98],
  [1, 0.0, 0.90, 58, 104],
  [1, 1.0, 0.45, 60, 98],
  [1, 1.5, 0.45, 61, 102],
  [1, 2.0, 0.90, 63, 108], // rises to Eb4 as lead descends!
  [1, 3.0, 0.90, 61, 106],
  [1, 4.0, 0.88, 60, 100],
];

// Chord roots & low voicings per bar (in MIDI, bass < 48)
const CHORDS = {
  Fm:  { bass: 29, bassHi: 41, fifth: 36, pad: [41, 44, 48], pizz: [41, 44, 48], harp: [29, 36, 41, 44, 48, 53] },
  Db:  { bass: 25, bassHi: 37, fifth: 32, pad: [37, 41, 44], pizz: [37, 41, 44], harp: [25, 32, 37, 41, 44, 49] },
  Bbm: { bass: 34, bassHi: 46, fifth: 29, pad: [41, 46, 49], pizz: [41, 46, 49], harp: [34, 41, 46, 49, 53, 58] },
  C7:  { bass: 24, bassHi: 36, fifth: 31, pad: [36, 40, 43], pizz: [36, 40, 46], harp: [24, 31, 36, 40, 43, 46] },
  Eb:  { bass: 27, bassHi: 39, fifth: 34, pad: [39, 43, 46], pizz: [39, 43, 46], harp: [27, 34, 39, 43, 46, 51] },
  Ab:  { bass: 32, bassHi: 44, fifth: 27, pad: [39, 44, 48], pizz: [39, 44, 48], harp: [32, 39, 44, 48, 51, 56] },
  Cm:  { bass: 24, bassHi: 36, fifth: 31, pad: [36, 39, 43], pizz: [36, 39, 43], harp: [24, 31, 36, 39, 43, 48] },
  G7:  { bass: 31, bassHi: 43, fifth: 26, pad: [38, 43, 47], pizz: [38, 43, 47], harp: [31, 38, 43, 47, 50, 53] },
  Fmaj:{ bass: 29, bassHi: 41, fifth: 36, pad: [41, 45, 48], pizz: [41, 45, 48], harp: [29, 36, 41, 45, 48, 53] },
  Bb:  { bass: 34, bassHi: 46, fifth: 29, pad: [41, 46, 50], pizz: [41, 46, 50], harp: [34, 41, 46, 50, 53, 58] },
};

function addBassPulse(score, bar, chordName, style = "drive", intensity = 1.0, clipEnd = false) {
  const ch = CHORDS[chordName];
  if (style === "drive") {
    score.add("contrabasses", bar, 0.0, 1.35, ch.bass, 96 * intensity);
    score.add("contrabasses", bar, 2.0, 0.72, ch.fifth, 80 * intensity);
    score.add("contrabasses", bar, 3.0, 0.85, ch.bass, 102 * intensity);
    score.add("contrabasses", bar, 4.0, clipEnd ? 0.42 : 0.72, ch.bassHi - 12, 84 * intensity);
    score.add("tuba", bar, 0.0, 2.6, ch.bass, 92 * intensity);
    score.add("tuba", bar, 3.0, clipEnd ? 1.42 : 1.8, ch.fifth < 28 ? ch.fifth : ch.bass, 88 * intensity);
  } else if (style === "lyric") {
    score.add("contrabasses", bar, 0.0, 2.8, ch.bass, 70 * intensity);
    score.add("contrabasses", bar, 3.0, 1.9, ch.fifth, 64 * intensity);
  } else if (style === "walk") {
    const walk = [ch.bassHi, ch.fifth, ch.bassHi - 2, ch.bassHi, ch.fifth];
    for (let b = 0; b < 5; b++) {
      score.add("contrabasses", bar, b, 0.68, walk[b] - 12, (b === 0 || b === 3 ? 88 : 70) * intensity);
    }
    score.add("tuba", bar, 0.0, 4.5, ch.bass, 80 * intensity);
  } else if (style === "pedal") {
    score.add("contrabasses", bar, 0.0, 4.8, ch.bass, 106 * intensity);
    score.add("tuba", bar, 0.0, 4.8, ch.bass, 108 * intensity);
  }
}

function addTimpani(score, bar, chordName, style = "drive", intensity = 1.0, clipEnd = false) {
  const ch = CHORDS[chordName];
  const root = ch.bassHi >= 36 && ch.bassHi <= 44 ? ch.bassHi : 41;
  const dom = 36;
  if (style === "drive") {
    score.add("timpani", bar, 0.0, 0.55, root, 96 * intensity);
    score.add("timpani", bar, 1.5, 0.35, dom, 72 * intensity);
    score.add("timpani", bar, 3.0, 0.65, root, 102 * intensity);
    if (!clipEnd) score.add("timpani", bar, 4.5, 0.35, dom, 78 * intensity);
  } else if (style === "roll") {
    const count = clipEnd ? 9 : 10; // stops at beat 4.5 for luftpause!
    for (let i = 0; i < count; i++) {
      score.add("timpani", bar, i * 0.5, 0.40, i % 2 === 0 ? root : dom, (68 + i * 3.8) * intensity);
    }
  } else if (style === "sparse") {
    score.add("timpani", bar, 0.0, 0.75, root, 76 * intensity);
    score.add("timpani", bar, 3.0, 0.75, dom, 70 * intensity);
  }
}

function addHarpSweep(score, bar, chordName, style = "sail", intensity = 1.0, clipEnd = false) {
  const h = CHORDS[chordName].harp;
  if (style === "sail") {
    const pat = [0, 1, 2, 3, 4, 5, 3, 4, 5, 2];
    const lim = clipEnd ? 9 : 10;
    for (let i = 0; i < lim; i++) {
      score.add("harp", bar, i * 0.5, clipEnd && i === 8 ? 0.42 : 0.88, h[pat[i] % h.length], (i === 0 || i === 6 ? 82 : 66) * intensity);
    }
  } else if (style === "rock") {
    const pat = [0, 2, 3, 4, 3, 2, 1, 3, 4, 2];
    pat.forEach((idx, i) => {
      score.add("harp", bar, i * 0.5, 1.1, h[idx % h.length], (i === 0 || i === 6 ? 70 : 56) * intensity);
    });
  }
}

function addPizzChug(score, bar, chordName, intensity = 1.0, clipEnd = false) {
  const pz = CHORDS[chordName].pizz;
  // Tighter staccato durations (0.24 - 0.32 beats) for crisp sail-churn articulation
  score.addChord("pizzicato", bar, 0.0, 0.30, pz, 86 * intensity);
  score.addChord("pizzicato", bar, 1.0, 0.24, pz, 66 * intensity);
  score.addChord("pizzicato", bar, 2.0, 0.24, pz, 72 * intensity);
  score.addChord("pizzicato", bar, 3.0, 0.32, pz, 92 * intensity);
  score.addChord("pizzicato", bar, 4.0, clipEnd ? 0.24 : 0.26, pz, 70 * intensity);
}

// New for Iter 2: Crosswind 2+3 staggered pizzicato & viola accents in C episode
function addCrosswindPizz(score, bar, chordName, intensity = 1.0) {
  const pz = CHORDS[chordName].pizz;
  // 2+3 cross-rhythm accents on beats 0.0, 2.0, 3.5 against contrabass 3+2!
  score.addChord("pizzicato", bar, 0.0, 0.26, pz, 86 * intensity);
  score.addChord("pizzicato", bar, 1.0, 0.22, [pz[0], pz[2]], 64 * intensity);
  score.addChord("pizzicato", bar, 2.0, 0.28, pz, 90 * intensity);
  score.addChord("pizzicato", bar, 3.5, 0.26, [pz[1], pz[2]], 84 * intensity);
  score.addChord("pizzicato", bar, 4.5, 0.22, [pz[0], pz[1]], 68 * intensity);
}

function addPad(score, trackKey, bar, chordName, vel = 74, split32 = false, clipEnd = false) {
  const pad = CHORDS[chordName].pad;
  if (split32) {
    score.addChord(trackKey, bar, 0.0, 2.75, pad, vel);
    score.addChord(trackKey, bar, 3.0, clipEnd ? 1.42 : 1.85, pad, vel + 6);
  } else {
    score.addChord(trackKey, bar, 0.0, clipEnd ? 4.42 : 4.8, pad, vel);
  }
}

function generateIter2() {
  const bpm = 136;
  const totalBars = 56;
  const { tracks, programs, ccs, byKey, addCC, addExpressionRamp } = makeTracks(
    "capr1",
    { horns: { vol: 112 }, trombones: { vol: 104 }, tuba: { vol: 116 }, cellos: { vol: 106 }, contrabasses: { vol: 124 }, slowStrings: { vol: 90 }, violas: { vol: 96 } },
    "Horns"
  );
  const score = createScore(byKey);

  const progA    = ["Fm", "Fm", "Db", "C7", "Fm", "Eb", "Db", "C7", "Fm", "Bbm", "Db", "C7"]; // 3..14
  const progA2   = ["Fm", "Eb", "Db", "C7", "Fm", "Bbm", "Eb", "Ab", "Db", "C7"];             // 15..24
  const progB    = ["Ab", "Eb", "Fm", "Db", "Ab", "Eb", "Db", "Eb", "Fm", "C7"];              // 25..34
  const progC    = ["Db", "Cm", "Db", "G7", "Cm", "Fm", "Db", "C7"];                          // 35..42
  const progA3   = ["Fm", "Db", "Bbm", "C7", "Fm", "Bbm", "Db", "C7"];                        // 43..50
  const progCoda = ["Fmaj", "Bb", "Fmaj", "C7", "Fmaj", "Fmaj"];                              // 51..56

  const chordAt = (b) => {
    if (b <= 2) return b === 1 ? "Fm" : "C7";
    if (b <= 14) return progA[b - 3];
    if (b <= 24) return progA2[b - 15];
    if (b <= 34) return progB[b - 25];
    if (b <= 42) return progC[b - 35];
    if (b <= 50) return progA3[b - 43];
    return progCoda[Math.min(progCoda.length - 1, b - 51)];
  };

  // --- CC11 PHRASE EXPRESSION SHAPING ---
  // Intro -> A swell
  addExpressionRamp("trombones", 1, 0, 3, 0, 102, 118, 4);
  addExpressionRamp("horns", 3, 0, 14, 4, 112, 124, 12);
  addExpressionRamp("slowStrings", 7, 0, 14, 4, 96, 116, 8);
  // A2 arch
  addExpressionRamp("slowStrings", 15, 0, 22, 0, 108, 122, 8);
  addExpressionRamp("slowStrings", 22, 0, 24, 4, 122, 98, 6);
  addExpressionRamp("trombones", 15, 0, 24, 4, 112, 104, 8);
  // B pastoral breath (soft warm intimacy)
  addExpressionRamp("slowStrings", 25, 0, 29, 0, 88, 104, 8);
  addExpressionRamp("slowStrings", 29, 0, 34, 4, 104, 92, 8);
  addExpressionRamp("cellos", 25, 0, 30, 0, 96, 114, 8);
  addExpressionRamp("englishHorn", 27, 0, 33, 0, 96, 110, 8);
  // C stormy crescendo into A3 tutti
  addExpressionRamp("trombones", 35, 0, 42, 4, 96, 124, 10);
  addExpressionRamp("cellos", 35, 0, 42, 4, 100, 124, 10);
  addExpressionRamp("horns", 41, 0, 43, 0, 108, 126, 4);
  // A3 & Coda heroic fullness
  addExpressionRamp("slowStrings", 43, 0, 50, 4, 116, 126, 8);
  addExpressionRamp("trombones", 43, 0, 56, 0, 120, 126, 8);
  addExpressionRamp("horns", 51, 0, 56, 4, 122, 126, 6);

  // --- SECTION 1: INTRO (Bars 1-2) ---
  for (let b = 1; b <= 2; b++) {
    const ch = chordAt(b);
    addBassPulse(score, b, ch, "drive", 0.95);
    addTimpani(score, b, ch, b === 2 ? "roll" : "drive", 0.92);
    addPizzChug(score, b, ch, 0.90);
    addHarpSweep(score, b, ch, "sail", 0.85);
    addPad(score, "trombones", b, ch, 78, true);
  }

  // --- SECTION 2: A (Bars 3-14) ---
  for (let b = 3; b <= 14; b++) {
    const ch = chordAt(b);
    addBassPulse(score, b, ch, "drive", 0.98);
    addTimpani(score, b, ch, b === 14 ? "roll" : "drive", 0.92);
    addPizzChug(score, b, ch, 0.92);
    addPad(score, "trombones", b, ch, 82, true);
    if (b >= 7) addPad(score, "slowStrings", b, ch, 76, false);
  }
  // Horn lead + trombone 8vb doubling — all 6 phrases distinct!
  score.addLine("horns", 3, HOOK_BASE, 0, 1.0, 0);
  score.addLine("trombones", 3, HOOK_BASE, -12, 0.84, 0);
  score.addLine("horns", 5, HOOK_ORN, 0, 1.02, 2);
  score.addLine("trombones", 5, HOOK_ORN, -12, 0.86, 0);
  score.addLine("horns", 7, HOOK_FILL, 0, 1.04, 2);
  score.addLine("clarinets", 7, HOOK_BASE, 0, 0.72, -4);
  score.addLine("horns", 9, HOOK_SHIFT, 0, 1.06, 4);
  score.addLine("trombones", 9, HOOK_SHIFT, -12, 0.88, 0);
  score.addLine("horns", 11, HOOK_CADENCE, 0, 1.0, 0);
  score.addLine("horns", 13, HOOK_ORN_DRIVE, 0, 1.08, 4);
  score.addLine("trombones", 13, HOOK_ORN_DRIVE, -12, 0.90, 2);

  // Antiphonal woodwind replies in A (filling 3+2 gaps on bars 4, 6, 10, 12)
  score.addLine("clarinets", 4, [[0, 3.0, 0.42, 60, 74], [0, 3.5, 0.42, 58, 70], [0, 4.0, 0.75, 56, 76]], 0, 1, 0);
  score.addLine("englishHorn", 6, [[0, 3.0, 0.42, 58, 78], [0, 3.5, 0.42, 56, 74], [0, 4.0, 0.80, 55, 80]], 0, 1, 0);
  score.addLine("clarinets", 10, [[0, 3.0, 0.42, 61, 80], [0, 3.5, 0.42, 60, 76], [0, 4.0, 0.78, 58, 82]], 0, 1, 0);
  score.addLine("englishHorn", 12, [[0, 2.5, 0.42, 58, 78], [0, 3.0, 0.85, 56, 82], [0, 4.0, 0.78, 55, 76]], 0, 1, 0);

  // Evolved cello counter-ostinato under horns in A (follows chord tones + passing motion)
  for (let b = 3; b <= 14; b++) {
    const ch = CHORDS[chordAt(b)];
    const stepUp = (b % 2 === 0) ? 2 : 0;
    score.add("cellos", b, 0.0, 0.72, ch.bassHi, 84);
    score.add("cellos", b, 1.0, 0.40, ch.pad[1], 74);
    score.add("cellos", b, 1.5, 0.40, ch.pad[2], 78);
    score.add("cellos", b, 2.0, 0.72, ch.pad[1] + stepUp, 82);
    score.add("cellos", b, 3.0, 0.78, ch.pad[2], 90);
    score.add("cellos", b, 4.0, 0.68, ch.pad[0], 76);
  }

  // --- SECTION 3: A2 (Bars 15-24) ---
  for (let b = 15; b <= 24; b++) {
    const ch = chordAt(b);
    addBassPulse(score, b, ch, "drive", 1.02);
    addTimpani(score, b, ch, b === 24 ? "roll" : "drive", 0.96);
    addPizzChug(score, b, ch, 0.92);
    addHarpSweep(score, b, ch, "sail", 0.88);
    addPad(score, "slowStrings", b, ch, 80, false);
    addPad(score, "trombones", b, ch, 86, true);
  }
  score.addLine("horns", 15, HOOK_A2_STRIDE, 0, 1.06, 4);
  score.addLine("cellos", 15, HOOK_A2_STRIDE, -12, 0.92, 0);
  // Continuous 4-bar arching viola countermelody (bars 15-18)
  score.addLine("violas", 15, COUNTER_A2_ARCH1, 0, 0.96, 2);

  score.addLine("horns", 17, HOOK_FILL, 0, 1.08, 4);
  score.addLine("bassoons", 17, HOOK_FILL, -12, 0.94, 0);
  // Crisp antiphonal clarinet echo in bar 18
  score.addLine("clarinets", 18, [[0, 2.0, 0.44, 60, 82], [0, 2.5, 0.44, 61, 86], [0, 3.0, 0.85, 63, 90], [0, 4.0, 0.80, 60, 82]], 0, 1, 0);

  score.addLine("horns", 19, HOOK_SHIFT, 0, 1.10, 4);
  score.addLine("clarinets", 19, HOOK_SHIFT, 0, 0.84, 0);
  // Continuous 4-bar arching viola countermelody (bars 19-22)
  score.addLine("violas", 19, COUNTER_A2_ARCH2, 0, 0.98, 2);

  score.addLine("horns", 21, HOOK_FINAL, 0, 1.06, 2);
  score.addLine("cellos", 21, HOOK_FINAL, 0, 0.96, 0);
  score.addLine("bassoons", 21, HOOK_FINAL, -12, 0.92, 0);

  score.addLine("horns", 23, HOOK_CADENCE, 0, 0.96, -2);
  score.addLine("englishHorn", 23, HOOK_CADENCE, 0, 0.84, -4);
  // Gentle viola descent preparing B
  score.addLine("violas", 23, [
    [0, 0.0, 1.40, 61, 82], [0, 1.5, 0.45, 60, 76], [0, 2.0, 0.90, 58, 80], [0, 3.0, 1.75, 56, 78],
    [1, 0.0, 1.40, 55, 76], [1, 1.5, 0.45, 56, 72], [1, 2.0, 0.90, 55, 74], [1, 3.0, 1.75, 52, 68],
  ], 0, 1, 0);

  // --- SECTION 4: B (PASTORAL Ab MAJOR, Bars 25-34) — Thinned texture, 5 distinct phrases! ---
  for (let b = 25; b <= 34; b++) {
    const ch = chordAt(b);
    addBassPulse(score, b, ch, "lyric", 0.86);
    addHarpSweep(score, b, ch, "rock", 0.90);
    addPad(score, "slowStrings", b, ch, 68, false);
    if (b >= 33) {
      addTimpani(score, b, ch, "sparse", 0.82);
      score.add("tuba", b, 0.0, 4.5, CHORDS[ch].bass, 76);
    }
  }
  score.addLine("cellos", 25, HOOK_AB_LYRIC, 0, 0.94, -4);
  score.addLine("englishHorn", 27, HOOK_AB_ORN, 0, 0.92, -4);
  score.addLine("cellos", 27, HOOK_AB_LYRIC, 0, 0.76, -8);
  // Bars 29-30: blooming Ab phrase in cellos + tender English horn answer
  score.addLine("cellos", 29, HOOK_AB_BLOOM, 0, 0.96, -2);
  score.addLine("englishHorn", 29, [
    [0, 3.0, 0.94, 68, 72], [0, 4.0, 0.90, 65, 66],
    [1, 3.0, 1.70, 63, 68],
  ], 0, 1, 0);
  // Bars 31-32: gentle descending sigh in English horn + warm cello pedal harmony
  score.addLine("englishHorn", 31, HOOK_AB_SIGH, 0, 0.96, 0);
  score.addLine("cellos", 31, [
    [0, 0.0, 2.80, 49, 70], [0, 3.0, 1.85, 51, 72],
    [1, 0.0, 2.80, 53, 74], [1, 3.0, 1.85, 55, 70],
  ], 0, 1, 0);
  score.addLine("cellos", 33, HOOK_CADENCE, 3, 0.92, -2);

  // --- SECTION 5: C (STEALTHY CROSSWINDS: Db Lydian / C minor, Bars 35-42) ---
  for (let b = 35; b <= 42; b++) {
    const ch = chordAt(b);
    addBassPulse(score, b, ch, "walk", 0.94);
    addCrosswindPizz(score, b, ch, 0.94); // 2+3 cross-rhythm!
    addTimpani(score, b, ch, b === 42 ? "roll" : "sparse", 0.92);
    addPad(score, "trombones", b, ch, 84, false);
    if (b >= 40) addHarpSweep(score, b, ch, "sail", 0.88);
    // Staggered viola 2+3 crosswind accents on beats 2.0 and 3.5
    const vp = CHORDS[ch].pad;
    score.addChord("violas", b, 2.0, 0.65, [vp[1] + 12, vp[2] + 12], 74 + (b - 35) * 2);
    score.addChord("violas", b, 3.5, 0.55, [vp[0] + 12, vp[2] + 12], 70 + (b - 35) * 2);
  }
  // Chromatic passing bassoon voice leading in bars 35-36 and 41-42
  score.addLine("bassoons", 35, [
    [0, 0.0, 0.85, 49, 82], [0, 1.0, 0.85, 48, 78], [0, 2.0, 0.85, 47, 80], [0, 3.0, 0.85, 48, 86], [0, 4.0, 0.85, 49, 82],
    [1, 0.0, 0.85, 48, 86], [1, 1.0, 0.85, 46, 80], [1, 2.0, 0.85, 44, 78], [1, 3.0, 0.85, 43, 84], [1, 4.0, 0.85, 41, 78],
  ], 0, 1, 0);
  score.addLine("clarinets", 35, HOOK_C_GUST, 0, 0.92, 0);
  score.addLine("bassoons", 37, HOOK_C_COUNTERGUST, -12, 0.98, 2);
  score.addLine("englishHorn", 37, HOOK_C_COUNTERGUST, 0, 0.86, 0);
  score.addLine("cellos", 39, HOOK_C_SURGE, 0, 1.02, 2);
  score.addLine("bassoons", 39, HOOK_C_SURGE, -12, 0.94, 0);
  score.addLine("horns", 41, HOOK_C_SQUALL, 0, 1.06, 4);
  score.addLine("clarinets", 41, HOOK_C_SQUALL, 0, 0.92, 2);
  // Chromatic rising bassoon push into bar 43 tutti
  score.addLine("bassoons", 41, [
    [0, 0.0, 0.85, 37, 92], [0, 1.0, 0.85, 39, 90], [0, 2.0, 0.85, 41, 94], [0, 3.0, 0.85, 42, 98], [0, 4.0, 0.85, 43, 100],
    [1, 0.0, 0.85, 44, 102], [1, 1.0, 0.85, 45, 104], [1, 2.0, 0.85, 46, 106], [1, 3.0, 0.85, 47, 108], [1, 4.0, 0.85, 48, 110],
  ], 0, 1, 0);

  // --- SECTION 6: A3 (FULL 13-TRACK TUTTI & STRETTO, Bars 43-50) ---
  for (let b = 43; b <= 50; b++) {
    const ch = chordAt(b);
    const clip = (b === 50); // Eighth-note luftpause at end of bar 50 before F-major Coda!
    addBassPulse(score, b, ch, "drive", 1.10, clip);
    addTimpani(score, b, ch, b === 50 ? "roll" : "drive", 1.08, clip);
    addPizzChug(score, b, ch, 1.04, clip);
    addHarpSweep(score, b, ch, "sail", 1.0, clip);
    addPad(score, "slowStrings", b, ch, 88, false, clip);
    addPad(score, "trombones", b, ch, 96, true, clip);
  }
  // Bar 43-44: Tutti fill statement
  score.addLine("cellos", 43, HOOK_FILL, 0, 1.12, 6);
  score.addLine("horns", 43, HOOK_FILL, 0, 1.10, 6);
  score.addLine("bassoons", 43, HOOK_FILL, -12, 1.00, 4);
  score.addLine("englishHorn", 43, HOOK_FILL, 0, 0.92, 2);

  // Bar 45-46: Stretto canon! Violas & Clarinets imitate 2 beats later
  score.addLine("cellos", 45, HOOK_SHIFT, 0, 1.14, 6);
  score.addLine("horns", 45, HOOK_SHIFT, 0, 1.12, 6);
  score.addLine("bassoons", 45, HOOK_SHIFT, -12, 1.02, 4);
  const canonDelayed = HOOK_BASE.map(([bo, bt, dur, p, v]) => {
    const totalBt = bo * BEATS_PER_BAR + bt + 2.0;
    return [Math.floor(totalBt / BEATS_PER_BAR), totalBt % BEATS_PER_BAR, dur, p, v];
  }).filter(([bo]) => bo < 2);
  score.addLine("violas", 45, canonDelayed, 0, 0.98, 4);
  score.addLine("clarinets", 45, canonDelayed, 0, 0.92, 2);

  // Bar 47-48: Climactic Final Return with wide contrary-motion apex countermelody
  score.addLine("cellos", 47, HOOK_FINAL, 0, 1.16, 6);
  score.addLine("horns", 47, HOOK_FINAL, 0, 1.14, 6);
  score.addLine("bassoons", 47, HOOK_FINAL, -12, 1.04, 4);
  score.addLine("englishHorn", 47, HOOK_FINAL, 0, 0.96, 2);
  score.addLine("violas", 47, COUNTER_A3_APEX, 0, 1.04, 4);
  score.addLine("clarinets", 47, COUNTER_A3_APEX, 0, 0.94, 2);

  // Bar 49-50: Driving tutti into crisp eighth-note luftpause before Coda!
  score.addLine("cellos", 49, HOOK_A3_PRECODA, 0, 1.14, 6);
  score.addLine("horns", 49, HOOK_A3_PRECODA, 0, 1.12, 6);
  score.addLine("bassoons", 49, HOOK_A3_PRECODA, -12, 1.02, 4);
  score.addLine("violas", 49, HOOK_A3_PRECODA, 0, 0.98, 2);

  // --- SECTION 7: CODA (BRIGHT F MAJOR, Bars 51-56) ---
  for (let i = 0; i < 6; i++) {
    const b = 51 + i;
    const ch = chordAt(b);
    if (i < 4) {
      addBassPulse(score, b, ch, "drive", 1.06);
      addTimpani(score, b, ch, i === 3 ? "roll" : "drive", 1.04);
      addPizzChug(score, b, ch, 1.0);
      addHarpSweep(score, b, ch, "sail", 0.98);
      addPad(score, "slowStrings", b, ch, 86, false);
      addPad(score, "trombones", b, ch, 94, true);
    } else if (i === 4) {
      addBassPulse(score, b, "Fmaj", "pedal", 1.08);
      addTimpani(score, b, "Fmaj", "roll", 1.06);
      addHarpSweep(score, b, "Fmaj", "sail", 1.0);
      addPad(score, "slowStrings", b, "Fmaj", 90, false);
      addPad(score, "trombones", b, "Fmaj", 98, false);
    } else {
      addBassPulse(score, b, "Fmaj", "pedal", 1.06);
      score.add("timpani", b, 0.0, 2.0, 41, 116);
      score.addChord("harp", b, 0.0, 4.5, [29, 36, 41, 45, 48, 53], 92);
      score.addChord("slowStrings", b, 0.0, 4.8, [41, 45, 48, 53], 88);
      score.addChord("trombones", b, 0.0, 4.6, [36, 41, 45], 96);
      score.addChord("horns", b, 0.0, 4.6, [48, 53, 57], 104);
      score.add("cellos", b, 0.0, 4.8, 53, 110);
      score.add("violas", b, 0.0, 4.8, 57, 96);
      score.add("bassoons", b, 0.0, 4.6, 41, 96);
      score.add("clarinets", b, 0.0, 4.6, 60, 88);
      score.add("englishHorn", b, 0.0, 4.6, 57, 86);
    }
  }
  score.addLine("horns", 51, HOOK_MAJOR, 0, 1.10, 4);
  score.addLine("cellos", 51, HOOK_MAJOR, 0, 1.12, 4);
  score.addLine("bassoons", 51, HOOK_MAJOR, -12, 0.98, 2);
  // Bars 53-54: Triumphant soaring F-major variation + contrapuntal clarinet/viola echo
  score.addLine("cellos", 53, HOOK_MAJOR_TRIUMPH, 0, 1.14, 6);
  score.addLine("horns", 53, HOOK_MAJOR_TRIUMPH, 0, 1.12, 6);
  score.addLine("violas", 53, HOOK_MAJOR, 0, 0.96, 2);
  score.addLine("clarinets", 53, [
    [0, 3.0, 0.88, 60, 96], [0, 4.0, 0.88, 57, 90],
    [1, 3.0, 0.88, 60, 98], [1, 4.0, 0.88, 62, 96],
  ], 0, 1, 0);
  // Broad final cadence bar (bar 55)
  score.add("cellos", 55, 0.0, 2.8, 60, 114);
  score.add("cellos", 55, 3.0, 1.8, 57, 108);
  score.add("horns", 55, 0.0, 2.8, 60, 112);
  score.add("horns", 55, 3.0, 1.8, 57, 106);

  const endTick = totalBars * TICKS_PER_BAR;
  const microPerQuarter = Math.round(60000000 / bpm);

  const sections = [
    { name: "Intro (sail-churn pulse)", startBar: 1, bars: 2 },
    { name: "A (primary hook statement & variations)", startBar: 3, bars: 12 },
    { name: "A2 (handoff, arching countermelody & brass cushions)", startBar: 15, bars: 10 },
    { name: "B (pastoral A-flat major episode)", startBar: 25, bars: 10 },
    { name: "C (crosswinds: D-flat Lydian / C minor)", startBar: 35, bars: 8 },
    { name: "A3 (full low tutti, stretto canon & luftpause)", startBar: 43, bars: 8 },
    { name: "Coda (F major resolution)", startBar: 51, bars: 6 },
  ];

  score.notes.sort((a, b) => a.tick - b.tick || a.channel - b.channel || a.pitch - b.pitch);
  ccs.sort((a, b) => a.tick - b.tick || a.channel - b.channel || a.controller - b.controller);

  const project = {
    schemaVersion: 1,
    id: "proj_capr1",
    revision: 2,
    name: "Capriccio of the Windmill Sails",
    ppq: PPQ,
    format: 1,
    tracks,
    notes: score.notes,
    ccs,
    pitchBends: [],
    channelPressure: [],
    polyPressure: [],
    programs,
    tempos: [{ tick: 0, microPerQuarter }],
    timeSigs: [{ tick: 0, numerator: 5, denominator: 4 }],
    raw: [],
    endTick,
    selection: { noteIds: [] },
    loop: { enabled: false, startTick: 0, endTick },
    meta: {
      owner: "agent",
      key: "F minor",
      style: "classical",
      descriptors: {
        style: "classical",
        mood: "heroic brass-led 5/4 orchestral capriccio, arching inner voices, crosswind episode, and bright F-major resolution",
      },
      sections,
    },
  };

  mkdirSync(OUT_DIR, { recursive: true });
  writeFileSync(join(OUT_DIR, "project.json"), JSON.stringify(project));
  writeFileSync(join(OUT_DIR, SLUG + ".mid"), buildMidiBuffer(project));

  const durSec = (totalBars * BEATS_PER_BAR * 60 / bpm).toFixed(1);
  console.log(`Generated Iter 2 (r1): ${score.notes.length} notes, ${ccs.length} CCs, ${totalBars} bars @ ${bpm} BPM (${durSec}s) -> ${OUT_DIR}`);
}

generateIter2();
