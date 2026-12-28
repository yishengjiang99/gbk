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


---

# Iteration 2 Notes (2026-12-27) — Revision `r1`

## Substantive Musical Revisions Made (from `d2` → `r1`)
1. **Zero Exact 2-Bar Repeats (`literalShare`: `0.30` → `0.00`):**
   - **Section A (bars 3–14):** Replaced the repeated `HOOK_ORN` at bar 13 with a new intensified `HOOK_ORN_DRIVE` (chromatic leading-tone E3→F3 pull into A2) and evolved the cello counter-ostinato so inner voices move smoothly with the harmony.
   - **Section A2 (bars 15–24):** Introduced `HOOK_A2_STRIDE` (broad dotted stride) at bar 15 and replaced repeating 2-bar viola counterlines with two continuous 4-bar arching countermelodies (`COUNTER_A2_ARCH1` bars 15–18, `COUNTER_A2_ARCH2` bars 19–22) moving in genuine contrary motion to the horns, plus a descending viola cadence into B.
   - **Section B (pastoral A♭ major, bars 25–34):** Replaced repeated `HOOK_AB_LYRIC`/`HOOK_AB_ORN` phrases with two new lyrical phrases — `HOOK_AB_BLOOM` (bars 29–30, warm cello crest answered by English horn) and `HOOK_AB_SIGH` (bars 31–32, tender descending cadence over cello pedal harmony) — turning B into a continuous 10-bar aria.
   - **Section C (crosswinds: D♭ Lydian / C minor, bars 35–42):** Differentiated all four 2-bar gusts (`HOOK_C_GUST`, new chromatic `HOOK_C_COUNTERGUST`, `HOOK_C_SURGE`, and new dominant-building `HOOK_C_SQUALL`).
   - **Coda (F major, bars 51–56):** Replaced the repeated second `HOOK_MAJOR` at bar 53 with a soaring `HOOK_MAJOR_TRIUMPH` cresting on F4 with contrapuntal clarinet replies.
2. **Antiphonal Woodwind Replies & Crosswind Cross-Rhythms:**
   - Wove clarinet and English horn antiphonal replies into the 3+2 gaps across A (bars 4, 6, 10, 12) and A2 (bar 18).
   - Added staggered 2+3 cross-rhythmic pizzicato and viola accents (beats 0, 2.0, 3.5) against the contrabass/tuba 3+2 foundation throughout Section C (bars 35–42), paired with sinuous chromatic passing lines in the bassoons (bars 35–36 and 41–42) that drive directly into the bar 43 tutti.
3. **Articulation, CC11 Phrase Swells & Pre-Coda Luftpause:**
   - Added 192 MIDI CC events including smooth CC11 expression ramps across 4-bar phrases on `slowStrings`, `trombones`, `horns`, `cellos`, and `englishHorn` (breathing down in B, swelling across C, peaking in A3/Coda).
   - Tightened staccato durations on pizzicato (0.24–0.32 beats) and off-beat cello articulations for crisp 5/4 rhythmic drive.
   - Added a dramatic eighth-note **luftpause** at beat 4.5 of bar 50 (`HOOK_A3_PRECODA`, releasing pads, bass, harp, and timpani roll cleanly) so the Picardy F-major Coda downbeat at bar 51 lands with maximum impact.
   - In A3 (bars 47–48), replaced the older counterline with `COUNTER_A3_APEX`, dipping to F3 as the lead peaks on F4 for wide contrary motion.

## Iteration 2 Gate Summary (`r1`)
- **Score:** **100 / 100** (`ok: true`, 0 hard fails, 0 warnings)
- **Length:** 126.5 s (56 bars @ 136 BPM in 5/4, 2,872 notes across 13 tracks, 0 empty tracks)
- **Register:** `0%` ≥ C5, `69.9%` < C3, median pitch 43, max pitch 68 (A♭4)
- **Motif / Return:** `motif3Recurrence = 0.38`, `variedShare = 0.52`, `literalShare = 0.00` (down from 0.30!), `unrelatedShare = 0.48`
- **Texture & Dynamics:** `densityContrast = 1.03`, `activeTrackRange = 7`, `velocityContrast = 33.7` (up from 29.7), `velocitySd = 18.2` (up from 17.5), `velocityRange = 83` (up from 79)
- **Loudness / Peak / Spectrum:** `-16.0 LUFS`, `-1.2 dBTP`, `lowBandShare = 0.467` (up from 0.449), `centroidHz = 821 Hz`
- **Intro:** Full texture by `4.4 s` (well under 8 s limit)

## Polish Targets for Day 3 / Iteration 3 (Final Release)
1. Critical audit of harmonic transitions (especially bar 34→35 into D♭ Lydian and bar 50→51 luftpause into F major) and final balance check across all 13 tracks.
2. Verify zero warnings on final MP3 render, publish to compose.grepawk.com via `scripts/artist-publish.mjs --artist maestroaria`, and sync final release to GitHub.


---

# Iteration 3 Notes (2026-12-28) — Final Polish (`r2`) & Release

- **Published URL:** https://compose.grepawk.com/s/capriccio-of-the-windmill-sails-anru4udz
- **Labels:** `classical`, `cinematic`
- **Tags:** `orchestral`, `5-4`, `f-minor`, `capriccio`, `cinematic`, `low-strings`, `horns`

## Critical Audit & Final Polish (`r1` → `r2`)
1. **Eliminated 20 Sub-C1 Contrabass Dropouts in Section C:** `addBassPulse(..., "walk")` had been subtracting an octave from `CHORDS[ch].fifth`, sending 20 walking bass notes down to MIDI 14–23 (D0–B0). Kept the Section C contrabass line solidly in resonant bowed double-bass range E1–F2 (MIDI 28–41). Result: `lowBandShare` rose from `0.467` → **`0.494`** and spectral centroid warmed to **`775 Hz`**.
2. **Resolved Section B → C Harmonic Transition (Bars 33–34):** Replaced the `+3` transposed `HOOK_CADENCE` (which introduced clashing B3/E4 over Fm and Eb4/B3 over C7) with a new idiomatic `HOOK_B_TRANSITION` in cellos (`Fm → C7`, answered by English horn) resolving smoothly by half-step into D♭ Lydian at bar 35.
3. **Enriched Final Picardy F-Major Cadence (Bars 55–56):** Added a 4–3 inner-voice suspension in bar 55 (`B♭3 → A3` in violas & clarinets, `G3 → A3` in English horn, `E3 → F3` in bassoons) and concert-hall CC11 swell-and-release across bars 55–56.
4. **Expression & Balance Calibration:** Lifted baseline CC11 expression (`114 → 120`) for fuller orchestral presence while preserving peak headroom.

## Final Release Gate Summary (Published MP3)
- **Score:** **100 / 100** (`ok: true`, 0 hard fails, 0 warnings)
- **Length:** 126.5 s (56 bars @ 136 BPM in 5/4, 2,882 notes across 13 tracks, 0 empty tracks)
- **Register:** `0%` ≥ C5, `69.4%` < C3, median pitch 43, max pitch 68 (A♭4)
- **Motif / Return:** `motif3Recurrence = 0.35`, `variedShare = 0.48`, `literalShare = 0.00`, `unrelatedShare = 0.52`
- **Texture & Dynamics:** `densityContrast = 1.02`, `activeTrackRange = 7`, `velocityContrast = 33.6`, `velocitySd = 18.2`, `velocityRange = 83`
- **Audio:** `-16.3 LUFS`, `-1.4 dBTP`, `lowBandShare = 0.494`, `centroidHz = 775 Hz`, full texture by `4.4 s`
