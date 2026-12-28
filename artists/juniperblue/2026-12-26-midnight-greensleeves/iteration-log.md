# Midnight Greensleeves — Iteration Log

## Day 1 (2026-12-26) — Concept, 3 Drafts, Pick & Revision r1

### Chosen Classic & Jazz Concept
- **Source Classic:** *Greensleeves* — Traditional English folk tune (c. 1580, public domain)
- **Title:** Midnight Greensleeves (`2026-12-26-midnight-greensleeves`)
- **Contrast vs. Previous Release (*Amber Gymnopédie*):**
  - *Amber Gymnopédie*: 19th-century French classical, 4/4 cool swing, Bb major, 168 BPM, Trombone lead.
  - *Midnight Greensleeves*: 16th-century English traditional folk, **3/4 modal Dorian jazz waltz**, **C Dorian / C minor**, **132 BPM**, **Tenor Saxophone** lead with Acoustic Piano, Vibraphone, Upright Bass, and Jazz Kit.
- **Standing Sound Rule:** Warm, full, dark without getting muddy. Melody sits in G3 (55) – Bb4 (70), strictly below C5, with rich upright bass in C2–G3 and soft cymbal/vibes velocities keeping the spectral centroid around ~716 Hz.

### The 3 Drafts & Tradeoffs
All three drafts passed `artist-precheck.mjs` and rendered cleanly through `scripts/artist-render.ts --artist juniperblue` at -16.0 LUFS:

| Draft | Sub-genre / Feel | Meter & BPM | Instrumentation | Gate Score | Warnings | Centroid Hz | Low Band | % >= C5 | Motif (rec / var / lit / unr) |
|---|---|---|---|---|---|---|---|---|---|
| **d1** *(picked)* | Modal Dorian Jazz Waltz | 3/4, 132 BPM | Tenor Sax, Acoustic Piano, Vibes, Upright Bass, Jazz Kit | **100** | none | 684 Hz | 0.915 | 0.7% | 0.37 / 0.59 / 0.13 / 0.28 |
| **d2** | Nocturnal Modal Bossa-Jazz | 4/4, 114 BPM | Clarinet, Jazz Guitar, Rhodes EP, Upright Bass, Jazz Kit | **100** | none | 773 Hz | 0.840 | 0.0% | 0.42 / 0.27 / 0.15 / 0.58 |
| **d3** | Soul-Jazz 6/8 Pocket Waltz | 3/4, 120 BPM | Baritone Sax, Rhodes EP, Jazz Guitar, Upright Bass, Jazz Kit | **99** | `motif` | 930 Hz | 0.892 | 0.0% | 0.21 / 0.50 / 0.07 / 0.43 |

- **Why `d1` won:** `d1` tied `d2` at a clean 100/100 with zero warnings, and decisively beat both `d2` and `d3` musically and structurally. *Greensleeves* breathes naturally in 3/4, and `d1` achieved far stronger thematic unity (`variedShare: 0.59`, `unrelatedShare: 0.28`) than `d2` (`variedShare: 0.27`, `unrelatedShare: 0.58`), where stretching the melody into 4/4 bossa loosened phrase coherence. `d3` had a great earthy groove but fell short on motif recurrence (`0.21 < 0.30`).

### Revision `r1` — What Was Deepened
1. **Harmony & Turnarounds:** Added 2-chords-per-bar jazz turnarounds (`Dm7b5 -> G7alt`, `Fm9 -> Bb13` backdoor, `BbMaj9 -> Am7b5`, `AbMaj7#11 -> Db9#11` tritone-sub cascade) across A1, A2, B1, B2, Interlude, and Out Head A3.
2. **Piano Call-and-Response Fills:** Added short Bill Evans-style inner-voice piano answer phrases in the breath gaps at the end of A1, A2, and B1.
3. **Register & Countermelody Blend:** Moved the Out Head A3 Vibraphone countermelody into the warm mid-register (`G3–Eb4`), eliminating the 0.7% >= C5 excursion (`maxPitch: 77 -> 70`, `pctNoteTimeAtOrAboveC5: 0.7% -> 0%`).
4. **Dynamic Arc & Phrasing:** Widened section-to-section contrast (hushed Intro/Interlude/Breakdown/Coda, full Out Head B3 climax), doubling `velocityContrast` (`6.1 -> 12.3`) and lifting lead `velocitySd` (`10.2 -> 15.1`).

### Revision `r1` Gate Metrics
- **Gate Result:** **PASS — Score 100 / 100** (0 hard fails, 0 warnings)
- **Duration:** 129.8 s (min 90 s)
- **Intro / Hook Arrival:** `introSec: 1.4 s`, `leadEntrySec: 2.3 s` (max 8 s)
- **Register:** `0.0%` >= C5 (max 12%), `medianPitch: 57`, `maxPitch: 70 (Bb4)`, `16.0%` < C3
- **Motif / Thematic Return:** `motif3Recurrence: 0.31`, `variedShare: 0.59`, `literalShare: 0.06`, `unrelatedShare: 0.34`
- **Texture:** `densityContrast: 1.03`, `activeTrackRange: 2`, `velocityContrast: 12.3`, 12 sections
- **Dynamics:** Tenor Sax `velocitySd: 15.1`, `velocityRange: 82`
- **Loudness & True Peak:** `-16.0 LUFS` (-17 to -15), `-1.8 dBTP` (max -1)
- **Low Band & Brightness:** `lowBandShare: 0.904` (min 0.40), `centroidHz: 716 Hz` (max 1650 Hz)

### Honest Musical Critique (End of Day 1)
- **What works well:** The *Greensleeves* theme is immediately unmistakable in C Dorian 3/4, the 2-chord jazz turnarounds give the classic real modern-jazz momentum, and the 0% >= C5 register with 716 Hz centroid hits Yisheng's warm/dark sound profile cleanly.
- **What needs work on Day 2:**
  1. **Low-end heaviness (`lowBandShare: 0.904`, `centroidHz: 716 Hz`):** It is *very* dark/bass-heavy right now. Bringing the Acoustic Piano and Tenor Sax mid-range presence slightly forward (and easing upright bass velocity/volume slightly so lowBand sits around ~0.72–0.82 and centroid around ~850–1050 Hz) will make the lead sing with more definition without losing warmth.
  2. **Solo depth & phrasing:** The 16-bar Tenor Solo and 12-bar Piano/Vibes Solo are solid Day 1 sketches, but on Day 2 they should get richer rhythmic variety (triplet pickups, syncopated anticipations across barlines, real bebop/Dorian enclosures, and an actual hand-written right-hand Acoustic Piano solo trading 4s with Vibraphone).
  3. **Drum & Bass interplay:** Add subtle waltz drum fills into major section boundaries (into B1, Tenor Solo, and Out Head A3) and more melodic walking bass voice-leading (chromatic approaches, double-stops/pedals in the Breakdown).

## Day 2 (2026-12-27) — Iteration 2/3: Melody & Phrasing, Hand-Written Solos, Arrangement Contrast (r2)

### Critique of Day 1 (r1)
- **Strengths kept:** The Greensleeves theme was immediately recognizable in the C Dorian 3/4 waltz, the 2-chord turnarounds gave it jazz momentum, and the register was safely dark (0% >= C5, max Bb4).
- **Mix was very bass-heavy:** lowBandShare 0.904, centroidHz 716. The tenor and piano sat behind the upright bass.
- **Phrasing was mostly continuous:** the head lines ran phrase-to-phrase with few real breaths, and cadence notes were rarely allowed to ring.
- **Solos were sketches:** the 16-bar tenor solo was competent but had little narrative shape. The section labelled "Piano Solo" was actually a **vibraphone** line, and the tenor came back in its last two bars, so there was no real piano solo and no trading.
- **Breakdown was static:** a bass pedal plus piano shells, with no bass feature. The final B3 had vibes pads rather than a real countermelody.
- **First r2 pass caught and fixed:** an early draft of r2 had bar-length errors in A2, the tenor solo and the piano solo, so those lines drifted across barlines and spilled into the next section. It also doubled the intro pickup and pushed motif recurrence down to 0.24. All phrase lengths were checked against their bar windows, the duplicate pickup was removed, and A2 went back to its Day 1 ornamented turn so the hook figures keep recurring.

### Day 2 Changes (r2)
1. **Melody & phrasing**
   - **Head A1:** a breath (half-beat rest) after the first 4-bar phrase's D4, and the cadential D4 is held longer (2.5 beats) before the B3 turn.
   - **Head B1:** the Bb4 peak is sustained for 2 beats, followed by a breath after D4. The cadence D4 rings for 2.5 beats.
   - **Head B2 / Out heads:** syncopated pickups on the "and" of 3 and held final cadences. The coda's F4 is sustained through the phrase end, and the last two C4s are held for full bars.
   - **Dynamics:** accent, ghost and tenuto markings plus the phrase arch keep the lead expressive. Tenor velocity SD is 14.1 (range 82), well above the minimum of 6.
   - **Theme identity:** A2 keeps its Day 1 upper-neighbour turn, so the Greensleeves contour stays intact.
2. **Hand-written tenor solo (16 bars, bars 39–54), with a narrative arc**
   - **Bars 1–4, statement:** the rising Greensleeves cell C–Eb–F → G–A–G → F–D, sung in long values, then a sigh down to Bb3 and a held C4.
   - **Bars 5–8, development:** a triplet pickup (D–Eb–F), a chromatic enclosure of D4 (E–F–Eb–D), and a half-cadence breath on D4.
   - **Bars 9–12, tension:** an ascending pickup from G3, a stepwise climb F–G–A to the **Bb4 peak**, then a chromatic upper-neighbour turn (A–Bb–A) releasing downward.
   - **Bars 13–16, release:** a descending line into the hook fragment G–B–D–F, settling on Eb4 → C4.
   - The vibes lay out for the whole solo.
3. **Hand-written piano solo (8 bars, bars 55–62, B changes)**
   - Right hand only, with sparse left-hand shells (3rds/7ths) underneath. **The tenor lays out completely.**
   - Bars 1–4 paraphrase the B theme lyrically (D–F–G → Bb peak → descent) and breathe on a held C4.
   - Bars 5–8 develop it with a triplet enclosure (F–G–Ab–G), an enclosure of C4 (C–B), and a descending release Eb–D–C.
   - The vibes give sparse conversational replies only in the piano's breaths (bars 58 and 62).
4. **Trading twos (4 bars, bars 63–66):** a new section. The piano plays a 2-bar Greensleeves quote (Eb–F–G–A–G / F–Eb–D–C), and the vibes answer with 2 bars (G–Bb–A–G / F–Eb–D–B–D) while the piano comps. Drums switch from brushes to sticks, and a low-tom pickup leads into the breakdown.
5. **Arrangement and section contrast**
   - **Intro:** bass and piano only, on a G2 pedal (at or above E2). The tenor pickup of the hook arrives at about 2.3 s.
   - **Heads:** A1/A2 are tenor, piano, bass and brushes. The vibes enter at B1, with a brush pickup into B1.
   - **Interlude:** tenor and drums drop out.
   - **Solos:** the tenor solo has no vibes. The piano solo has no tenor.
   - **Breakdown (bars 67–70), bass feature:** a hand-written bass solo over piano shells with drums out. It goes from the G2 dominant pedal up through D3–F3–G3, sighs down Eb3–C3, rises Ab2–C3–Eb3–F3, and walks chromatically D3–B2–A2–G2. A low-tom/snare pickup leads into the out head.
   - **Out head A3:** the vibes countermelody in the warm low-mid register.
   - **Out head B3:** a **new vibes countermelody** in contrary/oblique motion under the final B theme (it replaces the Day 1 pad).
   - **Coda:** drums out, a hushed hook echo, a G2 pedal, and a final low C2 root for weight.
   - project.meta.sections now lists 13 sections, including "Trading Twos".
6. **Sound balance (warm, dark, bass present)**
   - Track volumes: Tenor 88 → 96, Piano 70 → 80, Bass 92 → 78, Vibes 58 → 56, Drums 88 → 84.
   - Result: centroid 716 → **833 Hz**, lowBand 0.904 → **0.847**. The mids come forward while the low end stays strong.
   - Register stays at 0% >= C5 (max Bb4 = 70).

### Day 2 Gate Metrics (r2, rendered with artist-render.ts --artist juniperblue)
- **Gate Result:** **PASS — Score 100 / 100** (0 hard fails, 0 warnings)
- **Duration:** 129.8 s
- **Intro / hook arrival:** introSec 1.4 s, leadEntrySec 2.3 s
- **Register:** 0.0% >= C5, 17.0% < C3, medianPitch 56, maxPitch 70 (Bb4)
- **Motif:** motif3Recurrence 0.30, variedShare 0.35, literalShare 0.13, unrelatedShare 0.52
- **Texture:** densityContrast 0.97, activeTrackRange 2, velocityContrast 13.5, 13 sections
- **Dynamics:** Tenor velocitySd 14.1, velocityRange 82
- **Loudness / peak:** -16.0 LUFS, -1.2 dBTP
- **Low end / brightness:** lowBandShare 0.847, centroidHz 833 Hz

### Notes for Day 3
- motif3Recurrence sits right at the 0.30 warning floor (it was 0.31 on Day 1), and unrelatedShare rose from 0.34 to 0.52. On Day 3, tie the solo and trading phrases more explicitly to Greensleeves 3-note figures so there is more margin.
- The mix is still bass-forward (lowBand 0.847). Day 3 can check by ear whether the tenor reads clearly in front.
- Day 3 is the final polish and publication day.

---

## Day 3 — 2026-12-28 (Iteration 3: Stem LUFS Calibration, Motivic Cohesion & Publication)

### Per-Section Stem LUFS Audit (raw unnormalized engine output via ffmpeg ebur128)
Measuring soloed stems on `r2` revealed that the Upright Bass (`-37.7 LUFS`) sat **9.2 dB louder** than the Tenor Sax lead (`-46.9 LUFS`) and even the Acoustic Piano (`-43.1 LUFS`) and Vibes (`-46.0 LUFS`) sat above the Tenor in several sections.

| Stem | r2 Overall LUFS | r3 Overall LUFS | Delta | Mix Role in r3 |
|---|---:|---:|---:|---|
| Tenor Sax (Lead) | -46.9 | **-41.3** | +5.6 dB | Unmistakably up front (#1 voice across all heads & solo) |
| Upright Bass | -37.7 | **-41.7** | -4.0 dB | Warm, present pocket anchored just below the Tenor |
| Acoustic Piano | -43.1 | **-45.2** | -2.1 dB | Clear mid-range comping; steps up in Piano Solo (-45.1) |
| Jazz Kit | -45.8 | **-46.3** | -0.5 dB | Brushed/ride pulse sitting 5.0 dB behind the Tenor |
| Vibraphone | -46.0 | **-48.0** | -2.0 dB | Shimmering countermelody in Out A3/B3; steps up in Interlude (-46.6) & Trading Twos (-44.1) |

### Day 3 Musical & Mix Changes (`compose_r3.py`)
1. **Thematic Tenor Solo & Motivic Cohesion:**
   - Reworked bars 5–16 of `TSOLO` so the 16-bar solo develops recognizable 3-note *Greensleeves* cells naturally across its full arc: statement (`C-Eb-F-G-A-G`), triplet development (`Eb-F-G-A-G-F`, `F-Eb-D`), B-theme climax paraphrase (`Bb4-A4-G4-F4` + `Bb3-C4-D4-Eb4`), and cadence release (`B3-C4-D4-Eb4`, `D4-B3-G3`, `C-Eb-F-D-C`).
   - Tightened `TR_VB` resolution in Trading Twos into a clean `C4` answer.
   - Result: `motif3Recurrence` jumped **0.30 → 0.44** (+0.14 margin above 0.30 floor), `variedShare` rose **0.35 → 0.45**, `unrelatedShare` dropped **0.52 → 0.42** (max 0.60), while `literalShare` stayed low at **0.13**.
2. **Stem-Calibrated Mix Balance:**
   - Track CC7 volumes adjusted: Tenor Sax `96 → 124`, Upright Bass `78 → 62`, Acoustic Piano `80 → 70`, Vibraphone `56 → 48`, Jazz Kit `84 → 82`, plus expressive velocity lift on Tenor phrases (`velocitySd` 14.1 → **14.6**) and Piano/Vibes solo turns.
   - Result: `lowBandShare` balanced from `0.847 → 0.705` (floor 0.40), `centroidHz` warmed from `833 → 1130 Hz` (MP3) / `1156 Hz` (WAV) — well below the 1650 Hz ceiling, register remains `0.0% >= C5`.

### Final Gate Metrics (r3 / published `song.mp3`, rendered with `artist-render.ts --artist juniperblue`)
- **Gate Result:** **PASS — Score 100 / 100** (0 hard fails, 0 warnings)
- **Duration:** 129.8 s (min 90 s)
- **Intro / hook arrival:** introSec 1.4 s, leadEntrySec 2.3 s
- **Register:** 0.0% >= C5, 17.0% < C3, medianPitch 56, maxPitch 70 (Bb4)
- **Motif:** motif3Recurrence 0.44, variedShare 0.45, literalShare 0.13, unrelatedShare 0.42
- **Texture:** densityContrast 0.98, activeTrackRange 2, velocityContrast 11.1, 13 sections
- **Dynamics:** Tenor velocitySd 14.6, velocityRange 82
- **Loudness / peak:** -16.3 LUFS (WAV -16.0 LUFS), -1.4 dBTP (WAV -1.2 dBTP)
- **Low end / brightness:** lowBandShare 0.705, centroidHz 1130 Hz (WAV 1156 Hz)

### Publication
- **Published URL:** https://compose.grepawk.com/s/midnight-greensleeves-zdvr688k
- **Artist account:** `juniperblue`
- **Source Classic Credit:** *Greensleeves* (Traditional English, c. 1580, public domain)
