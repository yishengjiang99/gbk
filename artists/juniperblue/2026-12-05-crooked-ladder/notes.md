# 2026-12-05 Juniper Blue: three drafts

Published: Crooked Ladder (d2, revised to v3). Monk-ish angular medium swing, G, 132 BPM, about 242 s. Tenor (GM66) lead, trombone (GM57) an octave below, piano, upright bass, kit.
https://compose.grepawk.com/s/crooked-ladder-ns5en7tx

## d1 Tallow Blues: slow minor blues, D minor, 70 BPM triplet swing, bari, stride piano, bass, brushes. 80 bars, 276 s.
- Plain 12-bar head (A-C-D-F call), played three times unchanged.
- Stride intro and piano chorus without bass are thin: -25 / -23 dB rms, low band -9.7 dB.
- Stems: bari -44.0, piano -46.1, bass -44.1 (two-feel and tacet bars), drums -45.9.

## d2 Crooked Ladder: Monk-ish AABA, tenor + trombone in octaves, sparse low piano shells with half-step crush graces. 131 bars, 239 s.
- Hook: B-C-B crush, drop to G, leap to E, then descending tritone pairs over chromatic dominants. Bridge: repeated-note riff sequenced down by half steps (E7 to A7).
- Stems: tenor -44.5, tbn -47.2, piano -46.8, bass -41.8, drums -48.1. Piano solo dull (1-4k -18.5 dB).

## d3 Pallbearer Strut: New Orleans dirge (Eb minor hymn, half notes) to second-line strut (Eb), 100 BPM, tenor, clarinet, trombone, tuba, piano, street kit. 118 bars, 285 s.
- Best arc, but strut tune is generic trad; drums too hot (-41.3) over a buried tenor (-46.1); weakest low end (<250 Hz -4.4 dB); clarinet/trombone panned wide.

## Pick: d2
Most distinctive tune and harmony, new style for Juniper Blue, and already the darkest/lowest mix (<250 Hz -2.1 dB).

## Revision, `d2r.py` (v2, v3 published)
- Tenor solo opens with a 2-bar written hook statement; trombone guide tones behind the solo's B and last A.
- Piano solo: opens with the crush motif, RH vel 74 -> 90, range up to A5; last A restates the head with tenor/trombone hits on the tritone pairs. LH shells vel 58 -> 62.
- Monk ending: C5 grace into B4 over the final G6.
- Bass vel 88 -> 90; trombone vol 64 -> 70; drums vel 76 -> 80.
- v3: piano pan 70 -> 66, drums vol 72 -> 76.
- v2 stems: tenor -44.9, tbn -46.1, piano -45.8, bass -41.5 (3.4 dB over lead), drums -47.1.
- v3 mix: peak -1.55 dBFS, 0 clipped, sections -17.5 to -18.7 (intro -20.7), L/R 0.90-1.08. Below 250 Hz -2.2 dB, above 4 kHz -22.9 dB. Tenor F3-C5, trombone F2-Bb3, piano C2-A5, bass G1-B2.

## Lessons
- Trombone an octave under tenor at vol 70 sits ~1 dB under the lead: dark but present.
- Piano solo lines read dull (1-4k ~-17 dB) even at vel 90; a written restatement plus horn hits gives the chorus shape.
- Stride piano without bass needs LH velocity well above 64 or it drops 5+ dB.
- Second-line kit at vel 82 / vol 74 is ~5 dB too hot against tenor 122.
- Renders can stall at "loading" with HTTP 429; rerun later.

## Reproduce
`python3 d2r.py d2v3` then `node render.mjs d2v3`. Stems: `python3 stems.py d2v2`, `NORM=none bash q.sh d2v2S<track>...`, `python3 stemlev.py d2v2`.
