# Clara Keys — Day 1 / Iteration 1 plan (2026-12-28)

Cycle: 3-day song cycle starting 2026-12-28. Day 1 = Iteration 1 (plan, three drafts, pick); Day 2 = Iteration 2 (revision); Day 3 = final revision and publish.

## Inputs read
- `artists/CRAFT.md`: Clara miniatures need at least 60 s (plan ≥ 65 s of notes; target 70–90 s of notes, render ≤ 95 s); register cap 10% of note-time ≥ C5 (plan ≤ 5%); lead median ≤ D5, non-bass medians ≤ C5; a real bass mostly below C3; hook returns varied (ornament / fill / shift / reharmonize), with even-bar section lengths so the 2-bar phrase windows line up with the hook statements; sections change texture; brightness ≤ 1300 Hz; low band ≥ 0.25; LUFS −17…−15; render only with `scripts/artist-render.ts --artist clarakeys`.
- `artists/clarakeys/feedback.json`: top songs — *Passacaglia in F-sharp Minor* (5★), *Nocturne of the Quiet Lamp* (5★), *Sicilienne in E Minor*, *Song Without Words in E Major*, *Barcarolle in F-sharp Major*, *Gavotte and Musette in B-flat Major*. Shared traits: lyrical or gently dancing character, warm low/middle register, hook from the first bar, expressive dynamics, strong low end. Bottom songs — *Pavane in B-flat Minor* (71% skipped under 2 s; stately, sparse), *Theme and Variations in D Minor* (228 s), *Barcarolle in G Major*, *Ländler in A Major*, *Pastorale in C Major* (69 s). Avoid stately sparse openings, long forms, and very short pieces. Rejected list: empty. Owner-rated 5★: Passacaglia in F-sharp Minor, Nocturne of the Quiet Lamp.
- Past titles and subtitles: every folder, published title and draft title/subtitle in `artists/clarakeys/` was inspected. Forms already used (published or as drafts) include Nocturne, Notturno, Etude, Prelude, Barcarolle, Romance, Valse, Sonatina, Berceuse, Impromptu, Passacaglia, Capriccio, Elegy, Minuet, Song Without Words, Mazurka, Gavotte, Musette, Sicilienne, Intermezzo, Canzonetta, Tarantella, Sarabande, Chanson, Album Leaf, Pavane, Pastorale, Humoresque, Arioso, Lament, Polonaise, Rêverie, Chaconne, Serenade, Ballade, Aria, Arietta, Aubade, Bagatelle, Cavatina, Ländler, Habanera, Moment Musical, Bourrée, Dumka, Allemande, Gigue, Novelette, Scherzino, Toccatina, Chorale Prelude, Mélodie, Loure. **Cantilena**, **Rigaudon** and **Idyll** had never been used, nor had the three subtitles below ("The Miller's Hearth", "The Potter's Kiln", "The Shepherd's Lane").

## Three draft concepts (different form, key, meter and instrumentation)
| Draft | Title | Forces | Meter / tempo | Bars | Notes length | Render |
|---|---|---|---|---|---|---|
| d1 | Cantilena in E-flat Minor, "The Miller's Hearth" | Cello + Piano | 4/4, quarter ≈ 76 (agogic sway, coda rit.) | 24 + closing bar | 89.1 s | 93.1 s |
| d2 | Rigaudon in B Major, "The Potter's Kiln" | Bassoon + Viola + Piano | 4/4 (alla breve feel), quarter ≈ 96 | 26 + closing bar | 72.5 s | 76.2 s |
| d3 | Idyll in A-flat Major, "The Shepherd's Lane" | Clarinet + Cello + Piano | 6/8, quarter ≈ 84 | 29 + closing bar | 70.8 s | 74.7 s |

Recent pieces for contrast: Dec 25 Notturno G minor, viola+cello+piano, 4/4; Dec 24 Moment Musical C minor, horn+cello+piano, 6/8; Dec 20 Habanera D minor, clarinet+cello+piano, 2/4; Dec 19 Ländler A major, horn+viola+piano, 3/4; Dec 18 Cavatina F minor, English horn+cello+piano, 4/4; Dec 17 Aria D major, cello+piano, 3/4. E-flat minor cello + piano, B major bassoon + viola + piano, and A-flat major clarinet + cello + piano in 6/8 are new combinations for this run (clarinet + cello last appeared Dec 20 in 2/4; viola last led Dec 25).

## d1 — Cantilena in E-flat Minor, "The Miller's Hearth"
- **Character:** a tender singing line for cello in its warm tenor register (Bb2–Cb4), over a deep piano bass-octave ground. Image: the mill at dusk, the wheel still, firelight on the hearth.
- **Key:** E-flat minor (B section in the relative major, G-flat).
- **Planned length:** 24 bars + closing bar × 4 beats × 60 / 76 ≈ 79 s of music, plus ritardando and the held close ≈ 89 s of notes.
- **Form:** A (1–6) – A1 (7–12) – B (13–16, G-flat major) – A2 (17–20) – Coda (21–24) – closing chord (25).
- **Hook (2 bars):** rising-third sigh Eb3–Gb3–F3–Eb3–Db3, answered by the dip C3–Bb2 and the leading-tone rise D3–F3.

### Returns table (d1)
| Bar | Hook return | Variation |
|---|---|---|
| 1 | A statement | none |
| 5 | A answer | ornament (upper neighbour Ab3) + fill (passing eighths down to Db3) |
| 7 | A1 return | ornament (upper-neighbour turn F3–Gb3–F3) + reharmonize (answer over G-flat) |
| 11 | A1 close | none (the one allowed exact repeat, closing the paragraph) |
| 13 | B, G-flat major | shift (transposed down a step to the relative major) |
| 15 | B continuation | shift (sequence up a step) + fill (passing eighths) |
| 17 | A2 return | fill (passing F3 before the third) + shift (rhythmic displacement) + reharmonize (answer over C-flat) |
| 21 | Coda | reharmonize (hook over A-flat minor) + shift (sigh sinks toward the cadence) |

### Section texture plan (d1)
| Section | Texture |
|---|---|
| A (1–6) | Cello + piano; cavatina texture: held low bass octave, fifth octave on beat 3, soft tenor quarters |
| A1 (7–12) | Flowing: held low bass octave, tenor broken eighths |
| B (13–16) | G-flat major: serenade texture, low octave on 1, fifth octave on 3, tenor broken eighths |
| A2 (17–20) | Return, fuller: heavier low octave, softer tenor |
| Coda (21–24) | Chorale: sustained low octaves, ritardando |
| Close (25) | Low E-flat octave rings under a gently rolled chord |

### Register plan (d1)
| Track | Range | Target ≥ C5 |
|---|---|---|
| Cello (lead) | F#2–Cb4 (42–59) | 0% |
| Piano | Eb1–F#3 (27–54) | 0% |
| Whole piece | measured 0% ≥ C5, 63.7% below C3, median 46 | ≤ 5% planned |

## d2 — Rigaudon in B Major, "The Potter's Kiln" (picked)
- **Character:** a rustic Provençal rigaudon, buoyant but not fast, with an alla breve lilt. The bassoon leads in its warm middle register (F#2–Ab3), the viola enters for the middle section and sings the hook, then adds a countermelody; the piano keeps a firm low bourrée-style bass. Image: a potter's kiln glowing in the yard, dancers on the packed earth.
- **Key:** B major (middle section moves toward E major / A major; trio touches E major).
- **Planned length:** 26 bars + closing bar × 4 beats × 60 / 96 ≈ 67.5 s, plus coda ritardando and held close ≈ 72.5 s of notes.
- **Form:** A (1–8, bassoon + piano) – B (9–14, viola sings the hook) – A2 (15–20, bassoon + viola countermelody) – Trio (21–22, viola tune over a musette drone) – Coda (23–26) – closing chord (27).
- **Hook (2 bars):** rising-third sigh B2–D#3–C#3–B2–A2, answered by the climbing G#2–A#2–C#3–E3.

### Returns table (d2, as written)
| Bar | Hook return | Variation |
|---|---|---|
| 1 | A statement (B2–D#3–C#3–B2–A2 \| G#2–A#2–C#3–E3) | none |
| 5 | A answer | ornament (passing E3 between D#3 and D#3) |
| 9 | B, viola sings in E major (bassoon answers) | shift (sequence up a fourth, viola takes the lead) + reharmonize |
| 11 | B continuation (viola) | shift (sequence down a third) |
| 13 | B continuation (viola) | shift (sequence up a third) |
| 15 | A2 return | fill (passing eighths E3, and B2 in the answer) |
| 19 | A2 close | none (the one allowed exact repeat, closing the paragraph) |
| 23 | Coda | shift (hook up a fourth) + reharmonize (final statement closes onto the tonic fifth F#2) |

### Section texture plan (d2)
| Section | Texture |
|---|---|
| A (1–8) | Bassoon + piano; bourrée bass: low octaves on beats 1 and 3 (walking fifth on 3 in alternate bars), short tenor chords on 2 and 4 (2 voices) |
| B (9–14) | Viola enters and sings the hook; bassoon answers in the gaps; gavotte bass: low octave on 1, light chord on 2, fifth on 3, light chord on 4 (3 voices) |
| A2 (15–20) | Bassoon melody, viola countermelody, bourrée bass (3 voices) |
| Trio (21–22) | Viola tune, bassoon walking below, musette drone (held bass and fifth) in the piano (3 voices) |
| Coda (23–26) | Chorale: sustained low octaves, viola and bassoon settle, ritardando |
| Close (27) | Low B octave rings under a gently rolled chord |

### Register plan (d2)
| Track | Range | Target ≥ C5 |
|---|---|---|
| Bassoon (lead) | F#2–Ab3 (42–56) | 0% |
| Viola | Bb2–Ab3 (46–56) | 0% |
| Piano | E1–F#3 (28–54) | 0% |
| Whole piece | measured 0% ≥ C5, 57.7% below C3, median 47, max 56 (Ab3) | ≤ 5% planned |

## d3 — Idyll in A-flat Major, "The Shepherd's Lane"
- Clarinet (chalumeau/middle, C3–Db4) + cello + piano, 6/8 pastoral.
- Form: A (1–8) – A1 (9–14, cello answering line) – B (15–20, F minor; cello sings the hook) – A2 (21–25) – Coda (26–29) – close (30).
- Hook: Ab3–C4–Bb3–Ab3, answered by Gb3–Eb3–G3.
- Returns: 1 statement (none); 5 answer (ornament, passing Db4); 9 A1 (ornament, upper neighbour Db4); 13 restatement (the one allowed exact repeat); 15 B in F minor (shift down a third + reharmonize); 21 A2 (fill, passing eighths); 26 coda (reharmonize over D-flat + shift).
- Texture: A pastorale drone; A1 ballade texture; B fuller sicilienne; A2 sicilienne climax; coda chorale.
- Register: clarinet C3–Db4 (48–61), cello Bb1–Eb3, piano F1–F3; measured 0% ≥ C5.

## Standing rules
Lower and fuller: melody mostly at or below C5 (here everything stays at or below Db4), warm low instruments (cello, viola, bassoon, clarinet), full bass throughout. Original material only. Length 60–95 s.
