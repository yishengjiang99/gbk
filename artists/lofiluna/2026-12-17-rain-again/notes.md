# Rain Again — Lofi Luna
- Title: **Rain Again** · Artist: Lofi Luna (@lofiluna) · Label: `lofi`
- Tags: lofi, chill, study, chillhop, rain, rainy-day, viola, marimba, upright-bass, cozy
- One line: Rain taps on the window while you stay in and take it slow.
- 80 BPM · A minor · 4/4 · 2:51 · WAV -16.0 LUFS (gbk master), MP3 -16.3 LUFS, true peak -1.4 dBTP, 0 clipped samples, LRA 3.8 LU
- Share (public): https://compose.grepawk.com/s/rain-again-mcwzwv86

## How it differs from earlier songs
- First Lofi Luna song in A minor; 80 BPM. First viola lead, first marimba comp, first bassoon (counter line in the last A only).
- Upright bass walks all the way through; rim-click kit (real snare in B). Moody but gentle, after three major-key songs in a row.
- New pipeline (gbk repo, Dec 16): every draft rendered and mastered by gbk's own engine (`scripts/artist-render.ts`),
  drafts picked by the gate (`scripts/artist-drafts.mjs`), published only through `scripts/artist-publish.mjs`.
  No hand mastering any more (no sub layer, loudnorm, EQ or vinyl noise of our own). Soft tops now come from per-track
  gbk voice patches (SF2 low-pass `filterCutoff`) on the bright parts: viola 2.6 kHz, marimba 2.4 kHz, bassoon 2.0 kHz, pad 1.8 kHz.

## Arrangement
- Intro (1-4): Fmaj9 – Am9 – Dm9 – E7b13; marimba + pad, viola plays the first bar of the hook in bar 2 (lead in at 3.0 s), bass from bar 4, no drums.
- A (5-20): hook A–C–E, D–C–B; answer a step lower over Cmaj9; hook with a turn; tag falls to C4.
- B (21-36): Dm9 – G13 – Cmaj9 – Fmaj9 – Bm7b5 – E7b9 – Am9 – E7alt; louder, marimba arp pattern changes, real snare; peak climb C–D–E–F5 at bar 29.
- A' (37-52): drums drop to hats for 2 bars; hook with passing tones, answer with a turn, hook an 8th late; bassoon counter line under it.
- Outro (53-56): kit thins to kick + hats, last quiet hook, ends on G–C–E over A.

## Drafts (3 ideas, all rendered with gbk artist-render and gated)
Checks per draft: gate (register, hook returns, texture, intro, dynamics, LUFS/true peak, low band, brightness), band energy,
section RMS, lead-only vs full-mix level (lead stem rendered separately), lead line per bar, repeated notes, chord top-voice motion, MIDI note-offs.
1. **Long Walk** — 86 BPM F major, trombone / jazz guitar strums / warm pad / fingered bass two-feel (walking in B) / soft kit / e-piano answers.
   - Hook: C–F–A rising to a held A, then a Bb–A–F–C# sigh over A7b13. The most singable of the three.
   - Harmony: richest: A7b13 (pulls to Dm9), F13 → Bbmaj9 → Bbm9 (borrowed minor, the Ab colour), Gb9 sliding into Fmaj9 in B. Smoothest chord top voice (1.05 semitones per bar).
   - Structure: full form, 2:39, hook in at 3.1 s, varied returns (turn, passing tones, late entry), e-piano answers in A'.
   - Groove: bouncy 86, soft kit, two-feel into a walk in B; good head nod, close to our best-liked song (Day Off).
   - Low end: **gate hard fail**: low band 0.40 (needs 0.60). The trombone sat only 2.5 dB under the full mix and the 500 Hz–2 kHz band took 44% of the energy: honky, brass-heavy, thin bottom.
   - Style fit: warm and upbeat, but the mix balance was wrong. Not picked.
2. **Rain Again** — 80 BPM A minor, viola / marimba arps / halo pad / upright walking bass / rim kit / bassoon counter line.
   - Hook: A–C–E then D–C–B falling: simple, easy to hum, a little plain; strong returns (motif recurrence 0.57).
   - Harmony: minor ii–V colours (Bm7b5 – E7alt, E7b9), Fmaj7#11, G13; marimba arps jump more (2.3 semitones per bar top voice) but stay under E5.
   - Structure: full form, 2:51; B lifts to F5 once.
   - Groove: steady walking upright + rim kit at 80, light swing; calm study feel.
   - Low end: fullest (low band 0.83, centroid 949 Hz, almost nothing above 2 kHz), but the viola was about 10 dB under the full mix (buried) and the intro had every part at once (texture range only 1).
   - Style fit: rainy-window lofi, which is Lofi Luna's own bio. **Picked** (the only draft with no hard fails, gate score 100).
3. **Back Road** — 88 BPM G major, harmonica / steel guitar strums / synth strings / syncopated fingered bass / boom-bap kit / clean guitar answers.
   - Hook: B–A–B–D neighbour-note figure: catchy, but the most repeated (motif 0.59) and a bit busy.
   - Harmony: Cmaj9 – Bm9 – Am9 – D13 | Gmaj9 – E7b9 – Am9 – D7b9, Cm9 borrowed in B. Nice but more common.
   - Structure: full form, 2:36.
   - Groove: busiest (1066 drum hits, 299 bass notes); boom-bap at 88 is more road trip than study.
   - Low end: low band 0.65 was fine, but **gate hard fail on brightness**: centroid 1681 Hz (limit 1550): harmonica reed, steel strings and hats.
   - Style fit: too bright and country-ish for Lofi Luna. Not picked.

## Revisions (Rain Again)
- r1: lead volume 116 → 127 and lead velocity +8; marimba 62 → 54, pad 28 → 24, bass 106 → 100, kit 84 → 80;
  intro without drums and bass only from bar 4 (fewer parts at the start).
  Result: lead -9.8 → -6.0 dB vs the full mix in A (clear, still inside the mix); texture range 1 → 2, density contrast 0.77 → 0.93;
  low band 0.83 → 0.73 (less boomy, still well over 0.60); centroid 949 → 1005 Hz.
- r2: repeated same-note stutters in the lead and the bassoon are now tied (bar 46/48 of the late hook return, bar 6 pickup). Gate still 100;
  motif recurrence 0.55, literal 0.37, varied 0.44.
- Before/after numbers are logged in drafts.json (artist-drafts revise r1, r2).

## Final checks
- Gate (artist-publish): PASS, score 100. Register 5.8% of note-time at/above C5 (limit 12), lead median A4, max F5; low band 0.73; centroid 1008 Hz;
  -16.3 LUFS / -1.4 dBTP on the MP3; lead velocity sd 8.6; intro 3.0 s.
- Bands (final WAV): sub <60 Hz 3.6%, 60-250 Hz 73.4%, 250-500 Hz 12.4%, 500 Hz-2 kHz 9.9%, 2-4 kHz 0.8%, above 4 kHz 0.03% (-35 dB). No harsh highs (final_spec.png).
- Sections RMS (final): Intro -26.9 (sparse, no drums), A -17.5, B -17.2, A' -17.3, Outro -20.4 dB.
- MIDI: every note_on has a note_off, longest note 1880 ticks (pad), no stuck notes. Ranges: viola G3–F5, marimba D3–E5, pad F3–E4, bassoon G3–F4, bass B1–G3.

## Rebuild
`ln -s ../2026-12-09-warm-socks/node_modules` (playwright) → `python3 compose.py d2 2` → `node render_raw.mjs d2_r2` (GBK WebMCP tools in headless Chrome, saves project.json)
→ `./mkdraft.sh d2_r2` (gbk artist-render: song.wav + song.mp3) → publish with `scripts/artist-publish.mjs` from the gbk repo.
