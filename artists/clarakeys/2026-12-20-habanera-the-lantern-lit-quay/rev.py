# Revision of Draft 3: Habanera in D Minor, "The Lantern-Lit Quay"
# Clarinet + Cello + Piano, 2/4, 48 bars
# Fixes from D3 critique:
#  1) Motivic unity: the habanera cell (dotted-eighth + sixteenth, upper neighbour Bb over A) is made the
#     explicit head of A, A1, B (as C-D-C in F major), A2 and the Coda, incl. the B-section bars.
#  2) Rhythmic life: habanera variants (quarter+eighth+eighth, dotted quarter+eighth, tied dotted quarter)
#     replace the uniform dotted-eighth bar (most common rhythm x20 -> fewer).
#  3) Register collisions: new low 'hab' piano pattern keeps tenor chords at G2-E3, below the chalumeau clarinet.
#  4) Strong-beat non-chord tones (Bb3 over A7 in bars 7, 23, 43) resolved into chord tones.
from eng import *

# 2/4 -> 1 bar = 2.0 quarter notes
A = [
  ('D:m',   "A3:0.75 Bb3:0.25 A3:0.5 F3:0.5"),
  ('D:m',   "G3:0.75 F3:0.25 E3:0.5 D3:0.5"),
  ('A:7',   "E3:0.75 F3:0.25 E3:0.5 C#3:0.5"),
  ('D:m',   "D3:1.5 r:0.5"),
  ('D:m',   "A3:0.75 Bb3:0.25 A3:0.5 D4:0.5"),
  ('G:m',   "D4:1 Bb3:0.5 A3:0.5"),
  ('A:7',   "G3:0.75 A3:0.25 G3:0.5 E3:0.5"),
  ('D:m',   "F3:1.5 r:0.5"),
]
A1 = [
  ('D:m',   "A3:0.75 Bb3:0.25 A3:0.5 F3:0.5"),
  ('Bb:M',  "F3:0.75 G3:0.25 F3:0.5 D3:0.5"),
  ('G:m',   "Bb3:1 G3:0.5 D3:0.5"),
  ('A:7',   "E3:0.75 F3:0.25 E3:0.5 C#3:0.5"),
  ('D:m',   "A3:0.75 Bb3:0.25 A3:0.5 D4:0.5"),
  ('G:m',   "D4:0.75 Eb4:0.25 D4:0.5 Bb3:0.5"),
  ('A:7',   "A3:0.5 G3:0.5 E3:0.5 C#3:0.5"),
  ('D:m',   "D3:1.5 r:0.5"),
]
B = [
  ('F:M',   "C4:0.75 D4:0.25 C4:0.5 A3:0.5"),
  ('F:M',   "A3:0.25 C4:0.25 F4:1 E4:0.5"),
  ('Bb:M',  "D4:0.75 Eb4:0.25 D4:0.5 Bb3:0.5"),
  ('C:7',   "Bb3:0.5 G3:0.5 E3:1"),
  ('F:M',   "C4:0.75 D4:0.25 C4:0.5 A3:0.5"),
  ('D:m',   "F4:1 D4:0.5 A3:0.5"),
  ('A:7',   "G3:0.75 A3:0.25 G3:0.5 E3:0.5"),
  ('A:7',   "C#4:1 r:1"),
  ('F:M',   "C4:0.75 D4:0.25 C4:0.5 A3:0.5"),
  ('Bb:M',  "D4:0.75 Eb4:0.25 D4:0.5 Bb3:0.5"),
  ('G:m',   "Bb3:0.5 D4:1 Bb3:0.5"),
  ('A:7',   "A3:0.75 Bb3:0.25 A3:0.5 G3:0.5"),
  ('D:m',   "F3:1 r:0.5 A3:0.5"),
  ('A:7',   "G3:0.75 A3:0.25 G3:0.5 E3:0.5"),
  ('A:7',   "C#4:1.5 r:0.5"),
  ('A:7',   "E3:0.75 F3:0.25 E3:0.5 r:0.5"),
]
A2 = [
  ('D:m',   "A3:0.75 Bb3:0.25 A3:0.5 F3:0.5"),
  ('Bb:M',  "F3:1 D4:0.5 C4:0.5"),
  ('G:m',   "Bb3:0.75 C4:0.25 Bb3:0.5 G3:0.5"),
  ('A:7',   "A3:0.5 G3:0.5 E3:0.5 C#3:0.5"),
  ('D:m',   "A3:0.75 Bb3:0.25 A3:0.5 D4:0.5"),
  ('G:m',   "D4:1.5 G3:0.5"),
  ('A:7',   "E3:0.75 F3:0.25 E3:0.5 C#3:0.5"),
  ('D:m',   "D3:1.5 r:0.5"),
]
CO = [
  ('G:m',   "D4:0.75 Eb4:0.25 D4:0.5 Bb3:0.5"),
  ('D:m',   "A3:0.25 D4:0.25 F3:1.5"),
  ('A:7',   "G3:0.75 A3:0.25 G3:0.5 E3:0.5"),
  ('D:m',   "F3:1.5 r:0.5"),
  ('G:m',   "D3:0.75 Eb3:0.25 D3:0.5 Bb3:0.5"),
  ('A:7',   "A3:0.75 Bb3:0.25 A3:0.5 G3:0.5"),
  ('D:m',   "F3:0.5 D3:1.5"),
]
END = [('D:m', "D3:2")]

VC_A = [
  "D2:2", "D2:1.5 A2:0.5", "A2:0.75 G2:0.25 C#3:0.5 A2:0.5", "D2:1.5 r:0.5",
  "D2:2", "G2:1.5 D3:0.5", "A2:0.75 G2:0.25 E2:0.5 C#3:0.5", "D2:1.5 r:0.5",
]
VC_A1 = [
  "D2:2", "Bb2:1.5 F2:0.5", "G2:0.75 A2:0.25 Bb2:0.5 D3:0.5", "A2:1.5 G2:0.5",
  "D2:2", "G2:1.5 Bb2:0.5", "A2:0.75 G2:0.25 E2:0.5 C#3:0.5", "D2:1.5 r:0.5",
]
VC_B = [
  "F2:0.75 G2:0.25 A2:0.5 C3:0.5", "F2:1.5 C3:0.5", "Bb2:1.5 F2:0.5", "C3:0.75 Bb2:0.25 G2:0.5 E3:0.5",
  "F2:1.5 A2:0.5", "D3:0.5 C3:0.5 A2:0.5 F2:0.5", "A2:0.75 G2:0.25 E2:0.5 C#3:0.5", "A2:1.5 r:0.5",
  "F2:0.75 G2:0.25 A2:0.5 C3:0.5", "Bb2:1.5 D3:0.5", "G2:0.75 A2:0.25 Bb2:0.5 D3:0.5", "A2:1.5 C#3:0.5",
  "D2:1 r:0.5 A2:0.5", "A2:0.75 G2:0.25 E2:0.5 C#3:0.5", "A2:1.5 r:0.5", "C#3:1.5 r:0.5",
]
VC_A2 = [
  "D2:2", "D2:1.5 A2:0.5", "Bb2:0.75 A2:0.25 F2:0.5 D3:0.5", "A2:1.5 G2:0.5",
  "D2:2", "G2:1.5 D3:0.5", "A2:0.75 G2:0.25 E2:0.5 C#3:0.5", "D2:1.5 r:0.5",
]
VC_CO = [
  "G2:0.75 A2:0.25 Bb2:0.5 D3:0.5", "D2:1.5 A2:0.5", "A2:0.75 G2:0.25 E2:0.5 C#3:0.5", "D2:1.5 r:0.5",
  "G2:1.5 Bb2:0.5", "A2:0.75 G2:0.25 E2:0.5 C#3:0.5", "D2:2",
]
VC_END = ["D2:2"]

L1 = ('hab', 46, 58)
L2 = ('hab', 46, 58)
plan = [
  ('A, D minor', A, (52, 62), 76, L1, 1),
  ('A1, answer', A1, (58, 66), 76, L1, 2),
  ('B, F major', B, (62, 72), 76, L2, 3),
  ('A2, return', A2, (66, 58), 76, L1, 3),
  ('Coda', CO, (50, 40), 70, L2, 5),
  ('end', END, (36, 36), 60, 'end', 0),
]
build(plan, (2, 4), solo=('Clarinet', 71), out='rev', solo_vol=90, mscale=0.84,
      bass_boost=1.7, inner_scale=0.72, dyn_depth=16,
      counter=('Cello', 42, VC_A + VC_A1 + VC_B + VC_A2 + VC_CO + VC_END, 96),
      agogic=[1.0, 0.99])
