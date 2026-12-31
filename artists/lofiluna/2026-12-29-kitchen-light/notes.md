# Kitchen Light — Iteration 1 Notes (2026-12-29)

## Feedback and direction
- No rejected or owner-rated songs in the latest feedback. Top listener songs open quickly; bottom songs include slower tracks and long intros. All three drafts therefore start with a hint of the hook at 0 s.
- Three distinct drafts, each different from the recent Eb major, Bb major, G major and A minor releases.
- Critique is based on the written scores, rendered-audio measurements and gate results.

## Draft 1 — Kitchen Light (A major, 81 BPM) — **WINNER**
- **Hook:** Clarinet rocks E4–C#4–E4, drops a fifth to A3 and climbs back. The fifth makes it easy to recognize. Motif recurrence 0.63, varied share 1.00, no literal repeats. Weakness: most returns keep the same opening and change mainly the second bar, so the melody can feel a little uniform over a full listen.
- **Harmony:** Descending bass A–G#–F# opens the song. Dmaj9 to borrowed Dm6 gives a tender turn, and Cmaj9 and B13 color the B section. Voicings avoid adjacent semitones.
- **Structure:** 44 bars, 133.4 s rendered. Intro, A, B, A2 and Outro each use a different combination of instruments; density contrast 0.99, active track range 3.
- **Groove:** Relaxed swung neo-soul with ghost snares. Comfortable and steady for study listening.
- **Low end:** 0.817 after replacing the initially thin picked bass with finger bass (first render measured 0.543 and failed; boosting the picked bass only reached 0.596). Sub share 0.067.
- **Brightness:** Centroid 718 Hz; clarinet and every other part stay at or below F#4. 0% of notes at or above C5.
- **Style fit:** Warm acoustic chillhop, cozy and distinct from the nylon guitar, alto sax and muted trumpet of recent releases.
- **Gate:** PASS 100, no warnings.

## Draft 2 — Quiet Street (B minor, 77 BPM)
- **Hook:** Long, sighing French horn line F#4–D4–C#4–D4. Very atmospheric, but less immediately catchy; motif recurrence 0.30 sits right at the warning threshold.
- **Harmony:** Chromatic descent Bm9–Bm(maj7)/A#–Bm7/A into E9 is beautiful and darker. B moves briefly into G and D major, with Cmaj9 as a surprise.
- **Structure:** 40 bars, 127.7 s. Harp leaves in B while bassoon and choir carry the middle; density contrast is the lowest of the three at 0.74, still clear.
- **Groove:** Half-time drums and low toms feel weighty and spacious, with little forward motion.
- **Low end:** Deepest and fullest low band, 0.860, from long fretless bass notes. Choir, harp and bassoon add density in the low mids.
- **Brightness:** Darkest draft, centroid 415 Hz; 0% at or above C5.
- **Style fit:** More cinematic and somber than classic chillhop; good runner-up for a nighttime mood.
- **Gate:** PASS 100, no warnings.

## Draft 3 — Sunday Market (F major, 89 BPM)
- **Hook:** Playful electric piano with a repeated C4, dipping to A3 and reaching E4. Memorable rhythm; motif recurrence 0.53, varied share 1.00.
- **Harmony:** Fmaj9–D9–Gm9–C13 neo-soul cycle, Dbmaj9 color, and Bbmaj9 to Bbm6 in B. Rich and bright in feeling.
- **Structure:** 48 bars, 132.4 s. B drops organ and muted guitar for accordion; strongest density contrast, 1.15.
- **Groove:** Bossa-tinged syncopation with congas and shaker. The most energetic draft, slightly busy for background study.
- **Low end:** 0.708 from synth bass; passes comfortably but is the lightest of the three final renders. Sub share 0.161.
- **Brightness:** Centroid 933 Hz, the brightest of the three though still well below 1550 Hz; 0% at or above C5.
- **Style fit:** Cheerful electric chillhop; accordion and organ give it personality but make it a little less restful.
- **Gate:** PASS 100, no warnings.

## Why Kitchen Light won
All three drafts passed with 100. The drafts script selected d1 by its tie rule. Musically, d1 also has the best balance: the most recognizable hook, a warm and balanced low end, and a relaxed groove that suits Lofi Luna better than d2's somber sound or d3's busier rhythm. Its feedback adjustment was also the highest (+4.3).

## Gate findings for the winner
PASS 100; no hard failures and no warnings. −16.3 LUFS, −1.5 dBTP, low band 0.817 (minimum 0.60), centroid 718 Hz (maximum 1550 Hz), 0% note-time at or above C5, lead velocity SD 9.4. Rendered and mastered only with scripts/artist-render.ts; MP3 encoded directly from that render.

## Iteration 2 — Revision r1 (2026-12-30)
Latest feedback still has no rejected or owner-rated songs. The most played songs are relaxed but keep moving at about 78–87 BPM, so A major and 81 BPM remain unchanged.

- **B melody:** The clarinet now enters after the downbeat in B and uses longer notes. Bars 17–18 and 19–20 stretch the original rocking figure, bars 23–24 bring it back over Dm6, and bars 25–28 return to the original rhythm at a later point in the bar to lead back toward A2.
- **Phrase endings:** Rewrote later second-bar endings in A, B and A2 with different contours and timing. Bar 24 no longer repeats C#4. The return at bar 29 has a small upper-neighbour ornament.
- **Cello:** Rewrote the cello as a lower line with sustained notes, stepwise motion and answers during clarinet rests. It enters at the start of bar 17 to bridge from A. In the outro it descends F3–E3–D3–C#3.
- **Middle register:** Pizzicato now plays shorter, fewer offbeat notes, mostly F#3–D4. In A2, the piano leaves low notes to the cello and plays fuller middle voicings. Slightly wider stereo placement separates piano and pizzicato. Close overlap (within two semitones) between piano and cello fell from 31.8 to 14.7 beats; between cello and pizzicato it fell from 10.2 to 2.4 beats.
- **Transitions and drums:** Bar 16 eases into B with a soft piano chord, longer bass note and quiet rim finish, followed by a sustained bass note in bar 17. Bars 27–28 build into A2 at bar 29 and leave a brief pause before it; bar 30 fills into the full drums at bar 31. Small internal fills differ by phrase, and a soft tom figure leads into the outro.
- **Outro:** The final A6/9 piano chord is gently rolled at a lower velocity and rings through the last bar.
- **Verdict:** Kept r1. B is now easier to tell apart from A, the inner parts are less crowded, and each section boundary has its own transition. The tradeoff is lower motif recurrence (0.63 → 0.39), still above the 0.30 warning threshold; literal repeats remain 0.
- **Gate:** PASS 100, no warnings. −16.3 LUFS, −1.5 dBTP, low band 0.818, centroid 718 Hz, 0% note-time at or above C5. No clipping. Checked through rendered-audio measurements. Rendered and mastered only with scripts/artist-render.ts; MP3 encoded directly from that render. Logged as r1 in drafts.json.

## Plan for Iteration 3 — final polish
1. Listen through the full song and polish clarinet dynamics, especially the broad B phrases; if B feels too far from the main hook, restore one more short fragment of the original rhythm.
2. Check the balance of cello responses in bars 21–22 and 33–34 and the piano chords in A2, smoothing any remaining semitone rubs.
3. Refine the last bars of the outro and confirm the final MP3, MIDI and project agree; rerun the gate before publishing on Day 3.

## Iteration 3 — Final polish r2 (2026-12-31)
- **Clarinet in B (bars 17–28):** each two-bar phrase now swells gently toward its middle and eases off at the end, so the long B lines breathe instead of sitting at one level. Lead velocity SD 9 → 10, range 46 → 53.
- **Cello answers:** bars 21–22 and 33–34 are about 10% softer so they answer the clarinet without crowding it.
- **A2 piano:** chords in bars 29–36 are slightly lighter, leaving room for the returning hook.
- **Ending:** the last two bars (all but bass) are a little softer so the rolled final chord fades more gently.
- **Gate:** PASS, no warnings. −16.3 LUFS, −1.4 dBTP, low band 0.818, centroid 714 Hz, 0% note-time at or above C5. Rendered and mastered only with scripts/artist-render.ts. Logged as r2 in drafts.json.
- **Verdict:** kept r2 and published as the final version.
