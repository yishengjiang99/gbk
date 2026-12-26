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
