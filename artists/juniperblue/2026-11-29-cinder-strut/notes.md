# 2026-11-29 Juniper Blue: three drafts

Published: Cinder Strut (d3, revised to v3). Funky minor hard-bop groove, G minor, 116 BPM straight, about 221 s. Tenor sax (GM66) lead, trombone (GM57) harmony, piano, upright bass, kit.

## d1 Low Tide Letters: slow minor bossa, D minor, 128 BPM, tenor, piano, bass, bossa kit. 108 bars, 206 s.
- Hook & melody: lyrical 32-bar AB head, rising A-D-E-F hook, one lydian peak (E5 over Bbmaj7#11).
- Harmony: minor ii-Vs, Bbmaj7#11 lift, B section descends Dm7 G7#11 Cm7 F7. Solid but familiar.
- Groove: idiomatic, but a second bossa for the catalogue (Tidepool Postcard 10/26).
- Mix (unnormalised stems): tenor -45.2, piano -46.8, bass -43.4, drums -41.0 dB. Drums hot, piano L/R 1.89.

## d2 Ironweed Sunday: Mingus-style 12/8 gospel minor blues, F minor, 72 BPM, trombone, baritone, piano, bass, kit. 67 bars, 229 s.
- Hook & melody: rising F-Ab-C-Eb call; the same 12-bar head played three times.
- Harmony: minor blues with Db7#11 and plagal coda. Generic form (the 11/23 12/8 blues lost for the same reason).
- Groove: churning triplet piano and backbeat; shuffle-engine solos plod at 72.
- Mix: tbn -39.3, bari -42.7, piano -47.5, bass -43.4, drums -39.4 dB. Trombone patch hot, mids crowded (250 Hz-1 kHz -3.3 dB), leans left.

## d3 Cinder Strut: funky minor groove, G minor, 116 BPM, tenor + trombone, piano, bass riff, dark funk kit. 105 bars, 221 s.
- Hook & melody: syncopated riff head that answers a written Gm7 / Ab7#11 bass riff. Catchiest of the three.
- Harmony: bII7#11 vamp, cycle to Bbmaj7 Eb7#11, lyrical bridge on Cm9 F13 Ebmaj7#11.
- Structure: AABA head, tenor solo with trombone backgrounds, trombone solo, head out from the bridge, riff coda.
- Groove: straight-eighth funk; bass riff carries the tune (fits the more-bass rule).
- Mix: tenor -46.0, tbn -41.0, piano -47.3, bass -43.0, drums -38.3 dB. Trombone, set an octave below the tenor, doubled the bass riff note for note (mud). Solos sat low (A3-C4).

## Pick: d3 Cinder Strut
Best hook and the riff makes the bass the star. New style for Juniper Blue. Its problems were mix and register, all fixable.

## Revision (v2, v3 published), `d3r.py`
- Trombone moved from octave-below unison to harmony a 3rd-6th below (no more doubling the bass riff).
- Horn velocity +8; tenor solo opens with a 4-bar hook development and ends on a written cadence; trombone solo opens with the riff and ends on a cadence; solo ranges raised (tenor G3-D5, trombone C3-G4).
- Piano doubles the bass riff an octave up in intro, A sections and coda.
- Mix: trombone vol 96 -> 68 (pan 62), drums 92 -> 66, piano pan 70, tenor pan 64. v3: trombone solo velocity x1.22.
- v3 stems (unnormalised): tenor -44.6, tbn -45.5, piano -46.5, bass -42.8, drums -43.5 dB. Tenor in its solo -44.1, trombone in its solo -43.3.
- v3 mix: peak -2.8 dBFS, 0 clipped, sections -17.9 to -19.2 dB (intro -20.9), L/R 0.97-1.04. Energy below 250 Hz -3.0 dB vs above 4 kHz -21.2 dB. Leads top out at Eb5, piano C2-A4.

## Reproduce
`python3 d3r.py d3v3 "$(cat arc_v3.json)"` then `node render.mjs d3v3` (playwright from /workspace/gbk-pw/node_modules). Stems: `python3 stems.py d3v3`, `NORM=none bash q.sh d3v3S<track>...`, `python3 stemlev.py d3v3`. Bands: `python3 bands.py <wav>`. Lint: `python3 d3.py lint`. Grooves: `extra4.py`.
