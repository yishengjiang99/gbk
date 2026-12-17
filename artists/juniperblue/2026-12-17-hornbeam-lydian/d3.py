# Draft 3 "Paper Lanterns Cha-Cha": Latin jazz cha-cha, Bb major, 112 BPM straight eighths.
# Low clarinet lead, Rhodes (montuno comping, solo, counter-line), baby-bass tumbao, congas/guiro/cowbell/timbales.
import sys, jb
from jb import chart
out = sys.argv[1] if len(sys.argv) > 1 else 'drafts/d3'
S = jb.Song('Paper Lanterns Cha-Cha', 112, 'Bb major', swing=0.5, seed=3317)
S.descr = dict(style='Latin jazz cha-cha', form='intro-AABA head-Rhodes solo-bass/percussion descarga-mambo-out A-coda')
S.track('cl', 'Clarinet', 71, 0, vol=70, pan=58, role='lead', lay=10, jit=5)
S.track('ep', 'Rhodes', 4, 1, vol=80, pan=76, lay=4, jit=5)
S.track('bass', 'Baby Bass', 32, 3, vol=64, pan=64, lay=-2, jit=4)
S.track('dr', 'Latin Percussion', 0, 9, vol=80, pan=64, lay=0, jit=5)

A  = chart('Bb69 | Ebmaj7#11 | Dm7 Db7#11 | Cm7 F13 | Bb69 | Gm7 | C9 | Cm7 F7alt')
AE = chart('Bb69 | Ebmaj7#11 | Dm7 Db7#11 | Cm7 F13 | Bb69 | Gm7 | Cm7 F7alt | Bb69')
B  = chart('Fm7 Bb7 | Ebmaj7 | Am7b5 D7alt | Gm7 | Gm7 C9 | Cm7 | Ebm6 Ab9 | Cm7 F7alt')
I  = chart('Bb69 | Ebmaj7#11 | Bb69 | Cm7 F7alt')
BRK = chart('Bb69 | Ebmaj7#11 | Bb69 | Ebmaj7#11 | Bb69 | Ebmaj7#11 | Cm7 | F7alt')
CODA = chart('Bb69 | Ebmaj7#11 | Bb69 | Bb69')
i0 = S.section('Intro', I, 0.3)
a1 = S.section('Head A1', A, 0.5); a2 = S.section('Head A2', A, 0.55); hb = S.section('Head B', B, 0.6); a3 = S.section('Head A3', AE, 0.6)
so = S.section('Rhodes solo', A + A, 0.7)
bk = S.section('Bass and percussion', BRK, 0.5)
mb = S.section('Mambo', B, 0.85)
oa = S.section('Out A', AE, 0.75)
cd = S.section('Coda', CODA, 0.3)
bar = lambda i: i + 1
C = 'cl'
S.mel(C, 4, 3, "C4:0.5 D4:0.5", vel=80)
S.mel(C, bar(a1), 0, """F4:1.5 D4:0.5 r:1 G4:0.5 A4:0.5 | Bb4:1.5 A4:0.5 G4:1 F4:1 | r:0.5 D4:0.5 F4:0.5 A4:0.5 Ab4:1 G4:1 | Eb4:1.5 D4:0.5 r:1 C4:0.5 D4:0.5 |
  F4:1.5 D4:0.5 r:1 G4:0.5 A4:0.5 | Bb4:1.5 A4:0.5 F4:1 D4:1 | r:0.5 E4:0.5 G4:0.5 Bb4:0.5 A4:1 G4:1 | Eb4:1 D4:1 Db4:1.5 r:0.5""", vel=84)
S.mel(C, bar(a2), 0, """F4:1 G4:0.5 F4:0.5 D4:0.5 r:0.5 G4:0.5 A4:0.5 | Bb4:1.5 A4:0.5 G4:1 F4:1 | r:0.5 D4:0.5 F4:0.5 A4:0.5 Bb4:1 Ab4:1 | G4:1.5 F4:0.5 Eb4:0.5 D4:0.5 C4:1 |
  D4:1.5 Bb3:0.5 r:1 C4:0.5 D4:0.5 | F4:1.5 E4:0.5 D4:1 Bb3:1 | r:0.5 G4:0.5 E4:0.5 C4:0.5 D4:1 E4:1 | Eb4:1.5 D4:0.5 Db4:1 r:0.5 Eb4:0.5""", vel=84)
S.mel(C, bar(hb), 0, """Ab4:2 G4:1 F4:1 | G4:3 r:1 | G4:1 Eb4:1 F#4:1.5 r:0.5 | Bb4:2.5 A4:0.5 G4:0.5 F4:0.5 | D4:2 E4:1 G4:1 | G4:2 F4:0.5 Eb4:0.5 D4:1 |
  Gb4:2 F4:1 Eb4:1 | Eb4:1 r:1 A3:0.5 B3:0.5 Db4:0.5 Eb4:0.5""", vel=88)
S.mel(C, bar(a3), 0, """r:0.5 F4:1.5 D4:0.5 r:0.5 G4:0.5 A4:0.5 | Bb4:1.5 A4:0.5 G4:1 F4:1 | r:0.5 D4:0.5 F4:0.5 A4:0.5 Ab4:1 G4:1 | Eb4:1.5 D4:0.5 r:1 C4:0.5 D4:0.5 |
  F4:1.5 D4:0.5 r:1 G4:0.5 A4:0.5 | Bb4:1.5 C5:0.5 D5:1 Bb4:1 | Eb4:1 D4:1 Db4:1 C4:0.5 A3:0.5 | Bb3:3 r:1""", vel=86)
# mambo: clarinet riff, sequenced, Rhodes answers
S.mel(C, bar(mb), 0, """r:0.5 Ab4:0.5 r:0.5 G4:0.5 F4:1 Ab4:0.5 G4:0.5 | r:0.5 G4:0.5 r:0.5 F4:0.5 Eb4:1 G4:0.5 F4:0.5 | r:0.5 G4:0.5 r:0.5 F#4:0.5 Eb4:1 C4:0.5 D4:0.5 |
  Bb4:2 r:2 | r:0.5 F4:0.5 r:0.5 E4:0.5 D4:1 F4:0.5 E4:0.5 | r:0.5 Eb4:0.5 r:0.5 D4:0.5 C4:1 Eb4:0.5 D4:0.5 | Gb4:1.5 F4:0.5 Eb4:1 Gb4:1 | F4:1 Eb4:1 Db4:1 C4:0.5 D4:0.5""", vel=94)
S.mel(C, bar(oa), 0, """F4:1 G4:0.5 F4:0.5 D4:0.5 r:0.5 G4:0.5 A4:0.5 | Bb4:2 A4:0.5 G4:0.5 F4:1 | r:0.5 D4:0.5 F4:0.5 A4:0.5 Bb4:1 Ab4:1 | Eb4:1.5 D4:0.5 r:1 C4:0.5 D4:0.5 |
  F4:1.5 D4:0.5 r:1 G4:0.5 A4:0.5 | Bb4:1.5 C5:0.5 D5:1.5 Bb4:0.5 | G4:1 F4:0.5 Eb4:0.5 Db4:1 C4:0.5 A3:0.5 | Bb3:4""", vel=90)
S.mel(C, bar(cd), 0, "r:2 G4:0.5 A4:0.5 | Bb4:1.5 A4:0.5 G4:1 F4:1 | ^D4:4 | r:4", vel=76)
# Rhodes: montuno-ish comping answering the clarinet, solo, counter-lines
E = 'ep'
S.comp(E, i0, 4, listen=(), vel=56, density=0.7, lo=53, hi=69)
for s0 in (a1, a2, a3): S.comp(E, s0, 8, listen=('cl',), vel=58, density=0.5, lo=53, hi=69)
S.comp(E, hb, 8, listen=('cl',), vel=54, style='ballad', lo=53, hi=69)
S.mel(E, bar(hb) + 1, 3, "Bb3:0.5 C4:0.5", vel=60); S.mel(E, bar(hb) + 3, 0, "r:2.5 D4:0.5 C4:0.5 Bb3:0.5", vel=60)
S.solo(E, so, 16, lo=55, hi=74, ceil_peak=77, vel=80, peak_at=0.75, sub=0.5, seed_pitch=62,
       motif=[(0, 0, 1.5), (1.5, -1, 0.5), (3, 2, 0.5), (3.5, 3, 0.5)])
S.comp(E, mb, 8, listen=('cl',), vel=62, density=0.8, lo=53, hi=69)
S.comp(E, oa, 8, listen=('cl',), vel=58, density=0.5, lo=53, hi=69)
S.mel(E, bar(oa), 2, "r:1 Bb3:0.5 C4:0.5", vel=60); S.mel(E, bar(oa) + 3, 2, "F3:0.5 G3:0.5 A3:1", vel=60)
S.comp(E, cd, 3, listen=('cl',), vel=50, density=0.3, lo=53, hi=69)
for p in [58, 62, 65, 67, 72]: S.add(E, (cd + 3) * 4, 3.9, p - 12 if p > 70 else p, 50)
# baby bass tumbao
Bs = 'bass'
def tumbao(b0, n, vel=88):
    prev = 34
    def near(pc, ref):
        return min([pc + 12 * o for o in range(8) if 28 <= pc + 12 * o <= 48], key=lambda p: abs(p - ref))
    for b in range(b0, b0 + n):
        nxt = S.bars[b + 1][0][1] if b + 1 < len(S.bars) else S.bars[b][0][1]
        chs = S.bars[b]
        r1 = near(chs[0][1]['bass'], prev)
        if len(chs) == 1:
            f = r1 + 7 if r1 + 7 <= 48 else r1 - 5
            pat = [(0, r1, 1.4, 6), (2, f, 0.9, 0), (3, r1 + 12 if r1 + 12 <= 50 else f, 0.45, -6), (3.5, near(nxt['bass'], r1) + S.R.choice([1, -1]), 0.45, -4)]
        else:
            r2 = near(chs[1][1]['bass'], r1); f2 = r2 + 7 if r2 + 7 <= 48 else r2 - 5
            pat = [(0, r1, 1.4, 6), (2, r2, 0.9, 2), (3, f2, 0.45, -6), (3.5, near(nxt['bass'], r2) + S.R.choice([1, -1]), 0.45, -4)]
        if S.R.random() < 0.25: pat = [(-0.5 if k == 0 and b > b0 else o, p, d + (0.5 if k == 0 and b > b0 else 0), a) for k, (o, p, d, a) in enumerate(pat)] if False else pat
        for (o, p, d, a) in pat: S.add(Bs, b * 4 + o, d * 0.94, p, vel + a + S.R.uniform(-3, 3))
        prev = pat[-1][1]
tumbao(i0, 4); tumbao(a1, 32); tumbao(so, 16); tumbao(bk, 8, vel=92); tumbao(mb, 8, vel=92); tumbao(oa, 8); tumbao(cd, 3)
S.add(Bs, (cd + 3) * 4, 3.5, jb.nn('Bb1'), 92)
# percussion
D = 'dr'
def chacha(b0, n, vel=66, bell=True, guiro=True, congas=True, timb=False, fill_last=True):
    for b in range(b0, b0 + n):
        st = b * 4
        if bell:
            for bt in range(4): S.add(D, st + bt, 0.2, 56, vel - 16 + (8 if bt in (0, 2) else 0) + S.R.uniform(-4, 4))
        if guiro:
            for bt, p in [(0, 74), (1, 73), (1.5, 73), (2, 74), (3, 73), (3.5, 73)]: S.add(D, st + bt, 0.4 if p == 74 else 0.15, p, vel - 18 + S.R.uniform(-4, 4))
        if congas:
            for bt, p, a in [(0, 62, -22), (1, 62, 4), (2, 62, -22), (2.5, 62, -14), (3, 63, 2), (3.5, 64, 6)]:
                S.add(D, st + bt, 0.2, p, vel + a + S.R.uniform(-4, 4))
        if timb:
            for bt in [0, 1, 1.5, 2.5, 3, 3.5]: S.add(D, st + bt, 0.15, 53 if bt in (0, 2.5) else 75, vel - 10 + S.R.uniform(-4, 4))
        S.add(D, st, 0.2, 36, vel - 10)
        if fill_last and b == b0 + n - 1:
            for i, (bt, p) in enumerate([(2, 66), (2.5, 66), (2.75, 65), (3, 65), (3.25, 65), (3.5, 66), (3.75, 66)]): S.add(D, st + bt, 0.12, p, vel - 8 + i * 2)
chacha(i0, 4, vel=58, bell=False, timb=False)
chacha(a1, 16, vel=64); chacha(hb, 8, vel=62, bell=False); chacha(a3, 8, vel=66)
chacha(so, 16, vel=66); chacha(bk, 8, vel=70, timb=True); chacha(mb, 8, vel=74, timb=True); chacha(oa, 8, vel=70)
chacha(cd, 3, vel=56, bell=False, fill_last=False)
S.add(D, (cd + 3) * 4, 1, 49, 62); S.add(D, (cd + 3) * 4, 0.3, 36, 60)
S.build(out, 'd3.mid')
print(jb.report(S))
