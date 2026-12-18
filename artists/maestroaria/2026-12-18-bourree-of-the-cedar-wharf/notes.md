# Bourrée of the Cedar Wharf (2026-12-18)

Cinematic orchestral bourrée in G minor, 4/4, quarter = 112, 48 bars, 1:46. First bourrée in the catalogue. Idea: dockhands and lanterns on a cedar wharf at dusk. The hook is a quaver pickup D4, then G4 Bb4 A4 G4 D4 | Eb4 D4 C4 D4 A3.

Form: intro (2 bars, full low texture from the first bar) -> A (cellos with bassoons) -> A2 (horns, hook filled with passing quavers, bassoon an octave below, viola countermelody) -> B (B-flat major: low clarinet and violas, rocking cello quavers, harp, tuba) -> A3 (16 bars, low tutti: horns, cellos, violas, trombones an octave below; bassoon and clarinet countermelodies; contrabass octave drops) -> coda (hook fragment, long G major Picardy chord, fading timpani roll).
Instruments: bassoons, clarinets, horns, trombones, tuba, timpani, harp, violas, low strings, cellos, contrabasses. No piccolo, no high violins, no solo piano, no string quartet. All material is original.

Feedback read first: no rejected (1-star) songs. Top songs lean rhythmic and dance-like (Hoedown 5 stars, Clockwork Skeleton Waltz 4 stars, Csardas) with the hook or full texture arriving early; bottom and 2-star songs lean slow, static or late-starting (Lantern Adagio, Ember Crown, Hymn to the Iron Mountains). So today's piece is a dance with a pulse, and the full texture starts in bar 1.

All drafts and the revision were rendered with gbk's engine and master chain (`scripts/artist-render.ts`), not fluidsynth, with no extra mastering.

## Drafts (gate score after feedback adjustment)
1. **d1 Bourrée of the Cedar Wharf** (G minor, 4/4, q=112, 48 bars, 1:46). Gate 100, PASS. Hook: strong and danceable; the rising outline and the drop to A3 are easy to recognise, and the returns are varied (motif-3 recurrence 0.45, literal 0.08, varied 0.38). Harmony: mostly clean, but the checker found 2 parallel fifths at the D -> Cm step into the answer phrase (bars 5 and 37). Structure: clear A-A2-B-A3-coda arc, active-track range 5. Groove: bourrée step with off-beat chords, lively without rushing. Style fit: best of the three, baroque dance in a cinematic low orchestra. Low warmth: low band 0.305, only just over the 0.30 floor; one D5 peak (0.2% of note-time at or above C5); centroid 1133 Hz.
2. **d2 Hornpipe of the Granite Slipway** (D minor, 4/4, q=104, 48 bars, 1:54). Gate 100, PASS. Hook: a pleasant dotted hornpipe figure, but less distinctive. Harmony: 9 parallel octaves/fifths in the skeleton, mostly bass against inner voices. Structure: fine. Groove: solid dotted long-short step, a bit heavier and squarer. Style fit: good, but closer to the pavane/march family. Low warmth: good (low band 0.37, centroid 1007 Hz).
3. **d3 Saltarello of the Slate Terraces** (C minor with Phrygian colour, 6/8, dotted quarter = 92, 72 bars, 1:37). Gate 100, PASS after it was lengthened from 76 s (it first failed the 90 s length check). Hook: catchy leaping figure that touches C5. Harmony: clean. Structure: the long A3 repeat makes it repetitive (motif-3 recurrence 0.95, literal 0.44). Texture contrast is the weakest (density contrast 0.47, active-track range 2). Low warmth: the fullest low end (low band 0.407).

Before the pick, the drafts were also fixed as drafts: d1's intro was thickened so the full texture starts at 0 s (it had an intro warning at 21.4 s), d2 was lengthened and the horns were given the tune in A, and d3 was lengthened past 90 s.

**Pick:** `artist-drafts.mjs pick` scored all three at 100 with no hard fails and no warnings, so the tie went to the earlier draft, d1. On the musical critique d1 also wins: it has the most distinctive hook and form, the best balance of literal and varied returns, and the best cinematic fit.

## Revision (r1, logged in drafts.json)
- Removed the 2 parallel fifths: the answer phrase in bars 5 and 37 (and the matching A2/A3 bars) now falls from G4 (G4 Eb4 D4 C4) instead of starting on Bb3, which rose in parallel with the bass. The checker now finds 0 parallels.
- Removed the D5 peak in bar 35 (now D4): max pitch 74 -> 71 (B4), note-time at or above C5 0.2% -> 0%.
- Fuller bass: tuba now doubles the bass in A and A2, and the contrabass, tuba and cello tracks are louder in the mix. Low band 0.305 -> 0.341 (floor 0.30); note-time below C3 30.2% -> 33%; centroid 1133 -> 1097 Hz (1046 Hz in the published mp3).
- Trade-off: varied share 0.38 -> 0.33 and unrelated share 0.54 -> 0.58, still within the warning targets (varied >= 0.2, unrelated <= 0.6).

## Final gate (published mp3)
PASS, score 100, no warnings. Length 106.4 s; register 0% at or above C5, 33% below C3; motif-3 recurrence 0.45, literal 0.08, varied 0.33, unrelated 0.58; texture density contrast 0.55, active-track range 4; intro 0 s; lead velocity sd 13; -16 LUFS, true peak -1.1 dBTP; low band 0.341; centroid 1046 Hz.

Published through `scripts/artist-publish.mjs` as @maestroaria. Labels: classical, cinematic.
**Share URL:** https://compose.grepawk.com/s/bourree-of-the-cedar-wharf-dnfhk9tu
