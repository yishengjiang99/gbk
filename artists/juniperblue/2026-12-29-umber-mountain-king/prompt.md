# Umber Mountain King — Juniper Blue (Day 2 Plan, r2)

- **Title:** Umber Mountain King
- **Slug:** `2026-12-29-umber-mountain-king`
- **Source Classic:** *In the Hall of the Mountain King* — Edvard Grieg, from the incidental music to Ibsen's *Peer Gynt*, Op. 23 (1875; also in *Peer Gynt Suite No. 1*, Op. 46, 1888). Public domain.
- **Genre:** minor soul-jazz boogaloo (straight 8ths)
- **Key:** B minor (Grieg's original key) — B-section in F# minor (Grieg's own up-a-fifth sequence)
- **Time Signature & Tempo:** 4/4, 112 BPM straight 8ths, constant throughout
- **Instrumentation:** Baritone Sax (lead), Rhodes, Jazz Guitar, Fingered Electric Bass, Drum Kit
- **Planned Duration:** 60 bars × 4 beats × 60 / 112 BPM = **128.6 s** of form; render ≈ 133.3 s (≤ ~2:15)
- **Hook Arrival:** bass states Grieg's ostinato at **0.0 s**; baritone sax enters with the theme at bar 3 (**4.3 s**)
- **Cadence:** 3 daily iterations; publish on Day 3 (2026-12-31).

## Jazz Spin
Grieg's troll march becomes a dark soul-jazz boogaloo. The fingered bass, Rhodes left hand, guitar and kick share one
written two-bar riff, with written bass fills into each new section. The harmony uses tritone substitutions and altered
dominants: `Bm9 | C#7alt → C9#11 | Bm9 | DMaj9 → F#7alt`, an F#-minor bridge, and an out-head sequence into E minor.
The Grieg crescendo returns as a rhythmic shout tag before a quiet coda.

## The Hook (2 bars, B minor)
`B3 C#4 D4 E4 F#4 D4 F#4(q) | F4 C#4 F4(q) E4 C4 E4(q)` — over `Bm9 | C#7alt C9#11`

## Returns Table
| Bar | Section | Hook Return | Variation |
|---|---|---|---|
| 1 | Intro | Bass states the ostinato | none (statement in the bass) |
| 3 | Head A1 | First bari statement | none |
| 7 | Head A2 | Second A | ornament (upper-neighbour G) + fill + reharmonize (`GMaj7#11`) |
| 11 | Head B | Grieg's sequence up a fifth | shift + reharmonize (`F#m9 | G#7alt G9#11`) |
| 15 | Head A3 | Last opening A | shift (rhythmic displacement) + reharmonize |
| 23–24, 31–32 | Bari solo | Rising cells, then a direct hook quote after the B4 peak | shift + fill |
| 39 | Rhodes solo | Rhodes quotes the ostinato | fill (continues upward) |
| 43–44 | Breakdown | Bass ostinato and bari fragment | shift (fragmented) |
| 45 | Out A1 | Full return with guitar countermelody | fill + reharmonize (`Bm11 | C#7b9 C9#11 | GMaj7#11`) |
| 49 | Out A2 | Answer down a half step, sequence into E minor; Rhodes countermelody | shift + reharmonize |
| 53 | Out A3 | Climax with guitar countermelody | shift (rhythmic displacement) + fill |
| 57 | Shout Tag | Rhythmic acceleration at the same tempo | shift (sequence) + reharmonize |
| 59 | Coda | Final quiet ostinato | ornament (soft long ending) |

## Form & Texture Plan (60 bars)
| Section | Start Bar | Bars | Active tracks | Texture |
|---|---|---|---|---|
| Intro | 1 | 2 | Bass, Drums; Guitar in bar 2 | bass ostinato, light cross-stick, guitar answer |
| Head A1 | 3 | 4 | all 5 | written locked riff; guitar reply in the final breath |
| Head A2 | 7 | 4 | all 5 | locked riff, varied response bar |
| Head B | 11 | 4 | Bari, Rhodes, Bass, Drums | cross-stick and ride, sparse Rhodes, guitar out |
| Head A3 | 15 | 4 | all 5 | full groove returns |
| Bari Solo 1 | 19 | 4 | Bari, Rhodes, Bass, Drums | stop-time, then sparse low solo |
| Bari Solo 2 | 23 | 4 | Bari, Rhodes, Bass, Drums; 2 Guitar replies | groove continues, guitar mostly out |
| Bari Solo 3 | 27 | 4 | Bari, Rhodes, Bass, Drums | cross-stick bridge, climbing solo |
| Bari Solo 4 | 31 | 4 | all 5 | hook quote, guitar returns lightly |
| Rhodes Solo | 35 | 8 | Rhodes, Bass, Drums; sparse Bari and Guitar | ride and half-open hat; solo builds |
| Breakdown | 43 | 2 | Bass, Drums; Bari fragment | bass ostinato feature |
| Out A1 | 45 | 4 | all 5 | guitar countermelody over Rhodes riff |
| Out A2 | 49 | 4 | all 5 | Rhodes countermelody over guitar riff |
| Out A3 | 53 | 4 | all 5 | climax, guitar countermelody, sparse Rhodes |
| Shout Tag | 57 | 2 | all 5 | quarters → eighths → sixteenths, band hits, final rest |
| Coda | 59 | 2 | Bari, Rhodes, Bass, Drums | quiet return, B2 pedal |

## Register Plan (per track)
| Track | Program | Range |
|---|---|---|
| Baritone Sax (lead) | GM 67 | F#3–B4 |
| Rhodes | GM 4 | E3–B4; left-hand triads E3–F#4 |
| Jazz Guitar | GM 26 | F#3–F#4 |
| Fingered Bass | GM 33 | E2–F#3; coda pedal B2 |
| Drum Kit | ch 10 | — |

Targets: 0–5 % of note-time ≥ C5 (cap 12 %); centroid ≤ ~1450 Hz (cap 1650 Hz); low band ≥ 0.40; lead velocity SD ≥ 6.

## Drafts (Day 1)
- **d1** — minor soul-jazz boogaloo, 112 BPM straight, B minor (**winner**)
- **d2** — hard-bop two-horn swing, 160 BPM, A minor
- **d3** — dark minor bossa nova, 132 BPM, B minor

All solos in r2 are hand-written in `compose_r2.py` (`BARI_SOLO`, `RHODES_SOLO`).
