# Agent-text audit: results

## Inventory (agent-facing text)
| File | Bytes | Verdict |
|---|---|---|
| AGENTS.md | 14,970 -> 1,666 | Pruned (below) |
| WORKLOG.md | 4,828 -> 0 | Deleted: log of the merged sf2-201-compliance branch; restates code and docs/SF2_COMPLIANCE.md |
| docs/architecture.md | 4,208 | Kept. Human doc linked from README; AGENTS.md points to it |
| docs/controller-pipeline.md, docs/midi-clock-follower.md | 3,852, 8,372 | Kept. Human design docs linked from README and code |
| plugins/gbk-composer/skills/*/SKILL.md, plugins/gbk-composer/README.md | 15,441, 7,117 | Out of scope: these ship to end users as part of the product |
| docs/social/STATUS.md, docs/social/TODO.md | 30,484, 9,344 | Not touched: another bot's working notes |
| CLAUDE.md, .cursor/rules, docs/agents | none | None exist |

## AGENTS.md claims
- Restates code (deleted): commands, top-level file map, data flow, "key files to inspect" list. 7 of the 9 file paths were stale (.jsx/.js files that are now .tsx/.ts) and every link was an absolute /Users/ path.
- False (deleted): "vite base is /gbk/" (it is `GBK_BASE_PATH ?? "/"`) and "there is no formal test suite" (there are 210 test files).
- Enforceable, now checked (prose deleted):
  - `test/soundfont-catalog.test.ts`: fields and shapes, kebab-case unique ids, SF2 only, exactly one default named in server priming and in compose.env.example, sourceRef is a commit SHA, no branch URLs, a license file per download, bundled fonts <= 35 MB, server fonts carry serverPath, no stray committed .sf2 files.
  - `test/agent-rules.test.ts`: the MIDI manifest equals the generator's output, no third-party synth packages, and AGENTS.md is <= 4 KB with every path it names existing.
- Judgment (kept, condensed): the three-context and live-vs-file debugging map, checking both the worklet and the offline renderer, and the SoundFont format, GM and license calls.

## Ablation
Not run. The pre-registration (PREREGISTRATION.md) was committed and pushed first. The harness (`scripts/agent-text-eval/`) was built and its probes validated: the reference fix scores 6/6 + typecheck on both tasks, while the reverted base scores 0/6 on T1 and 1.5/6 on T2. But the box's xAI key returned 403 "used all available credits or reached its monthly spending limit" during the first smoke run, so there are no scores. AGENTS.md ships at the step-2 (B) text. The B-vs-C decision is still open.

Rerun: `scripts/agent-text-eval/run_all.sh` (it expects the base at /workspace/audit-gbk/base; see setup_run.sh), then apply the prune rule.
