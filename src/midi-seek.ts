/** Program/bank applied when no program event exists strictly before the seek target. */
export const DEFAULT_PROGRAM_BANK = { program: 0, bank: 0 } as const;

export type SeekProgramEvent = {
  type: string;
  sec: number;
  seq?: number;
  program?: number;
  bank?: number;
};

export type ProgramBank = { program: number; bank: number };

/**
 * Last program+bank strictly before `targetSec`. Events at the target stay in the
 * playback queue and are not pre-applied. Same-timestamp events respect `seq`
 * (the last seq wins).
 */
export function programBankBefore(
  playEvents: readonly SeekProgramEvent[],
  targetSec: number,
): ProgramBank {
  let found: { program: number; bank: number; sec: number; seq: number } | null = null;
  for (const ev of playEvents) {
    if (ev.type !== "program") continue;
    if (!(ev.sec < targetSec)) continue;
    const seq = ev.seq ?? 0;
    if (!found || ev.sec > found.sec || (ev.sec === found.sec && seq >= found.seq)) {
      found = { program: ev.program ?? 0, bank: ev.bank ?? 0, sec: ev.sec, seq };
    }
  }
  return found ? { program: found.program, bank: found.bank } : { ...DEFAULT_PROGRAM_BANK };
}

/** Index of the first event at or after `targetSec`, or `playEvents.length` if none. */
export function nextEventIndexAt(playEvents: readonly { sec: number }[], targetSec: number): number {
  const idx = playEvents.findIndex((ev) => ev.sec >= targetSec);
  return idx >= 0 ? idx : playEvents.length;
}

/**
 * Whether a restore should emit `programChangeRequest` and hold notes until the
 * preset reply arrives. No port means we must not leave `waitingForPreset` stuck;
 * a manual override is left alone.
 */
export function seekRestoreDecision(opts: {
  override: boolean;
  hasPort: boolean;
  playEvents: readonly SeekProgramEvent[];
  targetSec: number;
}): ProgramBank & { emitProgramChange: boolean; waitingForPreset: boolean } {
  const preset = programBankBefore(opts.playEvents, opts.targetSec);
  const emitProgramChange = !opts.override && opts.hasPort;
  return { ...preset, emitProgramChange, waitingForPreset: emitProgramChange };
}

/** True when `messageSeekGen` is a number strictly less than `currentSeekGen`. Missing seekGen is never stale (manual overrides). */
export function isStaleSeekGen(messageSeekGen: number | undefined | null, currentSeekGen: number): boolean {
  return typeof messageSeekGen === "number" && messageSeekGen < currentSeekGen;
}

/** Worker-side seekGen: prefer the host's token, otherwise increment. */
export function applyInboundSeekGen(messageSeekGen: number | undefined, currentSeekGen: number): number {
  return messageSeekGen ?? currentSeekGen + 1;
}
