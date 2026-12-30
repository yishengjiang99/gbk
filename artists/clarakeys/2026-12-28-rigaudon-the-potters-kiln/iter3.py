# Iteration 3 (final polish): Rigaudon in B Major, "The Potter's Kiln" — Bassoon + Viola + Piano, 4/4 (alla breve feel), ~96 BPM
import sys, os, json, uuid
HERE = os.path.dirname(os.path.abspath(__file__))
CUR = HERE if os.path.exists(os.path.join(HERE, 'eng.py')) else os.path.dirname(HERE)
sys.path.insert(0, CUR)
from eng import *
from lib import to_midi, project

OUT = os.environ.get('OUT', os.path.join(CUR, 'iter3', 'iter3'))
os.makedirs(os.path.dirname(OUT), exist_ok=True)

A = [
  ('B:M',    "B2:1 D#3:1 C#3:0.5 B2:0.5 A2:1"),              # 1: hook statement (rising third, stepwise fall)
  ('F#:7',   "G#2:1 A#2:1 C#3:1 E3:0.5 r:0.5"),              # 2: climbing answer + phrase breath
  ('E:M',    "B2:1 E3:1 F#3:0.5 E3:0.5 D#3:1"),             # 3: consonant B2 downbeat rising to E3; retains the final sigh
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
  ('E:M',    "B2:1 E3:1 F#3:0.5 E3:0.5 D#3:1"),                    # 17: continuation, smoothed as in bar 3
  ('C#:m',   "C#3:1 E3:1 D#3:0.5 C#3:0.5 G#2:1"),                   # 18: sigh echo in C#m
  ('B:M',    "B2:1 D#3:1 C#3:0.5 D#3:0.5 B2:0.5 A2:0.5"),           # 19: lightly ornamented hook return
  ('F#:7',   "G#2:1 A#2:1 C#3:1 E3:0.5 r:0.5"),                     # 20: breath before Trio
]
TR = [
  ('E:M',    "B2:1 E3:1 D#3:0.5 C#3:0.5 B2:1"),              # 21: Trio musette — hook variant in E major
  ('B:M/D#', "G#2:1 B2:1 D#3:1 F#3:0.5 r:0.5"),              # 22: climbing answer over B/D#; piano drone corrected below
  ('G#:m',   "B2:1 D#3:1 C#3:0.5 B2:0.5 G#2:1"),             # 23: G# minor shadow
  ('E:m',    "E2:1 G2:1 B2:0.5 G2:0.5 E2:1"),                # 24: E minor modal shadow; consonant rising third and falling sigh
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
  # Trio (6 bars): independent sustained half-note arches against the bassoon's moving line
  "E3:2 G#3:2",                                               # 21: E major, first rise
  "F#3:2 D#3:2",                                              # 22: B/D#, first descent
  "B2:2 D#3:2",                                               # 23: G# minor, second rise begins low
  "E3:2 G3:2",                                                # 24: E minor, second arch peaks
  "F#3:2 D#3:2",                                              # 25: B/F#, gentle descent
  "C#3:2 A#2:1.5 r:0.5",                                      # 26: F#7, settle and breathe before the coda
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

# Iteration 3: correct the musette drone on inverted chords, shape the Trio viola, and broaden into bar 26.
from lib import p, PPQ
BAR = PPQ * 4
S = D['S']
piano = next(t for t in S['tracks'] if t['name'] == 'Piano')
viola = next(t for t in S['tracks'] if t['name'] == 'Viola')
# The original drone adds a fifth above whichever note is in the bass. On inverted B chords that fifth is outside the chord.
# Merge each corrected held tone with any repeated off-beat notes of the same pitch, avoiding overlapping MIDI notes.
for bar, old, new in [(22, 'A#2', 'F#2'), (25, 'C#3', 'D#3')]:
    t0 = (bar - 1) * BAR
    held = next(n for n in piano['notes'] if n[0] == t0 and n[2] == p(old))
    held[2] = p(new)
    if held[2] < 48 and p(old) >= 48:
        held[3] = min(124, int(round(held[3] * 1.12)))
    piano['notes'] = [n for n in piano['notes']
                      if n is held or not (t0 < n[0] < held[0] + held[1] and n[2] == held[2])]

# Gentle bow swells across the two Trio arches.
trio_shape = {21: (44, 48), 22: (48, 44), 23: (46, 50), 24: (51, 55), 25: (52, 48), 26: (46, 42)}
for n in viola['notes']:
    bar = n[0] // BAR + 1
    if bar in trio_shape:
        n[3] = trio_shape[bar][0 if (n[0] % BAR) < BAR // 2 else 1]

# A slightly softer final resonance lets the closing bar fade away naturally.
for t in S['tracks']:
    for n in t['notes']:
        if n[0] // BAR + 1 == 31:
            n[3] = max(1, n[3] - 5)
D['mel'] = [list(n) for n in next(t for t in S['tracks'] if t['name'] == 'Bassoon')['notes']]

# Subtle ritardando through the second half of bar 25 and bar 26; the coda keeps its own tempo at bar 27.
tempo_map = dict((t, bpm) for t, bpm in S['tempos'])
for bar, beat, bpm in [
    (25, 2, 89.5), (25, 3, 89),
    (26, 0, 88.5), (26, 1, 88), (26, 2, 87), (26, 3, 86),
]:
    tempo_map[(bar - 1) * BAR + beat * PPQ] = bpm
S['tempos'] = sorted(tempo_map.items())
D['ctr'] = [list(n) for n in viola['notes']]
D['acc'] = [list(n) for n in piano['notes']]

json.dump(D, open(OUT + '.json', 'w'))
to_midi(D['S'], OUT + '.mid')
Pj = project(D['S'], 'prj_' + uuid.uuid5(uuid.NAMESPACE_DNS, 'clarakeys-rigaudon-the-potters-kiln').hex[:16],
             'Rigaudon in B Major, "The Potter\'s Kiln"', 'B major', 'rustic, lively', D['sections'])
json.dump(Pj, open(os.path.join(os.path.dirname(OUT), 'project.json'), 'w'))
