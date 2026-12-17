# Draft 2 "Deacon's Porchlight": 12/8 soul-jazz gospel blues in Ab, 76 BPM (dotted-quarter feel written as 4/4 triplets).
# Tenor sax lead, tonewheel organ (pads, answers, solo, shout hits), jazz guitar backbeat chops, upright bass, jazz kit.
import sys, jb
from jb import chart
out = sys.argv[1] if len(sys.argv) > 1 else 'drafts/d2'
S = jb.Song("Deacon's Porchlight", 76, 'Ab major', swing=2/3, seed=8812)
S.descr = dict(style='12/8 soul-jazz gospel blues', form='intro-head-organ solo-tenor solo-bass/drum breakdown-out head with shout-tag')
S.track('ten', 'Tenor Sax', 66, 0, vol=127, pan=60, role='lead', lay=14, jit=6)
S.track('org', 'Organ', 16, 1, vol=118, pan=76, lay=4, jit=4)
S.track('gtr', 'Jazz Guitar', 26, 2, vol=50, pan=40, lay=6, jit=5)
S.track('bass', 'Upright Bass', 32, 3, vol=56, pan=64, lay=-3, jit=4)
S.track('dr', 'Drums', 32, 9, vol=72, pan=64, lay=0, jit=4)

BL  = chart('Ab13 | Db9 | Ab13 | Ebm7 Ab7 | Db9 | Ddim7 | Ab13 | F7alt | Bbm7 | Eb7sus Eb7alt | Ab13 Db9 | Ab13 Eb7alt')
END = chart('Ab13 | Db9 | Ab13 | Ebm7 Ab7 | Db9 | Ddim7 | Ab13 | F7alt | Bbm7 | Eb7sus Eb7alt | Ab13 Db9 | Ab13')
INTRO = chart('Ab13 | Db9 Eb7alt')
BRK = chart('Ab13 | Ab13 | Db9 | Eb7alt')
TAG = chart('Bbm7 | Eb7sus Eb7alt | Ab13 Db9 | Ab13')
i0 = S.section('Intro', INTRO, 0.25)
hd = S.section('Head', BL, 0.55)
os_ = S.section('Organ solo', BL, 0.65)
ts = S.section('Tenor solo', BL, 0.8)
bk = S.section('Bass and drums', BRK, 0.45)
oh = S.section('Out head + shout', END, 0.85)
tg = S.section('Tag', TAG, 0.4)
bar = lambda i: i + 1
T = 'ten'
S.mel(T, 2, 3 + 1/3, "Eb4:1/3 F4:1/3", vel=88, swing=False)
S.mel(T, bar(hd), 0, """Ab4:2/3 Bb4:1/3 >C5:2 Bb4:2/3 Ab4:1/3 | F4:2 r:1 Eb4:2/3 F4:1/3 | Ab4:2/3 B4:1/3 C5:1 Bb4:2/3 Ab4:1/3 F4:2/3 Eb4:1/3 |
  r:1 Gb4:2/3 F4:1/3 Eb4:1 C4:2/3 Eb4:1/3 | Ab4:2/3 Bb4:1/3 >B4:2 Bb4:2/3 Ab4:1/3 | F4:2 r:2/3 D4:1/3 F4:2/3 Ab4:1/3 |
  C5:1 Bb4:2/3 Ab4:1/3 F4:2/3 Ab4:1/3 Eb4:1 | r:1 A4:2/3 Ab4:1/3 Gb4:2/3 Eb4:1/3 Db4:1 | r:2/3 Db4:1/3 F4:2/3 Ab4:1/3 >Bb4:2 |
  Ab4:1 G4:2/3 F4:1/3 Gb4:2/3 E4:1/3 Db4:1 | C4:2/3 Eb4:1/3 Ab4:2 F4:2/3 Ab4:1/3 | Ab4:2 r:1 Eb4:2/3 F4:1/3""", vel=96, swing=False)
S.solo(T, ts, 12, lo=51, hi=71, ceil_peak=75, vel=96, peak_at=0.72, sub=1/3, seed_pitch=63,
       motif=[(0, 0, 2/3), (2/3, 1, 1/3), (1, 2, 2), (3, 1, 2/3), (3 + 2/3, 0, 1/3)])
S.mel(T, bar(oh) - 1, 3 + 1/3, "Eb4:1/3 F4:1/3", vel=80, swing=False)
S.mel(T, bar(oh), 0, """Ab4:1/3 Bb4:1/3 B4:1/3 >C5:2 Bb4:2/3 Ab4:1/3 | F4:1 Ab4:2/3 F4:1/3 r:1 Eb4:2/3 F4:1/3 | Ab4:2/3 B4:1/3 C5:1 >Eb5:2/3 C5:1/3 Bb4:2/3 Ab4:1/3 |
  F4:1 r:2/3 Gb4:1/3 F4:2/3 Eb4:1/3 C4:2/3 Eb4:1/3 | Ab4:2/3 Bb4:1/3 >B4:2 Ab4:2/3 F4:1/3 | Ab4:2 r:2/3 D4:1/3 F4:2/3 Ab4:1/3 |
  C5:4/3 Bb4:1/3 Ab4:1/3 F4:1 Eb4:1 | r:1 A4:1/3 Ab4:1/3 Gb4:1/3 Eb4:2/3 Db4:1/3 C4:1 | r:2/3 Db4:1/3 F4:2/3 Ab4:1/3 >Bb4:1 Db5:1 |
  C5:2/3 Bb4:1/3 Ab4:1 Gb4:2/3 E4:1/3 Db4:1 | C4:2/3 Eb4:1/3 Ab4:2 F4:2/3 Ab4:1/3 | Ab4:2 r:2""", vel=100, swing=False)
S.mel(T, bar(tg), 0, "r:2/3 Db4:1/3 F4:2/3 Ab4:1/3 Bb4:2 | Ab4:2/3 Gb4:1/3 F4:1 Eb4:2 | C4:2/3 Eb4:1/3 F4:1 Ab4:2 | ^Ab4:4", vel=90, swing=False)

# organ: held pads with backbeat stabs where the tenor leaves room, answers in the head's gaps, solo, shout hits
O = 'org'
def organ(b0, n, vel=50, stabs=True, listen=('ten',)):
    prev = None
    for b in range(b0, b0 + n):
        for (off, c) in S.bars[b]:
            span = 4 / len(S.bars[b]); st = b * 4 + off
            v = S.voicing(c, prev, 55, 70); prev = v
            busy = max(S.onsets(l, st, st + span) for l in listen) / (span * 3)
            if busy > 0.3 or not stabs:
                for p in v: S.add(O, st, span - 0.08, p, vel - 4 + S.R.uniform(-3, 3), swing=False)
            else:
                for p in v: S.add(O, st, 0.9, p, vel + S.R.uniform(-3, 3), swing=False)
                for bt in ([1, 3] if span >= 4 else [1]):
                    for p in v: S.add(O, st + bt, 0.55, p, vel + 6 + S.R.uniform(-3, 3), swing=False)
                if span >= 4 and S.R.random() < 0.5:
                    for p in v: S.add(O, st + 2 + 2/3, 0.3, p, vel + S.R.uniform(-3, 3), swing=False)
organ(i0, 2, vel=46, stabs=False)
organ(hd, 12, vel=50)
S.mel(O, bar(hd) + 1, 2, "B3:1/3 C4:1/3 Eb4:1/3", vel=62, swing=False)
S.mel(O, bar(hd) + 3, 0, "Gb3:1/3 F3:1/3 Eb3:1/3", vel=60, swing=False)
S.mel(O, bar(hd) + 5, 2, "Ab3:1/3 B3:1/3 D4:1/3", vel=62, swing=False)
S.solo(O, os_, 12, lo=55, hi=74, ceil_peak=77, vel=80, peak_at=0.75, sub=1/3, seed_pitch=63,
       motif=[(0, 0, 2/3), (2/3, 1, 1/3), (1, 2, 1.5), (3, -1, 1)])
organ(ts, 12, vel=48, listen=('ten',))
organ(oh, 12, vel=52)
for bt in (0, 2/3, 1 + 2/3, 3, 4 + 1, 4 + 2 + 2/3):     # shout hits on out-head bars 9-10
    c = S.chord_at((oh + 8) * 4 + bt)
    for p in S.voicing(c, None, 58, 74): S.add(O, (oh + 8) * 4 + bt, 0.4, p, 74, swing=False)
organ(tg, 3, vel=48)
for p in [56, 60, 63, 65, 67]: S.add(O, (tg + 3) * 4, 3.9, p, 50, swing=False)

# guitar: short backbeat chops (2 and 4), sparser under solos, out under the breakdown
G = 'gtr'
def chops(b0, n, vel=52, prob=1.0):
    prev = None
    for b in range(b0, b0 + n):
        for bt in (1, 3):
            if S.R.random() > prob: continue
            c = S.chord_at(b * 4 + bt); v = S.voicing(c, prev, 53, 67)[:3]; prev = v
            for k, p in enumerate(v): S.add(G, b * 4 + bt + k * 0.01, 0.3, p, vel + S.R.uniform(-5, 5), swing=False)
chops(hd, 12); chops(os_, 12, prob=0.6); chops(ts, 12, prob=0.7); chops(oh, 12, vel=56); chops(tg, 3, prob=0.5)

# bass and drums
Bs = 'bass'
S.gospel_bass(Bs, i0, 2); S.gospel_bass(Bs, hd, 12); S.gospel_bass(Bs, os_, 12); S.gospel_bass(Bs, ts, 12)
S.gospel_bass(Bs, bk, 4, vel=94); S.gospel_bass(Bs, oh, 12); S.gospel_bass(Bs, tg, 3)
S.add(Bs, (tg + 3) * 4, 3.5, jb.nn('Ab1'), 92, swing=False)
D = 'dr'
S.trip_kit(D, i0, 2, vel=56, sparse=True, crash_first=False, kick=False)
S.trip_kit(D, hd, 12, vel=66); S.trip_kit(D, os_, 12, vel=68); S.trip_kit(D, ts, 12, vel=74, cym=51)
S.trip_kit(D, bk, 4, vel=70, cym=42); S.trip_kit(D, oh, 12, vel=76); S.trip_kit(D, tg, 3, vel=64, fill_last=False)
S.add(D, (tg + 3) * 4, 2, 49, 70, swing=False); S.add(D, (tg + 3) * 4, 0.2, 36, 66, swing=False)
S.build(out, 'd2.mid')
print(jb.report(S))
