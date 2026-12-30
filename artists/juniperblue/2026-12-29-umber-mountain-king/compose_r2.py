#!/usr/bin/env python3
"""
Umber Mountain King - Day 2 revision (r2): phrasing, hand-written solos and arrangement.
Source classic: "In the Hall of the Mountain King" (Edvard Grieg, 1875) - public domain.
All accompaniment rhythms below are written out; no random comp patterns are used.
"""
import os, sys
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jb_lib import Song, nn
from compose_drafts import SOURCE, H_A1, H_A2, H_B, H_A3, HEAD, O_A1, O_A3
from compose_r1 import O_A2_R1

BX, EP, GT, BS, DR = "trk_bx", "trk_ep", "trk_gt", "trk_bs", "trk_dr"

# Prefixes: > accent, ~ ghost, ^ tenuto, = short descending fall, . detached
# ---------------- opening head: same Grieg pitches, new breaths and articulation ----------------
A1 = [
 ">B3:1/2 ~C#4:1/2 D4:1/2 .E4:1/2 >F#4:1/2 D4:1/2 ^F#4:3/4 r:1/4",
 "F4:1/2 ~C#4:1/2 F4:1/2 r:1/2 E4:1/2 ~C4:1/2 =E4:1/2 r:1/2",
 "B3:1/2 ~C#4:1/2 D4:1/2 ~E4:1/2 F#4:1/2 D4:1/2 F#4:1/2 >B4:1/2",
 "A4:1/2 ~F#4:1/2 D4:1/2 F#4:1/2 =A4:3/2 r:1/2",
]
A2 = [
 "B3:1/2 C#4:1/2 ~D4:1/2 E4:1/2 >F#4:1/2 D4:1/2 G4:1/4 ^F#4:3/4",
 "F4:1/2 ~C#4:1/2 F4:1/2 ~D4:1/2 E4:1/2 C4:1/2 =E4:1/2 r:1/2",
 "B3:1/2 ~C#4:1/2 D4:1/2 E4:1/2 F#4:1/2 D4:1/2 F#4:1/2 >B4:1/2",
 "A4:1/2 ~G4:1/2 F#4:1/4 E4:1/4 =D4:3/2 r:1",
]
B = [
 ">F#3:1/2 ~G#3:1/2 A3:1/2 B3:1/2 C#4:1/2 A3:1/2 ^C#4:1",
 "C4:1/2 ~G#3:1/2 C4:1/2 r:1/2 B3:1/2 ~G3:1/2 B3:3/4 r:1/4",
 "F#3:1/2 G#3:1/2 A3:1/2 ~B3:1/2 C#4:1/2 A3:1/2 C#4:1/2 >F#4:1/2",
 "E4:1/2 C#4:1/2 A3:1/2 C#4:1/2 =E4:5/4 r:3/4",
]
A3 = [
 "r:1/2 >B3:1/2 ~C#4:1/2 D4:1/2 E4:1/2 F#4:1/2 D4:1/2 F#4:1/2",
 "~F#4:1/2 F4:1/2 C#4:1/2 F4:1/2 E4:1/2 ~C4:1/2 =E4:1/2 r:1/2",
 "B3:1/2 C#4:1/2 D4:1/2 ~E4:1/2 >F#4:1/2 A4:1/2 G4:1/2 E4:1/2",
 "F#4:1/2 E4:1/2 C#4:1/2 ~A#3:1/2 ^B3:3/2 r:1/2",
]

# ---------------- 16-bar bari chorus over the complete head changes ----------------
BARI_SOLO = [
 # 1-4: low, sparse call and response; first two bars stop-time
 "r:1/2 F#3:1/2 B3:1 ^D4:1 r:1",
 "r:1/2 C#4:1/2 B3:1/2 A3:1/2 G3:1 r:1",
 "r:1/2 B3:1/2 ~C#4:1/2 D4:1/2 F#3:1 r:1",
 "r:1/2 A3:1/2 C#4:1/2 D4:1/2 C#4:1/2 A#3:1/2 F#3:1/2 r:1/2",
 # 5-8: develop a three-note rising cell
 "G3:1/2 B3:1/2 D4:1 ^F#4:1/2 D4:1/2 r:1",
 "r:1/2 F4:1/2 D4:1/2 C#4:1/2 E4:1/2 ~D4:1/2 C4:1/2 Bb3:1/2",
 "B3:1/2 D4:1/2 F#4:1/2 A4:1/2 F#4:1 D4:1/2 r:1/2",
 "r:1/2 E4:1/2 G4:1/2 F#4:1/2 F4:1/2 D4:1/2 C#4:1/2 B3:1/2",
 # 9-12: F# minor, sequence climbs to the peak
 "A3:1/2 C#4:1/2 E4:1/2 F#4:1/2 A4:1 F#4:1/2 E4:1/2",
 "C4:1/2 E4:1/2 F#4:1/2 A4:1/2 G4:1/2 F4:1/2 D4:1/2 C#4:1/2",
 "C#4:1/2 F#4:1/2 A4:1/2 G#4:1/2 F#4:1/2 A4:1/2 F#4:1/4 G#4:1/4 A4:1/2",
 ">B4:3/2 A4:1/2 G4:1/2 F#4:1/2 E4:1/2 C#4:1/2",
 # 13-16: quote the hook, then descend to the cadence
 ">B3:1/2 C#4:1/2 D4:1/2 E4:1/2 F#4:1/2 D4:1/2 ^F#4:1",
 "F4:1/2 C#4:1/2 F4:1/2 D4:1/2 E4:1/2 C4:1/2 E4:1/2 G4:1/2",
 "F#4:1/2 D4:1/2 B3:1/2 D4:1/2 E4:1/2 G4:1/2 F#4:1/2 D4:1/2",
 "E4:1/2 C#4:1/2 A#3:1/4 C#4:1/4 A#3:1/2 ^B3:3/2 r:1/2",
]

# ---------------- 8-bar Rhodes solo, sparse -> rhythmic and higher ----------------
RHODES_SOLO = [
 "r:1/2 A3:1/2 C#4:1/2 E4:1/2 ^F#4:1 r:1",
 "r:1/2 C4:1/2 E4:1/2 F#4:1/2 D4:1 r:1",
 "F#3:1/2 A3:1/2 C#4:1/2 E4:1/2 F#4:1/2 D4:1/2 ^C#4:1/2 r:1/2",
 "C#4:1/2 E4:1/2 G#4:1/2 E4:1/2 D4:1/2 E4:1/2 A#3:1/2 C#4:1/2",
 "B3:1/2 C#4:1/2 D4:1/2 E4:1/2 F#4:1/2 D4:1/2 F#4:1/2 A4:1/2",
 "F4:1/2 C#4:1/2 F4:1/2 A4:1/2 G4:1/2 E4:1/2 G4:1/4 F#4:1/4 E4:1/2",
 "A4:1/2 F#4:1/2 D4:1/2 F#4:1/2 G4:1/4 F#4:1/4 G4:1/2 >B4:1",
 "A4:1/4 F#4:1/4 E4:1/2 C#4:1/2 A#3:1/2 ^B3:1 r:1",
]

# ---------------- out-head ----------------
OA1 = [
 ">B3:1/2 ~C#4:1/2 D4:1/2 E4:1/2 F#4:1/2 D4:1/2 F#4:3/4 ~E4:1/4",
 "F4:1/2 C#4:1/2 F4:1/2 ~G4:1/4 F4:1/4 E4:1/2 C4:1/2 ^E4:3/4 r:1/4",
 "B3:1/2 ~C#4:1/2 D4:1/2 E4:1/2 F#4:1/2 D4:1/2 F#4:1/2 >B4:1/2",
 "A4:1/2 F#4:1/2 D4:1/2 ~F#4:1/2 =A4:3/2 r:1/2",
]
OA2 = [
 "B3:1/2 D4:1/2 F#4:1 E4:1/2 ~D4:1/2 ^F#4:1",
 ">E4:1/2 C4:1/2 E4:1 D#4:1/2 B3:1/2 D#4:3/4 r:1/4",
 "E4:1/2 ~F#4:1/2 G4:1/2 A4:1/2 >B4:1/2 G4:1/2 B4:1/2 r:1/2",
 "A4:1/2 G4:1/2 E4:1/2 ~C#4:1/2 =D4:5/4 r:3/4",
]
OA3 = [
 "r:1/2 >B3:1/2 C#4:1/2 D4:1/2 E4:1/2 F#4:1/2 D4:1/2 F#4:1/2",
 "F#4:1/4 G4:1/4 F4:1/2 C#4:1/2 F4:1/2 E4:1/2 ~C4:1/2 E4:1/2 G4:1/2",
 ">B4:1 A4:1/2 F#4:1/2 G4:1/2 E4:1/2 D4:1/4 E4:1/4 F#4:1/4 E4:1/4",
 ">F#4:1/2 E4:1/2 C#4:1/2 ~A#3:1/2 ^B3:3/2 r:1/2",
]
O_A2 = list(O_A2_R1[:3]) + [[(0, "A13"), (2, "F#7alt")]]

# Written countermelodies: descending answers and sustained contrary motion.
GT_OUT1 = [
 "F#4:3/2 E4:1/2 D4:1 B3:1/2 r:1/2",
 "D4:1 B3:1/2 G#3:1/2 Bb3:3/2 G3:1/2",
 "B3:1 D4:1/2 C#4:1/2 D4:1 F#3:1",
 "F#3:1/2 A3:1/2 D4:1 C#4:1/2 A#3:1/2 C#4:1/2 E4:1/2",
]
EP_OUT2 = [
 "D4:1 B3:1/2 A3:1/2 C#4:1/2 D4:1/2 F#3:1",
 "G3:1/2 Bb3:1/2 E4:1 C4:1/2 A3:1/2 F#3:1",
 "G3:1 B3:1/2 D4:1/2 E4:3/2 D4:1/2",
 "C#4:1 E4:1/2 C#4:1/2 A#3:1/2 E4:1/2 F#4:1/2 E4:1/2",
]
GT_OUT3 = [
 "D4:3/2 C#4:1/2 B3:1 A3:1/2 B3:1/2",
 "A3:1/2 B3:1/2 D4:1 Bb3:1/2 A3:1/2 G3:1",
 "D4:1/2 F#4:1/2 D4:1 B3:1/2 G3:1/2 B3:1",
 "E4:1/2 G3:1/2 A#3:1 ^D4:1 F#3:1/2 A#3:1/2",
]

SHOUT_CH = [[(0, "Bm9"), (2, "Em9")], [(0, "GMaj7#11"), (1, "F#7alt"), (2, "C9#11")]]
SHOUT = [
 ">B3:1 >D4:1 >E4:1/2 D4:1/2 E4:1/2 G4:1/2",
 ">F#4:1/2 B4:1/2 A#3:1/4 C#4:1/4 E4:1/4 F#4:1/4 G4:1/4 F#4:1/4 E4:1/4 D4:1/4 >E4:1/2 r:1/2",
]

# ---------------- harmony parts, written for each chord ----------------
# chord: Rhodes left hand, guitar dyad,
#        bass full-bar call, bass full-bar response,
#        bass first half of a split bar, bass second half of a split bar
# Full bars share onsets 0, 1.5, 2.5 (kick and Rhodes lock to these).
BOOK = {
"Bm9":       ("F#3 A3 D4", "B3 D4",
              "B2:1 r:1/2 D3:1/2 r:1/2 F#2:1 A2:1/2",
              "B2:1/2 C#3:1/2 r:1/2 D3:1/2 r:1/2 F#2:1/2 E2:1/2 F#2:1/2",
              "B2:1 r:1/2 D3:1/2", "B2:1/2 F#2:1 A2:1/2"),
"Bm11":      ("F#3 A3 E4", "B3 D4",
              "B2:1 r:1/2 D3:1/2 r:1/2 E2:1 F#2:1/2",
              "B2:1/2 A2:1/2 r:1/2 F#2:1/2 r:1/2 E2:1 F#2:1/2",
              "B2:1 r:1/2 D3:1/2", "B2:1/2 F#2:1 A2:1/2"),
"Bm6":       ("F#3 B3 D4", "B3 D4",
              "B2:1 r:1/2 D3:1/2 r:1/2 F#2:1 G#2:1/2",
              "B2:1/2 C#3:1/2 r:1/2 D3:1/2 r:1/2 F#2:1 G#2:1/2",
              "B2:1 r:1/2 D3:1/2", "B2:1/2 F#2:1 G#2:1/2"),
"C#7alt":    ("F3 B3 E4", "A3 D4",
              "C#3:1 r:1/2 F3:1/2 r:1/2 A2:1 B2:1/2",
              "C#3:1/2 D3:1/2 r:1/2 B2:1/2 r:1/2 A2:1 B2:1/2",
              "C#3:1 r:1/2 B2:1/2", "C#3:1/2 A2:1 B2:1/2"),
"C#7b9":     ("F3 G#3 B3", "B3 D4",
              "C#3:1 r:1/2 F3:1/2 r:1/2 G#2:1 B2:1/2",
              "C#3:1/2 D3:1/2 r:1/2 B2:1/2 r:1/2 G#2:1 B2:1/2",
              "C#3:1 r:1/2 G#2:1/2", "C#3:1/2 G#2:1 B2:1/2"),
"C9#11":     ("E3 Bb3 D4", "E4 F#4",
              "C3:1 r:1/2 E3:1/2 r:1/2 G2:1 Bb2:1/2",
              "C3:1/2 D3:1/2 r:1/2 E3:1/2 r:1/2 G2:1 Bb2:1/2",
              "C3:1 r:1/2 E3:1/2", "C3:1/2 G2:1 Bb2:1/2"),
"DMaj9":     ("F#3 A3 C#4", "D4 E4",
              "D3:1 r:1/2 C#3:1/2 r:1/2 A2:1 F#2:1/2",
              "D3:1/2 E3:1/2 r:1/2 C#3:1/2 r:1/2 A2:1 F#2:1/2",
              "D3:1 r:1/2 A2:1/2", "D3:1/2 A2:1 F#2:1/2"),
"F#7alt":    ("E3 A3 D4", "A#3 C#4",
              "F#2:1 r:1/2 A#2:1/2 r:1/2 E2:1 A2:1/2",
              "F#2:1/2 G2:1/2 r:1/2 A#2:1/2 r:1/2 D3:1 C#3:1/2",
              "F#2:1 r:1/2 A#2:1/2", "F#2:1/2 E3:1 D3:1/2"),
"GMaj7#11":  ("F#3 B3 D4", "B3 F#4",
              "G2:1 r:1/2 B2:1/2 r:1/2 D3:1 F#2:1/2",
              "G2:1/2 A2:1/2 r:1/2 B2:1/2 r:1/2 D3:1 C#3:1/2",
              "G2:1 r:1/2 B2:1/2", "G2:1/2 D3:1 F#2:1/2"),
"Em9":       ("G3 B3 D4", "B3 E4",
              "E2:1 r:1/2 B2:1/2 r:1/2 G2:1 D3:1/2",
              "E2:1/2 F#2:1/2 r:1/2 G2:1/2 r:1/2 B2:1 D3:1/2",
              "E2:1 r:1/2 G2:1/2", "E2:1/2 B2:1 D3:1/2"),
"F#m9":      ("E3 A3 C#4", "F#4 C#4",
              "F#2:1 r:1/2 A2:1/2 r:1/2 C#3:1 E3:1/2",
              "F#2:1/2 G#2:1/2 r:1/2 A2:1/2 r:1/2 C#3:1 E2:1/2",
              "F#2:1 r:1/2 A2:1/2", "F#2:1/2 C#3:1 E2:1/2"),
"G#7alt":    ("F#3 C4 E4", "B3 E4",
              "G#2:1 r:1/2 C3:1/2 r:1/2 F#2:1 E2:1/2",
              "G#2:1/2 A2:1/2 r:1/2 C3:1/2 r:1/2 F#2:1 E2:1/2",
              "G#2:1 r:1/2 C3:1/2", "G#2:1/2 F#2:1 E2:1/2"),
"G9#11":     ("F3 B3 D4", "A3 C#4",
              "G2:1 r:1/2 B2:1/2 r:1/2 D3:1 F2:1/2",
              "G2:1/2 A2:1/2 r:1/2 B2:1/2 r:1/2 D3:1 F2:1/2",
              "G2:1 r:1/2 B2:1/2", "G2:1/2 D3:1 F2:1/2"),
"DMaj7#11":  ("F#3 A3 C#4", "D4 G#3",
              "D3:1 r:1/2 F#2:1/2 r:1/2 A2:1 C#3:1/2",
              "D3:1/2 C#3:1/2 r:1/2 A2:1/2 r:1/2 F#2:1 G#2:1/2",
              "D3:1 r:1/2 A2:1/2", "D3:1/2 A2:1 F#2:1/2"),
"AMaj9":     ("G#3 B3 C#4", "C#4 E4",
              "A2:1 r:1/2 C#3:1/2 r:1/2 E2:1 G#2:1/2",
              "A2:1/2 B2:1/2 r:1/2 C#3:1/2 r:1/2 E2:1 G#2:1/2",
              "A2:1 r:1/2 C#3:1/2", "A2:1/2 E2:1 G#2:1/2"),
"C#m7b5":    ("E3 G3 B3", "C#4 E4",
              "C#3:1 r:1/2 E3:1/2 r:1/2 G2:1 B2:1/2",
              "C#3:1/2 D3:1/2 r:1/2 E3:1/2 r:1/2 G2:1 B2:1/2",
              "C#3:1 r:1/2 E3:1/2", "C#3:1/2 G2:1 B2:1/2"),
"B7b9":      ("A3 C4 D#4", "F#3 D#4",
              "B2:1 r:1/2 D#3:1/2 r:1/2 A2:1 F#2:1/2",
              "B2:1/2 C3:1/2 r:1/2 D#3:1/2 r:1/2 A2:1 F#2:1/2",
              "B2:1 r:1/2 A2:1/2", "B2:1/2 F#2:1 A2:1/2"),
"A13":       ("G3 C#4 F#4", "C#4 F#4",
              "A2:1 r:1/2 C#3:1/2 r:1/2 G2:1 F#2:1/2",
              "A2:1/2 B2:1/2 r:1/2 C#3:1/2 r:1/2 G2:1 F#2:1/2",
              "A2:1 r:1/2 C#3:1/2", "A2:1/2 G2:1 F#2:1/2"),
}

def parse(text):
    out = []
    pos = Fraction(0)
    for tok in text.split():
        i = 0
        while i < len(tok) and tok[i] in ">~^=.":
            i += 1
        mark, body = tok[:i], tok[i:]
        p, ds = body.split(":")
        d = Fraction(ds)
        out.append((float(pos), p, float(d), mark))
        pos += d
    return out, float(pos)


def line(sb, tid, bar, bars, vel=80, legato=0.86, step=0.0):
    """Write strict four-beat bars; fail loudly on any bar-length error."""
    if isinstance(bars, str):
        bars = [bars]
    for k, text in enumerate(bars):
        ev, total = parse(text)
        if abs(total - 4) > 1e-6:
            raise ValueError("%s bar %d has %.3f beats: %s" % (tid, bar + k + 1, total, text))
        base = vel + step * k
        # Phrase-level contour over each four-bar group.
        contour = [0, -3, 3, -1][k % 4]
        for j, (o, p, d, m) in enumerate(ev):
            if p == "r":
                continue
            pitch = nn(p)
            t = (bar + k) * 4 + o
            v = base + contour + (3 if abs(o % 1) < 1e-6 else -3)
            v += 0.45 * (pitch - 62)
            dur = d * legato
            if ">" in m:
                v += 10
            if "~" in m:
                v -= 17
                dur = min(d * 0.48, 0.25)
            if "." in m:
                dur = d * 0.55
            if "^" in m:
                v += 3
                dur = d - 0.08
            if "=" in m:
                # Hold the theme pitch, then a quick, fading two-note fall and a breath.
                hold = d - 0.375 if d >= 1 else d - 0.25
                fall = (d - hold) / 2
                sb.add_note(tid, t, hold, pitch, v + 2)
                sb.add_note(tid, t + hold, fall * 0.85, pitch - 1, v - 17)
                sb.add_note(tid, t + hold + fall, fall * 0.8, pitch - 2, v - 22)
            else:
                sb.add_note(tid, t, dur, pitch, v)


def chord(sb, tid, t, dur, sym, vel=52, kind=None):
    kind = kind if kind is not None else (0 if tid == EP else 1)
    ps = [nn(p) for p in BOOK[sym][kind].split()]
    for i, p in enumerate(sorted(ps)):
        sb.add_note(tid, t + i * 0.008, dur, p, vel - i * 2)


def sym(sb, bar, beat=0):
    return sb.chord_at(bar, beat)["sym"]


def clear(sb, tid, start, end):
    notes = sb.tm[tid]["_notes"]
    a, b = start * 480 - 20, end * 480 - 20
    notes[:] = [n for n in notes if not (a <= n["tick"] < b)]
    for n in notes:
        if n["tick"] < a and n["tick"] + n["duration"] > a + 20:
            n["duration"] = max(40, int(a + 20 - n["tick"]))


# Written bass fills occupying beats 3-4 of the bar before a new section.
KICK, STICK, SN, HHC, HHP, HHO, CR, RIDE = 36, 37, 38, 42, 44, 46, 49, 51
TOM_L, TOM_M, TOM_H = 41, 45, 48


def drum(sb, bar, o, pitch, vel, dur=0.2):
    sb.add_note(DR, bar * 4 + o, dur, pitch, vel)


def kit(sb, bar, style="boog", e=0.6, k=0, crash=False, fill=False):
    split = len(sb.bars[bar]) > 1
    kicks = [0, 1.5, 2.5]
    if split:
        for o, _ in sb.bars[bar][1:]:
            kicks.append(o)
    if style == "bridge":
        kicks = [0, 2.5] if not split else [0] + [o for o, _ in sb.bars[bar][1:]]
    elif style == "break":
        kicks = [0, 2.5]
    elif style == "intro":
        kicks = [0, 2.5]
    for o in sorted(set(kicks)):
        drum(sb, bar, o, KICK, (76 if o == 0 else 65) + e * 16, 0.3)

    if style in ("intro", "bridge", "break"):
        for o in (1, 3):
            drum(sb, bar, o, STICK, 43 + e * 20, 0.22)
        if style == "bridge":
            for o, a in ((0, 0), (1.5, -5), (2, -3), (3, -2)):
                drum(sb, bar, o, RIDE, 31 + e * 13 + a, 0.5)
        else:
            for o in (0, 2):
                drum(sb, bar, o, HHP, 28 + e * 12)
    elif style == "ride":
        # Soft ride; occasional short half-open hat as the Rhodes solo builds.
        offsets = (0, 1, 2, 3) if k < 4 else (0, 1, 1.5, 2, 3, 3.5)
        for o in offsets:
            drum(sb, bar, o, RIDE, (30 if o % 1 else 35) + e * 13, 0.45)
        for o in (1, 3):
            drum(sb, bar, o, HHP, 34 + e * 12)
            drum(sb, bar, o, SN if k >= 4 else STICK, (57 if k >= 4 else 46) + e * 12, 0.25)
        if k >= 4:
            drum(sb, bar, 3.5, HHO, 31 + e * 8, 0.22)
    else:
        # Alternate quiet eighth hats; leave out the final offbeats during a fill.
        for i in range(8):
            o = i * 0.5
            if fill and o >= 3:
                continue
            drum(sb, bar, o, HHC, (25 if i % 2 == 0 else 32) + e * 15)
        for o in (1, 3):
            if fill and o == 3:
                continue
            drum(sb, bar, o, SN, 57 + e * 22, 0.3)
        if k % 4 == 2 and e >= 0.7:
            drum(sb, bar, 1.75, SN, 25)
    if crash:
        drum(sb, bar, 0, CR, 48 + e * 12, 1.0)
    if fill:
        pat = [(3, TOM_H), (3.5, TOM_M), (3.75, TOM_L)] if e >= 0.7 else [(3, TOM_M), (3.5, TOM_L)]
        for j, (o, p) in enumerate(pat):
            drum(sb, bar, o, p, 47 + e * 17 + j * 3, 0.25)


def groove(sb, bar, k=0, rh=1, gt=1, e=0.6, style="boog", crash=False, fill=None, bass=True):
    """One bar of locked accompaniment. rh/gt: 0 out, 1 full, 2 sparse."""
    segs = sb.bars[bar]
    t = bar * 4
    bv = 86 + e * 12
    rv = 43 + e * 12
    gv = 40 + e * 12

    if len(segs) == 1:
        s = segs[0][1]["sym"]
        bt = BOOK[s][2 + (k % 2)]
        bs = parse(bt)
        assert bs[1] == 4, (s, bt, bs[1])
        if bass:
            for o, p, d, m in bs[0]:
                if p != "r":
                    sb.add_note(BS, t + o, d * 0.88, nn(p), bv + (5 if o == 0 else -3))
        if rh == 1:
            hits = [(0, 0.8, 0), (1.5, 0.38, 4), (2.5, 1.05, -2)] if k % 2 == 0 else [(0, 1.15, 0), (2.5, 0.65, 2), (3.5, 0.32, -5)]
        elif rh == 2:
            hits = [(0, 1.3, -4), (2.5, 1.2, -6)]
        else:
            hits = []
        for o, d, a in hits:
            chord(sb, EP, t + o, d, s, rv + a)
        if gt == 1:
            gh = [(1, 0.3, s), (3, 0.3, s)] if k % 2 == 0 else [(1, 0.3, s), (3.5, 0.3, s)]
        elif gt == 2:
            gh = [(1.5, 0.3, s), (3, 0.35, s)]
        else:
            gh = []
        for o, d, s2 in gh:
            chord(sb, GT, t + o, d, s2, gv + (3 if o == 3.5 else 0))

    elif len(segs) == 2 and segs[1][0] == 2:
        s1, s2 = segs[0][1]["sym"], segs[1][1]["sym"]
        if bass:
            for half, (s, idx) in enumerate(((s1, 4), (s2, 5))):
                bs = parse(BOOK[s][idx])
                assert bs[1] == 2, (s, bs[1])
                for o, p, d, m in bs[0]:
                    if p != "r":
                        sb.add_note(BS, t + half * 2 + o, d * 0.88, nn(p), bv + (5 if o == 0 else -3))
        if rh == 1:
            hits = [(0, 0.8, s1), (1.5, 0.35, s1), (2, 0.4, s2), (2.5, 1.0, s2)]
            if k % 2:
                hits = [(0, 1.2, s1), (2, 0.4, s2), (2.5, 0.7, s2)]
        elif rh == 2:
            hits = [(0, 1.5, s1), (2, 1.5, s2)]
        else:
            hits = []
        for o, d, s in hits:
            chord(sb, EP, t + o, d, s, rv + (0 if o in (0, 2) else -5))
        if gt == 1:
            for o, s in ((1, s1), (3, s2)):
                chord(sb, GT, t + o, 0.3, s, gv)
        elif gt == 2:
            chord(sb, GT, t + 3, 0.4, s2, gv)

    else:
        # ii-V-i cadence bar: C#m7b5 - F#7alt - Bm6
        ends = [o for o, _ in segs[1:]] + [4]
        for (o, c), end in zip(segs, ends):
            s = c["sym"]
            d = end - o
            if bass:
                p = BOOK[s][4].split()[0].split(":")[0]
                sb.add_note(BS, t + o, d * 0.86, nn(p), bv + 2)
            if rh:
                chord(sb, EP, t + o, min(d * 0.8, 1.5), s, rv)
            if gt and o == 2:
                chord(sb, GT, t + o, 0.4, s, gv)

    kit(sb, bar, style=style, e=e, k=k, crash=crash, fill=fill is not None)

    if fill is not None:
        # A connecting bass fill replaces the second half of the last bar.
        clear(sb, BS, t + 2, t + 4)
        fs = parse(fill)
        assert fs[1] == 2, (fill, fs[1])
        for o, p, d, m in fs[0]:
            if p != "r":
                sb.add_note(BS, t + 2 + o, d * 0.86, nn(p), bv + (8 if ">" in m else 2))


def section_groove(sb, start, n, fill=None, crash=False, **kw):
    for k in range(n):
        opts = dict(kw)
        groove(sb, start + k, k=k, crash=crash and k == 0,
               fill=fill if k == n - 1 else None, **opts)


def build(out):
    sb = Song("juniper_20261229_umber_mountain_king", "Umber Mountain King", "B minor", 112,
              swing=0.5, seed=1230, style="minor soul-jazz boogaloo (straight 8ths)", source=SOURCE, iteration=2,
              form="intro(bass ostinato + drums)-head A1 A2 B A3-bari solo(16)-Rhodes solo(8, ride)-breakdown(2)-out head(A1 A2 A3, guitar and Rhodes countermelodies)-shout tag(2)-coda")
    sb.add_track(BX, "Baritone Sax", 0, 67, "#4fc3f7", volume=124, pan=60, role="lead", lay=6, jit=5)
    sb.add_track(EP, "Rhodes", 1, 4, "#81c784", volume=70, pan=44, lay=2, jit=4)
    sb.add_track(GT, "Jazz Guitar", 2, 26, "#ffb74d", volume=64, pan=86, lay=4, jit=4)
    sb.add_track(BS, "Fingered Bass", 3, 33, "#e57373", volume=101, pan=64, jit=3)
    sb.add_track(DR, "Drum Kit", 9, 0, "#ba68c8", volume=82, pan=64, jit=3)

    s_in = sb.add_section("Intro", ["Bm9", [(0, "F#7alt"), (2, "C9#11")]], .35)
    a1 = sb.add_section("Head A1", H_A1, .6)
    a2 = sb.add_section("Head A2", H_A2, .65)
    b = sb.add_section("Head B", H_B, .45)
    a3 = sb.add_section("Head A3", H_A3, .75)
    sx1 = sb.add_section("Bari Solo 1", HEAD[:4], .45)
    sx2 = sb.add_section("Bari Solo 2", HEAD[4:4+4], .6)
    sx3 = sb.add_section("Bari Solo 3", HEAD[8:12], .75)
    sx4 = sb.add_section("Bari Solo 4", HEAD[12:], .85)
    ep = sb.add_section("Rhodes Solo", H_B + H_A3, .6)
    bd = sb.add_section("Breakdown", ["Bm9", [(0, "C9#11"), (2, "F#7alt")]], .3)
    o1 = sb.add_section("Out A1", O_A1, .8)
    o2 = sb.add_section("Out A2", O_A2, .8)
    o3 = sb.add_section("Out A3", O_A3, .9)
    sh = sb.add_section("Shout Tag", SHOUT_CH, 1.0)
    co = sb.add_section("Coda", ["Bm9", "Bm6"], .35)

    # Intro: sparse bass and drums, then guitar answers in bar 2.
    line(sb, BS, s_in, [
        "B2:1/2 C#3:1/2 D3:1/2 E3:1/2 F#3:1/2 D3:1/2 ^F#2:1",
        "F#2:1/2 A#2:1/2 F#2:1/2 A2:1/2 C3:1/2 Bb2:1/2 A#2:1/2 C#3:1/2",
    ], vel=95)
    for k in range(2):
        kit(sb, s_in + k, "intro", .45, k=k, fill=k == 1)
    chord(sb, GT, (s_in + 1) * 4 + 1, .35, "F#7alt", 48)
    chord(sb, GT, (s_in + 1) * 4 + 2, .4, "C9#11", 51)
    chord(sb, GT, (s_in + 1) * 4 + 3, .3, "C9#11", 47)

    # Opening head.
    line(sb, BX, a1, A1, vel=79)
    line(sb, BX, a2, A2, vel=80)
    line(sb, BX, b, B, vel=73, legato=.93)
    line(sb, BX, a3, A3, vel=83)
    section_groove(sb, a1, 4, e=.58, crash=True, fill="F#2:1/2 D3:1/2 E2:1/2 F#2:1/2")
    section_groove(sb, a2, 4, e=.64, fill="C#3:1/2 A2:1/2 D3:1/2 F2:1/2")
    section_groove(sb, b, 4, rh=2, gt=0, e=.43, style="bridge", fill="F#2:1/2 A#2:1/2 C#3:1/2 A#2:1/2")
    section_groove(sb, a3, 4, e=.72, crash=True, fill="B2:1/2 r:1/2 D3:1/4 C#3:1/4 A#2:1/2")

    # Replace the last guitar dyad in A1 and A2 with short melodic replies.
    for bar, notes in (
        (a1 + 3, [(3.5, .18, "C#4"), (3.75, .2, "A3")]),
        (a2 + 3, [(3.25, .2, "B3"), (3.5, .2, "D4"), (3.75, .2, "C#4")]),
    ):
        clear(sb, GT, bar * 4 + 3, bar * 4 + 4)
        vel = 56
        for o, d, p in notes:
            sb.add_note(GT, bar * 4 + o, d, nn(p), vel)
            vel -= 4

    # Bari solo: stop-time, then gradual assembly of the band. Guitar lays out for most of it.
    for k in range(2):
        bar = sx1 + k
        t = bar * 4
        s = sym(sb, bar)
        chord(sb, EP, t, .55, s, 57)
        sb.add_note(BS, t, .65, nn(BOOK[s][4].split()[0].split(":")[0]), 99)
        drum(sb, bar, 0, KICK, 91, .3)
        drum(sb, bar, 0, TOM_L if k else CR, 53 if k else 49, .6)
        drum(sb, bar, 3, STICK, 38)
    section_groove(sb, sx1 + 2, 2, rh=2, gt=0, e=.43, fill="F#2:1/2 A#2:1/2 E2:1/2 F#2:1/2")
    section_groove(sb, sx2, 4, rh=1, gt=0, e=.58, fill="C#3:1/2 B2:1/2 A2:1/2 F2:1/2")
    section_groove(sb, sx3, 4, rh=2, gt=0, e=.72, style="bridge", fill="F#2:1/2 D3:1/2 C#3:1/2 A#2:1/2")
    section_groove(sb, sx4, 4, rh=1, gt=2, e=.83, crash=True, fill="B2:1/2 C#3:1/2 E2:1/2 F2:1/2")
    for k, text in enumerate(BARI_SOLO):
        v = [66, 68, 69, 71, 73, 74, 77, 77, 79, 81, 84, 89, 85, 83, 79, 74][k]
        line(sb, BX, sx1 + k, text, vel=v)

    # Two soft guitar replies where the bari rests at the end of bars 5 and 7.
    line(sb, GT, sx2 + 0, "r:3 D4:1/4 C#4:1/4 B3:1/2", vel=56)
    line(sb, GT, sx2 + 2, "r:3 A3:1/2 F#3:1/2", vel=56)

    # Rhodes solo with left-hand support; bari and guitar stay mostly out.
    for k in range(8):
        groove(sb, ep + k, k=k, rh=0, gt=2 if k >= 4 else 0,
               e=.43 if k < 4 else .72, style="ride", crash=k == 4,
               fill="B2:1/2 A2:1/2 F#2:1/2 A#2:1/2" if k == 7 else None)
    for k, text in enumerate(RHODES_SOLO):
        line(sb, EP, ep + k, text, vel=[67, 68, 70, 72, 75, 78, 83, 75][k], legato=.88)
    for k in range(8):
        bar = ep + k
        for o, c in sb.bars[bar]:
            for q in BOOK[c["sym"]][0].split()[:2]:
                sb.add_note(EP, bar * 4 + o, .7, nn(q), 41 + k)
    # Guitar answer after the Rhodes line comes to rest.
    clear(sb, GT, (ep + 7) * 4 + 2, (ep + 7) * 4 + 4)
    line(sb, GT, ep + 7, "r:3 D4:1/4 C#4:1/4 B3:1/2", vel=57)
    # One low bari answer in a Rhodes rest.
    line(sb, BX, ep + 1, "r:3 F#3:1/2 B3:1/2", vel=62)

    # Breakdown: bass Grieg ostinato, sparse drums, one bari fragment.
    line(sb, BS, bd, [
        "B2:1/2 C#3:1/2 D3:1/2 E3:1/2 F#3:1/2 D3:1/2 ^F#2:1",
        "C3:1/2 Bb2:1/2 C3:1 F#2:1/2 A#2:1/2 C#3:1/4 E3:1/4 F#3:1/4 C#3:1/4",
    ], vel=96)
    kit(sb, bd, "break", .32)
    kit(sb, bd + 1, "break", .48, fill=True)
    line(sb, BX, bd + 1, "r:2 D4:1/2 C#4:1/2 A#3:1/2 r:1/2", vel=66)

    # Out-head with alternating written countermelodies.
    line(sb, BX, o1, OA1, vel=81)
    line(sb, BX, o2, OA2, vel=84)
    line(sb, BX, o3, OA3, vel=88)
    section_groove(sb, o1, 4, rh=1, gt=0, e=.76, crash=True, fill="F#2:1/2 A#2:1/2 C#3:1/2 A#2:1/2")
    section_groove(sb, o2, 4, rh=0, gt=1, e=.78, fill="F#2:1/2 E2:1/2 G2:1/2 A#2:1/2")
    section_groove(sb, o3, 4, rh=2, gt=0, e=.88, crash=True, fill="B2:1/2 A2:1/2 F#2:1/2 A#2:1/2")
    line(sb, GT, o1, GT_OUT1, vel=66, legato=.93)
    line(sb, EP, o2, EP_OUT2, vel=68, legato=.94)
    line(sb, GT, o3, GT_OUT3, vel=70, legato=.93)
    # Rhodes leaves space under the Out A2 line; guitar dyads continue harmony.
    for k in range(4):
        bar = o2 + k
        for o, c in sb.bars[bar][1:]:
            chord(sb, GT, bar * 4 + o, .35, c["sym"], 45)

    # Shout tag: rhythmic acceleration at constant tempo, unison and chord hits.
    line(sb, BX, sh, SHOUT, vel=91, legato=.78)
    line(sb, BS, sh, [
        ">B2:1 >D3:1 >E2:1/2 D3:1/2 E2:1/2 G2:1/2",
        ">G2:1/2 D3:1/2 F#2:1/4 A#2:1/4 C#3:1/4 E3:1/4 C3:1/4 r:1/4 C3:1/4 r:1/4 >C3:1/2 r:1/2",
    ], vel=99, legato=.75)
    line(sb, GT, sh, [
        ">B3:1 >D4:1 >B3:1/2 G3:1/2 B3:1/2 E4:1/2",
        ">D4:1/2 F#4:1/2 E4:1/4 C#4:1/4 A#3:1/4 C#4:1/4 E4:1/4 D4:1/4 C4:1/4 Bb3:1/4 >C4:1/2 r:1/2",
    ], vel=72, legato=.72)
    for o, c in sb.bars[sh]:
        chord(sb, EP, sh * 4 + o, .8, c["sym"], 61)
    chord(sb, EP, sh * 4 + 3, .35, "Em9", 59)
    chord(sb, EP, sh * 4 + 3.5, .35, "Em9", 62)
    for o, d, s, v in (
        (0, .4, "GMaj7#11", 62), (.5, .4, "GMaj7#11", 64),
        (1, .35, "F#7alt", 63), (1.5, .35, "F#7alt", 65),
        (2, .3, "C9#11", 65), (2.5, .3, "C9#11", 67),
        (3, .4, "C9#11", 72),
    ):
        chord(sb, EP, (sh + 1) * 4 + o, d, s, v)
    for o, p, v in (
        (0, KICK, 96), (0, CR, 57), (1, SN, 75), (1, KICK, 85),
        (2, KICK, 91), (2.5, SN, 62), (3, KICK, 89), (3.5, SN, 73),
    ):
        drum(sb, sh, o, p, v, .3)
    for o, p, v in (
        (0, KICK, 96), (0.5, SN, 73), (1, KICK, 94), (1.5, SN, 74),
        (2, KICK, 94), (2.25, TOM_H, 66), (2.5, TOM_M, 70),
        (2.75, TOM_L, 75), (3, KICK, 102), (3, CR, 59),
    ):
        drum(sb, sh + 1, o, p, v, .3)

    # Coda: sudden drop to four quiet parts; guitar remains out.
    line(sb, BX, co, [
        "B3:1/2 ~C#4:1/2 D4:1/2 ~E4:1/2 F#4:1/2 D4:1/2 ^F#4:1",
        "^B3:3 r:1",
    ], vel=69, legato=.92)
    sb.add_note(BS, co * 4, 3.7, nn("B2"), 88)
    sb.add_note(BS, (co + 1) * 4, 3.2, nn("B2"), 84)
    chord(sb, EP, co * 4, 3.6, "Bm9", 43)
    chord(sb, EP, (co + 1) * 4, 3.2, "Bm6", 42)
    drum(sb, co, 0, KICK, 66)
    drum(sb, co, 1, STICK, 36)
    drum(sb, co, 3, STICK, 32)
    drum(sb, co + 1, 0, KICK, 65)
    drum(sb, co + 1, 0, TOM_L, 43, .5)

    # Resolve identical/overlapping notes on the monophonic parts and duplicate keyboard pitches.
    cleanup(sb)
    sb.export(out, "umber_mountain_king.mid")


def cleanup(sb):
    for tid in (BX, BS, EP, GT):
        ns = sorted(sb.tm[tid]["_notes"], key=lambda n: (n["tick"], n["pitch"]))
        if tid in (BX, BS):
            for i in range(len(ns) - 1):
                n, nx = ns[i], ns[i + 1]
                if n["tick"] + n["duration"] > nx["tick"]:
                    n["duration"] = max(20, nx["tick"] - n["tick"] - 4)
        else:
            last = {}
            keep = []
            for n in ns:
                p = last.get(n["pitch"])
                if p is not None and n["tick"] - p["tick"] < 30:
                    p["duration"] = max(p["duration"], n["duration"])
                    p["velocity"] = max(p["velocity"], n["velocity"])
                    continue
                if p is not None and p["tick"] + p["duration"] > n["tick"]:
                    p["duration"] = max(20, n["tick"] - p["tick"] - 2)
                last[n["pitch"]] = n
                keep.append(n)
            ns = keep
        sb.tm[tid]["_notes"] = ns


if __name__ == "__main__":
    build(os.path.join(os.path.dirname(os.path.abspath(__file__)), "r2"))
