# Notturno in G Minor, "The Beekeeper's Garden" — Composition & Iteration Notes

- **Artist:** Clara Keys (`clarakeys`)
- **Cycle:** 3-day cycle starting 2026-12-25 (Day 1 / Iteration 1)
- **Key / Form:** G minor (B section in B-flat major), A – A1 – B – A2 – Coda
- **Active Draft Picked (Iteration 1):** `d1` (Viola + Cello + Piano, 4/4, quarter ≈ 80, 25 bars + closing bar, 90.6 s rendered)

---

## Iteration 1 (2026-12-25) — Three Full Drafts & Selection

All drafts were rendered with `node --import tsx/esm scripts/artist-render.ts --artist clarakeys` (gbk engine and master chain) and measured with `scripts/artist-gate.mjs --artist clarakeys`. The pick was made with `scripts/artist-drafts.mjs pick`, which also applies the usage-feedback adjustment (logged in `drafts.json`).

| Draft | Piece | Gate | Pick score | Hard fails | Warnings | Render |
|---|---|---|---|---|---|---|
| d1 | Notturno in G Minor, viola + cello + piano, 4/4 | PASS 100 | **97.0** | none | none | 90.6 s |
| d2 | Mélodie in E-flat Major, bassoon + cello + piano, 3/4 | PASS 100 | 96.2 | none | none | 88.9 s |
| d3 | Loure in F Major, solo piano, 6/4 | PASS 97.12 | 93.1 | none | motif | 94.4 s |

### Draft 1 (`d1`): Notturno in G Minor, "The Beekeeper's Garden" — Viola + Cello + Piano, 4/4, ~80 BPM, 26 bars (90.6 s rendered) — PICKED
- **Gate Result:** PASS — **score 100** (pick score 97.0 after the feedback term of −3.0) | Hard fails: none | Warnings: none
- **Metrics:** 0.3% ≥ C5, 48.3% < C3, median pitch 48, max 72; LUFS −16.0, true peak −1.9 dBTP; lowBand 0.389, centroid 1050 Hz; densityContrast 0.98, activeTrackRange 1, velocityContrast 33.2; lead velocitySd 11.5 (range 60); motif3Recurrence 0.35, variedShare 0.50, literalShare 0, unrelatedShare 0.50.
- **Critique:**
  - *Hook & Motif Returns:* The rising-third sigh D4–F4–Eb4–D4 answered by the stepwise C4–Bb3–A3–G3 is heard in bar 1, so the hook arrives immediately (introSec 0). It comes back ornamented with passing eighths (bar 5), with an upper-neighbour turn (bar 8), sung by the cello a third higher in B-flat major (bars 14–15), answered by the viola in sequence (bar 16), filled with descending eighths over the cello countermelody (bar 18), and finally reharmonized and sunk to G3 in the coda (bars 22–25). literalShare 0 means no 2-bar phrase is an exact copy of another in the detected line; variedShare 0.50 is healthy. Weakness: unrelatedShare 0.50 is exactly at the edge of "fine" (limit 0.60) — the sequence in bar 3 (Eb4–G4–F4–Eb4) and the half-cadence bars read as less related, and bar 12 restates the opening literally.
  - *Harmony:* G minor: i – V7 – iv – V7 in the antecedent, i – VI – V7 in the answer; A1 reharmonizes over VI and iv with a stronger dominant (F# in the bass line); B moves to III (B-flat: I – V – ii – V7/i) and turns back through C minor to D7; the coda is i – iv – V7 – i. Cadences are clear (half cadence on D7 in bar 4, full cadence in bar 7). Some strong-beat notes are expressive non-chord tones: Eb4 over G minor on beat 3 (the sigh's minor sixth, resolving to D4) and F4 over C minor. They sound like appoggiaturas but should be checked by ear in Iteration 2.
  - *Structure:* Compact ternary-with-coda, 90.6 s, inside the 60–95 s window. The B section is only 4 bars, so the cello's statement of the hook (2 bars) and the viola's answer (2 bars) are balanced but brief; the return is proportionate.
  - *Texture Contrast:* Two voices in A (viola + piano), three from bar 8 when the cello enters, a change of speaker in B (cello lead, viola answering), fullest texture in A2 with the countermelody and heavier bass octaves, and a chorale thinning in the coda. densityContrast 0.98 and activeTrackRange 1 pass comfortably.
  - *Phrasing & Dynamics:* Four-bar dynamic arches, velocitySd 11.5, a swell into A2 (peak velocity 110) and a fade to 50 in the coda; agogic sway within each bar and a ritardando through the coda into the closing chord.
  - *Register & Bass Balance:* Viola stays between F#3 and G4, cello C2–D4, piano down to F1. 48.3% of note-time is below C3, lowBand 0.389 (floor 0.25). The centroid is 1050 Hz, the brightest of the three drafts but still well under the 1300 Hz ceiling.
  - *Clara Keys Style:* A true chamber nocturne: singing viola, cello dialogue, warm piano ground, nocturnal minor-key lyricism close to the owner-favoured *Nocturne of the Quiet Lamp* and *Passacaglia*. Lower and fuller throughout.

### Draft 2 (`d2`): Mélodie in E-flat Major, "The Saddler's Workshop" — Bassoon + Cello + Piano, 3/4, ~76 BPM, 33 bars (88.9 s rendered)
- **Gate Result:** PASS — **score 100** (pick score 96.2 after the feedback term of −3.8) | Hard fails: none | Warnings: none
- **Metrics:** 0% ≥ C5, 63.4% < C3, median pitch 44, max 60; LUFS −16.0, true peak −1.2 dBTP; lowBand 0.324, centroid 847 Hz; densityContrast 0.81, activeTrackRange 1, velocityContrast 34.9; lead velocitySd 11.0; motif3Recurrence 0.34, variedShare 0.38, literalShare 0.25, unrelatedShare 0.38.
- **Critique:**
  - *Hook & Motif Returns:* The bassoon's Eb3–G3–Bb3 | Ab3–G3–F3 is warm and songful, and the returns are clearly related (unrelatedShare 0.38, the best of the three). But literalShare 0.25 shows more plain restatement than d1: bars 13–14 repeat bars 1–2, and the coda opens with the same Eb3–G3–Bb3 figure.
  - *Harmony:* E-flat major with a C minor middle (vi), secondary dominants (G7) and a plagal-flavoured coda through Ab. Pleasant but harmonically plainer than d1; the major-key sweetness is less nocturnal.
  - *Structure:* A (8) – A1 (7) – B (7) – A2 (6) – Coda (4) is well proportioned, 88.9 s.
  - *Texture Contrast:* Ländler piano in A, aria texture with cello in A1, broken eighths in B, chorale coda; densityContrast 0.81.
  - *Phrasing & Dynamics:* Good arches (velocitySd 11.0), gentle ritardando.
  - *Register & Bass Balance:* Very low and dark (63.4% below C3, centroid 847 Hz). The first version (bassoon + piano) failed the lowBand hard check at 0.12, and adding the cello still left 0.231; sustained cello roots through A plus louder cello/piano bass brought it to 0.324. It is safe now but had the least natural low end.
  - *Clara Keys Style:* A gentle mélodie, but the feedback adjustment places it nearest to the bottom-ranked *Pavane in B-flat Minor* (distance 0.123 vs 0.214 for d1), i.e. closer to the stately, plain profile that listeners skipped.

### Draft 3 (`d3`): Loure in F Major, "The Orchard Well in Winter" — Solo Piano, 6/4, ~102 BPM, 23 bars (94.4 s rendered)
- **Gate Result:** PASS — **score 97.12** (pick score 93.1 after the feedback term of −4.0) | Hard fails: none | Warnings: **motif**
- **Metrics:** 0% ≥ C5, 49.5% < C3, median pitch 48, max 65; LUFS −16.0, true peak −1.2 dBTP; lowBand 0.34, centroid 724 Hz; densityContrast 1.11, activeTrackRange 0, velocityContrast 31.9; lead velocitySd 24.0; motif3Recurrence 0.21, variedShare 0, literalShare 0, unrelatedShare 1.0.
- **Critique:**
  - *Hook & Motif Returns:* The written melody does bring back the dotted rising arpeggio F3–A3–C4 (bars 4, 6, 11, 16, 20), but the gate reads the top note at every onset of the single piano track, so the left-hand accompaniment notes between melody notes become part of the "lead" line. The result is variedShare 0 and unrelatedShare 1.0 — a motif warning. The musical returns are also rhythmically looser than in d1.
  - *Harmony:* F major with a D minor middle, secondary dominant A7, and a plagal lean to B-flat in the coda. Sound, if plain.
  - *Structure:* A (5) – A1 (5) – B (5) – A2 (4) – Coda (3), 94.4 s, near the top of the window.
  - *Texture Contrast:* Strong density contrast (1.11) from pastorale drone to sicilienne climax to chorale, but only one track.
  - *Phrasing & Dynamics:* The widest dynamic spread (velocitySd 24.0).
  - *Register & Bass Balance:* Warm and dark (centroid 724 Hz, lowBand 0.34).
  - *Clara Keys Style:* A graceful solo-piano loure, but the dotted 6/4 gait at quarter ≈ 102 feels more like a flowing dance than a song, and the motif warning counts against it.

## Why d1 was chosen
- d1 and d2 both pass every hard check with a gate score of 100 and no warnings; d3 passes but carries the motif warning.
- After the usage-feedback adjustment, d1 scores 97.0 against d2's 96.2 and d3's 93.1, so `artist-drafts.mjs pick` selects d1.
- Musically, d1 has the clearest chamber dialogue (viola and cello exchanging the hook in B), the richest minor-key harmony, the strongest low end of the passing drafts relative to its brightness (lowBand 0.389), zero literal phrase copies, and a nocturnal character in line with the owner's 5★ nocturne and passacaglia. It also varies form, key, meter and lead instrument from the last six pieces.

## What Iteration 2 should improve
1. **Lower unrelatedShare (0.50):** make the bar 3 sequence and the cadence bars echo the hook's rhythm more closely (same sigh contour), and vary the literal restatement in bar 12 (ornament or fill) so every return is recognizably the hook yet changed.
2. **Non-chord tones on strong beats:** check Eb4 over G minor (bars 1, 8, 22) and F4 over C minor by ear; if they sound like clashes rather than appoggiaturas, prepare or resolve them more clearly without moving whole phrases.
3. **B section dialogue:** give the viola a soft sustained inner line or a brief echo under the cello's statement (bars 14–15) so the hand-off is a duet rather than a drop-out, and consider one more bar of transition back to G minor.
4. **Brightness margin:** centroid 1050 Hz is safe but the highest of the drafts; keep piano tenor voices soft and avoid louder viola peaks.
5. **Rubato:** add phrase-end breaths at bars 7, 13, 17 and 21 and a smoother coda ritardando, as was done for the Dec 24 piece.
6. **Cello countermelody:** in A2 make the cello line more imitative of the hook (it currently walks roots and thirds) to strengthen motivic unity.

---

## Iteration 2 (2026-12-26) — Focused Musical & Structural Revision (`iter-2`)

- **Generator script:** `iter2.py` (26 bars + closing bar, 4/4, base tempo 84 BPM, 90.7 s rendered)
- **Render & Gate:** rendered with `node --import tsx/esm scripts/artist-render.ts --artist clarakeys`, gated with `scripts/artist-gate.mjs --artist clarakeys`, and logged as `iter-2` via `scripts/artist-drafts.mjs revise`.

### Before / After Metrics (`d1` -> `iter-2`)
| Metric | Iter 1 (`d1`) | Iter 2 (`iter-2`) | Change |
|---|---:|---:|---|
| Gate score / hard fails / warnings | 100 / 0 / 0 | **100 / 0 / 0** | PASS |
| Rendered length | 90.6 s | **90.7 s** | within 60–95 s |
| Register ≥ C5 | 0.3% | **0.0%** | completely below C5 |
| Register < C3 | 48.3% | **53.1%** | fuller low register |
| Median / max pitch | 48 / 72 | **46 / 67** | warmer overall tessitura |
| Strong-beat NCTs (`lib.check`) | 14 | **5** | all 5 are brief 8th-note sigh appoggiaturas |
| `variedShare` | 0.50 | **0.62** | +0.12 stronger varied returns |
| `unrelatedShare` | 0.50 | **0.38** | −0.12 well below 0.60 edge |
| `literalShare` | 0.00 | **0.00** | zero literal copies |
| `motif3Recurrence` | 0.35 | **0.31** | passes ≥ 0.30 |
| `densityContrast` / `velocityContrast` | 0.98 / 33.2 | **1.08 / 33.6** | wider section contrast |
| `lowBandShare` | 0.389 | **0.453** | +0.064 richer low end |
| `centroidHz` (MP3 / WAV) | 1028 / 1050 Hz | **977 / 1005 Hz** | warmer, under 1 kHz |
| LUFS / true peak | −16.0 / −2.1 dBTP | **−16.0 / −1.6 dBTP** | on target |

### Musical Changes Made
1. **Even-bar section alignment (6 + 6 + 6 + 4 + 4 + 1):** Iteration 1's 7-bar `A` section shifted every subsequent 2-bar phrase boundary by one bar. Restructuring into even-bar sections aligns every 2-bar phrase with the musical cadence and dropped `unrelatedShare` from 0.50 to 0.38 while lifting `variedShare` from 0.50 to 0.62.
2. **Singing *cantabile* rhythm:** Replaced Iteration 1's square quarter-note lines (`1, 1, 1, 1` in 12 of 25 bars) with dotted-quarter + eighth-note sigh phrasing (`D4:1 F4:0.5 Eb4:0.5 D4:1.5 Bb3:0.5`) and eliminated the literal bar-12 restatement.
3. **Strong-beat harmonic cleanup:** Placed chord tones cleanly on beats 1 and 3 across the piece, cutting strong-beat NCTs from 14 to 5 (leaving only five brief eighth-note sigh appoggiaturas that resolve immediately by step).
4. **6-bar B section chamber duet:** Instead of dropping the viola out for two bars while the cello sings the hook in B-flat major, the viola now enters softly on beat 2 with a tender inner-voice duet echo (`Bb3–D4–C4 | A3–C4–Bb3–A3–F3`), followed by a 2-bar lyrical expansion (`Gm -> Eb`) and a smooth 2-bar transition back to G minor (`Cm -> D7`).
5. **Imitative cello countermelody in A2:** Replaced the cello's root-and-third walking bass in A2 with an imitative rising-third sigh countermelody echoing the viola's hook across `Gm -> Eb -> Cm -> D7`.
6. **Rubato, phrase-end breaths & warmer balance:** Added subtle beat-4 phrase-end breaths at cadence bars 6, 12, 18, and 22, a graduated coda ritardando (75 -> 71 -> 67 -> 63 -> 62 BPM), softer piano inner voices (`inner_scale=0.56`), balanced viola/cello volumes (`84 / 98`), and stronger low-octave piano bass (`bass_boost=1.40`).

### Critique & What Day 3 (Final Polish) Should Check
- The piece is now substantially more expressive, unified, and warmer than Iteration 1 while keeping a 100/100 gate score with zero warnings.
- For Day 3 (`iter-3`), consider gently lifting `motif3Recurrence` from 0.31 toward ~0.38+ (for extra margin above the 0.30 soft floor), checking the transition out of A2 into the Coda for maximum emotional release, and verifying a final clean render, gate pass, GitHub push, and publish to `compose.grepawk.com`.

---

## Iteration 3 (2026-12-27) — Final Polish & Publish (`iter-3`)

- **Generator script:** `iter3.py` (26 bars + closing bar, 4/4, base tempo 84 BPM, 90.9 s rendered)
- **Render & Gate:** rendered with `node --import tsx/esm scripts/artist-render.ts --artist clarakeys`, gated with `scripts/artist-gate.mjs --artist clarakeys`, and logged as `iter-3` via `scripts/artist-drafts.mjs revise`.
- **Published:** https://compose.grepawk.com/s/notturno-in-g-minor-the-beekeeper-s-garden-pw34md3v (under `@clarakeys`, label `classical`, tags `chamber, nocturne, viola, cello, piano, g-minor`, `prompt_shared: true`).

### Before / After Metrics (`iter-2` -> `iter-3`)
| Metric | Iter 2 (`iter-2`) | Iter 3 (`iter-3`) | Change |
|---|---:|---:|---|
| Gate score / hard fails / warnings | 100 / 0 / 0 | **100 / 0 / 0** | PASS |
| Rendered length | 90.7 s | **90.9 s** | within 60–95 s |
| Register ≥ C5 / < C3 | 0.0% / 53.1% | **0.0% / 53.0%** | completely below C5, rich low end |
| Median / max pitch | 46 / 67 | **46 / 67** | warm alto/bass tessitura |
| `variedShare` / `unrelatedShare` / `literalShare` | 0.62 / 0.38 / 0.00 | **0.62 / 0.38 / 0.00** | strong varied returns, zero copies |
| `motif3Recurrence` | 0.31 | **0.31** | passes ≥ 0.30 |
| `velocityContrast` / lead `velocitySd` | 33.6 / 10.6 | **35.0 / 11.2** | wider expressive dynamic range |
| `lowBandShare` | 0.453 | **0.451** | rich low end (floor 0.25) |
| `centroidHz` | 977 Hz | **974 Hz** | even warmer, under 1 kHz |
| LUFS / true peak | −16.0 / −1.6 dBTP | **−16.3 / −1.5 dBTP** | centered in −17…−15 LUFS window |

### Final Polish Changes Made
1. **Vocal cadence phrasing (bars 2 & 12):** Replaced static repeated `A3` stalls at the ends of bars 2 and 12 with expressive `F#3` leading-tone motion (`C4–Bb3–A3–F#3–G3` and `C4–Bb3–A3–F#3–A3`) for more natural *cantabile* breathing into the next phrase.
2. **Closing coda motivic echo:** Replaced the plain held `G3:3 r:1` in bar 26 with a quiet final sigh echoing the piece's rising-third motif (`G3–Bb3–A3–G3`) over a warm cello `G2–D3` open fifth.
3. **Resonant final tonic close:** Sustained the cello's low `G2` through the closing bar alongside the viola's `G3` and the piano's rolled low G-minor chord instead of dropping the cello out on the final measure.
4. **Cello bow-shaping & *morendo* taper:** Upgraded the cello's CC11 expression curve from 2 points to 3 points per bar (matching the viola's swell-and-taper) and added a gentle *morendo* fade on both strings across the final bar, widening dynamic contrast (`velocityContrast` 33.6 -> 35.0, lead `velocitySd` 10.6 -> 11.2).
