import { controllerStateAt, ctlToSynth, type CtlPlayEvent, type MixBase } from "./workstation/controller-events.ts";
import { BankSelectTracker, createSynthIngress, type SynthIngress } from "./synth-ingress.ts";
import type { SF2Region } from "./sf2/soundfont.ts";
import {
  applyInboundSeekGen,
  isStaleSeekGen,
  nextEventIndexAt,
  seekRestoreDecision,
} from "./midi-seek.ts";
interface ParsedTempoEvent {
  seq: number;
  tick: number;
  type: "tempo";
  microPerQuarter: number;
}

interface ParsedTimeSigEvent {
  seq: number;
  tick: number;
  type: "timeSig";
  numerator: number;
  denominator: number;
}

interface ParsedNoteOnEvent {
  seq: number;
  tick: number;
  type: "noteOn";
  note: number;
  velocity: number;
  channel: number;
}

interface ParsedNoteOffEvent {
  seq: number;
  tick: number;
  type: "noteOff";
  note: number;
  channel: number;
}

interface ParsedCCEvent {
  seq: number;
  tick: number;
  type: "cc";
  cc: number;
  value: number;
  channel: number;
}

interface ParsedProgramEvent {
  seq: number;
  tick: number;
  type: "program";
  program: number;
  channel: number;
}

interface ParsedCtlEvent {
  seq: number;
  tick: number;
  type: "pitchBend" | "channelPressure" | "polyPressure";
  channel: number;
  note?: number;
  value: number;
}

type ParsedTrackEvent =
  | ParsedCtlEvent
  | ParsedTempoEvent
  | ParsedTimeSigEvent
  | ParsedNoteOnEvent
  | ParsedNoteOffEvent
  | ParsedCCEvent
  | ParsedProgramEvent;

interface TempoSegment {
  tick: number;
  startSec: number;
  microPerQuarter: number;
}

interface PlayNoteOnEvent {
  sec: number;
  type: "noteOn";
  channel: number;
  note: number;
  velocity: number;
  seq: number;
}

interface PlayNoteOffEvent {
  sec: number;
  type: "noteOff";
  channel: number;
  note: number;
  seq: number;
}

interface PlayProgramEvent {
  sec: number;
  type: "program";
  channel: number;
  program: number;
  bank: number;
  seq: number;
}

export type PlayEvent = PlayNoteOnEvent | PlayNoteOffEvent | PlayProgramEvent | CtlPlayEvent;

export interface NoteRecord {
  note: number;
  velocity: number;
  channel: number;
  startSec: number;
  durationSec: number;
}

interface ActiveNote {
  startSec: number;
  velocity: number;
  note: number;
  channel: number;
}

interface ParsedTrack {
  trackName: string;
  instrumentName: string;
  events: ParsedTrackEvent[];
}

export interface SongTrack {
  index: number;
  name: string;
  instrumentName: string;
  notes: NoteRecord[];
  playEvents: PlayEvent[];
}

export interface Song {
  format: number;
  division: number;
  durationSec: number;
  tracks: SongTrack[];
  totalBars: number;
  bpm: number;
  timeSig: string;
}

interface WorkerTrackState {
  nextEventIndex: number;
  active: Set<string>;
  override: boolean;
  waitingForPreset: boolean;
  presetIndex: number | null;
  port: MessagePort | null;
  channels: number[];
  /** Unified ingress bound to `port`, rebuilt when the port is re-attached. */
  sink: { port: MessagePort; ingress: SynthIngress } | null;
}

/** The track's engine sink (unified ingress over its worklet port). */
function sinkFor(state: WorkerTrackState): SynthIngress | null {
  if (!state.port) return null;
  if (!state.sink || state.sink.port !== state.port) {
    const port = state.port;
    state.sink = { port, ingress: createSynthIngress((msg) => port.postMessage(msg)) };
  }
  return state.sink.ingress;
}

interface LoadMidiMsg {
  type: "loadMidi";
  midiData: ArrayBuffer;
  seekGen?: number;
}

interface AttachPortsMsg {
  type: "attachPorts";
  ports?: Array<{ trackIndex: number; port: MessagePort }>;
}

interface SetTrackPresetMsg {
  type: "setTrackPreset";
  trackIndex: number;
  regions?: unknown[];
  override?: boolean;
  presetIndex?: number | null;
  seekGen?: number;
}

interface PlayMsg {
  type: "play";
  startSec?: number;
  seekGen?: number;
}

interface PauseMsg {
  type: "pause";
}

interface SeekMsg {
  type: "seek";
  sec?: number;
  seekGen?: number;
}

interface SetDebugPlaybackMsg {
  type: "setDebugPlayback";
  enabled?: boolean;
}

type InboundMsg =
  | LoadMidiMsg
  | AttachPortsMsg
  | SetTrackPresetMsg
  | PlayMsg
  | PauseMsg
  | SeekMsg
  | SetDebugPlaybackMsg
  | SetMixBaseMsg;

/** Mixer defaults (base layer) used when rebuilding controller state on seek/loop. */
interface SetMixBaseMsg { type: "setMixBase"; trackIndex: number; cc7: number; cc10: number; cc11: number }

interface WorkerGlobalCtx {
  postMessage(data: unknown): void;
  onmessage: ((event: MessageEvent<InboundMsg>) => void) | null;
}

// `self` in a Web Worker is `DedicatedWorkerGlobalScope`, which uses the broader Window-scope
// DOM lib types that aren't directly assignable to our narrower typed interface. The double
// assertion is needed to bridge the incompatible `onmessage` overload signatures.
// Falls back to a no-op stub when running in plain Node.js (e.g. during tests).
const workerGlobal: WorkerGlobalCtx = typeof self !== "undefined"
  ? (self as unknown as WorkerGlobalCtx)
  : { postMessage: () => undefined, onmessage: null };

function readVarLen(u8: Uint8Array, posRef: { pos: number }): number {
  let v = 0;
  for (let i = 0; i < 4; i += 1) {
    const b = u8[posRef.pos++];
    v = (v << 7) | (b & 0x7f);
    if ((b & 0x80) === 0) break;
  }
  return v >>> 0;
}

function u16be(u8: Uint8Array, p: number): number {
  return (u8[p] << 8) | u8[p + 1];
}

function u32be(u8: Uint8Array, p: number): number {
  return ((u8[p] << 24) | (u8[p + 1] << 16) | (u8[p + 2] << 8) | u8[p + 3]) >>> 0;
}

function ascii(u8: Uint8Array, start: number, len: number): string {
  return new TextDecoder("ascii").decode(u8.subarray(start, start + len));
}

function parseTrackBytes(trackU8: Uint8Array): ParsedTrack {
  const events: ParsedTrackEvent[] = [];
  let trackName = "";
  let instrumentName = "";
  const posRef = { pos: 0 };
  let tick = 0;
  let runningStatus = 0;
  let seq = 0;

  while (posRef.pos < trackU8.length) {
    const delta = readVarLen(trackU8, posRef);
    tick += delta;
    if (posRef.pos >= trackU8.length) break;

    let status = trackU8[posRef.pos++];
    if (status < 0x80) {
      posRef.pos -= 1;
      status = runningStatus;
    } else {
      runningStatus = status;
    }

    if (status === 0xff) {
      const metaType = trackU8[posRef.pos++] ?? 0;
      const len = readVarLen(trackU8, posRef);
      const dataStart = posRef.pos;
      posRef.pos += len;
      if (metaType === 0x2f) break;
      if (metaType === 0x03 && len > 0) trackName = ascii(trackU8, dataStart, len).replace(/\0/g, "");
      if (metaType === 0x04 && len > 0) instrumentName = ascii(trackU8, dataStart, len).replace(/\0/g, "");
      if (metaType === 0x51 && len === 3) {
        const microPerQuarter =
          (trackU8[dataStart] << 16) | (trackU8[dataStart + 1] << 8) | trackU8[dataStart + 2];
        events.push({ seq: seq++, tick, type: "tempo", microPerQuarter });
      }
      if (metaType === 0x58 && len >= 2) {
        const numerator = trackU8[dataStart] || 4;
        const denominator = 2 ** (trackU8[dataStart + 1] || 2);
        events.push({ seq: seq++, tick, type: "timeSig", numerator, denominator });
      }
      continue;
    }

    if (status === 0xf0 || status === 0xf7) {
      const len = readVarLen(trackU8, posRef);
      posRef.pos += len;
      continue;
    }

    const cmd = status & 0xf0;
    const channel = status & 0x0f;
    const d1 = trackU8[posRef.pos++] ?? 0;
    let d2 = 0;
    if (cmd !== 0xc0 && cmd !== 0xd0) d2 = trackU8[posRef.pos++] ?? 0;

    if (cmd === 0x90 && d2 > 0) {
      events.push({ seq: seq++, tick, type: "noteOn", note: d1 & 0x7f, velocity: d2 & 0x7f, channel });
    } else if (cmd === 0x80 || (cmd === 0x90 && d2 === 0)) {
      events.push({ seq: seq++, tick, type: "noteOff", note: d1 & 0x7f, channel });
    } else if (cmd === 0xb0) {
      events.push({ seq: seq++, tick, type: "cc", cc: d1 & 0x7f, value: d2 & 0x7f, channel });
    } else if (cmd === 0xc0) {
      events.push({ seq: seq++, tick, type: "program", program: d1 & 0x7f, channel });
    } else if (cmd === 0xe0) {
      events.push({ seq: seq++, tick, type: "pitchBend", channel, value: ((d2 & 0x7f) << 7) | (d1 & 0x7f) });
    } else if (cmd === 0xd0) {
      events.push({ seq: seq++, tick, type: "channelPressure", channel, value: d1 & 0x7f });
    } else if (cmd === 0xa0) {
      events.push({ seq: seq++, tick, type: "polyPressure", channel, note: d1 & 0x7f, value: d2 & 0x7f });
    }
  }

  return { trackName, instrumentName, events };
}

function buildTempoMap(allEvents: ParsedTrackEvent[], division: number): TempoSegment[] {
  const tempos = allEvents
    .filter((e): e is ParsedTempoEvent => e.type === "tempo")
    .map((e) => ({ tick: e.tick, microPerQuarter: e.microPerQuarter }))
    .sort((a, b) => a.tick - b.tick);
  if (!tempos.length || tempos[0].tick !== 0) tempos.unshift({ tick: 0, microPerQuarter: 500000 });
  const compact: Array<{ tick: number; microPerQuarter: number }> = [];
  for (const t of tempos) {
    if (compact.length && compact[compact.length - 1].tick === t.tick) compact[compact.length - 1] = t;
    else compact.push(t);
  }
  const segments: TempoSegment[] = [];
  let startSec = 0;
  for (let i = 0; i < compact.length; i += 1) {
    const cur = compact[i];
    const next = compact[i + 1];
    segments.push({ tick: cur.tick, startSec, microPerQuarter: cur.microPerQuarter });
    if (next) {
      const dticks = next.tick - cur.tick;
      startSec += (dticks * cur.microPerQuarter) / 1000000 / division;
    }
  }
  return segments;
}

function tickToSec(segments: TempoSegment[], division: number, tick: number): number {
  let seg = segments[0];
  for (let i = 1; i < segments.length; i += 1) {
    if (segments[i].tick > tick) break;
    seg = segments[i];
  }
  return seg.startSec + ((tick - seg.tick) * seg.microPerQuarter) / 1000000 / division;
}

export function parseMidiBuffer(buffer: ArrayBuffer): Song {
  const u8 = new Uint8Array(buffer);
  if (ascii(u8, 0, 4) !== "MThd") throw new Error("Invalid MIDI header");
  const headerLen = u32be(u8, 4);
  const format = u16be(u8, 8);
  const ntrks = u16be(u8, 10);
  const division = u16be(u8, 12);
  if (division & 0x8000) throw new Error("SMPTE time division is not supported");

  let pos = 8 + headerLen;
  const parsedTracks: ParsedTrack[] = [];
  for (let i = 0; i < ntrks; i += 1) {
    const id = ascii(u8, pos, 4);
    if (id !== "MTrk") throw new Error(`Missing MTrk at track ${i}`);
    const len = u32be(u8, pos + 4);
    const start = pos + 8;
    const trackBytes = u8.subarray(start, start + len);
    parsedTracks.push(parseTrackBytes(trackBytes));
    pos = start + len;
  }

  const allEvents = parsedTracks.flatMap((t) => t.events);
  const tempoMap = buildTempoMap(allEvents, division);
  let maxTick = 0;

  const tracks: SongTrack[] = parsedTracks.map((track, idx) => {
    const notes: NoteRecord[] = [];
    const playEvents: PlayEvent[] = [];
    const active = new Map<string, ActiveNote[]>();
    const banks = new BankSelectTracker();
    const sorted = [...track.events].sort((a, b) => (a.tick - b.tick) || (a.seq - b.seq));

    for (const e of sorted) {
      const sec = tickToSec(tempoMap, division, e.tick);
      maxTick = Math.max(maxTick, e.tick);
      if (e.type === "cc") {
        banks.observe(e.cc, e.value, e.channel);
        // Bank select is folded into the following program event; every other CC is timed + routed.
        if (e.cc !== 0 && e.cc !== 32) playEvents.push({ sec, type: "cc", channel: e.channel, controller: e.cc, value: e.value, seq: e.seq });
        continue;
      }
      if (e.type === "pitchBend" || e.type === "channelPressure" || e.type === "polyPressure") {
        playEvents.push({ sec, type: e.type, channel: e.channel, note: e.note, value: e.value, seq: e.seq });
        continue;
      }
      if (e.type === "program") {
        playEvents.push({ sec, type: "program", channel: e.channel, program: e.program, bank: banks.bank(e.channel), seq: e.seq });
        continue;
      }
      if (e.type === "noteOn") {
        const key = `${e.channel}:${e.note}`;
        const stack = active.get(key) ?? [];
        stack.push({ startSec: sec, velocity: e.velocity, note: e.note, channel: e.channel });
        active.set(key, stack);
        playEvents.push({
          sec,
          type: "noteOn",
          channel: e.channel,
          note: e.note,
          velocity: e.velocity,
          seq: e.seq,
        });
        continue;
      }
      if (e.type === "noteOff") {
        const key = `${e.channel}:${e.note}`;
        const stack = active.get(key);
        const start = stack?.pop();
        if (start) {
          notes.push({
            note: e.note,
            velocity: start.velocity,
            channel: e.channel,
            startSec: start.startSec,
            durationSec: Math.max(0.01, sec - start.startSec),
          });
        }
        playEvents.push({ sec, type: "noteOff", channel: e.channel, note: e.note, seq: e.seq });
      }
    }

    return {
      index: idx,
      name: track.trackName || `Track ${idx + 1}`,
      instrumentName: track.instrumentName || "",
      notes: notes.sort((a, b) => a.startSec - b.startSec),
      playEvents: playEvents.sort((a, b) => (a.sec - b.sec) || (a.seq - b.seq)),
    };
  });

  const timeSigEvents = allEvents
    .filter((e): e is ParsedTimeSigEvent => e.type === "timeSig")
    .sort((a, b) => (a.tick - b.tick) || (a.seq - b.seq));
  const primaryTimeSig = timeSigEvents[0] ?? { numerator: 4, denominator: 4 };
  const primaryTempo =
    allEvents
      .filter((e): e is ParsedTempoEvent => e.type === "tempo")
      .sort((a, b) => (a.tick - b.tick) || (a.seq - b.seq))[0]?.microPerQuarter ?? 500000;
  const barTicks = Math.max(1, primaryTimeSig.numerator * division * (4 / primaryTimeSig.denominator));
  const totalBars = Math.max(1, maxTick / barTicks);
  const durationSec = tickToSec(tempoMap, division, maxTick);
  return {
    format,
    division,
    durationSec,
    tracks,
    totalBars,
    bpm: Math.round(60000000 / primaryTempo),
    timeSig: `${primaryTimeSig.numerator}/${primaryTimeSig.denominator}`,
  };
}

let song: Song | null = null;
let ports = new Map<number, MessagePort>();
let trackState: WorkerTrackState[] = [];
let timer: ReturnType<typeof setInterval> | null = null;
let playing = false;
let startPerf = 0;
let startSec = 0;
let lastTickEmit = 0;
let seekGen = 0;
let debugPlayback = false;
let debugEventSeq = 0;

function playbackNowSec(): number {
  return playing ? startSec + (performance.now() - startPerf) / 1000 : startSec;
}

function postPlaybackDebug(data: Record<string, unknown>): void {
  if (!debugPlayback) return;
  workerGlobal.postMessage({
    type: "playbackDebug",
    order: debugEventSeq++,
    atSec: playbackNowSec(),
    ...data,
  });
}

const mixBase = new Map<number, MixBase>();

/** Rebuild authored controller state (CC/bend/pressure) for every track at `sec` (seek/loop/start). */
function restoreControllers(sec: number): void {
  if (!song) return;
  for (let i = 0; i < song.tracks.length; i += 1) {
    const state = trackState[i];
    if (!state?.port) continue;
    for (const ev of controllerStateAt(song.tracks[i].playEvents, sec, mixBase.get(i))) state.port.postMessage(ctlToSynth(ev));
  }
}

/** Restore the last program/bank strictly before `sec` (not events at `sec`). */
function restorePrograms(sec: number): void {
  if (!song) return;
  for (let i = 0; i < song.tracks.length; i += 1) {
    const track = song.tracks[i];
    const state = trackState[i];
    if (!state) continue;
    const decision = seekRestoreDecision({
      override: state.override,
      hasPort: !!state.port,
      playEvents: track.playEvents,
      targetSec: sec,
    });
    state.waitingForPreset = decision.waitingForPreset;
    if (!decision.emitProgramChange) continue;
    postPlaybackDebug({
      kind: "programChangeRequest",
      trackIndex: i,
      eventSec: sec,
      program: decision.program,
      bank: decision.bank,
      restore: true,
    });
    workerGlobal.postMessage({
      type: "programChangeRequest",
      trackIndex: i,
      program: decision.program,
      bank: decision.bank,
      seekGen,
    });
  }
}

function clearTimer(): void {
  if (timer != null) clearInterval(timer);
  timer = null;
}

function stopNotes(): void {
  for (const state of trackState) {
    const sink = state ? sinkFor(state) : null;
    if (!sink) continue;
    for (const key of state.active) {
      const [ch, note] = key.split(":").map(Number);
      sink.noteOff(ch, note);
    }
    state.active.clear();
    // Release sustain/sostenuto so pedal-held voices never hang after pause/stop/seek.
    for (const ch of state.channels) {
      sink.controlChange(ch, 64, 0);
      sink.controlChange(ch, 66, 0);
    }
  }
}

function pauseInternal(): void {
  if (!playing) return;
  const nowSec = playbackNowSec();
  clearTimer();
  stopNotes();
  playing = false;
  workerGlobal.postMessage({ type: "paused", sec: nowSec, seekGen });
}

function setTrackPreset(payload: SetTrackPresetMsg): void {
  if (isStaleSeekGen(payload.seekGen, seekGen)) return;
  const state = trackState[payload.trackIndex];
  const sink = state ? sinkFor(state) : null;
  if (!sink) return;
  // A delayed restore reply must not clear a manual preset the user just picked.
  if (typeof payload.seekGen === "number" && state.override && !payload.override) return;
  sink.setPreset((payload.regions ?? []) as SF2Region[]);
  state.waitingForPreset = false;
  state.override = !!payload.override;
  state.presetIndex = payload.presetIndex ?? null;
  postPlaybackDebug({
    kind: "presetApplied",
    trackIndex: payload.trackIndex,
    presetIndex: state.presetIndex,
    override: state.override,
  });
}

function runTick(): void {
  if (!playing || !song) return;
  const nowSec = startSec + (performance.now() - startPerf) / 1000;
  const lookahead = nowSec + 0.03;

  for (let i = 0; i < song.tracks.length; i += 1) {
    const track = song.tracks[i];
    const state = trackState[i];
    if (!state?.port) continue;
    const sink = sinkFor(state);
    if (!sink) continue;
    if (state.waitingForPreset) continue;
    while (state.nextEventIndex < track.playEvents.length) {
      const ev = track.playEvents[state.nextEventIndex];
      if (ev.sec > lookahead) break;
      if (ev.type === "program") {
        if (!state.override) {
          state.waitingForPreset = true;
          postPlaybackDebug({
            kind: "programChangeRequest",
            trackIndex: i,
            eventSec: ev.sec,
            program: ev.program,
            bank: ev.bank,
          });
          workerGlobal.postMessage({
            type: "programChangeRequest",
            trackIndex: i,
            program: ev.program,
            bank: ev.bank,
            seekGen,
          });
          state.nextEventIndex += 1;
          break;
        }
      } else if (ev.type === "noteOn") {
        sink.noteOn(ev.channel, ev.note, ev.velocity);
        postPlaybackDebug({
          kind: "noteOn",
          trackIndex: i,
          eventSec: ev.sec,
          note: ev.note,
          velocity: ev.velocity,
        });
        state.active.add(`${ev.channel}:${ev.note}`);
      } else if (ev.type === "cc" || ev.type === "pitchBend" || ev.type === "channelPressure" || ev.type === "polyPressure") {
        // Timed controller -> same track worklet, same MIDI channel -> engine controller/modulator state.
        if (ev.type === "cc") sink.controlChange(ev.channel, ev.controller ?? 0, ev.value);
        else if (ev.type === "pitchBend") sink.pitchBend(ev.channel, ev.value);
        else if (ev.type === "channelPressure") sink.channelPressure(ev.channel, ev.value);
        else sink.polyPressure(ev.channel, ev.note ?? 0, ev.value);
      } else if (ev.type === "noteOff") {
        sink.noteOff(ev.channel, ev.note);
        state.active.delete(`${ev.channel}:${ev.note}`);
      }
      state.nextEventIndex += 1;
    }
  }

  if (nowSec - lastTickEmit > 0.09) {
    workerGlobal.postMessage({ type: "tick", sec: nowSec, seekGen });
    lastTickEmit = nowSec;
  }

  if (nowSec >= song.durationSec) {
    clearTimer();
    stopNotes();
    playing = false;
    workerGlobal.postMessage({ type: "ended", sec: song.durationSec, seekGen });
  }
}

workerGlobal.onmessage = (event: MessageEvent<InboundMsg>) => {
  const msg = event.data;
  if (msg.type === "setDebugPlayback") {
    debugPlayback = !!msg.enabled;
    debugEventSeq = 0;
    return;
  }

  if (msg.type === "loadMidi") {
    try {
      seekGen = applyInboundSeekGen(msg.seekGen, seekGen);
      pauseInternal();
      song = parseMidiBuffer(msg.midiData);
      trackState = (song.tracks ?? []).map((t) => ({
        nextEventIndex: 0,
        active: new Set<string>(),
        override: false,
        waitingForPreset: false,
        presetIndex: null,
        port: ports.get(t.index) ?? null,
        channels: [...new Set(t.playEvents.map((e) => e.channel))],
        sink: null,
      }));
      workerGlobal.postMessage({ type: "songLoaded", song, seekGen });
    } catch (err) {
      workerGlobal.postMessage({ type: "error", message: err instanceof Error ? err.message : String(err) });
    }
    return;
  }

  if (msg.type === "attachPorts") {
    for (const rec of msg.ports ?? []) {
      ports.set(rec.trackIndex, rec.port);
    }
    for (let i = 0; i < trackState.length; i += 1) {
      trackState[i].port = ports.get(i) ?? null;
    }
    return;
  }

  if (msg.type === "setMixBase") {
    mixBase.set(msg.trackIndex, { cc7: msg.cc7, cc10: msg.cc10, cc11: msg.cc11 });
    return;
  }

  if (msg.type === "setTrackPreset") {
    setTrackPreset(msg);
    return;
  }

  if (msg.type === "play") {
    if (!song) return;
    seekGen = applyInboundSeekGen(msg.seekGen, seekGen);
    const sec = Math.max(0, Math.min(song.durationSec, msg.startSec ?? 0));
    startSec = sec;
    startPerf = performance.now();
    debugEventSeq = 0;
    postPlaybackDebug({ kind: "play", eventSec: sec });
    for (let i = 0; i < song.tracks.length; i += 1) {
      const track = song.tracks[i];
      const state = trackState[i];
      if (!state) continue;
      state.nextEventIndex = nextEventIndexAt(track.playEvents, sec);
      state.active.clear();
    }
    restoreControllers(sec);
    restorePrograms(sec);
    lastTickEmit = sec;
    clearTimer();
    timer = setInterval(runTick, 5);
    playing = true;
    return;
  }

  if (msg.type === "pause") {
    pauseInternal();
    return;
  }

  if (msg.type === "seek") {
    if (!song) return;
    seekGen = applyInboundSeekGen(msg.seekGen, seekGen);
    const sec = Math.max(0, Math.min(song.durationSec, msg.sec ?? 0));
    stopNotes();
    for (let i = 0; i < song.tracks.length; i += 1) {
      const track = song.tracks[i];
      const state = trackState[i];
      if (!state) continue;
      state.nextEventIndex = nextEventIndexAt(track.playEvents, sec);
      state.active.clear();
    }
    restoreControllers(sec);
    restorePrograms(sec);
    startSec = sec;
    startPerf = performance.now();
    lastTickEmit = sec;
    workerGlobal.postMessage({ type: "tick", sec, seekGen });
  }
};
