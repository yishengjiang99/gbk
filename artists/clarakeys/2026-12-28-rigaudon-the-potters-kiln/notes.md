# Rigaudon in B Major, "The Potter's Kiln" — Composition & Iteration Notes

- **Artist:** Clara Keys (`clarakeys`)
- **Cycle:** 3-day cycle starting 2026-12-28 (Day 1 / Iteration 1)
- **Key / Form:** B major, A – B – A2 – Trio – Coda (rigaudon with a short trio)
- **Active Draft Picked (Iteration 1):** `d2` (Bassoon + Viola + Piano, 4/4 alla breve feel, quarter ≈ 96, 26 bars + closing bar, 76.2 s rendered)

---

## Iteration 1 (2026-12-28) — Three Full Drafts & Selection

All drafts were rendered with `node --import tsx/esm scripts/artist-render.ts --artist clarakeys` (gbk engine and master chain) and measured with `scripts/artist-gate.mjs --artist clarakeys`. The pick was made with `scripts/artist-drafts.mjs pick`, which also applies the usage-feedback adjustment (logged in `drafts.json`).

| Draft | Piece | Gate | Pick score | Feedback term | Hard fails | Warnings | Render |
|---|---|---|---|---|---|---|---|
| d1 | Cantilena in E-flat Minor, "The Miller's Hearth" — cello + piano, 4/4 | PASS 100 | 93.3 | −6.7 (nearest bottom: Pavane in B-flat Minor, distance 0.075) | none | none | 93.1 s |
| d2 | Rigaudon in B Major, "The Potter's Kiln" — bassoon + viola + piano, 4/4 | PASS 100 | **99.4** | −0.6 | none | none | 76.2 s |
| d3 | Idyll in A-flat Major, "The Shepherd's Lane" — clarinet + cello + piano, 6/8 | PASS 100 | 94.5 | −5.5 (nearest bottom: Pastorale in C Major, distance 0.146) | none | none | 74.7 s |

All three pass every hard check with a gate score of 100 and no warnings. The pick is therefore decided by the usage-feedback adjustment: d2 sits comfortably away from the bottom songs, while d1's slow cello cantilena lands very close to the bottom-ranked *Pavane in B-flat Minor* (stately, sparse profile) and d3's pastoral 6/8 lands near the bottom-ranked *Pastorale in C Major*. d2 is the pick.

### Draft 1 (`d1`): Cantilena in E-flat Minor, "The Miller's Hearth" — Cello + Piano, 4/4, ~76 BPM, 24 bars + close (93.1 s)
- **Gate:** PASS 100, no warnings. Register 0% ≥ C5, 63.7% below C3, median 46, max 59 (Cb4). Motif: recurrence 0.55, literal 0.33, varied 0.67, unrelated 0.00. Texture density contrast 0.89, active-track range 0, velocity contrast 34.3. Dynamics: cello velocity sd 10.8. Low band 0.485, centroid 857 Hz, −16.3 LUFS, −1.5 dBTP.
- **Hook / motif returns:** the strongest measured returns of the three (unrelated 0, varied 0.67, recurrence 0.55). The rising-third sigh Eb3–Gb3–F3–Eb3–Db3 and its leading-tone answer come back ornamented (bar 5), with a neighbour turn (bar 7), shifted into G-flat major (bar 13), filled (bars 15, 17) and reharmonized over A-flat minor in the coda (bar 21). Literal share 0.33 comes from the one allowed exact repeat (bars 11–12) plus the continuation phrase of bars 3–4 returning unchanged at bars 19–20 — acceptable, but the second of those is a copy that could be varied.
- **Harmony:** E-flat minor with C-flat major (VI), A-flat minor (iv), G-flat major (III) in B, and D-flat 7 as V/III. Warm and coherent, though the palette is narrow and the dominant is almost always plain B-flat 7.
- **Structure:** A (6) – A1 (6) – B (4) – A2 (4) – Coda (4) – close. Even-bar sections keep the phrase windows aligned. B is short (4 bars) and A2 repeats the continuation rather than developing it.
- **Texture contrast:** only two instruments, so the contrast is entirely in the piano figuration (cavatina → broken eighths → serenade → heavier broken eighths → chorale). Density contrast 0.89 is fine, but active-track range is 0: nothing new enters.
- **Phrasing / dynamics:** good cello arch (velocity sd 10.8, range 58) and a real coda ritardando; the quarter-note writing is plain, with few breaths between phrases.
- **Register / bass:** excellent low end (low band 0.485, 63.7% of note-time below C3) and the darkest centroid (857 Hz).
- **Style:** a true cantilena, singing and intimate, but its slow, sustained, two-voice profile is exactly what the usage feedback marks down (closeness to the Pavane).

### Draft 2 (`d2`): Rigaudon in B Major, "The Potter's Kiln" — Bassoon + Viola + Piano, 4/4, ~96 BPM, 26 bars + close (76.2 s) — PICKED
- **Gate:** PASS 100, no warnings. Register 0% ≥ C5, 57.7% below C3, median 47, max 56 (Ab3). Motif: recurrence 0.45, literal 0.15, varied 0.54, unrelated 0.31. Texture density contrast 1.09, active-track range 1, velocity contrast 20.8. Dynamics: bassoon velocity sd 9.4. Low band 0.281, centroid 906 Hz, −16.3 LUFS, −2.1 dBTP.
- **Hook / motif returns:** the hook B2–D#3–C#3–B2–A2 / G#2–A#2–C#3–E3 is clear and dance-like. Returns: ornament at bar 5, shift up a fourth with the viola taking the lead at bar 9, sequences down a third (bar 11) and up a third (bar 13) in the viola, fill at bar 15, the one allowed exact repeat at bar 19, and a shift + reharmonized close in the coda (bar 23). Varied 0.54 and unrelated 0.31 are healthy. Four phrases still read as unrelated: bars 7–8 (half-cadence close), 11–12 (the viola's sequence down a third plus the bassoon answer), 21–22 (trio) and 25–26 (closing bars). The bassoon answers in B (bars 10, 12) are short fragments rather than real replies.
- **Harmony:** B major with F-sharp 7, E major, G-sharp minor, C-sharp minor, B 7 and A major. Bright but kept low. It is diatonic and a little plain: no secondary dominants beyond B 7, no modal colour, and the trio's E major is only touched.
- **Structure:** A (8) – B (6) – A2 (6) – Trio (2) – Coda (4) – close. The trio is only 2 bars, too short to register as a contrasting strain; the form reads more like A–B–A with a tag.
- **Texture contrast:** the best of the three in arrangement: bassoon + piano in A, viola enters in B, viola countermelody in A2, musette drone in the trio, chorale coda. Density contrast 1.09. But active-track range is only 1 (2 → 3 tracks), and the trio's change of texture is brief.
- **Phrasing / dynamics:** bassoon velocity sd 9.4 is fine, but section velocity contrast is the lowest of the three (20.8): A, B and A2 sit at similar mean velocities (73.7, 74.1, 84.1), and the dance has little terraced light and shade. The quarter/eighth writing is square; a rigaudon wants a bit more lift and articulation in the accompaniment.
- **Register / bass:** everything is low (max Ab3), which satisfies the register rule easily, but the low band is only 0.281 against a floor of 0.25 — the weakest low end of the three and the main risk. The bourrée/gavotte bass restrikes rather than sustaining, and the bassoon itself lives around C#3, so the 60–250 Hz energy is thinner than in the cello drafts.
- **Style:** a convincing rustic rigaudon, warm low winds and viola, and a fresh form for Clara Keys. It needs a fuller bass, a more substantial trio, and more dynamic shading.

### Draft 3 (`d3`): Idyll in A-flat Major, "The Shepherd's Lane" — Clarinet + Cello + Piano, 6/8, ~84 BPM, 29 bars + close (74.7 s)
- **Gate:** PASS 100, no warnings. Register 0% ≥ C5, 57% below C3, median 44, max 61 (Db4). Motif: recurrence 0.35, literal 0.00, varied 0.64, unrelated 0.36. Texture density contrast 1.08, active-track range 0, velocity contrast 39.5. Dynamics: clarinet velocity sd 10.5. Low band 0.387, centroid 887 Hz, −16.3 LUFS, −1.7 dBTP.
- **Hook / motif returns:** good varied returns (varied 0.64, no literal copies): ornament at bar 5, neighbour ornament at bar 9, shift to F minor at bar 15 (cello sings it), fill at bar 21, reharmonized coda at bar 26. Motif recurrence 0.35 is the lowest of the three, just over the 0.30 warning line.
- **Harmony:** A-flat major with D-flat, F minor, B-flat minor, B-flat minor 7, E-flat 7 and C 7 (V/vi) in the F minor middle. Pleasant, gently coloured.
- **Structure:** A (8) – A1 (6) – B (6) – A2 (5) – Coda (4) – close. A2 is 5 bars, so the phrase windows after bar 21 are offset by one bar; harmless here but untidy.
- **Texture contrast:** cello is present from bar 1 as a sustained bass, so active tracks never change (range 0); contrast comes from density (pastorale → ballade → sicilienne → chorale), which works (1.08). The widest velocity contrast (39.5).
- **Phrasing / dynamics:** lyrical clarinet arches, good swell into A2 and a soft coda.
- **Register / bass:** solid low end (low band 0.387) from the cello's sustained roots and the piano's low octaves.
- **Style:** a warm pastoral idyll, but close to the bottom-ranked Pastorale in profile, and clarinet + cello + piano in compound time recalls earlier pastoral pieces.

### Why d2 won
All three cleared the gate at 100 with no warnings. `artist-drafts.mjs pick` applies the usage-feedback adjustment, and d2 lost only 0.6 points there, against −6.7 for d1 and −5.5 for d3. Musically d2 also offers the clearest change from the last two cycles (a dance rather than a slow song; bassoon lead with viola, not viola or horn lead), a genuine instrumentation change between sections, and a new form name. Its weaknesses — thin low band, short trio, flat terraced dynamics — are fixable in Iteration 2.

---

## Iteration 2 targets (Day 2)
1. **Low end (top priority):** raise `lowBandShare` from 0.281 toward ≥ 0.38. Give the piano a sustained low octave through each bar in A and A2 (or a held cello-like low root), keep the bass octave below C3 on beat 1 and beat 3, and let the viola double the bass an octave below its line in the trio and coda where it can stay above C2. Do not add a sub layer or change the master chain.
2. **Trio:** expand the trio from 2 bars to 4 or 6 bars (even count), with the viola singing a variant of the hook over the musette drone and the bassoon answering, so the contrast section is heard as a real strain.
3. **Dynamics / terracing:** widen section velocity contrast (20.8) — keep A lighter, let B swell as the viola enters, make A2 the fullest and loudest, drop the trio to a softer piano, and taper the coda. Add phrase-end breaths in the bassoon.
4. **Hook replies:** turn the bassoon's short answers in B (bars 10 and 12) into recognizable hook fragments, and give bars 7–8 and 11–12 a clearer echo of the sigh so fewer phrases read as unrelated (0.31).
5. **Harmony:** add one or two colour chords — e.g. a secondary dominant into C-sharp minor or a brief E minor / G-sharp minor shadow in the trio — without leaving the low register.
6. **Literal repeat:** bar 19–20 is the allowed exact repeat; consider a light ornament there if the repeat sounds static.
7. Keep length within 65–95 s (now 76.2 s), register at 0% ≥ C5, and render only with `scripts/artist-render.ts --artist clarakeys`.
