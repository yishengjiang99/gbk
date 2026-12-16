// Minimal Standard MIDI File reader for the artist gate. No dependencies; deterministic.
// Returns { ppq, tempos, timeSigs, markers, tracks: [{ name, notes: [{ tick, duration, pitch, velocity, channel }] }] }.

export class MidiParseError extends Error {}

function readVarLen(buf, pos) {
  let value = 0;
  for (let i = 0; i < 4; i++) {
    if (pos.i >= buf.length) throw new MidiParseError("truncated variable-length value");
    const b = buf[pos.i++];
    value = (value << 7) | (b & 0x7f);
    if ((b & 0x80) === 0) return value;
  }
  throw new MidiParseError("variable-length value too long");
}

const latin1 = (bytes) => String.fromCharCode(...bytes);

/** @param {Uint8Array} buf */
export function parseMidi(buf) {
  if (!(buf instanceof Uint8Array)) buf = new Uint8Array(buf);
  if (buf.length < 14 || latin1(buf.subarray(0, 4)) !== "MThd") throw new MidiParseError("not a MIDI file (missing MThd)");
  const dv = new DataView(buf.buffer, buf.byteOffset, buf.byteLength);
  const headerLen = dv.getUint32(4);
  const ntracks = dv.getUint16(10);
  const division = dv.getUint16(12);
  if (division & 0x8000) throw new MidiParseError("SMPTE time division is not supported");
  const ppq = division;
  let off = 8 + headerLen;
  const tempos = [], timeSigs = [], markers = [], tracks = [];
  for (let t = 0; t < ntracks; t++) {
    if (off + 8 > buf.length) throw new MidiParseError("truncated track header");
    if (latin1(buf.subarray(off, off + 4)) !== "MTrk") throw new MidiParseError("missing MTrk chunk");
    const len = dv.getUint32(off + 4);
    const end = off + 8 + len;
    if (end > buf.length) throw new MidiParseError("truncated track data");
    const pos = { i: off + 8 };
    let tick = 0, status = 0, name = "";
    const open = new Map();
    const notes = [];
    while (pos.i < end) {
      tick += readVarLen(buf, pos);
      let b = buf[pos.i];
      if (b & 0x80) { status = b; pos.i++; } else if (!status) throw new MidiParseError("running status without status byte");
      if (status === 0xff) {
        const type = buf[pos.i++];
        const l = readVarLen(buf, pos);
        const data = buf.subarray(pos.i, pos.i + l);
        pos.i += l;
        if (type === 0x03 && !name) name = latin1(data);
        else if (type === 0x06) markers.push({ tick, text: latin1(data) });
        else if (type === 0x51 && l === 3) tempos.push({ tick, microPerQuarter: (data[0] << 16) | (data[1] << 8) | data[2] });
        else if (type === 0x58 && l >= 2) timeSigs.push({ tick, numerator: data[0], denominator: 2 ** data[1] });
        else if (type === 0x2f) break;
        status = 0;
        continue;
      }
      if (status === 0xf0 || status === 0xf7) { const l = readVarLen(buf, pos); pos.i += l; status = 0; continue; }
      const kind = status & 0xf0, ch = status & 0x0f;
      const d1 = buf[pos.i++];
      const d2 = kind === 0xc0 || kind === 0xd0 ? 0 : buf[pos.i++];
      if (kind === 0x90 && d2 > 0) {
        const k = ch * 128 + d1;
        if (!open.has(k)) open.set(k, []);
        open.get(k).push({ tick, velocity: d2 });
      } else if (kind === 0x80 || (kind === 0x90 && d2 === 0)) {
        const q = open.get(ch * 128 + d1);
        if (q && q.length) {
          const s = q.shift();
          notes.push({ tick: s.tick, duration: Math.max(1, tick - s.tick), pitch: d1, velocity: s.velocity, channel: ch });
        }
      }
    }
    notes.sort((a, b) => a.tick - b.tick || a.pitch - b.pitch);
    tracks.push({ name: name || "Track " + (t + 1), notes });
    off = end;
  }
  tempos.sort((a, b) => a.tick - b.tick);
  return { ppq, tempos, timeSigs, markers, tracks };
}

/** Seconds at a tick, given a tempo map ([{tick, microPerQuarter}]). */
export function tickToSeconds(tick, ppq, tempos) {
  let sec = 0, last = 0, cur = 500000;
  for (const t of tempos) {
    if (t.tick >= tick) break;
    sec += ((t.tick - last) * cur) / 1e6 / ppq;
    last = t.tick;
    cur = t.microPerQuarter;
  }
  return sec + ((tick - last) * cur) / 1e6 / ppq;
}

// ---- writer (used by the eval harness to build broken copies) ----
function varLen(n) {
  const out = [n & 0x7f];
  while ((n >>= 7)) out.unshift((n & 0x7f) | 0x80);
  return out;
}

/** Write a format-1 SMF from { ppq, tempos, tracks: [{ name, notes }] }. */
export function writeMidi({ ppq, tempos = [], timeSigs = [], tracks }) {
  const chunks = [];
  const enc = (s) => Array.from(s, (c) => c.charCodeAt(0) & 0xff);
  const trackBytes = (events) => {
    events.sort((a, b) => a.tick - b.tick || a.order - b.order);
    const out = [];
    let last = 0;
    for (const e of events) { out.push(...varLen(e.tick - last), ...e.bytes); last = e.tick; }
    out.push(0, 0xff, 0x2f, 0);
    return out;
  };
  const conductor = [];
  for (const t of tempos) conductor.push({ tick: t.tick, order: 0, bytes: [0xff, 0x51, 3, (t.microPerQuarter >> 16) & 255, (t.microPerQuarter >> 8) & 255, t.microPerQuarter & 255] });
  for (const s of timeSigs) conductor.push({ tick: s.tick, order: 0, bytes: [0xff, 0x58, 4, s.numerator, Math.log2(s.denominator), 24, 8] });
  const all = [conductor];
  for (const tr of tracks) {
    const ev = [{ tick: 0, order: 0, bytes: [0xff, 0x03, ...varLen(tr.name.length), ...enc(tr.name)] }];
    for (const n of tr.notes) {
      ev.push({ tick: n.tick, order: 2, bytes: [0x90 | n.channel, n.pitch, n.velocity || 64] });
      ev.push({ tick: n.tick + n.duration, order: 1, bytes: [0x80 | n.channel, n.pitch, 0] });
    }
    all.push(ev);
  }
  for (const ev of all) {
    const body = trackBytes(ev);
    const len = body.length;
    chunks.push(...enc("MTrk"), (len >>> 24) & 255, (len >>> 16) & 255, (len >>> 8) & 255, len & 255, ...body);
  }
  const head = [...enc("MThd"), 0, 0, 0, 6, 0, 1, (all.length >> 8) & 255, all.length & 255, (ppq >> 8) & 255, ppq & 255];
  return new Uint8Array([...head, ...chunks]);
}
