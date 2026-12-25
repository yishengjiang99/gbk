# Draft 1: Notturno in G Minor, "The Beekeeper's Garden" — Viola + Cello + Piano, 4/4, ~72 BPM, 24 bars + close
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng import *
OUT = os.environ.get('OUT', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'd1', 'd1'))

A = [
  ('G:m',   "D4:1 F4:1 Eb4:1 D4:1"),
  ('D:7',   "C4:1 Bb3:1 A3:1 G3:1"),
  ('C:m',   "Eb4:1 G4:1 F4:1 Eb4:1"),
  ('D:7',   "D4:2 r:2"),
  ('G:m',   "D4:1 F4:0.5 Eb4:0.5 D4:1 G4:1"),
  ('Eb:M',  "F4:1 Eb4:1 D4:1 Bb3:1"),
  ('D:7',   "C4:1 A3:1 F#3:2"),
]
A1 = [
  ('G:m',   "D4:1 Eb4:0.5 F4:0.5 Eb4:1 D4:1"),
  ('Eb:M',  "D4:1 C4:1 Bb3:1 G3:1"),
  ('C:m',   "Eb4:1 G4:1 F4:0.5 Eb4:0.5 D4:1"),
  ('D:7',   "C4:1.5 Bb3:0.5 A3:1 F#3:1"),
  ('G:m',   "D4:1 F4:1 Eb4:1 D4:1"),
  ('D:7',   "C4:1 Bb3:1 A3:2"),
]
B = [
  ('Bb:M',  "r:4"),
  ('F:M',   "r:4"),
  ('C:m',   "C4:1 Eb4:1 D4:1 C4:1"),
  ('D:7',   "Bb3:1 A3:1 F#3:1 A3:1"),
]
A2 = [
  ('G:m',   "D4:1 F4:0.5 Eb4:0.5 D4:0.5 C4:0.5 Bb3:1"),
  ('Eb:M',  "C4:1 Bb3:0.5 A3:0.5 G3:2"),
  ('C:m',   "Eb4:1 G4:1 F4:1 Eb4:1"),
  ('D:7',   "D4:1 C4:1 A3:1 F#3:1"),
]
CO = [
  ('G:m',   "D4:1 F4:1 Eb4:1 D4:1"),
  ('C:m',   "C4:1 Bb3:1 A3:1 G3:1"),
  ('D:7',   "A3:2 C4:1 A3:1"),
  ('G:m',   "G3:3 r:1"),
]
END = [('G:m', "G3:4")]

VC = [
  # A: cello silent
  "r:4","r:4","r:4","r:4","r:4","r:4","r:4",
  # A1: cello enters, low answering line
  "G2:2 D3:1 Bb2:1",
  "Eb2:2 Bb2:1 G2:1",
  "C2:2 G2:1 Eb3:1",
  "D2:2 A2:1 C3:1",
  "G2:1 Bb2:1 D3:1 Bb2:1",
  "D2:2 F#2:1 A2:1",
  # B: cello sings the hook in Bb major, then hands back
  "F3:1 D4:1 C4:1 Bb3:1",
  "A3:1 G3:1 F3:1 Eb3:1",
  "G2:2 Eb3:1 D3:1",
  "D3:1 C3:1 A2:1 F#2:1",
  # A2: countermelody
  "G2:2 Bb2:1 D3:1",
  "Eb3:1 D3:1 C3:1 Bb2:1",
  "C3:2 G2:1 C3:1",
  "D3:1 A2:1 F#2:1 D2:1",
  # Coda
  "G2:2 D3:1 Bb2:1",
  "C3:2 G2:1 Eb2:1",
  "D2:2 A2:1 C3:1",
  "G2:4",
  "r:4",
]
plan = [
  ('A, G minor',          A,   (56, 70), 80, ('cav', 36, 55), 2),
  ('A1, cello enters',    A1,  (62, 78), 80, ('ser', 36, 55), 2),
  ('B, Bb major',         B,   (58, 76), 78, ('broken8o', 36, 55), 3),
  ('A2, full return',     A2,  (74, 90), 80, ('broken8o2', 36, 55), 3),
  ('Coda',                CO,  (62, 42), 72, ('chorale', 36, 52), 6),
  ('end',                 END, (40, 34), 64, ('end2', 36, 50), 0),
]
build(plan, (4, 4), solo=('Viola', 41),
      counter=('Cello', 42, VC, 96),
      out=OUT, agogic=[1.0, 0.985, 1.01, 0.99], solo_vol=92, bass_boost=1.32, inner_scale=0.66, dyn_depth=16)
