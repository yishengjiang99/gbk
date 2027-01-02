# Furlana in F Major, "The Walnut Carousel" — Composition & Iteration Notes

- **Artist:** Clara Keys (`clarakeys`)
- **Cycle:** 3-day cycle starting 2026-12-31 (Day 1 / Iteration 1)
- **Active draft picked (Iteration 1):** d2 — Furlana in F Major, "The Walnut Carousel", for Clarinet, French Horn, Cello and Piano; 6/8, quarter = 120; 52 bars; 82.2 s rendered.
- **Iteration 2 (2027-01-01):** revised as `iter-2`: Clarinet, French Horn, Cello and Piano; 6/8, quarter = 120; 53 bars; 83.9 s rendered.
- **Iteration 3 (2027-01-02):** final revision as `iter-3`: Clarinet, French Horn, Cello and Piano; 6/8, quarter = 120, easing in the episode and close; 53 bars; 84.7 s rendered.
- **Status:** published (2027-01-02): https://compose.grepawk.com/s/furlana-in-f-major-the-walnut-carousel-55rubt3e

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


## Iteration 2 (2027-01-01) — Texture contrast, horn countermelody, hook variants

Generated by `iter2.py` (d2 plus an Iteration 2 override block), rendered with `node --import tsx/esm scripts/artist-render.ts --artist clarakeys`, gated with `scripts/artist-gate.mjs --artist clarakeys`, and logged as `iter-2` with `scripts/artist-drafts.mjs revise`. The MP3 is a direct 192 kb/s encoding of the gbk render.

### Critique of Iteration 1
- **Texture:** the biggest weakness. Every section kept the same busy dance surface, so density contrast was only 0.41 (target 0.40) and active-track count varied by one track.
- **Counterpoint:** the horn's A2 and coda parts mostly doubled the cello's roots and fifths, so the "full carousel" sounded thick but not richer.
- **Hook:** the hook's first bar appeared unchanged in the same rhythm at almost every F-major return. Bars 49–50 restated bars 1–2 almost literally.
- **Ending:** the two-bar close felt abrupt after a 50-bar dance.

### Changes (before → after)
1. **Episode (bars 37–44):** the horn is now silent, the piano moves from "broad" to a held "chorale" texture, dynamics drop from 50–60 to 44–56, and the clarinet holds longer values (dotted quarters and a full-bar D4). Hook statements remain at bars 37 and 39 so the episode is still clearly derived from the theme.
2. **Horn countermelody:** new written dotted-quarter lines in A2 (bars 29–36) and the final refrain (bars 45–50) move by step beneath the clarinet (Bb2–Bb3). Examples include the Bb2→A2 seventh-to-third resolution in bar 36 and a contrary-motion ascent in bar 49.
3. **Hook variants:** a new lilting long–short rhythm (A3 dotted quarter, then C4–F4–E4 eighths) opens A′ (bar 9) and returns at bar 49. Bar 50 is a new stepwise answer (D4–C4–Bb3–G3–C4), so there is no near-literal repeat of bars 1–2.
4. **Close:** expanded from 2 to 3 bars (Bb–C7, F/C–C7, F), played by clarinet and piano only, with the cello silent. This gives the piece a quiet, lighter ending.

### Measured gate comparison (`d2` → `iter-2`)
| Metric | Iteration 1 | Iteration 2 |
|---|---|---|
| Gate | PASS 100 | PASS 100, no hard fails, no warnings |
| Duration | 82.2 s | 83.9 s |
| Density contrast | 0.41 | **0.60** |
| Active-track range | 1 | **2** |
| Velocity contrast | 29.9 | 31.1 |
| Motif recurrence / literal / varied / unrelated | 0.38 / 0.08 / 0.81 / 0.12 | 0.36 / 0.00 / 0.85 / 0.15 |
| Lead velocity SD | 10.5 | 10.9 |
| Notes ≥ C5 / below C3 / max | 0% / 57.2% / G4 | 0% / 55.8% / G4 |
| Low band / centroid | 0.483 / 902 Hz | 0.480 / 877 Hz |
| LUFS / true peak | −16.0 / −1.8 dBTP | −16.3 / −1.5 dBTP |

A first attempt, which also varied the A2 hook and augmented more episode phrases, cut motif recurrence to 0.29 (a warning). Restoring the hook rhythm at A2 and repeating the A′ variant at bar 49 brought recurrence back to 0.36 while keeping the texture gains.

### Priorities for Iteration 3 (final polish)
- Give the cello a short melodic fill or two in the B section so it is more than a bass line.
- Consider a slight tempo easing (Poco meno mosso) in the chorale episode to set it off further.
- Check horn/clarinet spacing in bars 31 and 34 (the horn reaches Bb3 under the clarinet's F4), then publish.

## Iteration 3 (2027-01-02) — Final polish: inner voices, cello fills, tempo shaping

Generated by `iter3.py`, rendered only with `node --import tsx/esm scripts/artist-render.ts --artist clarakeys`, gated with `scripts/artist-gate.mjs --artist clarakeys`, and logged as `iter-3` with `scripts/artist-drafts.mjs revise`. The MP3 is a direct 192 kb/s encoding of the gbk render; no additional mastering was applied.

### Critique of Iteration 2
- **Hook returns:** no two-bar phrase is a literal copy (literal share 0), and recurrence (0.36) keeps the tune memorable. Some individual first bars still repeat: bar 47 was identical to bars 31 and 33. A small fill there distinguishes the final refrain without weakening recognition.
- **Harmony and voice leading:** the functional harmony is clean, with no long strong-beat notes outside their chords. The horn's entrance in A′ (bars 9–16), however, mostly doubled the cello in unison with automatic roots and fifths. In bar 12 the horn's A3 crossed above the clarinet's F♯3. Further horn–cello unisons occurred in bars 24, 27 and 48. In bar 31 the horn rose to B♭3; in bar 34 the horn (F3, then C3) was already comfortably below the clarinet.
- **Texture contrast:** good overall. The chorale episode and the clarinet-and-piano close are distinct, but the episode ran at the same 120 BPM as the dance.
- **Rhythm and dynamics:** the 6/8 lilt and terraced dynamics work well. The cello in B was almost entirely sustained roots, leaving the clarinet's phrase-end breaths unanswered. At bar 51 the tempo returned abruptly from 117 to 120 BPM before slowing again.
- **Register and bass balance:** warm and full, with everything between G1 and G4. This balance should remain, keeping a clear low foundation under any new cello movement.

### Changes (before → after)
| Place | Iteration 2 | Iteration 3 |
|---|---|---|
| Clarinet, bar 47 | B♭3–D4–F4–E4, as in bars 31 and 33 | B♭3–**C4**–D4–F4–E4, a passing-note fill |
| Horn, bars 9–16 (A′) | Automatic roots and fifths, often unison with cello; bar 12 crossed above clarinet | Written inner line, mostly moving by step or third, staying below the clarinet |
| Horn, bar 31 | D3–F3–**B♭3** | D3–F3–**F3**; F3 is an octave below the clarinet's F4. Bar 34 unchanged after checking |
| Horn, bars 24, 27, 48 | C3–F2; B♭2; B♭2–G2 | C3 held; D3; B♭2–C3, avoiding cello unisons |
| Cello, B section | Sustained notes in bars 24, 26, 28 | Fills as the clarinet ends its phrase: F2–G2–A2 in bar 24, C2–E2–G2 in bar 26, G2–E2 leading tone in bar 28. Cello still rests in bars 19–22 |
| Cello, episode bars 41–42 | Held B♭2; held G2 | B♭2–F2; G2–B♭2, gentle motion under the long clarinet notes |
| Episode tempo | 120 BPM (117 in bar 44) | Poco meno mosso: 114, 112 ×5, 114, 115; bar 45 returns to 120 |
| Transition into final refrain | Existing crescendo | Slight additional lift (+3 velocity) on the second half of bar 44 |
| Close, bars 51–53 | Tempo 120 → 108 → 96 | Continuous broadening: bar 50 at 117 → 114 → 107 → 96 |
| Final chord | Clarinet velocity 51; piano as voiced | Clarinet −5, piano −3 for a softer close; the clarinet-and-piano texture is retained |

An initial trial also ornamented bar 13, which lowered motif recurrence from 0.36 to 0.34 and varied share from 0.85 to 0.81; bar 13 was restored. Another trial brought the cello back in bars 52–53, but it reduced density contrast from 0.60 to 0.55 and the active-track range from 2 to 1, so the lighter Iteration 2 close was kept.

### Measured gate comparison (`iter-2` → `iter-3`)
| Metric | Iteration 2 | Iteration 3 |
|---|---|---|
| Gate | PASS 100, no hard fails, no warnings | **PASS 100, no hard fails, no warnings** |
| Duration | 83.9 s | 84.7 s |
| Density contrast | 0.60 | 0.60 |
| Active-track range | 2 | 2 |
| Velocity contrast | 31.1 | 31.5 |
| Motif recurrence / literal / varied / unrelated | 0.36 / 0.00 / 0.85 / 0.15 | 0.36 / 0.00 / 0.85 / 0.15 |
| Lead velocity SD | 10.9 | 10.9 |
| Notes ≥ C5 / below C3 / max | 0% / 55.8% / G4 | 0% / 54.4% / G4 |
| Low band / centroid | 0.480 / 877 Hz | 0.462 / 878 Hz |
| LUFS / true peak | −16.3 / −1.5 dBTP | −16.3 / −1.5 dBTP |

The low band eased slightly because the horn no longer doubles the cello's lowest notes, but it remains well above Clara Keys' 0.25 floor. Iteration 3 is retained as the final version.

### Published
- **Share URL:** https://compose.grepawk.com/s/furlana-in-f-major-the-walnut-carousel-55rubt3e
- Published publicly under `@clarakeys` via `scripts/artist-publish.mjs` with MP3 and MIDI, label `classical`, tags `furlana, piano, clarinet, french-horn, cello, chamber, baroque-dance`, and `prompt_shared: true`. The shared prompt is a condensed summary of the final piece to fit the site's 4,000-character limit; it is included at the end of `prompt.md`.
