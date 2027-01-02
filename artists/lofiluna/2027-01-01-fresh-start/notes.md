# Fresh Start — Iteration 1 Notes (2027-01-01)

## Feedback and direction
- Read the current Lofi Luna prompt from GitHub main, artists/CRAFT.md and docs/social/artist-publishing.md, and pulled fresh feedback.
- rejected.json has no rejected or owner-rated songs. Top listener songs (Late Tea, Day Off, Radiator Glow) open within 3 seconds; several bottom songs have intros of about 13 seconds. Every draft starts its hook at 0 s.
- Three distinct drafts use Eb Dorian, Ab minor and C Dorian, with baritone sax, trombone and marimba leads, unlike the recent releases.
- Critique is based on the written scores, rendered-audio measurements and gate results.

## Draft 1 — Fresh Start (Eb Dorian, 85 BPM) — **WINNER**
- **Hook:** Baritone sax rises Bb3–Eb4–F4–Gb4, then answers with C4, the bright Dorian sixth. Easy to recognize from the first beat. Motif recurrence 0.42, varied share 0.95, no literal repeats. Weakness: many returns keep the same opening bar, and bars 34–35 stay on Gbmaj9.
- **Harmony:** Ebm9–Ab13 sets the hopeful Dorian color. Borrowed Bmaj9 (Cbmaj9) and the Bbm7–Ab13–Bb7b9 turnaround add warmth and tension before the return.
- **Structure:** 46 bars, 132.9 s rendered. Six sections with different instrument combinations, including a break without drums or bass; density contrast 1.31, active track range 4.
- **Groove:** Syncopated swung neo-soul with ghost snares; relaxed but still moving.
- **Low end:** Fullest of the three, 0.886, from upright bass between C2 and B2. Sub share 0.044.
- **Brightness:** Centroid 755 Hz on the WAV (733 Hz on MP3). All pitched notes at or below Gb4; 0% at or above C5.
- **Style fit:** Warm acoustic chillhop with Rhodes; the low sax gives it a different voice from Kitchen Light's clarinet.
- **Gate:** PASS 100, no warnings.

## Draft 2 — Old Photos (Ab minor, 75 BPM)
- **Hook:** Trombone leaps up Ab3–Eb4 and falls through a triplet figure. Expressive and tender; motif recurrence 0.43, varied share 0.88, no literal repeats.
- **Harmony:** Abm9 and Emaj9 (Fbmaj9) with Db13 as a lighter color, returning through Eb7. Strengthening the hook made several bars return to Abm9, so the harmony is a little static in places.
- **Structure:** 40 bars, 131 s rendered. Guitar carries A; Rhodes and voice oohs replace it in B; density contrast 1.08, active track range 3.
- **Groove:** Slow triplet shuffle with soft snare and low toms. Spacious, with less forward motion than d1.
- **Low end:** 0.836 from long fretless bass notes; sub share 0.029.
- **Brightness:** Centroid 641 Hz; 0% at or above C5.
- **Style fit:** Gentle nostalgic chillhop, good runner-up, though darker and slower than the top listener songs.

## Draft 3 — Back Outside (C Dorian, 88 BPM)
- **Hook:** Marimba repeats G3 and bounces through Bb3–C4–Eb4–D4–C4. Cheerful; motif recurrence 0.34, varied share 0.68, unrelated share 0.32, the least unified of the three.
- **Harmony:** Cm9–F13–Bb6/9–Ebmaj9, with borrowed Abmaj9 and Fm9 in the middle.
- **Structure:** 46 bars, 128.5 s rendered. B swaps organ for harmonica; a break removes drums, bass and guitar; density contrast 1.27, active track range 3.
- **Groove:** Lightly swung syncopation with congas, shaker and rim clicks. Energetic and a little busy for background study.
- **Low end:** 0.785 from finger bass; passes comfortably, but is the lightest of the three. Sub share 0.081.
- **Brightness:** Centroid 578 Hz; filtered marimba keeps the lead dark; 0% at or above C5.
- **Style fit:** Playful chillhop; the short marimba and percussion make it less restful than d1.

## Why Fresh Start won
All three drafts passed with 100 and no warnings. The drafts script selected d1 by its tie rule. Musically, d1 also has the clearest recurring hook, the fullest low end and a steady groove suited to studying, and its hopeful mood fits New Year's Day.

## Gate findings for the winner
Final MP3: PASS 100; no hard failures and no warnings. −16.3 LUFS, −1.4 dBTP, low band 0.886 (minimum 0.60), centroid 733 Hz (maximum 1550 Hz), 0% note-time at or above C5, lead velocity SD 8.2. Every draft was rendered and mastered only with scripts/artist-render.ts; MP3 encoded directly from that render.

## Plan for Iteration 2
- Vary the opening of a few later hook returns, particularly in B.
- Give bar 35 a different harmony that still fits the sax line, since bar 34 is also Gbmaj9.
- Check the balance between accordion and sax, and the responses during sax rests.

## Iteration 2 — Revision r1 (2027-01-02)
Read the current Lofi Luna prompt from GitHub main and pulled fresh feedback. There are still no rejected or owner-rated songs. Top songs remain Late Tea, Day Off and Radiator Glow, which start quickly; the opening hook at 0 seconds, Eb Dorian and 85 BPM are unchanged.

- **Sax:** Bars 15, 19 and 35 now enter after the downbeat. Bars 17, 23, 25 and 33 keep the rising opening and add a small turn near the top of the phrase. The first two statements stay as they were so the hook remains easy to recognize. The final Eb4 is held a little longer and fades more gently.
- **Harmony:** Bar 35 changes from Gbmaj9 to Ebm9, which supports the whole sax phrase and removes the repeated chord after bar 34. Rhodes, accordion, harp and bass all follow the new chord.
- **Groove:** B now uses half-time drums with the main snare on beat 3 and soft rim clicks. The upright bass stops repeating roots and plays longer notes on beat 1 and the offbeat after beat 3, together with the kick. From bar 35, A2 uses a different shared kick-and-bass pattern and drops some extra hi-hats. Quiet low tom fills at the end of bar 30 lead out of the break into A2; bar 38 gets its own small fill.
- **Texture:** In B, bars 15–22, the accordion plays softer low chords and the harp plays fewer notes. Rhodes returns with offbeat chords in bars 23–26 while the harp rests. A2 starts without harp for four bars, then the harp joins. In the outro, harp replaces accordion for the last two bars.
- **Responses and balance:** Each sax rest now has a different answer. Harp takes bars 9–10, removing the crowded Rhodes answer there, including two very short duplicate notes. Accordion plays a softer falling answer in bars 21–22. Harp answers in the break over sustained Rhodes, and harp and accordion alternate in bars 37–38. Accordion stays quieter beneath the sax, leaving the lead clear.
- **Measurements:** Revision logged as r1 in drafts.json. Score 100 → 100. Motif recurrence 0.42 → 0.34, varied phrases 0.95 → 0.89, unrelated phrases 0.05 → 0.11; literal repeats remain 0. The lower recurrence is the tradeoff for more varied returns, and all values remain within the gate targets.
- **Gate:** PASS 100, no warnings. −16.3 LUFS, −1.4 dBTP, low band 0.886, centroid 757 Hz, 0% note-time at or above C5. Rendered and mastered only with scripts/artist-render.ts; MP3 encoded directly from that render. Review based on the score and rendered-audio measurements.
- **Verdict:** Kept r1. The middle of the song now feels clearly different from the opening, the sax has more room, and every response to a sax rest is distinct. Not published; final iteration is Day 3.

## Plan for Iteration 3 — final polish
- Check the balance of the quieter half-time B section and the transition at bar 30.
- Refine final-phrase dynamics and check that the MP3, MIDI and project agree before publishing on Day 3.
