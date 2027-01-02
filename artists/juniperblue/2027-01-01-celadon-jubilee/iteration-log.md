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

## Day 2 — 2027-01-02 (iteration 2/3)

Feedback was pulled before revising. Top and bottom songs are the same as on Day 1; there are still no rejected songs. The arrangement remains an energetic D major hard-bop tune with an early hook.

### Critique of Day 1
- The opening and closing heads moved through long stretches of quarter notes with few places for the clarinet to breathe.
- Both solos stayed close to paraphrases of the theme and lacked a distinct build and release. The French horn background lines in the clarinet solo sometimes overlapped the soloist.
- The only exchange with the drums was a short two-bar call and two-bar reply.
- The French horn countermelody was fairly busy, and the low-band share (0.466) was closer to the 0.40 floor than desirable.

### Changes (compose_day2.py)
1. Reframed both heads: the first A keeps Beethoven's quarter-note theme recognizable, while later phrases use rests, sustained notes, pickups and notes tied across barlines. The lead now has 12 notes crossing barlines. A first version varied the rhythms so much that motif recurrence fell to 0.24 in the pre-check; restoring the original quarter-note figure in several returns brought it back to 0.31.
2. Hand-wrote a new clarinet solo: a stop-time question, a syncopated phrase with blue notes, a bebop eighth-note climb to B4 (sounding), and a relaxed return. Hand-wrote a new French horn solo: lyrical opening, low chromatic passage, stepwise ascent to A4 (sounding), and a gentle descent. The other horn lays out or answers only in the soloist's gaps.
3. Reduced the intro to bass and piano with a clarinet pickup. Made the first two bars of the breakdown a clarinet-and-bass duet, and removed most drums from the final bridge and coda.
4. Expanded the drum exchange into 16 bars of trading fours: clarinet, drums, French horn, drums. The song grows from 82 to 94 bars (124.6 → 142.8 s). All 24 sections are recorded in `project.meta.sections`.
5. Wrote a new, more sustained French horn countermelody for the final chorus and adjusted two chords to support the new melodic lines.
6. Added bass approach fills at seven section changes, lengthened walking bass notes, and raised bass volume from 66 to 73. Clarinet volume is unchanged. Rendered only with gbk's engine.

### Day 2 gate → gate-report.json
**PASS — 100/100**, 0 hard fails, 0 warnings.

| Metric | Day 1 | Day 2 |
|---|---:|---:|
| Rendered duration | 129.0 s | 147.3 s |
| Note-time at or above C5 | 0% | 0% |
| Centroid | 1119 Hz | 1027 Hz |
| Low band (60–250 Hz) | 0.466 | 0.561 |
| Lead velocity SD | 10.0 | 8.2 |
| Motif recurrence / literal / varied / unrelated | 0.39 / 0.37 / 0.33 / 0.30 | 0.31 / 0.34 / 0.34 / 0.31 |
| Texture density contrast | 0.98 | 1.15 |
| Loudness / true peak | −16.0 LUFS / −1.2 dBTP | −16.0 LUFS / −1.2 dBTP |

Registers: clarinet A3–B4, French horn F3–A4, piano E3–Ab4, upright bass Db2–F3. Checks used note data and the gate; no separate listening pass was available.

### Day 3 plan (2027-01-03)
- Widen the clarinet dynamics again toward Day 1's 10.0 SD; 8.2 still clears the minimum of 6.
- Review the balances and the joins into and out of the new trading-fours section before the final render, then publish only if the final gate passes.

Not published; publication remains planned for Day 3.
