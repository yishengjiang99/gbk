# Fandango of the Copper Courtyard (2026-12-19)

Cinematic orchestral fandango in D minor, 3/4, quarter = 138 BPM, 80 bars, 1:47. First fandango in the @maestroaria catalogue, clearly distinct from Dec 18's G minor 4/4 bourrée (*Bourrée of the Cedar Wharf*), Dec 17's F minor 12/8 nocturne (*Nocturne of the Moorland Wolves*), and Dec 16's A Dorian 7/4 legend (*Legend of the Cinder Fjord*).

Imagery: torchlit copper courtyard at dusk, driving Iberian triple-meter footwork, proud low brass and cellos, a warm F major trio in the middle, building to a hemiola tutti climax and resolving on a blazing D major (Picardy) chord.

**Feedback alignment:** Pulled `artists/maestroaria/feedback.json` first (0 rejected songs; 4 owner-rated). Top-scoring pieces (*Hoedown at the Harvest Barn* 5★, *The Clockwork Skeleton Waltz* 4★, *Csardas of the Amber Steppe*, *Pavane of the Ironwood Pilgrims*) share rhythmic drive, danceable momentum, and fast arrival of the hook/full texture, whereas bottom/2★ songs (*Lantern Adagio*, *Ember Crown*, *Hymn to the Iron Mountains*) lean slow or late-starting. Today's piece brings in the full low texture from bar 1 (intro 2.6 s) with a brisk 3/4 dance pulse.

All 3 drafts and the revision were rendered exclusively with gbk's engine and master chain (`scripts/artist-render.ts`, -16 LUFS); no fluidsynth and no extra mastering.

## Drafts & Critique
1. **d1 — Fandango of the Copper Courtyard** (D minor, 3/4, q=138, 80 bars, 107.3 s). **Gate: 100/100 PASS (0 warnings).**
   - *Hook:* Strongest and most distinctive of the three — `D4 E4 F4 | E4 D4 C#4 A3` has an immediate Iberian bite and returns in ornamented, filled, F-major sequenced, countermelodied, and hemiola-shifted forms (motif-3 recurrence 0.39, varied 0.62, literal 0.10, unrelated 0.28).
   - *Harmony & voice leading:* Rich minor/Andalusian colour (`Dm -> A7 -> Gm -> A7`, warm F major B section, Picardy D major coda), but the voice-leading checker found 7 parallels and 3 dropped low trombone notes to clean up in revision.
   - *Structure & groove:* Crisp Intro–A–A2–B–A3–Coda arc (density contrast 0.64, active-track range 4, intro 2.6 s) with a thrilling 3+3 hemiola climax in A3.
   - *Style fit & low warmth:* Ideal cinematic low-orchestra fit; 0% note-time ≥ C5 (max Bb4), low band 0.458, centroid 1018 Hz.

2. **d2 — Galop of the Brass Foundry** (B-flat major, 2/4, q=132, 112 bars, 104.8 s). **Gate: 100/100 PASS (0 warnings).**
   - *Hook:* Buoyant fanfare (`Bb3 D4 F4 G4 | F4 D4 C4`) with solid varied returns (recurrence 0.34, varied 0.62, literal 0.07, unrelated 0.31), though slightly squarer than d1's triple-meter contour.
   - *Harmony & voice leading:* Bright major-key energy with a G minor trio; 8 parallels in the skeleton and 1 dropped viola note.
   - *Structure & groove:* Strongest texture contrast of the two 100-scorers (density contrast 0.75, active-track range 5, intro 3.6 s), lively 2/4 oom-pah momentum.
   - *Style fit & low warmth:* Very strong runner-up; 0% ≥ C5, low band 0.411, centroid 1053 Hz (slightly brighter and thinner in the low band than d1).

3. **d3 — Chaconne of the Lantern Bridge** (E major, 5/4 [3+2], q=126, 44 bars, 107.8 s). **Gate: 95.3 PASS (warnings: `motif`, `intro`).**
   - *Hook:* Sweeping 3+2 arch (`E4 F#4 G#4 B4 G#4 | F#4 E4 D#4 B3`) with warm English horn colour in the C# minor B section, but long 10-beat 2-bar phrases caused the motif analyzer to flag low varied share (0.14) and high unrelated share (0.76).
   - *Harmony & voice leading:* Warm E major / C# minor contrast; 5 parallels and 3 dropped trombone notes.
   - *Structure & groove:* Greatest texture contrast (0.77, active-track range 5) and deepest low band (0.481, centroid 1007 Hz), but the sparse opening triggered an intro warning (fullTextureSec 23.8 s).

**Pick:** `artist-drafts.mjs pick` selected **d1** (100/100, 0 warnings, tied with d2 on score and winning both tie-break and musical critique for its sharper hook, faster intro, fuller low band, darker centroid, and Iberian 3/4 character).

## Revision (`r1`, logged in `drafts.json`)
- **Voice leading:** Eliminated all 7 parallel fifths/octaves (now **0 parallels**, inner voice-leading cost halved from 2642.0 to 1327.5) via stepwise first-inversion bass lines (`A7/C#`, `Gm/Bb`, `Bb/D`, `Gm/D`) and contrary melodic motion in bars 2, 32–33, 39, 46–47, and 66–67.
- **Playable brass range:** Clamped low trombone pads to playable range (≥ Bb1 / MIDI 34), eliminating all 3 dropped notes (0 drops).
- **Low-end warmth:** Added tuba downbeat support in A and B and raised contrabass/tuba/bassoon mix presence. Low band rose **0.458 -> 0.474**, note-time below C3 rose **28.8% -> 29.2%**, and spectral centroid darkened **1018 -> 1001 Hz** (957 Hz in the published mp3).

## Final Gate (published mp3)
- **Result:** PASS, **score 100**, 0 hard fails, 0 warnings
- **Length:** 107.3 s | **Intro:** 2.6 s
- **Register:** 0% at or above C5 (max Bb4 / 70), 29.2% below C3, median E3 (52)
- **Motif:** recurrence 0.35, literal 0.10, varied 0.59, unrelated 0.31
- **Texture:** density contrast 0.62, active-track range 4, velocity contrast 35.6
- **Dynamics:** lead velocity SD 15.3, range 58
- **Audio:** -16 LUFS, true peak -1.2 dBTP, low band 0.474, centroid 957 Hz

Published through `scripts/artist-publish.mjs` as `@maestroaria`. Labels: `classical`, `cinematic`.
**Share URL:** https://compose.grepawk.com/s/fandango-of-the-copper-courtyard-2pstbiwa
