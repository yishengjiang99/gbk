# 2026-12-17 Juniper Blue: Hornbeam Lydian (three drafts, two revisions)

Published: https://compose.grepawk.com/s/hornbeam-lydian-iz3sr2ux (public, label jazz, prompt shared, mp3 + MIDI).
E dorian modal swing with a Lydian bridge, 168 BPM, 112 bars, 163 s. French horn (bank 1 / 60 "Solo French Horn") lead,
vibraphone, piano, upright bass, jazz kit. Final gate: PASS 100 (register 1.7% >= C5, motif3 0.53, density contrast 0.78,
lowBand 0.524, centroid 1221 Hz, -16 LUFS, TP -1.1 dBTP on the 256k mp3).

Feedback leaned on (feedback.json): top songs are brisk (168 BPM) major/bright-key swing with the lead in at 0 s, and
Indigo Lantern Walk has Yisheng's 5 stars; 84% of plays skip before 10 s. So a 168 BPM swing tune with the hook pickup at 5.6 s.

## Drafts (all written by hand in jb.py notation; heads, returns and arrangement are composed, comping/bass/drums are rule-based)
- **d1 Lydian Porch** (picked): E dorian modal, 168, horn + vibes. Anticipated-A4 hook, Lydian planing bridge, vibes solo,
  bass/drums breakdown, horn/drum fours, out head with vibes pads and a final countermelody. Gate 100, feedback term 0.
  Weak spots: the generated vibes solo meandered in G3-E4 with overlapping motif statements; the intro was the second-densest
  section; the bass pedal sat on E1 (subShare 0.13).
- **d2 Deacon's Porchlight**: 12/8 soul-jazz gospel blues, Ab, 76, tenor + tonewheel organ + guitar chops. Good churchy hook
  (C5 cry over Ab13, Cb over Db9), but the generated tenor solo diluted the motif (motif3 0.22, warning) and organ block chords
  were static. Gate 99.04.
- **d3 Paper Lanterns Cha-Cha**: Latin jazz cha-cha, Bb, 112, low clarinet + Rhodes + tumbao + congas/guiro/cowbell. Clean
  syncopated hook and a mambo riff, but the percussion was 1-2 dB over the lead, the Rhodes inaudible (-57 dB stem) and every
  section had the same four parts (active-track range 1). Gate 100, feedback -0.9 (closest to the bottom song Cedar Switch) -> 99.1.

d1 won on the gate (100 vs 99.1 vs 99) and was also the strongest by ear: the most singable hook, the best form
(breakdown, fours, texture changes) and the freshest sound for Juniper (horn + vibes).

## Revisions
- **r1 (musical)**: a composed 32-bar vibes solo with an arc replaces the generated one (space + hook motif -> eighth lines with
  triplet turns -> bridge riff sequenced down by whole steps with 16th/triplet bursts -> E5 peak -> long E4). Sparse intro
  (hi-hat, cross-stick, two piano chords). Bass pedal riff and walking line lifted off E1 into A1-D3 (subShare 0.13 -> 0.04,
  clearer low end). Varied breakdown riff. Library fixes: comping no longer spills a pickup chord into the previous section, and
  chord rolls no longer cancel the swing.
- **r2 (mix)**: balanced by per-section LUFS of gbk stems. RMS had hidden the problem: the vibes were 4-10 dB louder than the horn.
  Now horn -35.8 LUFS in the head, bass -38.4, vibes solo -38.1, piano -46, drums -46..-51 (stem LUFS, unmastered).

## Lessons
- Solo French Horn (bank 1/60) is very hot: vol 51-64 sits with bass vol 70. Vibraphone (11) is also hot: vol 48-55.
- Balance with per-stem **LUFS per section** (ffmpeg ebur128 on stems), not RMS. Horn RMS read 4 dB over the vibes while the vibes
  were actually 5-10 dB louder.
- Notes below ~B1 (E1 = 41 Hz) count as sub, not lowBand. Keep bass pedals at E2 or higher, and walking lines above A1, for the gate and for clarity.
- MP3 at 256k added only 0.1 dB of true peak (-1.2 -> -1.1). The gate reads the mp3 when one is present.
- The generated solos are the weakest part of every draft. Compose solos by hand.

## Reproduce
`python3 d1.py` / `d2.py` / `d3.py` / `r1.py` / `r2.py` write drafts/<name>/{project.json,.mid}; `python3 r2.py .` writes the final
project.json + hornbeam_lydian.mid. Render with `node --import tsx/esm scripts/artist-render.ts <dir>`. Stems:
`node --import tsx/esm artists/juniperblue/2026-12-17-hornbeam-lydian/stems.ts <project.json>` (writes /tmp/jb-stem-*.wav).
Draft WAVs are not committed.
