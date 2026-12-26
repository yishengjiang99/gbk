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
