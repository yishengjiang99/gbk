# Nap Time — Lofi Luna
- Title: **Nap Time** · Artist: Lofi Luna · Label: `lofi`
- Tags: chill, study, chillhop, saturday, nap, jazz-guitar, organ, cozy, vinyl, warm
- 80 BPM · Gb major · 4/4 · 2:50 · -16.0 LUFS integrated (MP3 -16.3), true peak -1.5 dBFS (MP3 -1.7), 0 clipped samples, LRA 4.6 LU
- One line: A lazy Saturday afternoon, half asleep on the couch under a warm blanket.
- Share: https://compose.grepawk.com/s/nap-time-3gr3sa9a

## How it differs from earlier songs
- First Gb major song (no Lofi Luna song in Gb before). 80 BPM last used Oct 25.
- First major-key song since Day Off (Nov 27), after three minor ones in a row (Night Shift, Cold Hands, Short Days).
- First jazz guitar lead played in octaves; first organ chords; walking bass only in the B section (two-feel in A).
- Bluesy IV9 (Cb9) right after the home chord, and a borrowed minor iv (Cbm6) in B.

## Arrangement
- Intro (1-4): Cbmaj9 – Bb7b9 – Ebm9 – Db7sus, guitar tease in bars 3-4.
- A (5-20): lazy hook, answer up to Db5, hook again, low closing tag.
- B (21-36): bass starts walking; guitar opens up to Eb5 and walks down; low answer over Cbm6; a busier second line; answer.
- A' (37-52): drums drop to hats for 2 bars, then hook and answer twice. Outro (53-56): Cbmaj9 – Db13 – Gbmaj9, guitar Bb–Db–F held, 3.5 s fade.

## Drafts (3 ideas, all rendered and checked)
Listening = section RMS, LUFS/LRA, band energy (sub/bass/low-mid/mid/presence/air), spectrogram, lead-only vs mix level, lead contour, chord top-voice motion.
1. **Tree Lights** — 89 BPM C major, trombone / Rhodes / warm pad / picked bass / boom-bap kit.
   - Hook: bouncy offbeat pickup (A–C–A–G–E), catchy, but mostly broken chords (34% steps, 54% thirds).
   - Harmony: IV–iii–ii–I lofi loop, E7b9, Bb13 backdoor; Rhodes top voice 1.95 st per bar.
   - Structure: full A/B/A' but the shortest (2:34).
   - Groove: busiest kit (1079 hits) and syncopated bass, good head-nod.
   - Low end: thinnest draft (bass 29%, mid 48%, centroid 668 Hz); trombone only 3 dB under the mix. Not the fuller bass Yisheng asked for.
   - Style fit: cheerful December Saturday, fine, but too bright and busy.
2. **Nap Time** — 80 BPM Gb major, jazz guitar octaves / organ / warm pad / upright bass / brush kit.
   - Hook: late lazy pickup that leans back; octaves make it warm and easy to hum; 48% steps.
   - Harmony: Gbmaj9 – Cb9 bluesy color, iii–vi–ii–V, Cbm6 in B; organ top voice 1.8 st per bar.
   - Structure: full, intro tease, 2:51.
   - Groove: brushes + two-feel bass, swing 34; relaxed. B had no lift.
   - Low end: full and warm (bass 66%, centroid 245 Hz), but low-mid 25% (low guitar octave + organ) and guitar only 3.4 dB under the mix.
   - Style fit: very Lofi Luna, new sound and new key. **Picked.**
3. **Window Fog** — 81 BPM G# minor (dorian), bandoneon / piano arps / soft strings / fretless bass / rim kit.
   - Hook: rising sigh, smoothest line (53% steps).
   - Harmony: dorian vamp i – IV13, Emaj9, D#7b9; nice.
   - Structure: full, 2:49.
   - Groove: rim kit + arps, steady.
   - Low end: muddy (bass 83%, mid 2.3%); bandoneon buried 20 dB under the mix, so there is almost no tune.
   - Style fit: another minor, foggy mood after three minor songs.

## Revisions (Nap Time)
- r1: guitar -10 vol, lower octave 20 vel under the top (was 14), organ -6 vol, walking bass in B for lift, 2-bar drum drop at A'.
  Result: guitar -5.0 dB vs mix, low-mid 25% → 19%, but very dark (bass 75%, mid 4.8%).
- r2: guitar back up +4 vol, lower octave 24 vel under, bass -8 vol, smaller sub.
  Result: guitar -3.5 dB vs mix and clearer, bass 67%, low-mid 20%, mid 6.9%; full low end, not muddy.
- Master: sine sub (< 110 Hz, -15 dB) + 28 Hz high-pass, -2.5 dB dip at 350 Hz, high shelf -1 dB @5 kHz, 11 kHz low-pass, limiter,
  vinyl hiss + crackle, 3.5 s fade, linear loudnorm -16 LUFS / -1.5 dBTP.
- Final bands: sub 5.2%, bass 67.0%, low-mid 20.2%, mid 6.9%, presence 0.7%, air 0.0% (centroid 244 Hz). Warm, no harsh highs.
- Sections: Intro -20.4, A -17.5, B -17.7, A' -18.1, Outro -23.3 dB RMS.
- MIDI: every note_on has a note_off, longest note 1880 ticks (pad), no stuck notes.
- Rebuild: `python3 compose.py d2 2` → `node render_raw.mjs d2_r2` → `python3 post.py d2_r2 out.wav -15 -1 11000 3.5 -2.5`.
