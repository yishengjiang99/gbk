# Celadon Jubilee — Juniper Blue (Day 2, iteration 2/3, 2027-01-02)

Original melody: **"Ode to Joy"** by **Ludwig van Beethoven**, from the finale of **Symphony No. 9 in D minor, Op. 125** (1822–1824), public domain. Jazz arrangement by Juniper Blue.

- **Slug:** celadon-jubilee
- **Genre, key and tempo:** D major hard bop (the original key of Beethoven's theme), 158 BPM, swung eighths (62%), 4/4.
- **Instrumentation:** clarinet lead, French horn, acoustic piano, upright bass, drum kit.
- **Planned duration:** 94 bars × 4 beats × 60 / 158 BPM = **142.8 s**; Day 2 render with tail 147.3 s.
- **Hook arrival:** bass and piano from 0 s; clarinet pickup at the end of bar 2, main theme at bar 3 (**3.0 s**).
- **Build:** `python3 compose_day2.py <output folder>`, which rebuilds Day 1 through `compose_r1.py` and applies the Day 2 revision.

## Jazz spin
A New Year celebration: Beethoven's hymn becomes a buoyant hard-bop quintet tune. The stepwise theme receives two-beat harmonic rhythm, ii–V–I chains, secondary dominants, Lydian flat-VII chords, minor-iv backdoor cadences, tritone substitutions and a flat-VI climax. Warm and dark, with a strong upright bass. Day 2 adds breaths, sustained cross-barline notes and pickups, and completely rewrites both solos by hand.

## Feedback
Pulled again on Day 2. The top songs are unchanged: major-key pieces (Indigo Lantern Walk in Bb major, rated 5 stars by Yisheng; Flintlock Alley in Ab major; Lantern Orchard in A major). The bottom songs are Ironwood Run (C minor) and Cedar Switch (Eb major, slower). There are no rejected or 1-star songs. Keep the energetic major-key swing and early hook, while following the low-register rules rather than the brighter register of some earlier songs. Evidence is limited.

## Day 1 drafts compared
1. **d1 — selected:** D major hard bop, 158 BPM — clarinet, French horn, piano, upright bass, kit. 74 bars.
2. **d2:** A major bossa nova, 124 BPM — French horn, nylon guitar, Rhodes, upright bass, kit. 65 bars.
3. **d3:** C major / Lydian modal jazz, 108 BPM — jazz guitar, organ, Rhodes, upright bass, kit. 63 bars.

d1 tied with d2 at 100/100 and was selected by the draft tool, then revised as r1 on Day 1.

## Hook
Bars 3–4, D major: **F#4 F#4 G4 A4 | A4 G4 F#4 E4**, Beethoven's quarter-note theme. The scripts write all material in C and transpose each draft as a whole.

## Returns table
| Bar | Section | Variation |
|---|---|---|
| 3 | Head A1 | none |
| 7 | Head A2 | shift — syncopated descent across the barline; reharmonize |
| 11 | Head B | shift — Beethoven's contrasting bridge with rests; reharmonize with a tritone substitution |
| 15 | Head A3 | shift — earlier breath after the first descent; reharmonize |
| 19–34 | Clarinet solo | fill and shift — written stop-time question, syncopated blues development, bebop climax, relaxed return |
| 35–50 | French horn solo | fill and reharmonize — written lyrical solo rising from a low chromatic passage to its own climax |
| 51 | Breakdown | shift — clarinet sings the answer phrase of the theme over bass |
| 55 | Trade 1 — clarinet | fill — original theme followed by a blue-note chromatic approach |
| 59 | Trade 1 — drums | shift — drums echo the phrase rhythm |
| 63 | Trade 2 — French horn | shift and reharmonize — horn states the second half of the theme |
| 67 | Trade 2 — drums | fill — escalating drum answer into the final chorus |
| 71 | Out A1 | shift and reharmonize — syncopated descent, new cadence |
| 75 | Out A2 | shift — sequence down a tritone; reharmonize |
| 79 | Out B | shift — bridge with longer breaths; reharmonize |
| 83 | Out A3 | ornament and reharmonize — neighbour-note turn on the descent; backdoor cadence |
| 87 | Flat-VI tag | shift — sequence down a major third to Bb major; reharmonize |
| 91 | Coda | fill and shift — fragmented theme with a pickup into the final 6/9 |

## Form and textures
| Bars | Section | Texture |
|---|---|---|
| 1–2 | Intro | upright bass and sparse piano; clarinet pickup |
| 3–6 | Head A1 | clarinet, piano comping, walking bass, ride; no French horn |
| 7–10 | Head A2 | clarinet and walking rhythm section |
| 11–14 | Head B | clarinet, sustained piano, two-feel bass, soft drums, French horn inner notes |
| 15–18 | Head A3 | walking rhythm section returns; short French horn answers |
| 19–34 | Clarinet solo | two bars of stop-time, then clarinet over walking rhythm section; two-feel bridge; French horn only in gaps |
| 35–50 | French horn solo | French horn featured; first two bars without drums; clarinet lays out except for one reply |
| 51–54 | Breakdown | clarinet and bass duet for two bars; piano enters in bar 53; one French horn reply in bar 54; no drums |
| 55–58 | Trade 1 — clarinet four | clarinet with piano, bass and drums |
| 59–62 | Trade 1 — drum four | drums alone |
| 63–66 | Trade 2 — French horn four | French horn with piano, bass and drums |
| 67–70 | Trade 2 — drum four | drums alone, with piano and bass pickup at the end |
| 71–78 | Out A1–A2 | full quintet with a new, sustained French horn countermelody |
| 79–82 | Out B | clarinet, sustained piano, two-feel bass; French horn enters halfway; drum pickup only at the end |
| 83–86 | Out A3 | full quintet and French horn countermelody |
| 87–90 | Flat-VI tag | full quintet climax |
| 91–94 | Coda | clarinet, piano, two-feel bass; drums only on the first bar; French horn joins at the end |

## Harmony
Chord symbols below are the C-major source symbols from the scripts; transpose up a whole step for the sounding D-major chords.
- Head A1 and clarinet solo 1: Cmaj9 Dm9 | Dm9 G13 | Cmaj9 Am9 | Am9 G13
- Head A2 and clarinet solo 2: Fmaj9 Bbmaj7#11 | Gm9 C13 | Fmaj9 D13 | Dm9 G13 C6/9
- Head B and clarinet solo 3: Dm9 Am9 | Bbmaj7#11 Fmaj9 | Dm9 G13 | Am9 Db9#11
- Head A3 and clarinet solo 4: Am9 Bbmaj7#11 | G13 Em9 | Fmaj9 Cmaj9 | Dm9 G13 Cmaj9
- French horn solo: see `HORN_CHANGES` in `compose_r1.py`.
- Out A1: Am9 Dm9 | Dm9 E7alt | Am9 Fmaj9 | Fmaj9 G13
- Flat-VI tag: Abmaj9 | Ebmaj9 C13 | Fm9 Dbmaj9 | Gm9 C13
- Coda: Fmaj9 Bbmaj7#11 | Dm9 G13 | Fm9 Bb13 | C6/9

## Register plan
| Track | Range |
|---|---|
| Clarinet | A3–B4, nothing at or above C5 |
| French horn | F3–A4 |
| Acoustic piano | E3–Ab4, middle-register voicings, leaving the low-mids clear |
| Upright bass | Db2–F3, mostly below C3; any pedal at E2 or above |
| Drums | subdued ride, feathered kick, hi-hat pedal, low toms in the drum trades; no crashes |
