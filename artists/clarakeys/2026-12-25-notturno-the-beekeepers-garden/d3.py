# Draft 3: Loure in F Major, "The Orchard Well in Winter" — Solo Piano, 6/4, ~102 BPM
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng import *
OUT = os.environ.get('OUT', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'd3', 'd3'))

A = [
  ('F:M',   "F3:1.5 A3:0.5 C4:1 Bb3:1 A3:1 G3:1"),
  ('C:7',   "A3:1 G3:1 F3:1 E3:1 G3:1 Bb3:1"),
  ('Bb:M',  "D4:1.5 C4:0.5 Bb3:1 A3:1 G3:1 F3:1"),
  ('F:M',   "F3:1.5 A3:0.5 C4:1 D4:1 C4:1 Bb3:1"),
  ('C:7',   "A3:1 G3:1 E3:1 F3:3"),
]
A1 = [
  ('F:M',   "F3:1 A3:0.5 Bb3:0.5 C4:1 Bb3:1 A3:1 G3:1"),
  ('D:m',   "A3:1.5 F3:0.5 D3:1 F3:1 A3:1 D4:1"),
  ('Bb:M',  "D4:1 C4:1 Bb3:1 D4:1 F4:1 D4:1"),
  ('C:7',   "C4:1.5 Bb3:0.5 G3:1 E3:1 G3:1 Bb3:1"),
  ('C:7',   "Bb3:1 G3:1 E3:1 F3:3"),
]
B = [
  ('D:m',   "D3:1.5 F3:0.5 A3:1 G3:1 F3:1 E3:1"),
  ('A:7',   "F3:1 E3:1 D3:1 C#3:1 E3:1 G3:1"),
  ('G:m',   "Bb3:1.5 A3:0.5 G3:1 F3:1 E3:1 D3:1"),
  ('C:7',   "E3:1 G3:1 Bb3:1 C4:1 Bb3:1 G3:1"),
  ('D:m',   "A3:1 F3:1 D3:1 E3:1 C#3:1 E3:1"),
]
A2 = [
  ('F:M',   "F3:1 A3:0.5 Bb3:0.5 C4:0.5 Bb3:0.5 A3:1 G3:1 F3:1"),
  ('Bb:M',  "D4:1 C4:0.5 Bb3:0.5 A3:1 G3:1 F3:2"),
  ('C:7',   "G3:1 Bb3:1 C4:1 Bb3:1 G3:1 E3:1"),
  ('F:M',   "F3:1.5 A3:0.5 C4:1 A3:1 G3:2"),
]
CO = [
  ('Bb:M',  "D3:1.5 F3:0.5 Bb3:1 A3:1 G3:1 F3:1"),
  ('C:7',   "E3:1 G3:1 Bb3:1 G3:1 E3:2"),
  ('F:M',   "F3:6"),
]
END = [('F:M', "F3:6")]
plan = [
  ('A, F major',       A,   (56, 70), 102, ('past', 36, 55), 2),
  ('A1, inner voice',  A1,  (62, 78), 102, ('ball', 36, 55), 2),
  ('B, D minor',       B,   (58, 76), 100, ('sicil3', 36, 55), 3),
  ('A2, return',       A2,  (72, 88), 102, ('sicil2', 36, 55), 3),
  ('Coda',             CO,  (60, 42), 92, ('chorale', 36, 52), 6),
  ('end',              END, (40, 34), 80, ('end2', 36, 50), 0),
]
build(plan, (6, 4), solo=None, out=OUT,
      agogic=[1.0, 0.98, 1.0, 0.985, 1.01, 0.99], bass_boost=1.34, inner_scale=0.66, dyn_depth=16)
