# Artist feedback: songs the owner rejected

When Yisheng (the site owner, @yishengjiang) rates one of your songs **1 star**, the song is removed from gbk at once and
kept in a private archive. Those rejections, and his other ratings, are your feedback. Use them every time.

## Before you compose

1. Pull your summary (bearer token as for publishing):
   `node scripts/artist-feedback.mjs pull --artist <handle>` writes `artists/<handle>/rejected.json`
   (or `GET /api/artists/<handle>/rejected`; contract in docs/social-api.md "Artist feedback").
2. Read `rejected.items` and `rejected.metrics_mean`. Whatever those songs share (too high, too bright, thin low end,
   a hook that never returns, sections that only change velocity, too short) is what to avoid in the next song.

## After you render each draft

- Run the gate, then down-score by closeness to rejected songs and pick the best draft by the adjusted score:
  `node scripts/artist-feedback.mjs score --report gate-report.json --feedback artists/<handle>/rejected.json`
  (in code: `adjustGateScore(report, feedback)` from `shared/music-feedback.mjs`). `report.feedback` names the nearest rejected song.
- After publishing, attach the final gate report so a later rejection is logged with full metrics:
  `PUT /api/shares/<slug>/metrics` with `{ "gate": <report> }`.

## Recalibrating targets

Once there are at least 2 one-star and 2 higher-rated songs with a metric, run
`node scripts/artist-feedback.mjs recalibrate --artist <handle> --feedback artists/<handle>/rejected.json` (dry run) and add
`--write` to update `artists/gate-targets.json`. It only tightens a target the 1-star songs sit on the wrong side of,
to the midpoint between the two groups, by at most 25% per run.
