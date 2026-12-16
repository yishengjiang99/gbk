// Symbolic (MIDI/project) measurements for the artist gate. Ported from the composition research scripts
// (/workspace/gbk-music-swarm/composition/metrics_final.py, melody.py, form.py) so numbers match that report.

export const C5 = 72;
export const C3 = 48;

const round = (x, d = 2) => (x == null || !Number.isFinite(x) ? null : Math.round(x * 10 ** d) / 10 ** d);

/** Highest note per onset: a monophonic line from a (possibly chordal) track. */
export function monoLine(notes) {
  const by = new Map();
  for (const n of notes) {
    const cur = by.get(n.tick);
    if (!cur || n.pitch > cur.pitch) by.set(n.tick, n);
  }
  return [...by.keys()].sort((a, b) => a - b).map((t) => by.get(t));
}

function median(xs) {
  if (!xs.length) return null;
  const s = [...xs].sort((a, b) => a - b), m = s.length >> 1;
  return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2;
}

function durationWeightedMedian(notes) {
  const tot = notes.reduce((a, n) => a + n.duration, 0);
  let acc = 0;
  for (const n of [...notes].sort((a, b) => a.pitch - b.pitch)) {
    acc += n.duration;
    if (acc >= tot / 2) return n.pitch;
  }
  return null;
}

// ---------- register ----------
export function registerStats(song) {
  const pitchedTracks = song.tracks.filter((t) => !t.drum && t.notes.length);
  const pitched = pitchedTracks.flatMap((t) => t.notes);
  const tot = pitched.reduce((a, n) => a + n.duration, 0) || 1;
  const pct = (pred) => round((100 * pitched.filter(pred).reduce((a, n) => a + n.duration, 0)) / tot, 1);
  // Tracks that sit high: candidates for a whole-track octave shift (the CRAFT.md fix), with the target median.
  const highTracks = pitchedTracks
    .map((t) => ({ track: t.name, medianPitch: durationWeightedMedian(t.notes), minPitch: Math.min(...t.notes.map((n) => n.pitch)) }))
    .filter((t) => t.medianPitch > C5)
    .map((t) => ({ ...t, fix: t.minPitch - 12 >= C3 ? "shift whole track down 1 octave" : "shift down 1 octave (lowest note would drop below C3; check the bass doesn't collide)" }));
  return {
    pctNoteTimeAtOrAboveC5: pct((n) => n.pitch >= C5),
    pctNoteTimeBelowC3: pct((n) => n.pitch < C3),
    medianPitch: durationWeightedMedian(pitched),
    maxPitch: pitched.length ? Math.max(...pitched.map((n) => n.pitch)) : null,
    highTracks,
  };
}

// ---------- lead line ----------
const LEAD_NAMES = ["flute", "tenor sax", "square lead", "viola", "harmonica", "nylon guitar", "horn", "trumpet", "sax", "alto sax"];
const LEAD_WORDS = ["lead", "melody", "solo", "sax", "trumpet", "flute", "violin", "viola", "horn", "oboe", "clarinet", "harmonica", "vocal", "trombone", "whistle"];

function orchestralTop(pitched) {
  const cand = pitched.filter((t) => !/contrabass|tuba|timpani|harp/i.test(t.name));
  const events = [];
  for (const t of cand) {
    const ln = monoLine(t.notes);
    ln.forEach((n, i) => {
      const rep = (i > 0 && ln[i - 1].pitch === n.pitch) || (i + 1 < ln.length && ln[i + 1].pitch === n.pitch);
      if (!rep) events.push(n);
    });
  }
  let out = monoLine(events);
  if (out.length > 5) {
    const ps = out.map((n) => n.pitch);
    out = out.filter((n, i) => n.pitch >= median(ps.slice(Math.max(0, i - 4), i + 5)) - 12);
  }
  return out;
}

/** The lead line and where it came from. Orchestral scores (9+ pitched tracks) use a composite top voice. */
export function leadLine(song) {
  const pitched = song.tracks.filter((t) => !t.drum && t.notes.length);
  if (!pitched.length) return { name: null, line: [] };
  if (pitched.length >= 9) return { name: "composite top voice", line: orchestralTop(pitched) };
  const lead =
    pitched.find((t) => t.role === "melody" || t.role === "lead") ||
    pitched.find((t) => LEAD_NAMES.includes(t.name.toLowerCase())) ||
    pitched.find((t) => LEAD_WORDS.some((w) => t.name.toLowerCase().includes(w))) ||
    pitched.reduce((a, b) => (b.notes.length > a.notes.length ? b : a));
  return { name: lead.name, line: monoLine(lead.notes) };
}

/** Velocity spread of the lead line (population sd). A flat lead (every note the same velocity) sounds mechanical. */
export function leadDynamics(song) {
  const { name, line } = leadLine(song);
  const v = line.map((n) => n.velocity ?? 64);
  if (v.length < 2) return { lead: name, leadNotes: v.length, velocitySd: null, velocityRange: null };
  const mean = v.reduce((a, x) => a + x, 0) / v.length;
  const sd = Math.sqrt(v.reduce((a, x) => a + (x - mean) ** 2, 0) / v.length);
  return { lead: name, leadNotes: v.length, velocitySd: Math.round(sd * 10) / 10, velocityRange: Math.max(...v) - Math.min(...v) };
}

// ---------- motif + phrases ----------
function lev(a, b) {
  if (!a.length) return b.length;
  if (!b.length) return a.length;
  let prev = Array.from({ length: b.length + 1 }, (_, j) => j);
  for (let i = 1; i <= a.length; i++) {
    const cur = [i];
    for (let j = 1; j <= b.length; j++) cur.push(Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)));
    prev = cur;
  }
  return prev[b.length];
}

export function motifStats(song) {
  const { name, line } = leadLine(song);
  const s16 = song.ppq / 4;
  const iv = [], ioi = [];
  for (let i = 1; i < line.length; i++) { iv.push(line[i].pitch - line[i - 1].pitch); ioi.push(Math.round((line[i].tick - line[i - 1].tick) / s16)); }
  const grams = new Map();
  for (let i = 0; i + 3 <= iv.length; i++) {
    const k = iv.slice(i, i + 3).join(",") + "|" + ioi.slice(i, i + 3).join(",");
    grams.set(k, (grams.get(k) || 0) + 1);
  }
  const gTot = [...grams.values()].reduce((a, b) => a + b, 0);
  const motif3Recurrence = gTot ? round([...grams.values()].filter((c) => c >= 2).reduce((a, b) => a + b, 0) / gTot) : 0;

  const unit = 2 * song.bar;
  const groups = new Map();
  for (const n of line) { const k = Math.floor(n.tick / unit); if (!groups.has(k)) groups.set(k, []); groups.get(k).push(n); }
  const seqs = [...groups.keys()].sort((a, b) => a - b).map((k) => groups.get(k)).filter((ns) => ns.length >= 3)
    .map((ns) => ns.slice(0, -1).map((n, k) => (ns[k + 1].pitch - n.pitch) + ":" + Math.round((n.tick - ns[0].tick) / s16)));
  const best = seqs.map((s, i) => {
    let b = 0;
    seqs.forEach((o, j) => { if (j !== i) b = Math.max(b, 1 - lev(s, o) / Math.max(s.length, o.length)); });
    return b;
  });
  const exact = new Map();
  for (const s of seqs) { const k = s.join(" "); exact.set(k, (exact.get(k) || 0) + 1); }
  const n = seqs.length;
  return {
    lead: name,
    leadNotes: line.length,
    leadMedianPitch: median(line.map((x) => x.pitch)),
    motif3Recurrence,
    phrases2bar: n,
    literalShare: n ? round([...exact.values()].filter((c) => c >= 2).reduce((a, b) => a + b, 0) / n) : null,
    variedShare: n ? round(best.filter((b) => b >= 0.5 && b < 0.999).length / n) : null,
    unrelatedShare: n ? round(best.filter((b) => b < 0.5).length / n) : null,
  };
}

// ---------- sections / texture ----------
export function textureStats(song) {
  const secs = [];
  for (const s of song.sections.list) {
    const beats = (s.endTick - s.startTick) / song.beat;
    let count = 0, vel = 0;
    const active = new Set();
    for (const t of song.tracks) {
      for (const n of t.notes) {
        if (n.tick >= s.startTick && n.tick < s.endTick) { count++; vel += n.velocity; active.add(t.name); }
      }
    }
    if (!count) continue;
    secs.push({ name: s.name, notesPerBeat: round(count / beats, 2), activeTracks: active.size, meanVelocity: round(vel / count, 1) });
  }
  const dens = secs.map((s) => s.notesPerBeat), act = secs.map((s) => s.activeTracks), vel = secs.map((s) => s.meanVelocity);
  const mean = dens.reduce((a, b) => a + b, 0) / (dens.length || 1);
  return {
    sectionSource: song.sections.source,
    sections: secs,
    densityContrast: secs.length >= 2 ? round((Math.max(...dens) - Math.min(...dens)) / mean) : 0,
    activeTrackRange: secs.length >= 2 ? Math.max(...act) - Math.min(...act) : 0,
    velocityContrast: secs.length >= 2 ? round(Math.max(...vel) - Math.min(...vel), 1) : 0,
  };
}

export function emptyTracks(song) {
  return song.tracks.filter((t) => t.notes.length === 0).map((t) => t.name);
}
