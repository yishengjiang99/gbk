# Umber Mountain King — Iteration Log (Juniper Blue)

**Source classic:** *In the Hall of the Mountain King* — Edvard Grieg, *Peer Gynt* Op. 23 (1875) / *Peer Gynt Suite No. 1* Op. 46 (1888). Public domain.
**Cadence:** 3 daily iterations (Day 1 = 2026-12-29, Day 2 = 2026-12-30, Day 3 = 2026-12-31 publish via `artist-publish.mjs`).

---

## Day 1 — 2026-12-29 (Iteration 1 of 3) — not published

### Why this classic
- Fresh vs. the last two reworks: Satie *Gymnopédie No. 1* (4/4 cool swing, Bb major, trombone) and *Greensleeves* (3/4 Dorian waltz, C minor, tenor). Grieg is a Romantic-era orchestral piece, the groove is straight-8th soul-jazz, the key is B minor, the lead is baritone sax at 112 BPM.
- The theme is one of the most recognizable melodies in the public domain and is *already* an eighth-note ostinato — a natural boogaloo riff (Ellington recorded his own *Peer Gynt* jazz suite in 1960, so the idea has a jazz lineage; our arrangement and changes are original).
- Feedback (`artist-feedback.mjs pull`): top songs = Indigo Lantern Walk (5★, Bb major 168 BPM, 97 s), Flintlock Alley; bottom = Ironwood Run (171.8 s, hook at 151.8 s), Cedar Switch. Lessons applied: hook in the first seconds (bass riff at 0 s, lead 4.3 s), ~2-minute length, no long wait for the theme. 0 rejected songs.

### Drafts (all rendered with `scripts/artist-render.ts --artist juniperblue`, scored by `artist-drafts.mjs pick`)
| Draft | Concept | Score | Warnings | Centroid | Low band | Duration | Motif (rec / lit / var / unrel) |
|---|---|---|---|---|---|---|---|
| **d1** | Minor soul-jazz boogaloo, 112 BPM straight, B minor — Bari Sax, Rhodes, Jazz Guitar, Fingered Bass, Kit | **100** | none | 1603 Hz | 0.605 | 125.0 s | 0.70 / 0.48 / 0.32 / 0.20 |
| d2 | Hard-bop two-horn swing, 160 BPM, A minor — French Horn, Trombone, Piano, Upright, Ride kit | 99.7 | texture (density contrast 0.46, track range 1) | 770 Hz | 0.898 | 112.4 s | 0.41 / 0.14 / 0.55 / 0.31 |
| d3 | Dark minor bossa nova, 132 BPM, B minor — Clarinet, Nylon Guitar, Rhodes, Upright, Bossa kit | 100 | none | 1061 Hz | 0.798 | 113.9 s | 0.70 / 0.37 / 0.41 / 0.22 |

All three: 0 % note-time ≥ C5, -16 LUFS, true peak -2.3 to -4.5 dBTP, 0 hard fails.

**Why d1 won:** tied with d3 at 100 and won the tie-break (earlier draft); musically it is also the strongest foundation —
the bass riff *is* Grieg's ostinato so the hook is heard at 0 s, the boogaloo pocket gives the march real forward motion,
and baritone sax is the warmest, most distinctive lead colour we have not used on a classic rework. d3's bossa was lovely but
gentler and closer to earlier Juniper bossa songs; d2 lacked section contrast (texture warning). Its one weakness was
brightness (1603 Hz, only 47 Hz under the ceiling) and a 0.48 literal share — both targeted in the deepening pass.

### Day 1 deepening pass (r1 → `project.json`, `umber_mountain_king.mid`, logged in `drafts.json` revisions)
1. **New out-head A2 (bars 43–46):** Grieg's answer shifted down a half step (`E-C-E → D#-B-D#`) over `C9#11 → B7b9`, then the ostinato sequenced into **E minor** over `Em9`, closing `A13 → C#7alt` into the F#-minor bridge — a true Grieg-style sequence with fresh ii-V / tritone-sub harmony.
2. **New out-head A3 climax (bars 51–54):** displaced entry, sixteenth turn into the answer, peak on B4 over `GMaj7#11`, cadence `C#m7b5 → F#7alt → Bm6`.
3. **Stop-time send-off:** first 2 bars of the bari solo are band hits on beat 1 (Rhodes, guitar, bass, kick + crash) with the bari soloing through the gap.
4. **Grieg crescendo:** out-head lead velocity climbs 84 → 88 → 92 → 96; head lead contour widened (velocity SD 7.2 → 8.7, range 41 → 58).
5. **Intro:** bar 2 harmony now `F#7alt → C9#11` with guitar answer hits under the bass riff.
6. **Brightness:** stem test (muting each track and re-rendering) showed drums add ~330 Hz and bari ~230 Hz of centroid. Hats/snare/open-hat velocities -22, bari phrase velocities -5 with CC7 118 → 124 (softer, darker sax layer at the same level). No notes moved.

### Day 1 gate (`artist-gate.mjs --artist juniperblue`, r1 render) → `gate-report.json`
- **PASS — score 100/100**, 0 hard fails, 0 warnings
- Duration 125.0 s · intro 0 s / lead entry 4.3 s
- Register 0.0 % ≥ C5, 10.5 % < C3, median pitch 57, max 71 (B4)
- Motif: recurrence 0.56, literal 0.16 (was 0.48), varied 0.60 (was 0.32), unrelated 0.24
- Texture: density contrast 1.03, active-track range 2, velocity contrast 12.0, 13 sections
- Dynamics: bari velocity SD 8.7, range 58
- Loudness -16.0 LUFS, true peak -2.4 dBTP
- Low band 0.578 (floor 0.40), sub share 0.077 · **centroid 1547 Hz** (ceiling 1650; d1 was 1603)

### Critique (honest listen-through notes)
- The theme reads instantly, but the head is still very eighth-note-dense — the bari never breathes in A1/A3. Needs longer notes / rests at phrase ends and more swing-inflected articulation (ghosted notes, falls).
- Brightness margin (~100 Hz) is still the thinnest metric; the straight 8th hats are the cause.
- Rhodes comp is generic random-pattern boogaloo; it should lock with a written bass/kick figure and leave space for the lead.
- The bari solo is only 8 bars (stop-time + 6) — the arc ends just as it starts building; the Rhodes solo has no build either.
- The guide-tone guitar counterline in the out-head is functional but plain; a real written countermelody (or a second-horn-style riff) would lift the final return.
- Bass "boog" riff is the same every bar outside the ostinato sections — needs written fills into section downbeats.

### Day 2 plan (2026-12-30)
1. Re-phrase the head: add breaths and long tones at bar 4 of each A, ghost notes and short falls; keep pitches of the theme intact.
2. Darken the kit: ride/half-open hat on bars with Rhodes solo, cross-stick backbeat in the B section; target centroid ≤ 1450 Hz.
3. Write a hand-composed Rhodes left-hand/guitar riff that locks with a written bass line (with fills into each section) instead of random comp patterns.
4. Extend the bari solo to a full 16-bar chorus (cut breakdown to 2 bars or tighten elsewhere to keep ≤ ~2:15) and give it a real arc (low/sparse → peak on B4 → hook quote).
5. Replace the out-head guide tones with a written guitar/Rhodes countermelody and a Grieg-style accelerating "shout" tag before the coda (rhythmic, not faster tempo).
6. Re-run precheck → render → `artist-drafts.mjs revise --name r2` → `artist-gate.mjs`; push Day 2. Day 3: final polish + publish.

---

## Day 2 — 2026-12-30 (Iteration 2 of 3) — not published

### Changes (r2 → `compose_r2.py`, `project.json`, `umber_mountain_king.mid`)
1. **Head phrasing:** retained Grieg's theme pitches; added breaths between statements, held cadences at the end of each A phrase, detached ghost notes and short descending falls. Guitar answers two of the opening-head breaths. Lead velocity SD is now 11.3.
2. **Darker kit:** softer closed hats and snare, fewer crash cymbals, low-tom fills. Rhodes-solo bars use ride, adding half-open hat and snare as the solo builds; the F#-minor B sections use a cross-stick backbeat. Brightness changed through the drum pattern, velocities and track level only.
3. **Locked accompaniment:** replaced random comping with written chord-specific Rhodes left-hand triads, guitar dyads and a two-bar bass riff, all locked to the kick. Every main section ends with a written bass fill into the next downbeat.
4. **Solos:** new 16-bar hand-written bari chorus over the full head changes: low/sparse bars 1–4, developing middle register, climb through F# minor to **B4** in solo bar 12 (song bar 30), then the hook quote in bars 31–32 and a cadence. Rewrote the 8-bar Rhodes solo to grow from spaced low phrases into continuous lines peaking on B4. Second voices mostly lay out during solos, with only brief replies in gaps.
5. **Out-head and ending:** replaced guide tones with alternating written countermelodies (guitar, Rhodes, guitar). Added a two-bar full-band shout tag whose rhythm accelerates from quarters to eighths to sixteenths at the same 112 BPM, followed by a short band rest and a quiet coda.
6. **Form:** 56 → 60 bars. Breakdown shortened from 4 to 2 bars; the repeated Out B was removed to keep the length within about 2:15. Intro and breakdown are sparser. 16 sections recorded in `project.meta.sections`; all 5 tracks have notes. Optional trading fours was left out to preserve both complete solos within the time limit.

Feedback pulled again: top songs remain Indigo Lantern Walk (5★), Flintlock Alley and Lantern Orchard; bottom songs are Ironwood Run and Cedar Switch; no rejected songs. Kept the early hook (bass at 0 s, bari at 4.3 s) and a duration just over two minutes.

### Critique
- The head has noticeably more room to breathe, and holding the cadences gives the theme a better question-and-answer shape. Some 32nd-note fall fragments are very quick; check by ear on Day 3 that they sound like falls rather than accidental blips.
- The overall arrangement has a clearer arc. The Rhodes solo is still the quietest main section (−19.2 dB RMS versus about −18 dB in the heads), so its balance should be checked against stems.
- The shout tag is the brightest two bars of the song, which is appropriate for the climax but should not rise further.
- Removing Out B makes room for the longer bari solo and shout tag; the F#-minor material still appears in the opening head and both solos.
- Motif recurrence fell from 0.56 to 0.47 and unrelated share rose from 0.24 to 0.40, both still within the gate targets. The main theme remains clearly present.

### Day 2 gate (`artist-gate.mjs --artist juniperblue`, r2 render) → `gate-report.json`
- **PASS — score 100/100**, 0 hard fails, 0 warnings. Revision r2 logged in `drafts.json` against r1.
- Duration **133.3 s** (2:13.3) · lead entry 4.3 s
- Register **0.0 % ≥ C5**, 15.4 % < C3, median pitch 58, max 71 (B4); bass range E2–F#3
- Motif: recurrence 0.47, literal 0.08, varied 0.52, unrelated 0.40
- Texture: density contrast 1.23, active-track range 2, velocity contrast 20.8, 16 sections
- Dynamics: bari velocity SD **11.3**, range 61
- Loudness **−16.0 LUFS**, true peak **−1.3 dBTP**
- Low band **0.615** (floor 0.40), sub share 0.051 · **centroid 1266 Hz** (Day 1: 1547 Hz; Day 2 target ≤ ~1450 Hz)

### Day 3 plan (2026-12-31)
1. Fetch the current artist prompt from GitHub and pull fresh feedback.
2. Check **tone and stem LUFS balance** using only gbk's renderer: measure individual stems, make sure the Rhodes solo and out-head guitar/Rhodes countermelodies are audible, keep the bass forward, and confirm the quiet ghost notes and falls work. Adjust track levels or velocities as needed.
3. Final polish of transitions, especially Out A2 → Out A3, the shout tag into the coda, and the final chord; keep centroid ≤ 1450 Hz and duration ≤ ~2:15.
4. Precheck → render with `artist-render.ts --artist juniperblue` → log revision r3 → run the gate with 0 hard fails.
5. If the gate passes, publish as **juniperblue** via `scripts/artist-publish.mjs`, commit and push the final revision, and update state.


---

## Day 3 — 2026-12-31 (Iteration 3 of 3) — published

Fetched the current artist prompt from GitHub and pulled fresh feedback. Top songs remain Indigo Lantern Walk (5★), Flintlock Alley and Lantern Orchard; bottom songs are Ironwood Run and Cedar Switch; 0 rejected songs. Kept the early hook and the roughly two-minute length.

### Per-section stem LUFS
Each stem was rendered solo with the other tracks muted, using gbk's scripts/artist-render.ts, and measured per section with ffmpeg ebur128. The renderer's reported whole-file normalization gain was subtracted so the stems are comparable. Dashes mean the track is silent or only a faint tail remains.

**Day 2 (r2):**

| Section | Baritone Sax | Rhodes | Jazz Guitar | Fingered Bass | Drum Kit |
|---| ---: | ---: | ---: | ---: | ---: |
| Intro | — | — | -51.0 | -33.3 | -41.9 |
| Head A1 | -35.0 | -55.6 | -52.7 | -33.5 | -41.2 |
| Head A2 | -34.7 | -55.3 | -51.8 | -33.5 | -40.3 |
| Head B | -35.8 | -55.5 | — | -33.5 | -41.7 |
| Head A3 | -34.4 | -54.6 | -51.7 | -33.0 | -39.7 |
| Bari Solo 1 | -37.7 | -55.7 | — | -34.0 | -41.4 |
| Bari Solo 2 | -35.4 | -55.5 | -49.6 | -33.6 | -41.2 |
| Bari Solo 3 | -33.1 | -54.4 | — | -32.9 | -42.7 |
| Bari Solo 4 | -33.9 | -54.3 | -51.7 | -32.7 | -39.5 |
| Rhodes Solo | -40.2 | -49.9 | -51.7 | -33.2 | -40.4 |
| Breakdown | -38.3 | — | — | -33.2 | -43.1 |
| Out A1 | -34.2 | -55.0 | -47.3 | -33.3 | -39.8 |
| Out A2 | -33.7 | -52.0 | -51.6 | -33.3 | -39.9 |
| Out A3 | -32.8 | -53.8 | -45.9 | -32.5 | -39.4 |
| Shout Tag | -32.5 | -50.8 | -46.1 | -33.2 | -38.7 |
| Coda | -37.9 | -58.0 | — | -36.8 | -45.4 |
| Overall | -34.4 | -53.4 | -48.6 | -33.2 | -40.2 |

**Day 3 (r3):**

| Section | Baritone Sax | Rhodes | Jazz Guitar | Fingered Bass | Drum Kit |
|---| ---: | ---: | ---: | ---: | ---: |
| Intro | — | — | -43.6 | -38.6 | -44.6 |
| Head A1 | -37.1 | -45.2 | -45.7 | -38.9 | -43.8 |
| Head A2 | -36.9 | -44.9 | -44.7 | -38.8 | -43.0 |
| Head B | -37.9 | -45.2 | -61.7 | -38.9 | -44.4 |
| Head A3 | -36.4 | -44.2 | -44.7 | -38.3 | -42.4 |
| Bari Solo 1 | -39.2 | -45.4 | — | -39.3 | -44.0 |
| Bari Solo 2 | -37.6 | -45.2 | -42.9 | -39.0 | -43.9 |
| Bari Solo 3 | -35.5 | -44.0 | — | -38.2 | -45.4 |
| Bari Solo 4 | -36.1 | -43.9 | -44.8 | -38.1 | -42.2 |
| Rhodes Solo | -44.4 | -38.5 | -46.7 | -39.6 | -43.1 |
| Breakdown | -40.4 | — | — | -38.5 | -45.8 |
| Out A1 | -36.3 | -44.6 | -40.5 | -38.7 | -42.5 |
| Out A2 | -35.9 | -40.8 | -44.4 | -38.7 | -42.6 |
| Out A3 | -35.0 | -43.4 | -39.1 | -37.9 | -42.1 |
| Shout Tag | -35.5 | -41.7 | -40.1 | -38.7 | -41.4 |
| Coda | -40.0 | -46.3 | — | -42.3 | -48.1 |
| Overall | -36.6 | -42.6 | -41.9 | -38.7 | -42.9 |

### Critique
- In r2 the bass was louder than the bari overall, and the Rhodes and guitar sat 19.0 and 14.2 LU below the lead. The harmony and the out-head countermelodies were effectively buried; the Rhodes solo was 16.7 LU below the bass in its own section.
- After rebalancing, the bari is the loudest voice in every head, bari-solo section and the coda. The bass sits just under it, the Rhodes leads its own solo, and the guitar and Rhodes out-head countermelodies are audible without competing with the lead.
- Lowering the bass reduced the low-band share from 0.615 to 0.511, still comfortably above the 0.40 floor. The presence share rose slightly (0.059 to 0.080) as the other instruments came forward, while the centroid fell slightly.
- Lead velocity SD fell from 11.3 to 9.8 because the loudest upper and shout-tag notes were softened and the quietest ghosts and falls were lifted; it remains well above 6. Motif recurrence improved from 0.47 to 0.49; unrelated share stayed at 0.40.
- Checks today were based on note data, stem measurements and the gate; no separate listening pass was possible here.

### Changes (r3 → compose_r3.py, project.json, umber_mountain_king.mid)
1. **Mix:** track volumes (CC7) Bari 124 → 110, Rhodes 70 → 127, Jazz Guitar 64 → 95, Bass 101 → 74, Drums 82 → 70.
2. **Tone:** kept the already warm baritone sax, tine Rhodes, jazz guitar and fingered bass patches. Softened bari notes at or above G4, and the shout tag. Lowered hi-hat and ride velocities by 3 and crash velocities by 10, and shortened the crashes. No pitched notes were moved to change brightness.
3. **Features:** lifted the Rhodes solo melody and out-head countermelody, softened the Rhodes left hand, lowered bass and bari replies under the Rhodes solo, and lengthened guitar comping dyads.
4. **Articulation:** made bari falls longer and connected (sixteenths after long notes, eighth-note triplets on short ones) and slightly lifted and lengthened the ghost notes.
5. **Transitions:** Out A2 now releases Rhodes and guitar just before Out A3, with a graded low-tom crescendo into bar 53. All pitched parts stop cleanly for the band rest before the coda. The final Bm6 is a gently rolled Rhodes chord, and bari, bass and Rhodes release together over the B2 pedal.

### Day 3 gate (artist-gate.mjs --artist juniperblue, final song.mp3) → gate-report.json
- **PASS — score 100/100**, 0 hard fails, 0 warnings. Revision r3 logged in drafts.json against r2.
- Duration 133.3 s · lead entry 4.3 s
- Register 0.0 % ≥ C5, 15.2 % < C3, median pitch 58; lead max B4; bass E2–F#3, coda pedal B2
- Motif: recurrence 0.49, literal 0.08, varied 0.52, unrelated 0.4
- Texture: density contrast 1.22, active-track range 2, 16 sections
- Dynamics: bari velocity SD 9.8, range 54
- Loudness **-16.3 LUFS**, true peak **-1.5 dBTP** (WAV render: −16.0 LUFS, −1.2 dBTP)
- Low band 0.511, sub share 0.061 · **centroid 1248 Hz** (ceiling 1650 Hz)

### Publication
- **Published URL:** https://compose.grepawk.com/s/umber-mountain-king-epzeqrxk
- **Artist account:** juniperblue, via scripts/artist-publish.mjs; includes the MIDI (5 tracks, all with notes).
- **Source Classic Credit:** In the Hall of the Mountain King — Edvard Grieg, Peer Gynt, Op. 23 (1875), public domain.
