# Draft 3: Idyll in A-flat Major, "The Shepherd's Lane" — Clarinet + Cello + Piano, 6/8, Andantino ~84 BPM (quarter)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng import *
OUT = os.environ.get('OUT', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'd3', 'd3'))

A = [
  ('Ab:M',  "Ab3:1 C4:0.5 Bb3:0.5 Ab3:1"),     # hook, bar 1: rising third, gentle turn back
  ('Eb:7',  "Gb3:1 Eb3:1 G3:1"),               # hook, bar 2: answer dips and rises through the leading tone
  ('Db:M',  "F3:1 Ab3:0.5 Bb3:0.5 Ab3:1"),
  ('Eb:7',  "G3:2 Bb3:1"),
  ('Ab:M',  "Ab3:1 C4:0.5 Db4:0.5 C4:0.5 Bb3:0.5"),  # ornament: passing Db4
  ('F:m',   "C4:1 Ab3:1 F3:1"),
  ('Bb:m',  "Db4:1 C4:1 Bb3:1"),
  ('Eb:7',  "Bb3:1 G3:1 Eb3:1"),
]
A1 = [
  ('Ab:M',  "Ab3:0.5 C4:0.5 Db4:0.5 C4:0.5 Bb3:0.5 Ab3:0.5"),  # ornament: upper neighbour Db4
  ('Db:M',  "F3:1 Ab3:1 Bb3:1"),                            # reharmonize: answer over D-flat
  ('Bb:m7', "Db4:1.5 C4:0.5 Bb3:1"),
  ('Eb:7',  "G3:1 Bb3:1 Db4:1"),
  ('Ab:M',  "Ab3:1 C4:0.5 Bb3:0.5 Ab3:1"),                  # the one allowed exact repeat
  ('Eb:7',  "Gb3:1 Eb3:2"),
]
B = [
  ('F:m',   "F3:1 Ab3:0.5 G3:0.5 F3:1"),       # shift: hook in F minor, down a third
  ('C:7',   "Eb3:1 C3:1 E3:1"),
  ('Db:M',  "F3:1 Ab3:0.5 Bb3:0.5 Ab3:1"),
  ('Eb:7',  "G3:1 Bb3:1 Db4:1"),
  ('Ab:M',  "C4:1 Bb3:0.5 Ab3:0.5 Gb3:1"),
  ('Eb:7',  "G3:2 Bb3:1"),
]
A2 = [
  ('Ab:M',  "Ab3:0.5 C4:0.5 Db4:0.5 C4:0.5 Bb3:0.5 Ab3:0.5"),  # fill: descending passing eighths
  ('Db:M',  "F3:1 Ab3:0.5 Bb3:0.5 Ab3:1"),
  ('F:m',   "C4:1 Ab3:0.5 G3:0.5 F3:1"),
  ('Eb:7',  "G3:1 Bb3:1 Db4:1"),
  ('Ab:M',  "Ab3:1 C4:0.5 Bb3:0.5 Ab3:1"),
]
CO = [
  ('Db:M',  "F3:1 Ab3:0.5 Gb3:0.5 F3:1"),      # reharmonize: hook over D-flat
  ('Eb:7',  "Eb3:1 G3:1 Bb3:1"),
  ('Ab:M',  "C4:1 Bb3:1 Ab3:1"),
  ('Ab:M',  "Ab3:3"),
]
END = [('Ab:M', "Ab3:3")]

VC = [
  # A: cello grounds with sustained low roots
  "Ab2:3","Eb2:3","Db2:3","Eb2:3","Ab2:3","F2:3","Bb1:3","Eb2:3",
  # A1: low answering line
  "Ab2:2 Eb2:1",
  "Db2:2 Ab2:1",
  "Bb1:2 F2:1",
  "Eb2:2 Bb1:1",
  "Ab2:2 C3:1",
  "Eb2:3",
  # B: cello sings the hook in F minor
  "F2:1 Ab2:0.5 G2:0.5 F2:1",
  "Eb2:1 C2:1 E2:1",
  "Db2:2 Ab2:1",
  "Eb2:2 G2:1",
  "Ab2:1 C3:1 Eb3:1",
  "Eb2:2 Bb1:1",
  # A2: countermelody
  "Ab2:2 C3:1",
  "Db3:1 C3:1 Ab2:1",
  "F2:2 C3:1",
  "Eb2:1 G2:1 Bb2:1",
  "Ab2:2 Eb2:1",
  # Coda
  "Db2:2 Ab2:1",
  "Eb2:2 Db2:1",
  "Eb2:1.5 Db2:0.5 C2:1",
  "Ab2:3",
  "Ab2:3",
]
plan = [
  ('A, Ab major',       A,   (56, 70), 84, ('past', 36, 55), 2),
  ('A1, cello answers', A1,  (62, 78), 84, ('ball', 36, 55), 2),
  ('B, F minor',        B,   (58, 76), 82, ('sicil2', 36, 55), 3),
  ('A2, return',        A2,  (72, 88), 84, ('sicil3', 36, 55), 3),
  ('Coda',              CO,  (60, 42), 76, ('chorale', 36, 52), 6),
  ('end',               END, (40, 34), 66, ('end2', 36, 50), 0),
]
build(plan, (6, 8), solo=('Clarinet', 71), counter=('Cello', 42, VC, 100), out=OUT,
      agogic=[1.0, 0.985, 1.01], solo_vol=90, bass_boost=1.4, inner_scale=0.66, dyn_depth=16)

import json, uuid
from lib import to_midi, project
D = json.load(open(OUT + '.json'))
for t in D['S']['tracks']:
    if t['name'] in ('Cello', 'Piano'):
        for n in t['notes']:
            if n[2] < 48: n[3] = min(120, int(round(n[3] * 1.10)))
    if t['name'] == 'Cello':
        for c in t['ccs']:
            if c[0] == 7: c[2] = 108
json.dump(D, open(OUT + '.json', 'w'))
to_midi(D['S'], OUT + '.mid')
Pj = project(D['S'], 'prj_' + uuid.uuid5(uuid.NAMESPACE_DNS, OUT).hex[:16], 'Idyll in A-flat Major, "The Shepherd\'s Lane"', 'Ab major', 'pastoral, warm', D['sections'])
json.dump(Pj, open(os.path.join(os.path.dirname(OUT), 'project.json'), 'w'))
