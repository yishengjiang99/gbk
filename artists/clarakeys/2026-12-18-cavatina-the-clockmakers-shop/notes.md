# Cavatina in F Minor, "The Clockmaker's Shop"

English horn, cello and piano, 4/4, 28 bars, 1:35 (95.1 s including the render tail; Andante, about 80 bpm). A compact lyrical cavatina in ternary form (A-B-A') plus coda. The English horn sings in its warm middle register (F3 to Db5). Its hook rises through the F minor outline, C4-F4-G4-Ab4, and is answered by a sighing F4-Eb4-Db4 over D-flat major. The phrase climbs through B-flat minor to a long Db5 over D-flat and settles through C7 (with a chromatic Db4) onto the tonic. The middle section turns to A-flat major: the cello steps out of the bass and sings the sighing answer figure itself (F3-Eb3-Db3), then climbs Db3-F3-Ab3-Bb3, the hook's rise, under the English horn's Db5. The return ornaments the hook with a Bb4-Ab4 turn, reharmonizes the peak over D half-diminished (C-flat over F in the cello), and fills the descent with a stepwise run. The coda recalls the answer over D-flat and D half-diminished and ends on a low F3 over F minor. The low end is carried by the cello (opening on F2) and held piano bass octaves down to F1, with a bass fifth on beat 3 and soft tenor quarters.

## Draft critiques

All drafts were rendered with gbk's engine and master chain (`scripts/artist-render.ts`) and measured with the pre-publish gate, `analyze.py` and `spec.py`.

**Draft 1: Bourrée in G minor, bassoon and piano, 4/4 alla breve feel (35 bars, 1:33).** Rejected.
- Hook: a sturdy bourrée tune with an upbeat, D3-G3-Bb3-A3-G3-F#3, then a sequence up a step. Clear and danceable, and it recurs often (gate motif-3 recurrence 0.55, the best of the three).
- Harmony: plain minor-key diatonic writing (G minor, D7, C minor, a B-flat major trio, an E-flat touch in the return). Little colour.
- Structure: binary-with-repeats feel, A-A'-B-A-coda, square 8-bar blocks.
- Groove/phrasing: the bounce is good, but the rhythm is samey: 10 distinct bar rhythms in 35, the most common one 14 times. The lead dynamics are flat (velocity sd 4, gate warning). The piano rose above the bassoon 15 times and there were 6 parallel fifths/octaves against the bass.
- Register: bassoon 50-70, nothing at or above C5. Low band 0.251, just over the 0.25 floor; 42% thin-bottom frames; centroid 905 Hz.
- Clara Keys fit: fair. Bourrées have been tried as drafts before (G minor, A major, D major) and rejected as too dance-like, and this one has the same problem.

**Draft 2: Cavatina in F minor, English horn, cello and piano, 4/4 (28 bars, 1:35).** Chosen.
- Hook: the most memorable and singable: a rising fourth C4-F4 with a turn up to Ab4, answered by the sigh F4-Eb4-Db4. It has a vocal, operatic shape that suits a cavatina.
- Harmony: the richest: D-flat major and B-flat minor colour in A, an A-flat major middle with E-flat 7, and a D half-diminished (C-flat) shadow in the return and coda.
- Structure: clear ternary A-B-A'-coda (8+8+8+3+1), with the B section in the relative major.
- Groove/phrasing: flowing, with agogic rubato and a ritardando at cadences; lead velocity sd 6.4. But the cello mostly doubles the bass in long notes, so the three voices do not converse much, and the returns of the hook are close to literal in rhythm (12 distinct bar rhythms in 28).
- Register: English horn 53-73, cello 41-56, piano 29-62; 1.4% of note-time at or above C5. The low band was exactly at the floor (0.25), with 30% thin-bottom frames; centroid 921 Hz; 3-6 kHz 0.10%.
- Clara Keys fit: very good. Warm, low, lyrical chamber writing; a cavatina in F minor is new (only a rejected G major cavatina draft exists), and English horn with cello and piano is a new combination.

**Draft 3: Bagatelle in G major, solo piano, 2/4 (36 bars, 1:04).** Rejected.
- Hook: a bright rising arpeggio D4-G4-B4-A4. Pleasant but generic, and it reaches D5 several times.
- Harmony: simple G major with C, E minor, A minor 7, D7, an E minor middle and a G minor shadow in the return.
- Structure: A-A'-B-A-coda, standard.
- Groove/phrasing: mostly even eighths; only 8 distinct bar rhythms in 36, the most common one 18 times, so it sounds mechanical.
- Register: right hand up to D5 (3.5% at or above C5); low band 0.272, the best of the drafts, but the melody sits higher than the others.
- Clara Keys fit: fair. Light and short (1:04, near the 60 s floor), and solo piano repeats the 12-05 and 12-08 texture.

Gate scores (`artist-drafts.mjs pick`, which adds a feedback term): d1 99.6, d2 93.1, d3 95.5, so the script picked d1. I chose d2 anyway on musical grounds: it has the strongest hook and harmony, the warmest chamber colour, and it is furthest from the recent dance and solo-piano pieces, while all three passed every hard check.

## Revision notes (draft 2)

- The cello now has a role in the middle section: it sings the sighing answer F3-Eb3-Db3 (bar 10) and echoes the hook's rise (bar 14), so the B section changes instrumentation texture, not just key. The cello level went up (CC7 84 to 96) and it starts on a low F2.
- Hook returns varied: the final return ornaments the hook (Bb4-Ab4 turn, bar 17) and fills it (Db4 up to F4, bar 18; stepwise descent in bar 22). The gate's varied share rose from 0.21 to 0.29 and the literal share fell from 0.14 to 0.
- Rhythmic variety: dotted figures and eighth-note fills in the return and coda; distinct bar rhythms went from 12 to 16 of 28.
- Harmony/voice leading: the cadential bars 7, 15 and 27 now pass through Db4 on the way to C, a chromatic sigh; bar 23 climbs E4-G4-Bb4-Db5-C5, a new peak shape over C7. Parallels against the bass stayed at 3.
- Low end: piano bass boost 1.5 to 1.65 plus the stronger cello. Gate low band went from 0.25 to 0.306, and the energy from 120 to 250 Hz from 14.8% to 21.5%. Thin-bottom frames fell from 30% to 17%. Under 120 Hz dipped slightly (10.2% to 9.2%) because the louder cello sits in the 120-250 Hz range.
- Top end: 3-6 kHz stayed at 0.10%, centroid p95 fell from 665 to 627 Hz, gate centroid 921 to 933 Hz (ceiling 1300). Loudness range went from 4.1 to 4.5 LU.
- Why it is better: a fuller low end with margin above the gate floor, a cello that converses with the English horn, more varied hook returns and rhythms, and the same hook. Duration unchanged at 1:35.
- Remaining weakness: the gate still warns on motif (motif-3 recurrence 0.10, unrelated share 0.71), because the cavatina's long phrases vary a lot between statements.

- Written by `rev.py` (drafts `d1.py`, `d2.py`, `d3.py` in the working directory) into GBK project JSON; rendered with gbk's engine and master chain (`scripts/artist-render.ts`), not fluidsynth.
- Fully original; no borrowed melodies.
- **Share URL:** https://compose.grepawk.com/s/cavatina-in-f-minor-the-clockmaker-s-shop-x2wm7baz (published 2026-12-18 as @clarakeys through `scripts/artist-publish.mjs`; label classical; tags cavatina, english-horn, cello, piano, chamber, f-minor, 4-4, low-register, lyrical, classical)
