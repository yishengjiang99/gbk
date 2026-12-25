# Draft 2: Mélodie in E-flat Major, "The Saddler's Workshop" — Bassoon + Cello + Piano, 3/4, ~76 BPM
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng import *
OUT = os.environ.get('OUT', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'd2', 'd2'))

# Hook: rising-third sigh Eb3-G3-Bb3 | Ab3-G3-F3, answered by G3-F3-D3 | Eb3
A = [
  ('Eb:M',  "Eb3:1 G3:1 Bb3:1"),
  ('Bb:7',  "Ab3:1 G3:1 F3:1"),
  ('Ab:M',  "G3:1 F3:1 D3:1"),
  ('Eb:M',  "Eb3:2 r:1"),
  ('Eb:M',  "Eb3:1 G3:0.5 Ab3:0.5 Bb3:1"),
  ('Ab:M',  "C4:1 Bb3:1 Ab3:1"),
  ('Bb:7',  "G3:1 F3:1 D3:1"),
  ('Eb:M',  "Eb3:2 r:1"),
]
A1 = [
  ('Eb:M',  "Eb3:1 F3:0.5 G3:0.5 Bb3:1"),
  ('C:m',   "C4:1 Bb3:1 G3:1"),
  ('Ab:M',  "G3:1 Bb3:0.5 Ab3:0.5 F3:1"),
  ('Bb:7',  "G3:1.5 F3:0.5 D3:1"),
  ('Eb:M',  "Eb3:1 G3:1 Bb3:1"),
  ('Bb:7',  "Ab3:1 G3:1 F3:1"),
  ('Eb:M',  "G3:1 Eb3:2"),
]
B = [
  ('C:m',   "C3:1 Eb3:1 G3:1"),
  ('G:7',   "F3:1 Eb3:1 D3:1"),
  ('F:m',   "Eb3:1 D3:1 C3:1"),
  ('C:m',   "C3:2 r:1"),
  ('Ab:M',  "C4:1 Bb3:0.5 Ab3:0.5 G3:1"),
  ('F:m',   "Ab3:1 G3:1 F3:1"),
  ('Bb:7',  "F3:1 D3:1 F3:1"),
]
A2 = [
  ('Eb:M',  "Eb3:1 G3:0.5 Ab3:0.5 Bb3:0.5 Ab3:0.5"),
  ('Ab:M',  "G3:1 F3:1 Eb3:1"),
  ('C:m',   "C3:1 Eb3:1 G3:1"),
  ('Bb:7',  "Ab3:1 G3:1 F3:1"),
  ('Eb:M',  "Eb3:1 G3:1 Bb3:1"),
  ('Bb:7',  "Ab3:1 F3:1 D3:1"),
]
CO = [
  ('Ab:M',  "Eb3:1 G3:1 Bb3:1"),
  ('Eb:M',  "Ab3:1 G3:1 Eb3:1"),
  ('Bb:7',  "F3:1 D3:1 F3:1"),
  ('Eb:M',  "Eb3:3"),
]
END = [('Eb:M', "Eb3:3")]

VC = [
  # A: cello grounds the bass with sustained low roots
  "Eb2:3","Bb1:3","Ab2:3","Eb2:3","Eb2:3","Ab2:3","Bb1:3","Eb2:3",
  # A1: low answering line
  "Eb2:2 Bb2:1",
  "C2:2 G2:1",
  "Ab2:2 Eb2:1",
  "Bb1:2 F2:1",
  "Eb2:1 G2:1 Bb2:1",
  "Bb1:2 D2:1",
  "Eb2:3",
  # B: cello sings the hook in C minor
  "G2:1 Bb2:1 D3:1",
  "C3:1 Bb2:1 G2:1",
  "Ab2:1 C3:1 Eb3:1",
  "G2:2 r:1",
  "Eb3:1 D3:1 C3:1",
  "C3:1 Ab2:1 F2:1",
  "Bb2:1 F2:1 D2:1",
  # A2: countermelody
  "Eb2:2 G2:1",
  "Ab2:1 G2:1 Eb2:1",
  "C2:2 G2:1",
  "Bb1:1 D2:1 F2:1",
  "Eb2:1 Bb2:1 G2:1",
  "Bb1:2 F2:1",
  # Coda
  "Ab2:2 Eb2:1",
  "Eb2:2 Bb1:1",
  "Bb1:2 F2:1",
  "Eb2:3",
  "r:3",
]
plan = [
  ('A, Eb major',        A,   (56, 70), 76, ('land', 36, 55), 2),
  ('A1, cello enters',   A1,  (62, 78), 76, ('aria', 36, 55), 2),
  ('B, C minor',         B,   (58, 76), 74, ('broken8o', 36, 55), 3),
  ('A2, return',         A2,  (72, 88), 76, ('aria', 36, 55), 3),
  ('Coda',               CO,  (60, 42), 70, ('chorale', 36, 52), 6),
  ('end',                END, (40, 34), 60, ('end2', 36, 50), 0),
]
build(plan, (3, 4), solo=('Bassoon', 70),
      counter=('Cello', 42, VC, 100),
      out=OUT, agogic=[1.0, 0.985, 1.01], solo_vol=92, bass_boost=1.4, inner_scale=0.66, dyn_depth=16)

# post-pass: reinforce the 60-250 Hz low end (cello and piano bass below C3 a little louder)
import json
from lib import to_midi, project
D = json.load(open(OUT + '.json'))
for t in D['S']['tracks']:
    if t['name'] in ('Cello', 'Piano'):
        for n in t['notes']:
            if n[2] < 48: n[3] = min(120, int(round(n[3] * 1.12)))
    if t['name'] == 'Cello':
        for c in t['ccs']:
            if c[0] == 7: c[2] = 110
json.dump(D, open(OUT + '.json', 'w'))
to_midi(D['S'], OUT + '.mid')
import uuid
Pj = project(D['S'], 'prj_' + uuid.uuid5(uuid.NAMESPACE_DNS, OUT).hex[:16], os.path.basename(OUT), '', '', D['sections'])
json.dump(Pj, open(os.path.join(os.path.dirname(OUT), 'project.json'), 'w'))
