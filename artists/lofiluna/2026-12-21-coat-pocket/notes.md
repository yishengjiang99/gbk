# Iteration 1 Notes — "Coat Pocket" (2026-12-21)

## Creative Direction & Feedback Check
- Checked `artists/lofiluna/feedback.json` (top songs: *Day Off* 87 BPM / intro 2.8 s, *Radiator Glow* 78 BPM / intro 0 s, *Last Train Home* 74 BPM; bottom songs: *Lamp On* 72 BPM, *Fire Escape Rain* 72 BPM, *Maple Street Sunday* 82 BPM; 0 rejected).
- Avoided 72 BPM and all keys/leads from the last 5 songs (*Late Tea* G major muted trumpet, *Rain Again* A minor viola, *Slow Sunday* Eb major tenor sax, *Warm Socks* C major nylon guitar, *Lamp On* B major English horn).
- Built 3 genuinely distinct drafts in fresh keys, tempos (78–86 BPM), and timbres, all with 0% note-time at or above C5, early hook entry (<= 3.5 s), and strong low-end balance.

## Critique of the 3 Drafts

### Draft 1 — "Warm Mug" (F major, 84 BPM, Clarinet + Rhodes + Upright Bass + Nylon Guitar)
- **Gate result:** PASS, score **100** (base 99.04, feedback term +1.0), **0 hard fails**, **1 warning** (`motif`: `motif3Recurrence` 0.24 < 0.30; `literalShare` 0.13, `variedShare` 0.31, `unrelatedShare` 0.56).
- **Audio:** 163.0 s, -16.0 LUFS, -1.4 dBTP, `lowBandShare` 0.881, `centroidHz` 755 Hz.
- **Critique:** Cozy morning feel with a smooth chalumeau clarinet lead and warm Rhodes comping. Groove and bass pocket sit nicely, and the nylon guitar countermelody fits the B/A2 texture shift well. However, its 3-note motif recurrence fell just shy of 0.30, leaving a motif warning.

### Draft 2 — "Side Street" (D minor, 78 BPM, French Horn + Vibraphone + Fretless Bass + Baritone Sax)
- **Gate result:** PASS, score **97.4** (base 99.04, feedback term -1.6), **0 hard fails**, **1 warning** (`motif`: `motif3Recurrence` 0.22 < 0.30; `literalShare` 0.13, `variedShare` 0.56, `unrelatedShare` 0.31).
- **Audio:** 175.3 s, -16.0 LUFS, -2.9 dBTP, `lowBandShare` 0.879, `centroidHz` 552 Hz.
- **Critique:** Strongest `variedShare` (0.56) and lowest `unrelatedShare` (0.31), with a moody twilight D-minor color from French Horn and vibraphone. However, the slower 78 BPM / darker 552 Hz centroid profile landed closer to bottom song *Lamp On* (feedback term -1.6), and its 3-note motif recurrence was lowest at 0.22.

### Draft 3 — "Coat Pocket" (Bb major, 86 BPM, Alto Sax + Warm EP2 + Fingered Bass + Clean Guitar) — **WINNER**
- **Gate result:** PASS, score **100** (base 100, feedback term +1.6), **0 hard fails**, **0 warnings**.
- **Audio (final MP3):** 159.3 s, -16.3 LUFS, -1.5 dBTP, `lowBandShare` 0.848, `centroidHz` 665 Hz.
- **Motif / Texture / Intro / Dynamics:** `motif3Recurrence` 0.31, `literalShare` 0.13, `variedShare` 0.31, `unrelatedShare` 0.56; `densityContrast` 1.04, `activeTrackRange` 2; `introSec` 2.8 s (lead at 3.1 s); `velocitySd` 9.6.
- **Why it won:** Only draft with a clean 100 base score and zero warnings, plus the highest positive feedback alignment (+1.6, closest to top songs' upbeat mellow pocket and farthest from *Lamp On*). The low-register Alto Sax hook (D4–F4–G4 falling back to D4) has an immediate, hummable chillhop bounce at 86 BPM, paired with warm EP2 stabs, a round fingered bass pocket, and clean guitar replies in B/A2.

## Priorities for Iterations 2–6
1. **Tighten hook cohesion (`unrelatedShare` & `variedShare`):** `unrelatedShare` is currently 0.56 (just under the 0.60 warning ceiling). Rework the cadential answers (bars 9, 17, 49) and B-section peak (bar 25) to quote the rising D4–F4–G4 hook interval more clearly, aiming for `variedShare >= 0.45` and `unrelatedShare <= 0.40`.
2. **Open up midrange warmth slightly:** `centroidHz` is 665 Hz (very dark, ceiling is 1550 Hz) and `lowBandShare` is 0.848 (floor 0.60). In Iteration 2, gently raise the Alto Sax and Warm EP2 filter cutoffs (e.g. ~2.4–2.7 kHz) so the sax breath and EP2 bell have a touch more cozy presence (~850–1050 Hz centroid) while keeping `lowBandShare >= 0.72`.
3. **Deepen countermelody & B-section contrast:** Give the Clean Guitar replies in B and A2 more varied rhythmic phrasing (no repeated 2-bar blocks) and add subtle drum fills at 8-bar section boundaries (bars 20, 36, 52).
4. **Polish dynamics and human feel:** Add slight micro-timing humanization on EP2 chord rolls and widen Alto Sax phrase crescendos/decrescendos (`velocitySd` ~11–13).


---

# Iteration 2 Notes — "Coat Pocket" (2026-12-22)

## Focus: Hook Cohesion, Varied Returns, Dynamics & Midrange Warmth (`r1`)
- **Melodic development & hook cohesion:** Reworked the cadential answers (`ansCad` bar 9, `ansCad2` bar 17, `ansCad3` bar 49), B-section peak (`bPeak` bar 25, transposed `C4–Eb4–F4` over Am7b5 -> D7b9), `a2Shift` (bar 39), and `outroHook` (bar 53) to echo the signature Coat Pocket rising `+3, +2` hook cell (`D4–F4–G4`) on steps `2 -> 4 -> 7` while resolving idiomatically over each chord.
- **Eliminated literal repeats:** Replaced the bar 13 repeat of `hookStmt` with `hookStmt2` (varied turnaround tail `Eb4–D4–C4`), bringing `literalShare` from `0.13` down to `0.00`.
- **Expressive Alto Sax dynamics:** Widened phrase velocity arcs (softer intro/outro entries and tails down to vel 42–58, warmer peaks up to 104 in `bPeak`), lifting lead `velocitySd` from `9.6` to `12.9` (`velocityRange` 46 -> 62).
- **Midrange tone opening:** Gently raised filter cutoffs on Warm EP2 (1950 -> 2800 Hz), Alto Sax Lead (2100 -> 3200 Hz), and Clean Guitar (2000 -> 2600 Hz), while leaving Fingered Bass (1200 Hz) and Voice Oohs (1350 Hz) warm and deep.

## Gate Comparison (Iter 1 `d3` -> Iter 2 `r1`)
- **Gate:** PASS, score **100** -> **100** (0 hard fails, 0 warnings)
- **Motif:** `motif3Recurrence` 0.31 -> **0.30** | `literalShare` 0.13 -> **0.00** | `variedShare` 0.31 -> **0.75** | `unrelatedShare` 0.56 -> **0.25**
- **Dynamics:** `velocitySd` 9.6 -> **12.9** | `velocityRange` 46 -> **62**
- **Audio:** `lufs` -16.3 -> **-16.0 LUFS** | `truePeakDb` -1.5 -> **-1.2 dBTP** | `lowBandShare` 0.848 -> **0.843** | `centroidHz` 665 -> **723 Hz** | `pct>=C5` **0%**

## Priorities for Iteration 3
1. **Countermelody & B/A2 texture depth:** Replace the two repeated Clean Guitar reply blocks (`reply1`/`reply2`) with 4–6 bespoke guitar phrases that converse with the Alto Sax's rests and highlight B-section harmonic color (`Am7b5 -> D7b9 -> Gm9 -> C13`).
2. **Drum pocket & section transitions:** Add subtle brush-kit fills/ghost-snare pickups at 8-bar section boundaries (bars 4, 20, 36, 52) and gentle hat velocity phrasing so transitions breathe naturally.
3. **Humanized EP2 & bass interplay:** Add subtle micro-timing roll variation on Warm EP2 voicings and occasional melodic bass turnarounds into B and A2.

# Iteration 3 Notes — "Coat Pocket" (2026-12-23)

## Focus: Bespoke Clean Guitar Countermelodies, Brush-Kit Fills & Groove Interplay (`r2`)
- **Bespoke Clean Guitar countermelodies (`buildCounter`):** Replaced the two repeated 2-bar blocks (`reply1`/`reply2`) with 8 bespoke, chord-accurate guitar phrases in the warm low-mid register (C3–D4, MIDI 48–62) that converse with the Alto Sax's rests:
  - `ctrB1` (bars 23–24, `Cm9 -> Bbmaj9`): rising-then-settling call-response (`G3–Bb3–C4 -> A3–F3–D3`).
  - `ctrB2` (bars 27–28, `Gm9 -> C13`): lush Dorian/dominant reply after `bPeak`, landing on `E3` over `C13`.
  - `ctrB3` (bars 31–32, `Dm7 -> G7b9`): altered jazz turnaround (`B3 -> Ab3 -> G3 -> F3`) into `Cm9`.
  - `ctrB4` (bars 35–36, `Bbmaj9 -> F13`): descending handover into the A2 drop.
  - `ctrA2Drop` (bars 37–38, `Bbmaj9 -> Gm9`): sparse, intimate fill during the 2-bar hats-only drop.
  - `ctrA2_1` (bars 43–44), `ctrA2_2` (bars 47–48), and `ctrA2End` (bars 51–52): three distinct A2 answers tapering smoothly into the Outro.
- **Brush-kit fills & hat phrasing:** Kept the Intro drum-free so the bar 5 entrance preserves `activeTrackRange = 2` and `densityContrast = 1.00`. Added a brush/tom turnaround into Section B (bar 20), a gentle pullback into the A2 hats-only drop (bar 36), a kick + ghost-snare pickup out of the A2 drop into bar 39 (bar 38), a tapering cadence into the Outro (bar 52), and a 2-bar breathing velocity curve with subtle 16th ghost hats.
- **Humanized Warm EP2 & melodic bass turnarounds:** Added per-bar organic roll-spread variation (`0.12–0.24` 16ths) and a subtle 4-bar dynamic lift on Warm EP2 comping plus a warm low-mid dyad cushion on B-section downbeats. Added melodic Fingered Bass turnarounds (all below C3) at bars 4 (`F2->Eb2->C2->Bb1`), 12 (`F2->Eb2->D2->C2`), 20 (`F2->G2->F2->E2->Eb2` chromatic approach into B), 36 (`F2->Eb2->D2->C2->Bb1`), and 52 (`F2->E2->D2->Db2->C2` into Outro).

## Gate Comparison (Iter 2 `r1` -> Iter 3 `r2`)
- **Gate:** PASS, score **100** -> **100** (0 hard fails, 0 warnings)
- **Notes:** 1559 -> **1630** | **Register:** `0% >= C5`, `21% < C3`
- **Motif:** `motif3Recurrence` **0.30** | `literalShare` **0.00** | `variedShare` **0.75** | `unrelatedShare` **0.25**
- **Texture:** `densityContrast` 1.03 -> **1.00** | `activeTrackRange` **2** | `velocityContrast` 13.8 -> **12.7**
- **Audio:** `lufs` **-16.3 LUFS** | `truePeakDb` **-1.5 dBTP** | `lowBandShare` 0.843 -> **0.839** | `subShare` 0.048 -> **0.049** | `centroidHz` 709 -> **722 Hz**

## Priorities for Iteration 4
1. **Harmonic color & inner-voice motion:** Enrich Warm EP2 and Voice Oohs voice leading across A -> B -> A2 (e.g., upper-extension color tones and smoother guide-tone connections on `Dm7 -> G7b9 -> Cm9 -> F13`, plus subtle pad voicing shifts between A and B so the harmonic bed evolves).
2. **Section-level dynamic arc:** Widen the contrast between Intro/A/B/A2/Outro slightly (lifting B-section energy and softening Outro tail) to push `velocityContrast` back toward 14+ while keeping the groove effortless.
3. **Subtle rhythmic micro-phrasing on Alto Sax:** Add gentle breath/timing nuance on phrase pickups and sustained note tails so the sax feels even more human against the brush pocket.
# Iteration 4 Notes — "Coat Pocket" (2026-12-24)

## Focus: Section-Aware Voice Leading, Dynamic Arc & Laid-Back Sax Micro-Phrasing (`r3`)
- **Warm EP2 & Voice Oohs harmonic color and inner-voice motion:**
  - Added section-aware voicings in `compose.ts` for `d3`, keeping all harmony in the warm low-mid register (<= D4, 0% >= C5): Section B opens into warmer 9th/13th voicings (`Ebmaj9`, `Am7b5 -> D7b9 -> Gm9 -> C13` with smooth guide-tone motion `G3->F#3->F3->E3`), and the second half of A2 (bars 45–52) lifts into warm inversions before tapering into the Outro.
  - Added beat-4 inner-voice resolutions on Warm EP2 comp hits (`F13sus4` resolving sus4 `Bb3` -> 3rd `A3`, and `G7b9` stepping `Ab3` -> `G3` into `Cm9`).
  - Evolved Voice Oohs pad voicings by section: soft 2-note fifth/seventh cushion in Intro, smooth 3rd/7th guide-tone pair in A, lush 3-note close pad with bar-3 swell in B, 2-bar dropout + warm 2-note return in A2, and a gentle tapering fade in Outro.
- **Section-level dynamic arc:** Widened dynamic contrast across sections (Intro -> A -> B -> A2 -> Outro), lifting Section B across EP2, Voice Oohs, Fingered Bass, Brush Kit, Alto Sax, and Clean Guitar while softening Intro and progressively tapering Outro. `velocityContrast` rose from `12.7` to `25.3` and lead `velocitySd` rose from `12.9` to `13.8` (`velocityRange` 62 -> 70).
- **Laid-back Alto Sax micro-phrasing:** Added `addSax` phrasing helper with subtle behind-the-beat pocket (+0.09 16th on phrase pickups, +0.13 16th on sustained peaks, +0.06 on bar-2 downbeats) and gentle breath space (90% duration on short passing notes before leaps/turnarounds) so the horn sits naturally in the brush-kit pocket.

## Gate Comparison (Iter 3 `r2` -> Iter 4 `r3`)
- **Gate:** PASS, score **100** -> **100** (0 hard fails, 0 warnings)
- **Notes:** 1630 -> **1646** | **Register:** `0% >= C5`, `16.1% < C3`, medianPitch 51 -> **53**
- **Motif:** `motif3Recurrence` **0.30** | `literalShare` **0.00** | `variedShare` **0.75** | `unrelatedShare` **0.25**
- **Texture:** `densityContrast` 1.00 -> **1.01** | `activeTrackRange` **2** | `velocityContrast` 12.7 -> **25.3**
- **Dynamics:** lead `velocitySd` 12.9 -> **13.8** | `velocityRange` 62 -> **70**
- **Audio:** `lufs` **-16.3 LUFS** | `truePeakDb` **-1.5 dBTP** | `lowBandShare` 0.839 -> **0.837** | `subShare` **0.049** | `centroidHz` 722 -> **739 Hz**

## Priorities for Iteration 5
1. **Outro & transition polish:** Add a soft, lingering final bar resolution (warm rolled `Bbmaj9` + subtle Clean Guitar closing tag + gentle bass/sax decay) so the ending feels unhurried and memorable.
2. **Bass & kick pocket glue:** Refine Section B walking bass lines with a few warm chromatic passing tones and slight velocity humanization on the 16th-note swing pocket, keeping low-end share strong (`lowBandShare >= 0.80`).
3. **Subtle stereo/reverb & mix check:** Audit track volumes, pan spacing (Warm EP2 / Clean Guitar / Alto Sax), and filter cutoffs so every voice sits clearly in the mix without adding harsh highs.
