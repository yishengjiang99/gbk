# Iteration Log — Amber Gymnopédie (Juniper Blue)

**Source Classic:** Erik Satie — *Gymnopédie No. 1* (1888, public domain)
**Work Directory:** `/workspace/juniper-weekly/2026-12-21-amber-gymnopedie`
**Target Cadence:** 7 daily iterations (Monday 2026-12-21 → Sunday 2026-12-27)

---

## Iteration 1 — Concept & 3 Drafts (Monday, 2026-12-21)

### Classic Chosen & Rationale
- **Classic:** Erik Satie — *Gymnopédie No. 1* (1888, public domain).
- **Why this classic:** Universally recognizable 4-note opening arch (`F#–A–G–F# | C#–B–C#–D | A`) that enters within ~3 seconds, sits naturally in a warm, low-mid register (0% note-time >= C5), and contrasts sharply with Juniper Blue's last 5 releases (boogaloo in Ab major, modal swing in E dorian, slow ballad in Eb minor, bossa in D minor, pianoless cool quartet in F major). Its original static two-chord `IVmaj7–Imaj7` pendulum invites bold jazz reharmonization (ii–V–I turnarounds, tritone substitutions, modal/Coltrane bridge lifts) and re-grooving.

### Overview of the 3 Drafts
1. **`draft-a` — Medium-Up 3/4 Jazz Waltz** (D major, 156 BPM, 108 bars, ~124.5 s)
   - *Combo:* Tenor Sax (lead), Vibraphone, Acoustic Piano, Upright Bass, Jazz Kit.
   - *Angle:* Preserves Satie's 3/4 meter in a Bill Evans / Sonny Rollins *Valse Hot* jazz waltz, with a 24-bar hand-written Tenor Sax solo and Bass & Drums breakdown.
2. **`draft-b` — Medium-Up 4/4 Hard-Bop / Cool Swing** (Bb major, 168 BPM, 88 bars, ~129.0 s)
   - *Combo:* Trombone (lead), Jazz Guitar, Rhodes EP, Upright Bass, Jazz Kit.
   - *Angle:* Re-grooves Satie's 3/4 waltz into a swaggering 4/4 cool swing (aligning with Juniper Blue's 5-star top song key/tempo pocket: Bb major, 168 BPM). Features a 16-bar hand-written Jazz Guitar solo, an 8-bar Trombone solo (Rhodes out), an 8-bar Bass & Drums pocket breakdown, and harmonized Out Head.
3. **`draft-c` — Cool Afro-Latin / Bossa-Jazz Groove** (C major, 128 BPM, 68 bars, ~127.5 s)
   - *Combo:* French Horn (lead), Baritone Sax, Rhodes EP, Upright Bass, Jazz Kit.
   - *Angle:* Straight-eighth Afro-Latin / bossa-jazz tumbao with lush dark French Horn lead and deep Baritone Sax counterlines + 16-bar Baritone Sax solo.

### `scripts/artist-drafts.mjs` Scores & Comparison (`drafts.json`)
| Draft | Style / Key / BPM | Gate Status | Score | Hard Fails | Warnings | Pre-check Highlights |
|---|---|---|---|---|---|---|
| `draft-a` | 3/4 Jazz Waltz · D maj · 156 BPM | PASS | **99** | 0 | `motif` | 0% >= C5 · 124.5 s · variedShare 0.46 (motif3Recurrence 0.25) |
| **`draft-b` (PICKED)** | **4/4 Cool Swing · Bb maj · 168 BPM** | **PASS** | **100** | **0** | **0** | **0% >= C5 · 125.7 s · motif3Recurrence 0.32 · variedShare 0.33** |
| `draft-c` | 4/4 Cool Latin · C maj · 128 BPM | PASS | **100** | 0 | 0 | 0% >= C5 · 127.5 s · motif3Recurrence 0.33 · variedShare 0.35 |

### Why `draft-b` Was Chosen
- Tied for top gate score (**100 / 100**, zero hard fails, zero warnings) and selected by `artist-drafts.mjs pick`.
- Musically the boldest jazz reimagining of Satie: recasting a 3/4 French Impressionist waltz into a buoyant 4/4 cool-swing vehicle makes the Juniper Blue spin unmistakable while keeping Satie's opening motif instantly recognizable by bar 3 (3.1 s).
- Aligns directly with Juniper Blue's usage feedback (`Indigo Lantern Walk`, 5 stars, Bb major, 168 BPM) while offering rich 6-iteration headroom across both Trombone and Jazz Guitar solos, Rhodes comping, and walking bass.
- Non-winning heavy renders (`draft-a/song.wav`, `draft-c/song.wav`) were removed after `drafts.json` was logged; `draft-a` and `draft-c` project/MIDI files and `drafts.json` remain intact.

### Baseline `scripts/artist-gate.mjs` Metrics (Winning `draft-b`)
- **Result:** `PASS` · **Score:** `100 / 100` · **Hard fails:** `0` · **Warnings:** `0`
- **Duration:** `129.0 s` (min 90 s)
- **Register:** `0%` note-time >= C5 (max 12%), `10.5%` < C3, median pitch `57` (A3), max pitch `69` (A4)
- **Thematic Return / Motif:** `motif3Recurrence: 0.32`, `literalShare: 0.30`, `variedShare: 0.33`, `unrelatedShare: 0.37` (30 two-bar phrases, lead: Trombone)
- **Texture:** `densityContrast: 0.85`, `activeTrackRange: 2`, `velocityContrast: 14.5`, `12` sections (`project.meta.sections`)
- **Intro / Hook Arrival:** `leadEntrySec: 3.1 s` (max 8 s), `bpm: 168`
- **Dynamics:** `velocitySd: 8.6` (min 6), `velocityRange: 46`
- **Loudness / True Peak:** `-16.0 LUFS` (window -17..-15), `-1.8 dBTP` (max -1.0)
- **Low Band (60–250 Hz):** `0.821` (min 0.40)
- **Spectral Centroid (Brightness):** `816 Hz` (max 1650 Hz)

### Goals for Iteration 2 — Form, Harmony & Reharmonization
1. **Deepen harmonic movement:** Enrich the A-section ii–V turnarounds with secondary dominants, chromatic inner-voice movement in the Rhodes EP (guide-tone lines descending `D–Db–C–B–Bb`), and a sharper tritone-sub turnaround into the Bridge and Out Head.
2. **Expand active-track range & macro form:** Push `activeTrackRange` from 2 to 3 (e.g. a genuine 2-track Bass & Drums pocket vs. 5-track full chorus with clean rests) and sharpen the transition out of the Pocket Breakdown into Out Head A4 with a written 2-bar ensemble shout/pickup.
3. **Reduce literal repetition further:** Lower `literalShare` from 0.30 toward ~0.18–0.22 by making Head A3 and Out Tag more distinctly paraphrased while keeping Satie's motif unmistakable (`motif3Recurrence >= 0.35`).
4. **Mix warmth vs. clarity note (for Iterations 4–6):** `lowBandShare` is very high (0.821) and centroid is very dark (816 Hz); keep the lush warmth and bass presence well above 0.45 while opening up slightly more mid-range definition on Trombone and Jazz Guitar (~950–1200 Hz centroid).

---

## Iteration 2 — Form, Harmony & Reharmonization (Tuesday, 2026-12-22)

### Honest Musical Critique of Iteration 1 (`draft-b`)
1. **Static, repeated A-section harmony:** All seven A-section appearances (`Head A1`, `Head A2`, `Head A3`, `Guitar Solo A`, `Trombone Solo`, `Out Head A4`, `Out Tag`) used the exact same 8-bar progression (`Ebmaj9 | Dm9 | Cm9 | Bbmaj9 | Ebmaj9 | Dm9 G7b9 | Cm9 F13 | Bbmaj9`). It also bypassed Satie's iconic oscillating `IVmaj7–Imaj7` pendulum in `Head A1`, weakening the emotional contrast when reharmonizations arrive.
2. **Block-chord Rhodes comping without inner-voice motion:** Iteration 1's `pick_voicing` only tested 2 fixed shapes per quality without inversions, repeated the exact same static 4 notes on every rhythmic hit within a bar, and lacked slash-chord/pedal awareness and minor-major / altered dominant colors (`m(maj9)`, `13b9`, `7b13`, `13#11`, `13sus`).
3. **Mechanical walking bass:** `walk4` repeated a fixed `[root, 3rd, 5th, chromatic approach]` arpeggio pattern every 4-beat bar with no scalar passing lines or pedal-point phrasing.
4. **Bloated ending form:** `Out Head A4` (8 bars) + `Out Tag` (8 bars repeating the full A melody) + `Coda` (6 bars ending on a completely silent final bar) stretched the outro to 22 bars and diluted the final cadence.

### Specific Harmonic, Voice-Leading & Form Changes Implemented (`compose_iter2.py`)
- **Evolving Reharmonization Across Every Section:**
  - **Intro (2 bars):** Satie's `Ebmaj7#11 – Bbmaj9` pendulum with smooth Rhodes voice leading and upright bass two-feel (band enters at `0.0 s`, Trombone lead enters at `3.1 s`).
  - **Head A1 (8 bars — Satie Pendulum):** Restores Satie's signature `IVmaj7–Imaj7` pendulum in bars 1–4 (`Ebmaj7#11 | Bbmaj9 | Ebmaj9/Bb | Bbmaj9 F13sus`) before easing into a warm jazz turnaround (`Ebmaj9 | Dm9 G13b9 | Cm9 F13 | Bbmaj9 F7alt`).
  - **Head A2 (8 bars — Descending Chromatic Bass & Tritone Subs):** Reharmonizes the return with a Bill Evans chromatic descent (`Ebmaj9 | Dm11 | Db9#11 | Cm9 F13b9 | Ebmaj7#11 | Dm9 G7b13 | Cm9 B7alt | Bbmaj9 Db13#11`), using `B7alt -> Bbmaj9` tritone resolution and `Db13#11` as V7/bVI launching directly into Bridge B.
  - **Bridge B (8 bars — Lydian Lift & Minor-iv Backdoor):** Deepened to `Gbmaj7#11 | B13#11 | Fm11 | Bb13 Bb7alt | Ebmaj9 | Ebm(maj9) Ab13 | Dm9 Db9#11 | Cm9 F7alt`.
  - **Head A3 (8 bars — Bb2 Pedal Point & `vi11–II13` Turnaround):** Bars 1–4 float over a resonant `Bb2` (MIDI 46, safely >= E2) tonic pedal (`Ebmaj9/Bb | Bbmaj13 | Cm11/Bb | Ebm(maj9)/Bb`), releasing in bars 5–8 into `Ebmaj7#11 | Gm11 C13 | Cm9 F13b9 | Bbmaj9 F7alt` — harmonizing Satie's exact `D–A–G–A` motif with fresh Bill Evans color.
  - **Guitar Solo A & B (16 bars):** Active hard-bop/cool-swing changes (`G7alt`, `Bb7alt`, `Ebm9 Ab13`, `Db9#11`) with solo lines updated to spell the altered guide tones, and chromatically voice-led Trombone background pads in Solo B (`Bb3 -> A3 -> Ab3 -> G3 -> Gb3 -> F3 -> Eb3`).
  - **Trombone Solo (8 bars — Pianoless Quartet):** Rhodes drops out; Guitar switches from single notes to sparse, voice-led 2-note Freddie Green / Jim Hall guide-tone shells (3rds & 7ths) over chromatic descending changes, while the Trombone solo quotes Satie's `D–F–Eb–D–A–G–A` cell.
  - **Out Head A4 (8 bars) + Tightened Out Tag (4 bars) + Coda (6 bars):** Tightened total form from **88 bars → 84 bars** (`120.0 s` notes, `123.3 s` rendered). `Out Head A4` ends on a deceptive `Dm9 -> G7alt` cadence launching a tight 4-bar triple-turnaround `Out Tag` (`Cm9 F13b9 | Dm9 Db9#11 | Cm9 B7alt | Bbmaj9 F13sus`), resolving into a 6-bar `Coda` that returns full-circle to Satie's pendulum with a bittersweet `Ebm(maj9) -> Bb6/9 -> Bbmaj9` final held chord (no silent final bar).
- **Smooth Rhodes Voice-Leading & Inner-Voice Motion:** Upgraded `pick_voicing` to evaluate all inversions of Bill Evans rootless Type A/B and quartal shapes for minimum semitone displacement and common-tone retention, added phrase-aware comping rhythms, and introduced inner-voice chromatic/diatonic motion within 4-beat bars (`M7->6`, `13->b13`, `b7->6`, `M7->b7`). Average per-voice movement across Rhodes transitions dropped from `1.71 st` (max jump `8 st`) to `0.83 st` (max jump `4 st`) with `126` active harmonic/inner-voice shifts (vs `90` in Iter 1).
- **Upgraded Upright Bass:** Added slash-chord & `Bb2` pedal support and stepwise scalar/chordal walking lines bridging smoothly to each target root while staying in the warm `E2–F3` pocket.
- **Backup:** Saved Iteration 1 baseline artifacts (`project.json`, `amber_gymnopedie.mid`, `gate-report.json`) to `iter1/`.

### Before (Iteration 1) vs After (Iteration 2) `scripts/artist-gate.mjs` Metrics
| Metric | Iteration 1 (`draft-b`) | Iteration 2 | Target |
|---|---|---|---|
| **Gate Result & Score** | PASS · **100 / 100** | PASS · **100 / 100** | PASS (0 hard fails) |
| **Hard Fails / Warnings** | 0 / 0 | **0 / 0** | 0 / 0 |
| **Form / Duration** | 88 bars · 129.0 s | **84 bars · 123.3 s** | >= 90 s |
| **Intro / Lead Entry** | 0.0 s / 3.1 s | **0.0 s / 3.1 s** | <= 8 s |
| **% Note-Time >= C5** | 0% (median 57) | **0% (median 55)** | <= 12% |
| **Spectral Centroid** | 816 Hz | **853 Hz** | <= 1650 Hz |
| **Low-Band Share** | 0.821 (sub 0.033) | **0.825 (sub 0.033)** | >= 0.40 |
| **Loudness / True Peak** | -16.0 LUFS / -1.8 dB | **-16.0 LUFS / -2.1 dB** | -17 to -15 LUFS / <= -1 dB |
| **Motif Recurrence (`motif3`)** | 0.32 | **0.34** | >= 0.30 |
| **Varied / Literal / Unrelated** | 0.33 / 0.30 / 0.37 | **0.52 / 0.16 / 0.32** | varied >= 0.20, literal <= 0.60 |
| **Lead Velocity SD** | 8.6 | **9.2** | >= 6.0 |
| **Density Contrast / Track Range** | 0.85 / 2 | **0.84 / 2** | >= 0.50 or >= 2 |

### Notes for Iteration 3 (Melody, Phrasing & Breathing Room)
- Sculpt the Trombone head statements (A1–A4) and solo phrasing with more organic jazz articulation: intentional rests/breathing room between 2-bar phrases, syncopated anticipations across barlines, subtle grace-note pickups, and wider dynamic arcs across phrases.
- Refine the Jazz Guitar solo (16 bars) and counterlines so they converse more playfully with the Trombone (call-and-response motifs, bluesy enclosures, varied rhythmic subdivisions including triplets/syncopation rather than steady eighth-note chains).
- Keep `motif3Recurrence >= 0.30`, `variedShare >= 0.35`, and `% >= C5` at 0% while pushing expressiveness even higher.

---

## Iteration 3 — Melody, Phrasing & Breathing Room (Wednesday, 2026-12-23)

### Honest Musical Critique of Iteration 2's Melody & Phrasing
1. **Square, bar-bound phrasing with no pickups or cross-barline anticipations:** Nearly every melodic phrase in Iteration 2 started on beat 1 or beat 1.5 and stopped cleanly at beat 4. There were no anacrusis pickups launching Head A1, Head A2, or Out Head A4 out of the Breakdown, and zero syncopated anticipations ringing across barlines.
2. **Insufficient breathing room & wall-of-notes accompaniment/solos:** Guitar Solo A and B ran almost continuous chains of eighth notes with barely a single half-beat rest; Out Head A4's Jazz Guitar countermelody repeated an identical `1.5–1–1.5` rhythmic cell for 7 straight bars; and Head A3's Guitar line doubled the Trombone in parallel thirds for all 8 bars instead of conversing in call-and-response.
3. **Flat section-wide velocity shaping:** Iteration 2's `mel()` applied one broad sine curve across an entire 8-bar call rather than shaping individual 2- to 4-bar jazz phrases with breathy entrances, warm peaks, and tapered decays (`velocitySd: 9.2`, `velocityRange: 46`).
4. **Literal Out Tag repeat:** Out Tag copied the exact same 2-bar Trombone phrase twice back-to-back.

### Specific Melodic, Rhythmic, Breathing-Room & Velocity Changes Implemented (`compose_iter3.py`)
- **Phrase-Aware Expressive Velocity & Articulation Engine (`mel()`):**
  - Automatically splits every melody into sub-phrases at rests `>= 0.75` beats so **each phrase** gets its own organic velocity arch (soft breathy entrance → warm peak around 55% → tapered decay), plus subtle horn rubato (slight layback on blooming sustained notes, slight forward push on accented anticipations).
  - Added full jazz articulation markers: `>` accent, `^` tenuto/bloom, `~` breathy grace/pickup, `_` soft whisper/taper, and `!` crisp staccato bebop pop, cleanly bounded to `[50, 112]` so ghost notes stay audible and peaks stay warm.
  - Lead `velocitySd` rose from `9.2` → **`13.4`** (`velocityRange`: `46` → **`62`**).
- **Signature Pickups (Anacruses) & Cross-Barline Syncopated Anticipations:**
  - Added a cohesive, breathy 2-note jazz pickup (`~Bb3:0.5 ~C4:0.5`) launching Head A1 (bringing `leadEntrySec` from `3.1 s` → **`2.5 s`**), Head A2, and Out Head A4 out of the Bass & Drums Pocket.
  - Added cross-barline syncopated anticipations and blooming holds across A1 (`>D4:1` into bar 6, `>D4:2` into bar 8), A2 (`>D4:1` into bars 2 & 6, `>Bb3:2.5` anticipating bar 8), Bridge B (`^F4:2` suspending across `Gbmaj7#11 -> B13#11` as `#11`, `>D4:2` anticipating `Bb13`, `>C4:2.5` anticipating `Cm9`), A3 (`>Bb3:2.5`), Trombone Solo, Out Head A4 (`>B3:2` blooming across the deceptive `Dm9 -> G7alt` cadence), and Out Tag.
- **Genuine Breathing Room & Interactive Call-and-Response:**
  - Carved deliberate 1.5- to 3.0-beat rests between Trombone phrases across every chorus and Bridge B so the horn sighs and breathes like a live player.
  - Replaced Head A3's parallel-thirds Guitar doubling and Out Head A4's mechanical 7-bar `1.5–1–1.5` Guitar loop with sparse, conversational call-and-response phrases that answer inside Trombone's rests.
  - Broke up the wall-of-eighth-notes in Guitar Solo A/B and Trombone Solo into singing 2-bar phrases separated by 1.0–1.5 beat breaths, while developing Satie's `D–F–Eb–D–A–G–A` cell thematically in the Trombone Solo.
  - Rewrote Out Tag so bars 1–2 push syncopated across the barline and bars 3–4 answer as a softer, delayed sighing echo before the tender, spacious Coda.
- **Backup:** Archived Iteration 2 artifacts (`project.json`, `amber_gymnopedie.mid`, `gate-report.json`, `compose_iter2.py`) to `iter2/`.

### Before (Iteration 2) vs After (Iteration 3) `scripts/artist-gate.mjs` Metrics
| Metric | Iteration 2 | Iteration 3 | Target |
|---|---|---|---|
| **Gate Result & Score** | PASS · **100 / 100** | PASS · **100 / 100** | PASS (0 hard fails) |
| **Hard Fails / Warnings** | 0 / 0 | **0 / 0** | 0 / 0 |
| **Total Notes / Form / Duration** | 2107 notes · 84 bars · 123.3 s | **2068 notes · 84 bars · 123.3 s** | >= 90 s |
| **Intro / Lead Entry** | 0.0 s / 3.1 s | **0.0 s / 2.5 s** | <= 8 s |
| **% Note-Time >= C5** | 0% (median 55, max 69) | **0% (median 55, max 69)** | <= 12% |
| **Spectral Centroid** | 853 Hz | **848 Hz** | <= 1650 Hz |
| **Low-Band Share** | 0.825 (sub 0.033) | **0.826 (sub 0.032)** | >= 0.40 |
| **Loudness / True Peak** | -16.0 LUFS / -2.1 dB | **-16.0 LUFS / -2.6 dB** | -17 to -15 LUFS / <= -1 dB |
| **Motif Recurrence (`motif3`)** | 0.34 | **0.33** | >= 0.30 |
| **Varied / Literal / Unrelated** | 0.52 / 0.16 / 0.32 | **0.52 / 0.16 / 0.32** | varied >= 0.20, literal <= 0.60 |
| **Lead Velocity SD / Range** | 9.2 / 46 | **13.4 / 62** | SD >= 6.0 |
| **Density Contrast / Track Range** | 0.84 / 2 | **0.81 / 2** | >= 0.50 or >= 2 |

### Focus Notes for Iteration 4 (Hand-Written Solos & Arc)
- **Elevate Guitar Solo A & B (16 bars) into a full narrative arc:** Build from a lyrical, spacious opening motif in Solo A (Jim Hall / Grant Green warmth) through bluesy enclosures, double-stop accents, and triplet/syncopated rhythmic interplay into a peak climax in Solo B bars 5–7 before handing off cleanly to the Trombone Solo.
- **Deepen the 8-bar Trombone Solo (pianoless quartet):** Push the storytelling arc from cool, smoky mid-register commentary over Guitar's 2-note shells up to an expressive A4/G4 peak in bar 5–6, quoting Satie's motif with chromatic bebop enclosures before dropping dramatically into the 2-track Bass & Drums Pocket.
- **Macro emotional & dynamic arc:** Sculpt section-level energy, drum ride/comping intensity, and bass register motion so the piece clearly builds from the intimate A1 pendulum → swelling Bridge B → peak Guitar/Trombone solos → stark 2-track Pocket → triumphant Out Head A4 → tender Coda.


---

## Iteration 4 — Hand-Written Solos & Arc (Thursday, 2026-12-24)

### Honest Critique of Iteration 3's Solos
1. **Guitar Solo B mostly repeated Guitar Solo A.** Bars 5–8 of Solo B (bars 47–50) copied Solo A bars 5–8 (bars 39–42) almost note for note: the same descending run `G4–F4–Eb4–D4–C4–Bb3`, the same `G3 → F#3–Bb3–(Db/D)4–F4` figure, and the same `Eb4–C4–D4–F4–G/A4` line. So the solo's second half had no development, and the planned "peak in Solo B bars 5–7" never happened as new material.
2. **Solo B opened high and busy.** It started on an arpeggio-like `C4–Db4–F4–Ab4` climb with no space, so the 16-bar guitar solo had no clear arc from space to peak.
3. **Guitar Solo A was pleasant but rhythmically uniform.** Mostly swung eighths and quarters, with no triplet turns and no double-stops; its high point (G4) came in bar 5 and then it tapered, which is fine for an opening but left the peak to a repeated passage.
4. **Trombone Solo restated the head instead of soloing.** Bars 1–2 and 5–6 both restated Satie's `D–F–Eb–D–A–G–A` almost literally. The top note was G4 in bar 3, and the ending rose to D4, so there was no climax and no dramatic drop into the 2-track Bass & Drums Pocket.
5. **Trombone behind Guitar Solo B shadowed the guitar.** It held a guide-tone pad (`Bb3–A3–Ab3–G3–F#3–F3–Eb3`) in every bar, moving in the same direction as the guitar's phrases. It was quiet, but it was a continuous parallel pad rather than a conversational answer.

### Specific Musical Changes (`compose_iter4.py`, built on `compose_iter3.py`; Iteration 3 artifacts archived to `iter3/`)
**Guitar Solo A (bars 35–42): space + motif, then development starts**
- Bar 35: one beat of rest, then Satie's arch `D4–F4–Eb4` sung slowly in long values, with a warm double-stop (A3 under the held D4) on the downbeat of bar 36.
- Bar 36: D4 held across the barline into the `Dm9 | G7alt` ii–V, then Satie's `A3–G3–A3` sigh as a **triplet turn**, resolving to C4.
- Bar 37: rest, then a bluesy enclosure of C (`D4–B3–C4`) with a syncopated Eb4 anticipation.
- Bar 38: D4 (3rd of Bbmaj9) held for two beats, a rest, then a chromatic walk-up pickup `F3–F#3` into the second half.
- Bar 39: the motif **in sequence a 4th up**, `G4–Bb4–A4–G4`, with a triplet turn `A4–G4–F4` at the top.
- Bar 40: enclosure of Db (`Eb4–C4–Db4`) over `Ebm9 | Ab13`, then a swung reply `Gb3–Bb3`.
- Bar 41: `F4–Ab4` upper-structure colour over Dm9, then a syncopated F4 (3rd of Db9#11) pushed across the barline.
- Bar 42: F4 held, resolving to an Eb4/C4 double-stop, then a breath.
- **Trombone lays out completely** in Solo A. Rhodes comping is lighter there (`sparse=True`, vel 52) and the drums are softer (vel 51), so the guitar's opening has room.

**Guitar Solo B (bars 43–50, Bridge changes): development, peak, resolution** (fully rewritten, no copied bars)
- Bar 43: the motif in the Bridge's Lydian light, `Db4–F4–Eb4–Db4`, with a pickup.
- Bar 44: enclosure of F# (`G4–F4–F#4`) over `B13#11`, A4 upper neighbour, chromatic slide `G4–F#4`.
- Bar 45: triplet descent `Ab4–G4–F4`, Eb4 held, 1.5-beat breath.
- Bar 46: bluesy enclosure of D (`Eb4–Db4–D4`), F4 held, swung run `G4–A4` leading into the peak.
- **Bar 47 (peak):** accented **Bb4** (highest pitch in the song, MIDI 70, still below C5) with a G4 double-stop, then A4 held and blooming, triplet turn down `G4–F4–Eb4`.
- Bar 48: D4 held (maj7 colour over Ebm(maj9)), chromatic enclosure of C (`Db4–B3–C4`).
- Bar 49: F4 held across `Dm9 → Db9#11` (b3 → 3rd) with a C4 double-stop, then a swung stepwise descent `Eb4–Db4–C4–Bb3–A3`.
- Bar 50: `B3–C4–Bb3` cadence resolving to Bb (root of the coming Ebmaj9), then a 1.5-beat breath for the handoff to the Trombone Solo.
- **Trombone behind Solo B:** the continuous pad is gone. It now plays only two quiet (vel ~50–57) replies **inside the guitar's rests**: `C4–Bb3` in the bar 45 breath, and a pickup `G3` leading to `Ab3–G3–F3` in bar 50 as the guitar cadences. It is silent through the peak (bars 46–48).

**Trombone Solo (bars 51–58, pianoless quartet): space + motif, development, peak, resolution**
- Bar 51: 1.5 beats of space, breathy pickup C4, then `D4–F4` in long values.
- Bar 52: Eb4 held across the barline, D4, then Satie's `A3–G3–A3` sigh, held.
- Bar 53: rest, chromatic enclosure of F (`Gb4–E4–F4`), then Ab4 (the #11 upper structure of Db9#11).
- Bar 54: G4 held over `Cm9 → F13b9` (9th to 9th), resolving `Eb4–D4`, breath.
- **Bar 55 (peak):** climbed run `D4–F4–G4` to an accented **A4** (the #11 Lydian colour of Ebmaj7#11), held and blooming for two beats.
- Bar 56: Satie's `A4–G4–A4` as a triplet turn from the peak, falling to F4, then enclosure of Eb (`F4–D4–Eb4`).
- Bar 57: D4 anticipated across the barline, `C4–B3` (B3 is the 3rd of B7alt), chromatic approach Bb3.
- Bar 58: A3 held, **drop to F3**, then 1.5 beats of rest: a dramatic fall into the 2-track Bass & Drums Pocket.
- Guitar keeps its sparse 2-note guide-tone shells (vel 60). Rhodes stays out, as before.

**Preserved:** all Iteration 2 harmony, voicings, tritone subs, bass lines, and the 84-bar form. Every head, tag, and coda melody is unchanged: outside bars 35–58 the Trombone and Guitar pitches and durations match Iteration 3 exactly, and the EP, bass, and drums match apart from small timing and velocity jitter from the seeded RNG. `project.meta.sections` is unchanged (12 sections). `revision`/`iteration` = 4. The macro dynamic shape now runs: intimate A1, swelling Bridge, spacious Guitar Solo A, peak in Guitar Solo B and the Trombone Solo, stark Pocket, Out Head A4, tender Coda.

### `scripts/artist-gate.mjs --artist juniperblue --dir …` Results
| Metric | Iteration 3 | **Iteration 4** | Target |
|---|---|---|---|
| **Gate Result & Score** | PASS · 100 / 100 | **PASS · 100 / 100** | PASS (0 hard fails) |
| **Hard Fails / Warnings** | 0 / 0 | **0 / 0** | 0 / 0 |
| **Total Notes / Form / Duration** | 2068 notes · 84 bars · 123.3 s | **2054 notes · 84 bars · 123.3 s** | >= 90 s |
| **Empty Tracks** | 0 | **0** | 0 |
| **Lead Entry** | 2.5 s | **2.5 s** | <= 8 s |
| **% Note-Time >= C5** | 0% (median 55, max 69) | **0% (median 55, max 70 = Bb4)** | <= 12% |
| **Spectral Centroid** | 848 Hz | **848 Hz** | <= 1650 Hz |
| **Low-Band Share** | 0.826 | **0.826 (sub 0.033)** | >= 0.40 |
| **Loudness / True Peak** | -16.0 LUFS / -2.6 dBTP | **-16.0 LUFS / -1.8 dBTP** | -17 to -15 LUFS / <= -1 dBTP |
| **Motif Recurrence (`motif3`)** | 0.33 | **0.31** | >= 0.30 |
| **Varied / Literal / Unrelated** | 0.52 / 0.16 / 0.32 | **0.48 / 0.14 / 0.38** | varied >= 0.20, literal <= 0.60 |
| **Lead Velocity SD / Range** | 13.4 / 62 | **14.0 / 62** | SD >= 6.0 |
| **Density Contrast / Track Range** | 0.81 / 2 | **0.80 / 2** | >= 0.50 or >= 2 |

Render: gbk official engine, `node --import tsx/esm scripts/artist-render.ts --artist juniperblue <dir>` (mastered by the engine to -16 LUFS, `limitedBy: loudness`). No fluidsynth or custom mastering.

### Notes for Iteration 5 (Arrangement, Dynamics & Sound)
- `motif3Recurrence` fell from 0.33 to 0.31 because the Trombone Solo no longer restates the head twice and the Trombone pad in Solo B is gone. It still passes, but with little margin. Iteration 5 should watch it, and if it slips, restore motif presence in the heads or countermelodies rather than in the solos.
- Shape the rhythm section's dynamics around the solo arc: lighter ride and comping in Guitar Solo A, more drive into the Guitar Solo B and Trombone peaks, and a clear drop into the Pocket. Keep the centroid <= 1650 Hz and the bass warm.

---

## Iteration 5 — Final Polish, Stem/Section Balance, Gate & Publish (Friday, 2026-12-25)

*Transition note: Per Yisheng's Dec 24, 2026 standing cadence update (3 daily iterations per song, push daily to GitHub, publish final song to compose.grepawk.com on Day 3), Amber Gymnopédie (already at Iteration 4 with gate 100/100) advances straight to its final polish, gate verification, GitHub push, and compose.grepawk.com release.*

### Specific Polish Changes (`compose_iter5.py`, built on `compose_iter4.py`; Iteration 4 archived to `iter4/`)
- **Mix Balance & Warm Tone:** Nudged Trombone lead volume `80 -> 83` so the horn sits cleanly in front, warmed Upright Bass `90 -> 92` for a deeper pocket, and eased Rhodes `64 -> 63` and Jazz Kit `96 -> 94` to keep cymbals dark (spectral centroid dropped further from 848 Hz to **821 Hz**, well below the 1650 Hz ceiling).
- **Macro Dynamic Arc & Rhythm Section Shaping (verified via `ffmpeg ebur128` per section):**
  - **Guitar Solo A (bars 35–42):** Pulled back Rhodes (`vel 48`, sparse), Bass (`86`), and Drums (`47`, sparse) so the solo opens with breathing room (`-15.8 -> -16.5 LUFS`).
  - **Guitar Solo B (bars 43–50) & Trombone Solo (bars 51–58):** Lifted rhythm section drive (`Rhodes 60, Bass 94, Drums 56`) and Trombone solo authority (`vel 93`) so the solo climax lands at **-14.6 / -14.8 LUFS**.
  - **Bass & Drums Pocket (bars 59–66):** Sharpened the stark 2-track drop (**-18.3 LUFS**, a 3.5 dB drop from the Trombone Solo).
  - **Out Head A4 (bars 67–74):** Boosted full-quintet return (`Trombone 94, Guitar 72, Rhodes 64, Bass 95, Drums 56`) so the final chorus lands with authority (**-15.2 LUFS**, up from -15.6) before relaxing through Out Tag (**-16.1 LUFS**) into an extra-tender Coda (**-19.7 LUFS**).

### Per-Section Loudness Arc (`ffmpeg ebur128`)
| Section | Bars | Iter 4 (LUFS) | **Iter 5 Final (LUFS)** | True Peak (dBFS) |
|---|---|---:|---:|---:|
| Intro | 1–2 | -19.6 | **-19.6** | -6.9 |
| Head A1 | 3–10 | -17.2 | **-17.2** | -4.0 |
| Head A2 | 11–18 | -15.8 | **-15.8** | -4.1 |
| Bridge B | 19–26 | -14.8 | **-14.9** | -3.4 |
| Head A3 | 27–34 | -15.7 | **-15.8** | -3.6 |
| Guitar Solo A | 35–42 | -15.8 | **-16.5** | -3.9 |
| Guitar Solo B | 43–50 | -14.8 | **-14.6** | -2.6 |
| Trombone Solo | 51–58 | -15.2 | **-14.8** | -2.4 |
| Bass & Drums Pocket | 59–66 | -18.0 | **-18.3** | -6.0 |
| Out Head A4 | 67–74 | -15.6 | **-15.2** | -3.4 |
| Out Tag | 75–78 | -16.1 | **-16.1** | -3.8 |
| Coda | 79–84 | -19.2 | **-19.7** | -6.8 |

### Final `scripts/artist-gate.mjs --artist juniperblue` Results
| Metric | Iteration 4 | **Iteration 5 (Final)** | Target |
|---|---|---|---|
| **Gate Result & Score** | PASS · 100 / 100 | **PASS · 100 / 100** | PASS (0 hard fails) |
| **Hard Fails / Warnings** | 0 / 0 | **0 / 0** | 0 / 0 |
| **Total Notes / Form / Duration** | 2054 notes · 84 bars · 123.3 s | **2018 notes · 84 bars · 123.3 s** | >= 90 s |
| **% Note-Time >= C5** | 0% (max 70 = Bb4) | **0% (median 55, max 70 = Bb4)** | <= 12% |
| **Spectral Centroid** | 848 Hz | **821 Hz** | <= 1650 Hz |
| **Low-Band Share** | 0.826 (sub 0.033) | **0.826 (sub 0.028)** | >= 0.40 |
| **Loudness / True Peak** | -16.0 LUFS / -1.8 dBTP | **-16.0 LUFS / -2.4 dBTP** | -17 to -15 LUFS / <= -1 dBTP |
| **Motif Recurrence / Varied / Literal / Unrelated** | 0.31 / 0.48 / 0.14 / 0.38 | **0.31 / 0.48 / 0.17 / 0.34** | >= 0.30 / >= 0.20 / <= 0.60 / <= 0.60 |
| **Lead Velocity SD / Range** | 14.0 / 62 | **14.4 / 62** | SD >= 6.0 |
| **Density Contrast / Velocity Contrast** | 0.80 / 12.5 | **0.82 / 15.0** | >= 0.50 |
