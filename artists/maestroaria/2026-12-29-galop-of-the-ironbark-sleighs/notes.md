# Galop of the Ironbark Sleighs: Iteration 1 notes (Day 1 of 3, 2026-12-29)

## Feedback I worked from
- Top songs (Hoedown 5★, Clockwork Skeleton Waltz 4★, Farandole, Csardas) are fast dance forms with the hook or full texture in the first few seconds, at about 100–115 s.
- Bottom songs (Siciliana, Meadowlight, Hymn, Vespers, Ember Crown 2★, Lantern Adagio 2★) are slow, have intros of 24–80 s, and run past 2 minutes.
- No rejected songs. So: a fast major-key dance, hook by bar 3, about 100 s, and a low, warm orchestration.

## Three drafts
All three are rendered with `artist-render.ts --artist maestroaria` (gbk engine and master chain) and gated with `artist-gate.mjs`. Scores are from `artist-drafts.mjs pick` (`drafts.json`).

| Draft | Take | BPM / key / bars | Score | Hard fails | Warnings | LUFS | Centroid | Low band | Intro |
|---|---|---|---|---|---|---|---|---|---|
| **d1** | galop, horns + cellos hook, F-major sleigh song, F♯-minor fugato, stretto coda | 152 / A major / 64 (104.1 s render) | **100** | none | none | −15.5 | 1090 Hz | 0.401 | 3.2 s |
| d2 | lyrical rondo, clarinet + viola refrain, C♯-minor brass chorale, F-major bassoon episode | 138 / A major / 60 (107.3 s) | 97.2 | none | intro (41.7 s to full texture), dynamics (lead vel sd 5.8) | −15.5 | 869 Hz | 0.566 | 41.7 s |
| d3 | march-galop for low brass, A minor → A major, C-major viola song, D-minor development | 160 / A minor → major / 68 (105.0 s) | 100 | none | none | −15.5 | 1016 Hz | 0.433 | 3.0 s |

Motif and texture numbers (lead = composite top voice):
- d1: recurrence 0.56, literal 0.19, varied 0.65, unrelated 0.16; density contrast 1.25, active-track range 8; lead vel sd 10.
- d2: recurrence 0.76, literal 0.34, varied 0.45, unrelated 0.21; density contrast 1.00, range 7; lead vel sd 5.8.
- d3: recurrence 0.69, literal 0.12, varied 0.70, unrelated 0.18; density contrast 1.05, range 8; lead vel sd 7.6.
- Register: 0 % of note-time at or above C5 in all three (max pitch B4 / A4 / C♯5).

## Critique

**d1 (Galop, the winner)**
- *Hook:* the strongest of the three. A dotted arpeggio climbs to A4 and a B4 neighbour, then falls back to a half cadence on E. It is immediately singable and sits in horn and cello range, so it sounds heroic rather than shrill.
- *Harmony:* clear I–IV–V question and vi–V7–I answer. The returns are reharmonized over F♯m, D and B7, and the chromatic-mediant pivot through C7 into F major gives the B section real colour.
- *Structure:* six contrasting sections. The fugato climbs entry by entry (bassoons, then violas, then horns, then a stretto) to an E-pedal timpani roll, which sets up the tutti A′.
- *Groove:* the oom-pah galop (contrabass and tuba on 1 and 3 with octave pickups, pizz on 2 and 4) never sags. The B section relaxes to sustained basses and harp, a real breath before the build.
- *Orchestration and register:* everything is at or below B4, with a low band of 0.40. Brightness is 1090 Hz, the highest of the three but still under the 1200 ceiling, and that is the number to watch.
- *Style fit:* a cinematic concert galop, which suits Maestro Aria and the top-song profile.

**d2 (Rondo)**
- The warmest render (centroid 869 Hz, low band 0.57) and lovely in the brass chorale.
- But the refrain starts on a held note at 138 BPM, so it is the least urgent. The intro only gets the full texture at 41.7 s (intro warning), and the lead dynamics are flat (sd 5.8, dynamics warning).
- Literal share is the highest of the three (0.34). It is the most "pretty", but closer to the bottom-song profile.

**d3 (March-galop)**
- Also 100 with no warnings: excellent variation (literal 0.12) and a satisfying minor-to-major turn.
- The minor-mode hook is less memorable than d1's, though. Its leap to B4 over E feels like a gesture rather than a tune, and the D-minor development is more sequence than counterpoint.
- At 160 BPM the dotted-eighth march figure sometimes crowds the low brass.
- The C♯5 at the top of the coda is the only note above C5 across all drafts.

## Why d1
`artist-drafts.mjs pick` ties d1 and d3 at 100 with no hard fails and no warnings, and the tie goes to the earlier draft (d1). Musically I agree. d1 has the most memorable hook, the clearest form, and the strongest section contrast (density 1.25), and it matches the Hoedown/top-song profile most closely.

No hard fails, so no revision pass was needed today.

## Iteration 2 focus (Day 2)
1. **Brightness margin:** 1090 Hz against the 1200 ceiling is the tightest metric. Soften the horn velocities on B4 peaks and use darker pizz voicings, or lower the harp patch level. Don't move notes up or down.
2. **Borrow from d3:** use d3's minor-mode turn as a 4-bar shadow of the hook in A minor at the start of the fugato, and a trombone tune an octave down in the A′ climax.
3. **Borrow from d2:** use d2's brass-chorale warmth for the last 4 bars of B (horns pp under the cellos) to bridge more smoothly into the fugato.
4. **Countermelodies:** hand-shape the A′ clarinet line (it is algorithmic now) so it has its own little motif (a rising 4th) answering the hook.
5. **Coda:** add a one-bar luftpause before the final cadence and a real stretto (cellos one beat behind the horns).
6. Keep the length at about 100–105 s and the hook at 3.2 s. Re-run the pre-check, render and gate, and log it with `artist-drafts.mjs revise`.

## Iteration 2 (Day 2 of 3, 2026-12-30)

Revised the chosen d1 draft with `gen-iter2.mjs`. Feedback was pulled again: still no rejected songs; Hoedown, Clockwork Skeleton Waltz, Farandole and Csardas remain at the top, so the tempo, 64-bar form and 3.2 s hook entry stay unchanged.

- **Hook:** reshaped from three repeated dip-and-return figures into one dotted gallop that climbs to A4–B4 and descends to E4. Every later return changes melody, harmony or both; literal share is now 0.
- **Harmony and counterpoint:** added first-inversion bass lines, secondary dominants (C♯7, D7, F♯7) and borrowed minor iv. Long shared tones in the slow strings are tied. Replaced the algorithmic counters with written countermelodies, including a clarinet rising-4th motif in A′.
- **Orchestration:** cellos double the horns an octave lower; trombones join them in the climax. B is a cello/English horn dialogue ending in a soft brass chorale. C opens with four bars in A minor and builds through F♯ minor. The middle of A′ drops to six instruments before the climax.
- **Coda:** cellos imitate the horns one beat behind; bar 62 is a luftpause with only a timpani pickup into the final A-major chord.
- **Rendering:** pre-check, then `artist-render.ts --artist maestroaria`, with no additional mastering. Revision logged as `r2` in `drafts.json`.

| | Iteration 1 | Iteration 2 |
|---|---|---|
| Gate score | 100 | 100 |
| Hard fails / warnings | none / none | none / none |
| LUFS / true peak | −15.5 / −1.2 dBTP | −15.5 / −1.2 dBTP |
| Low band | 0.401 | 0.515 |
| Centroid | 1090 Hz | 864 Hz |
| Note-time below C3 | 22.7 % | 34.0 % |
| Note-time at or above C5 | 0 % | 0 % |
| Motif recurrence / literal / varied / unrelated | 0.56 / 0.19 / 0.65 / 0.16 | 0.31 / 0 / 0.55 / 0.45 |
| Velocity contrast between sections | 11.1 | 35.3 |
| Intro / duration | 3.2 s / 104.1 s | 3.2 s / 104.1 s |

Audio analysis by section: B sits around −22 dBFS RMS, the A′ interlude around −20, and the climax and coda around −15. The luftpause falls to −29 dBFS, including the decaying reverb and timpani pickup.

**Day 3 focus:** motif recurrence passes but is close to the 0.30 warning threshold (0.31). Consider bringing a few more of the A′ and coda phrases closer to the original hook while keeping each one varied. Not published; publishing is planned for Day 3.

## Iteration 3 (Day 3 of 3, 2026-12-31) — final polish and release

- **Published URL:** https://compose.grepawk.com/s/galop-of-the-ironbark-sleighs-t97a9z2b
- **Artist:** @maestroaria
- **Labels:** classical, cinematic
- **Tags:** galop, orchestral, winter, dance, low-strings, brass, a-major
- **Shared prompt:** `prompt.md`, condensed below the platform's 4,000-character limit.

Feedback was pulled again: no rejected songs, and Hoedown, Clockwork Skeleton Waltz, Farandole and Csardas remain the leading songs. The key, tempo, 64-bar form and early hook are unchanged.

Final audit and changes (`gen-iter3.mjs`, logged as `r3` in `drafts.json`):
- **Hook and returns:** kept the original two-bar statement. Brought several A′ and coda phrases back to the hook's contour while changing their harmony or cadences. Bars 55–56 had duplicated the melody and harmony of bars 9–10; they now rise over Bm–E7 into the coda. Bar 46 no longer ends with an octave leap.
- **Voice leading:** hand-voiced the horn and bassoon chorale in bars 27–30, retaining common tones and resolving the final leading tone into A minor. Smoothed the English horn's minor-iv turn in bars 25–26.
- **Texture and dialogue:** added an English horn reply in bar 22; moved the fugato cellos in bars 35–36 an octave below the English horn instead of doubling it in unison; added quiet sustained violas before the climax; made the coda's cello imitation closer to the horns; added a low rolled harp chord to the final cadence. The luftpause remains intact.
- **Dynamics and bass:** shortened and differentiated the offbeats, eased phrase endings, tucked the A′ countermelodies slightly behind the lead, and sustained the principal contrabass strokes a little longer.
- **Rendering and verification:** pre-checked, then rendered with `node --import tsx/esm scripts/artist-render.ts --artist maestroaria`, without additional mastering. All 13 tracks contain notes. Parsed the MIDI independently: its 1,978 notes exactly match the project.

| | Iteration 2 | Iteration 3 |
|---|---|---|
| Gate score | 100 | 100 |
| Hard fails / warnings | none / none | none / none |
| LUFS / true peak | −15.5 / −1.2 dBTP | −15.5 / −1.2 dBTP |
| Low band | 0.515 | 0.524 |
| Centroid | 864 Hz | 852 Hz |
| Note-time below C3 | 34.0 % | 33.3 % |
| Note-time at or above C5 | 0 % | 0 % |
| Motif recurrence / literal / varied / unrelated | 0.31 / 0 / 0.55 / 0.45 | 0.32 / 0 / 0.68 / 0.32 |
| Density contrast | 1.20 | 1.22 |
| Lead velocity standard deviation | 10.3 | 10.8 |

Measured section levels retain the same arc: B about −22 dBFS, the A′ interlude about −20, the climax about −15, and the luftpause about −30, including remaining reverb.

Publishing through `scripts/artist-publish.mjs` created the share and uploaded audio and MIDI, but the metadata request rejected the detailed prompt because it exceeded 4,000 characters. The same existing share was then completed with the condensed prompt, labels and tags; no duplicate was created.

## Iteration summary
1. **Day 1 (2026-12-29):** wrote three drafts and chose d1 for its memorable horn hook and clear orchestral form.
2. **Day 2 (2026-12-30):** reshaped the hook, enriched the harmony and countermelodies, widened the dynamics, and added the coda stretto and luftpause.
3. **Day 3 (2026-12-31):** restored clearer but still varied hook returns, refined voice leading and orchestration, and released the song under @maestroaria.
