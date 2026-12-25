# Clara Keys — Day 1 / Iteration 1 plan (2026-12-25)

Cycle: 3-day song cycle starting 2026-12-25. Day 1 = Iteration 1 (plan, three drafts, pick); Day 2 = Iteration 2 (revision); Day 3 = final revision and publish.

## Inputs read
- `artists/CRAFT.md`: Clara miniatures need at least 60 s (plan ≥ 65 s of notes; target 75–90 s of notes, render ≤ 95 s); register cap 10% of note-time ≥ C5 (plan ≤ 5%); lead median ≤ D5, non-bass medians ≤ C5; a real bass mostly below C3; hook returns varied (ornament / fill / shift / reharmonize); sections change texture; brightness ≤ 1300 Hz; low band ≥ 0.25; LUFS −17…−15; render only with `scripts/artist-render.ts --artist clarakeys`.
- `artists/clarakeys/feedback.json`: top songs — *Passacaglia in F-sharp Minor* (5★), *Nocturne of the Quiet Lamp* (5★), *Sicilienne in E Minor*, *Song Without Words in E Major*, *Ländler in A Major* (gate 100: 0.2% ≥ C5, lowBand 0.386, centroid 878 Hz, variedShare 0.65), *Barcarolle in F-sharp Major*. Shared traits: lyrical singing melodies, warm or minor-key lyricism, hook from the first bar, expressive dynamics, strong low end. Bottom songs — *Pavane in B-flat Minor* (71% skipped under 2 s), *Theme and Variations in D Minor* (228 s), *Etude in E Major* (25% ≥ C5), *Barcarolle in G Major*, *Pastorale in C Major* (69 s), *Gavotte and Musette*. Avoid stately sparse openings, long forms, bright high figuration, very short pieces. Rejected list: empty.
- Past titles and subtitles: every folder, published title and draft title/subtitle in `artists/clarakeys/` was inspected. Forms already used (published or as drafts) include Nocturne, Etude, Prelude, Barcarolle, Romance, Valse, Sonatina, Berceuse, Impromptu, Passacaglia, Capriccio, Elegy, Minuet, Song Without Words, Mazurka, Gavotte, Sicilienne, Intermezzo, Canzonetta, Tarantella, Sarabande, Chanson, Album Leaf, Pavane, Pastorale, Humoresque, Arioso, Lament, Polonaise, Rêverie, Chaconne, Serenade, Ballade, Aria, Cavatina, Ländler, Habanera, Moment Musical, Bourrée, Bagatelle, Dumka, Allemande, Gigue, Novelette, Scherzino, Aubade, Arietta, Toccatina, Musette, Chorale Prelude. **Notturno**, **Mélodie** and **Loure** had never been used, nor had the three subtitles below.

## Three draft concepts (different form, key, meter and instrumentation)
| Draft | Title | Forces | Meter / tempo | Bars | Notes length | Render |
|---|---|---|---|---|---|---|
| d1 | Notturno in G Minor, "The Beekeeper's Garden" | Viola + Cello + Piano | 4/4, quarter ≈ 80 (agogic sway, coda rit.) | 25 + closing bar | 86.7 s | 90.6 s |
| d2 | Mélodie in E-flat Major, "The Saddler's Workshop" | Bassoon + Cello + Piano | 3/4, quarter ≈ 76 | 32 + closing bar | 84.9 s | 88.9 s |
| d3 | Loure in F Major, "The Orchard Well in Winter" | Solo Piano | 6/4, quarter ≈ 102 | 22 + closing bar | 90.7 s | 94.4 s |

Recent pieces for contrast: Dec 24 Moment Musical C minor, horn+cello+piano, 6/8; Dec 20 Habanera D minor, clarinet+cello+piano, 2/4; Dec 19 Ländler A major, horn+viola+piano, 3/4; Dec 18 Cavatina F minor, English horn+cello+piano, 4/4; Dec 17 Aria D major, cello+piano, 3/4; Dec 16 Ballade B minor, viola+piano, 6/8. G minor with viola lead in 4/4, E-flat major with bassoon lead, and F major solo piano in 6/4 are all new combinations for this run.

## d1 — Notturno in G Minor, "The Beekeeper's Garden" (picked)
- **Character:** a quiet night song. The viola sings in its warm alto register (D4–G4 mostly), the cello grounds the harmony and later sings and counterpoints, and the piano lays a deep bass-octave ground. Image: hives at the bottom of a garden after dark, the bees settled, a lamp in the window.
- **Key:** G minor (B section in the relative major, B-flat).
- **Form:** A (1–7) – A1 (8–13, cello enters) – B (14–17, B-flat major, cello sings the hook) – A2 (18–21, full return) – Coda (22–25) – closing chord (26).
- **Hook (2 bars):** a rising-third sigh, D4–F4–Eb4–D4, answered by the stepwise descent C4–Bb3–A3–G3.

### Returns table (d1, as written)
| Bar | Hook return | Variation |
|---|---|---|
| 1 | A statement (D4–F4–Eb4–D4 \| C4–Bb3–A3–G3) | none |
| 5 | A answer | ornament (passing eighths F4–Eb4) + shift (ends by leaping up to G4) |
| 8 | A1 return | ornament (upper-neighbour turn Eb4–F4–Eb4) + reharmonize (answer over Eb, then C minor) |
| 12 | A1 close | none (the one allowed exact repeat of the statement, closing the paragraph) |
| 14 | B, B-flat major (cello sings F3–D4–C4–Bb3 \| A3–G3–F3–Eb3) | shift (transposed to the relative major, cello) + reharmonize |
| 16 | B continuation (viola answers C4–Eb4–D4–C4) | shift (sequence up a fourth, viola takes over) + fill |
| 18 | A2 return | fill (descending eighths Eb4–D4–C4–Bb3) + ornament + cello countermelody |
| 22 | Coda | reharmonize (answer over C minor) + shift (register sinks to G3 for the close) |

### Section texture plan (d1)
| Section | Texture |
|---|---|
| A (1–7) | Viola + piano; cavatina-style held low bass octave, fifth on beat 3, soft tenor quarters (2 voices) |
| A1 (8–13) | Cello enters with a low answering line; serenade texture, low octave on 1, fifth octave on 3, tenor broken eighths (3 voices) |
| B (14–17) | B-flat major: cello sings the hook in the tenor (14–15), viola answers (16–17); held low bass octave with tenor broken eighths |
| A2 (18–21) | Full return: viola melody, cello countermelody, heavier low octave, softer tenor |
| Coda (22–25) | Thins to chorale: cello settles on low roots, viola sinks to G3, ritardando |
| Close (26) | Low G octave rings under a gently rolled chord |

### Register plan (d1)
| Track | Range | Target ≥ C5 |
|---|---|---|
| Viola (lead) | F#3–G4 (54–67) | 0% |
| Cello | C2–D4 (36–62) | 0% |
| Piano | F1–C5 (29–72; C5 only as a rare inner tone) | < 1% |
| Whole piece | measured 0.3% of note-time ≥ C5, 48.3% below C3, median 48 | ≤ 5% planned |

## d2 — Mélodie in E-flat Major, "The Saddler's Workshop"
- Bassoon lead (C3–C4), cello bass/countermelody, piano. 3/4.
- Form: A (1–8) – A1 (9–15, cello answering line) – B (16–22, C minor; cello sings the hook) – A2 (23–28) – Coda (29–32) – close.
- Hook: rising-third sigh Eb3–G3–Bb3 | Ab3–G3–F3.
- Returns: 1 statement (none); 5 answer (ornament, passing Ab3); 9 A1 (fill, F3–G3 passing eighths); 13 restatement; 16 B in C minor (shift down a third + reharmonize, cello); 20 B continuation (fill); 23 A2 (ornament + fill, eighth-note turn); 25 sequence in C minor (shift); 29 coda (reharmonize over Ab + shift).
- Texture: A bassoon + Ländler piano (cello sustained roots); A1 aria texture with cello line; B minor contrast, broken eighths; A2 fullest; coda chorale.
- Register: bassoon C3–C4 (48–60), cello Bb1–Eb3, piano Eb1–G3.

## d3 — Loure in F Major, "The Orchard Well in Winter" (solo piano)
- Slow French loure in 6/4 with gently dotted figures. Form: A (1–5) – A1 (6–10) – B (11–15, D minor) – A2 (16–19) – Coda (20–22) – close.
- Hook: F3–A3–C4–Bb3–A3–G3, a dotted rising arpeggio that turns back down.
- Returns: 1 statement (none); 4 answer (shift up + ornament); 6 A1 (fill, A3–Bb3 passing notes); 11 B in D minor (shift + reharmonize); 16 A2 (fill, eighth-note passing tones); 20 coda (shift down + reharmonize over Bb).
- Texture: A pastorale drone; A1 ballade texture with tenor eighths; B fuller sicilienne-style climax; A2 sicilienne; coda chorale.
- Register: melody D3–F4, bass F1–C4.

## Standing rules
Lower and fuller: melody mostly at or below C5, warm low instruments, full bass throughout. Original material only. Length 60–95 s.
