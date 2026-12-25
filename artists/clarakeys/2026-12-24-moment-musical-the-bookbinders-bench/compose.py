# Iteration 4: French Horn + Cello + Piano Trio, Moment Musical in C Minor, "The Bookbinder's Bench"
# 6/8, 78 quarter-BPM, 36 bars
# Focus: deepen the low end (low-grounded sicilL opening, held low octaves under the cello solo, fuller cello),
#        rubato/tempo breathing + dynamic shaping + Horn-Cello handoff around the B-section cello solo (bars 17-24),
#        smooth A2 re-entry (bar 25) and a naturally breathing Coda ritardando/fade (bars 31-36).
import sys, os
sys.path.insert(0, '/workspace/clara-weekly/current')
from eng import *

OUT = os.environ.get('ITER4_OUT', '/workspace/clara-weekly/current/iter4/iter4')

A = [
  ('C:m',    "G3:0.5 Eb4:1 D4:0.5 C4:1"),
  ('G:m',    "Bb3:1.5 Ab3:0.5 G3:1"),
  ('F:m',    "C4:0.5 Ab4:1 G4:0.5 F4:1"),
  ('G:7',    "D4:2 r:1"),
  ('C:m',    "G3:0.5 Eb4:1 D4:0.5 C4:1"),
  ('Ab:M',   "Eb4:1.5 C4:0.5 Ab3:1"),
  ('G:7',    "G3:0.5 Eb4:1 D4:0.5 B3:1"),
  ('C:m',    "C4:2 r:1"),
]
A1 = [
  ('C:m',    "G3:0.5 Eb4:1 D4:0.5 C4:1"),
  ('Ab:M7',  "C4:1.5 Bb3:0.5 Ab3:1"),
  ('F:m',    "C4:0.5 Ab4:1 G4:0.5 F4:1"),
  ('G:7',    "G3:1.5 B3:0.5 D4:1"),
  ('C:m/Eb', "G3:0.5 Eb4:0.5 D4:0.5 C4:0.5 Bb3:1"),
  ('F:m7',   "C4:1.5 Bb3:0.5 Ab3:1"),
  ('G:7',    "G3:0.5 Eb4:1 D4:0.5 B3:1"),
  ('C:m',    "C4:2 r:1"),
]
B = [
  ('Ab:M',   "Eb3:0.5 C4:1 Bb3:0.5 Ab3:1"),
  ('Eb:M',   "G3:1.5 F3:0.5 Eb3:1"),
  ('F:m',    "r:3"),
  ('Db:M',   "r:3"),
  ('Bb:m',   "F3:0.5 Db4:1 C4:0.5 Bb3:1"),
  ('F:m',    "C4:1.5 Bb3:0.5 Ab3:1"),
  ('D:d7',   "Ab3:0.5 F4:1 D4:0.5 B3:1"),
  ('G:7',    "G3:1.5 B3:0.5 D4:1"),
]
A2 = [
  ('C:m',    "G3:0.5 Eb4:1 D4:0.5 C4:1"),
  ('G:m/Bb', "D4:0.5 Bb3:1 Ab3:0.5 G3:1"),
  ('F:m/Ab', "C4:0.5 Ab4:1 G4:0.5 F4:1"),
  ('G:7',    "D4:1.5 C4:0.5 B3:1"),
  ('C:m/G',  "G3:0.5 Eb4:0.5 F4:0.5 D4:0.5 C4:1"),
  ('G:7',    "G3:0.5 Eb4:1 D4:0.5 B3:1"),
]
CO = [
  ('C:m',    "G3:0.5 Eb4:1.5 D4:0.5 C4:0.5"),
  ('F:m',    "Ab3:1.5 G3:0.5 F3:1"),
  ('G:7',    "G3:1.5 F3:0.5 D3:1"),
  ('C:m',    "r:3"),
  ('C:m',    "r:3"),
]
END = [('C:m', "r:3")]

VC_A = ["r:3"] * 8
VC_A1 = [
  "C2:1.5 G2:0.5 Ab2:0.5 G2:0.5",
  "Ab2:1 Eb3:1 D3:0.5 C3:0.5",
  "F2:1.5 C3:0.5 Bb2:0.5 Ab2:0.5",
  "G2:1.5 F2:0.5 D2:1",
  "Eb2:1 G2:0.5 Eb3:0.5 D3:0.5 C3:0.5",
  "F2:1.5 C3:0.5 Bb2:0.5 Ab2:0.5",
  "G2:1.5 D3:0.5 C3:0.5 B2:0.5",
  "C2:1.5 G2:0.5 Eb2:1",
]
VC_B = [
  "Ab2:1.5 Eb3:0.5 Db3:0.5 C3:0.5",
  "Eb2:1.5 Bb2:0.5 Ab2:0.5 G2:0.5",
  "C3:0.5 Ab3:1 G3:0.5 F3:1",      # cello solo: motif sung in the tenor
  "F3:1.5 Eb3:0.5 Db3:1",
  "Bb2:1.5 F3:0.5 Eb3:0.5 Db3:0.5",
  "F2:1.5 C3:0.5 Bb2:0.5 Ab2:0.5",
  "F2:1.5 Ab2:0.5 G2:0.5 F2:0.5",
  "G2:1.5 D3:0.5 B2:1",
]
VC_A2 = [
  "C2:1.5 G2:0.5 Eb3:0.5 D3:0.5",
  "Bb2:1.5 D3:0.5 C3:0.5 Bb2:0.5",
  "Ab2:1.5 C3:0.5 Bb2:0.5 Ab2:0.5",
  "G2:1.5 F2:0.5 D2:1",
  "G2:1 C3:0.5 Eb3:0.5 D3:0.5 C3:0.5",
  "G2:1.5 D3:0.5 B2:1",
]
VC_CO = [
  "C2:1.5 G2:0.5 Eb2:1",
  "F2:1.5 C3:0.5 Ab2:1",
  "G2:1.5 D2:1.5",
  "C2:3",
  "r:3",
]
VC_END = ["r:3"]

plan = [
  ('A, C minor',        A,   (54, 72), 78, ('sicilL', 36, 52), 2),
  ('A1, cello enters',  A1,  (64, 82), 78, ('sicil2', 36, 53), 3),
  ('B, Ab major',       B,   (56, 84), 76, ('ball',   36, 54), 4),
  ('A2, full return',   A2,  (78, 98), 78, ('sicil3', 36, 54), 4),
  ('Coda',              CO,  (56, 36), 70, ('past',   36, 50), 6),
  ('end',               END, (42, 34), 60, ('end2',   36, 50), 0),
]
build(plan, (6, 8), solo=('French Horn', 60),
      counter=('Cello', 42, VC_A + VC_A1 + VC_B + VC_A2 + VC_CO + VC_END, 96),
      out=OUT,
      agogic=[1.0, 0.985], solo_vol=90, bass_boost=1.32, inner_scale=0.66, dyn_depth=18)

# ---------------- Iteration 4 post-pass: balance, rubato, handoff phrasing, coda breath ----------------
import json
from lib import to_midi, project
BAR = 1440
D = json.load(open(OUT + '.json'))
S = D['S']
tr = {t['name']: t for t in S['tracks']}
H, C, P = tr['French Horn'], tr['Cello'], tr['Piano']
bar_of = lambda n: n[0] // BAR

def scale_notes(T, bars, f, pred=lambda n: True):
    for n in T['notes']:
        if bar_of(n) + 1 in bars and pred(n):
            n[3] = max(1, min(127, int(round(n[3] * f))))

def scale_bar_ramp(T, bar, f0, f1):
    """velocity multiplier gliding from f0 at the bar start to f1 at the bar end"""
    for n in T['notes']:
        if bar_of(n) + 1 == bar:
            x = (n[0] - (bar - 1) * BAR) / BAR
            n[3] = max(1, min(127, int(round(n[3] * (f0 + (f1 - f0) * x)))))

# 1) Low-end balance: fuller cello (CC7 90 -> 96); slightly softer piano bass in A/A1 keeps attacks warm (centroid)
for c in C['ccs']:
    if c[0] == 7: c[2] = 96
scale_notes(P, set(range(1, 17)), 0.94, lambda n: n[2] < 48)

# 2) B section (bars 17-24) Horn-Cello handoff phrasing
scale_bar_ramp(H, 18, 1.0, 0.88)      # Horn yields, diminuendo into the cello solo
scale_notes(P, {18}, 0.94)            # piano eases with it
scale_bar_ramp(C, 19, 1.10, 1.18)     # cello solo enters songfully and swells
scale_bar_ramp(C, 20, 1.18, 1.04)     # ...and sighs back down to hand the line back
scale_notes(P, {19, 20}, 0.90, lambda n: n[2] >= 48)   # tenor accompaniment steps back under the solo
scale_notes(P, {19, 20}, 1.04, lambda n: n[2] < 48)    # while the low bass stays grounded
scale_notes(H, {21}, 0.93)            # Horn re-enters dolce after the solo
scale_notes(C, {21}, 0.92)            # cello steps back to accompaniment register
scale_bar_ramp(H, 24, 1.0, 0.93)      # Horn relaxes on the dominant before the return
scale_notes(H, {25}, 0.95)            # A2 re-entry begins gently, then blooms

# 3) Coda: progressive fade (bars 34-36)
scale_notes(P, {34}, 0.94); scale_notes(P, {35}, 0.86); scale_notes(P, {36}, 0.80)
scale_notes(C, {34}, 0.92)

# 4) Rubato / tempo breathing (quarter-note BPM per dotted-quarter beat)
RUBATO = {
    17: (75.5, 74.6),   # settle into Ab major
    18: (74.0, 72.2),   # relax, handing over to the cello
    19: (71.8, 72.6),   # cello solo breathes
    20: (72.4, 70.6),   # solo exhales
    21: (74.5, 73.8),   # Horn returns
    22: (75.5, 74.6),
    23: (74.0, 72.6),   # broaden
    24: (71.5, 70.2),   # dominant held
    25: (74.0, 76.8),   # A2 re-entry eases in, then a tempo
    32: (68.5, 67.4),   # coda: gradual ritardando instead of a late two-step drop
    33: (66.0, 64.4),
    34: (62.0, 60.0),
    35: (57.5, 55.0),
    36: (52.5, 49.5),   # final chord keeps broadening (no tempo jump back up)
}
tm = dict(S['tempos'])
for b, (t1, t2) in RUBATO.items():
    t0 = (b - 1) * BAR
    tm[t0] = t1; tm[t0 + BAR // 2] = t2
S['tempos'] = sorted(tm.items())

json.dump(D, open(OUT + '.json', 'w'))
L = to_midi(S, OUT + '.mid')
print('post: len %.1fs' % L)
for r in check(S, [tuple(c) for c in D['chords']], ['French Horn', 'Cello']): print(r)
import os, uuid
Pj = project(S, 'prj_' + uuid.uuid5(uuid.NAMESPACE_DNS, OUT).hex[:16], os.path.basename(OUT), '', '', D['sections'])
json.dump(Pj, open(os.path.join(os.path.dirname(OUT), 'project.json'), 'w'))
