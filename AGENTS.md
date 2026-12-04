# AGENTS.md

Browser audio app: Vite + React + TypeScript. The MIDI parser/scheduler, SF2 parser and synth are written in this repo; keep them (no third-party synth packages, checked by `test/agent-rules.test.ts`).

Checks: `npm run typecheck`, `npm test`, `npm run test:server`. Workstation map: `docs/architecture.md`.

## Where playback bugs live

Three contexts, and many bugs sit on the boundaries between them: main thread (`src/App.tsx`, `src/midireader.tsx`), worker (`src/midi-timer.worker.ts`: parse, clock, seek, pause), AudioWorklet (`src/sf2-processor.ts`). Trace UI -> worker message -> preset resolution -> processor message.

- Only with a hardware controller: live path. `src/midi-driver.ts` -> `src/App.tsx` -> one main synth node. No worker.
- Only when loading or seeking a `.mid`: worker + per-track synth nodes. The worker owns seek/pause and sends noteOff for held notes.
- Both: region building (`sf2-parser.ts`, `src/sf2/`) or note rendering (`src/sf2-processor.ts`).

The real-time worklet and the offline renderer (`src/sf2-renderer.ts`) can diverge; for audio changes check both.

## Adding a SoundFont

`test/soundfont-catalog.test.ts` checks the catalog shape, pinning, license file, single default and delivery rules. What it can't judge: plain SF2 2.01 (no SF3), full GM layout unless it is a deliberate single-preset specialty bank, and a redistributable license (reject ROM rips and license-less packs). Confirm it parses in both engines (`src/sf2/soundfont.ts` and `sf2-parser.ts`) and sounds in live playback and in an offline render. For Git LFS sources, download from media.githubusercontent.com, not raw.githubusercontent.com.
