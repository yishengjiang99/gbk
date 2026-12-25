# Moment Musical in C Minor, "The Bookbinder's Bench" — Composition & Iteration Notes

- **Artist:** Clara Keys (`clarakeys`)
- **Week Start:** 2026-12-21
- **Key / Form:** C minor (Ab major B section), A – A1 – B – A2 – Coda
- **Active Draft Picked (Iteration 1):** `d3` (French Horn + Cello + Piano Trio, 6/8, 78 quarter-BPM, 36 bars, 95.3 s rendered)

---

## Iteration 1 (2026-12-21) — Three Full Drafts & Selection

### Draft 1 (`d1`): Solo Piano, 3/4, 96 BPM, 48 bars (100.7 s rendered)
- **Gate Result:** PASS — **score 94.6** | Hard fails: none | Warnings: `motif`, `texture`
- **Metrics:** 0% >= C5, 45.0% < C3, median pitch 48; LUFS -16.0, truePeak -2.6 dB; lowBand 0.255, centroid 737 Hz; densityContrast 0.37, activeTrackRange 0, velocitySd 21.8; motif3Recurrence 0.21, variedShare 0.29, literalShare 0.08, unrelatedShare 0.63.
- **Critique:**
  - *Hook & Motif Returns:* The rising-sixth sigh (`G3–Eb4–D4–C4 | Bb3–Ab3–G3`) establishes the C minor mood immediately in bar 1, and returns in Ab major and the low Coda. However, because the piano combines melody and accompaniment on one track, the phrase detector sees high `unrelatedShare` (0.63) and low `motif3Recurrence` (0.21).
  - *Harmony & Structure:* Clean classical C minor -> Ab major -> F minor -> Ddim7 -> G7 -> C minor arc with clear half/full cadences.
  - *Texture Contrast:* Solo piano shifts from `land` to `maz2` to `aria` to `chorale`, but with 1 track (`activeTrackRange: 0`) and `densityContrast: 0.37` (below the 0.40 classical target), the section contrast reads slightly too uniform.
  - *Phrasing & Dynamics:* Strongest dynamic spread (`velocitySd: 21.8`, range 85) with natural 3/4 rubato.
  - *Register & Bass Balance:* 0% >= C5 and 737 Hz centroid — very warm, though lowBand (0.255) sits right near the 0.25 floor.
  - *Clara Keys Style:* Authentic Schubertian solo piano miniature, but loses out to `d3` on texture contrast, low-end richness, and thematic clarity.

### Draft 2 (`d2`): Bassoon + Cello + Piano Trio, 2/4, 72 BPM, 52 bars (97.9 s rendered)
- **Gate Result:** FAIL — **score 91.3** | Hard fails: `lowBand` | Warnings: `motif`
- **Metrics:** 1.7% >= C5, 49.0% < C3, median pitch 48; LUFS -16.0, truePeak -2.3 dB; lowBand 0.184 (< 0.25 FAIL), centroid 813 Hz; densityContrast 0.82, activeTrackRange 2, velocitySd 9.2; motif3Recurrence 0.28, variedShare 0.77, literalShare 0.09, unrelatedShare 0.14.
- **Critique:**
  - *Hook & Motif Returns:* Strongest thematic cohesion of the three (`variedShare: 0.77`, `unrelatedShare: 0.14`, `motif3Recurrence: 0.28`, just 0.02 shy of 0.30). The 2/4 rhythm gives the hook a neat, bookbinder-stitching poise.
  - *Harmony & Structure:* Smooth Eb major B section with genuine Bassoon/Cello call-and-response in bars 21–22 (Bassoon rests while Cello answers with the motif).
  - *Texture Contrast:* Excellent (`densityContrast: 0.82`, `activeTrackRange: 2`), building from 2 voices in A to 3 in A1/B/A2 and thinning to 1 in the final Coda bars.
  - *Phrasing & Dynamics:* Expressive phrasing (`velocitySd: 9.2`, range 43), good rubato at cadences.
  - *Register & Bass Balance:* Despite 49% of note-time below C3, the Bassoon's nasal mid-range timbre in the GM soundfont pulls spectral energy upward (centroid 813 Hz) and pushes `lowBandShare` down to **0.184**, failing the 0.25 hard check.
  - *Clara Keys Style:* Charming chamber texture, but the woody bassoon patch lacks the deep, rounded low-band warmth that Clara Keys' listeners favor.

### Draft 3 (`d3` — PICKED): French Horn + Cello + Piano Trio, 6/8, 78 quarter-BPM, 36 bars (95.3 s rendered)
- **Gate Result:** PASS — **score 95.3** | Hard fails: none | Warnings: `motif`
- **Metrics:** 0.4% >= C5, 54.2% < C3, median pitch 46; LUFS -16.0, truePeak -1.7 dB; lowBand 0.341, centroid 752 Hz; densityContrast 0.91, activeTrackRange 2, velocitySd 9.0; motif3Recurrence 0.21, variedShare 0.80, literalShare 0.00, unrelatedShare 0.20.
- **Critique:**
  - *Hook & Motif Returns:* Immediate, memorable 6/8 lilt in bar 1 with 80% varied returns (`variedShare: 0.80`, `literalShare: 0.00`, `unrelatedShare: 0.20`). However, `motif3Recurrence` is **0.21** (below the 0.30 target) because several 3-note cells in A1, B, and A2 vary the intervals too freely instead of echoing the core 3-note head figure.
  - *Harmony & Structure:* Noble Brahmsian horn-trio architecture: C minor A/A1 -> Ab major B section (with Cello stepping into the lead during Horn rests in bars 19–20) -> Ddim7 -> G7 -> C minor A2 -> dark thinning Coda.
  - *Texture Contrast:* Best of all three (`densityContrast: 0.91`, `activeTrackRange: 2`), progressing naturally from Horn+Piano (A) -> full trio (A1/B/A2) -> Cello+Piano -> solo Piano close.
  - *Phrasing & Dynamics:* Warm 6/8 sway, but `leadVelocitySd` is 9.0 (passing 6.0, yet room to sculpt wider phrase arches — softer pp sigh in Coda and richer f climax in A2).
  - *Register & Bass Balance:* Exceptional low-end warmth: **0.4% >= C5**, **54.2% < C3**, **lowBandShare 0.341** (comfortably above 0.25), and **752 Hz** centroid — deeply resonant and completely free of piercing highs.
  - *Clara Keys Style:* Immediately evocative, chamber-intimate, Brahmsian horn trio with piano — distinct from Maestro Aria's orchestral scoring and fresh relative to recent Clara Keys pieces (Habanera, Ländler, Cavatina).

### Plan for Iteration 2
1. Raise `motif3Recurrence` from 0.21 to >= 0.35 (clearing the `motif` warning) by unifying the 3-note head cell across A, A1, B, A2, and the Coda while keeping `variedShare` high and `literalShare` low.
2. Enrich the Cello countermelody in A1 and A2 (currently simple dotted-quarter bass fifths) with genuine contrapuntal motion and thematic echoes.
3. Widen Horn dynamic phrasing (`velocitySd` 9.0 -> ~12+) and check every bar for strong-beat voice-leading polish.

---

## Iteration 2 (2026-12-22) — Motif Unification, Contrapuntal Cello & Dynamic Sculpting

- **Gate Result:** PASS — **score 100.0** (up from 99.04 raw / 95.3 adjusted) | Hard fails: none | Warnings: **none** (cleared `motif` warning)
- **Before -> After Metrics:**
  - `motif3Recurrence`: **0.21 -> 0.38** (clears 0.30 target; `variedShare`: 0.56, `literalShare`: 0.25, `unrelatedShare`: 0.19)
  - `leadVelocitySd`: **9.0 -> 13.8** | `velocityRange`: **37 -> 54**
  - `densityContrast`: **0.91 -> 0.98** | `velocityContrast`: **27.3 -> 36.8** | `activeTrackRange`: **2**
  - `lowBandShare`: **0.341 -> 0.314** (well above 0.25) | `centroidHz`: **752 -> 750 Hz** | `>= C5`: **0.4%** | `< C3`: **54.2%**
  - `LUFS`: **-16.0** | `truePeakDb`: **-1.6 dB** | `durationSec`: **95.3 s**
- **Musical Changes:**
  1. *Motif & Thematic Cohesion:* Unified the rising-sixth + stepwise descending sigh (`+8, -1, -2`) across A (Fm answer `C4–Ab4–G4–F4` and G7 b13 `G3–Eb4–D4–B3`), A1, B (Bb minor `F3–Db4–C4–Bb3`), A2, and the Coda while keeping varied returns dominant (`variedShare: 0.56`, `literalShare: 0.25`).
  2. *Cello Countermelody:* Replaced the static dotted-quarter bass fifths in A1 and A2 with singing, stepwise baritone/bass imitative lines (answering the Horn on beats 4–6 while retaining deep C2–G2 downbeat anchors) and preserved the 3 -> 2 -> 1 voice thinning in the Coda.
  3. *Phrasing & Voice Leading:* Widened section dynamic targets from intimate `mp` A `(54, 72)` to Brahmsian `f` A2 `(76, 96)` and hushed `pp` Coda `(56, 36)` (`dyn_depth: 18`), and eliminated all strong-beat non-chord tones (0 NCT warnings).
- **Critique & Plan for Iteration 3:**
  - *What improved:* The piece now reads as a cohesive chamber miniature with a clear thematic signature, genuine three-way dialogue between Horn, Cello, and Piano, and a zero-warning gate score of 100.
  - *Next focus (Iteration 3):* Refine rhythmic and harmonic variety in the Piano accompaniment across A1, B, and A2 (e.g., introduce subtle inner-voice suspensions and differentiate A2's accompaniment texture from A1 so the climax feels freshly orchestrated), and check whether `literalShare` (0.25) can be trimmed slightly lower (to ~0.10–0.15) via rhythmic/ornamental variation in A2 without losing the 0.35+ `motif3Recurrence`.

## Iteration 3 (2026-12-23) — Climax Accompaniment Differentiation, Harmonic Color & Varied Returns

- **Gate Result:** PASS — **score 100.0** | Hard fails: none | Warnings: **none**
- **Before -> After Metrics (iter-2 -> iter-3):**
  - `literalShare`: **0.25 -> 0.13** | `variedShare`: **0.56 -> 0.69** | `motif3Recurrence`: **0.38 -> 0.31** (clears 0.30 target) | `unrelatedShare`: **0.19 -> 0.19**
  - `densityContrast`: **0.98 -> 1.00** | `velocityContrast`: **36.8 -> 46.0** | `activeTrackRange`: **2**
  - `leadVelocitySd`: **13.8 -> 14.2** | `velocityRange`: **54 -> 56**
  - `lowBandShare`: **0.314 -> 0.301** (above 0.25) | `centroidHz`: **750 -> 764 Hz** | `>= C5`: **0.4%** | `< C3`: **53.8%**
  - `LUFS`: **-16.0** | `truePeakDb`: **-1.6 dB** (zero limiter engagement) | `durationSec`: **95.3 s**
- **Musical Changes:**
  1. *Fresh Climax Piano Texture (`sicil3`):* Added a dedicated `sicil3` 6/8 accompaniment pattern in `eng.py` for A2 (deep held low bass octave on beat 1, fifth octave on beat 2, and a flowing arpeggiated tenor wave across the bar) so every section now has its own distinct keyboard fabric (A `sicil`, A1 `sicil2`, B `ball`, A2 `sicil3`, Coda `past`, End `end`).
  2. *Harmonic Color & Lament Bass:* Enriched A1 with `Ab:M7`, `C:m/Eb`, and `F:m7`; replaced the repeated `Bb:m` in B bar 4 with `Db:M`; and rebuilt A2's bass line as a descending lament bass (`C:m -> G:m/Bb -> F:m/Ab -> G:7`) resolving into a Brahmsian cadential 6/4 (`C:m/G -> G:7`), with the Cello walking `C2 -> Bb2 -> Ab2 -> G2` in tandem.
  3. *Varied Thematic Returns:* Varied A2 bar 2 with a higher `D4` apex over `G:m/Bb` before sighing into `Bb3–Ab3–G3`, and rhythmically augmented the Coda's opening reminiscence (`G3:0.5 Eb4:1.5 D4:0.5 C4:0.5`), nearly halving `literalShare` (0.25 -> 0.13) and lifting `variedShare` to 0.69 while keeping zero strong-beat NCTs and a 100.0 gate score.
- **Critique & Plan for Iteration 4:**
  - *What improved:* The climax return (A2) now genuinely blooms in both harmony and keyboard texture instead of recycling A1's accompaniment, and the thematic returns feel much less repetitive (`variedShare: 0.69`, `velocityContrast: 46.0`).
  - *Next focus (Iteration 4):* Deepen the low end slightly (`lowBandShare` back toward ~0.33–0.35 via cello/piano low-register voicing), refine the B-section transition (bars 17–24) with more expressive rubato/tempo breathing and Horn–Cello handoff phrasing around the Cello solo in bars 19–20, and check if the Coda's final fade can breathe even more naturally.

## Iteration 4 (2026-12-24) — Deeper Low End, B-Section Rubato & Horn–Cello Handoff, Breathing Coda

- **Gate Result:** PASS — **score 100.0** | Hard fails: none | Warnings: **none**
- **Before -> After Metrics (iter-3 -> iter-4):**
  - `lowBandShare`: **0.301 -> 0.343** (target ~0.33–0.36; floor 0.25) | `centroidHz`: **764 -> 756 Hz** (warm, inside ~700–760) | `>= C5`: **0.4% -> 0.4%** | `< C3`: **53.8% -> 54.9%** | median pitch **46 -> 46**
  - `motif3Recurrence`: **0.31 -> 0.31** | `literalShare`: **0.13 -> 0.13** | `variedShare`: **0.69 -> 0.69** | `unrelatedShare`: **0.19 -> 0.19** | strong-beat NCTs: **0**
  - `densityContrast`: **1.00 -> 1.09** | `velocityContrast`: **46.0 -> 54.4** | `activeTrackRange`: **2 -> 2**
  - `leadVelocitySd`: **14.2 -> 14.4** | `velocityRange`: **56 -> 56**
  - `LUFS`: **-16.0 -> -16.0** | `truePeakDb`: **-1.6 -> -1.7 dB** (limiter not engaged, zero clipping) | `durationSec`: **95.3 -> 97.3 s** (notes 93.1 s; still well under 2 min)
- **Critique of iter3:** The climax and varied returns were strong, but the low end had slipped to 0.301 (from 0.314 in iter-2). The opening A section had only a single bass note per beat and no cello. Tempos were metronomic apart from a fixed agogic lilt: B slowed only in its last two bars and then jumped from 68 back to 78 at the A2 return. The coda ritardando came in two late steps, and the final bar sped back up to 60. The final piano chord also had its C2 bass cut to a 30-tick stub, because the closing arpeggio re-struck the same pitch.
- **Musical Changes:**
  1. *Deeper, warmer low end:* Added a new `sicilL` 6/8 pattern in `eng.py` for A (bars 1–8). It holds the bass through the whole bar without adding octave restrikes, so the opening gains low-register sustain rather than brighter attacks. Made the Cello fuller (CC7 84 -> 96), since it sits mostly below C3. Slightly softened the piano bass in A/A1 (x0.94) to keep attacks warm. In B bars 19–20 the low piano bass is lifted slightly (x1.04) while the tenor accompaniment steps back (x0.90) under the cello solo. Result: `lowBandShare` 0.343 with `centroidHz` 756.
  2. *B-section rubato and Horn–Cello handoff (bars 17–24):* Wrote a per-beat tempo curve. Bar 17 settles into Ab (75.5/74.6). Bar 18 relaxes as it hands over to the cello (74/72.2). The cello solo breathes in bars 19–20 (71.8/72.6, then 72.4/70.6). The Horn's return moves again in bars 21–22 (74.5–75.5). Bars 23–24 broaden toward the dominant (74 -> 70.2). Dynamics follow the same arc: the Horn diminuendos through bar 18 (77/81/82 -> 77/76/75) and the piano eases with it. The cello solo swells (v66–70 -> 73–83) and then sighs back down. The Horn re-enters dolce in bar 21 (x0.93) while the cello steps back to accompaniment (x0.92). The Horn relaxes on the dominant in bar 24.
  3. *Smooth A2 re-entry (bar 25):* Bar 25 now starts at 74 and reaches 76.8 on beat 2 before returning to 78 in bar 26, replacing the abrupt 68 -> 78 jump. The Horn's first A2 bar is slightly gentler (x0.95) so the return blooms rather than lands abruptly.
  4. *Coda fade and ritardando (bars 31–36):* Replaced the late two-step ritardando with a gradual one: 70 -> 68.5 -> 66 -> 62 -> 57.5 -> 52.5, ending at 49.5. The final bar no longer jumps back up to 60. The piano fades progressively (x0.94 / x0.86 / x0.80 in bars 34–36), and the cello's last C2 is eased (x0.92). Added `end2`, a closing-chord pattern where the low C1–C2 octave rings for the full two bars instead of being cut by the rolled upper chord. The 3 -> 2 -> 1 voice thinning is kept: the cello leaves after bar 34 and the piano closes alone.
- **Engine compatibility:** `eng.py` only gained the new patterns `sicilL` and `end2`. Re-running `iter3.py` against the updated `eng.py` reproduces `iter3.mid` and its project byte-for-byte.
- **Plan for Iteration 5:**
  - `motif3Recurrence` sits at 0.31, only just above the 0.30 warning threshold. Strengthen the 3-note sighing head cell in one varied return (e.g., a lightly ornamented restatement in A1 or the Horn's B bars 21–22) to rebuild margin toward ~0.35 without raising `literalShare`.
  - Listen-check the louder cello against the Horn in A1 and A2 for balance, and make sure the cello's imitative answers stay supportive.
  - Consider subtle inner-voice suspensions or pedal points in the piano during B bars 19–20 and at the cadential 6/4 in A2, and keep the duration near 95–100 s.

## Published (2026-12-24)

- **Share URL:** https://compose.grepawk.com/s/moment-musical-in-c-minor-the-bookbinder-s-bench-uemus6p8 (published 2026-12-24 as @clarakeys; label classical)
- **Iterations:** 4 daily iterations (2026-12-21 to 2026-12-24), released early under the 3-day-per-song cadence.
- **Final gate:** PASS, score 100, no hard fails, no warnings (checked on the 192 kbps MP3 render: 97.3 s, -16.3 LUFS, true peak -1.9 dB, lowBandShare 0.343, centroid 732 Hz).
- **Published via:** `scripts/artist-publish.mjs` with the MP3 attached.
