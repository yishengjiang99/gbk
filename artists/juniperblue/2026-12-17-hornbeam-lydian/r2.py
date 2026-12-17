# Revision r2 (r1 rebalanced by per-section LUFS: horn ~3 dB over the bass, vibes solo -8 dB, piano +2 dB, drums +4 dB, vibes echoes firmer)  of draft 1 "Hornbeam Lydian" (working title Lydian Porch): medium-up modal swing, E dorian with Lydian bridge, 168 BPM.
# French horn lead, vibes (echoes, solo, counter-lines), piano, double bass, jazz kit.
import sys, jb
from jb import chart
out = sys.argv[1] if len(sys.argv) > 1 else 'drafts/r2'
S = jb.Song('Hornbeam Lydian', 168, 'E minor', swing=0.60, seed=1217)
S.descr = dict(style='medium-up modal swing', form='intro-AABA head-vibes solo AABA-bass/drum breakdown-trades-out ABA-coda')
S.track('horn', 'French Horn', 60, 0, bank=1, vol=64, pan=58, role='lead', lay=16, jit=5)
S.track('vib', 'Vibraphone', 11, 1, vol=55, pan=84, lay=6, jit=5)
S.track('pno', 'Piano', 0, 2, vol=72, pan=44, lay=10, jit=6)
S.track('bass', 'Upright Bass', 32, 3, vol=70, pan=64, lay=-4, jit=4)
S.track('dr', 'Drums', 32, 9, vol=120, pan=64, lay=0, jit=4)

A  = chart('Em11 | Em11 | Fmaj7#11/E | Em11 | Gmaj7#11 | F#m7 | Am11 | B7sus B7alt')
AE = chart('Em11 | Em11 | Fmaj7#11/E | Em11 | Gmaj7#11 | F#m7 | Am11 B7alt | Em11')
B  = chart('Cmaj7#11 | Cmaj7#11 | Bbmaj7#11 | Bbmaj7#11 | Abmaj7#11 | Gmaj7#11 | F#m7b5 | B7alt')
I  = chart('Em11 | Fmaj7#11/E | Em11 | Fmaj7#11/E')
BRK = chart('Em11 x3 | Fmaj7#11/E | Em11 x3 | B7alt')
CODA = chart('Em11 | Fmaj7#11/E | Em11 | Em11')

i0 = S.section('Intro', I, 0.25)
h1 = S.section('Head A1', A, 0.5); h2 = S.section('Head A2', A, 0.55); hb = S.section('Head B', B, 0.6); h3 = S.section('Head A3', AE, 0.6)
s1 = S.section('Vibes solo A1', A, 0.55); s2 = S.section('Vibes solo A2', A, 0.65); sb = S.section('Vibes solo B', B, 0.75); s3 = S.section('Vibes solo A3', AE, 0.8)
bk = S.section('Bass and drums', BRK, 0.45)
tr = S.section('Trading fours', A, 0.75)
oa = S.section('Out A', A, 0.7); ob = S.section('Out B', B, 0.75); fa = S.section('Final A', AE, 0.8)
cd = S.section('Coda', CODA, 0.3)
bar = lambda i: i + 1  # 0-based section start -> 1-based bar
_walk = S.walk
S.walk = lambda *a, **k: _walk(*a, **{'lo': 33, 'hi': 52, **k})   # r1: walking line stays above A1 (55 Hz)

# ---------------- horn: head ----------------
H = 'horn'
S.mel(H, 4, 3.5, """A4:3 G4:0.5 F#4:0.5 D4:0.5 | E4:2 r:1 B3:0.5 D4:1.5 E4:0.5 F4:0.5 A4:1 G4:0.5 E4:0.5 |
  F#4:2.5 r:1 B4:2.5 A4:0.5 F#4:0.5 C#4:0.5 | E4:1.5 r:0.5 F#4:0.5 A4:0.5 C#5:0.5 B4:0.5 | A4:1.5 G4:0.5 E4:1 C4:1 |
  r:0.5 C4:0.5 D4:0.5 D#4:0.5 F4:0.5 G4:1""", vel=86)
# A2: hook ornamented (upper-neighbour turn), answer filled, bars 5-8 displaced by a beat
S.mel(H, bar(h1) + 7, 3.5, """A4:2 B4:0.5 A4:0.5 G4:0.5 F#4:0.5 D4:0.5 | E4:1.5 r:1.5 B3:0.5 C#4:0.5 | D4:1 E4:0.5 A4:1.5 G4:0.5 E4:0.5 |
  D4:2 B3:1.5 r:0.5 | r:1 >B4:2 A4:0.5 F#4:0.5 | D4:0.5 E4:2.5 r:1 | r:0.5 C4:0.5 E4:0.5 G4:0.5 B4:1.5 A4:0.5 | G4:1 F4:1 D#4:1.5 r:0.5""", vel=84)
# B: Lydian bridge, long notes, sequence down a step
S.mel(H, bar(hb), 0, """r:0.5 E4:0.5 F#4:0.5 >B4:2.5 | A4:1 G4:0.5 E4:2.5 | r:0.5 D4:0.5 E4:0.5 >A4:2.5 | G4:1 F4:0.5 D4:2.5 |
  r:0.5 C4:0.5 D4:0.5 G4:1.5 F4:0.5 Eb4:0.5 | D4:1.5 r:0.5 F#4:0.5 A4:0.5 C#5:1 | C5:1.5 A4:0.5 F#4:0.5 E4:0.5 C4:1 | D#4:1.5 r:2""", vel=88)
# A3: hook filled with passing tones, cadence to E
S.mel(H, bar(hb) + 7, 3.5, """A4:2.5 G4:0.5 F#4:0.5 E4:0.5 D4:0.5 | E4:2 r:1.5 B3:0.5 | D4:1 E4:0.5 A4:1 B4:0.5 A4:0.5 G4:0.5 |
  E4:3 r:0.5 B4:2.5 A4:0.5 F#4:0.5 C#4:0.5 D4:0.5 | E4:1.5 r:0.5 F#4:0.5 A4:0.5 B4:1 | A4:1 G4:0.5 E4:0.5 D#4:1 C4:0.5 B3:0.5 | E4:3 r:1""", vel=86)

# ---------------- vibes: echoes and counter-lines in the head ----------------
V = 'vib'
S.mel(V, bar(h1) + 1, 2, "~G4:0.5 F#4:0.5", vel=76)
S.mel(V, bar(h2) + 1, 1.5, "A4:0.5 G4:0.5 E4:1", vel=76)
S.mel(V, bar(hb) + 1, 2, "D4:0.5 E4:0.5 G4:1", vel=74)
S.mel(V, bar(hb) + 3, 2, "C4:0.5 D4:0.5 F4:1", vel=74)
S.mel(V, bar(hb) + 5, 0, "r:1.5 Bb3:0.5 B3:2", vel=70)
S.mel(V, bar(h3) + 3, 1, "A3:0.5 B3:0.5 D4:1.5", vel=72)
S.mel(V, bar(h3) + 5, 0.5, "C#4:1", vel=70)

# ---------------- vibes solo (32 bars), horn pads only on the solo bridge ----------------
# r1: composed vibes solo with an arc (replaces the generated line): space + hook motif -> longer eighth lines ->
# bridge riff sequenced down by steps with double-time bursts -> peak on E5 -> come down to a long E4.
S.mel(V, bar(s1), 0, """r:0.5 E4:2 D4:0.5 B3:0.5 A3:0.5 | B3:1.5 r:2.5 | r:1 E4:0.5 F4:0.5 A4:1.5 G4:0.5 | E4:2 r:2 |
  r:0.5 F#4:2 E4:0.5 C#4:0.5 B3:0.5 | C#4:1.5 r:1.5 A3:0.5 C#4:0.5 | E4:1 G4:0.5 E4:0.5 C4:1 r:1 | r:1 D#4:1/3 E4:1/3 D#4:1/3 C4:1 A3:0.5 B3:0.5""", vel=80)
S.mel(V, bar(s2), 0, """E4:0.5 G4:0.5 B4:1 A4:0.5 G4:0.5 F#4:0.5 D4:0.5 | E4:1 r:0.5 B3:0.5 D4:0.5 E4:0.5 F#4:0.5 G4:0.5 |
  A4:1.5 G4:0.5 F4:0.5 E4:0.5 C4:0.5 B3:0.5 | A3:1 r:1 G4:1/3 F#4:1/3 E4:1/3 D4:0.5 B3:0.5 | r:0.5 D4:0.5 F#4:0.5 A4:0.5 C#5:1.5 B4:0.5 |
  A4:0.5 F#4:0.5 E4:0.5 C#4:0.5 r:1 E4:0.5 F#4:0.5 | G4:0.5 A4:0.5 C5:1 B4:0.5 A4:0.5 G4:0.5 E4:0.5 | F#4:1 r:0.5 G4:0.5 F4:0.5 D#4:0.5 C4:0.5 A3:0.5""", vel=84)
S.mel(V, bar(sb), 0, """B3:0.5 E4:0.5 F#4:0.5 >B4:1.5 r:1 | r:0.5 B3:0.5 E4:0.5 F#4:0.5 B4:0.5 C5:0.5 B4:0.5 G4:0.5 |
  A3:0.5 D4:0.5 E4:0.5 >A4:1.5 r:1 | r:0.5 A3:0.5 D4:0.5 E4:0.5 A4:0.5 Bb4:0.5 A4:0.5 F4:0.5 |
  G3:0.5 C4:0.5 D4:0.5 G4:0.5 C5:1/4 Bb4:1/4 G4:1/4 F4:1/4 Eb4:0.5 D4:0.5 | B3:1/4 C#4:1/4 D4:1/4 F#4:1/4 A4:0.5 B4:0.5 >C#5:1 r:1 |
  C5:1/3 B4:1/3 A4:1/3 G4:1/3 F#4:1/3 E4:1/3 C5:1 A4:0.5 F#4:0.5 | G4:0.5 F4:0.5 D#4:0.5 C4:0.5 B3:0.5 D4:0.5 F4:0.5 A4:0.5""", vel=88)
S.mel(V, bar(s3), 0, """B4:1 >E5:1.5 D5:0.5 B4:0.5 A4:0.5 | B4:1/3 C#5:1/3 B4:1/3 A4:1 G4:0.5 E4:0.5 D4:0.5 B3:0.5 |
  r:0.5 A4:1/4 B4:1/4 C5:0.5 A4:0.5 F4:0.5 E4:0.5 C4:1 | B3:1.5 r:2.5 | r:1 F#4:0.5 A4:0.5 C#5:1.5 B4:0.5 | A4:1 E4:1 r:2 |
  C4:0.5 E4:0.5 G4:1 F4:1 D#4:1 | E4:3 r:1""", vel=86)
S.mel(H, bar(sb), 0, "E4:8 D4:8 C4:4 B3:4 A3:4 A3:3.5", vel=58, contour=0)

# ---------------- trades: horn 4, drums 4 ----------------
S.mel(H, bar(tr), 0, """r:0.5 B4:1.5 A4:0.5 G4:0.5 E4:0.5 G4:0.5 | A4:1 r:0.5 E4:0.5 G4:0.5 A4:0.5 B4:1 |
  D5:1.5 B4:0.5 A4:1/3 B4:1/3 A4:1/3 G4:0.5 E4:0.5 | F#4:2 r:2""", vel=90)

# ---------------- out head ----------------
S.mel(H, bar(oa), 0, """r:1 A4:2 G4:0.5 F#4:0.5 | D4:0.5 E4:2.5 r:0.5 B3:0.5 | D4:1 E4:0.5 A4:1.5 G4:0.5 E4:0.5 | F#4:3 r:0.5 B4:2.5
  A4:0.5 F#4:0.5 C#4:0.5 D4:0.5 | E4:1.5 r:0.5 F#4:0.5 A4:0.5 B4:1 | A4:1.5 G4:0.5 E4:1 C4:1 | B3:1 r:1 D#4:1 F4:0.5 G4:0.5""", vel=88)
S.mel(H, bar(ob), 0, """r:0.5 E4:0.5 F#4:0.5 >B4:2.5 | C5:0.5 B4:0.5 A4:0.5 G4:0.5 E4:2 | r:0.5 D4:0.5 E4:0.5 >A4:2.5 | Bb4:0.5 A4:0.5 G4:0.5 F4:0.5 D4:2 |
  r:0.5 C4:0.5 D4:0.5 G4:1.5 F4:0.5 Eb4:0.5 | D4:1.5 r:0.5 F#4:0.5 A4:0.5 C#5:1 | C5:1.5 A4:0.5 F#4:0.5 E4:0.5 C4:1 | D#4:1.5 r:2.5""", vel=92)
# out bridge: vibes pads (two-note shells) under the horn
for k, (lo_, hi_) in enumerate([('E3', 'B3'), ('E3', 'B3'), ('D3', 'A3'), ('D3', 'A3'), ('C3', 'G3'), ('B2', 'F#3'), ('A3', 'E4'), ('A3', 'D#4')]):
    for p in (lo_, hi_):
        S.add(V, (ob + k) * 4, 3.8, jb.nn(p) + 12, 66)
# final A: hook displaced to the downbeat + vibes countermelody
S.mel(H, bar(fa), 0, """A4:3 G4:0.5 F#4:0.5 | D4:0.5 E4:2.5 r:0.5 B3:0.5 | D4:1 E4:0.5 F4:0.5 A4:1 G4:0.5 E4:0.5 | F#4:2.5 r:1 B4:0.5 |
  B4:2 A4:0.5 F#4:0.5 C#4:0.5 D4:0.5 | E4:1.5 r:0.5 F#4:0.5 A4:0.5 B4:1 | A4:1 G4:0.5 E4:0.5 D#4:1 C4:0.5 B3:0.5 | E4:4""", vel=90)
S.mel(V, bar(fa), 0, """r:1 C#4:0.5 D4:0.5 E4:1.5 r:0.5 | r:2 G3:0.5 A3:0.5 B3:1 | r:4 | r:0.5 D4:0.5 C#4:0.5 A3:1.5 r:1 | r:4 | r:4 | r:4 |
  G3:1 A3:0.5 B3:2.5""", vel=76)
# coda
S.mel(V, bar(cd), 0, "B3:1 D4:0.5 E4:2.5", vel=70)
S.mel(H, bar(cd) + 1, 3.5, "A4:2.5 G4:0.5 F#4:0.5 D4:1 | ^E4:4", vel=80)

# ---------------- piano ----------------
P = 'pno'
for k, c in ((0, 'Em11'), (2, 'Em11')):   # r1: just two low-velocity quartal chords in the intro
    for p in (59, 64, 69, 74 - 12): S.add(P, (i0 + k) * 4 + 1.5, 2.2, p, 48)
for sec0, n in [(h1, 8), (h2, 8), (h3, 8)]: S.comp(P, sec0, n, listen=('horn', 'vib'), vel=58, density=0.5)
S.comp(P, hb, 8, listen=('horn',), vel=54, style='ballad')
S.comp(P, s1, 32, listen=('vib',), vel=60, density=0.6)
S.comp(P, tr, 4, listen=('horn',), vel=58, density=0.4)
S.comp(P, oa, 8, listen=('horn',), vel=60, density=0.5)
S.comp(P, ob, 8, listen=('horn',), vel=54, style='held')
S.comp(P, fa, 8, listen=('horn', 'vib'), vel=60, density=0.5)
S.comp(P, cd, 3, listen=('horn',), vel=50, density=0.2)
for p in [52, 59, 62, 66, 69]: S.add(P, (cd + 3) * 4, 3.9, p, 50)   # E6/9-ish last chord: E3 B3 D4 F#4 A4

# ---------------- bass ----------------
Bs = 'bass'
def riff(b0, n, last_walk=False, vary=False):
    # r1: pedal riff lifted off E1 (41 Hz, below the 60-250 Hz band, muddy) to E2 so the low end reads clearly
    pats = [[(0, 'E2', 1.5, 96), (1.5, 'B2', 0.5, 78), (2.5, 'D2', 0.5, 84), (3, 'B1', 0.9, 86)],
            [(0, 'E2', 1.5, 96), (1.5, 'B1', 0.5, 80), (2.5, 'D2', 0.5, 84), (3, 'E2', 0.5, 82), (3.5, 'F2', 0.5, 80)],
            [(0, 'E2', 1.0, 96), (1, 'G2', 0.5, 82), (1.5, 'A2', 0.5, 84), (2, 'B2', 1.0, 88), (3, 'D3', 0.5, 84), (3.5, 'C#3', 0.5, 80)]]
    for k in range(n):
        if last_walk and k == n - 1:
            S.walk(Bs, b0 + k, 1, vel=88); continue
        for (bt, p, d, v) in pats[(k % 2) if not (vary and k % 4 == 2) else 2]:
            S.add(Bs, (b0 + k) * 4 + bt, d * 0.92, jb.nn(p), v - 2)
riff(i0, 4)
for sec0 in (h1, h2, h3, oa, fa):
    riff(sec0, 4); S.walk(Bs, sec0 + 4, 4, vel=88)
S.walk(Bs, hb, 8, vel=86, feel='two')
S.walk(Bs, s1, 32, vel=88)
riff(bk, 7, vary=True); S.walk(Bs, bk + 7, 1, vel=90)
S.walk(Bs, tr, 4, vel=90)
S.walk(Bs, ob, 8, vel=88, feel='two')
riff(cd, 3)
S.add(Bs, (cd + 3) * 4, 3.5, jb.nn('E1'), 92)

# ---------------- drums ----------------
D = 'dr'
for k in range(4):   # r1: sparse intro, hi-hat on 2 and 4, cross-stick on 4, a soft pickup fill into the head
    S.add(D, (i0 + k) * 4 + 1, 0.2, 44, 54); S.add(D, (i0 + k) * 4 + 3, 0.2, 44, 56); S.add(D, (i0 + k) * 4 + 3, 0.2, 37, 50)
S.add(D, (i0 + 3) * 4 + 2 + 2/3, 0.15, 38, 46, swing=False); S.add(D, (i0 + 3) * 4 + 3 + 2/3, 0.15, 38, 54, swing=False)
S.swing_kit(D, h1, 16, vel=68, comp=0.3)
S.swing_kit(D, hb, 8, vel=64, comp=0.2, ride=53)
S.swing_kit(D, h3, 8, vel=70, comp=0.35)
S.swing_kit(D, s1, 16, vel=68, comp=0.4); S.swing_kit(D, sb, 8, vel=72, comp=0.55); S.swing_kit(D, s3, 8, vel=76, comp=0.7)
S.swing_kit(D, bk, 8, vel=66, comp=0.8)
S.swing_kit(D, tr, 4, vel=72, comp=0.4, fill_last=False); S.drum_solo(D, tr + 4, 4, vel=80)
S.swing_kit(D, oa, 8, vel=72, comp=0.4); S.swing_kit(D, ob, 8, vel=70, comp=0.3, ride=53); S.swing_kit(D, fa, 8, vel=76, comp=0.5)
S.swing_kit(D, cd, 3, vel=58, comp=0.1, fill_last=False)
S.add(D, (cd + 3) * 4, 2, 49, 66); S.add(D, (cd + 3) * 4, 0.3, 36, 60)

S.build(out, 'r2.mid' if out != '.' else 'hornbeam_lydian.mid')
print(jb.report(S))
