# Rachenitsa at the Linden Threshold: Iteration 1 notes (Day 1 of 3, 2027-01-01)

## Feedback
- Top songs include Hoedown at the Harvest Barn (5★), The Clockwork Skeleton Waltz (4★), Csardas, Pavane and Farandole. The highest-rated ones are lively dances with an early full texture; several successful recent songs last around 100–115 seconds.
- Bottom songs (Siciliana, Meadowlight, Hymn, Vespers, Ember Crown and Lantern Adagio, the last two rated 2★) tend to be slower, with long intros or longer runtimes.
- rejected.json contains no rejected songs and no 1-star songs.
- This piece therefore uses a lively 7/8 dance, starts the hook and the main ensemble at 3.3 seconds, and lasts about 107 seconds. It keeps the requested low register and full bass even though some older top songs were higher.

## Three drafts
Each full draft passed the note pre-check and was rendered only with gbk's `artist-render.ts --artist maestroaria`. No additional mastering was applied. `artist-drafts.mjs pick` selected **d1**.

| Draft | Idea | BPM | Score | Hard fails / warnings | LUFS | Low band | Centroid | Recurrence / literal / varied / unrelated |
|---|---|---|---|---|---|---|---|---|
| **d1** | Rising horn and cello invitation; A-flat major B | 126 | **100** | none / none | −15.5 | 0.606 | 793 Hz | 0.66 / 0.13 / 0.74 / 0.13 |
| d2 | Descending clarinet and viola circle; B-flat major B | 118 | 100 | none / none | −15.5 | 0.664 | 863 Hz | 0.69 / 0.14 / 0.69 / 0.17 |
| d3 | Displaced trombone hook and cross-rhythms; B-flat major B | 134 | 100 | none / none | −15.5 | 0.587 | 823 Hz | 0.51 / 0.06 / 0.72 / 0.22 |

All three have 0% of note-time at or above C5.

## Critique

### d1 — The open door
- **Hook:** The rising fourth G3–C4 and the climb through F♯4 to G4 make the most immediately singable tune. The second bar descends to D, and the answer in bars 5–6 closes on C.
- **Harmony:** C–D establishes C Lydian immediately. B moves to A-flat major through F minor and E-flat 7; the development darkens into C Dorian and D Dorian. Some open phrases lean repeatedly on G and Gmaj7, which slightly reduces the Lydian character.
- **Structure:** Six clear sections, with an intimate B and a development that builds into the full return. The original coda was almost as loud as the climax.
- **Groove:** Contrabass and tuba on the 2+2+3 accents, with pizzicato offbeats, make the asymmetric meter easy to follow.
- **Style fit:** Warm low orchestral writing and a communal, hopeful mood suit Maestro Aria and New Year's Day.

### d2 — Neighbours' circle
- **Hook:** The descending G4–F♯4–E4–C4 line is gentle and attractive, but less distinctive as an opening invitation than d1's leap.
- **Harmony:** The smoothest consonance of the three; repeated A-minor and C harmonies make parts of A somewhat predictable.
- **Structure:** The longest contrast section (16 bars) gives the middle room, but shortens the final return to 12 bars.
- **Groove:** Harp and lilting bass soften the 7/8 pattern. It is the heaviest draft in the low band (0.664), which can obscure the inner voices.
- **Style fit:** A lovely indoor scene, slightly closer to the slower, gentler pieces that listeners skipped.

### d3 — Crossing the threshold
- **Hook:** The three-eighth opening against the 2+2+3 bass is rhythmically original, but its downward contour is less memorable melodically.
- **Harmony:** Direct and consonant, with a strong dominant preparation into the return. Two development transitions use the same F minor–G7 progression.
- **Structure:** The 14-bar development is the most dramatic, and its staggered English-horn imitations add movement.
- **Groove:** Fastest and most energetic; at 134 BPM the cross-rhythms can make the dance harder to count.
- **Style fit:** Effective cinematic brass writing, but closer to the previous galop's exuberance than to the welcoming renewal intended here.

## Selection and revision
All three drafts scored 100 with no hard fails or warnings, so the picker chose the earliest, d1. I agree musically: d1 has the clearest hook and best matches the intended mood.

Revision r1 (logged in drafts.json):
- Added English-horn answers beneath the clarinet at the start of B.
- Lightened the opening A accompaniment and removed some alternating tuba fifths in bars 3–6.
- Added a crescendo and timpani roll into A′, and brought the horns and clarinet countermelody forward in A′.
- Softened the coda, added a one-eighth breath before the final chord, and added a low harp roll to that chord.
- Result: score 100 → 100; lead velocity standard deviation 13.2 → 14.9; coda level −16.4 → −17.8 dBFS; A′ −16.1 → −15.9 dBFS; low band 0.606 → 0.604; centroid 793 → 797 Hz.

## Final gate
100/100, no hard fails, no warnings. −15.5 LUFS, −1.3 dBTP, low band 0.604, centroid 797 Hz. Rendered length 109.7 seconds including tail. No notes at or above C5; 38.6% of note-time below C3.

## Day 2 focus
- Bring out the clarinet lead in the low A-flat middle section, or give its second half to the violas.
- Vary the repeated G-based harmonies under open phrases and restore more Lydian D chords.
- Write a more independent clarinet countermelody for A′.

## Iteration 2 (Day 2 of 3, 2027-01-02)

Revision r2, logged in drafts.json against r1. Rendered only with gbk's artist-render.ts --artist maestroaria; no additional mastering.

- **Hook and early entry:** Rewrote the hook as a dip followed by a continuous rise to G4 and a descent: C4–G3–C4–E4–G4 | F♯4–D4–E4–D4. The clarinet foreshadows it in bar 2; the main hook and a nine-track ensemble enter at bar 3 (3.3 s). Every return is a different ornament, fill, shift or reharmonization, with no exact repeats.
- **Harmony and voice leading:** Replaced automatic harmonization with written modal progressions. Restored D and inversions of D beneath open phrases, removed most repeated G-based harmony, and used first-inversion bass motion such as C/E–D/F♯–D/A and G7/B–C. Inner voicings retain common tones, avoid close intervals in the low register and penalize parallel fifths and octaves. The coda now closes through a Lydian D–C cadence.
- **Countermelodies:** Wrote independent lines that enter after the lead's opening gesture: English horn in A, cellos and clarinet in B, bassoon, English horn and clarinet in the development, and a prominent clarinet line in A′. The last six melodic bars of the climax add a trombone inner line.
- **Orchestration and dynamics:** Clarinet leads the first half of B more prominently; violas lead from bar 25. The development passes from cellos to trombones and bassoons and then to horns. Bars 49–52 become an English-horn and cello duet. Dynamics build to the strongest point in bars 53–58 and recede through the coda.
- **Bass:** Slightly raised contrabass and tuba levels, lengthened their notes, and added stepwise contrabass connections between bars while preserving the 2+2+3 accents.
- **Result:** 100 → 100, no hard fails or warnings. Low band 0.604 → 0.632; note-time below C3 38.6% → 38.9%; notes at or above C5 remain 0%. Section velocity contrast 18.1 → 26.4; lead velocity standard deviation 14.9 → 16.6. Literal phrase share 0.13 → 0; varied share 0.74 → 0.58. Thematic recurrence decreased from 0.62 to 0.36, and unrelated share rose from 0.13 to 0.42; both remain within the gate's targets.
- **Final gate:** −15.5 LUFS, -1.2 dBTP, centroid 822 Hz. Rendered length 109.7 s including tail.

### Day 3 focus
Bring a few of the development and middle-section returns closer to the main hook's opening figure, and check the balance of the trombone inner line against the trombone chords in bars 53–58.
