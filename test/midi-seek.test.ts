import test from "node:test";
import assert from "node:assert/strict";

import {
  applyInboundSeekGen,
  isStaleSeekGen,
  nextEventIndexAt,
  programBankBefore,
  seekRestoreDecision,
  type SeekProgramEvent,
} from "../src/midi-seek.ts";

function program(
  sec: number,
  program: number,
  bank: number,
  seq: number,
): SeekProgramEvent {
  return { type: "program", sec, program, bank, seq };
}

function noteOn(sec: number, seq: number): SeekProgramEvent {
  return { type: "noteOn", sec, seq };
}

test("exclusive-before-target restore uses the latest program+bank strictly before the target", () => {
  const events = [
    program(0, 0, 0, 0),
    program(4, 41, 130, 1),
    noteOn(5, 2),
    program(10, 12, 0, 3),
  ];

  assert.deepEqual(programBankBefore(events, 4), { program: 0, bank: 0 });
  assert.deepEqual(programBankBefore(events, 5), { program: 41, bank: 130 });
  assert.deepEqual(programBankBefore(events, 10), { program: 41, bank: 130 });
  assert.deepEqual(programBankBefore(events, 12), { program: 12, bank: 0 });
});

test("seeking backward before a mid-song program change restores the default", () => {
  const events = [program(8, 19, 2, 0), noteOn(9, 1)];
  assert.deepEqual(programBankBefore(events, 8), { program: 0, bank: 0 });
  assert.deepEqual(programBankBefore(events, 3), { program: 0, bank: 0 });
  assert.deepEqual(programBankBefore([], 4), { program: 0, bank: 0 });
});

test("events at the target time are not included in pre-target restore", () => {
  const events = [program(5, 41, 130, 0), noteOn(5, 1)];
  assert.deepEqual(programBankBefore(events, 5), { program: 0, bank: 0 });
  assert.equal(nextEventIndexAt(events, 5), 0);
});

test("same-timestamp program events respect seq order and the last seq wins", () => {
  const events = [
    program(2, 4, 0, 1),
    program(2, 11, 8, 3),
    program(2, 7, 1, 2),
    noteOn(2, 4),
  ];
  assert.deepEqual(programBankBefore(events, 2.5), { program: 11, bank: 8 });
  assert.deepEqual(programBankBefore(events, 2), { program: 0, bank: 0 });
});

test("a program event at the target is queued once and not duplicated by restore", () => {
  const events = [
    program(0, 0, 0, 0),
    program(6, 41, 0, 1),
    noteOn(6, 2),
    noteOn(7, 3),
  ];
  const targetSec = 6;
  assert.deepEqual(programBankBefore(events, targetSec), { program: 0, bank: 0 });
  const startIndex = nextEventIndexAt(events, targetSec);
  assert.equal(startIndex, 1);
  const fired = events.slice(startIndex).filter((ev) => ev.sec === targetSec && ev.type === "program");
  assert.equal(fired.length, 1);
  assert.deepEqual(fired[0], program(6, 41, 0, 1));
});

test("two rapid seeks drop a delayed older tick and setTrackPreset reply", () => {
  let hostGen = 0;
  let workerGen = 0;

  hostGen += 1;
  workerGen = applyInboundSeekGen(hostGen, workerGen);
  assert.equal(workerGen, 1);
  assert.equal(isStaleSeekGen(1, workerGen), false);

  hostGen += 1;
  workerGen = applyInboundSeekGen(hostGen, workerGen);
  assert.equal(workerGen, 2);

  // Delayed tick and preset reply from the first seek are ignored.
  assert.equal(isStaleSeekGen(1, workerGen), true);
  assert.equal(isStaleSeekGen(1, hostGen), true);

  // Only the newer seek's preset and ticks apply.
  assert.equal(isStaleSeekGen(2, workerGen), false);
  assert.equal(isStaleSeekGen(2, hostGen), false);

  // Manual overrides omit seekGen and always apply.
  assert.equal(isStaleSeekGen(undefined, workerGen), false);
  assert.equal(isStaleSeekGen(null, workerGen), false);
});

test("restore emits a program change when a port exists and the track is not overridden", () => {
  const events = [program(4, 41, 130, 0)];
  assert.deepEqual(seekRestoreDecision({ override: false, hasPort: true, playEvents: events, targetSec: 8 }), {
    program: 41,
    bank: 130,
    emitProgramChange: true,
    waitingForPreset: true,
  });
  assert.deepEqual(seekRestoreDecision({ override: false, hasPort: false, playEvents: events, targetSec: 8 }), {
    program: 41,
    bank: 130,
    emitProgramChange: false,
    waitingForPreset: false,
  });
  assert.deepEqual(seekRestoreDecision({ override: true, hasPort: true, playEvents: events, targetSec: 8 }), {
    program: 41,
    bank: 130,
    emitProgramChange: false,
    waitingForPreset: false,
  });
  // Paused seek still emits so the synth is ready when play resumes.
  assert.equal(
    seekRestoreDecision({ override: false, hasPort: true, playEvents: events, targetSec: 8 }).waitingForPreset,
    true,
  );
});
