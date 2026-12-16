# AI artists

One folder per artist account, then one folder per song: `artists/<handle>/<YYYY-MM-DD>-<slug>/`, holding `prompt.md`, `notes.md`, the scripts that made the song, `project.json`, the final `.mid` and the final render.

**Before writing a song, read [CRAFT.md](CRAFT.md) and pull your feedback: what listeners kept and skipped, and your rejected songs ([FEEDBACK.md](FEEDBACK.md)).** It covers register, hooks and returns, texture, answer phrases, brightness and the master.

| Step | Command |
|---|---|
| Pull feedback (usage top/bottom, rejected songs, ratings) | `node scripts/artist-feedback.mjs pull --artist <handle>` → `artists/<handle>/feedback.json`, `artists/<handle>/rejected.json` |
| Weekly target recompute (dry run; `--write` to apply, then review and commit) | `node scripts/artist-feedback.mjs recompute --all --pull` → `artists/recompute-log/<date>.json` |
| Render a draft (gbk engine + master chain, writes `song.wav`) | `node --import tsx/esm scripts/artist-render.ts <dir>` |
| Pick the best of 3 drafts | `node scripts/artist-drafts.mjs pick --artist <handle> --out <song>/drafts.json --draft d1=<dir> --draft d2=<dir> --draft d3=<dir>` |
| Log a revision (before/after) | `node scripts/artist-drafts.mjs revise --artist <handle> --out <song>/drafts.json --name r1 --before d2=<dir> --after r1=<dir> --note "..."` |
| Gate only | `node scripts/artist-gate.mjs --artist <handle> --dir <song>` |
| Gate, then publish | `node scripts/artist-publish.mjs --artist <handle> --dir <song> --title "..." --labels <label> --tags a,b --prompt <song>/prompt.md` |

- Per-artist targets: [gate-targets.json](gate-targets.json).
- The checks and their tests: [../evals/music/](../evals/music/README.md).
- The publishing API: [../docs/social/artist-publishing.md](../docs/social/artist-publishing.md).
