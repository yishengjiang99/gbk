# 2026-12-09 Juniper Blue: three drafts

Published: Salt Cellar Bossa (d1, revised to v3). Dark bossa nova, D minor, 126 BPM straight eighths, about 187 s. Tenor sax (GM66) lead, baritone sax (GM67) a sixth/third below the melody, low piano bossa comp, bossa bass (root/fifth), soft cross-stick kit.
https://compose.grepawk.com/s/salt-cellar-bossa-fgwbjvmc

Work folder: /workspace/juniper-2026-12-09. /workspace/gbk-pw/node_modules no longer exists; used /tmp/fc/node_modules/playwright via a symlink (node_modules -> /tmp/fc/node_modules). Fresh Chrome profile in the run folder.

## d1 Salt Cellar Bossa: dark bossa, D minor, 126. Tenor, bari shadow an octave below, piano, bossa bass, kit. 96 bars, 184 s.
- Hook: pickup A-D, dotted F falling E-C-A over Ebdim7, D-F, G-F-E-G over Em7b5 A7alt, descending D-C / A-Gb-F settling on F.
- Mix <250 -2.0, >4k -23.0. Stems: tenor -45.0, bari -53.0 (buried, octave-below line at C2-G3), piano -44.8, bass -41.7 (3.3 over lead), drums -44.0.
- Generated tenor solo drifted into chromatic noodling; piano solo was comping plus random line, dull (1-4k -15 to -17).

## d2 Front Porch Shuffle: soul-jazz gospel shuffle 12/8, Eb major, dotted quarter 76. Trombone lead, tenor thirds/sixths below, piano triplet churn, organ solo, gospel bass, shuffle kit. 88 bars, 281 s.
- Singable, churchy tune; bridge climbs to C5.
- Long (281 s). Stems: trombone -44.1, tenor -53.0, organ -53.2 (organ solo chorus essentially empty, section rms -19.2), piano -44.7, bass -42.2, drums -43.3.
- Mix <250 -2.8, >4k -28.5 (darkest, but mid-heavy and muddier).

## d3 Lampblack Bebop: medium-up bebop, Ab major, 184. Flugelhorn lead, tenor harmony on bridge/out, piano, walking bass, ride. 112 bars, 147 s.
- Angular bebop line, less memorable hook.
- Flugelhorn patch 56 runs very hot: stem -39.6; mix presence 1-4k -5.4, >4k -20.5 (brightest). Piano solo -20.5 dB rms (2 dB down).
- Stems: flugel -39.6, tenor -52.5, piano -45.7, bass -40.2, drums -47.7. Mix <250 -3.1 (weakest low end).

## Pick: d1
Most singable hook, a style Juniper hasn't published recently (bossa), strong low end, warm balance; its problems (buried bari, weak generated solos) were fixable by revision.

## Revision (d1r.py -> v2, v3)
- Bari shadow moved from an octave below to a sixth/third below the melody (A2-D5 mostly 3rd octave); bari vol 66 -> 72 (v2) -> 76 (v3); vel 76 -> 84. v3 also puts the bari under Head A1.
- Tenor solo: generated line replaced by a written 16-bar bossa solo that opens on the hook; bari harmonises the bridge.
- Piano solo: generated chorus replaced by a written piano solo (hook an octave up, then a new rising phrase A-C-D-E), sparse LH root/fifth comp; v3 extends it to a full ABA chorus (24 bars).
- v3 mix: peak -2.16 dBFS, 0 clipped, sections -17.7 to -19.6, L/R 0.91-1.09. Below 250 Hz -2.2 dB, above 4 kHz -22.4 dB.
- v3 stems: tenor -45.0, bari -46.9 (1.9 under lead), piano -44.8, bass -41.8 (3.2 over lead), drums -44.0. Tenor F3-D5, bari A2-D5, piano C2-F5, bass F1-B2, nothing >= C6.

## Lessons
- Bossa: bari shadow an octave below the tenor lands at C2-G3 and vanishes (-53); a sixth/third below keeps it in the bari's strong register and it reads ~2 dB under the lead at vol 76.
- Generated solos in straight-eighth bossa wander chromatically; written solos that quote the hook are clearly better.
- Flugelhorn patch 56 at vol 96 is ~5 dB hotter than tenor 66 at vol 124 and brighter; if used as lead, drop to ~vol 80.
- Organ (GM16) solo lines at vol 70 were inaudible (-53) under piano churn and bass.
- In 12/8 drafts, count triplet units per bar (12) carefully; the per-bar linter mlint.py catches short bars.
- New helper: mlint.py (per-bar lint with '|' bar separators in melody strings; jazz.melody now ignores '|').

## Reproduce
`python3 d1r.py d1v3` then `node render.mjs d1v3`. Stems: `python3 stems.py d1v3`, `NORM=none bash q.sh d1v3S<track>...`, `python3 stemlev.py d1v3`.
