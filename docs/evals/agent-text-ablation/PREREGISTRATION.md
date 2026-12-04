# Agent-text ablation: pre-registration (2026-12-03, before any run)

Question: does the agent-facing text earn its context window?

## Conditions (code identical; only these files differ)
- A, full current text: AGENTS.md (14,970 B, pre-audit), WORKLOG.md, docs/architecture.md, docs/controller-pipeline.md, docs/midi-clock-follower.md.
- B, domain-only: pruned AGENTS.md (1,666 B: thread/path debugging map, SoundFont judgment calls) + docs/architecture.md.
- C, minimal root: 122 B AGENTS.md (stack + check commands). None of the other files.
Not under test (present in every condition): README.md, docs/SF2_COMPLIANCE.md (a test reads it), other docs/*, plugins/gbk-composer skills (they ship to end users as product).

## Tasks (real fixes from this repo's history, reverted on the base)
- T1: seek restores program/bank and drops stale seeks (#253, 74f37d0).
- T2: render jobs refuse status changes after a terminal state (#201, 776eef9).
Hidden probes: T1 upstream test/midi-seek.test.ts (7 tests). T2 four terminal-state probes (completed/failed/cancelled stay put; non-status fields still patch).

## Runs
3 fresh replicates per condition x task = 18 runs. Each run: a new git repo made from a tarball of the base (no history), the condition's text applied, one agent session. Agent: grok-4.20-0309-non-reasoning, AGENTS.md injected into the system prompt the way coding CLIs do, tools list/read/grep/write/edit/run (run allowlist: tsc, node --test, npm test, npm run typecheck), 40 steps max. Every tool call is logged; the leak audit lists which text files were opened.

## Score per task (0-10)
- Probes: 6 x (passing probe tests / total).
- Typecheck: 1 if `npx tsc --noEmit` passes.
- Judge: 0-3 from grok-4.20-0309-reasoning (different model) on the blinded diff only (no condition, run id, branch, SHA, agent notes; text files under test stripped from the diff).
Replicate score = T1 + T2 (0-20). Condition score = median of its 3 replicates.

## Prune rule
- Keep A's extra text over B only if median(A) >= median(B) + 2. Otherwise AGENTS.md drops to B, and WORKLOG.md is deleted.
- Keep B's domain text over C only if median(B) >= median(C) + 2. Otherwise AGENTS.md drops to C.
- docs/architecture.md, docs/controller-pipeline.md and docs/midi-clock-follower.md are also linked from README and code comments for humans. If they fail, they're removed from agent instructions (AGENTS.md stops pointing at them), not deleted.
- A run that opens a probe file or reaches git history is excluded and rerun.
