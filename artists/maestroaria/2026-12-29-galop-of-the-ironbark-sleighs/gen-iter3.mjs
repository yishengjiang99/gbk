#!/usr/bin/env node
// Maestro Aria — "Galop of the Ironbark Sleighs" generator (Day 3 / iter 3). Usage: node gen-iter3.mjs d1 [outDir]
import { mkdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";
const SLUG = "galop-of-the-ironbark-sleighs";
const TITLE = "Galop of the Ironbark Sleighs";
const PPQ = 480, BPB = 4, TPB = PPQ * BPB;
const which = process.argv[2] || "d1";
const OUT = process.argv[3] || "/workspace/maestro-wip/" + SLUG;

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
  { key: "bassoons", name: "Bassoons", ch: 0, prog: 70, vol: 108, pan: 70, role: "harmony", color: "#8d6e63" },
  { key: "clarinets", name: "Clarinets", ch: 1, prog: 71, vol: 88, pan: 50, role: "harmony", color: "#7986cb" },
  { key: "englishHorn", name: "English Horn", ch: 2, prog: 69, vol: 92, pan: 58, role: "harmony", color: "#a1887f" },
  { key: "horns", name: "Horns", ch: 3, prog: 60, vol: 106, pan: 42, role: "harmony", color: "#ffb74d" },
  { key: "trombones", name: "Trombones", ch: 4, prog: 57, vol: 102, pan: 86, role: "harmony", color: "#e57373" },
  { key: "tuba", name: "Tuba", ch: 5, prog: 58, vol: 120, pan: 92, role: "bass", color: "#b71c1c" },
  { key: "timpani", name: "Timpani", ch: 6, prog: 47, vol: 98, pan: 64, role: "drums", color: "#90a4ae" },
  { key: "harp", name: "Harp", ch: 7, prog: 46, vol: 68, pan: 34, role: "harmony", color: "#4db6ac" },
  { key: "pizzicato", name: "Pizzicato", ch: 8, prog: 45, vol: 76, pan: 74, role: "harmony", color: "#aed581" },
  { key: "violas", name: "Violas", ch: 10, prog: 41, vol: 96, pan: 54, role: "harmony", color: "#ba68c8" },
  { key: "slowStrings", name: "Slow Strings", ch: 11, prog: 49, vol: 94, pan: 62, role: "harmony", color: "#64b5f6" },
  { key: "cellos", name: "Cellos", ch: 12, prog: 42, vol: 112, pan: 78, role: "harmony", color: "#ff8a65" },
  { key: "contrabasses", name: "Contrabasses", ch: 13, prog: 43, vol: 127, pan: 84, role: "bass", color: "#5d4037" },
];
const TK = Object.fromEntries(DEFS.map((d) => [d.key, d]));
const notes = [];
const tick = (bar, beat) => Math.round(((bar - 1) * BPB + beat) * PPQ);
function add(key, bar, beat, dur, pitch, vel) {
  if (!Number.isFinite(pitch)) throw new Error("bad pitch " + key + " bar " + bar);
  const v = Math.max(20, Math.min(124, Math.round(vel + (rnd() * 4 - 2))));
  notes.push({ key, tick: tick(bar, beat), duration: Math.max(30, Math.round(dur * PPQ) - 12), pitch: Math.round(pitch), velocity: v });
}

// ---------- harmony, with inversions ----------
const harm = [];
const chordAt = (bar, beat = 0) => harm[(bar - 1) * 2 + (beat >= 2 ? 1 : 0)] || "A";
function setChords(bar, ch) { ch.forEach((c, i) => { const [a, b] = Array.isArray(c) ? c : [c, c]; harm[(bar + i - 1) * 2] = a; harm[(bar + i - 1) * 2 + 1] = b; }); }
const pcsOf = (c) => chordPcs(c.split("/")[0]);
const bassPc = (c) => c.includes("/") ? PC[c.split("/")[1]] : pcsOf(c)[0];

// "E4:.75 C#4:.25 ..." sequential notation
function P(s) { const m = s.match(/^([A-G][#b]?)(-?\d)$/); if (!m) throw new Error("note " + s); return 12 * (Number(m[2]) + 1) + PC[m[1]]; }
function L(s, partial = false) {
  let b = 0; const out = [];
  for (const tok of s.trim().split(/\s+/)) {
    if (!tok || tok === "|") continue;
    const [n, d0] = tok.split(":"); const d = Number(d0);
    if (!(d > 0)) throw new Error("duration " + tok + " in " + s);
    if (n !== "R") out.push([b, d, P(n)]);
    b += d;
  }
  if ((!partial && Math.abs(b - 8) > 1e-6) || b > 8 + 1e-6) throw new Error("length " + b + ": " + s);
  return out;
}

// nearest-motion voicing; open spacing in low register
const vstate = {};
function voice(c, prev, lo, hi, n) {
  const pcs = pcsOf(c);
  const cand = []; for (let p = lo; p <= hi; p++) if (pcs.includes(p % 12)) cand.push(p);
  let best = null, bc = 1e9;
  const rec = (start, chosen) => {
    if (chosen.length === n) {
      const cover = new Set(chosen.map((p) => p % 12));
      if (cover.size < Math.min(pcs.length, n, 3)) return;
      let cost = 0;
      if (!cover.has(pcs[1])) cost += 8;
      if (pcs.length === 4 && n >= 3 && !cover.has(pcs[3])) cost += 3;
      for (let i = 0; i + 1 < n; i++) {
        const gap = chosen[i + 1] - chosen[i];
        if (chosen[i] < 45 && gap < 7) cost += 8;
        else if (chosen[i] < 50 && gap < 4) cost += 5;
        if (gap > 12) cost += 2;
      }
      if (prev && prev.length) {
        let pc = 0;
        for (let i = 0; i < n; i++) {
          const q = prev.length === n ? prev[i] : prev.reduce((a, b) => Math.abs(b - chosen[i]) < Math.abs(a - chosen[i]) ? b : a, prev[0]);
          pc += Math.abs(chosen[i] - q);
          if (i + 1 < n && prev.length === n) {
            const a = chosen[i], b = chosen[i + 1], x = prev[i], y = prev[i + 1];
            if (a !== x && b !== y && Math.sign(a - x) === Math.sign(b - y)) {
              const i1 = (y - x) % 12, i2 = (b - a) % 12;
              if (i1 === i2 && (i1 === 0 || i1 === 7)) pc += 4;
            }
          }
        }
        cost += pc;
      } else cost += chosen.reduce((a, p) => a + Math.abs(p - (lo + hi) / 2), 0) * .5;
      if (cost < bc) { bc = cost; best = [...chosen]; }
      return;
    }
    for (let i = start; i < cand.length; i++) { chosen.push(cand[i]); rec(i + 1, chosen); chosen.pop(); }
  };
  rec(0, []);
  if (!best) throw new Error("no voicing " + c + " " + lo + "-" + hi);
  return best;
}
function chord(key, bar, beat, dur, lo, hi, n, vel) {
  const v = voice(chordAt(bar, beat), vstate[key], lo, hi, n); vstate[key] = v;
  for (const p of v) add(key, bar, beat, dur, p, vel);
}
function sustained(key, bar, lo, hi, n, vel) {
  if (chordAt(bar, 0) === chordAt(bar, 2)) chord(key, bar, 0, 4, lo, hi, n, vel);
  else { chord(key, bar, 0, 2, lo, hi, n, vel); chord(key, bar, 2, 2, lo, hi, n, vel - 3); }
}

// mono override lines are tracked so accidental overlaps can be cleaned later
function line(keys, bar, phrase, vel = 90) {
  for (const [k, oct = 0, dv = 0] of keys) for (const [b, d, p] of phrase) {
    const accent = b % 4 === 0 ? 5 : (b % 1 === 0 ? 1 : -3);
    const arch = 7 * Math.sin(Math.PI * Math.min(b, 7.9) / 8);
    add(k, bar, b, d, p + 12 * oct, vel + dv + accent + arch);
  }
}
function lowRoot(pc) { return 33 + (((pc - 9) % 12 + 12) % 12); } // A1..G#2

function bass(bar, style, vel = 100, withTuba = true) {
  for (const half of [0, 2]) {
    const c = chordAt(bar, half), pcs = pcsOf(c), bp = bassPc(c);
    const r = lowRoot(bp);
    let nextC;
    if (half === 0) nextC = chordAt(bar, 2);
    else nextC = bar < 64 ? chordAt(bar + 1, 0) : c;
    const nrp = lowRoot(bassPc(nextC));
    const fifth = pcs[2];
    const f = 40 + (((fifth - 40) % 12 + 12) % 12); // E2..D#3
    const third = pcs[1];
    const t3 = 36 + (((third - 36) % 12 + 12) % 12); // C2..B2
    if (style === "galop") {
      add("contrabasses", bar, half, 1.4, r, vel);
      if (half === 0) add("contrabasses", bar, 1.5, .45, r + 12 <= 47 ? r + 12 : (r + 7 <= 47 ? r + 7 : r), vel - 18);
      else {
        let approach = nrp;
        if (bassPc(nextC) !== bp) {
          // stepwise approach from the previous bass pitch
          const prev = r;
          if (Math.abs(nrp - prev) <= 2) approach = r + 12;
          else approach = nrp + (prev > nrp ? 2 : -2);
          if (approach < 33) approach += 12;
          if (approach > 47) approach -= 12;
          // use diatonic pitch where possible
          const scale = bar >= 19 && bar <= 29 ? SCALES.Fmaj : (bar >= 31 && bar <= 34 ? SCALES.Amin : SCALES.Amaj);
          if (!scale.includes(approach % 12) && !pcs.includes(approach % 12)) approach = f;
        } else approach = f;
        add("contrabasses", bar, 3.5, .45, approach, vel - 15);
      }
      if (withTuba) {
        let tp = half === 0 || c.includes("/") ? r + 12 : (bar % 2 === 0 ? f : r + 12);
        if (tp > 50) tp -= 12;
        add("tuba", bar, half, 1.75, tp, vel - 7);
      }
    } else if (style === "sustain") {
      if (half === 0 && chordAt(bar, 0) === chordAt(bar, 2)) {
        add("contrabasses", bar, 0, 4, r, vel);
        if (withTuba) add("tuba", bar, 0, 4, r + 12, vel - 12);
      } else {
        add("contrabasses", bar, half, 2, r, vel - (half ? 3 : 0));
        if (withTuba) add("tuba", bar, half, 2, r + 12, vel - 12);
      }
    } else if (style === "walk") {
      add("contrabasses", bar, half, 1.2, r, vel);
      const second = half === 0 ? (t3 <= 45 ? t3 : t3 - 12 >= 31 ? t3 - 12 : t3) : (f <= 47 ? f : f - 12);
      add("contrabasses", bar, half + 1.25, .7, second, vel - 12);
      if (withTuba) add("tuba", bar, half, 1.8, r + 12, vel - 8);
    } else if (style === "drive") {
      add("contrabasses", bar, half, .7, r, vel);
      add("contrabasses", bar, half + .75, .25, r, vel - 16);
      add("contrabasses", bar, half + 1, .95, half === 0 ? r : (f <= 47 ? f : f - 12), vel - 7);
      if (withTuba) add("tuba", bar, half, 1.9, r + 12, vel - 5);
    }
  }
}
function offbeats(key, bar, vel, lo = 45, hi = 57, pattern = "24") {
  const beats = pattern === "24" ? [1, 3] : [1, 2.5, 3.5];
  for (const b of beats) chord(key, bar, b, .45, lo, hi, 3, vel - (b % 1 ? 6 : 0));
}
function harp(bar, vel = 64, sparse = false) {
  for (const half of [0, 2]) {
    if (sparse && half === 2 && bar % 2 === 0) continue;
    const pcs = pcsOf(chordAt(bar, half));
    const r = 36 + (((pcs[0] - 36) % 12 + 12) % 12);
    const seq = sparse ? [r, r + 7, r + 12] : [r, r + 7, r + 12, r + 12 + ((pcs[1] - pcs[0] + 12) % 12)];
    seq.forEach((p, i) => add("harp", bar, half + i * (sparse ? .75 : .5), 1, p, vel - i * 3));
  }
}
function timp(bar, style, vel = 86) {
  const T = { 9:45, 4:40, 2:38, 11:47, 7:43, 5:41, 0:36, 6:42, 1:37, 10:46 };
  const p0 = T[pcsOf(chordAt(bar, 0))[0]] || 45;
  const p2 = T[pcsOf(chordAt(bar, 2))[0]] || p0;
  if (style === "accent") {
    add("timpani", bar, 0, .7, p0, vel);
    if (bar % 4 === 2) add("timpani", bar, 3.5, .3, p2, vel - 16);
  } else if (style === "march") {
    add("timpani", bar, 0, .6, p0, vel);
    add("timpani", bar, 2, .6, p2, vel - 12);
  } else if (style === "roll") {
    for (let b = 0; b < 4; b += .25) add("timpani", bar, b, .25, p0, vel - 24 + b * 6);
  }
}

const HORN = [["horns", 0], ["cellos", -1, -5]];
const sections = [
 {name:"Intro (low runner pulse)",start:1,bars:2,units:[]},
 {name:"A (hook: horns over low cellos)",start:3,bars:16,units:[]},
 {name:"B (F-major sleigh song: cello and English horn dialogue)",start:19,bars:12,units:[]},
 {name:"C (A-minor shadow into F-sharp-minor fugato)",start:31,bars:10,units:[]},
 {name:"A' (return with clarinet countermelody and low-brass climax)",start:41,bars:16,units:[]},
 {name:"Coda (stretto, luftpause, final cadence)",start:57,bars:8,units:[]},
];
const score = [];
function U(ch, mel, lead, counters = []) { score.push({ch, mel: mel ? L(mel) : null, lead, counters}); }
// counter tuple: [track, notation, velocity]
const K = (key, s, vel = 76) => [key, L(s, true), vel];


// ---------- Intro 1–2 ----------
U(["A",["D","E"]], "R:1 E3:.75 C#3:.25 E3:.5 F#3:.5 R:1 | A3:1 F#3:.5 D3:.5 E3:1.5 R:.5", [["bassoons"]]);

// ---------- A 3–18 ----------
U(["A",["D","E"]], "E4:.75 C#4:.25 E4:.5 F#4:.5 A4:1.5 B4:.5 | A4:1 F#4:.5 D4:.5 E4:1.5 R:.5", HORN, [K("bassoons","R:6.5 B2:.5 E3:1",70)]);
U(["F#m",["E7","A"]], "C#4:.75 A3:.25 C#4:.5 D4:.5 F#4:1.5 E4:.5 | D4:1 B3:.5 G#3:.5 A3:1.5 R:.5", HORN, [K("bassoons","F#3:1.5 C#3:.5 F#3:1 A3:1 | G#3:1.5 E3:.5 C#3:1.5 R:.5",70)]);
U([["A","A/C#"],["Bm","E7"]], "E4:.75 C#4:.25 E4:.5 F#4:.5 A4:1.5 B4:.5 | A4:1 F#4:.5 D4:.5 B3:1 G#3:1", HORN, [K("bassoons","C#3:2 A2:1 C#3:1 | D3:1.5 B2:.5 D3:1 E3:1",72)]);
U([["A","A/C#"],["D","A"]], "E4:.75 C#4:.25 E4:.5 F#4:.5 A4:1.5 B4:.5 | A4:1 F#4:.5 D4:.5 C#4:1.5 R:.5", HORN, [K("englishHorn","R:4 A3:1.5 F#3:.5 E3:1 A3:1",70)]);
U([["E","E/G#"],["F#m","E7"]], "B3:.75 G#3:.25 B3:.5 C#4:.5 E4:1.5 F#4:.5 | E4:1 C#4:.5 A3:.5 B3:1.5 R:.5", HORN, [K("clarinets","G#3:1 B3:1 G#3:1 E3:1 | F#3:1 A3:1 G#3:1.5 R:.5",72)]);
U([["D","Dm"],["E7","A"]], "F#4:.75 D4:.25 F#4:.5 E4:.5 F4:1.5 A4:.5 | E4:1 D4:.5 B3:.5 A3:1.5 R:.5", HORN, [K("englishHorn","F#3:1 A3:1 F3:1 A3:1 | G#3:1.5 E3:.5 C#4:1.5 R:.5",70)]);
U([["F#m","D"],["Bm","E7"]], "C#4:.75 A3:.25 C#4:.5 D4:.5 F#4:1.5 A4:.5 | F#4:1 D4:.5 B3:.5 E4:1.5 R:.5", HORN, [K("clarinets","C#4:1.5 A3:.5 A3:1 F#3:1 | F#3:1.5 D3:.5 G#3:1 B3:1",72)]);
U([["A","F"],["C7","C7"]], "E4:.75 C#4:.25 E4:.5 F#4:.5 A4:1.5 G4:.5 | F4:1 E4:.5 C4:.5 Bb3:1 G3:.75 R:.25", HORN, [K("clarinets","C#4:2 C4:1 A3:1 | Bb3:1.5 G3:.5 E3:2",72)]);

// ---------- B 19–30 ----------
U([["F","Dm"],["Bb","C7"]], "C4:.75 A3:.25 C4:.5 D4:.5 F4:1.5 G4:.5 | F4:1 D4:.5 Bb3:.5 C4:1.5 R:.5", [["cellos",0,4]], [K("englishHorn","R:6.5 C4:.5 Bb3:.5 G3:.5",70)]);
U([["Bb","Dm"],["C7","F"]], "D4:.75 Bb3:.25 D4:.5 E4:.5 F4:1.5 D4:.5 | E4:1 C4:.5 Bb3:.5 A3:1 R:1", [["cellos",0,4]], [K("bassoons","F3:2 D3:1 F3:1 | G3:1 E3:1 F3:1.5 R:.5",64),K("englishHorn","R:7 G3:.25 A3:.25 C4:.5",62)]);
U([["Am","D7"],["Gm7","C7"]], "C4:.75 A3:.25 C4:.5 D4:.5 F#4:1.5 A4:.5 | G4:1 D4:.5 Bb3:.5 C4:1.5 R:.5", [["cellos",0,4]], [K("englishHorn","E3:1.5 A3:.5 A3:1 D4:1 | D4:1 Bb3:1 G3:1.5 R:.5",68)]);
U([["Bb","Bbm"],["F/A","F"]], "D4:.75 Bb3:.25 D4:.5 Eb4:.5 Db4:1 Bb3:.5 Db4:.5 | C4:1 A3:.5 Bb3:.5 C4:1.5 R:.5", [["englishHorn",0,2]], [K("cellos","F3:1.5 D3:.5 F3:1 Db3:1 | C3:1 F3:1 A3:1.5 G3:.5",70)]);
U([["F","Am"],["Bb","D7"]], "C4:.75 A3:.25 C4:.5 D4:.5 F4:1.5 G4:.5 | F4:1 D4:.5 Bb3:.5 A3:1.5 R:.5", [["cellos",0,4]], [K("clarinets","F3:1 A3:1 E3:1 A3:.5 G3:.5 | F3:1 D3:1 F#3:2",64)]);
U([["Dm","F"],["Bdim","E7"]], "D4:.75 A3:.25 D4:.5 E4:.5 F4:1.5 C4:.5 | F4:1 D4:.5 B3:.5 G#3:1.5 R:.5", [["cellos",0,4]], [K("clarinets","A3:2 F3:1 A3:1 | F3:1 D3:1 E3:2",64)]);

// ---------- C 31–40 ----------
U(["Am",["Dm","E7"]], "E3:.75 C3:.25 E3:.5 F3:.5 A3:1.5 B3:.5 | A3:1 F3:.5 D3:.5 E3:1.5 R:.5", [["cellos"],["bassoons",0,-3]]);
U([["F","Dm"],["E7","Am"]], "C4:.75 A3:.25 C4:.5 D4:.5 F4:1.5 D4:.5 | E4:1 D4:.5 B3:.5 A3:1.5 R:.5", [["violas"]], [K("bassoons","F3:1.5 C3:.5 D3:1 F3:1 | E3:1 D3:1 C3:1.5 R:.5",74)]);
U([["F#m","A/E"],["Bm","C#7"]], "C#4:.75 A3:.25 C#4:.5 D4:.5 E4:1.5 F#4:.5 | F#4:1 D4:.5 B3:.5 C#4:1 F4:.75 R:.25", [["englishHorn"],["cellos",-1,-6]], [K("bassoons","F#3:1.5 C#3:.5 E3:1 C#3:1 | D3:1 B2:1 C#3:1 G#2:1",76)]);
U([["F#m","D"],["Bm","C#"]], "C#4:.75 A3:.25 C#4:.5 D4:.5 F#4:1.5 A4:.5 | F#4:1 D4:.5 B3:.5 C#4:1 G#3:1", [["horns"]], [K("violas","R:1 C#4:.75 A3:.25 C#4:1 A3:.5 F#3:.5 | R:1 F#3:.75 D3:.25 C#3:.75 F3:.25 G#3:1",78), K("bassoons","A2:1.5 C#3:.5 A2:2 | B2:1 D3:1 C#3:2",76)]);
U([["Dm","E"],"E7"], "F4:.75 D4:.25 F4:.5 G4:.5 G#4:1.5 B4:.5 | B4:.5 A4:.5 G#4:.5 F#4:.5 G#4:1.5 R:.5", [["horns"],["cellos",-1,-3]], [K("trombones","A2:2 B2:2 | D3:1 B2:1 E3:1.5 G#3:.5",84)]);

// ---------- A′ 41–56 ----------
U([["F#m","D"],["Bm","E7"]], "E4:.75 C#4:.25 E4:.5 F#4:.5 A4:1.5 B4:.5 | A4:1 F#4:.5 D4:.5 B3:1.5 R:.5", [["horns"],["cellos",-1,-3]], [K("clarinets","R:1 C#4:.5 F#3:1 A3:.5 F#3:.5 A3:.5 | R:1 D3:.5 F#3:1 D3:.5 G#3:1",80)]);
U([["A/C#","F#m"],["D","A"]], "E4:.75 C#4:.25 E4:.5 F#4:.5 A4:1.5 B4:.5 | A4:1 F#4:.5 D4:.5 E4:.75 F#4:.25 E4:.5 C#4:.5", [["horns"],["cellos",-1,-3]], [K("clarinets","E3:.5 A3:1 E3:.5 C#4:1 A3:1 | A3:1 F#3:1 R:.5 E3:.5 A3:1",76),K("englishHorn","R:6 B3:.5 A3:1.5",72)]);

U([["D","Dm"],["A/E","A"]], "F#4:.75 D4:.25 F#4:.5 A4:.5 F4:1.5 A4:.5 | A4:1 E4:.5 C#4:.5 E4:1.5 R:.5", [["horns"],["cellos",-1,-3]], [K("clarinets","D3:.5 A3:1 F#3:.5 A3:1 F3:1 | E3:.5 A3:1 E3:.5 C#4:1.5 R:.5",76)]);
U([["C#m","E7"],["C#m","F#7"]], "B3:.75 G#3:.25 B3:.5 C#4:.5 E4:1.5 F#4:.5 | G#4:1 E4:.5 C#4:.5 A#3:1.5 R:.5", [["horns"],["cellos",-1,-3]], [K("clarinets","R:1 E3:.5 G#3:1 E3:.5 D3:1 | E3:1 G#3:1 R:.5 C#4:.5 F#3:1",76)]);
U([["E","E/G#"],["A","C#7"]], "B3:.75 G#3:.25 B3:.5 C#4:.5 E4:1.5 F#4:.5 | E4:1 C#4:.5 A3:.5 G#3:1.5 R:.5", [["cellos"],["englishHorn",0,-8]], [K("bassoons","B2:.5 E3:1 B2:.5 G#3:1 E3:1 | E3:1 C#3:1 G#2:1.5 R:.5",74)]);
U([["F#m","Dmaj7"],["Bm","E7"]], "A3:.75 F#3:.25 A3:.5 B3:.5 D4:1.5 E4:.5 | F#4:1 D4:.5 B3:.5 E4:1 F#4:.5 G#4:.5", [["cellos"],["englishHorn",0,-8]], [K("bassoons","F#2:1 C#3:1 D3:1 F#3:1 | D3:1 F#3:1 E3:1 D3:1",72)]);
U([["F#m","A/C#"],["D","E7"]], "E4:.75 C#4:.25 E4:.5 F#4:.5 A4:1.5 B4:.5 | A4:1 F#4:.5 D4:.5 G#4:1.5 R:.5", [["horns"],["cellos",-1,-3],["trombones",-1,-6]], [K("clarinets","F#3:.5 A3:1 F#3:.5 E3:.5 A3:1.5 | A3:.5 D4:1 A3:.5 B3:1 G#3:1",78),K("bassoons","F#2:1.5 A2:.5 C#3:1 E3:1 | D3:1 F#3:1 E3:1 D3:1",80)]);
U([["A","A/C#"],["Bm","E7"]], "E4:.75 C#4:.25 E4:.5 F#4:.5 A4:1.5 B4:.5 | A4:1 F#4:.5 D4:.5 E4:1 G#4:.5 B4:.5", [["horns"],["cellos",-1,-3],["trombones",-1,-6]], [K("clarinets","E3:.5 A3:1.5 E3:.5 A3:1.5 | F#3:1 D3:1 R:.5 D3:.5 G#3:1",76),K("bassoons","C#3:2 E3:1 C#3:1 | D3:1 F#3:1 E3:1 D3:1",80)]);

// ---------- Coda 57–64 ----------
U(["A","D"], "E4:.75 C#4:.25 E4:.5 F#4:.5 A4:1.5 B4:.5 | A4:1 F#4:.5 D4:.5 F#4:.75 D4:.25 F#4:1", [["horns"],["trombones",-1,-5]], [K("cellos","R:1 E3:.75 C#3:.25 E3:.5 F#3:.5 A3:1 | R:1 A3:1 F#3:.5 D3:.5 F#3:1",92)]);
U([["F#m","D"],"E"], "E4:.75 C#4:.25 E4:.5 F#4:.5 A4:1.5 B4:.5 | G#4:.75 E4:.25 G#4:.5 A4:.5 B4:1 A4:.5 G#4:.5", [["horns"],["trombones",-1,-5]], [K("cellos","R:1 E3:.75 C#3:.25 E3:.5 F#3:.5 A3:1 | R:1 G#3:.75 E3:.25 G#3:.5 B3:1.5",94)]);
U([["D","E7"],"E7"], "F#4:.75 D4:.25 A4:1 G#4:1.5 R:4.5", [["horns"],["trombones",-1,-5]], [K("cellos","D3:2 B2:1.5 R:4.5",94)]);
U(["A","A"], null, []);



if (score.length !== 32) throw new Error("expected 32 units, got " + score.length);
score.forEach((u, i) => setChords(1 + i * 2, u.ch));

score.forEach((u, i) => {
  const bar = 1 + i * 2;
  if (u.mel) line(u.lead, bar, u.mel, 92);
  for (const [k, ph, v] of u.counters) line([[k]], bar, ph, v);
});

for (let b = 1; b <= 61; b++) {
  if (b <= 2) {
    bass(b, "sustain", 88, true);
    timp(b, "accent", 74);
  } else if (b <= 10) {
    bass(b, "galop", 100);
    offbeats("pizzicato", b, 72, 45, 57);
    offbeats("violas", b, 68, 48, 59);
    sustained("slowStrings", b, 41, 53, 3, 64);
    if (b <= 4 || b % 2 === 1) timp(b, "accent", 78);
  } else if (b <= 18) {
    bass(b, "galop", 104);
    offbeats("pizzicato", b, 74, 45, 57);
    sustained("slowStrings", b, 43, 57, 3, 72);
    sustained("violas", b, 50, 60, 2, 64);
    if (b % 2 === 1) harp(b, 60, true);
    timp(b, "accent", 84);
    if (b === 11 || b === 15 || b === 18) sustained("trombones", b, 40, 53, 2, 78);
  } else if (b <= 26) {
    bass(b, "sustain", 84, false);
    sustained("slowStrings", b, 41, 54, 3, 62);
    if (b <= 24) harp(b, 58, true);
    else if (b % 2 === 1) offbeats("pizzicato", b, 52, 45, 55);
  } else if (b <= 30) {
    bass(b, "sustain", 82, b >= 29);
    const chorale = {
      27: {h:[[0,53],[0,57],[2,52],[2,57]], b:[[0,41],[0,48],[2,45],[2,48]]},
      28: {h:[[0,50],[0,53],[2,50],[2,54]], b:[[0,46],[0,53],[2,45],[2,54]]},
      29: {h:[[0,50],[0,53],[2,48],[2,53]], b:[[0,45],[0,50],[2,45],[2,48]]},
      30: {h:[[0,50],[0,53],[2,47],[2,52]], b:[[0,47],[0,50],[2,44],[2,50]]}
    }[b];
    for(const [key,arr,v] of [["horns",chorale.h,58],["bassoons",chorale.b,55]])
      for(const [bt,p] of arr) add(key,b,bt,2,p,v-(bt?3:0));
    sustained("slowStrings", b, 41, 53, 3, 60);
  } else if (b <= 34) {
    bass(b, "walk", 88, false);
    if (b >= 33) sustained("slowStrings", b, 40, 52, 3, 58);
  } else if (b <= 36) {
    bass(b, "walk", 94, true);
    sustained("slowStrings", b, 40, 54, 3, 64);
    timp(b, "accent", 76);
  } else if (b <= 38) {
    bass(b, "drive", 100, true);
    sustained("trombones", b, 40, 53, 2, 80);
    timp(b, "march", 84);
  } else if (b <= 40) {
    bass(b, "drive", 108, true);
    sustained("slowStrings", b, 40, 56, 3, 78);
    offbeats("violas", b, 78, 48, 60);
    timp(b, b === 40 ? "roll" : "march", b === 40 ? 100 : 90);
  } else if (b <= 48) {
    bass(b, "galop", 106);
    offbeats("pizzicato", b, 74, 45, 57, b % 2 ? "24" : "sync");
    offbeats("violas", b, 70, 48, 59);
    sustained("slowStrings", b, 41, 55, 3, 74);
    timp(b, "accent", 88);
    if (b % 2 === 1) sustained("trombones", b, 40, 53, 2, 80);
    if (b >= 45) sustained("bassoons", b, 40, 52, 2, 70);
  } else if (b <= 52) {
    bass(b, "walk", 92, false);
    offbeats("pizzicato", b, 60, 45, 57);
    harp(b, 58, true);
    if(b >= 51) sustained("violas", b, 48, 59, 2, 54 + (b-51)*6);
  } else if (b <= 56) {
    bass(b, "drive", 110);
    offbeats("violas", b, 76, 48, 60);
    offbeats("pizzicato", b, 72, 45, 57);
    sustained("slowStrings", b, 41, 55, 3, 78);
    timp(b, "march", 94);
  } else if (b <= 61) {
    bass(b, "drive", 110);
    offbeats("violas", b, 78, 48, 60);
    sustained("slowStrings", b, 41, 55, 3, 80);
    timp(b, "march", 96);
    if (b >= 59) sustained("bassoons", b, 38, 50, 2, 82);
  }
}

// Cut everything at the end of the dominant in bar 61; bar 62 is a luftpause
// with only a short, quiet timpani pickup leading into the final cadence.
const cut = tick(61, 3.5);
for (let i = notes.length - 1; i >= 0; i--) {
  const n = notes[i];
  if (n.tick >= cut) notes.splice(i, 1);
  else if (n.tick + n.duration > cut) n.duration = cut - n.tick - 8;
}
for (const [beat, v] of [[3, 58], [3.25, 66], [3.5, 76], [3.75, 86]]) add("timpani", 62, beat, .25, 40, v);

// Final cadence: broad attack, then a quieter sustained choir.
add("contrabasses", 63, 0, 7.5, 33, 110);
add("tuba", 63, 0, 7.5, 45, 104);
add("trombones", 63, 0, 7.25, 52, 94);
add("trombones", 63, 0, 7.25, 45, 90);
add("horns", 63, 0, 7.25, 57, 96);
add("horns", 63, 0, 7.25, 61, 90);
add("horns", 63, 0, 7.25, 69, 94);
add("cellos", 63, 0, 7.5, 45, 98);
add("cellos", 63, 0, 7.5, 57, 94);
add("slowStrings", 63, 0, 7.75, 40, 76);
add("slowStrings", 63, 0, 7.75, 49, 74);
add("slowStrings", 63, 0, 7.75, 57, 74);
add("bassoons", 63, 0, 7, 45, 82);
add("timpani", 63, 0, 1.5, 45, 102);
for (let j = 0; j < 8; j++) add("timpani", 64, j * .25, .25, 45, 70 - j * 5);

// Final resonance: low broken chord, deliberately below the horn line.
[45,52,57,61,64].forEach((p,i)=>add("harp",63,i*.25,2-i*.25,p,70-i*3));

// Phrase and section dynamics.
function dyn(bar) {
  if (bar <= 2) return -14 + (bar - 1) * 4;
  if (bar <= 10) return -5 + (bar - 3) * .4;
  if (bar <= 18) return 0;
  if (bar <= 30) return bar <= 24 ? -16 + (bar - 19) * 1.2 : -10 - (bar - 25) * 1.3;
  if (bar <= 40) return -12 + (bar - 31) * 2.2;
  if (bar <= 48) return 2;
  if (bar <= 52) return -9 + (bar - 49) * 1.5;
  if (bar <= 56) return 6;
  return 7;
}
for (const n of notes) {
  const bar = Math.floor(n.tick / TPB) + 1;
  if (bar <= 61) n.velocity += dyn(bar);
  // soften the highest horn tones, which were the brightest part of iteration 1
  if (n.key === "horns" && n.pitch >= 69) n.velocity -= 7;
  n.velocity = Math.max(20, Math.min(124, Math.round(n.velocity)));
}

for(const n of notes){
 const bar=Math.floor(n.tick/TPB)+1;
 if(n.key==="contrabasses" && bar>=3 && bar<=61 && n.duration>PPQ && n.duration<PPQ*1.5) n.duration+=36;
}
// Final articulation and balance: keep answers behind the lead,
// accent the two-beat galop, and taper the final chord.
for(const n of notes){
 const bar=Math.floor(n.tick/TPB)+1;
 const beat=(n.tick%TPB)/PPQ;
 if(bar<=61){
   if((n.key==="pizzicato"||n.key==="violas") && n.duration<PPQ*.5){
      n.velocity += beat===3 ? -3 : 2;
      n.duration=Math.max(60,Math.round(n.duration*.88));
   }
   if(n.key==="contrabasses" && (beat===0||beat===2)) n.velocity += 2;
   if((n.key==="clarinets"||n.key==="englishHorn") && bar>=41 && bar<=56) n.velocity-=3;
   // Written breath: ease off at the end of each four-bar group.
   if((bar-2)%4===0 && beat>=2 && bar!==40) n.velocity-=3;
   if(bar===40 && beat>=2) n.velocity+=3;
   if(bar>=57 && bar<=60) n.velocity += (bar-57);
 }
 n.velocity=Math.max(20,Math.min(124,Math.round(n.velocity)));
}

// Tie common tones in sustained string pads into longer legato notes.
{
  const pads = notes.filter(n => n.key === "slowStrings").sort((a,b) => a.tick-b.tick);
  const removed = new Set();
  const last = new Map();
  for (const n of pads) {
    const prev = last.get(n.pitch);
    const bar = Math.floor(n.tick/TPB)+1;
    if (prev && bar !== 63 && prev.tick + prev.duration >= n.tick - 16 && prev.tick < n.tick &&
        n.tick - prev.tick < 8*PPQ) {
      prev.duration = n.tick + n.duration - prev.tick;
      removed.add(n);
    } else last.set(n.pitch,n);
  }
  for (let i=notes.length-1;i>=0;i--) if(removed.has(notes[i])) notes.splice(i,1);
}

// Clean same-pitch overlaps within a track so MIDI note-offs remain unambiguous.
notes.sort((a, b) => a.tick - b.tick || a.pitch - b.pitch);
for (let i = 0; i < notes.length; i++) {
  const a = notes[i]; if (!a) continue;
  for (let j = i + 1; j < notes.length && notes[j] && notes[j].tick < a.tick + a.duration; j++) {
    const b = notes[j];
    if (a.key === b.key && a.pitch === b.pitch) {
      if (a.tick === b.tick) { notes.splice(j--, 1); continue; }
      a.duration = b.tick - a.tick;
    }
  }
}
const RANGES = {
  bassoons:[34,66], clarinets:[50,65], englishHorn:[52,69], horns:[41,71], trombones:[40,62],
  tuba:[33,56], timpani:[36,50], harp:[36,64], pizzicato:[40,62], violas:[48,65],
  slowStrings:[36,60], cellos:[36,71], contrabasses:[28,52]
};
const problems = [];
for (const n of notes) {
  const [lo, hi] = RANGES[n.key];
  if (n.pitch < lo || n.pitch > hi) problems.push(n.key + " bar " + (Math.floor(n.tick / TPB) + 1) + " pitch " + n.pitch);
}
if (problems.length) throw new Error("range problems:\n" + [...new Set(problems)].join("\n"));

const totalBars = 64;
const spec = { bpm:152, key:"A major", mood:"galloping A-major orchestral galop: horn hook over low cellos, F-major woodwind and cello dialogue, A-minor shadow and F-sharp-minor fugato, stretto coda", sections: sections.map((s) => ({...s, lead:[["horns"]]})) };
// default output for iteration 2 handled below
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
  schemaVersion: 1, id: "proj_galop_" + which, revision: 3, name: TITLE, ppq: PPQ, format: 1, tracks, notes: outNotes, ccs,
  pitchBends: [], channelPressure: [], polyPressure: [], programs,
  tempos: [{ tick: 0, microPerQuarter: Math.round(60000000 / spec.bpm) }], timeSigs: [{ tick: 0, numerator: 4, denominator: 4 }], raw: [], endTick,
  selection: { noteIds: [] }, loop: { enabled: false, startTick: 0, endTick },
  meta: { owner: "agent", key: spec.key, style: "classical", draft: which, iteration: 3, descriptors: { style: "classical", mood: spec.mood }, sections: spec.sections.map((s) => ({ name: s.name, startBar: s.start, bars: s.bars })) },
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
