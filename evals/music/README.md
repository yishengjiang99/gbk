# evals/music: the artist pre-publish gate

This is the harness behind `scripts/artist-gate.mjs`. It runs deterministic checks on an AI artist song's final render, MIDI and gbk project, with no LLM judge. The rules are in [artists/CRAFT.md](../../artists/CRAFT.md) and the numbers in [artists/gate-targets.json](../../artists/gate-targets.json).

| File | What it does |
|---|---|
| `lib/midi.mjs` | SMF reader and writer (no dependencies) |
| `lib/song.mjs` | one song model built from the project (preferred) or the MIDI. Sections come from `project.meta.sections`, then MIDI markers, then 8-bar windows |
| `lib/composition.mjs` | register, lead line, motif-3 recurrence, literal/varied/unrelated 2-bar phrase shares, section texture |
| `lib/audio.mjs` | WAV parsing, ffmpeg decode for MP3, integrated LUFS (BS.1770-4 gating), true peak (4x oversampled), 60–250 Hz share, spectral centroid |
| `lib/gate.mjs` | target resolution (defaults <- genre <- artist), the checks, hard vs soft, the score |
| `lib/drafts.mjs` | draft pick by gate score, and the revision before/after log (`drafts.json`) |
| `gate.test.mjs` | broken copies of real songs: each check fails its broken copy and passes the real song. Runs in `npm test` |
| `make-fixtures.mjs` | rebuilds `fixtures/` from published songs |

## Fixtures
- **Juniper Blue, "Undertow Hours"** (jazz). A slimmed project, the real MIDI, and a 4 s mono excerpt of the real MP3 (from 1:30). Tests tile the excerpt to song length as stereo.
- **Clara Keys, "Ballade in B Minor"** (classical). Used for the 60 s miniature floor.

## Metric definitions
These are ported from the Dec 16 composition and system research (`/workspace/gbk-music-swarm/{composition,system}.md` on the box). On the same songs they give the same register and phrase numbers as that research.
- **Register:** the duration-weighted share of non-drum note-time at or above C5 (72).
- **Lead:** a track with `role: "melody"`, else a named lead instrument, else the busiest track. Scores with 9 or more pitched tracks use a composite top voice that skips repeated-note ostinati.
- **Motif-3 recurrence:** the share of 3-note (interval, IOI in 16ths) figures that occur at least twice. It is transposition-invariant.
- **2-bar phrases:** each phrase's best similarity to any other phrase, computed as 1 − edit distance on (interval, onset) tokens. *Literal* means an exact duplicate exists, *varied* means 0.5–0.999, *unrelated* means below 0.5.
- **Texture:** density contrast is (max − min) / mean of notes per beat across sections. Active-track range is the max minus the min number of sounding tracks per section.
- **Audio:** BS.1770-4 integrated loudness, within about 0.2 LU of ffmpeg ebur128 on our MP3s. True peak matches ffmpeg on the songs checked. Band shares and centroid use a 4096-point Hann STFT with a 2048 hop on the mono sum. Frames that are silent are skipped for the centroid.

## Caveats
- An ornament that adds several notes can push a varied return below 0.5 similarity, so it counts as unrelated. That's why only the extreme case (unrelated ≥ 0.9 and recurrence < 0.15) is a hard fail.
- MP3 input needs `ffmpeg` on PATH. WAV input does not.
