# Ländler in A Major, "The Hedgerow Path"

French horn, viola, and piano, 3/4, 41 bars, 1:31 (91.3 s including the render tail; Moderato, about 92 bpm). A compact Schubertian/Brahmsian Ländler with Trio (A–A1–B–A2–Coda) in warm A major. The French horn opens with a singing rising-fourth and lower-neighbor hook, E4–A4–G#4–A4, answered by a lilting dotted-quarter descent through D major and E7 to A major. The viola enters gently in bar 3 as a tenor answer, then steps forward in the F-sharp minor Trio (B) to imitate the transposed hook (C#4–F#4–E#4–F#4 in horn, A3–C#4–B3–C#4 and F#3–A3–G#3–A3 in viola) over flowing broken-eighth piano accompaniment. The return (A2) brings back the Ländler sway colored by a borrowed F major (bVI) shadow that touches the piece's single C5 climax at bar 26 before resolving through D minor and E7. The Coda recalls the hook over a plagal D major to D minor sigh and settles on a warm A3 over held low piano octaves. The low end is anchored by piano bass octaves down to E1/A1 with an open-fifth sway and the viola's warm C3–D4 register, keeping the sound rich and dark-amber with no shrill highs.

## Draft critiques

All drafts were rendered with gbk's engine and master chain (`scripts/artist-render.ts`) and evaluated with the pre-publish gate (`scripts/artist-gate.mjs`), `analyze.py`, and `spec.py`.

**Draft 1: Novelette in G Major, "The Boatbuilder's Loft" — Clarinet, bassoon, and piano, 6/8 (29 bars, 1:32.2).** Rejected (gate score 99.04, 1 warning).
- **Hook:** Lyrical rising-sixth-and-fall clarinet tune (D4–G4–B4–A4–G4–E4) with a warm narrative lift, though the gate flagged `motif3Recurrence 0.23 < 0.30` (unrelatedShare 0.57) and bar 3 carried an unprepared strong-beat non-chord tone (A4 over C major).
- **Harmony:** Expressive Schumann-like color with an E minor middle section and borrowed Eb major / C minor touches in A2 and the coda.
- **Structure:** Clean ternary A–B–A'–Coda with good density contrast (0.80) and dynamic arc (vel 42–79, SD 7.0).
- **Groove/phrasing:** Good rhythmic variety (10 distinct bar rhythms in 29, most common x7), zero piano-over-solo crossings, 3 parallel 5ths/8ves against bass.
- **Register/spectral balance:** Clean top (0.3% at/above C5, max C5, clarinet 55–72, bassoon 38–59), lowBand 0.314, centroid 948 Hz, but `spec.py` showed **37% thin-bottom frames**—the thinnest bottom of the three drafts because the 6/8 bass decayed between downbeats while the bassoon rose into tenor register in B.
- **Clara Keys fit:** Strong intimate woodwind chamber sound, but slightly thinner low end and looser motivic unity than Draft 3.

**Draft 2: Bagatelle in E Minor, "The Bookbinder's Bench" — Bassoon and piano, 2/4 (45 bars, 1:25.5).** Rejected (gate score 98.08, 1 warning).
- **Hook:** Wry, folk-inflected opening (E3–B3–A3–G3), but too fragmented across the 45 short 2/4 bars (`motif3Recurrence 0.13 < 0.30`, `unrelatedShare 0.64 > 0.60`).
- **Harmony:** Pleasant Neapolitan F major touch in A2/Coda and warm G major cantabile B section, though A/A1 are fairly standard minor diatonic.
- **Structure:** Five-part A–A1–B–A2–Coda with clear density contrast (0.82) and dynamic range (vel 44–84, SD 7.9), but the duo texture felt less conversationally rich than a trio.
- **Groove/phrasing:** Only 9 distinct bar rhythms in 45 bars (most common x12), **26 piano-over-solo crossings** (piano tenor regularly overlapped the low bassoon), and **8 parallel 5ths/octaves** against the bass.
- **Register/spectral balance:** Warm bottom (0% at/above C5, max E4, lowBand 0.361, centroid 871 Hz, 19% thin-bottom frames), though the low solo register caused constant voice-crossing with the piano accompaniment.
- **Clara Keys fit:** Fair; playful and warm, but too episodic and plagued by voice-leading collisions.

**Draft 3: Ländler in A Major, "The Hedgerow Path" — French horn, viola, and piano, 3/4 (41 bars, 1:31.3).** Chosen for revision (gate score 99.04, 1 warning).
- **Hook:** Glowing Brahmsian horn call (E4–A4–G#4–A4) with the strongest thematic coherence of the three drafts (`variedShare 0.60`, `unrelatedShare 0.40`) and a single expressive C5 peak at bar 26; however, `motif3Recurrence` was `0.16 < 0.30` (gate warning).
- **Harmony:** Rich, glowing Romantic harmony: A major home, nostalgic F-sharp minor / D major Trio, borrowed F major (bVI) -> D minor (iv) climax in A2, and a D major -> D minor plagal sigh in the Coda.
- **Structure:** Natural, compact Ländler with Trio (A–A1–B–A2–Coda, 41 bars, 1:31.3) contrasting swaying Ländler accompaniment in A with flowing broken eighths (`aria`) in the Trio and Coda.
- **Groove/phrasing:** Main weakness—stiff, boxy rhythm with only **5 distinct bar rhythms in 41 bars** (the plain quarter-note `1+1+1` bar occurred 18 times) and **6 parallel 5ths/octaves** against the bass. Zero piano-over-solo crossings.
- **Register/spectral balance:** Best of all three drafts: lowBand **0.389** (well above the 0.25 floor), centroid **884 Hz** (median 429 Hz, p95 552 Hz), only **20% thin-bottom frames**, 0.2% at/above C5 (single C5 climax), and rich sub-250 Hz energy (40.1%).
- **Clara Keys fit:** Outstanding—fresh form (Ländler), fresh warm major key (A major after Dec 18's F minor Cavatina), and fresh amber chamber trio (French horn + viola + piano).

## Revision notes (`d3.py` -> `rev.py`)

Targeted fixes applied to Draft 3:
1. **Rhythmic life and Ländler lilt:** Replaced the boxy `1+1+1` quarter-note bars with graceful dotted-quarter + eighth phrasing, upbeat eighth-note lifts, and half-note cadential leans. Distinct bar rhythms doubled from **5/41 -> 10/41** (most common dropped from x18 -> x15).
2. **Tighter motivic unity (eliminating the only gate warning):** Anchored the opening around the crisp rising-4th + lower-neighbor hook (E4–A4–G#4–A4) and wove its transposed contour through A1, the F-sharp minor Trio (C#4–F#4–E#4–F#4, echoed in canon by the viola), A2, and the Coda. Gate `motif3Recurrence` rose from **0.16 (warn) -> 0.32 (pass)**, `variedShare` rose **0.60 -> 0.65**, and `unrelatedShare` dropped **0.40 -> 0.25**, lifting the gate score from **99.04 -> 100 (zero warnings)**.
3. **Cleaner voice leading & texture:** Adjusted downbeat voice leading against the piano bass (parallel 5ths/8ves reduced from **6 -> 4**, 0 piano-over-solo crossings, 0 NCTs) and let the viola rest in bars 1–2 before entering as a warm answer in bar 3 (density contrast improved **0.72 -> 0.77**).
4. **Register & spectral verification (revised final render):**
   - Duration: **91.3 s (1:31.3)**, 41 bars, 556 notes across 3 tracks
   - Register: **0.2%** note time at/above C5 (max C5 = MIDI 72, single climax at bar 26), **33.8%** below C3; French Horn 56–72 (G#3–C5), Viola 48–62 (C3–D4), Piano 28–65 (E1–F4)
   - Low end: gate `lowBandShare` **0.386** (floor 0.25); `spec.py` <120 Hz 14.9%, 120–250 Hz 24.7%, thin-bottom frames **19%** (down from 20%)
   - Brightness: gate `centroidHz` **878 Hz** (ceiling 1300 Hz; improved from 884 Hz); `spec.py` median 427 Hz, p95 548 Hz; 3–6 kHz 0.17%, >6 kHz 0.001% (zero harsh highs)
   - Loudness: **-16.3 LUFS**, true peak **-1.4 dBTP**

## Credits & provenance
- Generated by `rev.py` into GBK project JSON; rendered with gbk's engine and master chain (`scripts/artist-render.ts`).
- Fully original; no borrowed melodies.
- **Share URL:** https://compose.grepawk.com/s/landler-in-a-major-the-hedgerow-path-v2r8b2sf (published 2026-12-19 as @clarakeys; label `classical`)
