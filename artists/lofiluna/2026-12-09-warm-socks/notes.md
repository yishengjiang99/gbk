# Warm Socks — Lofi Luna
- Title: **Warm Socks** · Artist: Lofi Luna · Label: `lofi`
- Tags: chill, study, chillhop, morning, cozy, nylon-guitar, rhodes, upright-bass, vinyl, warm
- 84 BPM · C major · 4/4 · 2:42 · -16.0 LUFS integrated (MP3 -16.2), peak -2.6 dBFS (MP3 -2.7), 0 clipped samples, LRA 4.5 LU
- One line: Warm feet, a hot cup, and a slow, easy morning at home.
- Share: see share-url.txt

## How it differs from earlier songs
- First Lofi Luna song in C major. 84 BPM last used Nov 7 (Bb major).
- First nylon guitar lead; first upright walking bass under a ii–V–I–VI loop; Rhodes "keys" comp; brush kit with a shaker only in B.
- Harmony: Dm9 – G13 – Cmaj9 – A7b9, then a borrowed Fm9 that slides by half steps into Em9 and A7b13.

## Arrangement
- Intro (1-4): Fmaj9 – Fm9 – Em9 – A7b13, hook tease in bars 3-4.
- A (5-20): hook, answer up to D5, hook again, low tag that settles on C#/C.
- B (21-36): all parts a bit louder (+1 dB), soft 16th shaker, lines start on C5 and reach E5.
- A' (37-52): drums drop to hats for 2 bars, hook and answer twice. Outro (53-56): Dm9 – G13 – Cmaj9, a last quiet hook, G–B–D held, 3.5 s fade.

## Drafts (3 ideas, all rendered and checked)
Checks: section RMS, LUFS/LRA, band energy, spectrogram, lead-only vs mix level, lead contour, repeated notes, chord top-voice motion.
1. **Warm Socks** — 84 BPM C major, nylon guitar / Rhodes / warm pad / upright walking bass / brush kit.
   - Hook: pickup E–G–A turn, the answer jumps up to D5; singable, but 11% repeated notes (snaps on the G13 and Em9 bars).
   - Harmony: richest of the three: ii–V–I–VI, borrowed Fm9 with half-step voice leading (Fm9 → Em9 → A7b13), E7b9 / D9 in B; top voice 1.9 st per bar.
   - Structure: full Intro/A/B/A'/Outro, 2:43, but the B section was no louder than A (-35.2 vs -35.1 dB) and the outro had no tune.
   - Groove: walking bass + brushes, gentle jazzy swing (30 ticks); nice head-nod.
   - Low end: very full (bass 80%), mid thin (2.3%); lead sat 9 dB under the mix (too quiet).
   - Style fit: cozy, warm, very Lofi Luna; new key and new lead. **Picked.**
2. **Wet Shoes** — 77 BPM G# minor, marimba / felt piano arps / warm pad / finger bass two-feel / rim kit.
   - Hook: 3-3-2 marimba figure, catchy and bouncy.
   - Harmony: i – VI – iv – V7b9 loop, A#m7b5 in B; top voice 1.5 st per bar.
   - Structure: full, longest (2:58), but the lead dropped to -10 dB under the mix in B.
   - Groove: rim kit, steady.
   - Low end: warm but crowded low-mids (21%): marimba and piano arps sit in the same range and blur.
   - Style fit: rainy minor mood again (many recent songs were minor). Not picked.
3. **Corner Store** — 88 BPM G major, accordion / muted guitar chops / organ bed / finger bass syncopated / boom-bap kit.
   - Hook: bouncy pickup D–F#–G figure.
   - Harmony: Imaj9 – iii – IV – iv (Cm9) loop, E7b9 and B7b9 in B; top voice 2.0 st per bar.
   - Structure: full but shortest (2:36).
   - Groove: busiest kit and bass (1079 drum hits, 301 bass notes).
   - Low end: full (bass 79%), but the accordion was the brightest lead (centroid 1.1 kHz, presence 9.7%) and still buried 19 dB under the mix.
   - Style fit: more street-cafe than Lofi Luna. Not picked.

## Revisions (Warm Socks)
- r1: rewrote the G13 bar of the hook (G–F–E–D–B) and the tag, all B lines (start on C5, reach E5), tease and new quiet outro hook;
  lead volume 100 → 120, bass 104 → 100, Rhodes 72 → 76; B parts +7 velocity and a soft shaker.
  Result: repeated notes 11% → 2%, lead -5.8 dB vs mix (clear), B +0.7 dB over A.
- r2: B parts +10 velocity, B lead +5. Result: B +1.3 dB over A before master.
- Master fix: loudnorm was falling back to its dynamic mode (it squashed B back to A's level), so post.py now adds +6 dB before the limiter;
  loudnorm then stays linear and B keeps its lift (A -17.7, B -16.7 dB RMS).
- Master: sine sub (< 110 Hz, -12 dB) + 28 Hz high-pass, -3 dB dip at 350 Hz, +1 dB at 1 kHz, high shelf -1 dB @5 kHz, 11 kHz low-pass,
  +6 dB into limiter, vinyl hiss + crackle, 3.5 s fade, linear loudnorm -16 LUFS.
- Final bands: sub 4.3%, bass 74.1%, low-mid 16.6%, mid 4.0%, presence 1.0%, air 0.1% (centroid 218 Hz). Spectrogram: lead line at 280-600 Hz,
  everything above 3 kHz 40 dB+ down; no harsh highs.
- Sections: Intro -23.6, A -17.7, B -16.7, A' -17.8, Outro -21.2 dB RMS.
- MIDI: every note_on has a note_off, longest note 1880 ticks (pad), no stuck notes. Lead range G3–E5 (below C6).
- Rebuild: `npm i playwright` → `python3 compose.py d1 2` → `node render_raw.mjs d1_r2` → `python3 post.py d1_r2 out.wav -12 -1 11000 3.5 -3 1 6`.
