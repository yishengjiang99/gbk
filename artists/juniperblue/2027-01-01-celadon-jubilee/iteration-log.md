# Celadon Jubilee — Iteration Log

**Source classic:** *Ode to Joy* — Ludwig van Beethoven, Symphony No. 9 in D minor, Op. 125, finale (1822–1824). Public domain.

## Day 1 — 2027-01-01 (iteration 1/3)

Previous Juniper Blue reworks: Satie, *Gymnopédie No. 1* (Amber Gymnopédie); traditional English, *Greensleeves* (Midnight Greensleeves); Grieg, *In the Hall of the Mountain King* (Umber Mountain King). The earlier folders are original compositions. Beethoven's theme is new to this catalog. D major hard bop at 158 BPM with clarinet and French horn contrasts with Grieg's B minor boogaloo led by baritone sax.

Feedback was pulled before composing. The top songs are major-key swing with an immediate full band; there are no rejected or 1-star songs. Evidence is limited, so this was weighed lightly.

### Drafts
| Draft | Arrangement | Score | Hard fails | Warnings | Centroid | Low band |
|---|---|---:|---|---|---:|---:|
| d1 | D major hard bop, 158 BPM; clarinet, French horn, piano | 100 | 0 | 0 | 765 Hz | 0.692 |
| d2 | A major bossa nova, 124 BPM; French horn, nylon guitar, Rhodes | 100 | 0 | 0 | 653 Hz | 0.722 |
| d3 | C major modal jazz, 108 BPM; jazz guitar, organ, Rhodes | 99.9 | 0 | dynamics | 619 Hz | 0.596 |

**Picked d1.** The tool selected d1 on the tie. The two-horn dialogue and swinging walking bass suit a celebratory New Year piece, and d1 is closest to the top-performing songs.

### Pre-render fixes
- Compacted the 6/9 voicing after discovering muddy fallback chords below E3.
- Transposed d3 down as a whole to C major to keep its lead below C5.
- Restored more of Beethoven's quarter-note motif in the returns and solos, varying phrase endings, after the first pre-check showed low motif recurrence.

### Critique of d1
- The theme is clear, but the French horn chorus repeated the opening head changes, and the form moved directly from a quiet breakdown to the out-head.
- Stem renders showed the bass dominating: overall RMS bass −35.1 dB, clarinet −41.7 dB, piano −40.7 dB, French horn −48.1 dB, drums −59.5 dB. The drums were nearly inaudible.
- Lead velocity deviation was 6.7, only just above the target of 6.
- Checks used note data, stem measurements and the gate; no separate listening pass was available.

### Changes (d1 → r1, compose_r1.py)
1. The clarinet solo begins with two bars of stop-time; the French horn adds bridge-derived replies later in that solo.
2. Reharmonized the entire French horn solo chorus, checking the existing melody against the new chords.
3. Added a four-bar drum trade before the out-head and a four-bar climax tag sequencing the theme into Bb major (flat VI relative to D), returning through minor iv and ii–V. Length: 74 → 82 bars, 112.4 → 124.6 s.
4. Widened clarinet dynamics: velocity SD 6.7 → 10.0.
5. Rebalanced track volumes: clarinet 108 → 120, French horn 88 → 106 (with stronger horn-solo velocities), piano 112 → 105, bass 82 → 66, drums 68 → 112. Changed the quiet jazz-kit patch to the standard kit and raised drum velocities moderately. No custom mastering.

| Overall stem RMS (dB) | d1 | r1 |
|---|---:|---:|
| Clarinet | −41.7 | −39.5 |
| French horn | −48.1 | −44.4 |
| Acoustic piano | −40.7 | −41.9 |
| Upright bass | −35.1 | −39.1 |
| Drums | −59.5 | −42.3 |

r1 is logged in drafts.json against d1.

### Day 1 gate → gate-report.json
- **PASS — 100/100**, 0 hard fails, 0 warnings.
- Duration 129.0 s; lead entry 3.0 s.
- Register: 0% of note-time at or above C5; lead range A3–B4; bass Db2–E3; final bass note D3.
- Motif: recurrence 0.39, literal 0.37, varied 0.33, unrelated 0.30.
- Texture density contrast 0.98; 21 sections.
- Loudness −16.0 LUFS; true peak −1.2 dBTP.
- Low band 0.466 (floor 0.40); **centroid 1119 Hz** (ceiling 1650 Hz).

### Day 2 plan (2027-01-02)
- After rebalancing, the low-band share fell from 0.692 to 0.466. Raise the bass slightly or lengthen its notes for a stronger low end while keeping the clarinet in front.
- Give the clarinet more breaths in the quarter-note heads and add ornaments to reduce the remaining literal returns.
- Write more individual bass fills into section changes and refine the French horn countermelody.

Not published; publication is planned for Day 3 after three daily iterations.
