# Capriccio of the Windmill Sails — Iteration 1 Notes (2026-12-26)

## Draft Critique (3-draft comparison)

All three drafts share the 5/4 (3+2) F-minor capriccio architecture, the 2-bar rising-and-falling windmill hook, the seven-part form (Intro – A – A2 – B – C – A3 – Coda), and strict low-register discipline (0% of note-time ≥ C5). Each draft took a distinct orchestral approach:

### Draft 1 (`d1`) — *Woodwind & Cello Gusts* (140 BPM, 56 bars, 123.0 s rendered)
- **Hook & Melody:** Cellos state the 2-bar hook cleanly at bar 3 doubled 8vb by bassoons, with horns taking A2 and English horn / clarinet leading the A-flat major B section. Strong motif cohesion (`motif3Recurrence = 0.59`, `variedShare = 0.44`).
- **Harmony & Structure:** Clear F minor → A♭ major → D♭ Lydian / C minor → F major arc, with good harmonic motion into C7 half-cadences.
- **Groove & Pulse:** Brisk 140 BPM 3+2 pulse feels nimble and wind-swept, though the sparse intro before full texture triggered a minor `intro` soft warning (full texture arriving slightly past the 8 s window).
- **Orchestration & Style Fit:** Classic Maestro Aria woodwind-and-low-string balance, crisp harp sweeps, and clean stretto entry in A3.
- **Gate:** **PASS**, score **96.9**, 0 hard fails, 1 warning (`intro`).

### Draft 2 (`d2`) — *Brass-Led Heroic Gale* (136 BPM, 56 bars, 126.5 s rendered) — **SELECTED WINNER**
- **Hook & Melody:** Horns announce the 2-bar hook from bar 3 with trombone doubling 8vb while cellos weave an energetic low counter-ostinato underneath; in B (A♭ major), cellos take over the lyrical legato lead with English horn answering. Highest thematic variation (`motif3Recurrence = 0.61`, `variedShare = 0.52`, `unrelatedShare = 0.19`).
- **Harmony & Structure:** Broadest harmonic gravitas — the trombones and slow strings cushion A and A2, and the dark trombone chorale in the C episode gives D♭ Lydian / C minor real cinematic tension before the 13-track tutti A3 and F-major resolution.
- **Groove & Pulse:** 136 BPM gives the asymmetric 5/4 (3+2) heave extra muscular weight and clarity; trombone chords in bars 1–2 establish full orchestral presence by **4.4 s**, clearing the `intro` check with zero warnings.
- **Orchestration & Style Fit:** Richest low-end foundation (`lowBandShare = 0.449`, `71.7%` below C3, centroid `780 Hz`) and strongest dynamic contour (`velocitySd = 17.5`, `densityContrast = 1.09`, `activeTrackRange = 7`).
- **Gate:** **PASS**, score **100 / 100**, 0 hard fails, 0 warnings.

### Draft 3 (`d3`) — *Chamber-to-Tutti Whirlwind* (144 BPM, 58 bars, 123.8 s rendered)
- **Hook & Melody:** Lean bassoon + cello unison opening and playful clarinet/viola scherzando in A2 give bright agility (`motif3Recurrence = 0.59`, `variedShare = 0.46`).
- **Harmony & Structure:** Extended 10-bar A3 tutti (bars 43–52) creates an exciting late climax, though the chamber-thin opening delayed full-texture arrival and triggered an `intro` warning.
- **Groove & Pulse:** Fastest tempo (144 BPM) makes the 3+2 sail-churn snappy and buoyant, though slightly lighter in brass weight than `d2`.
- **Orchestration & Style Fit:** Strongest chamber-to-tutti contrast, great woodwind chatter, slightly less heroic weight in the opening A statement.
- **Gate:** **PASS**, score **96.2**, 0 hard fails, 1 warning (`intro`).

## Why Draft 2 Was Selected
`d2` won outright on both musical authority and objective gate scoring (**100/100**, 0 hard fails, 0 warnings). Having horns lead A over a driving cello counter-ostinato gives the opening an unmistakable orchestral profile, while saving the lyrical cello choir for the A-flat major B section creates a much more rewarding timbral arc. Its 136 BPM pacing lets the 5/4 (3+2) accents breathe naturally, and its low-end balance (`lowBandShare = 0.449`, `centroidHz = 780 Hz`, `-15.8 LUFS`, `-1.4 dBTP`) hits every Maestro Aria tonal target cleanly.

## Winning Draft Gate Summary (Iteration 1)
- **Score:** 100 / 100 (`ok: true`, 0 hard fails, 0 warnings)
- **Length:** 126.5 s (56 bars @ 136 BPM in 5/4)
- **Register:** 0% ≥ C5, 71.7% < C3, median pitch 43, max pitch 68 (A♭4)
- **Motif / Return:** `motif3Recurrence = 0.61`, `variedShare = 0.52`, `literalShare = 0.30`, `unrelatedShare = 0.19`
- **Texture:** `densityContrast = 1.09`, `activeTrackRange = 7`, `velocityContrast = 29.7`
- **Dynamics:** `velocitySd = 17.5`, `velocityRange = 79`
- **Loudness / Peak / Spectrum:** `-15.8 LUFS`, `-1.4 dBTP`, `lowBandShare = 0.449`, `centroidHz = 780 Hz`

## Musical Revision Targets for Day 2 / Iteration 2
1. **Deepen Countermelody & Inner-Voice Independence:** In A2 (bars 15–24) and A3 (bars 43–50), replace repeating 2-bar viola counterlines with a continuous 4-bar arching countermelody that answers the horn/cello hook in contrary motion and weaves clarinet/English horn antiphonal replies into the 3+2 gaps.
2. **Enrich C Episode (D♭ Lydian / C minor, bars 35–42) Voice Leading:** Add chromatic passing lines in the bassoons and staggered pizzicato/viola cross-rhythms (2+3 against 3+2) so the stormy episode feels like genuine crosswinds before snapping back into the 3+2 tutti at bar 43.
3. **Humanize Articulation & Phrase Micro-Dynamics:** Add CC11 expression swells on sustained slow strings, trombones, and horns across 4-bar phrases, tighten staccato durations on pizzicato/bassoon off-beats, and add a brief dramatic breath (eighth-note luftpause) before the F-major Coda downbeat at bar 51 so the Picardy resolution lands with maximum joy.
