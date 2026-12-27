# Iteration 3 (Final Polish): Notturno in G Minor, "The Beekeeper's Garden" — Viola + Cello + Piano, 4/4, ~84 BPM, 26 bars + close
# Focused Day 3 final polish:
# - Vocal cadence polish: replace static repeated A3s in bars 2 and 12 with expressive F#3 leading-tone motion
# - Strengthened motivic unity: echo the signature rising-third sigh in the Coda's closing bar (G3-Bb3-A3-G3)
# - Warmer final tonic resolution: sustain cello G2 through the closing bar alongside viola G3 and rolled piano chord
# - Refined cello bow-shaping: 3-point CC11 expression arch per bar matching the viola, plus morendo taper in Coda/end
# - Subtle phrasing breath before the Coda and smooth tempo taper into the closing chord
import sys, os, json, uuid
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

OUT = os.environ.get('OUT', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'iter3', 'iter3'))

A = [
  ('G:m',   "D4:1 F4:0.5 Eb4:0.5 D4:1.5 Bb3:0.5"),
  ('D:7',   "C4:1 Bb3:0.5 A3:0.5 F#3:1.5 G3:0.5"),
  ('C:m',   "Eb4:1 G4:0.5 F4:0.5 Eb4:1.5 C4:0.5"),
  ('D:7',   "D4:1 C4:0.5 Bb3:0.5 A3:2"),
  ('G:m',   "D4:1 F4:0.5 Eb4:0.5 D4:1 G4:0.5 F4:0.5"),
  ('D:7',   "F#4:1 D4:0.5 C4:0.5 A3:1.5 F#3:0.5"),
]
A1 = [
  ('G:m',   "D4:1.5 F4:0.5 Eb4:0.5 D4:0.5 Bb3:1"),
  ('Eb:M',  "Bb3:1 D4:0.5 C4:0.5 Bb3:1.5 G3:0.5"),
  ('C:m',   "Eb4:1.5 G4:0.5 F4:0.5 Eb4:0.5 C4:1"),
  ('D:7',   "C4:1.5 Bb3:0.5 A3:1 F#3:1"),
  ('G:m',   "D4:1 F4:0.5 Eb4:0.5 D4:0.5 Bb3:0.5 G3:1"),
  ('D:7',   "C4:1 Bb3:0.5 A3:0.5 F#3:1 A3:1"),
]
B = [
  ('Bb:M',  "r:1 Bb3:1 D4:1.5 C4:0.5"),
  ('F:M',   "A3:1 C4:0.5 Bb3:0.5 A3:1.5 F3:0.5"),
  ('G:m',   "Bb3:1 D4:0.5 C4:0.5 Bb3:1.5 G3:0.5"),
  ('Eb:M',  "G3:1 Bb3:0.5 C4:0.5 Bb3:1.5 G3:0.5"),
  ('C:m',   "C4:1 Eb4:0.5 D4:0.5 C4:1.5 G3:0.5"),
  ('D:7',   "A3:1 C4:0.5 Bb3:0.5 A3:1.5 F#3:0.5"),
]
A2 = [
  ('G:m',   "D4:1 F4:0.5 Eb4:0.5 D4:0.5 G4:0.5 F4:0.5 Eb4:0.5"),
  ('Eb:M',  "Eb4:1 G4:0.5 F4:0.5 Eb4:1.5 Bb3:0.5"),
  ('C:m',   "Eb4:1 G4:0.5 F4:0.5 Eb4:1 D4:0.5 C4:0.5"),
  ('D:7',   "D4:1 C4:0.5 Bb3:0.5 A3:1.5 F#3:0.5"),
]
CO = [
  ('G:m',   "D4:1.5 F4:0.5 Eb4:0.5 D4:0.5 Bb3:1"),
  ('C:m',   "C4:1.5 Eb4:0.5 D4:0.5 C4:0.5 G3:1"),
  ('D:7',   "A3:1.5 C4:0.5 Bb3:0.5 A3:0.5 F#3:1"),
  ('G:m',   "G3:1 Bb3:0.5 A3:0.5 G3:2"),
]
END = [('G:m', "G3:4")]

VC = [
  # A (6 bars): cello silent
  "r:4","r:4","r:4","r:4","r:4","r:4",
  # A1 (6 bars): cello enters, warm low answering line
  "G2:2 D3:1 Bb2:1",
  "Eb2:2 Bb2:1 G2:1",
  "C2:2 G2:1 Eb3:1",
  "D2:2 A2:1 C3:1",
  "G2:1 Bb2:1 D3:1 Bb2:1",
  "D2:2 F#2:1 A2:1",
  # B (6 bars): cello sings the hook in Bb major (bars 13-14), then weaves bass/tenor dialogue
  "F3:1 D4:0.5 C4:0.5 Bb3:1.5 F3:0.5",
  "A3:1 G3:0.5 F3:0.5 F3:1.5 C3:0.5",
  "G2:2 D3:1 Bb2:1",
  "Eb2:2 Bb2:1 G2:1",
  "C2:2 G2:1 Eb3:1",
  "D2:1 F#2:1 A2:1 C3:1",
  # A2 (4 bars): imitative cello countermelody echoing the hook's sigh
  "G2:1 Bb2:0.5 A2:0.5 G2:1 D3:1",
  "Eb2:1 G2:0.5 F2:0.5 Eb2:1 Bb2:1",
  "C2:1 Eb2:0.5 D2:0.5 C2:1 G2:1",
  "D2:1 F#2:0.5 G2:0.5 A2:1 D3:1",
  # Coda (4 bars) + END (1 bar): sustained cello tonic resonance on the close
  "G2:2 D3:1 Bb2:1",
  "C2:2 G2:1 Eb2:1",
  "D2:2 A2:1 F#2:1",
  "G2:2 D3:2",
  "G2:4",
]

plan = [
  ('A, G minor',          A,   (56, 68), 84, ('cav', 36, 54),      2),
  ('A1, cello enters',    A1,  (60, 75), 84, ('ser', 36, 54),      2),
  ('B, Bb major duet',    B,   (56, 72), 82, ('broken8o', 36, 54), 3),
  ('A2, full return',     A2,  (70, 84), 84, ('broken8o2', 36, 54),3),
  ('Coda',                CO,  (60, 40), 75, ('chorale', 36, 52),  6),
  ('end',                 END, (38, 32), 61, ('end2', 36, 50),     0),
]

BREATH_BARS = {6, 12, 18, 22}

def build_iter3(plan, ts, solo, counter, out, agogic, solo_vol=84, bass_boost=1.40, inner_scale=0.56, dyn_depth=15):
    Qn = PPQ
    BAR = Qn * ts[0] * 4 // ts[1]
    beats = ts[0] if ts[1] == 4 else ts[0] // 3
    bl = BAR // beats
    M, PN, CM = [], [], []
    tempos, chords, sections = [], [], []
    bar = 0
    ccM = [(91, 0, 42), (7, 0, solo_vol)]
    ccC = [(91, 0, 42), (7, 0, counter[3])]
    ccP = [(91, 0, 44)]

    for name, bars, dyn, bpm, lh_spec, rit in plan:
        n = len(bars)
        t0 = bar * BAR
        sections.append({'name': name, 'startBar': bar + 1, 'bars': n})
        for k, (c, txt) in enumerate(bars):
            t = t0 + k * BAR
            bar_num = bar + k + 1
            x = k / max(1, n - 1)
            lv = int(dyn[0] + (dyn[1] - dyn[0]) * x)
            if name == 'Coda':
                b = bpm - (k * 4.0)
            else:
                b = bpm - (rit * (k - n + 3) if k >= n - 2 else 0)
            for j, f in enumerate(agogic):
                breath = 0.90 if (bar_num in BREATH_BARS and j == beats - 1) else 1.0
                tempos.append((t + j * bl, round(b * f * breath, 1)))
            chords.append((t, t + BAR, c))
            viola_adj = -12 if (name.startswith('B,') and k in (0, 1)) else 0
            cello_adj = +10 if (name.startswith('B,') and k in (0, 1)) else (+5 if name.startswith('A2,') else (-6 if name == 'end' else 0))
            arch = lambda tt, lv=lv, va=viola_adj, t0=t0: max(30, min(115, int(lv + va + 8 + dyn_depth * (lambda y: y / 0.6 if y < 0.6 else (1 - y) / 0.4)((((tt - t0) % (4 * BAR)) / (4 * BAR))))))
            ns, te = mel(txt, t, Qn, arch)
            assert te == t + BAR, (name, k, te - t)
            for q in ns:
                q[1] = int(q[1] / 0.95 * 0.97)
            M.extend(ns)
            if name == 'end':
                ccM += [(11, t, 76), (11, t + BAR // 2, 64), (11, t + BAR - 60, 48)]
            else:
                ccM += [(11, t, min(127, 70 + lv // 3)), (11, t + BAR // 2, min(127, 84 + lv // 3)), (11, t + BAR - 60, min(127, 72 + lv // 3))]

            cn, ce = mel(counter[2][bar + k], t, Qn, lambda tt, lv=lv, ca=cello_adj: max(30, min(115, lv + 2 + ca)))
            assert ce == t + BAR, ('counter', bar + k, ce - t)
            for q in cn:
                q[1] = int(q[1] / 0.95 * 0.97)
            CM.extend(cn)
            if name == 'end':
                ccC += [(11, t, 74), (11, t + BAR // 2, 62), (11, t + BAR - 60, 46)]
            else:
                ccC += [(11, t, min(127, 70 + (lv + cello_adj) // 3)), (11, t + BAR // 2, min(127, 83 + (lv + cello_adj) // 3)), (11, t + BAR - 60, min(127, 71 + (lv + cello_adj) // 3))]

            P, bs = chord(c)
            g = [y for y in range(36, 48) if y % 12 == bs][0]
            lh, lo, hi = lh_spec
            ccP += [(64, max(0, t - 10), 0), (64, t + 30, 100)]
            tones = [y for y in range(lo, hi + 1) if y % 12 in P][-3:]

            if lh == 'end2':
                PN.append([t, BAR * 2, g - 12, lv + 2])
                PN.append([t, BAR * 2, g, lv - 2])
                arp = [y for y in range(max(lo, g + 1), hi + 1) if y % 12 in P]
                for i, y in enumerate(arp):
                    PN.append([t + (i + 1) * 80, BAR * 2 - (i + 1) * 80, y, lv - 8 + i])
            elif lh == 'cav':
                PN.append([t, BAR - 40, g, lv + 4])
                PN.append([t, BAR - 40, g - 12 if g >= 40 else g + 12, lv - 2])
                for j, idx in ((1, 0), (2, 1), (3, 2)):
                    PN.append([t + j * bl, int(bl * 1.4), tones[idx % len(tones)], lv - 16 + (2 if j == 2 else 0)])
            elif lh == 'ser':
                f5 = g + 7 if (g + 7) % 12 in P else g + 12
                f5 = f5 if f5 < 50 else g
                PN.append([t, 2 * bl - 30, g, lv + 10])
                PN.append([t, BAR - 40, g - 12 if g >= 40 else g + 12, lv + 6])
                PN.append([t + 2 * bl, 2 * bl - 30, f5, lv + 6])
                PN.append([t + 2 * bl, 2 * bl - 30, f5 - 12 if f5 >= 40 else f5 + 12, lv + 2])
                pat = [0, 1, 2, 1, 0, 1, 2, 1]
                for j in range(1, BAR // (Qn // 2)):
                    if j == 4: continue
                    PN.append([t + j * Qn // 2, int(Qn / 2 * 1.6), tones[pat[j % 8] % len(tones)], lv - 16 + (2 if j % 2 == 0 else 0)])
            elif lh == 'broken8o':
                PN.append([t, BAR - 40, g, lv + 4])
                PN.append([t, BAR - 40, g - 12 if g >= 40 else g + 12, lv - 2])
                pat = [0, 1, 2, 1, 0, 1, 2, 1]
                for j in range(1, BAR // (Qn // 2)):
                    PN.append([t + j * Qn // 2, int(Qn / 2 * 1.6), tones[pat[j % 8] % len(tones)], lv - 16 + (2 if j % 2 == 0 else 0)])
            elif lh == 'broken8o2':
                PN.append([t, BAR - 40, g, lv + 9])
                PN.append([t, BAR - 40, g - 12 if g >= 40 else g + 12, lv + 5])
                pat = [0, 1, 2, 1, 0, 1, 2, 1]
                for j in range(1, BAR // (Qn // 2)):
                    PN.append([t + j * Qn // 2, int(Qn / 2 * 1.6), tones[pat[j % 8] % len(tones)], lv - 15 + (2 if j % 2 == 0 else 0)])
            elif lh == 'chorale':
                PN.append([t, BAR - 30, g, lv + 2])
                PN.append([t, BAR - 30, g - 12 if g >= 40 else g + 12, lv - 4])
                for y in tones:
                    PN.append([t + Qn // 4, BAR - Qn // 4 - 30, y, lv - 14])
        bar += n

    ccP += [(64, bar * BAR + BAR, 0)]
    for q in PN:
        if q[2] < 48:
            q[3] = min(120, int(q[3] * bass_boost))
        else:
            q[3] = int(q[3] * inner_scale)
    for arr in (PN, M, CM):
        last = {}
        for nn in sorted(arr, key=lambda q: (q[2], q[0])):
            q = last.get(nn[2])
            if q and nn[0] < q[0] + q[1]:
                q[1] = max(30, nn[0] - q[0] - 10)
            last[nn[2]] = nn

    tr = [
        {'name': solo[0], 'program': solo[1], 'notes': sorted(M), 'ccs': ccM, 'role': 'melody', 'pan': 54},
        {'name': counter[0], 'program': counter[1], 'notes': sorted(CM), 'ccs': ccC, 'role': 'melody', 'pan': 80},
        {'name': 'Piano', 'program': 0, 'notes': sorted(PN), 'ccs': ccP, 'role': 'accompaniment', 'pan': 70},
    ]
    tm = {}
    for a, b in tempos:
        tm[a] = b
    S = {'ts': tuple(ts), 'tempos': sorted(tm.items()), 'tracks': tr}
    out_dir = os.path.dirname(out) or '.'
    os.makedirs(out_dir, exist_ok=True)
    json.dump({'S': S, 'chords': chords, 'sections': sections, 'mel': sorted(M), 'acc': sorted(PN), 'ctr': sorted(CM)}, open(out + '.json', 'w'))
    L = to_midi(S, out + '.mid')
    print(out, 'len %.1fs bars %d' % (L, bar))
    for r in check(S, chords, [solo[0]]):
        print(r)
    P = project(S, 'prj_' + uuid.uuid5(uuid.NAMESPACE_DNS, out).hex[:16], os.path.basename(out), '', '', sections)
    json.dump(P, open(os.path.join(out_dir, 'project.json'), 'w'))

build_iter3(
    plan, (4, 4),
    solo=('Viola', 41),
    counter=('Cello', 42, VC, 98),
    out=OUT,
    agogic=[1.0, 0.985, 1.01, 0.99],
    solo_vol=84,
    bass_boost=1.40,
    inner_scale=0.56,
    dyn_depth=15,
)
