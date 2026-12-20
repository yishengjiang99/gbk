# Saltarello of the Lantern Quarry (2026-12-20)

Published: https://compose.grepawk.com/s/saltarello-of-the-lantern-quarry-hfi8u246

## Overview
Original cinematic orchestral saltarello for low orchestra in **E minor** (B section in G major; E major Picardy coda), **6/8**, quarter = 144 BPM (dotted quarter = 96), **84 bars** (~1:48). First saltarello in the `@maestroaria` catalogue.
- **Instrumentation (13 tracks, all low-register):** Bassoons (70), Clarinets (71), English Horn (69), French Horns (60), Trombones (57), Tuba (58), Timpani (47), Harp (46), Pizzicato Strings (45), Violas (41), Slow Strings (49), Cellos (42), Contrabasses (43). No solo piano, string quartet, piccolo, or high violins.
- **Feedback alignment:** Top-rated `@maestroaria` pieces lean rhythmic, dance-driven (~109 BPM, ~113 s), with low register and early hook/texture entry; bottom pieces lean slower and higher-pitched.

## 3-Draft Critique
All 3 drafts were rendered via `scripts/artist-render.ts` and scored by `scripts/artist-gate.mjs` + `scripts/artist-drafts.mjs pick`:

1. **Draft 1 (`d1`) — *Saltarello of the Lantern Quarry* (E minor, 6/8, q=144, 84 bars, 108.0s) — Gate: 100/100 PASS (PICKED)**
   - **Hook:** Leaping 2-bar saltarello motif (`E4 G4 F#4 E4 | B3 D4 E4`), strongest motif recurrence (0.77), lowest unrelated share (0.13), enters in 2.5s.
   - **Harmony & Voice Leading:** Clear E minor modal drive, pastoral G major B trio, warm E major Picardy resolution.
   - **Structure & Form:** 6 distinct sections (`densityContrast` 0.79, `activeTrackRange` 5), thinned English horn/viola B trio contrasting full 13-part tutti.
   - **Groove & Pacing:** Energetic 6/8 compound leap with 3+3 hemiola climax in A3; `velocitySd` 10.6.
   - **Style Fit & Low Warmth:** Authentic dark-warm orchestral dance (0% >= C5, 47.3% < C3, `lowBand` 0.514, `centroid` 928 Hz).
   - *Revision targets:* `literalShare` was 0.53 (still passing, but could be more varied) and dynamic arc could be wider.

2. **Draft 2 (`d2`) — *Krakowiak of the Amber Bridge* (Bb major, 2/4, q=112, 96 bars, 105.9s) — Gate: 100/100 PASS**
   - **Hook:** Syncopated Polish `8th-q-8th` hook (`Bb3 D4 F4 | Eb4 G4 F4`), strong `variedShare` (0.46) and low `literalShare` (0.39).
   - **Harmony & Form:** Bright Bb major with lyrical G minor B episode, highest `densityContrast` (0.86, `activeTrackRange` 6), 1-bar stretto in A3.
   - **Groove & Low Warmth:** Crisp marimba + pizzicato 2/4 bounce (`velocitySd` 12.5, `introSec` 4.3s), 0% >= C5, `lowBand` 0.431, `centroid` 888 Hz.

3. **Draft 3 (`d3`) — *Rigaudon of the Timber Foundry* (A Dorian, 4/4, q=124, 56 bars, 111.4s) — Gate: 100/100 PASS**
   - **Hook:** Bold rising-4th Dorian motif (`E4 A4 G4 F#4 E4 | D4 F#4 E4`), fastest intro (1.9s).
   - **Harmony & Form:** Rich A Dorian color, F major/D minor B contrast, 1-bar imitative canon in A3; `densityContrast` 0.78.
   - **Groove & Low Warmth:** Deepest low end (`lowBand` 0.522, 51.6% < C3, `centroid` 900 Hz), though slightly narrower `velocitySd` (9.3) and `variedShare` (0.29).

**Winner:** `d1` (*Saltarello of the Lantern Quarry*) was picked by `artist-drafts.mjs` (score 100, strongest thematic cohesion, crisp 2.5s entry, huge low-band warmth, and a fresh 6/8 saltarello form).

## Revision (`r1`)
Logged via `scripts/artist-drafts.mjs revise`:
- Replaced repeated hook statements in A (bar 13), A2 (bar 25), and A3 (bars 53–60 & 69–76) with newly composed displaced, inverted-arch, 1-bar imitative stretto, and embellished climax variations (`literalShare` **0.53 -> 0.35**, `variedShare` **0.35 -> 0.43**).
- Widened dynamic shaping across sections—hushed pastoral B trio, swelling retransition, fortissimo A3 hemiola, fading Picardy coda (`velocitySd` **10.6 -> 14.1**, `velocityRange` **56 -> 70**, `velocityContrast` **15.3 -> 23.2**).
- Added descending stepwise bass voice leading in B (`G -> F# -> E -> D -> C -> B -> A -> D7`), independent rising/falling viola countermelodies in A2, and clarinet/English horn call-and-response replies.

## Final Published Gate Metrics (MP3)
- **Score:** 100 / 100 PASS (0 hard fails, 0 warnings)
- **Duration:** 108.0 s (13 tracks, 2462 notes, 0 empty tracks)
- **Register:** 0% >= C5, 47.8% < C3, median pitch 48 (C3), max pitch 71 (B4)
- **Motif & Returns:** `motif3Recurrence` 0.57, `variedShare` 0.43, `literalShare` 0.35, `unrelatedShare` 0.23
- **Texture & Intro:** `densityContrast` 0.75, `activeTrackRange` 5, `velocityContrast` 23.2, `introSec` 2.5 s
- **Dynamics:** `velocitySd` 14.1, `velocityRange` 70
- **Audio:** `lufs` -16.3 LUFS, `truePeak` -2.4 dBTP, `lowBand` 0.505, `centroid` 873 Hz
