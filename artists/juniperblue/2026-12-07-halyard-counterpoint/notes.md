# 2026-12-07 Juniper Blue: three drafts

Published: Halyard Counterpoint (d2, revised to v3). Pianoless cool jazz in the Mulligan vein, F major, 148 BPM, about 196 s. Baritone sax (GM67) lead, trombone (GM57) counterline, upright bass, drums. No piano.
https://compose.grepawk.com/s/halyard-counterpoint-nqpc7p8v

Work folder: /var/tmp/juniper-2026-12-07 (/workspace was full, 447 MB free). Scripts and notes copied to /workspace/juniper-2026-12-07. Fresh Chrome profile in the work folder; the old 3.8 GB profile was not needed.

## d1 Mooring Light: dark ballad, C minor, 58 BPM, tenor, low clarinet guide tones, piano, bass two-feel, brushes. 72 bars, 303 s.
- Hook: Eb-D-G, then a D5 #11 peak over Abmaj7#11. Lyrical, but the head plays 1.5 times and it runs 5 minutes.
- Piano solo dull (1-4k -16 dB). Tenor sections brightest of the day (>4k -18.7).
- Stems: tenor -45.1, clar -50.4 (buried), piano -46.9, bass -44.8 (only 0.3 over lead), drums -47.3.

## d2 Halyard Counterpoint: pianoless quartet, bari melody, trombone guide-tone counterline, two-feel A sections, walking bridge. 119 bars, 196 s.
- Hook: rising A-C-D-F, bluesy drop over Ab7, same shape a sixth lower over Gm7.
- Darkest mix: <250 Hz -2.1, >4k -26.0. Stems: bari -44.5, tbn -44.6, bass -41.1 (3.4 over lead), drums -46.3.
- Weak: 64 bars of generated solos; bridge counterline all half notes; pans a bit wide (L/R 1.28 / 0.79).

## d3 Ashfall Vigil: modal 6/8 slow burn (12/8 grid), B minor, 60 BPM, tenor, bari ostinato/harmony, quartal piano, pedal bass ostinato, 6/8 kit. 72 bars, 292 s.
- Groove and ostinato strong; melody simple; long static Bm vamp. Bari buried (-50.3).
- Stems: tenor -45.1, bari -50.3, piano -46.9, bass -43.2, drums -46.5. Mix >4k -20.8.

## Pick: d2
New style for Juniper Blue (pianoless counterpoint), the darkest and lowest mix, and the bass balance already on target.

## Revision, `d2r.py` (v2, v3 published)
- Bridge counterline rewritten: trombone moves where the bari holds (D7b9, Bbm6) and rises against its falling lines.
- Bari solo: hook opener, 28 bars, written cadence. Trombone solo cut to 16 bars, vel +10%, range D3-C5, hook opener and written cadence.
- New 16-bar trading section: 2-bar bari/trombone exchanges, then a written two-horn cadence into the head out.
- Trombone pads in the intro; coda ends bari F2 under trombone D4.
- Pans 60/68 -> 62/66. v3: bass x1.08 in two-feel sections and intro.
- v2 stems: bari -43.9, tbn -44.2, bass -41.1 (2.8 over lead), drums -46.4. L/R 1.13 / 0.90.
- v3 mix: peak -2.88 dBFS, 0 clipped, sections -17.2 to -18.6 (intro -21.6), L/R 0.97-1.03. Below 250 Hz -2.1 dB, above 4 kHz -25.9 dB. Bari F2-F4, trombone D3-A4, bass G1-Eb3.

## Lessons
- Tenor 66 at vol 124 is the brightest source (stem >4k -15 to -16 dB); bari and trombone sit 5-15 dB darker.
- Without piano, bari 74 + trombone 70 + bass 64 lands bass ~3 dB over lead without changes.
- Clarinet 71 guide tones at vol 70 / vel 72 vanish (-50). Bari ostinato at vol 70 / vel 72 also vanishes.
- Bass two-feel under a ballad sits level with the lead, not over it.
- Fresh Chrome profile works for WebMCP renders; no login needed.

## Reproduce
`python3 d2r.py d2v3 '{"bass@Head A1":1.08,"bass@Head A2":1.08,"bass@Head A3":1.08,"bass@Out A3":1.08,"bass@Intro":1.06}'` then `node render.mjs d2v3`. Stems: `python3 stems.py d2v2`, `NORM=none bash q.sh d2v2S<track>...`, `python3 stemlev.py d2v2`.
