# 2026-12-03 Juniper Blue: three drafts

Published: Cobalt Mesa (d3, revised to v2). Horace Silver-style Latin/swing hard bop, C minor, 176 BPM, about 183 s. Tenor (GM66) lead, trombone (GM57) harmony, piano, upright bass, kit.
https://compose.grepawk.com/s/cobalt-mesa-7k5yyrvf

## d1 Thornwood Waltz: dark jazz waltz, E minor, 144 BPM in 3, tenor + trombone, piano, bass, brushes/sticks. 174 bars, 221 s.
- Lyrical 16-bar AABA, rising B-E-F#-G hook restated a fourth up; Em9/Cmaj7#11 colour, bridge through E7alt.
- Good melody, but the third waltz in the catalogue (Lantern Orchard was 11-27).
- Stems: tenor -44.6, tbn -46.3, piano -47.8, bass -39.6, drums -47.9.

## d2 Velvet Ash: slow bossa, Db major, 116 BPM, trombone lead, tenor harmony, piano, bass, brush bossa kit. 104 bars, 219 s.
- Darkest mix (low-high 25.7 dB) but stepwise, forgettable head; static groove; second bossa (Tidepool Postcard).
- Stems: tbn -44.0, tenor -48.3, piano -46.5, bass -40.3, drums -45.0.

## d3 Cobalt Mesa: Latin A sections (tumbao, montuno, ride/rim kit), swing bridge. 128 bars, 177 s.
- Catchiest riff hook, real form contrast, new style for Juniper Blue.
- Stems: tenor -44.6, tbn -45.7, piano -47.7, bass -38.9 (too hot), drums -45.5. Trombone solo dull/low.

## Pick: d3
Strongest hook and the Latin/swing switch gives the form shape; the others repeat recent styles.

## Revision (v2, published), `d3r.py`
- Intro 4 -> 8 bars with a horn riff in bars 5-8.
- Both solos open with a written hook statement.
- Bass vol 68 -> 62, vel 94 -> 90 (Latin) / 88 (walk). Piano vol 78 -> 84, comp vel +4. Trombone solo vel x1.15.
- v2 stems: tenor -44.7, tbn -45.2, piano -45.9, bass -41.1, drums -45.4.
- v2 mix: peak -2.1 dBFS, 0 clipped, sections -17.5 to -19.1. Below 250 Hz -2.4 dB, above 4 kHz -23.0 dB. Tenor F3-C5, trombone Bb2-Ab4, piano C2-G4, bass G1-C3.

## Lessons
- Bass vol 68 + vel 94 sits 5 dB over the lead. Vol 62, vel ~90 gives ~3.5 dB over: strong but not boomy.
- Trombone 57 at vol 66 matches tenor 66 at 124 within 1 dB.
- Trombone solos read dull (1-4k ~6 dB below tenor sections); +15% velocity helps.

## Reproduce
`python3 d3r.py d3v2 "$(cat arc_v2.json)"` then `node render.mjs d3v2`. Stems: `python3 stems.py d3v2`, `NORM=none bash q.sh d3v2S<track>...`, `python3 stemlev.py d3v2`.
