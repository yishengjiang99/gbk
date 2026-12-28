# Draft 2: Rigaudon in B Major, "The Potter's Kiln" — Bassoon + Viola + Piano, 4/4 (alla breve feel), ~96 BPM
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng import *
OUT = os.environ.get('OUT', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'd2', 'd2'))

A = [
  ('B:M',   "B2:1 D#3:1 C#3:0.5 B2:0.5 A2:1"),    # hook, bar 1: rising third, stepwise fall
  ('F#:7',  "G#2:1 A#2:1 C#3:1 E3:1"),            # hook, bar 2: answer climbs back
  ('E:M',   "D#3:1 E3:1 F#3:0.5 E3:0.5 D#3:1"),   # continuation: the sigh shape a third higher
  ('F#:7',  "C#3:1 A#2:1 C#3:1 E3:1"),
  ('B:M',   "B2:1 D#3:0.5 E3:0.5 D#3:1 C#3:0.5 B2:0.5"),  # ornament: passing E3
  ('F#:7',  "A2:1 G#2:1 A#2:1 C#3:1"),
  ('C#:m',  "E3:1 D#3:1 C#3:0.5 B2:0.5 A#2:1"),   # continuation again, falling to the half cadence
  ('F#:7',  "C#3:1 A#2:1 F#2:2"),
]
B = [
  ('E:M',   "E3:1 G#3:1 F#3:0.5 E3:0.5 D#3:1"),   # shift: hook sequenced up a fourth, in E major (viola sings it, bassoon answers)
  ('B:7',   "C#3:1 D#3:1 E3:1 F#3:1"),
  ('A:M',   "C#3:1 E3:1 D#3:0.5 C#3:0.5 B2:1"),   # shift: sequence down a third
  ('F#:7',  "A#2:1 C#3:1 D#3:1 E3:1"),
  ('B:M',   "D#3:1 F#3:1 E3:0.5 D#3:0.5 C#3:1"),  # shift: sequence up a third
  ('F#:7',  "C#3:1 B2:1 A#2:1 C#3:1"),
]
A2 = [
  ('B:M',   "B2:1 D#3:0.5 E3:0.5 D#3:0.5 C#3:0.5 B2:0.5 A2:0.5"),  # fill: passing eighths
  ('F#:7',  "G#2:1 A#2:0.5 B2:0.5 C#3:1 E3:1"),                     # fill
  ('E:M',   "D#3:1 E3:1 F#3:0.5 E3:0.5 D#3:1"),
  ('C#:m',  "C#3:1 B2:1 A#2:1 G#2:1"),
  ('B:M',   "B2:1 D#3:1 C#3:0.5 B2:0.5 A2:1"),    # the one allowed exact repeat of the hook
  ('F#:7',  "G#2:1 A#2:1 C#3:1 E3:1"),
]
TR = [
  ('E:M',   "G#2:1 B2:1 D#3:1 E3:1"),             # trio: bassoon walks under the viola's tune
  ('F#:7',  "C#3:1 B2:1 A#2:1 F#2:1"),
]
CO = [
  ('E:M',   "E3:1 G#3:1 F#3:0.5 E3:0.5 D#3:1"),   # shift: hook up a fourth
  ('F#:7',  "C#3:1 B2:1 A#2:1 C#3:1"),
  ('B:M',   "B2:1 D#3:1 C#3:0.5 B2:0.5 F#2:1"),   # reharmonize: hook closes onto the tonic fifth
  ('B:M',   "B2:4"),
]
END = [('B:M', "B2:4")]

VA = [
  # A: viola silent (bassoon + piano)
  "r:4","r:4","r:4","r:4","r:4","r:4","r:4","r:4",
  # B: viola sings the hook in E major, bassoon answers
  "E3:1 G#3:1 F#3:0.5 E3:0.5 D#3:1",
  "r:2 C#3:1 D#3:1",
  "C#3:1 E3:1 D#3:0.5 C#3:0.5 B2:1",
  "r:2 A#2:1 C#3:1",
  "D#3:1 F#3:1 E3:0.5 D#3:0.5 C#3:1",
  "C#3:2 A#2:2",
  # A2: viola countermelody under the bassoon
  "F#3:2 E3:1 D#3:1",
  "E3:1 D#3:1 C#3:2",
  "B2:1 C#3:1 D#3:1 B2:1",
  "C#3:2 E3:1 D#3:1",
  "D#3:2 C#3:1 B2:1",
  "C#3:1 B2:1 A#2:1 C#3:1",
  # Trio: viola takes the tune (musette drone in the piano)
  "B2:1 D#3:1 E3:1 G#3:1",
  "F#3:1 E3:1 D#3:1 C#3:1",
  # Coda
  "G#3:1 F#3:1 E3:1 D#3:1",
  "C#3:1 E3:1 C#3:1 A#2:1",
  "D#3:1 F#3:1 D#3:1 B2:1",
  "F#3:4",
  "r:4",
]
plan = [
  ('A, B major',          A,   (58, 72), 96, ('bour', 36, 55), 0),
  ('B, viola sings',      B,   (60, 76), 96, ('gav', 36, 55), 0),
  ('A2, return',          A2,  (70, 86), 96, ('bour', 36, 55), 0),
  ('Trio, viola',         TR,  (56, 66), 92, ('musette', 36, 52), 0),
  ('Coda',                CO,  (66, 46), 90, ('chorale', 36, 52), 6),
  ('end',                 END, (42, 36), 80, ('end2', 36, 50), 0),
]
build(plan, (4, 4), solo=('Bassoon', 70), counter=('Viola', 41, VA, 92), out=OUT,
      solo_vol=94, bass_boost=1.5, inner_scale=0.66, dyn_depth=14)

import json, uuid
from lib import to_midi, project
D = json.load(open(OUT + '.json'))
for t in D['S']['tracks']:
    if t['name'] in ('Viola', 'Piano'):
        for n in t['notes']:
            if n[2] < 48: n[3] = min(120, int(round(n[3] * 1.10)))
json.dump(D, open(OUT + '.json', 'w'))
to_midi(D['S'], OUT + '.mid')
Pj = project(D['S'], 'prj_' + uuid.uuid5(uuid.NAMESPACE_DNS, OUT).hex[:16], 'Rigaudon in B Major, "The Potter\'s Kiln"', 'B major', 'rustic, lively', D['sections'])
json.dump(Pj, open(os.path.join(os.path.dirname(OUT), 'project.json'), 'w'))
