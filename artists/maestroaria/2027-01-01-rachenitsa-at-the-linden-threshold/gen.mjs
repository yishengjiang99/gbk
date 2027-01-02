#!/usr/bin/env node
// Maestro Aria — Rachenitsa at the Linden Threshold. Usage: LINDEN_REV=r2 node gen.mjs d1 [outDir] (current iteration 2)
import { mkdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const SLUG = "rachenitsa-at-the-linden-threshold";
const TITLE = "Rachenitsa at the Linden Threshold";
const which = process.argv[2] || "d1";
const OUT = process.argv[3] || "/workspace/maestro-wip/" + SLUG + "/drafts/" + which;
const PPQ = 480, E8 = 240, BAR = 7, TPB = BAR * E8;
const mod = (a, n = 12) => ((a % n) + n) % n;
let seed = { d1: 101, d2: 202, d3: 303 }[which] || 7;
const rnd = () => { seed |= 0; seed = seed + 0x6d2b79f5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };

const PC = { C:0, D:2, E:4, F:5, G:7, A:9, B:11 };
const NAMES = ["C","Db","D","Eb","E","F","F#","G","Ab","A","Bb","B"];
const nm = p => NAMES[mod(p)] + (Math.floor(p / 12) - 1);
const MODES = {
  c:   { t: 60, s:[0,2,4,6,7,9,11], name:"C Lydian" },
  ab:  { t: 56, s:[0,2,4,5,7,9,11], name:"A-flat major" },
  eb:  { t: 63, s:[0,2,4,6,7,9,11], name:"E-flat Lydian" },
  cm:  { t: 60, s:[0,2,3,5,7,9,10], name:"C Dorian" },
  f:   { t: 53, s:[0,2,4,5,7,9,10], name:"F Mixolydian" },
  a:   { t: 57, s:[0,2,4,5,7,9,11], name:"A major" },
  dm:  { t: 62, s:[0,2,3,5,7,9,10], name:"D Dorian" },
  bb:  { t: 58, s:[0,2,4,5,7,9,11], name:"B-flat major" },
  g:   { t: 55, s:[0,2,4,6,7,9,11], name:"G Lydian" },
};
const CL = MODES.c.s;
function degree(p, mode = MODES.c) {
  const rel = p - mode.t;
  // nearest scale tone at or below
  for (let alt = 0; alt < 12; alt++) {
    const x = rel - alt, oct = Math.floor(x / 12), idx = mode.s.indexOf(mod(x));
    if (idx >= 0) return { d: oct * 7 + idx, alt };
  }
}
function fromDeg(d, mode = MODES.c) { return mode.t + 12 * Math.floor(d / 7) + mode.s[mod(d, 7)]; }

// Each note: [eighth position, duration in eighths, MIDI pitch]. "|" separates bars.
function parse(s) {
  const out = []; let t = 0;
  for (const tok of s.trim().split(/\s+/)) {
    if (tok === "|") { if (t !== 7) throw new Error("Bar line at " + t + " in: " + s); continue; }
    const [n, ds] = tok.split(":"); const d = Number(ds);
    if (n !== "-") {
      const m = n.match(/^([A-G])([#b]?)(\d)$/);
      if (!m) throw new Error("Bad note " + tok);
      out.push([t, d, 12 * (Number(m[3]) + 1) + PC[m[1]] + (m[2] === "#" ? 1 : m[2] === "b" ? -1 : 0)]);
    }
    t += d;
  }
  if (t !== 14) throw new Error("Phrase length " + t + " in: " + s);
  return out;
}
const show = p => p.map(([t,d,x]) => t + ":" + nm(x) + "(" + d + ")").join(" ");
const clone = p => p.map(n => [...n]);

// Chords: 1-7 diatonic; z = seventh; M = major; Z = dominant seventh;
// A slash followed by a degree gives an inversion. "+" splits a bar at eighth 4.
const QUAL = { "":[0,4,7], m:[0,3,7], "7":[0,4,7,10], m7:[0,3,7,10], maj7:[0,4,7,11], dim:[0,3,6], sus:[0,5,7] };
function chord(tok, modeName) {
  const mode = MODES[modeName];
  if (tok.startsWith("@")) {
    const m = tok.slice(1).match(/^([A-G][#b]?)(.*?)(?:\/([A-G][#b]?))?$/);
    const pc = s => mod(PC[s[0]] + (s[1] === "#" ? 1 : s[1] === "b" ? -1 : 0));
    const r = pc(m[1]); if (!QUAL[m[2]]) throw new Error("Bad chord " + tok);
    return { pcs: QUAL[m[2]].map(i => mod(r+i)), bass: m[3] ? pc(m[3]) : r, label: tok.slice(1) };
  }
  const [main, inv] = tok.split("/");
  const m = main.match(/^([1-7])(z|M|Z|m)?$/);
  if (!m) throw new Error("Bad chord " + tok);
  const d = Number(m[1]) - 1, kind = m[2] || "";
  let ps = [0,2,4].map(k => fromDeg(d+k, mode));
  if (kind === "z" || kind === "Z") ps.push(fromDeg(d+6, mode));
  if (kind === "M" || kind === "Z") { ps[1] = ps[0]+4; ps[2] = ps[0]+7; }
  if (kind === "Z") ps[3] = ps[0]+10;
  if (kind === "m") { ps[1] = ps[0]+3; ps[2] = ps[0]+7; }
  const pcs = ps.map(p => mod(p));
  const bass = inv ? mod(fromDeg(Number(inv)-1, mode)) : pcs[0];
  const iv = pcs.map(p => mod(p-pcs[0])).join(",");
  const q = ({ "0,4,7":"", "0,3,7":"m", "0,4,7,10":"7", "0,3,7,10":"m7", "0,4,7,11":"maj7", "0,3,6":"dim" })[iv] ?? "?";
  return { pcs, bass, label: NAMES[pcs[0]] + q + (bass !== pcs[0] ? "/" + NAMES[bass] : "") };
}

const DEFS = [
 ["bassoons","Bassoons",70,98,72,"harmony","#8d6e63"],
 ["clarinets","Clarinets",71,88,48,"harmony","#7986cb"],
 ["englishHorn","English Horn",69,84,58,"harmony","#a1887f"],
 ["horns","Horns",60,108,42,"harmony","#ffb74d"],
 ["trombones","Trombones",57,98,86,"harmony","#e57373"],
 ["tuba","Tuba",58,110,92,"bass","#b71c1c"],
 ["timpani","Timpani",47,96,64,"drums","#90a4ae"],
 ["harp","Harp",46,78,32,"harmony","#4db6ac"],
 ["pizzicato","Pizzicato",45,88,74,"harmony","#aed581"],
 ["violas","Violas",41,96,54,"harmony","#ba68c8"],
 ["slowStrings","Slow Strings",49,88,62,"harmony","#64b5f6"],
 ["cellos","Cellos",42,108,78,"harmony","#ff8a65"],
 ["contrabasses","Contrabasses",43,122,84,"bass","#5d4037"],
].map(([key,name,prog,vol,pan,role,color],i) => ({key,name,prog,vol,pan,role,color,ch:i<9?i:i+1,id:"trk_linden_"+which+"_"+i}));
const TK = Object.fromEntries(DEFS.map(d => [d.key,d]));

// Phrase variants are written against the original C-Lydian melody, then mapped into a mode.

const CUSTOM = {
 d1: {
  ho:  "G3:1 C4:1 E4:2 F#4:1 G4:1 E4:1 | G4:1 A4:1 G4:1 F#4:1 E4:1 D4:2",
  ho2: "G3:1 C4:1 E4:2 F#4:2 E4:1 | G4:2 F#4:1 E4:1 D4:1 C4:1 D4:1",
  hf:  "G3:1 C4:1 D4:1 E4:1 F#4:2 E4:1 | G4:2 F#4:1 E4:1 D4:2 -:1",
  hf2: "G3:1 C4:1 E4:2 F#4:2 E4:1 | G4:1 F#4:1 E4:1 D4:1 E4:1 D4:2",
  qf:  "A3:1 D4:1 E4:1 F#4:1 G4:2 F#4:1 | E4:2 D4:1 B3:1 C4:3",
  qf2: "A3:1 D4:1 F#4:2 G4:2 F#4:1 | E4:1 D4:1 C4:1 B3:1 C4:3",
  qo:  "A3:1 D4:1 F#4:1 E4:1 F#4:1 G4:1 F#4:1 | E4:2 D4:1 B3:1 C4:3",
  qo2: "A3:1 D4:1 F#4:2 G4:2 F#4:1 | E4:1 F#4:1 E4:1 D4:1 B3:1 C4:2",
  hof: "G3:1 C4:1 D4:1 E4:1 F#4:2 E4:1 | G4:1 A4:1 G4:1 F#4:1 E4:1 D4:2",
  hd:  "-:1 G3:1 C4:1 E4:1 F#4:2 E4:1 | G4:2 F#4:1 E4:1 D4:2 -:1",
  qd:  "-:1 A3:1 D4:1 F#4:2 G4:1 F#4:1 | E4:2 D4:1 B3:1 C4:3",
 },
 d2: {
  ho:  "G4:1 A4:1 G4:1 E4:1 C4:3 | D4:1 E4:1 F#4:2 E4:1 D4:1 -:1",
  ho2: "G4:2 F#4:1 E4:1 C4:3 | D4:1 E4:1 F#4:1 G4:1 F#4:1 D4:2",
  hf:  "G4:2 F#4:1 E4:1 D4:1 C4:2 | D4:1 E4:1 F#4:2 E4:1 D4:1 -:1",
  hf2: "G4:2 F#4:1 E4:1 C4:3 | D4:1 E4:1 F#4:1 E4:1 D4:1 E4:1 D4:1",
  qf:  "E4:2 D4:1 C4:1 B3:1 A3:2 | B3:1 D4:1 F#4:1 G4:1 E4:1 C4:2",
  qf2: "E4:2 D4:1 C4:1 A3:3 | B3:1 C4:1 D4:1 E4:1 G4:1 C4:2",
  qo:  "E4:1 F#4:1 E4:1 C4:1 A3:3 | B3:1 D4:1 G4:2 E4:1 C4:2",
  qo2: "E4:2 D4:1 C4:1 A3:3 | B3:1 D4:1 G4:1 A4:1 G4:1 C4:2",
  hof: "G4:1 A4:1 G4:1 F#4:1 E4:1 D4:1 C4:1 | D4:1 E4:1 F#4:2 E4:2 -:1",
  hd:  "-:1 G4:1 F#4:1 E4:1 C4:3 | D4:1 E4:1 F#4:2 E4:1 D4:1 -:1",
  qd:  "-:1 E4:1 D4:1 C4:1 A3:3 | B3:1 D4:1 G4:2 E4:1 C4:2",
 },
 d3: {
  ho:  "E4:2 F#4:1 E4:1 C4:1 G3:1 A3:1 | D4:3 F#4:1 E4:2 -:1",
  ho2: "E4:3 C4:1 G3:2 A3:1 | D4:2 E4:1 D4:1 F#4:1 E4:2",
  hf:  "E4:2 D4:1 C4:1 B3:1 G3:1 A3:1 | D4:3 F#4:1 E4:2 -:1",
  hf2: "E4:3 C4:1 G3:2 A3:1 | D4:2 E4:1 F#4:1 G4:1 F#4:1 E4:1",
  qo:  "F#4:2 G4:1 F#4:1 D4:1 A3:1 B3:1 | D4:2 B3:2 C4:3",
  qo2: "F#4:3 D4:1 A3:2 B3:1 | D4:2 B3:1 C4:1 D4:1 C4:2",
  qf:  "F#4:2 E4:1 D4:1 C4:1 A3:1 B3:1 | D4:2 B3:2 C4:3",
  qf2: "F#4:3 D4:1 B3:1 A3:1 B3:1 | E4:1 D4:1 C4:1 B3:1 C4:3",
  hof: "E4:2 D4:1 C4:1 G3:2 A3:1 | D4:2 E4:1 D4:1 F#4:1 E4:2",
  hd:  "-:1 E4:2 C4:1 G3:2 A3:1 | D4:3 F#4:1 E4:2 -:1",
  qd:  "-:1 F#4:2 D4:1 A3:2 B3:1 | D4:2 B3:2 C4:3",
 }
};

function build(cfg) {
  const H = parse(cfg.H), Q = parse(cfg.Q);
  const move = (x, steps) => { const q = degree(x); return fromDeg(q.d + steps) + q.alt; };

  function ornament(src, where = "first", dir = 1) {
    const p = clone(src);
    const candidates = p.map((n,i)=>i).filter(i => p[i][1] >= 2 && (where === "second" ? p[i][0] >= 7 : where === "first" ? p[i][0] < 7 : true));
    const i = candidates.length > 1 && where !== "last" ? candidates[where === "second" ? 0 : 1] : candidates[0];
    const j = where === "last" ? p.map((n,k)=>p[k][1]>=2?k:-1).filter(k=>k>=0).slice(-2)[0] : i;
    if (j === undefined) return p;
    const [t,d,x] = p[j];
    p.splice(j,1,[t,d-1,x],[t+d-1,.5,move(x,dir)],[t+d-.5,.5,x]);
    return p;
  }
  function fill(src, where = "first") {
    const p = clone(src);
    let choices = [];
    for (let i=0;i<p.length-1;i++) {
      const [t,d,x]=p[i], nx=p[i+1];
      const gap=nx[0]-(t+d);
      if (gap === 0 && Math.abs(degree(nx[2]).d-degree(x).d)>=2 && Math.abs(nx[2]-x)<=7 && d>=1) choices.push(i);
    }
    if (!choices.length) return p;
    let i = where === "second" ? (choices.find(k=>p[k][0]>=7) ?? choices[choices.length-1]) : choices[0];
    if (where === "middle") i = choices[Math.min(1,choices.length-1)];
    const [t,d,x]=p[i], nx=p[i+1];
    const step=Math.sign(nx[2]-x);
    // Approach the next note by a scale step.
    const passing=move(nx[2],-step);
    if (d>=2) p.splice(i,1,[t,d-1,x],[t+d-1,1,passing]);
    else p.splice(i,1,[t,.5,x],[t+.5,.5,passing]);
    return p;
  }
  function shift(src, steps) { return src.map(([t,d,x])=>[t,d,move(x,steps)]); }
  function displace(src) {
    // Delay the first attack by an eighth, preserving the rest of the phrase.
    const p=clone(src);
    if (p[0][1]>=2) { p[0][0]+=1; p[0][1]-=1; }
    else {
      p[0][0]+=.5; p[0][1]-=.5;
    }
    const i=p.findIndex(n=>n[0]>=7);
    if (i>0 && p[i][1]>=2) {
      const [t,d,x]=p[i];
      p.splice(i,1,[t,.5,move(x,1)],[t+.5,1,x],[t+1.5,d-1.5,x]);
      // join duplicate sustained notes
      const a=p[i+1], b=p[i+2];
      a[1]+=b[1]; p.splice(i+2,1);
    }
    return p;
  }
  function spliceCadence(src, base=Q) {
    return [...clone(src.filter(n=>n[0]<7)), ...clone(base.filter(n=>n[0]>=7))];
  }
  function broad(src) {
    const p=clone(src).filter(n=>n[0]<7);
    return [...p,[7,2,64],[9,1,62],[10,1,59],[11,3,60]];
  }
  const variants = {
    h: () => clone(H),
    q: () => clone(Q),
    ho: () => ornament(H,"first",-1),
    ho2: () => ornament(H,"second",1),
    hf: () => fill(H,"first"),
    hf2: () => fill(H,"second"),
    qo: () => ornament(Q,"second",-1),
    qo2: () => ornament(Q,"last",1),
    qf: () => fill(Q,"first"),
    qf2: () => fill(Q,"second"),
    hof: () => fill(ornament(H,"second",-1),"first"),
    hd: () => displace(H),
    qd: () => displace(Q),
    hc: () => spliceCadence(H,Q),
    qh: () => spliceCadence(Q,H),
    broad: () => broad(H),
  };
  for(const [k,v] of Object.entries(CUSTOM[which])) variants[k]=()=>parse(v);
  function get(v) {
    // v can be "hf+1" meaning fill, then shift up one scale degree.
    if (Array.isArray(v)) return v;
    const m=v.match(/^([a-z0-9]+?)(?:([+-]\d))?$/);
    if(!m || !variants[m[1]]) throw new Error("Unknown variant "+v);
    let p=variants[m[1]]();
    if(m[2]) p=shift(p,Number(m[2]));
    return p;
  }
  return {get,variants};
}

// L = lead tracks: [track, octave, velocity factor]
const lead = (...xs) => xs;
const HC = lead(["horns",0],["cellos",-1,.88]);
const CV = lead(["clarinets",0],["violas",0,.82]);
const VC = lead(["violas",0],["cellos",0,.9]);
const TROM = lead(["trombones",0],["cellos",-1,.78]);
const FULL = lead(["horns",0],["cellos",-1,.88],["violas",0,.72]);

function T(o={}) {
 return {
   bass:"dance", tuba:false, arp:null, pads:[], comp:[], timp:null, brass:null, counter:null,
   vel:84, leadVel:88, ...o
 };
}

const introTex=T({bass:"dance",tuba:true,pads:[["bassoons",43,55,2,62]],comp:[["pizzicato",45,57,2,"off",62]],vel:76});
const textures={
 d1:{
  intro:introTex,
  a:T({tuba:true,pads:[["slowStrings",41,55,2,60],["bassoons",43,55,2,59]],comp:[["pizzicato",45,57,2,"off",66],["violas",48,59,2,"pulse",61]],vel:86}),
  a2:T({tuba:true,pads:[["slowStrings",41,55,2,63]],comp:[["pizzicato",45,57,2,"off",68],["bassoons",43,55,2,"pulse",66]],arp:"low",timp:"light",vel:90,leadVel:93}),
  b:T({bass:"sway",pads:[["slowStrings",40,54,3,57]],comp:[["cellos",41,53,1,"sway",60]],arp:"flow",vel:67,leadVel:74}),
  b2:T({bass:"sway",pads:[["slowStrings",40,54,3,60],["bassoons",43,55,2,57]],arp:"flow",counter:"horns",vel:72,leadVel:78}),
  c:T({bass:"pulse",comp:[["pizzicato",43,55,2,"off",60]],vel:75,leadVel:80}),
  c2:T({bass:"drive",tuba:true,pads:[["slowStrings",40,54,2,65]],comp:[["pizzicato",45,57,2,"off",70]],timp:"drive",brass:[43,55,70],vel:88,leadVel:90}),
  ap:T({tuba:true,pads:[["slowStrings",41,55,2,66]],comp:[["pizzicato",45,57,2,"off",72],["bassoons",43,55,2,"pulse",68]],arp:"low",timp:"dance",brass:[41,53,69],counter:"clarinets",vel:96,leadVel:99}),
  apSoft:T({bass:"dance",pads:[["slowStrings",41,55,2,56]],arp:"low",counter:"englishHorn",vel:80,leadVel:83}),
  coda:T({tuba:true,pads:[["slowStrings",41,55,2,64]],comp:[["pizzicato",45,57,2,"off",68]],timp:"light",counter:"bassoons",vel:90,leadVel:96}),
 },
 d2:{
  intro:T({bass:"sway",pads:[["bassoons",43,55,2,57]],arp:"low",vel:66}),
  a:T({bass:"lilt",pads:[["slowStrings",41,55,2,57],["bassoons",43,55,2,55]],comp:[["pizzicato",45,57,2,"lilt",63],["cellos",41,53,1,"off",58]],arp:"low",vel:76,leadVel:84}),
  a2:T({bass:"lilt",tuba:true,pads:[["slowStrings",41,55,2,60]],comp:[["pizzicato",45,57,2,"lilt",66],["horns",45,56,2,"sway",63]],arp:"flow",timp:"light",vel:83,leadVel:89}),
  b:T({bass:"sway",pads:[["slowStrings",40,54,3,58]],arp:"flow",counter:"englishHorn",vel:65,leadVel:73}),
  b2:T({bass:"sway",pads:[["slowStrings",40,54,3,60],["trombones",41,53,2,54]],arp:"flow",counter:"bassoons",vel:72,leadVel:78}),
  c:T({bass:"pulse",comp:[["pizzicato",43,55,2,"off",61]],vel:74,leadVel:80}),
  c2:T({bass:"drive",tuba:true,pads:[["slowStrings",40,54,2,65]],comp:[["pizzicato",45,57,2,"off",68]],timp:"drive",vel:88,leadVel:91}),
  ap:T({bass:"lilt",tuba:true,pads:[["slowStrings",41,55,2,63]],comp:[["pizzicato",45,57,2,"lilt",68],["bassoons",43,55,2,"pulse",64]],arp:"flow",timp:"dance",brass:[41,53,65],counter:"englishHorn",vel:91,leadVel:96}),
  apSoft:T({bass:"lilt",pads:[["slowStrings",41,55,2,55]],arp:"low",counter:"cellos",vel:75,leadVel:81}),
  coda:T({bass:"sway",pads:[["slowStrings",41,55,2,57]],arp:"flow",vel:74,leadVel:82}),
 },
 d3:{
  intro:T({bass:"skew",tuba:true,comp:[["pizzicato",45,57,2,"off",65]],timp:"light",vel:79}),
  a:T({bass:"dance",tuba:true,pads:[["slowStrings",40,54,2,61],["bassoons",43,55,2,60]],comp:[["pizzicato",45,57,2,"skew",68],["violas",48,59,2,"pulse",63]],vel:89,leadVel:91}),
  a2:T({bass:"drive",tuba:true,pads:[["bassoons",43,55,2,63]],comp:[["pizzicato",45,57,2,"skew",70],["violas",48,59,2,"pulse",65]],arp:"low",timp:"dance",vel:92,leadVel:95}),
  b:T({bass:"sway",pads:[["slowStrings",40,54,3,57]],comp:[["horns",43,55,2,"sway",54]],arp:"flow",vel:66,leadVel:75}),
  b2:T({bass:"skew",pads:[["slowStrings",40,54,2,59]],comp:[["pizzicato",45,57,2,"skew",61]],arp:"flow",counter:"englishHorn",vel:73,leadVel:80}),
  c:T({bass:"pulse",comp:[["pizzicato",43,55,2,"off",61]],pads:[["bassoons",41,53,2,57]],vel:78,leadVel:82}),
  c2:T({bass:"drive",tuba:true,pads:[["slowStrings",40,54,2,65]],comp:[["violas",48,59,2,"skew",70]],timp:"drive",counter:"clarinets",vel:92,leadVel:94}),
  ap:T({bass:"drive",tuba:true,pads:[["slowStrings",41,55,2,65]],comp:[["pizzicato",45,57,2,"skew",71],["bassoons",43,55,2,"pulse",68]],arp:"low",timp:"dance",counter:"clarinets",vel:97,leadVel:100}),
  apSoft:T({bass:"skew",pads:[["slowStrings",41,55,2,55]],comp:[["pizzicato",45,57,2,"off",59]],counter:"englishHorn",vel:78,leadVel:82}),
  coda:T({bass:"skew",tuba:true,pads:[["slowStrings",41,55,2,62]],comp:[["pizzicato",45,57,2,"off",66]],timp:"light",vel:90,leadVel:96}),
 }
};

// Unit: [variant, chords, mode, texture, lead override, description]
// Default chord pairs are HC/QC. Use "=" for the default harmony of h-like or q-like variants.
const CONFIGS={
 d1:{
  bpm:126,
  H:"G3:1 C4:1 E4:2 F#4:2 E4:1 | G4:2 F#4:1 E4:1 D4:2 -:1",
  Q:"A3:1 D4:1 F#4:2 G4:2 F#4:1 | E4:2 D4:1 B3:1 C4:3",
  hc:"1 | 2", qc:"2 | 1",
  introLead:[["bassoons",-1]],
  sections:[
   ["Intro (footsteps at the threshold)",null,null,[
     ["intro","1 | 2","c","intro",null,"fragment"],
   ]],
   ["A (horn invitation)",HC,"a",[
     ["h","=","c"],
     ["q","=","c",null,null,"shift + fill; answer closes on C"],
     ["h","6 | 3","c",null,null,"reharmonize over A minor and E minor"],
     ["ho","2+1 | 2","c",null,null,"ornament + reharmonize"],
     ["qf","5+2 | 4+1","c","a2",null,"fill + reharmonize"],
     ["hf","1/3 | 6","c","a2",null,"fill + reharmonize"],
     ["hf2-1","4+7 | 1","c","a2",null,"shift down a step + fill"],
     ["qd","@Ab | @Eb7","c","a2",null,"shift rhythmically + reharmonize; pivot to A-flat"],
   ]],
   ["B (A-flat major: inside the house)",[["clarinets",0]],"b",[
     ["hf","1 | 2z","ab",null,null,"shift down a major third + fill + reharmonize"],
     ["q","2 | 5+1","ab",null,null,"shift down a major third + fill; resolve"],
     ["ho2","6 | 4","ab",null,null,"shift + ornament + reharmonize"],
     ["qo","4 | 5Z+1","ab","b2",null,"shift + ornament + reharmonize"],
     ["hf2","3 | 4","ab","b2",null,"shift + fill + reharmonize"],
     ["hc","@Fm | @G","ab","b2",null,"shift + fill; dominant return"],
   ]],
   ["C (C Dorian: the circle widens)",[["cellos",-1],["bassoons",-1,.82]],"c",[
     ["hof","1 | 4","cm",null,null,"ornament + fill + reharmonize in C Dorian"],
     ["qo2","4 | 7+1","cm",null,[["cellos",-1],["bassoons",-1,.8]],"ornament + reharmonize"],
     ["hd","1 | 2","dm","c",[["horns",0]],"shift rhythmically into D Dorian"],
     ["qf2","3 | 4","dm","c2",[["trombones",-1],["violas",0,.82]],"fill + reharmonize"],
     ["ho2-1","7 | 1","dm","c2",[["horns",0],["cellos",-1,.85]],"shift down + ornament"],
     ["qd+1","2 | @G7","c","c2",FULL,"shift + rhythmic displacement; dominant preparation"],
   ]],
   ["A' (full circle with clarinet countermelody)",FULL,"ap",[
     ["hof","1/3 | 2z","c",null,null,"ornament + fill + reharmonize"],
     ["qo","6 | 4+1","c",null,null,"ornament + reharmonize"],
     ["hf2","4+1 | 3z","c",null,null,"fill + reharmonize"],
     ["qf2","2 | 5Z+1","c","apSoft",HC,"fill + reharmonize; thinned dance"],
     ["ho","6z | 2","c","apSoft",[["horns",0],["violas",0,.8]],"ornament + reharmonize"],
     ["hf+1","6 | 7","c","ap",FULL,"shift up a step + fill"],
     ["ho2","1 | 2+5","c","ap",FULL,"ornament + reharmonize"],
     ["qf2","2 | 5+1","c","ap",FULL,"fill + reharmonize; full cadence"],
   ]],
   ["Coda (crossed threshold)",[["horns",0],["cellos",-1,.85]],"coda",[
     ["hd","1 | 2","c",null,null,"shift rhythmically"],
     ["broad","1 | 5Z+1","c",null,null,"reharmonize; broaden the final approach"],
     ["end","1 | 1","c",null,null,"reharmonize; sustained tonic"],
   ]],
  ]
 }
};

CONFIGS.d2={
 bpm:118,
 H:"G4:2 F#4:1 E4:1 C4:3 | D4:1 E4:1 F#4:2 E4:1 D4:1 -:1",
 Q:"E4:2 D4:1 C4:1 A3:3 | B3:1 D4:1 G4:2 E4:1 C4:2",
 hc:"1 | 2", qc:"6 | 5+1",
 introLead:[["bassoons",0]],
 sections:[
  ["Intro (low harp beneath the linden)",null,null,[
   ["intro","1 | 2","c","intro",null,"fragment"],
  ]],
  ["A (clarinet and viola circle)",[["clarinets",0],["violas",0,.85]],"a",[
   ["h","=","c"],
   ["q","=","c",null,null,"shift + fill; answering descent"],
   ["ho","3 | 2","c",null,null,"ornament + reharmonize"],
   ["qf","4+6 | 5Z+1","c",null,null,"fill + reharmonize"],
   ["hf2","1/3 | 6","c","a2",HC,"fill + reharmonize; horns join"],
   ["qo","6 | 4+1","c","a2",CV,"ornament + reharmonize"],
   ["hf-1","7 | 1","c","a2",HC,"shift down a step + fill"],
   ["qd","@Fm | @Bb7","c","a2",CV,"shift rhythmically + reharmonize into E-flat"],
  ]],
  ["B (B-flat major: warm interior)",[["englishHorn",0],["violas",0,.72]],"b",[
   ["hf","1 | 2","bb",null,null,"shift + fill"],
   ["q","6 | 4+1","bb",null,null,"shift + reharmonize"],
   ["ho2","3 | 2z","bb",null,null,"shift + ornament + reharmonize"],
   ["qo","4 | 1","bb",null,null,"shift + ornament + reharmonize"],
   ["hf2","2 | 6","bb","b2",[["clarinets",0]],"shift + fill + reharmonize"],
   ["qf2","6 | 5+1","bb","b2",[["clarinets",0],["englishHorn",0,.8]],"shift + fill + reharmonize"],
   ["ho","1/3 | 4","bb","b2",[["englishHorn",0]],"shift + ornament + reharmonize"],
   ["hc","@Ab | @G7","bb","b2",[["violas",0]],"shift + reharmonize; dominant pivot"],
  ]],
  ["C (D Dorian: passing between houses)",[["cellos",-1],["bassoons",-1,.85]],"c",[
   ["ho","1 | 4","dm",null,null,"shift + ornament + reharmonize"],
   ["qf","6 | 7+1","dm",null,null,"shift + fill + reharmonize"],
   ["hd","2 | 4","dm","c2",[["horns",0],["cellos",-1,.8]],"shift rhythmically + reharmonize"],
   ["qo2","@Ab | @G7","c","c2",HC,"ornament + reharmonize"],
  ]],
  ["A' (horns and violas with added countermelody)",FULL,"ap",[
   ["hof","1 | 2z","c",null,null,"ornament + fill + reharmonize"],
   ["qf2","6z | 5Z+1","c",null,null,"fill + reharmonize"],
   ["ho2","3 | 2","c","apSoft",CV,"ornament + reharmonize"],
   ["qo2","4 | 1","c","apSoft",[["clarinets",0],["violas",0,.85]],"ornament + reharmonize"],
   ["hf","1/3 | 2","c","ap",FULL,"fill + reharmonize"],
   ["qf","2 | 5+1","c","ap",FULL,"fill + reharmonize; full cadence"],
  ]],
  ["Coda (the doors remain open)",[["clarinets",0],["cellos",-1,.85]],"coda",[
   ["hd","6 | 2","c",null,null,"shift rhythmically + reharmonize"],
   ["broad","1/3 | 5Z+1","c",null,null,"reharmonize; broaden the final approach"],
   ["end","1 | 1","c",null,null,"reharmonize; sustained tonic"],
  ]],
 ]
};

CONFIGS.d3={
 bpm:134,
 H:"E4:3 C4:1 G3:2 A3:1 | D4:3 F#4:1 E4:2 -:1",
 Q:"F#4:3 D4:1 A3:2 B3:1 | D4:2 B3:2 C4:3",
 hc:"1 | 2", qc:"2 | 5+1",
 introLead:[["pizzicato",0]],
 sections:[
  ["Intro (cross-rhythm outside)",null,null,[
   ["intro","1 | 2","c","intro",null,"fragment"],
  ]],
  ["A (trombone and cello dance)",TROM,"a",[
   ["h","=","c"],
   ["q","=","c",null,null,"shift up a step; answer"],
   ["h","6 | 3","c",null,null,"reharmonize"],
   ["qo","2 | 4+1","c",null,null,"ornament + reharmonize"],
   ["hf","1/3 | 2z","c","a2",HC,"fill + reharmonize"],
   ["qf","4+2 | 5+1","c","a2",TROM,"fill + reharmonize"],
   ["ho2-1","7 | 1","c","a2",HC,"shift down a step + ornament"],
   ["qd","@Bb | @C7","c","a2",TROM,"shift rhythmically + reharmonize into F"],
  ]],
  ["B (B-flat major: antiphonal woodwinds)",[["englishHorn",0],["clarinets",0,.78]],"b",[
   ["hf","1 | 2","bb",null,null,"shift + fill"],
   ["q","2 | 1","bb",null,[["clarinets",0]],"shift + reharmonize"],
   ["ho","6 | 2","bb",null,null,"shift + ornament + reharmonize"],
   ["qf2","4 | 7+1","bb","b2",[["clarinets",0],["violas",0,.8]],"shift + fill + reharmonize"],
   ["hf2","1/3 | 2","bb","b2",null,"shift + fill + reharmonize"],
   ["hc","@Fm | @Dm","bb","b2",[["violas",0]],"shift + reharmonize"],
  ]],
  ["C (C Dorian: staggered entrances)",[["cellos",0]],"c",[
   ["ho2","1 | 4","cm",null,null,"ornament + shift in mode + reharmonize"],
   ["qf","4 | 7+1","cm",null,[["bassoons",-1],["cellos",-1,.9]],"fill + reharmonize"],
   ["hd","1 | 2","dm",null,[["horns",0]],"shift + rhythmic displacement"],
   ["qo2","3 | 4","dm","c2",TROM,"ornament + reharmonize"],
   ["hf-1","7 | 1","dm","c2",[["horns",0]],"shift down a step + fill"],
   ["hof","1 | 2","dm","c2",HC,"ornament + fill + reharmonize"],
   ["qd","@Fm | @G7","c","c2",FULL,"shift rhythmically + reharmonize"],
  ]],
  ["A' (low brass and horns in full dance)",[["horns",0],["trombones",-1,.86],["cellos",0,.65]],"ap",[
   ["hof","1/3 | 2","c",null,null,"ornament + fill + reharmonize"],
   ["qo","6 | 5Z+1","c",null,null,"ornament + reharmonize"],
   ["hf2","6 | 2z","c","ap",FULL,"fill + reharmonize"],
   ["qf2","2 | 4+1","c","apSoft",CV,"fill + reharmonize"],
   ["ho","3 | 2","c","apSoft",[["horns",0]],"ornament + reharmonize"],
   ["hf+1","2 | 3","c","ap",null,"shift up a step + fill"],
   ["ho2","1 | 2","c","ap",FULL,"ornament + reharmonize"],
   ["qf","2z | 5Z+1","c","ap",FULL,"fill + reharmonize; full cadence"],
  ]],
  ["Coda (three-step farewell)",HC,"coda",[
   ["hd","1 | 2","c",null,null,"shift rhythmically"],
   ["qo2","6 | 4+1","c",null,null,"ornament + reharmonize"],
   ["broad","1 | 5Z+1","c",null,null,"reharmonize; broaden the final approach"],
   ["end","1 | 1","c",null,null,"reharmonize; sustained tonic"],
  ]],
 ]
};


// Transition phrases retain each draft's rhythmic hook while following the pivot harmony.
const TRANSITIONS={
 d1:{
  17:{ch:"@Fm | @Eb7",mel:"F3:1 Ab3:1 C4:2 Db4:1 C4:1 Ab3:1 | Bb3:2 Ab3:1 G3:1 Bb3:2 -:1"},
  29:{ch:"@Ab | @G7",mel:"Eb3:1 Ab3:1 C4:2 Db4:1 C4:1 Eb4:1 | D4:2 B3:1 G3:1 B3:2 -:1"}
 },
 d2:{
  17:{ch:"@Cm | @F7",mel:"G4:2 F4:1 Eb4:1 C4:3 | A3:1 C4:1 F4:2 Eb4:1 C4:1 -:1"},
  33:{ch:"@Gm | @A7",mel:"G4:2 F4:1 D4:1 Bb3:3 | C#4:1 E4:1 G4:2 E4:1 C#4:1 -:1"},
  41:{ch:"@Fm | @G7",mel:"F4:2 Eb4:1 C4:1 Ab3:3 | B3:1 D4:1 G4:2 F4:1 D4:1 -:1"}
 },
 d3:{
  17:{ch:"@Bb | @F7",mel:"D4:3 C4:1 Bb3:2 C4:1 | Eb4:3 C4:1 A3:2 -:1"},
  29:{ch:"@Fm | @G7",mel:"F4:3 Eb4:1 C4:2 Ab3:1 | D4:2 B3:2 G3:3"},
  43:{ch:"@Fm | @G7",mel:"Ab3:3 C4:1 F4:2 Eb4:1 | D4:2 B3:2 G3:3"},
  65:{ch:"1 | 5Z+1",mel:null},
  67:null
 }
};
for(const whichDraft of Object.keys(TRANSITIONS)){
 let b=1;
 for(const sec of CONFIGS[whichDraft].sections) for(const u of sec[3]){
   const tr=TRANSITIONS[whichDraft][b];
   if(tr){u[1]=tr.ch;if(tr.mel){u[6]=tr.mel;u[4]=u[4]||null;u[5]=(u[5]||"")+" + reharmonize; transitional melody";}}
   b+=2;
 }
}
for(const d of ["d1","d2","d3"]) for(const sec of CONFIGS[d].sections) for(const u of sec[3]) if(u[0]==="broad") u[1]=d==="d2"?"@C/E | @G7+@C":"@C | @G7+@C";


// Day 2 / Iteration 2. Enable with LINDEN_REV=r2 node gen.mjs d1 <outDir>.
const ITER2=which==="d1" && process.env.LINDEN_REV==="r2";
if(ITER2){
 const c=CONFIGS.d1, x=textures.d1;
 c.H="C4:1 G3:1 C4:2 E4:2 G4:1 | F#4:2 D4:1 E4:1 D4:3";
 c.Q="D4:1 A3:1 D4:2 F#4:2 A4:1 | G4:2 E4:2 C4:3";

 // Each section now has its own accompaniment pattern as well as its own instruments.
 x.intro=T({bass:"dance",tuba:true,pads:[["bassoons",41,53,2,57]],comp:[["pizzicato",43,55,2,"off",57]],vel:72});
 x.a=T({tuba:true,bass:"linden",pads:[["bassoons",41,53,2,51],["slowStrings",40,52,2,52]],comp:[["pizzicato",43,55,2,"off",61],["violas",48,59,1,"pulse",56]],arp:"low",vel:83,leadVel:89});
 x.a2=T({tuba:true,bass:"linden",pads:[["slowStrings",40,53,2,59]],comp:[["pizzicato",43,55,2,"off",65],["bassoons",41,53,1,"lilt",60]],arp:"low",timp:"light",counter:"englishHorn",vel:90,leadVel:92});
 x.b=T({bass:"sway",pads:[["slowStrings",40,52,2,48]],arp:"flow",counter:"cellos",vel:64,leadVel:86});
 x.b2=T({bass:"lilt",pads:[["slowStrings",40,52,2,51],["bassoons",41,53,1,49]],comp:[["pizzicato",45,57,1,"lilt",52]],arp:"flow",counter:"clarinets",vel:70,leadVel:84});
 x.c=T({bass:"pulse",comp:[["pizzicato",43,55,2,"off",56]],pads:[["horns",45,55,1,49]],vel:75,leadVel:84});
 x.cmid=T({bass:"pulse",tuba:true,comp:[["pizzicato",43,55,2,"lilt",62]],pads:[["slowStrings",40,52,2,54]],counter:"englishHorn",vel:82,leadVel:88});
 x.c2=T({bass:"drive",tuba:true,pads:[["slowStrings",40,53,2,62]],comp:[["violas",48,59,1,"off",63]],timp:"drive",brass:[41,53,67],vel:90,leadVel:93});
 x.ap=T({tuba:true,bass:"linden",pads:[["slowStrings",40,53,2,62]],comp:[["pizzicato",43,55,2,"off",69],["bassoons",41,53,1,"pulse",63]],arp:"low",timp:"dance",brass:[40,52,66],counter:"clarinets",vel:98,leadVel:101});
 x.apSoft=T({bass:"lilt",pads:[],comp:[["pizzicato",45,57,1,"lilt",53]],arp:"flow",counter:"violas",vel:70,leadVel:83});
 x.coda=T({tuba:true,bass:"dance",pads:[["slowStrings",40,53,2,54]],comp:[["pizzicato",43,55,1,"off",56]],counter:"bassoons",vel:78,leadVel:84});
 x.coda2=T({bass:"sway",pads:[["slowStrings",40,53,2,46]],arp:"flow",counter:"englishHorn",vel:62,leadVel:72});

 const HORN=lead(["horns",0],["cellos",-1,.9]);
 const BRASS=lead(["horns",0],["trombones",-1,.82],["cellos",-1,.86]);
 const LOWDEV=lead(["cellos",-1]);
 // [bar, chord pair, actual melody, variation, texture override, lead override]
 const P=[
 [3,c.hc,c.H,"none (first statement)",null,null],
 [5,c.qc,c.Q,"shift + fill; answering phrase closes on C",null,null],
 [7,"@Am7 | @D","C4:1 G3:1 C4:2 E4:2 G4:1 | F#4:1 G4:1 F#4:1 E4:1 D4:3","ornament + fill + reharmonize",null,null],
 [9,"@C/E | @D/F#","C4:1 G3:1 C4:2 E4:1 F#4:1 G4:1 | F#4:2 D4:1 E4:1 D4:3","fill + reharmonize; rising bass",null,null],
 [11,"@D/A | @Am7","D4:1 A3:1 D4:2 F#4:2 A4:1 | G4:1 E4:1 D4:1 E4:1 C4:3","shift + fill + reharmonize",null,FULL],
 [13,"@C | @D","C4:1 G3:1 C4:2 E4:2 G4:1 | F#4:2 D4:1 E4:1 F#4:1 E4:1 D4:1","ornament + fill",null,FULL],
 [15,"@Bm7 | @Am7","B3:1 F#3:1 B3:2 D4:2 F#4:1 | E4:2 C4:1 D4:1 C4:3","shift down + reharmonize",null,null],
 [17,"@Fm7 | @Eb7","Ab3:1 Eb3:1 Ab3:2 C4:2 Eb4:1 | Db4:2 Bb3:1 C4:1 G3:3","shift + fill + reharmonize; pivot to A-flat",null,lead(["horns",0],["trombones",-1,.85])],

 [19,"@Ab | @Db","Ab3:1 Eb3:1 Ab3:2 C4:2 Eb4:1 | Db4:2 Ab3:1 Bb3:1 Ab3:3","shift to A-flat + reharmonize; clarinet",null,null],
 [21,"@Bbm | @Ab/C","Bb3:1 F3:1 Bb3:2 Db4:2 F4:1 | Eb4:2 C4:2 Ab3:3","shift + reharmonize; answer",null,null],
 [23,"@Fm7 | @Db","Ab3:1 Eb3:1 Ab3:2 C4:2 Eb4:1 | Db4:1 Eb4:1 Db4:1 C4:1 Ab3:3","shift + ornament + reharmonize",null,null],
 [25,"@Db | @Ab","Db4:1 Ab3:1 Db4:2 F4:2 Eb4:1 | Eb4:2 C4:2 Ab3:3","shift + fill + reharmonize; violas take over",null,[["violas",0]]],
 [27,"@Bbm | @Eb7","Bb3:1 F3:1 Bb3:2 Db4:2 F4:1 | Eb4:2 Bb3:1 Db4:1 Eb4:3","shift + fill + reharmonize",null,[["violas",0]]],
 [29,"@Fm7 | @G7","Ab3:1 Eb3:1 Ab3:2 C4:2 Eb4:1 | D4:2 B3:1 D4:1 G3:3","shift + fill + reharmonize; dominant pivot",null,[["violas",0]]],

 [31,"@Cm | @Bb","C4:1 G3:1 C4:2 Eb4:2 G4:1 | F4:2 D4:1 Eb4:1 D4:3","shift to C Dorian + reharmonize",null,LOWDEV],
 [33,"@F7 | @Cm","A3:1 F3:1 A3:2 C4:2 F4:1 | Eb4:2 D4:1 Eb4:1 C4:3","shift + ornament + reharmonize",null,LOWDEV],
 [35,"@Dm | @C","D4:1 A3:1 D4:2 F4:2 A4:1 | G4:2 E4:1 D4:1 E4:3","shift into D Dorian + fill + reharmonize","cmid",[["trombones",-1],["bassoons",-1,.85]]],
 [37,"@F | @Dm","C4:1 A3:1 C4:2 F4:2 A4:1 | F4:2 D4:1 E4:1 D4:3","shift + reharmonize","cmid",[["cellos",-1],["violas",0,.85]]],
 [39,"@G | @Em7","D4:1 B3:1 D4:2 G4:2 F4:1 | E4:2 B3:1 D4:1 E4:3","shift + fill + reharmonize","c2",[["horns",0],["bassoons",-1,.85]]],
 [41,"@D | @G7","D4:1 A3:1 D4:2 F#4:2 A4:1 | G4:2 F4:1 D4:1 B3:3","shift + fill + reharmonize; dominant preparation","c2",FULL],

 [43,"@C | @D","C4:1 G3:1 C4:2 E4:2 G4:1 | F#4:2 D4:1 E4:1 F#4:2 D4:1","ornament",null,BRASS],
 [45,"@D | @Am7","D4:1 A3:1 D4:2 F#4:1 G4:1 A4:1 | G4:2 E4:2 C4:3","fill + reharmonize",null,BRASS],
 [47,"@Am7 | @D/F#","A3:1 E3:1 A3:2 C4:2 E4:1 | F#4:2 D4:1 E4:1 D4:3","shift down + reharmonize",null,HORN],
 [49,"@C | @D","C4:1 G3:1 C4:1 D4:1 E4:1 F#4:1 G4:1 | F#4:2 D4:1 E4:1 D4:2 -:1","fill + reharmonize; English horn and cello duet","apSoft",[["englishHorn",0],["cellos",-1,.85]]],
 [51,"@Bm7 | @D","B3:1 F#3:1 B3:2 D4:2 F#4:1 | F#4:1 G4:1 F#4:1 E4:1 D4:3","shift + ornament + fill + reharmonize","apSoft",[["englishHorn",0],["cellos",-1,.85]]],
 [53,"@C | @D","C4:1 G3:1 C4:2 E4:2 G4:1 | A4:2 F#4:1 E4:1 D4:3","shift + fill","ap",FULL],
 [55,"@Am7 | @D","C4:1 G3:1 C4:2 E4:1 F#4:1 G4:1 | F#4:2 D4:1 E4:1 D4:1 E4:1 D4:1","ornament + fill + reharmonize","ap",FULL],
 [57,"@D | @G7/B+@C","D4:1 A3:1 D4:2 F#4:2 A4:1 | G4:1 F4:1 D4:1 B3:1 C4:3","shift + fill + reharmonize; full cadence","ap",FULL],

 [59,"@C | @D","-:1 C4:1 G3:1 C4:1 E4:2 G4:1 | F#4:2 D4:1 E4:1 D4:3","shift rhythmically","coda",HORN],
 [61,"@C/E | @D+@C","C4:1 G3:1 C4:2 E4:2 G4:1 | F#4:2 D4:2 C4:3","shift rhythmically + reharmonize; broadened Lydian cadence","coda2",[["clarinets",0],["cellos",-1,.8]]],
 ];
 let b=1;
 for(const sec of c.sections) for(const u of sec[3]){
   const q=P.find(z=>z[0]===b);
   if(q){
     u[1]=q[1];u[6]=q[2];u[5]=q[3];u[3]=q[4]||u[3];u[4]=q[5];
   }
   b+=2;
 }
 c.sections[2][0]="B (A-flat major: clarinet to violas)";
}

const cfg=CONFIGS[which];
if(!cfg) throw new Error("Unknown draft "+which);
const TX=textures[which];
const builder=build(cfg);
const notes=[];
const timeline=[];
const harmony=[]; // segments {start,end,ch,mode,bar}
const sections=[];

function add(key,t,d,p,v,role="acc") {
 if(!Number.isFinite(p)||p<24||p>71) throw new Error("Invalid pitch "+JSON.stringify({key,t,p,role}));
 if(d<=0) throw new Error("Nonpositive duration");
 const velocity=Math.max(20,Math.min(120,Math.round(v+(rnd()*5-2.5))));
 notes.push({key,t,d,p:Math.round(p),v:velocity,role});
}
function chordAt(t) {
 const x=harmony.find(h=>h.start<=t+1e-8 && t<h.end-1e-8);
 return x || harmony[harmony.length-1];
}
function lowRoot(pc,lo=34) { return lo+mod(pc-lo); }
function nearest(pc,target,lo=24,hi=71) {
 let best=null,bc=1e9;
 for(let p=lo;p<=hi;p++) if(mod(p)===mod(pc)) { const c=Math.abs(p-target); if(c<bc){bc=c;best=p;} }
 return best;
}
const prevVoice={};
function voicing(ch,lo,hi,n,key) {
 const cand=[]; for(let p=lo;p<=hi;p++) if(ch.pcs.includes(mod(p))) cand.push(p);
 let best=null,bc=Infinity;
 const prev=prevVoice[key];
 function rec(start,arr) {
  if(arr.length===n) {
   const pcs=new Set(arr.map(p=>mod(p)));
   if(pcs.size<n) return;
   let cost=0;
   if(!pcs.has(ch.pcs[1])) cost+=7;
   if(!pcs.has(ch.pcs[0]) && n===1) cost+=7;
   if(n===3 && !pcs.has(ch.pcs[0])) cost+=2;
   if(prev && prev.length===n) for(let i=0;i<n;i++) cost+=Math.abs(arr[i]-prev[i]);
   else cost+=arr.reduce((a,p)=>a+Math.abs(p-(lo+hi)/2),0)*.35;
   if(n>1 && arr[n-1]-arr[0]>12) cost+=2;
            if(ITER2 && prev && prev.length===n){
              for(let j=1;j<n;j++){
                const before=mod(prev[j]-prev[j-1]), after=mod(arr[j]-arr[j-1]);
                if((before===0||before===7)&&before===after&&arr[j]!==prev[j]&&arr[j-1]!==prev[j-1])cost+=6;
              }
              for(let j=0;j<n;j++)if(arr[j]===prev[j])cost-=.45;
            }
            if(ITER2)for(let j=1;j<n;j++)if(arr[j-1]<45&&arr[j]-arr[j-1]<5)cost+=5;
   for(let i=1;i<n;i++) if(arr[i]-arr[i-1]<3) cost+=8;
   if(cost<bc){bc=cost;best=[...arr];}
   return;
  }
  for(let i=start;i<cand.length;i++){arr.push(cand[i]);rec(i+1,arr);arr.pop();}
 }
 rec(0,[]);
 if(!best) throw new Error("No voicing "+JSON.stringify({ch,lo,hi,n,key}));
 prevVoice[key]=best;
 return best;
}
function mapPhrase(p,m) {
 const mode=MODES[m];
 return p.map(([t,d,x])=>{const q=degree(x);return [t,d,fromDeg(q.d,mode)+q.alt];});
}


// Harmonize each phrase with modal chords, favoring consonant strong beats,
// smooth bass motion and a clear cadence. Opening statements and modulation pivots stay fixed.
const harmonyHistory=[];
function harmonize(p,m,spec,bar,v) {
 if(!p || bar<=5 || v==="intro" || v==="end" || spec.includes("@")) return null;
 const mode=MODES[m];
 const choices=[
  ["1",.8],["2",.65],["3",.15],["4",.55],["5",.65],["6",.7],["7",-.3],
  ["1/3",.35],["1z",-.05],["2z",.15],["4z",-.1],["5z",.05],["6z",.15],
  ["5M",-.1],["5Z",.05]
 ];
 const cands=[];
 for(const [tok,prior0] of choices){
   const ch=chord(tok,m);let prior=prior0;
   if(mod(ch.pcs[2]-ch.pcs[0])===6) prior-=3.5;
   if(cands.some(c=>c.ch.label===ch.label))continue;
   cands.push({tok,ch,prior});
 }
 const ranges=[[0,4],[4,7],[7,11],[11,14]];
 const intended=[];
 spec.split("|").map(x=>x.trim()).forEach(b=>{const a=b.split("+");intended.push(chord(a[0],m).label,chord(a[1]||a[0],m).label);});
 function fit(x,ch){
   const pc=mod(x);
   if(ch.pcs.includes(pc)) return pc===ch.pcs[0]?1.15:1.0;
   const r=mod(pc-ch.pcs[0]);
   let score=[2,9].includes(r)?-.35:[5,6,10,11].includes(r)?-.9:-1.7;
   if(ch.pcs.some(c=>mod(pc-c)===1)) score-=1.0;
   if([1,11].includes(mod(pc-ch.bass)))score-=.45;
   return score;
 }
 const local=ranges.map(([a,b],si)=>cands.map(c=>{
   let score=c.prior+(c.ch.label===intended[si]?1.5:0);
   p.forEach(([t,d,x],i)=>{
     const ov=Math.max(0,Math.min(b,t+d)-Math.max(a,t));
     if(!ov)return;
     let f=fit(x,c.ch);
     const prev=p[i-1],next=p[i+1];
     const stepwise=prev&&next&&Math.abs(prev[2]-x)<=2&&Math.abs(next[2]-x)<=2;
     if(f<0 && d<=1)f*=stepwise?.3:.6;
     const strong=(t===a && (a===0||a===7))?1.5:t===a?1.2:1;
     score+=f*ov*strong;
   });
   return score;
 }));
 const final=p[p.length-1][2], tonic=mod(mode.t);
 const closed=mod(final)===tonic;
 function transition(a,b,si){
   if(!a)return 0;
   const same=a.ch.label===b.ch.label;
   const within=si===1||si===3;
   if(same)return within?2.2:-.9;
   let score=within?-2.0:0;
   const rd=mod(b.ch.pcs[0]-a.ch.pcs[0]);
   if(rd===5)score+=1.0;
   else if(rd===7)score+=.45;
   else if(rd===0)score-=.4;
   const bd=mod(b.ch.bass-a.ch.bass),dist=Math.min(bd,12-bd);
   if(dist===1||dist===2)score+=.65;
   else if(dist===0)score+=.15;
   else if(dist===6)score-=2;
   return score;
 }
 let beam=[{score:0,path:[],last:harmony.length?{ch:harmony[harmony.length-1].ch}:null}];
 for(let si=0;si<4;si++){
   const next=new Map();
   for(const state of beam){
     for(let ci=0;ci<cands.length;ci++){
       const c=cands[ci];
       const score=state.score+local[si][ci]+transition(state.last,c,si);
       const path=[...state.path,ci];
       const key=si<2?path.join(","):path.slice(-2).join(",")+":"+path[0];
       const item={score,path,last:c};
       const arr=next.get(key)||[];
       arr.push(item);arr.sort((a,b)=>b.score-a.score);
       next.set(key,arr.slice(0,2));
     }
   }
   beam=[...next.values()].flat();
 }
 let best=null,bs=-Infinity;
 for(const state of beam){
   const cs=state.path.map(i=>cands[i]);
   let score=state.score;
   const last=cs[3].ch,pen=cs[2].ch;
   if(closed){
     if(last.pcs[0]===tonic && last.bass===tonic)score+=5;
     else score-=3;
     if([5,7].includes(mod(last.pcs[0]-pen.pcs[0])) || (m==="c"&&pen.pcs[0]===mod(tonic+2)))score+=1.2;
   }else{
     if(last.pcs.includes(mod(final)))score+=1;
   }
   const label=cs.map(c=>c.ch.label).join(",");
   const used=harmonyHistory.filter(h=>h===label).length;
   score-=used*1.8;
   if(score>bs){bs=score;best=cs;}
 }
 harmonyHistory.push(best.map(c=>c.ch.label).join(","));
 const bars=[0,2].map(i=>best[i].tok===best[i+1].tok?best[i].tok:best[i].tok+"+"+best[i+1].tok);
 return bars.join(" | ");
}

let bar=1;
for(const [name,secLead,secTex,units] of cfg.sections) {
 const S={name,startBar:bar,bars:units.length*2};
 sections.push(S);
 for(const u of units) {
   const [v,cs,m,tx,ld,desc]=u;
   const texture=TX[tx||secTex];
   if(!texture) throw new Error("Missing texture "+tx);
   let spec=cs==="=" ? (/^q/.test(v)?cfg.qc:cfg.hc) : cs;
   const preMelody=(v==="intro"||v==="end")?null:mapPhrase(builder.get(v),m);
   spec=harmonize(preMelody,m,spec,bar,v)||spec;
   const bars=spec.split("|").map(x=>x.trim());
   if(bars.length!==2) throw new Error("Bad chords "+spec);
   bars.forEach((b,i)=>{
     const parts=b.split("+");
     parts.forEach((p,j)=>{
       const start=(bar-1+i)*7+(j===0?0:4);
       const end=(bar-1+i)*7+(parts.length===2 && j===0?4:7);
       harmony.push({start,end,ch:chord(p,m),mode:m,bar:bar+i});
     });
   });
   timeline.push({bar,v,cs:spec,m,texture,lead:ld||secLead,desc:desc||"",section:name,override:u[6]||null});
   bar+=2;
 }
}
const totalBars=bar-1;

const melody=[];
function putLead(L,start,p,vel) {
 const minimum={bassoons:34,clarinets:50,englishHorn:52,horns:41,trombones:40,violas:48,cellos:36};
 L=L.map(([k,oct=0,f=1])=>[k, Math.min(...p.map(n=>n[2]+12*oct)) < (minimum[k]??0) ? oct+1 : oct,f]);
 for(let i=0;i<p.length;i++) {
  const [t,d,x]=p[i];
  const pos=t%7;
  const accent=pos===0?7:pos===2||pos===4?3:-3;
  const arch=9*Math.sin(Math.PI*Math.min(t,14)/14);
  const v=vel+accent+arch-(i===p.length-1?5:0);
  for(const [k,oct=0,f=1] of L) add(k,start+t,d*.94,x+12*oct,v*f,"lead");
  melody.push({t:start+t,d,p:x});
 }
}

for(const u of timeline) {
 const start=(u.bar-1)*7, X=u.texture;
 let p=null;
 if(u.v==="intro") {
   const base=mapPhrase(builder.get("h"),u.m);
   // A low fragment of the hook's first bar, answered in the second bar.
   const frag=base.filter(n=>n[0]<7).slice(0,3);
   for(const [k,oct=0] of cfg.introLead) {
     frag.forEach(([t,d,x],i)=>add(k,start+t,d*.9,x+12*oct-(k==="pizzicato"?12:0),64+i*4,"intro"));
   }
 } else if(u.v==="end") {
   // Final cadence: a brief echo of the hook followed by a held chord in a reduced ensemble.
   const endPlayers=which==="d2"
     ? [["slowStrings",[48,55,60,64]],["bassoons",[43,52]],["clarinets",[60]],["cellos",[48,55]]]
     : which==="d3"
     ? [["horns",[55,60]],["cellos",[36,48]],["bassoons",[43,52]],["slowStrings",[48,55,60]]]
     : [["horns",[55,60]],["cellos",[36,48]],["bassoons",[43,52]],["slowStrings",[48,55,60]]];
   // Reuse the lead instrument for the final tonic so the phrase closes clearly.
   for(const [k,ps] of endPlayers) for(const x of ps) add(k,start,12.5,x,k==="horns"?78:70,"end");
   add("contrabasses",start,12.5,36,88,"end");
   if(which!=="d2") { add("tuba",start,10,36,78,"end"); add("timpani",start,3,36+12,76,"end"); }
   else [36,43,48,52,55,60].forEach((x,i)=>add("harp",start+i*.5,5,x,62-i*2,"end"));
   if(u.lead) for(const [k,oct=0,f=1] of u.lead) {
     if(!endPlayers.some(([e])=>e===k)) add(k,start,12,60+12*oct,76*f,"end");
   }
   continue;
 } else {
   p=u.override?parse(u.override):mapPhrase(builder.get(u.v),u.m);
   u.p=p;
   putLead(u.lead,start,p,X.leadVel);
   // D3 development: staggered imitation at a lower octave.
   if(which==="d3" && u.section.startsWith("C") && (u.bar===33 || u.bar===37 || u.bar===41)) {
     const head=p.slice(0,3);
     head.forEach(([t,d,x])=>add("englishHorn",start+7+t*.5,Math.max(.5,d*.5),x,64,"reply"));
   }
   // Reply to gaps at the end of open phrases.
   const last=p[p.length-1];
   const gap=14-(last[0]+last[1]);
   if(gap>=1) {
     const t=start+last[0]+last[1];
     const ch=chordAt(t).ch;
     const used=new Set(u.lead.map(l=>l[0]));
     const rk=["englishHorn","bassoons","violas"].find(k=>!used.has(k)&&!X.pads.some(a=>a[0]===k)&&!X.comp.some(a=>a[0]===k)&&X.counter!==k);
     if(rk) {
       const lo=rk==="englishHorn"?52:rk==="violas"?48:45;
       let x=null;
       for(let y=lo;y<=64;y++) if(ch.pcs.includes(mod(y)) && (x===null || Math.abs(y-55)<Math.abs(x-55))) x=y;
       if(x!==null) add(rk,t,Math.min(gap,.9),x,X.leadVel-25,"reply");
     }
   }
 }

 for(let i=0;i<2;i++) {
   const b=u.bar+i, bs=(b-1)*7;
   const segs=harmony.filter(h=>h.bar===b);
   const second=i===1;
   const bv=X.vel+(second?-3:0)+(b%4===0?2:0);
   const rootAt=t=>{const h=chordAt(bs+t);return lowRoot(h.ch.bass,34);};
   const fifthAt=t=>{const h=chordAt(bs+t),r=rootAt(t);return nearest(h.ch.pcs[2],r+4,34,47);};

   // Bass patterns; articulations follow chord changes.
   let bp=[];
   switch(X.bass) {
    case "dance": bp=[[0,2,"r",0],[2,1.6,"f",-15],[4,2.7,"r",-7]]; break;
    case "lilt": bp=[[0,3.6,"r",0],[4,1.7,"f",-10],[5.5,1.4,"f",-18]]; break;
    case "skew": bp=[[0,2.7,"r",0],[3,1.8,"f",-10],[5,1.8,"r",-6]]; break;
    case "sway": bp=[[0,4,"r",-5],[4,3,"r",-14]]; break;
    case "pulse": bp=[[0,2,"r",0],[2,2,"r",-14],[4,3,"f",-7]]; break;
    case "linden": bp=[[0,2,"r",2],[2,1.8,"f",-13],[4,1.9,"r",-5],[6,.95,"a",-10]]; break;
     case "drive": bp=[[0,1.8,"r",0],[2,1,"f",-12],[3,1,"r",-17],[4,1.8,"r",-5],[6,1,"f",-13]]; break;
    default: throw new Error("Bad bass "+X.bass);
   }
   // Ensure every internal chord change gets its own bass note.
   if(segs.length===2) {
     bp=bp.filter(n=>n[0]!==4);
     bp.push([4,2.6,"r",-5]);
     bp.sort((a,c)=>a[0]-c[0]);
   }
   for(let j=0;j<bp.length;j++) {
     const [t,d,kind,dv]=bp[j];
     const r=rootAt(t);
     let x=kind==="r"?r:kind==="f"?fifthAt(t):r+12;
      if(kind==="a"){
        // Connect successive bars with a stepwise approach to the next bass note.
        const next=harmony.find(z=>z.start===bs+7);
        if(next){
          const target=lowRoot(next.ch.bass,34);
          const mode=MODES[chordAt(bs+t).mode];
          const candidates=[target-2,target-1,target+1,target+2].filter(y=>y>=34&&y<=48);
          const diatonic=candidates.filter(y=>mode.s.includes(mod(y-mode.t)));
          const pool=diatonic.length?diatonic:candidates;
          pool.sort((a,c)=>Math.abs(a-r)-Math.abs(c-r));
          x=pool[0]??r;
        }else x=r;
      }
     const h=chordAt(bs+t);
     const dur=Math.min(d,h.end-(bs+t));
     if(X.bass==="sway" && t===4 && segs.length===1) continue;
     add("contrabasses",bs+t,X.bass==="sway"&&t===0&&segs.length===1?6.8:dur*(ITER2?.98:.94),x,bv+dv);
   }
   if(X.tuba) {
     for(const h of segs) {
       const r=lowRoot(h.ch.bass,34);
       if(X.bass==="sway") add("tuba",h.start,h.end-h.start-.2,r,bv-18);
       else {
         add("tuba",h.start,Math.min(ITER2?2.8:1.8,h.end-h.start),r,bv-10);
         if(segs.length===1) add("tuba",bs+4,ITER2?2.8:2.4,nearest(h.ch.pcs[2],r+3,34,47),bv-20);
       }
     }
   }

   for(const [k,lo,hi,n,v] of X.pads) {
     if(u.lead?.some(l=>l[0]===k)) continue;
     for(const h of segs) {
       const vs=voicing(h.ch,lo,hi,n,k+"pad");
       vs.forEach(x=>add(k,h.start,h.end-h.start-.12,x,v-(second?2:0)));
     }
   }
   for(const [k,lo,hi,n,style,v] of X.comp) {
     if(u.lead?.some(l=>l[0]===k)) continue;
     let pat;
     switch(style) {
      case "off": pat=[[1,.75,0],[3,.75,-3],[5,.8,-1],[6,.8,-8]]; break;
      case "pulse": pat=[[2,1.5,0],[4,2.5,-5]]; break;
      case "lilt": pat=[[1,1,0],[2,1.5,-4],[5,1.7,-2]]; break;
      case "sway": pat=[[0,3.5,0],[4,2.7,-5]]; break;
      case "skew": pat=[[0,1.2,0],[3,1.2,-3],[5,1.6,-5]]; break;
      default: throw new Error("Bad comp "+style);
     }
     for(const [t,d,dv] of pat) {
       const h=chordAt(bs+t);
       const vs=voicing(h.ch,lo,hi,n,k+"comp");
       vs.forEach(x=>add(k,bs+t,Math.min(d,h.end-bs-t),x,v+dv+(second?-2:0)));
     }
   }
   if(X.arp && !u.lead?.some(l=>l[0]==="harp")) {
     const pat=X.arp==="flow"?[0,1,2,3,4,5,6]:[0,2,3,4,6];
     const order=X.arp==="flow"?(second?[4,3,2,1,0,1,2]:[0,1,2,3,4,3,2]):[0,1,2,3,2];
     pat.forEach((t,j)=>{
       const h=chordAt(bs+t);
       const ps=[];for(let x=36;x<=57;x++) if(h.ch.pcs.includes(mod(x))) ps.push(x);
       // Start from a tone near the lower middle of the harp's range.
       const base=ps.findIndex(x=>mod(x)===h.ch.pcs[0] && x>=38);
       const idx=Math.min(ps.length-1,Math.max(0,base)+order[j]);
       const d=Math.min(2,h.end-bs-t+.3);
       add("harp",bs+t,d,ps[idx],(X.vel-20)+(j===0?5:0)-(j%2)*3);
     });
   }
   if(X.timp) {
     const tp=X.timp==="light"?(second?[[4,1,-10]]:[[0,1,0]]):
       X.timp==="drive"?[[0,1,0],[2,.7,-15],[4,1,-6],[6,.5,-12],[6.5,.5,-8]]:
       [[0,1,0],[4,1,-8]];
     for(const [t,d,dv] of tp) {
       const ch=chordAt(bs+t).ch;
       add("timpani",bs+t,d,nearest(ch.pcs[0],42,38,49),X.vel-12+dv);
     }
   }
   if(X.brass && !u.lead?.some(l=>l[0]==="trombones")) {
     if(segs.length>1) {
       for(const h of segs) voicing(h.ch,X.brass[0],X.brass[1],2,"brass").forEach(x=>add("trombones",h.start,h.end-h.start-.2,x,X.brass[2]));
     } else {
       const h=segs[0];
       voicing(h.ch,X.brass[0],X.brass[1],2,"brass").forEach(x=>add("trombones",bs+(second?4:0),second?2.7:3.5,x,X.brass[2]-(second?4:0)));
     }
   }
 }

 if(!ITER2 && X.counter && p && !u.lead?.some(l=>l[0]===X.counter)) {
   // A descending counter-line that answers the hook, voiced below the melody.
   const k=X.counter;
   const rhythm=[[0,2],[2,2],[4,3],[7,4],[11,2]];
   let prev=k==="bassoons"||k==="cellos"?48:53;
   for(const [t,d] of rhythm) {
     const h=chordAt(start+t);
     const cur=[...p].reverse().find(n=>n[0]<=t) || p[0];
     const lo=k==="clarinets"?50:k==="englishHorn"?52:k==="horns"?46:41;
     const hi=k==="bassoons"||k==="cellos"?55:62;
     const cap=Math.min(hi,cur[2]-3);
     let cand=[];for(let x=lo;x<=hi;x++)if(h.ch.pcs.includes(mod(x))&&x<=cap)cand.push(x);
     if(!cand.length)for(let x=lo;x<=hi;x++)if(h.ch.pcs.includes(mod(x)))cand.push(x);
     cand.sort((a,b)=>{
       const cost=x=>Math.abs(x-prev)+(x===prev?3:0)+(Math.abs(x-prev)>5?3:0);
       return cost(a)-cost(b);
     });
     const x=cand[0]; prev=x;
     const dur=Math.min(d,h.end-(start+t));
     add(k,start+t,dur*.9,x,X.leadVel-24+(t===0?3:0),"counter");
   }
 }
}


// Day 1 revision of the selected draft. Enable with LINDEN_REV=r1.
const REVISED=process.env.LINDEN_REV==="r1" || ITER2;
if(REVISED && which==="d1"){
 // English horn answers the clarinet in the first half of B, below its sustained notes.
 for(const u of timeline.filter(u=>u.bar>=19 && u.bar<=23 && u.p)){
   const start=(u.bar-1)*7;
   // Remove isolated one-note replies in these phrases before writing a fuller answer.
   for(let i=notes.length-1;i>=0;i--) if(notes[i].key==="englishHorn" && notes[i].role==="reply" && notes[i].t>=start && notes[i].t<start+14) notes.splice(i,1);
   const h1=chordAt(start+4).ch,h2=chordAt(start+11).ch;
   const a=nearest(h1.pcs[0],55,52,63), b=nearest(h1.pcs[2],53,52,63);
   const c=nearest(h2.pcs[0],54,52,63);
   add("englishHorn",start+4,1.8,a,57,"reply");
   add("englishHorn",start+6,.9,b===a?nearest(h1.pcs[1],53,52,63):b,52,"reply");
   add("englishHorn",start+12,1.8,c,54,"reply");
 }

 // Build the end of the development with a crescendo and a dominant timpani preparation.
 const lastC=timeline.find(u=>u.bar===41);
 for(const n of notes){
   const b=Math.floor(n.t/7)+1;
   if(b>=39 && b<=42) n.v=Math.max(20,Math.min(120,Math.round(n.v+(b-39)*3-2)));
   if(b>=3 && b<=10 && n.role==="acc") n.v=Math.max(20,n.v-5);
   if(b>=43 && b<=58){
     if(n.role==="lead" && (n.key==="horns")) n.v=Math.min(118,n.v+5);
     if(n.role==="counter") n.v=Math.min(100,n.v+4);
   }
   if(b>=61 && b<=62) n.v=Math.max(20,Math.round(n.v*(b===61?.86:.76)));
   if(b>=63) n.v=Math.max(20,Math.round(n.v*.88));

   // Leave a short breath before the final tonic chord.
   const finalStart=62*7;
   if(n.t<finalStart && n.t+n.d>finalStart-1) n.d=Math.max(.2,finalStart-1-n.t);

   // Lift the tuba off some alternating fifths, leaving the contrabass line clearer.
   if(!ITER2 && n.key==="tuba" && b>=3 && b<=6 && n.t%7===4) n.d=0;
 }
 // Replace the final bar's ordinary timpani hit in bar 42 with a soft rising roll on G.
 for(let i=notes.length-1;i>=0;i--) if(notes[i].key==="timpani" && notes[i].t>=41*7 && notes[i].t<42*7) notes.splice(i,1);
 const h42=chordAt(41*7).ch;
 for(let j=0;j<7;j++) {
   const t=41*7+j;
   add("timpani",t,.8,nearest(chordAt(t).ch.pcs[0],42,38,49),48+j*5);
 }
 // The closing chord gets a quiet low harp roll, reinforcing the warm ending.
 [36,43,48,52,55].forEach((x,i)=>add("harp",62*7+i*.5,8-i*.5,x,61-i*3,"end"));
 for(let i=notes.length-1;i>=0;i--) if(notes[i].d<=0) notes.splice(i,1);
}


// Iteration 2: independent counterpoint, fuller bass, and a wider dynamic arc.
if(ITER2){
 const remove=(pred)=>{for(let i=notes.length-1;i>=0;i--) if(pred(notes[i])) notes.splice(i,1);};
 const barsOf=n=>Math.floor((n.t+1e-6)/7)+1;

 // First intro bar: low bassoon fragment. Second bar: clarinet foreshadows the arch.
 [[1,1,55],[2,1,60],[3,1,64],[4,2.6,66]].forEach(([t,d,p],i)=>add("clarinets",7+t,d,p,49+i*3,"intro"));

 // Day 1's English-horn replies are replaced by continuous counterpoint.
 remove(n=>n.role==="counter" || (n.role==="reply") );

 // Written counterpoint. Each phrase starts with a rest so the lead's first gesture remains clear.
 const written={
  11:["englishHorn","-:2 F#3:2 A3:1 F#3:2 | E3:3 G3:1 A3:2 C4:1"],
  13:["englishHorn","-:2 E3:2 G3:1 A3:1 G3:1 | F#3:2 A3:2 F#3:3"],
  15:["englishHorn","-:2 F#3:2 A3:1 F#3:2 | G3:2 E3:2 A3:3"],
  19:["cellos",  "-:2 C3:2 Eb3:1 C3:2 | F3:2 Ab3:1 F3:1 Db3:3"],
  21:["cellos",  "-:2 Db3:2 F3:1 Db3:2 | C3:3 Eb3:1 C3:3"],
  23:["cellos",  "-:2 C3:2 Ab2:1 C3:2 | Ab2:2 Db3:2 F3:2 -:1"],
  25:["clarinets","-:2 F3:2 Ab3:2 F3:1 | Eb3:2 Ab3:2 Eb3:3"],
  27:["clarinets","-:2 F3:2 Bb3:2 F3:1 | Eb3:2 G3:2 Eb3:3"],
  29:["clarinets","-:2 F3:2 Ab3:1 F3:2 | G3:2 F3:2 D3:3"],
  31:["bassoons","-:2 Eb3:2 G3:2 Eb3:1 | D3:2 F3:2 Bb2:3"],
  33:["bassoons","-:2 A2:2 C3:2 Eb3:1 | C3:2 Eb3:2 G3:3"],
  35:["englishHorn","-:2 F3:2 A3:1 F3:2 | G3:2 E3:2 G3:3"],
  37:["englishHorn","-:2 A3:1 C4:1 A3:3 | F3:2 A3:2 F3:3"],
  39:["clarinets","-:2 G3:2 B3:1 D4:2 | B3:2 G3:2 E3:3"],
  41:["clarinets","-:2 D3:2 F#3:2 A3:1 | B3:2 D3:2 G3:2 -:1"],

  43:["clarinets","-:2 E3:2 G3:1 C4:2 | A3:2 D3:1 F#3:1 A3:3"],
  45:["clarinets","-:2 F#3:2 A3:1 F#3:2 | E3:2 G3:1 A3:1 C4:2 -:1"],
  47:["clarinets","-:2 E3:2 G3:1 E3:2 | F#3:2 D3:2 F#3:3"],
  49:["violas","-:2 E3:2 G3:1 E3:2 | A3:2 F#3:2 D3:3"],
  51:["violas","-:2 D3:2 F#3:1 A3:2 | F#3:2 E3:1 F#3:1 D3:2 -:1"],
  53:["clarinets","-:2 G3:1 C4:1 E3:3 | F#3:2 A3:1 D3:1 F#3:3"],
  55:["clarinets","-:2 E3:1 G3:1 C4:1 A3:2 | A3:2 F#3:1 E3:1 D3:3"],
  57:["clarinets","-:2 A3:2 F#3:1 D3:2 | D3:2 F3:1 D3:1 E3:3"],

  59:["bassoons","-:4 G3:1 E3:2 | D3:2 F#3:2 D3:3"],
  61:["englishHorn","-:2 C4:2 G3:3 | A3:2 F#3:2 E3:3"],
 };


 // All written countermelodies are checked against each instrument's playable range.
 const mins={bassoons:34,clarinets:50,englishHorn:52,horns:41,trombones:40,violas:48,cellos:36};
 for(const [bs,[k,s]] of Object.entries(written)){
   const b=Number(bs), start=(b-1)*7;
   let p=parse(s);
   if(Math.min(...p.map(n=>n[2]))<mins[k]) throw new Error("Counter line below instrument range at "+b);
   for(const [t,d,x] of p){
     const arc=8*Math.sin(Math.PI*t/14);
     const base=b>=43&&b<=47?79:b>=53&&b<=57?82:b>=19&&b<=30?61:b>=59?55:67;
     add(k,start+t,Math.min(d*.94,62*7-1-(start+t)),x,base+arc,"counter");
   }
 }

 // Final return, bars 53–58: a second, slower independent line in trombones.
 for(const [b,s] of [[53,"-:2 C3:2 G2:3 | A2:4 D3:3"],[55,"-:2 C3:2 A2:3 | D3:4 A2:3"],[57,"-:2 D3:2 A2:3 | F2:4 G2:3"]]){
   const start=(b-1)*7;
   for(const [t,d,x] of parse(s)) add("trombones",start+t,d*.95,x,66+5*Math.sin(Math.PI*t/14),"counter");
 }

 for(const n of notes){
   const b=barsOf(n);
   if(b>=19 && b<=30 && n.role==="lead") n.v=Math.min(108,n.v+4);
   if(b>=43 && b<=48) n.v=Math.min(118,n.v+2);
   if(b>=53 && b<=58) n.v=Math.min(118,n.v+4+(b>=57?2:0));
   if(b>=59 && b<=62) n.v=Math.max(24,Math.round(n.v*(1-(b-59)*.045)));
   if(b>=63) n.v=Math.max(24,Math.round(n.v*.90));
   if((n.key==="contrabasses"||n.key==="tuba") && n.role==="acc") n.v=Math.min(118,n.v+4);
 }
}

// Keep the contrabass monophonic when an approach note interrupts a sustained chord.
if(ITER2){
 const bass=notes.filter(n=>n.key==="contrabasses").sort((a,b)=>a.t-b.t);
 for(let i=0;i<bass.length-1;i++){
   const gap=bass[i+1].t-bass[i].t;
   if(gap>0 && bass[i].d>gap) bass[i].d=Math.max(.2,gap-.06);
 }
}

// Remove any accidental collisions: end a note before another instance of the same pitch.
notes.sort((a,b)=>a.t-b.t||a.p-b.p);
const lastBy=new Map();
for(const n of notes) {
 const key=n.key+":"+n.p;
 const prev=lastBy.get(key);
 if(prev && prev.t+prev.d>n.t) prev.d=Math.max(0,n.t-prev.t);
 lastBy.set(key,n);
}
const clean=notes.filter(n=>n.d>=.2);
const used=DEFS.filter(d=>clean.some(n=>n.key===d.key));
const leadKey=cfg.sections[1][1][0][0];
const tracks=used.map(d=>({id:d.id,name:d.name,channel:d.ch,color:d.color,visible:true,mix:{volume:d.vol,pan:d.pan,expression:127,mute:false,solo:false},role:d.key===leadKey?"lead":d.role}));
const programs=used.map((d,i)=>({id:"pg_"+i,trackId:d.id,channel:d.ch,tick:0,program:d.prog,bankMsb:0,bankLsb:0}));
const ccs=[];
for(const d of used) for(const [controller,value] of [[7,d.vol],[10,d.pan],[11,112],[91,d.role==="bass"?26:46]])
 ccs.push({id:"cc_"+ccs.length,trackId:d.id,channel:d.ch,controller,tick:0,value});
const outNotes=clean.map((n,i)=>({id:"n_"+(i+1),trackId:TK[n.key].id,channel:TK[n.key].ch,tick:Math.round(n.t*E8),duration:Math.max(30,Math.round(n.d*E8)),pitch:n.p,velocity:n.v}));
const endTick=totalBars*TPB;
const project={
 schemaVersion:1,id:"proj_linden_"+which,revision:ITER2?3:REVISED?2:1,name:TITLE,ppq:PPQ,format:1,tracks,notes:outNotes,ccs,
 pitchBends:[],channelPressure:[],polyPressure:[],programs,
 tempos:[{tick:0,microPerQuarter:Math.round(60000000/cfg.bpm)}],
 timeSigs:[{tick:0,numerator:7,denominator:8}],raw:[],endTick,
 selection:{noteIds:[]},loop:{enabled:false,startTick:0,endTick},
 meta:{owner:"agent",key:"C Lydian",style:"classical",draft:which,iteration:ITER2?2:1,
 descriptors:{style:"classical",mood:"hopeful, welcoming New Year rachenitsa for low orchestra in 7/8"},
 sections}
};

if(ITER2){
 for(const [k,vol] of [["contrabasses",126],["tuba",115]]){
   const tr=project.tracks.find(t=>t.id===TK[k].id);
   if(tr){
     tr.mix.volume=vol;
     for(const cc of project.ccs)if(cc.trackId===tr.id&&cc.controller===7)cc.value=vol;
   }
 }
}

// MIDI export
const u32=n=>[(n>>>24)&255,(n>>>16)&255,(n>>>8)&255,n&255],u16=n=>[(n>>8)&255,n&255];
const str=s=>Array.from(Buffer.from(s,"ascii"));
function vlq(v){const b=[v&127];while((v>>=7))b.unshift((v&127)|128);return b;}
function trk(evs){evs.sort((a,b)=>a.tick-b.tick||a.o-b.o);const body=[];let last=0;for(const e of evs){body.push(...vlq(e.tick-last),...e.d);last=e.tick;}body.push(0,0xff,0x2f,0);return [...str("MTrk"),...u32(body.length),...body];}
const mpq=project.tempos[0].microPerQuarter;
const conductor=[{tick:0,o:0,d:[0xff,3,...vlq(TITLE.length),...str(TITLE)]},{tick:0,o:1,d:[0xff,0x58,4,7,3,24,8]},{tick:0,o:2,d:[0xff,0x51,3,(mpq>>16)&255,(mpq>>8)&255,mpq&255]}];
for(const s of sections){const marker=s.name.replace(/[^\x20-\x7e]/g,"");conductor.push({tick:(s.startBar-1)*TPB,o:3,d:[0xff,6,...vlq(marker.length),...str(marker)]});}
const chunks=[trk(conductor)];
for(const t of tracks){
 const ch=t.channel, evs=[{tick:0,o:0,d:[0xff,3,...vlq(t.name.length),...str(t.name)]}];
 for(const p of programs.filter(p=>p.trackId===t.id)) evs.push({tick:0,o:1,d:[0xc0|ch,p.program]});
 for(const c of ccs.filter(c=>c.trackId===t.id)) evs.push({tick:c.tick,o:2,d:[0xb0|ch,c.controller,c.value]});
 for(const n of outNotes.filter(n=>n.trackId===t.id)){evs.push({tick:n.tick,o:4,d:[0x90|ch,n.pitch,n.velocity]});evs.push({tick:n.tick+n.duration,o:3,d:[0x80|ch,n.pitch,0]});}
 chunks.push(trk(evs));
}
const midi=Buffer.from([...str("MThd"),...u32(6),...u16(1),...u16(chunks.length),...u16(PPQ),...chunks.flat()]);
mkdirSync(OUT,{recursive:true});
writeFileSync(join(OUT,"project.json"),JSON.stringify(project));
writeFileSync(join(OUT,SLUG+".mid"),midi);

const audit=[];
for(const u of timeline){
 const hs=harmony.filter(h=>h.bar===u.bar||h.bar===u.bar+1);
 let discord=0,total=0;
 for(const [t,d,x] of u.p||[]){const h=chordAt((u.bar-1)*7+t);total+=d;if(!h.ch.pcs.includes(mod(x)))discord+=d*(d>=2?1:.4);}
 audit.push({bar:u.bar,section:u.section,v:u.v,mode:MODES[u.m].name,desc:u.desc,
 chords:[u.bar,u.bar+1].map(b=>hs.filter(h=>h.bar===b).map(h=>h.ch.label).join(" + ")).join(" | "),
 dissonance:total?+(discord/total).toFixed(2):0,melody:u.p?show(u.p):""});
}
writeFileSync(join(OUT,"audit.json"),JSON.stringify(audit,null,1));
console.log(which,"notes",outNotes.length,"tracks",tracks.length,"bars",totalBars,"sec",(totalBars*3.5*60/cfg.bpm).toFixed(1));
for(const t of tracks){const ns=outNotes.filter(n=>n.trackId===t.id);console.log(" ",t.name,nm(Math.min(...ns.map(n=>n.pitch))),nm(Math.max(...ns.map(n=>n.pitch))),ns.length);}
