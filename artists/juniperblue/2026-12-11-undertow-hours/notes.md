# 2026-12-11 Juniper Blue: three drafts

Published: Undertow Hours (d1, revised to v3). Dark slow ballad, Eb minor, 64 BPM light swing, about 240 s. Tenor sax (GM66) lead, trombone (GM57) harmony/guide tones, low piano with LH roots, two-feel bass, brushes.
https://compose.grepawk.com/s/undertow-hours-fg7nv4vm

Work folder: /var/tmp/juniper-2026-12-11 (Playwright via node_modules -> /tmp/fc/node_modules; Chrome profile in the run folder). New helpers in j11.py: balladkit, balladbass, bolerobass, bolerocomp, bolerokit.

## d1 Undertow Hours: dark ballad, Eb minor, 64. Tenor, trombone, piano, two-feel bass, brushes. 63 bars, 240 s.
- Hook: pickup Bb-Eb-F to a held Gb over the minor line cliche (Ebm9 EbmM7 Ebm7 Ab13), climb to Eb5 over Cbmaj7, falling minor ii-V line. Bridge in Gb peaks on F5.
- Strongest, most singable melody; rich but clear harmony; fits the darker/lower brief best.
- Stems: tenor -48.2 (buried under trombone -46.0 and bass -44.5), piano -47.4, drums -57 (barely there). Generated piano solo meandered. Mix <250 -3.6, >4k -22.7.

## d2 Obsidian Stair: modal medium-up swing, F# minor dorian, 152. Tenor + trombone in parallel fourths, quartal piano, two-feel/walking bass, ride. 104 bars, 168 s.
- Quartal hook has energy, but the bridge is the A transposed up a minor third (sequence, derivative) and the 30-bar generated tenor solo is generic.
- Stems: tenor -46.4, tbn -45.6 (fourths louder than lead), bass -41.2 (5 dB over lead), drums -58. Mix <250 -2.2, >4k -23.7.

## d3 Candlewax Bolero: jazz bolero, B minor, 84 straight. Flugelhorn lead (vol 80), trombone harmony, bolero piano comp, bolero bass, bongos/congas/cross-stick. 72 bars, 211 s.
- Fresh style for Juniper but the 3+3+2 melody rhythm repeats almost every bar (monotonous); flugel brightest lead (1-4k -6.4, >4k -21.5); percussion hot (drums -43.8 stem, peaks -22).

## Pick: d1
Best tune and harmony, and the requested dark low ballad colour; its problems were balance and the generated piano solo, both fixable.

## Revision (d1r.py -> v2, v3)
- Written 8-bar piano solo over A2 changes (hook an octave up, chromatic D-Db-B-Ab over Bb7alt, Eb7alt pickup into the bridge); tenor paraphrases the out bridge (fills in the rests, second climb to F5) with trombone guide tones, harmony in the last A.
- v2: tenor vol 124 vel 104, tbn 64/vel 76, drums 82/vel 80 -> drums jumped 13 dB and mix got brighter (>4k -19.1); tenor is the main >4k source.
- v3: tenor vol 120 vel 98, bass vol 76 vel 92, drums vol 76 kit vel 78, piano solo line vel 94.
- v3 mix: peak -1.0 dBFS (loudness-normalised), 0 clipped, rms -18.9, sections -17.9 to -20.6, L/R 0.96-1.07. Below 250 Hz -2.2 dB, 1-4k -7.5, above 4 kHz -21.9 dB.
- v3 stems: tenor -45.7, trombone -49.3, piano -47.2, bass -41.8 (3.9 over lead), drums -45.5 active (-53 per section). Tenor Bb3-F5, trombone Db3-Db5, piano Bb1-Gb5, bass F1-C3; nothing >= C6.

## Lessons
- Drum track volume is very nonlinear: vol 66 -> 82 plus vel +6 raised the kit ~13 dB. Move drum vol in steps of 4-6.
- Tenor GM66: vel 96/vol 108 -> -48 dB stem; vel 98/vol 120 -> -45.7; it carries most of the >4 kHz energy in a ballad mix.
- gbk_create_project rejects keys like "F# minor (dorian)"; use plain "F# minor".

## Reproduce
`python3 d1r.py d1v3` then `node render.mjs d1v3`. Stems: `python3 stems.py d1v3`, `NORM=none bash q.sh d1v3S<track>...`, `python3 stemlev.py d1v3`, `python3 sec.py d1v3`.
