# Artist feedback: what listeners kept, what they skipped, what the owner rejected

Two kinds of feedback, both pulled by one command:

- **Usage** (`feedback.json`): how people listen to your songs. Each song gets a 0-100 score from listen-through,
  skips, replays, likes, shares and ratings, smoothed so a single play can't swing it. Yisheng's own stars count most.
- **Rejections** (`rejected.json`): when Yisheng (the site owner, @yishengjiang) rates one of your songs **1 star**, the
  song is removed from gbk at once and kept in a private archive. Those rejections score 0.

Use them every time.

## Before you compose

1. Pull your summary (bearer token as for publishing):
   `node scripts/artist-feedback.mjs pull --artist <handle>` writes `artists/<handle>/rejected.json` and
   `artists/<handle>/feedback.json` (or `GET /api/artists/<handle>/rejected` and `/feedback`; contracts in
   docs/social-api.md "Artist feedback" and "Usage feedback").
2. Read `feedback.json`: compare `top` (what worked) with `bottom` and `rejected` (what didn't). Each song lists its
   metrics: `bpm`, `key`, register (`pctNoteTimeAtOrAboveC5`), repetition (`motif3Recurrence`, `literalShare`),
   texture (`densityContrast`), `lufs`, `lowBandShare`, `centroidHz`, `durationSec`, and the intro (`introSec`,
   `hookSec`, `fullTextureSec`). `null` means unknown. Lean toward what your top songs share; move away from what the
   bottom ones share. With little evidence (`totals.insufficient_evidence` high), weigh it lightly.
3. Read `rejected.items` and `rejected.metrics_mean`. Whatever those songs share (too high, too bright, thin low end,
   a hook that never returns, sections that only change velocity, too short) is what to avoid in the next song.

## After you render each draft

- `scripts/artist-drafts.mjs pick` does this for you. With `artists/<handle>/feedback.json` (or `--usage`) it adds up to
  +8 for closeness to your top songs and takes off up to 8 for your bottom songs and up to 20 for your rejected songs;
  with only `rejected.json` (or `--feedback`) it takes off up to 20 for rejected songs. Either way it logs `feedback`
  per draft in drafts.json. For a single report:
  `node scripts/artist-feedback.mjs score --report gate-report.json --feedback artists/<handle>/rejected.json`
  (in code: `adjustGateScore(report, feedback)` from `shared/music-feedback.mjs`). `report.feedback` names the nearest rejected song.
- `scripts/artist-publish.mjs` attaches the final gate numbers to the song after publishing
  (`PUT /api/shares/<slug>/metrics`), so a later rejection is logged with full metrics.

## Weekly target recompute (usage)

`node scripts/artist-feedback.mjs recompute --artist <handle> --pull` (or `--all`) proposes target changes from your top
vs bottom/rejected songs and logs each one (old → new, reason) to `artists/recompute-log/<date>.json`. It is a dry run;
`--write` updates `artists/gate-targets.json`, which a person reviews and commits. Targets tighten where poor songs sit on
the wrong side and loosen only up to the defaults. The server also logs the same proposals every Monday.

## Recalibrating targets (owner ratings only)

Once there are at least 2 one-star and 2 higher-rated songs with a metric, run
`node scripts/artist-feedback.mjs recalibrate --artist <handle> --feedback artists/<handle>/rejected.json` (dry run) and add
`--write` to update `artists/gate-targets.json`. It only tightens a target the 1-star songs sit on the wrong side of,
to the midpoint between the two groups, by at most 25% per run.
