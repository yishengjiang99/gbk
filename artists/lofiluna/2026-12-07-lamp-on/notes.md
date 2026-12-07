# Lamp On — Lofi Luna
- Title: **Lamp On** · Artist: Lofi Luna · Label: `lofi`
- Tags: chill, study, chillhop, evening, lamp, english-horn, rhodes, cozy, vinyl, warm
- 72 BPM · B major · 4/4 · 3:09 · -16.0 LUFS integrated (MP3 -16.2), true peak -3.8 dBFS (MP3 -4.1), 0 clipped samples, LRA 4.3 LU
- One line: A quiet evening at home with one warm lamp on and nowhere to go.
- Share: https://compose.grepawk.com/s/lamp-on-wfsch9kt

## How it differs from earlier songs
- First B major song (no Lofi Luna song in B before). 72 BPM last used Oct 30 (G minor).
- First English horn lead; Rhodes in a soft pulse instead of stabs; fretless bass long notes in A, two-feel in B; soft kit.
- Harmony: IV–iii–ii–V (Emaj9 – D#m9 – C#m9 – F#13), Emaj7#11 color, C#9 and G#7b9 secondary dominants in B.

## Arrangement
- Intro (1-4): Emaj9 – D#m9 – C#m9 – F#7sus, hook tease in bars 3-4.
- A (5-20): hook, answer up to D#5, hook again, low tag that settles on B.
- B (21-36): bass moves to two-feel, hats go to 16ths; lines start on F#4–B4 and reach D#5; second half climbs again.
- A' (37-52): drums drop to hats for 2 bars, hook and answer twice. Outro (53-56): Emaj9 – F#13 – Bmaj9, a last quiet hook, A#–C#–D# held, 3.5 s fade.

## Drafts (3 ideas, all rendered and checked)
Checks: section RMS, LUFS/LRA, band energy, spectrogram, lead-only vs mix level, lead contour per bar, chord top-voice motion.
1. **Frost on the Car** — 76 BPM Eb minor, viola / felt piano / warm pad / finger bass two-feel / half-time kit.
   - Hook: sighing Bb–Cb–Bb–Gb figure, smooth (66% steps) but 11% repeated notes; a bit plain.
   - Harmony: i – bVI – iv – V7b9 minor loop, Gbmaj9, Cbmaj7#11, Fm7b5 in B; piano top voice 1.9 st per bar.
   - Structure: full A/B/A', 3:00.
   - Groove: half-time kit, heavy and slow; little head-nod.
   - Low end: full (bass 72%, sub 6.4% after post), but the viola sat 8-9 dB under the mix, so the tune got lost.
   - Style fit: sad winter mood, a fourth minor song out of the last five. Not picked.
2. **Back to Work** — 89 BPM G major, baritone sax / clean guitar chops / Rhodes bed / picked bass / boom-bap kit.
   - Hook: bouncy offbeat D–E–D–B figure, most catchy of the three.
   - Harmony: IV–iii–vi–II lofi loop, E7b9, borrowed Cm9 in B; top voice 1.3 st per bar.
   - Structure: full but shortest (2:34).
   - Groove: busiest kit (1071 hits) and syncopated bass; good head-nod.
   - Low end: thinnest and brightest (bass 44%, mid 26%, presence 9.9%, centroid 721 Hz). Guitar chops and sax edge go against "less high pitched, more bass". Not picked.
3. **Lamp On** — 72 BPM B major, English horn / Rhodes pulse / warm pad / fretless bass / soft kit.
   - Hook: long-short-long singing figure; clear (lead 5-6 dB under the mix) but too narrow (G#3–B4) and same rhythm every bar.
   - Harmony: IV–iii–ii–V, Emaj7#11, C#9 and G#7b9 secondary dominants; Rhodes top voice 1.6 st per bar.
   - Structure: full, 3:10, but B had no real climb and the outro had no tune.
   - Groove: soft kit with 16th hats in B, relaxed.
   - Low end: warm (bass 61%, centroid 316 Hz), sub light (2%).
   - Style fit: very Lofi Luna, new key and new lead. **Picked.**

## Revisions (Lamp On)
- r1: rewrote all lead lines: pickup hook D#–F#–G#, answer up to D#5, B lines reach D#5 and C#5; fixed snaps that made repeated notes; two-feel bass in B.
  Result: repeated notes 7% → 1%, range G#3–D#5, B section +1.6 dB over A. Sub still light (2.5%).
- r2: added a quiet last hook in the outro, bass velocity +4, Rhodes -4 vol; post sub layer up (-12 dB), 1 kHz left flat.
  Result: lead -5.7 dB vs mix in A/B, clear; bands bass 71%, low-mid 12%, mid 14%; full and not muddy.
- Spectrogram: steady line at ~830 Hz and ~1.25 kHz is the English horn's overtones on G#4/D#5 (also in the lead-only render); presence band only 0.5%, no harsh highs.
- Master: sine sub (< 110 Hz, -12 dB) + 28 Hz high-pass, -2 dB dip at 350 Hz, high shelf -1 dB @5 kHz, 11 kHz low-pass, limiter,
  vinyl hiss + crackle, 3.5 s fade, linear loudnorm -16 LUFS.
- Final bands: sub 2.7%, bass 70.9%, low-mid 12.2%, mid 13.7%, presence 0.5%, air 0.0% (centroid 276 Hz).
- Sections: Intro -20.9, A -18.1, B -16.5, A' -17.8, Outro -20.2 dB RMS.
- MIDI: every note_on has a note_off, longest note 1880 ticks (pad), no stuck notes.
- Rebuild: `python3 compose.py d3 2` → `node render_raw.mjs d3_r2` → `python3 post.py d3_r2 out.wav -12 -1 11000 3.5 -2 0`.
