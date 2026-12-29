# Umber Mountain King — Juniper Blue (Day 1 Plan)

- **Title:** Umber Mountain King
- **Slug:** `2026-12-29-umber-mountain-king`
- **Source Classic:** *In the Hall of the Mountain King* — Edvard Grieg, from the incidental music to Ibsen's *Peer Gynt*, Op. 23 (1875; also in *Peer Gynt Suite No. 1*, Op. 46, 1888). Public domain.
- **Genre:** minor soul-jazz boogaloo (straight 8ths, Blue Note / Lee Morgan "Sidewinder" lineage)
- **Key:** B minor (Grieg's original key) — B-section in F# minor (Grieg's own up-a-fifth sequence)
- **Time Signature & Tempo:** 4/4, 112 BPM straight 8ths
- **Instrumentation:** Baritone Sax (lead), Rhodes, Jazz Guitar, Fingered Electric Bass, Drum Kit
- **Planned Duration:** 56 bars × 4 beats × 60 / 112 BPM = **120.0 s** of notes (≥ 95 s plan, 90 s floor); render ≈ 125 s
- **Hook Arrival:** bass states Grieg's ostinato at **0.0 s**; baritone sax enters with the theme at bar 3 (**4.3 s**)

## Jazz Spin
Grieg's troll march is already a groove — an eighth-note ostinato that climbs, sequences and accelerates. Juniper Blue turns
it into a dark soul-jazz boogaloo: the fingered bass plays the ostinato as a riff in the intro and breakdown, the baritone
sax states the theme in its warm upper register (B3–B4), and the harmony is pure hard-bop/soul-jazz:
`Bm9 | C#7alt → C9#11 (tritone sub of F#7) | Bm9 | DMaj9 → F#7alt`. Grieg's `E#-C#-E# / E-C-E` answer becomes a
C#7alt → C9#11 tritone-sub cadence; the octave-leap bar becomes a `GMaj7#11` colour on the second A; the up-a-fifth
sequence becomes an F#-minor bridge with `G#7alt → G9#11`. Grieg's famous crescendo returns as a section-by-section lead
velocity climb in the out-head.

## The Hook (2 bars, B minor, eighth notes)
`B3 C#4 D4 E4 F#4 D4 F#4(q) | E#4 C#4 E#4(q) E4 C4 E4(q)` — over `Bm9 | C#7alt C9#11`

## Returns Table
| Bar | Section | Hook Return | Variation |
|---|---|---|---|
| 1 | Intro | Bass riff states the ostinato (B2–F#3) | none (statement in the bass) |
| 3 | Head A1 | First bari statement | none |
| 7 | Head A2 | Second A | ornament + fill (upper-neighbour G on the long F#, passing G into the answer, descending answer with space) + reharmonize (`GMaj7#11`) |
| 11 | Head B | Grieg's sequence up a fifth (F# minor, low octave) | shift + reharmonize (`F#m9 | G#7alt G9#11`) |
| 15 | Head A3 | Last head A | rhythmic displacement (an eighth late) + reharmonize (`GMaj7#11 → Em9 → C#m7b5 → F#7alt → Bm6`) |
| 21, 25 | Bari solo | Hand-written solo quotes ostinato cell | shift + fill |
| 30, 34 | Rhodes solo | Bari answers with hook fragments | fill (call and response) |
| 35 | Breakdown | Bass riff + bari fragments | shift (fragmented) |
| 39 | Out A1 | Full-band return | fill (sixteenth turns) + reharmonize (`Bm11 | C#7b9 C9#11 | GMaj7#11`) + guitar guide-tone countermelody |
| 43 | Out A2 | New in r1 | shift (answer down a half step over `C9#11 → B7b9`, ostinato sequenced into E minor over `Em9 → A13 → C#7alt`) |
| 47 | Out B | Sequence up a fifth | shift + ornament (turn figures) |
| 51 | Out A3 | Climax | rhythmic displacement + fill + B4 peak, tonic cadence |
| 55 | Coda | Final ostinato bar → long B3 | ornament (augmented ending) |

## Form & Texture Plan (56 bars)
| Section | Start Bar | Bars | Active tracks | Texture |
|---|---|---|---|---|
| Intro | 1 | 2 | Bass, Guitar, Drums | bass ostinato riff, guitar chops/answer |
| Head A1/A2 | 3 | 8 | all 5 | bari theme, Rhodes boogaloo comp, guitar 2&4 chops |
| Head B | 11 | 4 | Bari, Rhodes, Bass, Drums | guitar out, Rhodes sustains, bass in two, drums lighter (contrast) |
| Head A3 | 15 | 4 | all 5 | full groove returns |
| Bari Solo | 19 | 8 | all 5 | 2-bar stop-time send-off, then groove |
| Rhodes Solo | 27 | 8 | all 5 | Rhodes hand-written solo, bari answers in the gaps |
| Breakdown | 35 | 4 | Bass, Bari, Drums | bass feature (ostinato), bari fragments |
| Out Head | 39 | 16 | all 5 | guitar guide-tone countermelody (added part), lead crescendo |
| Coda | 55 | 2 | Bari, Rhodes, Bass, Drums | bass pedal B2, final hit |

## Register Plan (per track)
| Track | Program | Range | Median target |
|---|---|---|---|
| Baritone Sax (lead) | GM 67 | F#3–B4 (max 71) | ≈ E4 |
| Rhodes comp/solo | GM 4 | voicings E3–G4 (50–67), solo ≤ B4 | ≤ C4 |
| Jazz Guitar | GM 26 | chops / guide tones E3–E4 (52–64) | ≈ B3 |
| Fingered Bass | GM 33 | D2–E3 (riff B2–F#3), nothing below B1 | ≈ F#2 |
| Drum Kit | ch 10 | — | — |

Target: 0–5 % of note-time ≥ C5 (cap 12 %); centroid ≤ 1650 Hz; low band ≥ 0.40.

## Drafts (Day 1)
- **d1** — minor soul-jazz boogaloo, 112 BPM straight, B minor: Baritone Sax, Rhodes, Jazz Guitar, Fingered Bass, Kit (**winner**)
- **d2** — hard-bop two-horn swing, 160 BPM, A minor: French Horn, Trombone, Acoustic Piano, Upright Bass, Ride kit
- **d3** — dark minor bossa nova, 132 BPM, B minor: Clarinet, Nylon Guitar, Rhodes, Upright Bass, Bossa kit

All solos are hand-written in `compose_drafts.py` (`SOLO_LEAD`, `SOLO_2`).
