# Habanera in D Minor, "The Lantern-Lit Quay"

Clarinet, cello and piano, 2/4, 48 bars, 1:25 (84.6 s including the render tail; Andante moderato, about 76 bpm). A compact habanera in rondo-like refrain form (A–A1–B–A2–Coda) in dark, warm D minor. The clarinet sings in its chalumeau register (C#3–F4) and opens with the habanera cell, a dotted-eighth + sixteenth upper-neighbour sigh A3–Bb3–A3 falling to F3, over a swaying low piano bass and the cello's D2 foundation. The answer (A1) repeats the cell, sequences it down to F3–G3–F3–D3 over B-flat major, and touches the G minor bar with a Phrygian-tinged Eb4 neighbour (D4–Eb4–D4). The middle section (B) turns to F major, where the cell returns transposed as C4–D4–C4–A3 and D4–Eb4–D4–Bb3, with stepwise descents and leaning quarters between statements, before the dominant C#4 leads back. The return (A2) restates the cell and its sequence; the Coda recalls it in G minor (D4–Eb4–D4–Bb3, then low D3–Eb3–D3) and closes on a quiet F3–D3 over held low piano octaves. The low end is anchored by piano bass octaves down to D1/A1, a low fifth sway on beat 2, soft low tenor off-beats and the cello mostly below C3, with nothing above F4 (0% of note time at or above C5).

## Draft critiques

All drafts were rendered with gbk's engine and master chain (`scripts/artist-render.ts`) and evaluated with the pre-publish gate (`scripts/artist-gate.mjs`), `analyze.py` and `spec.py`.

**Draft 1: Dumka in G Minor, "The Cooper's Yard at Dusk" — solo piano, 2/4, lento–allegretto–lento (40 bars, 1:21.2).** Rejected (gate score 99.97, hard fail: lowBand 0.249 < 0.25).
- **Hook:** A plaintive sighing appoggiatura, Bb3–A3–G3 answered by a rising D4, with good recurrence (motif3Recurrence 0.31, variedShare 0.65, unrelatedShare 0.35). Four strong-beat non-chord tones (bars 6, 7, 19, 30).
- **Harmony:** Lyrical G minor lament with an allegretto turn to B-flat major; pleasant but harmonically plain, few chromatic colours.
- **Structure:** The dumka's slow–fast–slow contrast is a real formal idea, but the texture barely changes between tempos (density contrast 0.55, the lowest of the three).
- **Groove/phrasing:** The lento bars lean on a repeated sarabande-like pattern; only 9 distinct bar rhythms in 40, most common x20. Wide dynamics (vel 48–98, SD 15.8).
- **Register/spectral balance:** Dark top (max G4 = 67, 0% at/above C5, centroid 745 Hz), but the bottom is thin: lowBand 0.249 just misses the 0.25 floor, and spec.py shows 29% thin-bottom frames (sub-250 Hz energy 24.7%).
- **Clara Keys fit:** Good intimate solo-piano character and a fresh form, but the low end is not full enough for the standing "more bass" rule.

**Draft 2: Allemande in B-flat Major, "The Chandler's Window" — bassoon and piano, 4/4 (29 bars, 1:39.1).** Rejected (gate score 95.37, hard fail: lowBand 0.162; motif warning).
- **Hook:** Flowing allemande eighths with sixteenth pickups, but no clear memorable head; the gate flagged unrelatedShare 0.86 > 0.60 and variedShare 0.14 < 0.20. Many flagged strong-beat non-chord tones (passing sixteenths).
- **Harmony:** Gentle B-flat major with an F major middle and a G-flat major (bVI) colour in the return; agreeable but unfocused.
- **Structure:** A–B–A'–Coda with strong density contrast (1.06), but at 1:39 it is the longest draft and the continuous eighth-note motion blurs the sections.
- **Groove/phrasing:** Best rhythmic variety of the drafts (12 distinct bar rhythms in 29, most common x6), but 11 piano-over-solo crossings and 4 parallel 5ths/8ves.
- **Register/spectral balance:** Low top (max A4 = 69, 0% at/above C5), but the weakest low end: lowBand 0.162, 120–250 Hz only 6.0%, and 54% thin-bottom frames, because the bassoon's flowing line sits in the tenor (median 60) and the piano bass is not sustained.
- **Clara Keys fit:** Warm bassoon colour, but too meandering and too thin in the bass.

**Draft 3: Habanera in D Minor, "The Lantern-Lit Quay" — clarinet, cello and piano, 2/4 (48 bars, 1:24.6).** Chosen for revision (gate score 99.04, 1 warning).
- **Hook:** A sultry, immediately recognizable habanera cell (A3–Bb3–A3–F3) in the clarinet's chalumeau; variedShare 0.48, but motif3Recurrence 0.23 < 0.30 (warning) because the returns varied the cell's rhythm.
- **Harmony:** Rich minor colour: D minor with B-flat and G minor inflections, a warm F major middle, and dominant C# leading tones.
- **Structure:** Clear A–A1–B–A2–Coda refrain form, 48 bars, 1:24.6, density contrast 0.78.
- **Groove/phrasing:** The habanera sway is idiomatic, but rhythmically uniform: 11 distinct bar rhythms in 48, most common x20. 9 parallel 5ths/8ves against the bass.
- **Register/spectral balance:** Best of the three: lowBand 0.494, sub-250 Hz energy 49.9%, only 1% thin-bottom frames, centroid 897 Hz, max F4 (65), 0% at/above C5. Weakness: 32 piano-over-solo register collisions, where piano tenor notes (up to A3) doubled or sat above the low chalumeau clarinet.
- **Clara Keys fit:** Strong: a fresh form (habanera) and meter (2/4), a key not used recently (D minor), and a warm, dark trio of chalumeau clarinet, cello and piano.

## Revision notes (`d3.py` -> `rev.py`)

Targeted fixes applied to Draft 3:
1. **Motivic unity:** Rebuilt the connecting bars so the habanera cell (dotted-eighth + sixteenth upper neighbour, same rhythm and intervals) returns identically transposed in A, A1, B (C4–D4–C4 in F major, D4–Eb4–D4 over B-flat), A2 and the Coda (including a low D3–Eb3–D3 echo). Gate `motif3Recurrence` rose **0.23 -> 0.40**, `variedShare` **0.48 -> 0.54**, `unrelatedShare` **0.43 -> 0.29**, clearing the only warning; gate score **99.04 -> 100**.
2. **Rhythmic life:** Varied the non-cell bars with dotted figures, quarter + eighth leans, a sixteenth pickup and a Scotch-snap figure: distinct bar rhythms (onset patterns) **11 -> 13** of 48. The habanera cell itself deliberately keeps its rhythm, since that is what makes the returns recognizable.
3. **Register collisions:** Added a low `hab` piano pattern (bass voice below A2 with its octave above, soft tenor off-beats kept at G2–D3) used in every section, so the piano stays under the chalumeau clarinet. Piano top fell from Bb3 (58) to G3 (55); piano-over-solo collisions **32 -> 21**, and the remaining ones are mostly cadential unisons on D3/E3 where the clarinet settles onto the bass octave, not crossings above the line. Parallel 5ths/8ves **9 -> 7**.
4. **Harmony:** Removed the strong-beat Bb3 over A7 in bars 7, 23 and 43; only one mild passing G3 (bar 2) remains flagged.
5. **Register & spectral verification (revised final render):**
   - Duration: **84.6 s (1:24.6)**, 48 bars, 644 notes across 3 tracks
   - Register: **0%** note time at/above C5 (max F4 = MIDI 65), **58.5%** below C3; Clarinet 49–65 (C#3–F4), Cello 38–52 (D2–E3), Piano 26–55 (D1–G3)
   - Low end: gate `lowBandShare` **0.489** (floor 0.25); `spec.py` <120 Hz 30.6%, 120–250 Hz 18.9%, thin-bottom frames **0%** (from 1%)
   - Brightness: gate `centroidHz` **903 Hz** (ceiling 1300 Hz); `spec.py` median 397 Hz, p95 513 Hz; 3–6 kHz 0.12%, >6 kHz 0.001% (no harsh highs)
   - Loudness: **-16.3 LUFS**, true peak **-2.1 dBTP**

## Credits & provenance
- Generated by `rev.py` into GBK project JSON; rendered with gbk's engine and master chain (`scripts/artist-render.ts`).
- Fully original; no borrowed melodies.
- **Share URL:** https://compose.grepawk.com/s/habanera-in-d-minor-the-lantern-lit-quay-xys78ict (published 2026-12-20 as @clarakeys; label classical)
