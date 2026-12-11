# Slow Sunday — Lofi Luna
- Title: **Slow Sunday** · Artist: Lofi Luna · Label: `lofi`
- Tags: chill, study, chillhop, sunday, lazy, tenor-sax, piano, upright-bass, vinyl, warm
- 76 BPM · Eb major · 4/4 · 2:58 · -16.0 LUFS integrated (MP3 -16.2), peak -2.8 dBFS (MP3 true peak -3.0), 0 clipped samples, LRA 5.2 LU
- One line: A lazy Sunday afternoon with nowhere to be and nothing to do.
- Share: see share-url.txt

## How it differs from earlier songs
- First Lofi Luna song in Eb major; 76 BPM not used in this series yet.
- First tenor sax lead; soft piano block chords (no Rhodes), low string pad, upright bass in a two-feel with walk-ups, soft kit.
- Harmony: Ebmaj9 – Cm9 – Abmaj9 – Db9 (back-door chord) then Gm9 – C7b9 – Fm9 – Bb13; B section borrows Abm9 and uses E9 as a stand-in for Bb7 sliding down to Ebmaj9.

## Arrangement
- Intro (1-4): Abmaj9 – Abm9 – Gm9 – Bb13, hook tease (G–Bb–D) in bars 3-4.
- A (5-20): hook Eb–G–D5 (reach up to the major 7th, sigh down), answer climbs to F5 then falls through C7b9 (F–E–Db–Bb–G); hook again; low tag ending on Bb3.
- B (21-36): parts +10 velocity, lead +6, 16th hats; lines start on Eb5 and peak at G5 the second time.
- A' (37-52): drums drop to hats for 2 bars, hook and answer twice. Outro (53-56): Fm9 – Bb13 – Ebmaj9, last quiet hook, G–Bb–D held, 3.5 s fade.

## Drafts (3 ideas, all rendered and checked)
Checks: section RMS, LUFS/LRA, band energy, spectrogram, lead-only vs mix level, lead line per bar, repeated notes, chord top-voice motion.
1. **Slow Sunday** — 76 BPM Eb major, tenor sax / soft piano / string pad / upright two-feel / soft kit.
   - Hook: Eb–G then a lazy leap to D5 and a sigh back down; easy to hum, answer phrase falls nicely through the C7b9 notes. 3% repeated notes.
   - Harmony: richest set: back-door Db9, C7b9 → Fm9, borrowed Abm9, E9 tritone stand-in; top voice moves 1.7 st per bar (smooth).
   - Structure: full Intro/A/B/A'/Outro, 3:00, but B was no louder than A (-36.2 vs -36.5 dB) and bar 29 hit Eb5 three times.
   - Groove: laid-back 76 with heavy swing (34 ticks), soft kit, two-feel bass; good head-nod, very relaxed.
   - Low end: very full (bass 84%) and clean; but the sax sat 12 dB under the mix (buried) and its reedy tone has a 1.8 kHz centroid.
   - Style fit: cozy, warm, jazzy; new key, new lead. **Picked.**
2. **Late Train** — 82 BPM G minor, vibraphone / clean guitar chops / halo pad / finger bass syncopated / boom-bap kit.
   - Hook: bouncy short-short-long vibes figure with a pickup into each bar; catchy.
   - Harmony: Gm9 – Ebmaj7#11 – Cm9 – D7#9 loop, Am7b5 – D7b13 turn; top voice 1.3 st per bar.
   - Structure: full, 2:47; tag bar 19 got stuck on Eb4 four times in a row.
   - Groove: busiest (1078 drum hits, 301 bass notes), boom-bap.
   - Low end: weakest: vibes swamped the mix (lead only 1 dB under the full mix), bass only 27%, low-mids crowded (36%), vibes heard an octave up around 1 kHz.
   - Style fit: more city-night beat tape than Lofi Luna. Not picked.
3. **Dim Lights** — 72 BPM D minor, muted trumpet / harp arps / choir pad / upright long notes / half-time kit.
   - Hook: A3–D–F climb to E, moody; fine but less memorable.
   - Harmony: Dm9 – Bbmaj9 – Gm9 – A7b9, Em7b5 – A7b13, Neapolitan Ebmaj7#11 at the end of B; top voice 2.0 st per bar.
   - Structure: full but longest and slowest (3:10), half-time feel drags a little.
   - Groove: half-time kit, sparse upright; sleepy.
   - Low end: full (bass 81%) but the muted trumpet was the brightest lead (centroid 2.1 kHz, air 0.8%), harp arps busy up top; lead 12 dB under mix.
   - Style fit: late-night minor mood again (many recent songs were minor). Not picked.

## Revisions (Slow Sunday)
- r1: new B3 line (Bb–C–Eb–G5 then down, no repeats), intro tease changed to G–Bb–D (chord tones on Gm9/Bb13);
  lead volume 112 → 127, lead velocity +8, piano 70 → 62, bass 104 → 100; B parts +10 velocity, B lead +6.
  Result: lead -12.4 → -8.4 dB vs mix, B +1.9 dB over A, repeated notes 3% → 2%.
- r2: pulled the bed down under the sax: piano 62 → 58, pad 30 → 27, bass 100 → 90, kit 86 → 82. Result: lead -7.0 dB vs mix (clear, still sits inside the mix).
- Master check 1 (hs -2 dB, LP 9.5 kHz): presence 2-6 kHz at 8.4% — sax too reedy. Added a presence dip arg to post.py.
- Master final: sine sub (< 110 Hz, -12 dB) + 28 Hz high-pass, -3 dB at 350 Hz, -5 dB dip at 2.8 kHz, high shelf -3 dB @5 kHz, 8 kHz low-pass,
  +6 dB into limiter, vinyl hiss + crackle, 3.5 s fade, linear loudnorm -16 LUFS.
- Final bands: sub 6.0%, bass 78.8%, low-mid 3.6%, mid 8.3%, presence 3.3%, air 0.0% (centroid 297 Hz). Spectrogram (final_spec.png): sax line at 300-700 Hz,
  everything above 3 kHz 35-40 dB+ down; no harsh highs.
- Sections: Intro -23.0, A -18.2, B -16.6, A' -18.1, Outro -22.5 dB RMS.
- MIDI: every note_on has a note_off, longest note 1880 ticks (pad), no stuck notes. Lead range G3–G5 (below C6).
- Rebuild: `npm i playwright` → `python3 compose.py d1 2` → `node render_raw.mjs d1_r2` → `python3 post.py d1_r2 out.wav -12 -3 8000 3.5 -3 0 6 -5`.
