# 2026-12-01 Juniper Blue: three drafts

Published: Gravel Sermon (d3, revised to v3). Mingus-style bass-led minor swing, Bb minor, 152 BPM, about 169 s. Tenor (GM66) lead, baritone (GM67) harmony, piano, upright bass, kit.
https://compose.grepawk.com/s/gravel-sermon-73mrw4c2

## d1 Peat Smoke: dark baritone ballad, C minor, 63 BPM, bari, piano, bass two-feel, brushes. 72 bars, 279 s.
- Lyrical AABA, minor ii-Vs, Abmaj7#11 colour. Long and static; second ballad in the catalogue (Ember Hour).
- Stems: bari -41.1 (patch hot at vol 100), piano -47.8, bass -44.1, drums -55.3 (inaudible brushes).

## d2 Oxbow Vespers: low-clarinet chamber jazz, E minor, 92 BPM straight, clarinet, trombone counterline, quartal piano, bass, brushes. 80 bars, 211 s.
- Folk-like hook, Em9/Cmaj7#11 colour. Very dark (>4k -30 dB) but stiff, little jazz groove.
- Stems: clar -39.7 (hot), tbn -50.2 (buried), piano -48.1, bass -43.0, drums -54.7.

## d3 Gravel Sermon: bass-led Mingus swing. 105 bars, 167 s.
- Written two-bar bass ostinato under intro, A sections and coda; rising F-Ab-Bb-Db hook answers it.
- AABA head, tenor solo, bass solo chorus, head out from the bridge, riff coda.
- Stems: tenor -44.2, bari -43.2 (as loud as the lead), piano -47.8, bass -38.7, drums -52.6.

## Pick: d3
Strongest hook and the bass is the star (fits the more-bass rule). New style for Juniper Blue.

## Revision (v2, v3 published), `d3r.py`
- Bari vol 84 -> 70; tenor velocity +4; bass vel 96 -> 92, vol 66 -> 62; drums vel 64 -> 74, vol 64 -> 72.
- Tenor solo: written 4-bar call at the bridge; horn guide-tone backgrounds behind the bass solo's 2nd A; bari pads higher (Bb2-Ab3).
- v3: pans tenor 61, bari 68.
- v2 stems: tenor -43.7, bari -46.1, piano -47.7, bass -40.1, drums -48.5 dB.
- v3 mix: peak -2.8 dBFS, 0 clipped, sections -17.8 to -19.9, L/R 1.00-1.04. Below 250 Hz -2.0 dB, above 4 kHz -20.5 dB (18.5 dB gap). Tenor F3-F5, piano C2-Ab4, bass A1-Eb3.

## Lessons
- Bari patch 67 is hot (vol 100 led a ballad by 3 dB over bass); ~70 sits 2-3 dB under tenor 124.
- Clarinet 71 is hot too (~-40 at vol 96); trombone at vol 62 disappears under it.
- Brushes at drums vel 56-58 are inaudible (-55 dB); swing kit needs vel ~74.
- Pan 58 gives L/R ~1.45 on a lead stem; 61 is enough.

## Reproduce
`python3 d3r.py d3v3` then `node render.mjs d3v3`. Stems: `python3 stems.py d3v2`, `NORM=none bash q.sh d3v2S<track>...`, `python3 stemlev.py d3v2`. Bands: `python3 bands.py <wav>`. Sections: `python3 an.py <wav> plan_<V>.json`. Lint: `python3 d3r.py lint`.
