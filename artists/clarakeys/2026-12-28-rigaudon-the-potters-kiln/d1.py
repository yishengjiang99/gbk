# Draft 1: Cantilena in E-flat Minor, "The Miller's Hearth" — Cello + Piano, 4/4, Andante cantabile ~72 BPM
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng import *
OUT = os.environ.get('OUT', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'd1', 'd1'))

# Even-bar sections so the 2-bar phrase windows line up with the hook statements.
A = [
  ('Eb:m',  "Eb3:1 Gb3:1 F3:0.5 Eb3:0.5 Db3:1"),   # hook, bar 1: rising third, sigh back down
  ('Bb:7',  "C3:1 Bb2:1 D3:1 F3:1"),               # hook, bar 2: answer dips to Bb2 and turns up through the leading tone
  ('Ab:m',  "Cb4:1 Bb3:1 Ab3:0.5 Gb3:0.5 F3:1"),   # continuation: same sigh shape a fifth higher
  ('Bb:7',  "Eb3:1 D3:1 F3:1 Ab3:1"),
  ('Eb:m',  "Eb3:1 Gb3:0.5 Ab3:0.5 Gb3:0.5 F3:0.5 Eb3:0.5 Db3:0.5"),  # ornament + fill: neighbour Ab3, passing eighths
  ('Bb:7',  "C3:1 Bb2:0.5 C3:0.5 D3:1 F3:1"),
]
A1 = [
  ('Eb:m',  "Eb3:1 F3:0.5 Gb3:0.5 F3:0.5 Eb3:0.5 Db3:1"),   # ornament: upper-neighbour turn F3-Gb3-F3
  ('Gb:M',  "C3:1 Bb2:1 Db3:1 Eb3:1"),                      # reharmonize: answer over G-flat
  ('Ab:m',  "Cb4:1 Bb3:0.5 Ab3:0.5 Gb3:1 F3:1"),
  ('Bb:7',  "Eb3:1 D3:1 F3:1 Ab3:1"),
  ('Eb:m',  "Eb3:1 Gb3:1 F3:0.5 Eb3:0.5 Db3:1"),             # the one allowed exact repeat, closing the paragraph
  ('Bb:7',  "C3:1 Bb2:1 D3:1 F3:1"),
]
B = [
  ('Gb:M',  "Db3:1 F3:1 Eb3:0.5 Db3:0.5 Cb3:1"),   # shift: hook in the relative major, a step lower
  ('Db:7',  "Bb2:1 Ab2:1 C3:1 Eb3:1"),
  ('Cb:M',  "Eb3:1 Gb3:0.5 Ab3:0.5 Gb3:0.5 F3:0.5 Eb3:0.5 Db3:0.5"),   # shift: sequence up a step + fill (passing eighths)
  ('Bb:7',  "C3:1 Bb2:1 D3:0.5 Eb3:0.5 F3:1"),
]
A2 = [
  ('Eb:m',  "Eb3:0.5 F3:0.5 Gb3:1 F3:0.5 Eb3:0.5 Db3:1"),  # fill: passing F3 before the third, rhythmic displacement
  ('Cb:M',  "C3:1 Bb2:0.5 Ab2:0.5 Bb2:1 Db3:1"),            # reharmonize over C-flat, fill
  ('Ab:m',  "Cb4:1 Bb3:1 Ab3:0.5 Gb3:0.5 F3:1"),
  ('Bb:7',  "Eb3:1 D3:1 F3:1 Ab3:1"),
]
CO = [
  ('Ab:m',  "Cb3:1 Eb3:1 Db3:0.5 Cb3:0.5 Bb2:1"),  # reharmonize: hook over A-flat minor
  ('Bb:7',  "Ab2:1 Bb2:1 D3:1 F3:1"),
  ('Eb:m',  "Gb3:1 F3:0.5 Eb3:0.5 Db3:1 C3:1"),    # shift: the sigh sinks toward the cadence
  ('Eb:m',  "Eb3:4"),
]
END = [('Eb:m', "Eb3:4")]
plan = [
  ('A, Eb minor',        A,   (56, 70), 76, ('cav', 36, 55), 2),
  ('A1, flowing',        A1,  (62, 78), 76, ('broken8o', 36, 55), 2),
  ('B, Gb major',        B,   (60, 76), 74, ('ser', 36, 55), 3),
  ('A2, return',         A2,  (72, 88), 76, ('broken8o2', 36, 55), 3),
  ('Coda',               CO,  (60, 42), 66, ('chorale', 36, 52), 6),
  ('end',                END, (40, 34), 58, ('end2', 36, 50), 0),
]
build(plan, (4, 4), solo=('Cello', 42), out=OUT, agogic=[1.0, 0.99, 1.005, 0.995],
      solo_vol=96, bass_boost=1.38, inner_scale=0.64, dyn_depth=16)

import json, uuid
from lib import to_midi, project
D = json.load(open(OUT + '.json'))
for t in D['S']['tracks']:
    if t['name'] == 'Piano':
        for n in t['notes']:
            if n[2] < 48: n[3] = min(120, int(round(n[3] * 1.10)))
json.dump(D, open(OUT + '.json', 'w'))
to_midi(D['S'], OUT + '.mid')
Pj = project(D['S'], 'prj_' + uuid.uuid5(uuid.NAMESPACE_DNS, OUT).hex[:16], 'Cantilena in E-flat Minor, "The Miller\'s Hearth"', 'Eb minor', 'tender, singing', D['sections'])
json.dump(Pj, open(os.path.join(os.path.dirname(OUT), 'project.json'), 'w'))
