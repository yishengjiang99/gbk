# Front Steps — Session Notes (Lofi Luna)

## Iteration 1 (2026-12-26) — 3-Draft Exploration & Selection

### Feedback check
- Pulled latest feedback via `node scripts/artist-feedback.mjs pull --artist lofiluna`.
- `rejected.json`: 0 rejected songs.
- `feedback.json`: top songs (Late Tea 82 BPM, Day Off 87 BPM, Radiator Glow 78 BPM) all open quickly (0–2.9 s intro); bottom songs (Lamp On 72 BPM, Last Train Home 74 BPM, Fire Escape Rain 72 BPM) were slower and/or had 13 s intros. Designed all 3 drafts at 80–84 BPM with a lead hook taste ~3 s in.

### Written critiques of all 3 drafts

#### Draft 1 — "Corner Booth" (F minor, 80 BPM, Clarinet + Rhodes + Fretless Bass + Nylon Counter)
- **Score:** PASS 99.5 (0 hard fails, 0 warnings)
- **Hook:** Minor-key clarinet motif (C4–F4–Ab4–G4–F4) is moody and clear (`motif3Recurrence 0.35`, `variedShare 0.21`), though the darker minor contour feels slightly reserved compared to d2/d3.
- **Harmony:** Rich Fm9–Bb13–Ebmaj9–C7b9 and Bbm9–Eb13–Abmaj9–Dbmaj9 changes work smoothly.
- **Structure:** 56 bars (171 s), 3.0 s intro, clean 2-bar A2 breakdown, `densityContrast 0.94`.
- **Groove:** 24-tick swing with soft rim kit and fretless bass pocket sits well, slightly sleepier at 80 BPM.
- **Low end & brightness:** Very warm (`lowBandShare 0.858`, `subShare 0.056`, `centroidHz 501 Hz`, 0% >= C5).
- **Style fit:** Classic late-night lo-fi, solid 99.5, slightly less sub weight than d2.

#### Draft 2 — "Front Steps" (Eb major, 84 BPM, Nylon Guitar + Rhodes + Upright Bass + Tenor Sax Counter) — **PICKED**
- **Score:** PASS 100 (0 hard fails, 0 warnings)
- **Hook:** Warm, singable fingerstyle guitar hook (Eb4–G4–Bb4–G4–F4) enters at 3.2 s and returns with ornamented, filled, and rhythmically shifted variations (`motif3Recurrence 0.32`, `variedShare 0.21`, `leadVelocitySd 10.6`).
- **Harmony:** Inviting Eb major jazz changes (Ebmaj9–Cm9–Fm9–Bb13, Gm7–C9–Fm9–Bb13sus4, and Abmaj9–Gm7–Fm9–Ebmaj9 in B) give a fresh, unhurried afternoon warmth distinct from recent Bb major (Coat Pocket) and G major (Late Tea).
- **Structure:** 56 bars (163.0 s), 2.9 s intro, strong section contrast (`densityContrast 0.94`, `velocityContrast 14.9`), crisp 2-bar A2 breakdown before Tenor Sax re-enters.
- **Groove:** 84 BPM with 20-tick swing, woody upright bass two-feel -> walking quarters in B, and soft boom-bap kick pocket feels effortlessly head-nodding.
- **Low end & brightness:** Deepest sub pocket of the three (`lowBandShare 0.814`, `subShare 0.106`, `centroidHz 442 Hz`, -16.0 LUFS, -1.2 dBTP, 0% >= C5).
- **Style fit:** Best overall chillhop feel and natural acoustic/electric blend (nylon guitar + Rhodes + upright bass + smoky tenor sax).

#### Draft 3 — "Window Seat" (D minor, 82 BPM, Tenor Sax + Jazz Guitar + Fingered Bass + EP2 Counter)
- **Score:** PASS 100 (0 hard fails, 0 warnings)
- **Hook:** Husky tenor sax motif (A3–D4–F4–E4–D4) has the highest `variedShare (0.29)` and strong expressive dynamics (`velocitySd 10.8`).
- **Harmony:** Dm9–G13–Bbmaj9–A7b9 Dorian/minor jazz progression is atmospheric and cohesive.
- **Structure:** 56 bars (166.9 s), 2.9 s intro, `densityContrast 0.93`.
- **Groove:** 26-tick swing with fingered bass and rim kit grooves nicely.
- **Low end & brightness:** Warm (`lowBandShare 0.854`, `subShare 0.059`, `centroidHz 521 Hz`, 0% >= C5).
- **Style fit:** Very strong runner-up; since our last release (Coat Pocket) already featured an Alto Sax lead, picking Nylon Guitar lead (d2) gives better catalog variety alongside d2's stronger sub-bass pocket.

### Plan for Iteration 2 (2026-12-27)
- Open up the Nylon Lead and Rhodes low-pass filters slightly (e.g., 1.95 -> 2.35 kHz on Nylon, 1.75 -> 2.0 kHz on Rhodes) so the fingerstyle attack and Rhodes bell warmth breathe a bit more (aiming for ~550–700 Hz centroid while keeping `lowBandShare` comfortably > 0.70 and `centroidHz` well under 1550 Hz).
- Deepen hook variations in A2 and B so `variedShare` rises from 0.21 toward ~0.30+ with natural nylon guitar micro-timing and subtle grace/slide phrasing.
- Refine B-section Rhodes voicings (guide-tone inner-voice motion on Bb13sus4 -> Bb13 and C9 -> Fm9) and add tasteful bass turnarounds at bars 12, 20, 36, and 52.
- Give the Tenor Sax countermelody more tailored chord-tone answers in B and A2 so it converses with the guitar rather than repeating two fixed cells.

## Iteration 2 (2026-12-27) — Revision r1 (Musical Depth, Variation & Groove Polish)

### Musical changes made
1. **Hook & melody variations (zero literal repeats):**
   - Replaced the duplicate `hookOrn` at bar 45 with a fresh varied return (`hookA2Lift` with a warm low `Bb3` pickup and `Ab4->G4` suspension) and replaced the duplicate `ans2` at bar 49 with a winding cadence (`ans2Final`).
   - Refined `hookOrn`, `hookFill`, `a2Shift`, `hookA2`, and `outroHook` so the signature `Eb4->G4->Bb4->G4->F4` rhythmic-melodic fingerprint recurs organically while every return has a distinct tail or ornament.
   - Connected `b2` as a melodic sequence a 3rd below `b1` for stronger thematic unity in the B section.
   - Result: `variedShare` rose **0.21 -> 0.57**, `literalShare` dropped **0.29 -> 0.00**, `motif3Recurrence` rose **0.32 -> 0.34**, and `unrelatedShare` dropped **0.50 -> 0.43**.
2. **Tenor Sax call-and-response (7 tailored answers):**
   - Replaced the two repeated 5-note cells (`c1`/`c2`) with 7 distinct, chord-tailored smoky low-register answers (D3–C4, MIDI 50–60) across bars 23, 27, 31, 35, 43, 47, and 51 (e.g., landing on the 13th G3 over `Bb13`, soft descending sigh into the A2 breakdown at bar 35, and tender fading echo into the Outro at bar 51).
3. **Harmony & Rhodes voice leading:**
   - Differentiated `Ebmaj9`, `Bb13`, and `Gm7` (which previously shared identical voicings) into true jazz guide-tone voicings: `Bb13` now uses `Ab2+D3+F3+G3`, `Gm7` uses `Bb2+D3+F3+A3` (Gm9 color), `F9` uses `A2+C3+Eb3+G3`.
   - Added `Bb13sus4 -> Bb13` inner-voice resolution on beat 3 (step 10) in A/A2 and subtle upper-voice pickups into the next chord in B.
4. **Upright Bass & Soft Boom Kit groove:**
   - Fixed the B-section walking bass to use each chord's true 3rd (major 3rd on `Abmaj9`/`Ebmaj9`/`Bb13`/`C9`/`F9`, minor 3rd on `Cm9`/`Fm9`/`Gm7`) instead of a generic +3 semitones, and added 4-note walking turnarounds at bars 12, 20, 36, and 52.
   - Added subtle lo-fi ghost rim notes on odd 16ths (vel 29–36), natural micro-timing humanization on drums/comp/bass/sax, and soft tom/rim transition fills at bars 12, 20, 36, and 38.
5. **Section texture & spectral warmth:**
   - Dropped Warm Pad in Intro (bars 1–4) and Outro (bars 53–56) so the track opens and closes with an intimate 3-track acoustic pocket before expanding to 5 tracks in A and 6 tracks in B/A2 (`densityContrast` **0.94 -> 1.07**).
   - Opened low-pass filters slightly (Nylon Lead 1.95 -> 2.40 kHz, Rhodes 1.75 -> 2.10 kHz, Tenor Sax 1.75 -> 2.05 kHz, Drums 1.60 -> 1.95 kHz, Bass 1.10 -> 1.15 kHz) for cleaner fingerstyle pluck and Rhodes warmth while keeping 0% of pitched notes >= C5.

### Before / After Gate Metrics (`d2` -> `r1`)
- **Gate:** PASS 100 -> **PASS 100** (0 hard fails, 0 warnings)
- **Hook & motif:** `motif3Recurrence` 0.32 -> **0.34**, `variedShare` 0.21 -> **0.57**, `literalShare` 0.29 -> **0.00**, `unrelatedShare` 0.50 -> **0.43**
- **Texture & dynamics:** `densityContrast` 0.94 -> **1.07**, `leadVelocitySd` 10.6 -> **11.1** (range 50 -> **54**)
- **Register & low end:** `>=C5` 0% -> **0%**, `<C3` 20.3% -> **21.9%**, `lowBandShare` 0.814 -> **0.835**, `subShare` 0.106 -> **0.095**, `centroidHz` 422 -> **441 Hz**
- **Loudness & peak:** `-16.3 LUFS`, `-1.5 dBTP`, duration **163.1 s**

### Plan for Iteration 3 (2026-12-28 — Final Polish & Publish)
- Final listening/metric check, minor mix or turnaround polish if needed, verify gate PASS, push final commit to `yishengjiang99/gbk`, and publish to `compose.grepawk.com` via `scripts/artist-publish.mjs`.

## Iteration 3 (2026-12-28) — Final Polish r2, Gate & Release

### Musical changes made (on top of r1; all Nylon Lead pitches unchanged)
1. **Lead micro-dynamics:** each 2-bar nylon phrase now has a gentle velocity arch (rising toward the phrase peak, settling at the tail), light metric accents (downbeats/beat 3 slightly stronger, off-16ths softer), relaxed phrase endings that ring ~18% longer, and subtle fingerstyle timing humanization (+/-3 ticks, kept inside the same bar). `leadVelocitySd` **11.1 -> 13.0**, velocity range **54 -> 62**.
2. **Groove pocket:** snare/rim backbeats laid back ~11 ticks, closed hats ~5 ticks behind, kick stays on the grid with the bass downbeat; hats breathe in soft 4-bar swells.
3. **Bass / chord balance:** upright bass downbeats anchored (+3) with beats 2–4 a touch lighter, bass notes more legato-connected for a warmer, fuller low end; Rhodes rolled chords bloom bottom-up (low voice leads, top voice swells) with 4-bar phrase dynamics.
4. **Section transitions:** Warm Pad swells in over bars 5–6, eases out before the A2 breakdown (bar 36), swells back over bars 39–40, and eases out across bars 51–52; drums thin out across bars 51–52 into the Outro. Section instrumentation is unchanged, so `densityContrast` stays **1.07**.
5. **Tenor Sax:** each of the 7 answers swells toward its middle and relaxes on its held tail note.
6. **Outro resolution:** Rhodes, bass, lead and drums ease down gradually across bars 53–56; the last nylon tonic note (Eb4) now rings on into bar 55 over the final Rhodes/bass, and the final upright root rings to the end.

### Before / After Gate Metrics (`r1` -> `r2`)
- **Gate:** PASS 100 -> **PASS 100** (0 hard fails, 0 warnings)
- **Hook & motif:** `motif3Recurrence` 0.34 -> **0.34**, `variedShare` 0.57 -> **0.57**, `literalShare` 0.00 -> **0.00**, `unrelatedShare` 0.43 -> **0.43**
- **Texture & dynamics:** `densityContrast` 1.07 -> **1.07**, `velocityContrast` 12.1 -> **15.6**, `leadVelocitySd` 11.1 -> **13.0**
- **Register & low end:** `>=C5` 0% -> **0%**, `<C3` 21.9% -> **22.4%**, `lowBandShare` 0.835 -> **0.829**, `subShare` 0.095 -> **0.100**, `centroidHz` 441 -> **438 Hz**
- **Loudness & peak:** -16.3 LUFS, -1.4 dBTP, duration 163.1 s
- Rendered and mastered only with `scripts/artist-render.ts --artist lofiluna`; MP3 encoded from that render (192 kbps) with no extra processing.

### Release
- Published via `scripts/artist-publish.mjs` as @lofiluna (label lofi; tags lofi, chill, study, chillhop), shared prompt from prompt.md.
