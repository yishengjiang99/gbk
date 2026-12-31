# Furlana in F Major, "The Walnut Carousel" — Composition & Iteration Notes

- **Artist:** Clara Keys (`clarakeys`)
- **Cycle:** 3-day cycle starting 2026-12-31 (Day 1 / Iteration 1)
- **Active draft picked (Iteration 1):** d2 — Furlana in F Major, "The Walnut Carousel", for Clarinet, French Horn, Cello and Piano; 6/8, quarter = 120; 52 bars; 82.2 s rendered.
- **Status:** unpublished.

## Iteration 1 (2026-12-31) — Three Full Drafts & Selection

All three drafts passed the note-data pre-check before rendering. Each was rendered only with `node --import tsx/esm scripts/artist-render.ts --artist clarakeys`; MP3 files are direct encodings of those WAVs. Selection used `scripts/artist-drafts.mjs pick`, logged in `drafts.json`. The table below uses each draft's WAV gate report.

| Draft | Piece | Gate | Pick score | Feedback adjustment | Hard fails | Warnings | Render | lowBandShare |
|---|---|---|---|---|---|---|---|---|
| d1 | Consolation in G-flat Major, "The Last Page of the Almanac" | PASS 100 | 94.2 | −5.8 (nearest bottom: Pavane in B-flat Minor) | none | none | 85.7 s | 0.479 |
| d2 | Furlana in F Major, "The Walnut Carousel" | PASS 100 | **100** | +0.7 | none | none | 82.2 s | 0.483 |
| d3 | Rondoletto in A-flat Minor, "The Orrery at Midnight" | PASS 100 | 100 | +0.8 | none | none | 83.9 s | 0.369 |

d2 and d3 tied at a capped score of 100; the selection script broke the tie in favour of d2, and that result is kept.

Early versions had a thinner low end (d1 initially measured 0.298). Raising piano bass velocity alone did not solve it. Test renders showed that the renderer's cello carries much more 60–250 Hz energy than its bassoon, so the chamber drafts were given low cello foundations. This raised d1 to 0.479 and d2 to 0.483, well above the previous song's final 0.323.

### Draft 1 (d1): Consolation in G-flat Major — Cello, Cello II, English Horn and Piano, 4/4, 72 BPM
- **Gate:** 0% of note-time ≥ C5, 67.2% below C3, median Bb2 (46), max Db4 (61). Motif recurrence 0.45, literal 0, varied 0.83, unrelated 0.17. Density contrast 0.62, active-track range 2. Lead velocity SD 9.5. Low band 0.479, centroid 838 Hz.
- **Hook / motif returns:** the falling fifth Db3–Bb2–Gb2 is clear and recurs in sequences throughout. The second bar changes on almost every return. Some sequential statements, particularly bars 3, 7, 9 and 11, reuse the same E-flat minor version, which makes the middle a little predictable.
- **Harmony:** warm G-flat major, moving to E-flat minor and through C-flat, A-flat minor and a secondary-dominant Eb7 before returning. The final cadence is a straightforward predominant–dominant–tonic close.
- **Structure:** balanced 24-bar A–B–A2–coda. At 85.7 s it is the longest draft but remains within 90 s.
- **Texture contrast:** the clearest instrumentation contrast of the three: three parts in A, English horn added in B, full ensemble in A2, and only cello and piano in the coda.
- **Phrasing / dynamics:** four-bar arcs and frequent breaths suit the lyrical cello line; the overall dynamic range between sections is moderate.
- **Register / bass:** very full and dark, but the two cellos occupy nearly the same low register, so the melody sometimes blends into the bass. The English horn, sitting above the lead, can compete with it.
- **Clara Keys style:** intimate and songlike, close to the owner's preferred slow lyrical character. Its similarity in measured profile to the bottom-ranked Pavane cost it points in the feedback adjustment.

### Draft 2 (d2): Furlana in F Major — Clarinet, French Horn, Cello and Piano, 6/8, 120 BPM
- **Gate:** 0% ≥ C5, 57.2% below C3, median Bb2 (46), max G4 (67). Motif recurrence 0.38, literal 0.08, varied 0.81, unrelated 0.12. Density contrast 0.41, active-track range 1, velocity contrast 29.9. Lead velocity SD 10.5. Low band 0.483, centroid 902 Hz (WAV).
- **Hook / motif returns:** the rising A3–C4–F4 and falling answer are immediately recognizable. Returns are sequenced into D minor, B-flat major and other areas, and the second bar is frequently filled or reharmonized. The first bar of the hook is repeated unchanged several times, which keeps the dance memorable but leaves room for more rhythmic variation in Iteration 2. Bars 49–50 repeat bars 1–2 melodically over a different first bass note.
- **Harmony:** functional F-major harmony with secondary dominants (A7, D7, G7), a D-minor middle section, and a B-flat episode touching C minor. It resolves cleanly at bar 36 and in the final close.
- **Structure:** a long rondo-like dance with well-defined sections. The final closing section is only two bars.
- **Texture contrast:** clarinet, cello and piano open; horn joins in A′; horn and clarinet exchange phrases in B; all four play in A2; the B-flat episode uses sustained notes and broad chords. Density contrast is 0.41, only just above the 0.40 classical target, so Iteration 2 should make the sections more distinct.
- **Phrasing / dynamics:** the widest dynamic contrast between sections (mean velocity from 48.7 to 78.6). Detached clarinet articulation gives the dance lift, with a ritardando into the final chord. In bars 19–20 the horn answers while the clarinet rests.
- **Register / bass:** strongest low band of the three (0.483), from low cello and deep piano octaves. Clarinet stays between Eb3 and G4. The cello line is mostly roots and fifths; giving it a more melodic counterline would add interest.
- **Clara Keys style:** a warm, lightly articulated classical chamber dance, contrasting with the previous Rigaudon in key, meter and ensemble.

### Draft 3 (d3): Rondoletto in A-flat Minor — Solo Piano, 5/4, 100 BPM
- **Gate:** 0% ≥ C5, 44.6% below C3, median Db3 (49), max Gb4 (66). Motif recurrence 0.42, literal 0, varied 0.92, unrelated 0.08. Density contrast 0.49. Lead velocity SD 10.7. Low band 0.369, centroid 833 Hz.
- **Hook / motif returns:** the most consistent motivic development by measurement. The rocking Eb4–Cb4–Db4–Cb4 figure returns in many diatonic sequences. Because so many phrases use the same rhythmic cell, the refrain and episodes are less distinct from each other than their contrasting keys suggest.
- **Harmony:** A-flat minor with C-flat major and D-flat minor episodes, dominant sevenths at the cadences, and an F-flat major seventh reharmonization in the refrain. Some sequential passages hold one chord for a full five-beat bar, slowing the harmonic rhythm.
- **Structure:** clear rondoletto form, A–B–A2–C–A3/coda.
- **Texture contrast:** changes come from accompaniment patterns: broken chords, flowing eighths, broad chords with an inner voice, and a sparse C section.
- **Phrasing / dynamics:** shaped four-bar arcs; the C section is the quietest, and the final refrain rises before fading.
- **Register / bass:** dark centroid, but the lowest low-band share (0.369) because there is no sustaining cello. The left hand covers low octaves and inner notes, relying on the pedal; a playable edition would redistribute some inner notes to the right hand.
- **Clara Keys style:** intimate solo piano with an unusual meter, offering the greatest contrast to the two chamber drafts.

### Selection
d2 is selected by `artist-drafts.mjs pick`. It has the strongest low band and the widest dynamic contrast, and its ensemble and compound-meter dance differ from recent pieces.

### Priorities for Iteration 2
1. Increase texture contrast between sections (density contrast currently 0.41), for example by thinning the episode or opening and enriching the final return.
2. Vary the rhythm of a few repeated first-bar hook statements while keeping the contour recognizable.
3. Give the cello or horn a more independent countermelody in the final return.
4. Preserve the strong low band and low register.

## Final gate — d2
`scripts/artist-gate.mjs --artist clarakeys --dir /workspace/clara-weekly/current` on the published-format MP3: **PASS, score 100, no hard fails, no warnings**. Duration 82.2 s, lowBandShare 0.483, centroid 869 Hz, −16.3 LUFS, true peak −2.0 dBTP.
