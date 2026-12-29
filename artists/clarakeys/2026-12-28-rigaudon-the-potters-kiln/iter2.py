# Iteration 2: Rigaudon in B Major, "The Potter's Kiln" — Bassoon + Viola + Piano, 4/4 (alla breve feel), ~96 BPM
import sys, os, json, uuid
CUR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, CUR)
from eng import *
from lib import to_midi, project

OUT = os.environ.get('OUT', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'iter2'))

A = [
  ('B:M',    "B2:1 D#3:1 C#3:0.5 B2:0.5 A2:1"),              # 1: hook statement (rising third, stepwise fall)
  ('F#:7',   "G#2:1 A#2:1 C#3:1 E3:0.5 r:0.5"),              # 2: climbing answer + phrase breath
  ('E:M',    "D#3:1 E3:1 F#3:0.5 E3:0.5 D#3:1"),             # 3: continuation sigh a third higher
  ('F#:7',   "C#3:1 A#2:1 C#3:1 E3:0.5 r:0.5"),              # 4: answer + breath
  ('B:M',    "B2:1 D#3:0.5 E3:0.5 D#3:1 C#3:0.5 B2:0.5"),    # 5: ornamented hook (passing E3)
  ('G#:7',   "G#2:1 C3:1 D#3:1 F#3:1"),                      # 6: colour chord V7/ii (G#7 -> C#m)
  ('C#:m',   "C#3:1 E3:1 D#3:0.5 C#3:0.5 B2:1"),             # 7: hook sigh echoed in C# minor
  ('F#:7',   "A#2:1 C#3:1 F#2:1.5 r:0.5"),                   # 8: half cadence + breath
]
B = [
  ('E:M',    "E3:1 G#3:1 F#3:0.5 E3:0.5 D#3:1"),             # 9: hook shifted up a fourth in E major
  ('B:7',    "B2:1 D#3:1 F#3:1 A3:0.5 r:0.5"),               # 10: climbing answer + breath
  ('G#:m',   "B2:1 D#3:1 C#3:0.5 B2:0.5 G#2:1"),             # 11: hook reharmonized in G# minor (vi)
  ('C#:7',   "G#2:1 B2:1 C#3:1 F3:0.5 r:0.5"),               # 12: secondary dominant V7/V (C#7) answer + breath
  ('B:M/F#', "D#3:1 F#3:1 E3:0.5 D#3:0.5 C#3:1"),            # 13: hook shifted up a third over cadential 6/4
  ('F#:7',   "C#3:1 B2:1 A#2:1 C#3:0.5 r:0.5"),              # 14: cadential turn + breath
]
A2 = [
  ('B:M',    "B2:1 D#3:0.5 E3:0.5 D#3:0.5 C#3:0.5 B2:0.5 A2:0.5"),  # 15: filled passing eighths
  ('F#:7',   "G#2:1 A#2:0.5 B2:0.5 C#3:1 E3:1"),                    # 16: filled answer
  ('E:M',    "D#3:1 E3:1 F#3:0.5 E3:0.5 D#3:1"),                    # 17: continuation
  ('C#:m',   "C#3:1 E3:1 D#3:0.5 C#3:0.5 G#2:1"),                   # 18: sigh echo in C#m
  ('B:M',    "B2:1 D#3:1 C#3:0.5 D#3:0.5 B2:0.5 A2:0.5"),           # 19: lightly ornamented hook return
  ('F#:7',   "G#2:1 A#2:1 C#3:1 E3:0.5 r:0.5"),                     # 20: breath before Trio
]
TR = [
  ('E:M',    "B2:1 E3:1 D#3:0.5 C#3:0.5 B2:1"),              # 21: Trio musette — hook variant in E major
  ('B:M/D#', "G#2:1 B2:1 D#3:1 F#3:0.5 r:0.5"),              # 22: climbing answer over B/D#
  ('G#:m',   "B2:1 D#3:1 C#3:0.5 B2:0.5 G#2:1"),             # 23: G# minor shadow
  ('E:m',    "G2:1 B2:1 A2:0.5 G2:0.5 E2:1"),                # 24: E minor modal shadow (deep bassoon E2)
  ('B:M/F#', "B2:1 D#3:1 C#3:0.5 B2:0.5 F#2:1"),             # 25: return over F# bass
  ('F#:7',   "A#2:1 C#3:1 E3:1 C#3:0.5 r:0.5"),              # 26: gentle dominant turnaround
]
CO = [
  ('E:M',    "E3:1 G#3:1 F#3:0.5 E3:0.5 D#3:1"),             # 27: hook shifted up a fourth
  ('F#:7',   "C#3:1 B2:1 A#2:1 C#3:1"),                      # 28: settling answer
  ('B:M',    "B2:1 D#3:1 C#3:0.5 B2:0.5 F#2:1"),             # 29: hook closes onto tonic fifth
  ('B:M',    "B2:4"),                                         # 30: tonic hold
]
END = [('B:M', "B2:4")]                                       # 31: closing resonance

VA = [
  # A (8 bars): viola silent (bassoon + piano)
  "r:4","r:4","r:4","r:4","r:4","r:4","r:4","r:4",
  # B (6 bars): viola enters warmly, singing harmony and sigh echoes
  "G#3:2 F#3:1 E3:1",
  "D#3:1 F#3:1 E3:0.5 D#3:0.5 B2:1",
  "G#3:1 B3:1 A#3:0.5 G#3:0.5 F#3:1",
  "F3:1 G#3:1 F#3:0.5 F3:0.5 C#3:1",
  "F#3:2 E3:1 D#3:1",
  "E3:1 D#3:1 C#3:1.5 r:0.5",
  # A2 (6 bars): viola countermelody under the bassoon
  "F#3:2 E3:1 D#3:1",
  "E3:1 D#3:1 C#3:2",
  "G#3:1 F#3:1 E3:1 B2:1",
  "E3:2 D#3:1 C#3:1",
  "F#3:2 E3:1 D#3:1",
  "E3:1 C#3:1 A#2:1.5 r:0.5",
  # Trio (6 bars): viola sings lyrical musette hook variant over drone
  "E3:1 G#3:1 F#3:0.5 E3:0.5 B2:1",
  "D#3:1 F#3:1 E3:1 D#3:1",
  "G#3:2 F#3:1 D#3:1",
  "E3:1 G3:1 F#3:0.5 E3:0.5 B2:1",
  "D#3:2 C#3:1 B2:1",
  "C#3:1 E3:1 D#3:1 C#3:1",
  # Coda (4 bars) + End (1 bar)
  "G#3:1 F#3:1 E3:1 D#3:1",
  "E3:1 D#3:1 C#3:1 A#2:1",
  "D#3:1 F#3:1 D#3:1 B2:1",
  "F#3:4",
  "r:4",
]

plan = [
  ('A, B major',          A,   (50, 66), 96, ('rig', 36, 54), 0),
  ('B, viola sings',      B,   (62, 82), 96, ('rig_b', 36, 54), 0),
  ('A2, return',          A2,  (78, 96), 96, ('rig', 36, 54), 0),
  ('Trio, musette',       TR,  (44, 56), 90, ('musette2', 36, 51), 0),
  ('Coda',                CO,  (62, 40), 88, ('chorale2', 36, 51), 6),
  ('end',                 END, (36, 32), 78, ('end2', 36, 50), 0),
]

build(plan, (4, 4), solo=('Bassoon', 70), counter=('Viola', 41, VA, 90), out=OUT,
      solo_vol=94, bass_boost=1.65, inner_scale=0.58, dyn_depth=15)

D = json.load(open(OUT + '.json'))
for t in D['S']['tracks']:
    if t['name'] == 'Piano':
        for n in t['notes']:
            if n[2] < 48: n[3] = min(124, int(round(n[3] * 1.12)))
json.dump(D, open(OUT + '.json', 'w'))
to_midi(D['S'], OUT + '.mid')
Pj = project(D['S'], 'prj_' + uuid.uuid5(uuid.NAMESPACE_DNS, 'clarakeys-rigaudon-the-potters-kiln').hex[:16],
             'Rigaudon in B Major, "The Potter\'s Kiln"', 'B major', 'rustic, lively', D['sections'])
json.dump(Pj, open(os.path.join(os.path.dirname(OUT), 'project.json'), 'w'))
