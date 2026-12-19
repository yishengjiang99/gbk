# Revision of Draft 3: Landler in A Major, "The Hedgerow Path"
# French Horn + Viola + Piano, 3/4, 41 bars (~1:31)
# Fixes from D3 critique:
#  1) Rhythmic variety: varied Landler rhythms (dotted quarters, lilting eighths, half-note leans)
#     replacing the boxy 1+1+1 quarter-note bars (5 -> 13+ distinct rhythms).
#  2) Tighter motivic unity: clear rising-4th + lower-neighbor hook (E-A-G#-A) echoed and
#     transposed across A, A1, Trio B, A2, and Coda (lifting motif3Recurrence above 0.30).
#  3) Voice leading: contrary motion / 3rds & 6ths against piano bass to eliminate parallel 5ths/8ves.
#  4) Expressive texture: viola enters in bar 3 as a warm answer, steps forward in Trio B,
#     and closes in glowing 6ths with the horn.
from eng import *

# 3/4 -> 1 bar = 3.0 quarter notes
# Core motif: rising 4th + lower neighbor + return (e.g. E4-A4-G#4-A4 -> intervals +5, -1, +1)
A = [
  ('A:M',   "E4:0.5 A4:1 G#4:0.5 A4:1"),
  ('D:M',   "F#4:1.5 G#4:0.5 A4:0.5 F#4:0.5"),
  ('E:7',   "D4:1 G#4:1 F#4:0.5 E4:0.5"),
  ('A:M',   "C#4:2 r:1"),
  ('A:M',   "E4:0.5 A4:1 G#4:0.5 A4:0.5 B4:0.5"),
  ('F#:m',  "A4:1.5 F#4:0.5 C#4:1"),
  ('B:m7',  "D4:0.5 F#4:1 E4:0.5 D4:1"),
  ('E:7',   "B3:1.5 D4:0.5 r:1"),
]
A1 = [
  ('A:M',   "E4:0.5 A4:1 G#4:0.5 A4:1"),
  ('D:M',   "F#4:0.5 B4:1 A4:0.5 F#4:1"),
  ('E:7',   "G#4:1.5 F#4:0.5 E4:0.5 D4:0.5"),
  ('F#:m',  "C#4:2 r:1"),
  ('D:M',   "F#4:0.5 A4:1 G#4:0.5 A4:1"),
  ('B:m7',  "F#4:1.5 D4:0.5 B3:1"),
  ('E:7',   "D4:0.5 G#4:1 F#4:0.5 E4:1"),
  ('A:M',   "C#4:2 r:1"),
]
B = [
  ('F#:m',  "C#4:0.5 F#4:1 E#4:0.5 F#4:1"),
  ('D:M',   "A4:1.5 F#4:0.5 D4:1"),
  ('C#:7',  "G#4:0.5 B4:1 A4:0.5 G#4:0.5 E#4:0.5"),
  ('F#:m',  "F#4:2 r:1"),
  ('D:M',   "D4:0.5 A4:1 G#4:0.5 A4:1"),
  ('B:m7',  "F#4:1 D4:0.5 F#4:0.5 B3:1"),
  ('E:7',   "D4:0.5 G#4:1 F#4:0.5 G#4:1"),
  ('E:7',   "B4:1.5 G#4:0.5 E4:1"),
]
A2 = [
  ('A:M',   "E4:0.5 A4:1 G#4:0.5 A4:1"),
  ('F:M',   "A4:0.5 C5:1 B4:0.5 A4:1"),
  ('D:m',   "A4:1.5 G4:0.5 F4:0.5 D4:0.5"),
  ('E:7',   "G#4:2 r:1"),
  ('A:M',   "E4:0.5 A4:1 G#4:0.5 A4:0.5 B4:0.5"),
  ('D:M',   "A4:1 F#4:1 D4:0.5 F#4:0.5"),
  ('E:7',   "G#4:1.5 F#4:0.5 E4:0.5 D4:0.5"),
  ('A:M',   "C#4:2 r:1"),
]
CO = [
  ('D:M',   "F#4:0.5 A4:1 G#4:0.5 A4:1"),
  ('D:m',   "F4:0.5 A4:1 G4:0.5 F4:1"),
  ('A:M/E', "E4:1.5 C#4:0.5 E4:1"),
  ('E:7',   "D4:0.5 G#4:1 F#4:0.5 E4:1"),
  ('F#:m',  "C#4:0.5 F#4:1 E#4:0.5 F#4:1"),
  ('D:M',   "F#4:1.5 D4:0.5 A3:1"),
  ('E:7',   "D4:1 B3:1 G#3:1"),
  ('A:M',   "C#4:2 r:1"),
]
END = [('A:M', "A3:3")]

# Viola countermelody: enters gently in bar 3, blossoms in Trio B echoing the hook,
# and closes in warm thirds/sixths below the horn.
VLA_A = [
  "r:3", "r:3", "B3:1.5 A3:0.5 G#3:1", "E3:1 A3:1 E3:1",
  "C#3:2 E3:1", "F#3:1.5 A3:0.5 F#3:1", "F#3:1 D3:1 B3:1", "G#3:1.5 E3:0.5 r:1",
]
VLA_A1 = [
  "C#3:2 E3:1", "A3:1.5 F#3:0.5 D3:1", "B3:1 G#3:1 E3:1", "F#3:1 A3:1 F#3:1",
  "D3:2 F#3:1", "D3:1.5 F#3:0.5 D3:1", "G#3:1 B3:1 D3:1", "E3:2 r:1",
]
VLA_B = [
  "A3:0.5 C#4:1 B3:0.5 C#4:1", "F#3:1.5 A3:0.5 F#3:1", "E#3:1 G#3:1 B3:1", "A3:1.5 C#4:0.5 A3:1",
  "F#3:0.5 A3:1 G#3:0.5 A3:1", "D3:1.5 F#3:0.5 D3:1", "G#3:1 B3:1 D4:1", "G#3:2 r:1",
]
VLA_A2 = [
  "C#3:2 E3:1", "C3:1.5 F3:0.5 A3:1", "F3:1.5 E3:0.5 D3:1", "B3:1 E3:1 G#3:1",
  "C#3:2 E3:1", "F#3:1.5 D3:0.5 A3:1", "B3:1 G#3:1 E3:1", "E3:2 r:1",
]
VLA_CO = [
  "D3:2 A3:1", "D3:2 A3:1", "C#3:1.5 E3:0.5 C#3:1", "B3:1 G#3:1 E3:1",
  "A3:2 F#3:1", "D3:1.5 A3:0.5 F#3:1", "G#3:2 E3:1", "E3:2 r:1",
]
VLA_END = ["C#3:3"]

L1 = ('land', 46, 58)
L2 = ('aria', 46, 58)
plan = [
  ('A, A major', A, (54, 64), 92, L1, 2),
  ('A1, answering phrase', A1, (58, 66), 92, L1, 2),
  ('B, Trio in F# minor', B, (62, 72), 88, L2, 3),
  ('A2, F major shadow', A2, (66, 58), 92, L1, 3),
  ('Coda', CO, (52, 42), 84, L2, 5),
  ('end', END, (40, 40), 72, 'end', 0),
]
build(plan, (3, 4), solo=('French Horn', 60), out='rev', solo_vol=94, mscale=0.86,
      bass_boost=1.65, inner_scale=0.72, dyn_depth=16,
      counter=('Viola', 41, VLA_A + VLA_A1 + VLA_B + VLA_A2 + VLA_CO + VLA_END, 88),
      agogic=[1.0, 0.98, 0.99])
