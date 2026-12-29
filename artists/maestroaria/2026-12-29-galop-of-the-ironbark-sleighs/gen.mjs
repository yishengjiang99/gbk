#!/usr/bin/env node
// Maestro Aria — "Galop of the Ironbark Sleighs" draft generator (Day 1 / iter 1). Usage: node gen.mjs d1|d2|d3 [outDir]
import { mkdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";
const SLUG = "galop-of-the-ironbark-sleighs";
const TITLE = "Galop of the Ironbark Sleighs";
const PPQ = 480, BPB = 4, TPB = PPQ * BPB;
const which = process.argv[2] || "d1";
const OUT = process.argv[3] || "/workspace/maestro-wip/" + SLUG + "/drafts/" + which;

// ---------- rng ----------
let seed = { d1: 11, d2: 23, d3: 37 }[which] || 5;
const rnd = () => { seed |= 0; seed = (seed + 0x6d2b79f5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };

// ---------- chords ----------
const PC = { C: 0, "C#": 1, Db: 1, D: 2, "D#": 3, Eb: 3, E: 4, F: 5, "F#": 6, Gb: 6, G: 7, "G#": 8, Ab: 8, A: 9, "A#": 10, Bb: 10, B: 11 };
const QUAL = { "": [0, 4, 7], m: [0, 3, 7], "7": [0, 4, 7, 10], m7: [0, 3, 7, 10], maj7: [0, 4, 7, 11], dim: [0, 3, 6] };
function chordPcs(name) { const m = name.match(/^([A-G][#b]?)(.*)$/); const r = PC[m[1]]; return QUAL[m[2]].map((x) => (r + x) % 12); }
const NAMES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"];
function trChord(name, s) { const m = name.match(/^([A-G][#b]?)(.*)$/); return NAMES[(PC[m[1]] + s + 120) % 12] + m[2]; }

// ---------- phrase tools: phrase = [[beat, dur, pitch, vel?]] over 8 beats ----------
const SCALES = { Amaj: [9, 11, 1, 2, 4, 6, 8], Fmaj: [5, 7, 9, 10, 0, 2, 4], Amin: [9, 11, 0, 2, 4, 5, 7], Cmaj: [0, 2, 4, 5, 7, 9, 11] };
function degShift(p, steps, sc) {
  let x = p, k = 0; while (!sc.includes(((x % 12) + 12) % 12) && k < 2) { x -= 1; k++; }
  const chrom = p - x; let q = x; const dir = Math.sign(steps);
  for (let i = 0; i < Math.abs(steps); i++) { do { q += dir; } while (!sc.includes(((q % 12) + 12) % 12)); }
  return q + chrom;
}
const clone = (p) => p.map((n) => [...n]);
const shiftD = (p, s, sc) => p.map(([b, d, x, v]) => [b, d, degShift(x, s, sc), v]);
const shiftS = (p, s) => p.map(([b, d, x, v]) => [b, d, x + s, v]);
function orn(p, sc, all = false) { // turn / neighbour on long notes
  const out = []; let done = false;
  for (const [b, d, x, v] of p) {
    if (d >= 1 && (!done || all)) { done = true; out.push([b, d / 2, x, v], [b + d / 2, d / 4, degShift(x, 1, sc), v], [b + (3 * d) / 4, d / 4, x, v]); }
    else out.push([b, d, x, v]);
  }
  return out;
}
function fill(p, sc) { // passing tones inside leaps
  const out = [];
  for (let i = 0; i < p.length; i++) {
    const [b, d, x, v] = p[i]; const nx = p[i + 1];
    if (nx && d >= 1 && Math.abs(nx[2] - x) >= 3 && Math.abs(nx[2] - x) <= 7) { out.push([b, d / 2, x, v], [b + d / 2, d / 2, degShift(x, Math.sign(nx[2] - x), sc), v]); }
    else out.push([b, d, x, v]);
  }
  return out;
}
function disp(p, dd) { return p.map(([b, d, x, v]) => [b + dd, d, x, v]).filter((n) => n[0] < 8).map((n) => [n[0], Math.min(n[1], 8 - n[0]), n[2], n[3]]); }
function majorize(p) { const m = { 0: 1, 5: 6, 7: 8 }; return p.map(([b, d, x, v]) => [b, d, x + (m[((x % 12) + 12) % 12] !== undefined ? 1 : 0), v]); }
function nr(p) { // remove accidental consecutive repeated pitches by re-voicing the 2nd as a neighbour (keeps top line clean)
  const out = clone(p); for (let i = 1; i < out.length; i++) if (out[i][2] === out[i - 1][2]) out[i - 1][1] += out[i][1], out.splice(i--, 1); return out;
}

// ---------- tracks ----------
const DEFS = [
  { key: "bassoons", name: "Bassoons", ch: 0, prog: 70, vol: 100, pan: 70, role: "harmony", color: "#8d6e63" },
  { key: "clarinets", name: "Clarinets", ch: 1, prog: 71, vol: 88, pan: 50, role: "harmony", color: "#7986cb" },
  { key: "englishHorn", name: "English Horn", ch: 2, prog: 69, vol: 88, pan: 58, role: "harmony", color: "#a1887f" },
  { key: "horns", name: "Horns", ch: 3, prog: 60, vol: 110, pan: 42, role: "harmony", color: "#ffb74d" },
  { key: "trombones", name: "Trombones", ch: 4, prog: 57, vol: 100, pan: 86, role: "harmony", color: "#e57373" },
  { key: "tuba", name: "Tuba", ch: 5, prog: 58, vol: 112, pan: 92, role: "bass", color: "#b71c1c" },
  { key: "timpani", name: "Timpani", ch: 6, prog: 47, vol: 104, pan: 64, role: "drums", color: "#90a4ae" },
  { key: "harp", name: "Harp", ch: 7, prog: 46, vol: 80, pan: 34, role: "harmony", color: "#4db6ac" },
  { key: "pizzicato", name: "Pizzicato", ch: 8, prog: 45, vol: 90, pan: 74, role: "harmony", color: "#aed581" },
  { key: "violas", name: "Violas", ch: 10, prog: 41, vol: 96, pan: 54, role: "harmony", color: "#ba68c8" },
  { key: "slowStrings", name: "Slow Strings", ch: 11, prog: 49, vol: 86, pan: 62, role: "harmony", color: "#64b5f6" },
  { key: "cellos", name: "Cellos", ch: 12, prog: 42, vol: 108, pan: 78, role: "harmony", color: "#ff8a65" },
  { key: "contrabasses", name: "Contrabasses", ch: 13, prog: 43, vol: 124, pan: 84, role: "bass", color: "#5d4037" },
];
const TK = Object.fromEntries(DEFS.map((d) => [d.key, d]));
const notes = []; let nid = 0;
const tick = (bar, beat) => Math.round(((bar - 1) * BPB + beat) * PPQ);
function add(key, bar, beat, dur, pitch, vel) {
  const v = Math.max(20, Math.min(124, Math.round(vel + (rnd() * 6 - 3))));
  notes.push({ key, tick: tick(bar, beat), duration: Math.max(30, Math.round(dur * PPQ) - 12), pitch: Math.round(pitch), velocity: v });
}

// ---------- harmony map (half-bar resolution) ----------
const harm = []; // index = (bar-1)*2 + half
const chordAt = (bar, beat) => harm[(bar - 1) * 2 + (beat >= 2 ? 1 : 0)] || "A";
function setUnitChords(bar, ch) { ch.forEach((c, i) => { const [a, b] = Array.isArray(c) ? c : [c, c]; harm[(bar + i - 1) * 2] = a; harm[(bar + i - 1) * 2 + 1] = b; }); }

// ---------- voicing ----------
function voice(pcs, prev, lo, hi, n) {
  const cand = []; for (let p = lo; p <= hi; p++) if (pcs.includes(p % 12)) cand.push(p);
  let best = null, bc = 1e9;
  const rec = (start, chosen) => {
    if (chosen.length === n) {
      const cover = new Set(chosen.map((p) => p % 12)); const need = Math.min(pcs.length, n);
      if (cover.size < Math.min(need, 3) || !cover.has(pcs[1])) return;
      let c = 0; if (prev) for (let i = 0; i < n; i++) c += Math.abs(chosen[i] - (prev[i] ?? prev[prev.length - 1]));
      else c = chosen.reduce((a, p) => a + Math.abs(p - (lo + hi) / 2), 0);
      if (chosen[0] % 12 !== pcs[0]) c += 1.5;
      if (c < bc) { bc = c; best = [...chosen]; }
      return;
    }
    for (let i = start; i < cand.length; i++) { if (chosen.length && cand[i] - chosen[chosen.length - 1] < 3) continue; chosen.push(cand[i]); rec(i + 1, chosen); chosen.pop(); }
  };
  rec(0, []);
  return best || cand.slice(0, n);
}
const vstate = {};
function pad(key, bar, beat, dur, lo, hi, n, vel) {
  const pcs = chordPcs(chordAt(bar, beat)); const v = voice(pcs, vstate[key], lo, hi, n); vstate[key] = v;
  for (const p of v) add(key, bar, beat, dur, p, vel);
}

// ---------- lead melody bookkeeping ----------
let leadNotes = []; // absolute {t0,t1,p}
const melAt = (t) => { let p = null; for (const n of leadNotes) { if (n.t0 <= t && t < n.t1) return n.p; if (n.t0 <= t) p = n.p; } return p; };

function writeLine(tracks, bar, phrase, baseVel) {
  phrase = nr(phrase);
  for (const [b, d, x, v0] of phrase) {
    const arch = 8 * Math.sin((Math.PI * b) / 8);
    const acc = b % 4 === 0 ? 7 : b % 1 === 0 ? 3 : -2;
    const v = (v0 ?? baseVel) + arch + acc;
    tracks.forEach(([k, oct, vs], i) => add(k, bar, b, d, x + 12 * (oct || 0), v * (vs ?? 1)));
    leadNotes.push({ t0: tick(bar, b), t1: tick(bar, b + d), p: x });
  }
}

// ---------- accompaniment ----------
function bassBar(bar, style, vel, tracks = ["contrabasses", "tuba"]) {
  for (const half of [0, 2]) {
    const pcs = chordPcs(chordAt(bar, half)); const r = pcs[0], f = pcs[2];
    const root = 33 + ((r - 9 + 12) % 12); // A1..G#2
    const fifth = root + ((f - r + 12) % 12) - 12 < 31 ? root + ((f - r + 12) % 12) : root + ((f - r + 12) % 12) - 12;
    const cb = tracks.includes("contrabasses"), tb = tracks.includes("tuba");
    if (style === "galop") {
      if (cb) { add("contrabasses", bar, half, 0.9, root, vel); add("contrabasses", bar, half + 1, 0.45, root + 12, vel - 18); if (half === 2) add("contrabasses", bar, 3.5, 0.45, fifth + 12 > 52 ? fifth : fifth + 12, vel - 14); }
      if (tb) add("tuba", bar, half, 0.9, half === 0 ? root + 12 : fifth + 12, vel - 6);
    } else if (style === "walk") {
      const third = chordPcs(chordAt(bar, half))[1]; const t3 = root + ((third - r + 12) % 12);
      if (cb) { add("contrabasses", bar, half, 0.95, root, vel); add("contrabasses", bar, half + 1, 0.95, half === 0 ? t3 : fifth, vel - 10); }
      if (tb && half === 0) add("tuba", bar, 0, 1.9, root + 12, vel - 12);
    } else if (style === "march") {
      if (cb) { add("contrabasses", bar, half, 0.7, root, vel); add("contrabasses", bar, half + 0.75, 0.25, root, vel - 20); add("contrabasses", bar, half + 1, 0.9, fifth, vel - 8); }
      if (tb) add("tuba", bar, half, 0.9, root + 12, vel - 4);
    } else if (style === "sustain") {
      if (cb) { add("contrabasses", bar, half, 2, root, vel - 6); }
      if (tb && half === 0 && vel > 80) add("tuba", bar, 0, 4, root + 12, vel - 20);
    }
  }
}
function oompah(key, bar, lo, hi, vel, pattern = "24") {
  const beats = pattern === "24" ? [1, 3] : pattern === "off8" ? [0.5, 1.5, 2.5, 3.5] : [1, 1.5, 3, 3.5];
  for (const b of beats) { const pcs = chordPcs(chordAt(bar, b)); const v = voice(pcs, vstate[key], lo, hi, 3); vstate[key] = v; for (const p of v) add(key, bar, b, pattern === "24" ? 0.5 : 0.35, p, vel - (b % 1 ? 8 : 0)); }
}
function harpArp(bar, lo, hi, vel) {
  for (const half of [0, 2]) {
    const pcs = chordPcs(chordAt(bar, half)); const ps = []; for (let p = lo; p <= hi; p++) if (pcs.includes(p % 12)) ps.push(p);
    const seq = [ps[0], ps[2], ps[4] ?? ps[3], ps[3] ?? ps[2]];
    seq.forEach((p, i) => p && add("harp", bar, half + i * 0.5, 0.9, p, vel - i * 3));
  }
}
function timp(bar, style, vel) {
  const T = { 9: 45, 4: 40, 2: 38, 11: 47, 7: 43, 5: 41, 0: 48, 6: 42, 1: 49 };
  const r = chordPcs(chordAt(bar, 0))[0]; const p = T[r]; if (!p) return;
  if (style === "accent") { add("timpani", bar, 0, 0.5, p, vel); if (bar % 2 === 0) add("timpani", bar, 3.5, 0.25, p, vel - 18); }
  else if (style === "march") { add("timpani", bar, 0, 0.5, p, vel); add("timpani", bar, 2, 0.5, T[chordPcs(chordAt(bar, 2))[0]] ?? p, vel - 10); }
  else if (style === "roll") { for (let b = 0; b < 4; b += 0.25) add("timpani", bar, b, 0.25, p, vel - 20 + b * 4); }
}
function counter(key, bar, nBars, step, lo, hi, vel) {
  let prev = null, prevMel = null; const line = [];
  for (let t = 0; t < nBars * 4; t += step) {
    const b = bar + Math.floor(t / 4), beat = t % 4; const tt = tick(b, beat);
    const m = melAt(tt); const pcs = chordPcs(chordAt(b, beat));
    const cap = m ? Math.min(hi, m - 3) : hi;
    let cand = []; for (let p = lo; p <= cap; p++) if (pcs.includes(p % 12)) cand.push(p);
    if (!cand.length) for (let p = lo; p <= hi; p++) if (pcs.includes(p % 12)) cand.push(p);
    if (prev == null) prev = cand[Math.floor(cand.length / 2)];
    const md = m != null && prevMel != null ? Math.sign(m - prevMel) : 0;
    let best = cand[0], bc = 1e9;
    for (const c of cand) { let cost = Math.abs(c - prev) + (c === prev ? 2.5 : 0) + (md !== 0 && Math.sign(c - prev) === md ? 2 : 0) + (Math.abs(c - prev) > 7 ? 4 : 0); if (cost < bc) { bc = cost; best = c; } }
    line.push([b, beat, best]); prev = best; prevMel = m;
  }
  line.forEach(([b, beat, p], i) => {
    const nx = line[i + 1]; const ph = 6 * Math.sin((Math.PI * ((i * step) % 8)) / 8);
    if (nx && step >= 1 && Math.abs(nx[2] - p) >= 3 && Math.abs(nx[2] - p) <= 4) {
      add(key, b, beat, step / 2, p, vel + ph); const pt = p + Math.sign(nx[2] - p) * (Math.abs(nx[2] - p) === 3 ? 1 : 2); add(key, b, beat + step / 2, step / 2, pt, vel + ph - 6);
    } else add(key, b, beat, step, p, vel + ph);
  });
}
function reply(key, bar, unitBars, lo, hi, vel) { // fill lead rests >= 1 beat with a hook-head arpeggio of the current chord
  const t0 = tick(bar, 0), t1 = tick(bar + unitBars, 0);
  const ln = leadNotes.filter((n) => n.t0 >= t0 && n.t0 < t1).sort((a, b) => a.t0 - b.t0);
  const gaps = []; let cur = t0;
  for (const n of ln) { if (n.t0 - cur >= PPQ) gaps.push([cur, n.t0]); cur = Math.max(cur, n.t1); }
  if (t1 - cur >= PPQ) gaps.push([cur, t1]);
  for (const [a, b] of gaps) {
    const beats = (b - a) / PPQ; const sb = Math.round(a / PPQ * 2) / 2; const bb = Math.floor(sb / 4) + 1, beat = sb % 4;
    const pcs = chordPcs(chordAt(bb, beat)); const ps = []; for (let p = lo; p <= hi; p++) if (pcs.includes(p % 12)) ps.push(p);
    const fig = [ps[1], ps[0], ps[1], ps[2]].filter(Boolean); const n = Math.min(fig.length, Math.floor(beats * 2));
    for (let i = 0; i < n; i++) add(key, 1, sb + i * 0.5, 0.5, fig[i], vel - (i % 2) * 6);
  }
}

// ---------- section renderer ----------
function renderSection(sec) {
  let bar = sec.start;
  for (const u of sec.units) {
    setUnitChords(bar, u.ch || [u.hold, u.hold]);
    bar += 2;
  }
  bar = sec.start;
  for (const u of sec.units) {
    const T = u.tex ? { ...sec.tex, ...u.tex } : sec.tex;
    if (u.hold) {
      for (let i = 0; i < 2; i++) {
        const b = bar + i;
        if (i === 0) {
          for (const [k, lo, hi, n, v] of T.holdPads) pad(k, b, 0, 7.5, lo, hi, n, v);
          bassBar(b, "sustain", T.bassVel); add("contrabasses", b, 0, 7.5, 33 + ((chordPcs(u.hold)[0] - 9 + 12) % 12), T.bassVel);
          if (u.melEnd) writeLine(u.melEnd, b, [[0, 7.5, u.melEndPitch]], 104);
        }
        timp(b, "roll", T.timpVel || 100);
      }
      bar += 2; continue;
    }
    if (u.mel) writeLine(u.lead || sec.lead, bar, u.mel, T.leadVel ?? 92);
    for (const ex of u.extra || []) writeLine(ex.tracks, bar + (ex.offBar || 0), ex.mel, ex.vel ?? 84);
    for (let i = 0; i < 2; i++) {
      const b = bar + i;
      if (T.bass) bassBar(b, T.bass, T.bassVel ?? 100, T.bassTracks);
      for (const o of T.oompah || []) oompah(o[0], b, o[1], o[2], o[3], o[4]);
      for (const p of T.pads || []) { pad(p[0], b, 0, 2, p[1], p[2], p[3], p[4]); pad(p[0], b, 2, 2, p[1], p[2], p[3], p[4] - 4); }
      if (T.harp) harpArp(b, T.harp[0], T.harp[1], T.harp[2]);
      if (T.timp) timp(b, T.timp, T.timpVel ?? 96);
      if (T.brass && i === 0) pad(T.brass[0], b, 0, 1.5, T.brass[1], T.brass[2], 3, T.brass[3]);
      if (T.brass && i === 1) pad(T.brass[0], b, 2, 1, T.brass[1], T.brass[2], 3, T.brass[3] - 6);
    }
    for (const c of T.counters || []) counter(c[0], bar, 2, c[3], c[1], c[2], c[4]);
    if (T.reply) reply(T.reply[0], bar, 2, T.reply[1], T.reply[2], T.reply[3]);
    bar += 2;
  }
}

// ---------- the three drafts ----------
const A = SCALES.Amaj, F = SCALES.Fmaj, Am = SCALES.Amin, C = SCALES.Cmaj;
let spec;
if (which === "d1") {
  const H = [[0, 1, 64], [1, .5, 61], [1.5, .5, 64], [2, 1, 69], [3, .5, 71], [3.5, .5, 69], [4, 1, 66], [5, .5, 62], [5.5, .5, 66], [6, 1, 64], [7, 1, 59]];
  const Q = [[0, 1, 61], [1, .5, 57], [1.5, .5, 61], [2, 1, 66], [3, .5, 68], [3.5, .5, 66], [4, 1, 64], [5, .5, 62], [5.5, .5, 59], [6, 1, 57]];
  const Hc = [...H.slice(0, 6), [4, .5, 66], [4.5, .5, 64], [5, .5, 62], [5.5, .5, 59], [6, 1.5, 57]];
  const Hb = [[0, 1.5, 60], [1.5, .5, 57], [2, 1.5, 65], [3.5, .5, 67], [4, 1.5, 62], [5.5, .5, 58], [6, 2, 60]];
  const Qb = [[0, 1.5, 57], [1.5, .5, 53], [2, 1.5, 62], [3.5, .5, 64], [4, 1, 60], [5, .5, 58], [5.5, .5, 55], [6, 2, 53]];
  const S = shiftD(H, -2, A);
  const hc = ["A", ["D", "E"]], qc = ["F#m", ["E7", "A"]], cc = ["A", ["E7", "A"]];
  const tutti = { bass: "galop", bassVel: 104, oompah: [["pizzicato", 50, 62, 84, "24"], ["violas", 52, 62, 72, "24"]], pads: [["slowStrings", 45, 60, 4, 74]], harp: [40, 62, 76], timp: "accent", brass: ["trombones", 45, 58, 92], counters: [["bassoons", 43, 55, 1, 84]], reply: ["clarinets", 50, 62, 86], leadVel: 96 };
  spec = {
    bpm: 152, key: "A major", mood: "galloping A-major orchestral galop: horn-and-cello hook over oom-pah low strings, warm F-major sleigh-song episode, F-sharp-minor fugato and a stretto coda",
    sections: [
      { name: "Intro (runner pulse)", start: 1, bars: 2, lead: [["bassoons", 0]], tex: { bass: "galop", bassVel: 98, oompah: [["pizzicato", 50, 62, 80, "24"]], timp: "accent" },
        units: [{ mel: [[0, 1, 52], [1, .5, 49], [1.5, .5, 52], [2, 1, 57], [3, .5, 59], [3.5, .5, 57], [4, 1, 54], [5, 1, 56], [6, 2, 52]], ch: ["A", ["D", "E"]] }] },
      { name: "A (hook: horns + cellos)", start: 3, bars: 16, lead: [["horns", 0], ["cellos", 0, 0.95]], tex: { ...tutti, pads: [], harp: null, counters: [] },
        units: [{ mel: H, ch: hc }, { mel: Q, ch: qc }, { mel: orn(H, A), ch: hc }, { mel: fill(Hc, A), ch: cc },
          { mel: fill(H, A), ch: ["F#m", ["Bm", "E"]], tex: tutti }, { mel: orn(Q, A), ch: ["D", ["E7", "A"]], tex: tutti }, { mel: disp(H, .5), ch: hc, tex: tutti },
          { mel: [[0, 1, 64], [1, .5, 61], [1.5, .5, 64], [2, 2, 69], [4, 1, 67], [5, .5, 64], [5.5, .5, 60], [6, 1, 58], [7, 1, 55]], ch: ["A", "C7"], tex: tutti }] },
      { name: "B (F-major sleigh song: cellos + English horn, no brass)", start: 19, bars: 12, lead: [["cellos", 0], ["englishHorn", 0, 0.9]],
        tex: { bass: "sustain", bassVel: 96, pads: [["slowStrings", 41, 55, 3, 70]], harp: [36, 55, 74], counters: [["clarinets", 46, 58, 2, 74]], leadVel: 88 },
        units: [{ mel: Hb, ch: ["F", ["Bb", "C"]] }, { mel: Qb, ch: ["Dm", ["C7", "F"]] }, { mel: orn(Hb, F), ch: ["F", ["Bb", "C"]] }, { mel: fill(Qb, F), ch: ["Bb", ["C7", "F"]] },
          { mel: shiftD(Hb, -1, F), ch: ["C7", ["F", "C7"]] }, { mel: [[0, 1, 60], [1, .5, 57], [1.5, .5, 60], [2, 2, 65], [4, 1, 64], [5, 1, 61], [6, 1, 59], [7, 1, 56]], ch: ["F", "C#7"] }] },
      { name: "C (F-sharp-minor fugato, entries climb bassoons -> violas -> horns)", start: 31, bars: 10, lead: [["horns", 0]],
        tex: { bass: "march", bassVel: 96, bassTracks: ["contrabasses"], timp: null, leadVel: 90 },
        units: [{ mel: S, ch: ["F#m", ["Bm", "C#"]], lead: [["bassoons", 0], ["cellos", 0, 0.8]], tex: { pads: [["slowStrings", 40, 52, 3, 60]] } },
          { mel: orn(S, A), ch: ["F#m", ["Bm", "C#"]], lead: [["violas", 0]], tex: { counters: [["bassoons", 42, 54, 1, 82]] } },
          { mel: shiftD(H, -1, A), ch: ["E7", ["A", "A"]], lead: [["horns", 0], ["clarinets", 0, 0.8]], tex: { counters: [["violas", 48, 58, 1, 78], ["bassoons", 40, 52, 2, 80]], timp: "accent" } },
          { mel: fill(S, A), ch: ["F#m", ["Bm", "C#"]], lead: [["horns", 0], ["cellos", 0]], tex: { counters: [["violas", 48, 58, 1, 80], ["bassoons", 40, 52, 1, 82]], brass: ["trombones", 42, 56, 88], timp: "accent" } },
          { mel: [[0, .5, 64], [.5, .5, 61], [1, .5, 64], [1.5, .5, 68], [2, .5, 66], [2.5, .5, 62], [3, .5, 66], [3.5, .5, 69], [4, 1, 68], [5, 1, 71], [6, 2, 64]], ch: ["E", "E7"], lead: [["horns", 0], ["cellos", 0]], tex: { timp: "roll", timpVel: 96, pads: [["slowStrings", 40, 56, 4, 76]], brass: ["trombones", 40, 56, 92] } }] },
      { name: "A' (full return: hook + new clarinet/English-horn countermelody)", start: 41, bars: 16, lead: [["horns", 0], ["cellos", 0], ["violas", 0, 0.85]],
        tex: { ...tutti, counters: [["clarinets", 50, 61, 1, 82], ["englishHorn", 48, 58, 2, 78], ["bassoons", 43, 55, 1, 84]], reply: null, leadVel: 100 },
        units: [{ mel: fill(H, A), ch: hc }, { mel: fill(Q, A), ch: qc }, { mel: orn(H, A), ch: ["F#m", ["D", "E"]] }, { mel: orn(fill(Hc, A), A), ch: cc },
          { mel: shiftD(H, -3, A), ch: ["E", ["F#m", "B7"]] }, { mel: disp(Q, .5), ch: qc }, { mel: orn(fill(H, A), A), ch: ["D", ["D", "E"]] }, { mel: fill(Hc, A), ch: cc }] },
      { name: "Coda (stretto + held A-major cadence)", start: 57, bars: 8, lead: [["horns", 0], ["cellos", 0], ["trombones", -1, 0.9]],
        tex: { ...tutti, counters: [["bassoons", 43, 55, 1, 86], ["clarinets", 50, 61, 1, 80]], reply: null, leadVel: 102, timp: "march" },
        units: [{ mel: [[0, 1, 64], [1, .5, 61], [1.5, .5, 64], [2, 1, 69], [3, 1, 68], [4, 1, 66], [5, .5, 62], [5.5, .5, 66], [6, 1, 69], [7, 1, 71]], ch: ["A", ["D", "E"]] },
          { mel: [[0, 1, 69], [1, .5, 66], [1.5, .5, 69], [2, 1, 71], [3, 1, 68], [4, 2, 69], [6, 1, 64], [7, 1, 68]], ch: ["F#m", ["A", "E7"]] },
          { mel: [[0, 2, 69], [2, 1, 66], [3, 1, 64], [4, 3.5, 69]], ch: [["D", "E7"], "A"] },
          { hold: "A", tex: { holdPads: [["slowStrings", 45, 60, 4, 84], ["trombones", 45, 57, 3, 92], ["horns", 52, 64, 3, 96], ["cellos", 45, 57, 2, 96], ["violas", 52, 64, 2, 86], ["bassoons", 40, 52, 2, 84]], bassVel: 104, timpVel: 104 } }] },
    ],
  };
}
if (which === "d2") {
  const H = [[0, 1.5, 61], [1.5, .5, 59], [2, 1, 57], [3, 1, 64], [4, 1, 66], [5, .5, 64], [5.5, .5, 62], [6, 2, 61]];
  const Q = [[0, 1.5, 62], [1.5, .5, 61], [2, 1, 59], [3, 1, 66], [4, 1, 64], [5, .5, 62], [5.5, .5, 61], [6, 2, 59]];
  const Hc = [[0, 1.5, 61], [1.5, .5, 59], [2, 1, 57], [3, 1, 64], [4, 1, 62], [5, .5, 61], [5.5, .5, 59], [6, 2, 57]];
  const Hb = shiftD(H, 2, A), Qb = shiftD(Q, 2, A);
  const Hf = shiftS(H, -4), Qf = shiftS(Q, -4);
  const hc = ["A", ["D", "A"]], qc = ["Bm", ["E7", "E"]], cc = ["A", ["E7", "A"]];
  const base = { bass: "walk", bassVel: 100, oompah: [["pizzicato", 50, 62, 80, "off8"]], harp: [40, 60, 74], pads: [["slowStrings", 45, 58, 3, 70]], timp: null, reply: ["bassoons", 45, 57, 84], leadVel: 90 };
  const tutti = { ...base, brass: ["trombones", 45, 58, 90], timp: "accent", counters: [["horns", 50, 60, 1, 86], ["cellos", 45, 56, 2, 88]], reply: null, leadVel: 98 };
  spec = {
    bpm: 138, key: "A major", mood: "lyrical A-major sleigh-ride rondo: chalumeau clarinet and viola song over harp-and-pizzicato runners, C-sharp-minor brass chorale and a hushed F-major bassoon episode",
    sections: [
      { name: "Intro (harp runners)", start: 1, bars: 2, lead: [["violas", 0]], tex: { bass: "walk", bassVel: 94, harp: [40, 60, 72], oompah: [["pizzicato", 50, 62, 76, "off8"]] },
        units: [{ mel: [[0, 1.5, 57], [1.5, .5, 56], [2, 2, 54], [4, 2, 52], [6, 2, 56]], ch: ["A", ["D", "E"]] }] },
      { name: "A (refrain: clarinets + violas)", start: 3, bars: 12, lead: [["clarinets", 0], ["violas", 0, 0.9]], tex: base,
        units: [{ mel: H, ch: hc }, { mel: Q, ch: qc }, { mel: orn(H, A), ch: hc }, { mel: fill(Hc, A), ch: cc }, { mel: fill(H, A), ch: ["F#m", ["D", "A"]] }, { mel: orn(fill(Hc, A), A), ch: cc }] },
      { name: "B (C-sharp-minor brass chorale)", start: 15, bars: 10, lead: [["horns", 0]], tex: { bass: "sustain", bassVel: 100, pads: [["trombones", 45, 58, 3, 84], ["slowStrings", 40, 54, 3, 66]], counters: [["cellos", 42, 54, 2, 86]], leadVel: 92 },
        units: [{ mel: Hb, ch: ["C#m", ["F#m", "C#m"]] }, { mel: Qb, ch: ["D", ["E7", "E7"]] }, { mel: orn(Hb, A), ch: ["C#m", ["F#m", "C#m"]] }, { mel: fill(Qb, A), ch: ["D", ["E7", "E7"]] }, { mel: orn(fill(Hb, A), A), ch: ["F#m", ["D", "E7"]] }] },
      { name: "A2 (refrain + cello countermelody)", start: 25, bars: 10, lead: [["clarinets", 0], ["violas", 0, 0.9]], tex: { ...base, counters: [["cellos", 45, 56, 1, 86]], reply: null },
        units: [{ mel: fill(H, A), ch: hc }, { mel: orn(Q, A), ch: qc }, { mel: orn(H, A), ch: ["D", ["Bm", "A"]] }, { mel: fill(orn(Q, A), A), ch: qc }, { mel: orn(fill(Hc, A), A), ch: cc }] },
      { name: "C (hushed F-major bassoon episode)", start: 35, bars: 10, lead: [["bassoons", 0], ["cellos", 0, 0.85]], tex: { bass: "sustain", bassVel: 92, harp: [36, 53, 70], pads: [["slowStrings", 38, 50, 3, 62]], leadVel: 86 },
        units: [{ mel: Hf, ch: ["F", ["Bb", "F"]] }, { mel: Qf, ch: ["Gm", ["C7", "C"]] }, { mel: orn(Hf, F), ch: ["F", ["Bb", "F"]] }, { mel: fill(Qf, F), ch: ["Gm", ["C7", "C"]] },
          { mel: [[0, 1.5, 58], [1.5, .5, 57], [2, 1, 55], [3, 1, 62], [4, 1, 64], [5, 1, 62], [6, 1, 59], [7, 1, 56]], ch: ["Dm", "E7"] }] },
      { name: "A3 (tutti refrain + horn countermelody)", start: 45, bars: 10, lead: [["clarinets", 0], ["violas", 0], ["englishHorn", 0, 0.9]], tex: tutti,
        units: [{ mel: orn(fill(H, A), A), ch: hc }, { mel: fill(Q, A), ch: ["D", ["E7", "E"]] }, { mel: orn(H, A, true), ch: ["F#m", ["D", "A"]] }, { mel: orn(Q, A), ch: qc }, { mel: fill(Hc, A), ch: cc }] },
      { name: "Coda", start: 55, bars: 6, lead: [["clarinets", 0], ["violas", 0], ["horns", 0, 0.9]], tex: { ...tutti, counters: [["cellos", 45, 56, 1, 88]] },
        units: [{ mel: [[0, 1.5, 61], [1.5, .5, 59], [2, 1, 57], [3, 1, 64], [4, 2, 69], [6, 1, 68], [7, 1, 66]], ch: ["A", ["D", "E"]] }, { mel: [[0, 2, 64], [2, 1, 62], [3, 1, 59], [4, 3.5, 57]], ch: [["D", "E7"], "A"] },
          { hold: "A", tex: { holdPads: [["slowStrings", 45, 60, 4, 82], ["trombones", 45, 57, 3, 88], ["horns", 52, 64, 3, 92], ["cellos", 45, 57, 2, 92], ["clarinets", 52, 64, 2, 82], ["violas", 52, 62, 2, 84], ["harp", 40, 64, 5, 80]], bassVel: 100, timpVel: 96 } }] },
    ],
  };
}
if (which === "d3") {
  const H = [[0, .75, 57], [.75, .25, 59], [1, 1, 60], [2, .5, 64], [2.5, .5, 62], [3, 1, 60], [4, .5, 59], [4.5, .5, 60], [5, .5, 62], [5.5, .5, 64], [6, 1, 71], [7, 1, 68]];
  const Q = [[0, .75, 60], [.75, .25, 62], [1, 1, 64], [2, .5, 65], [2.5, .5, 64], [3, 1, 62], [4, .5, 64], [4.5, .5, 62], [5, .5, 60], [5.5, .5, 59], [6, 1.5, 57]];
  const Hc = [...H.slice(0, 6), [4, .5, 62], [4.5, .5, 60], [5, .5, 59], [5.5, .5, 56], [6, 1.5, 57]];
  const Hb = [[0, .75, 60], [.75, .25, 62], [1, 1, 64], [2, .5, 67], [2.5, .5, 65], [3, 1, 64], [4, .5, 62], [4.5, .5, 64], [5, .5, 65], [5.5, .5, 67], [6, 1, 69], [7, 1, 67]];
  const Qb = shiftD(Q, 2, Am);
  const S = shiftS(H, -7);
  const hc = ["Am", ["Dm", "E"]], qc = [["F", "Dm"], ["E7", "Am"]], cc = ["Am", ["E7", "Am"]];
  const march = { bass: "march", bassVel: 104, oompah: [["pizzicato", 48, 60, 84, "24"]], timp: "march", brass: ["horns", 48, 60, 90], reply: ["clarinets", 50, 62, 84], leadVel: 96 };
  const full = { ...march, pads: [["slowStrings", 45, 58, 4, 72]], counters: [["violas", 48, 59, 1, 82]], harp: [40, 60, 72] };
  const maj = { ...full, oompah: [["pizzicato", 48, 60, 84, "24"], ["violas", 50, 60, 72, "24"]], counters: [["clarinets", 50, 61, 1, 82], ["englishHorn", 48, 58, 2, 78]], reply: null, leadVel: 100 };
  spec = {
    bpm: 160, key: "A minor -> A major", mood: "heroic minor-mode march-galop for low brass and cellos that breaks into A major: C-major viola song, D-minor development and a broad major-key coda",
    sections: [
      { name: "Intro (timpani + march bass)", start: 1, bars: 2, lead: [["bassoons", 0]], tex: { bass: "march", bassVel: 100, timp: "march", oompah: [["pizzicato", 48, 60, 78, "24"]] },
        units: [{ mel: [[0, .75, 45], [.75, .25, 47], [1, 1, 48], [2, 1, 52], [3, 1, 50], [4, 1, 47], [5, 1, 48], [6, 2, 52]], ch: ["Am", ["Dm", "E"]] }] },
      { name: "A (A-minor hook: trombones + cellos + bassoons)", start: 3, bars: 16, lead: [["trombones", 0], ["cellos", 0], ["bassoons", -1, 0.9]], tex: march,
        units: [{ mel: H, ch: hc }, { mel: Q, ch: qc }, { mel: orn(H, Am), ch: hc }, { mel: fill(Hc, Am), ch: cc },
          { mel: fill(H, Am), ch: ["F", ["Dm", "E"]], tex: full }, { mel: orn(Q, Am), ch: qc, tex: full }, { mel: disp(H, .5), ch: hc, tex: full }, { mel: orn(fill(Hc, Am), Am), ch: cc, tex: full }] },
      { name: "B (C-major song: violas + English horn, no brass)", start: 19, bars: 12, lead: [["violas", 0], ["englishHorn", 0, 0.9]], tex: { bass: "sustain", bassVel: 96, harp: [36, 55, 74], pads: [["slowStrings", 41, 55, 3, 68]], counters: [["cellos", 43, 55, 2, 84]], leadVel: 88 },
        units: [{ mel: Hb, ch: ["C", ["F", "G"]] }, { mel: Qb, ch: [["F", "Dm"], ["G7", "C"]] }, { mel: orn(Hb, C), ch: ["C", ["F", "G"]] }, { mel: fill(Qb, C), ch: [["Dm", "F"], ["G7", "C"]] },
          { mel: orn(fill(Hb, C), C), ch: ["Am", ["F", "G"]] }, { mel: [[0, 1, 64], [1, 1, 65], [2, 1, 69], [3, 1, 67], [4, 2, 65], [6, 1, 64], [7, 1, 61]], ch: ["F", ["Dm", "A7"]] }] },
      { name: "D (D-minor development, antiphonal low brass / strings)", start: 31, bars: 10, lead: [["horns", 0]], tex: { bass: "march", bassVel: 100, timp: "march", pads: [["slowStrings", 40, 54, 3, 66]], counters: [["bassoons", 40, 52, 1, 84]], leadVel: 94 },
        units: [{ mel: S, ch: ["Dm", ["Gm", "A"]], lead: [["trombones", 0], ["cellos", 0]] }, { mel: shiftS(orn(S, SCALES.Amin), 2), ch: ["Em", ["Am", "B"]], lead: [["horns", 0], ["violas", 0, 0.8]] },
          { mel: orn(H, Am), ch: hc, lead: [["violas", 0], ["clarinets", 0, 0.85]], tex: { counters: [["cellos", 43, 55, 1, 84], ["bassoons", 40, 52, 2, 84]] } },
          { mel: fill(Q, Am), ch: qc, lead: [["horns", 0], ["cellos", 0]], tex: { counters: [["violas", 48, 58, 1, 80]], brass: ["trombones", 42, 56, 90] } },
          { mel: [[0, .5, 64], [.5, .5, 62], [1, .5, 64], [1.5, .5, 68], [2, .5, 71], [2.5, .5, 68], [3, .5, 64], [3.5, .5, 68], [4, 2, 71], [6, 1, 68], [7, 1, 64]], ch: ["E", "E7"], lead: [["horns", 0], ["cellos", 0]], tex: { timp: "roll", brass: ["trombones", 40, 56, 94] } }] },
      { name: "A' (A-major return + clarinet countermelody)", start: 41, bars: 16, lead: [["trombones", 0], ["cellos", 0], ["horns", 0, 0.9]], tex: { ...maj, brass: null },
        units: [{ mel: majorize(fill(H, Am)), ch: ["A", ["D", "E"]] }, { mel: majorize(orn(Q, Am)), ch: [["D", "Bm"], ["E7", "A"]] }, { mel: majorize(orn(H, Am)), ch: ["F#m", ["D", "E"]] }, { mel: majorize(fill(Hc, Am)), ch: ["A", ["E7", "A"]] },
          { mel: majorize(disp(H, .5)), ch: ["D", ["Bm", "E"]] }, { mel: majorize(orn(fill(Q, Am), Am)), ch: [["D", "Bm"], ["E7", "A"]] }, { mel: majorize(orn(H, Am, true)), ch: ["A", ["D", "E"]] }, { mel: majorize(orn(fill(Hc, Am), Am)), ch: ["A", ["E7", "A"]] }] },
      { name: "Coda (augmentation + broad A-major cadence)", start: 57, bars: 12, lead: [["trombones", 0], ["cellos", 0], ["horns", 0, 0.9]], tex: { ...maj, brass: null, timp: "march", leadVel: 102 },
        units: [{ mel: [[0, 1.5, 57], [1.5, .5, 59], [2, 2, 61], [4, 1, 64], [5, 1, 62], [6, 2, 61]], ch: ["A", ["D", "A"]] },
          { mel: [[0, .75, 61], [.75, .25, 62], [1, 1, 64], [2, .5, 68], [2.5, .5, 66], [3, 1, 64], [4, .5, 62], [4.5, .5, 64], [5, .5, 66], [5.5, .5, 68], [6, 1, 71], [7, 1, 69]], ch: ["A", ["D", "E"]] },
          { mel: majorize(fill(Q, Am)), ch: [["D", "Bm"], ["E7", "A"]] }, { mel: [[0, 1, 64], [1, 1, 66], [2, 1, 68], [3, 1, 69], [4, 2, 71], [6, 2, 68]], ch: ["D", ["E", "E7"]] },
          { mel: [[0, 2, 69], [2, 1, 66], [3, 1, 64], [4, 3.5, 69]], ch: [["D", "E7"], "A"] },
          { hold: "A", tex: { holdPads: [["slowStrings", 45, 60, 4, 84], ["horns", 52, 64, 3, 96], ["trombones", 45, 57, 3, 94], ["cellos", 45, 57, 2, 96], ["violas", 52, 62, 2, 84], ["bassoons", 40, 52, 2, 84], ["clarinets", 52, 61, 2, 80]], bassVel: 104, timpVel: 104 } }] },
    ],
  };
}

for (const s of spec.sections) renderSection(s);
const totalBars = spec.sections.reduce((a, s) => Math.max(a, s.start + s.bars - 1), 0);
// ---------- assemble ----------
const used = DEFS.filter((d) => notes.some((n) => n.key === d.key));
const leadKey = spec.sections[1].lead[0][0];
const tracks = [], programs = [], ccs = []; let ci = 0;
used.forEach((d, i) => {
  const id = "trk_galop_" + which + "_" + i;
  tracks.push({ id, name: d.name, channel: d.ch, color: d.color, visible: true, mix: { volume: d.vol, pan: d.pan, expression: 127, mute: false, solo: false }, role: d.key === leadKey ? "lead" : d.role });
  programs.push({ id: "pg_" + i, trackId: id, channel: d.ch, tick: 0, program: d.prog, bankMsb: 0, bankLsb: 0 });
  for (const [c, v] of [[7, d.vol], [10, d.pan], [11, 112], [91, d.role === "bass" ? 26 : 46]]) ccs.push({ id: "cc_" + ci++, trackId: id, channel: d.ch, controller: c, tick: 0, value: v });
  d.id = id;
});
const outNotes = notes.map((n, i) => ({ id: "n_" + i, trackId: TK[n.key].id, channel: TK[n.key].ch, tick: n.tick, duration: n.duration, pitch: n.pitch, velocity: n.velocity }))
  .sort((a, b) => a.tick - b.tick || a.channel - b.channel || a.pitch - b.pitch);
const endTick = totalBars * TPB;
const project = {
  schemaVersion: 1, id: "proj_galop_" + which, revision: 1, name: TITLE, ppq: PPQ, format: 1, tracks, notes: outNotes, ccs,
  pitchBends: [], channelPressure: [], polyPressure: [], programs,
  tempos: [{ tick: 0, microPerQuarter: Math.round(60000000 / spec.bpm) }], timeSigs: [{ tick: 0, numerator: 4, denominator: 4 }], raw: [], endTick,
  selection: { noteIds: [] }, loop: { enabled: false, startTick: 0, endTick },
  meta: { owner: "agent", key: spec.key, style: "classical", draft: which, descriptors: { style: "classical", mood: spec.mood }, sections: spec.sections.map((s) => ({ name: s.name, startBar: s.start, bars: s.bars })) },
};

// ---------- MIDI ----------
function vlq(v) { const b = [v & 0x7f]; while ((v >>= 7) > 0) b.unshift((v & 0x7f) | 0x80); return b; }
const u32 = (n) => [(n >>> 24) & 255, (n >>> 16) & 255, (n >>> 8) & 255, n & 255], u16 = (n) => [(n >> 8) & 255, n & 255];
const str = (s) => Array.from(Buffer.from(s, "ascii"));
function trk(evs) { evs.sort((a, b) => a.tick - b.tick || a.o - b.o); const body = []; let last = 0; for (const e of evs) { body.push(...vlq(e.tick - last), ...e.d); last = e.tick; } body.push(0, 0xff, 0x2f, 0); return [...str("MTrk"), ...u32(body.length), ...body]; }
const mpq = project.tempos[0].microPerQuarter;
const chunks = [trk([{ tick: 0, o: 0, d: [0xff, 3, ...vlq(TITLE.length), ...str(TITLE)] }, { tick: 0, o: 1, d: [0xff, 0x58, 4, 4, 2, 24, 8] }, { tick: 0, o: 2, d: [0xff, 0x51, 3, (mpq >> 16) & 255, (mpq >> 8) & 255, mpq & 255] }])];
for (const t of tracks) {
  const ch = t.channel; const evs = [{ tick: 0, o: 0, d: [0xff, 3, ...vlq(t.name.length), ...str(t.name)] }];
  for (const p of programs.filter((p) => p.trackId === t.id)) evs.push({ tick: 0, o: 1, d: [0xc0 | ch, p.program] });
  for (const c of ccs.filter((c) => c.trackId === t.id)) evs.push({ tick: c.tick, o: 2, d: [0xb0 | ch, c.controller, c.value] });
  for (const n of outNotes.filter((n) => n.trackId === t.id)) { evs.push({ tick: n.tick, o: 4, d: [0x90 | ch, n.pitch, n.velocity] }); evs.push({ tick: n.tick + n.duration, o: 3, d: [0x80 | ch, n.pitch, 0] }); }
  chunks.push(trk(evs));
}
const midi = Buffer.from([...str("MThd"), ...u32(6), ...u16(1), ...u16(chunks.length), ...u16(PPQ), ...chunks.flat()]);
mkdirSync(OUT, { recursive: true });
writeFileSync(join(OUT, "project.json"), JSON.stringify(project));
writeFileSync(join(OUT, SLUG + ".mid"), midi);
const hi = outNotes.filter((n) => n.pitch >= 72).reduce((a, n) => a + n.duration, 0) / outNotes.reduce((a, n) => a + n.duration, 0);
console.log(which, "notes", outNotes.length, "tracks", tracks.length, "bars", totalBars, "sec", (totalBars * 4 * 60 / spec.bpm).toFixed(1), "pct>=C5", (100 * hi).toFixed(1));
