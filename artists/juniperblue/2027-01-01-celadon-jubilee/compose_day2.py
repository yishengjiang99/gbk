#!/usr/bin/env python3
"""
Celadon Jubilee - Day 2 (iteration 2/3), 2027-01-02.
Source: Ode to Joy, Ludwig van Beethoven, Symphony No. 9, Op. 125 (1822-1824), public domain.
Rebuilds Day 1 and replaces its melodies, both solos and several arrangements.
All melodic material is explicitly written in C and transposed to D.
Usage: python3 compose_day2.py [output folder]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compose_r1
from compose_drafts import *

# ---------------- Clarinet heads ----------------
HEAD = {
"Head A1": """
E4:1 E4:1 F4:1 G4:1 G4:1 F4:1 E4:1 D4:0.5 r:0.5 |
C4:1 C4:1 D4:1 E4:2 D4:0.5 D4:1.5 r:0.5 D4:0.5
""",
"Head A2": """
E4:1 E4:1 F4:1 G4:1.5 F4:0.5 E4:1 D4:1 r:1 |
C4:1 C4:1 D4:0.5 F#4:0.5 E4:1 D4:1.5 C4:1.5 r:1
""",
"Head B": """
D4:1 D4:1 E4:1 C4:0.5 r:0.5 |
D4:1 E4:0.5 F4:0.5 E4:1.5 r:0.5 |
D4:1 E4:0.5 F4:0.5 E4:0.5 D4:2 C4:0.5 D4:0.5 G3:1.5 r:0.5 C4:0.5
""",
"Head A3": """
E4:1 E4:1 F4:1 G4:1 G4:1 F4:1 E4:1 r:1 |
C4:1 C4:1 D4:1 E4:2 D4:1 B3:0.5 C4:1.5
""",
}

OUT = {
"Out A1": """
E4:1 E4:1 F4:1 G4:1.5 F4:0.5 E4:1 D4:1 r:1 |
C4:1 C4:1 D4:1 E4:2 D4:0.5 C4:0.5 B3:1 r:1
""",
"Out A2": """
A3:1 A3:1 Bb3:1 C4:1.5 Bb3:0.5 A3:1 G3:1 r:0.5 Bb3:0.5 |
C4:1 C4:1 D4:0.5 E4:1.5 D4:1 C4:0.5 Bb3:0.5 A3:1 r:0.5 C4:0.5
""",
"Out B": """
D4:1 D4:1 E4:1 C4:0.5 r:0.5 |
D4:1 E4:0.5 F4:0.5 E4:1 r:1 |
D4:1 E4:0.5 F4:0.5 E4:1.5 r:0.5 |
C4:1 D4:1 G3:1 r:0.5 C4:0.5
""",
"Out A3": """
E4:1 E4:1 F4:1 G4:1 G4:1 F4:1 E4:0.5 F4:0.5 D4:0.5 r:0.5 |
C4:1 C4:1 D4:1 E4:1 D4:1.5 Bb3:0.5 C4:1.5 r:0.5
""",
}

# ---------------- Hand-written clarinet solo ----------------
# 1: stop-time question; 2: syncopated motif with blue notes;
# 3: rising bebop run to the climax; 4: relaxed return to the theme.
CLARINET_SOLO = [
"""
E4:1 E4:1 F4:1 G4:1 r:2 A3:0.5 B3:0.5 D4:0.5 r:0.5 |
C4:1 C4:0.5 D4:0.5 E4:2 r:1 B3:0.5 A3:0.5 G3:1.5 r:0.5
""",
"""
r:0.5 E4:0.5 E4:0.5 F4:0.5 A4:2.5 G4:0.5 F4:0.5 D4:0.5 E4:0.5 r:1.5 |
C4:1 C4:0.5 Eb4:0.5 E4:1 F#4:0.5 A4:1 F4:0.5 E4:1 C4:1 r:1
""",
"""
r:0.5 D4:0.5 D4:0.5 E4:0.5 G4:0.5 A4:0.5 G4:0.5 C4:0.5 |
D4:0.5 E4:0.5 F4:0.5 A4:0.5 G4:1 F4:0.5 E4:0.5 |
F4:0.5 E4:0.5 D4:0.5 F4:0.5 A4:0.5 G4:0.5 A4:1 |
G4:2 F4:0.5 Eb4:0.5 r:1
""",
"""
E4:1 E4:1 F4:1 G4:1.5 F4:0.5 E4:1 D4:1 r:1 |
C4:1 C4:1 D4:1 E4:2 D4:1 B3:0.5 C4:1.5
""",
]

# ---------------- Hand-written French horn solo ----------------
# 1: lyrical theme; 2: low, syncopated chromatic color;
# 3: stepwise ascent to a sustained climax; 4: descent and resolution.
HORN_SOLO = [
"""
E4:1 E4:1 F4:1 G4:0.5 F4:0.5 |
D4:1.5 B3:0.5 D4:1 r:1 |
G3:1 C4:1 E4:2.5 C4:0.5 A3:1 D4:1 r:1
""",
"""
r:1 C4:0.5 C4:0.5 D4:3 Bb3:0.5 A3:0.5 G3:1 r:1 |
F3:1 F3:1 F#3:1 A3:1 C4:0.5 D4:0.5 Eb4:1 E4:1.5 r:0.5
""",
"""
A3:1 C4:1 E4:1.5 r:0.5 |
D4:1 D4:0.5 E4:0.5 F4:1 E4:0.5 D4:0.5 |
F4:1 E4:0.5 F4:0.5 G4:2.5 E4:1 C4:0.5 Db4:1 r:1
""",
"""
C4:1 C4:1 D4:1 E4:1.5 D4:0.5 B3:1 C4:1.5 r:0.5 |
A3:1.5 C4:0.5 E4:2 D4:1 B3:1 C4:1.5 r:0.5
""",
]

COUNTER = {
"Out A1": """
C4:2 A3:2 F3:1.5 E3:0.5 Ab3:1 C4:0.5 Ab3:0.5 |
E3:2 A3:2 C4:2 B3:1 D4:0.5 r:0.5
""",
"Out A2": """
D4:2 Bb3:2 A3:2 Bb3:1 r:1 |
Eb4:2 D4:2 Ab3:1 D4:1 E4:1.5 r:0.5
""",
"Out B": """
r:8 Bb3:2 A3:2 Ab3:2 F3:1 r:1
""",
"Out A3": """
A3:2 Bb3:2 C4:1.5 A3:0.5 B3:1 D4:1 |
C4:2 A3:2 Ab3:1 F3:1 G3:2
""",
}

def duration(text):
    total = 0.0
    for tok in text.replace("|", " ").split():
        tok = tok.lstrip(">~^")
        ds = tok.split(":")[1]
        if "/" in ds:
            a, b = ds.split("/")
            total += float(a) / float(b)
        else:
            total += float(ds)
    return total

def build(out):
    # Capture Day 1 before overlap cleanup and export.
    original = Arrange.export
    captured = {}
    Arrange.export = lambda self, out_dir, mid_name: captured.update(song=self)
    try:
        compose_r1.build(out, iteration=2)
    finally:
        Arrange.export = original
    s = captured["song"]
    BAR = PPQ * 4

    def find(name):
        return next(x for x in s.sections if x["name"] == name)

    def clear(tid, first, count):
        """Clear 1-based bars [first, first+count)."""
        lo, hi = (first - 1) * BAR, (first + count - 1) * BAR
        kept = []
        for n in s.tm[tid]["_notes"]:
            if lo - 12 <= n["tick"] < hi - 12:
                continue
            if n["tick"] < lo - 12 and n["tick"] + n["duration"] > lo:
                n["duration"] = max(20, lo - n["tick"] - 12)
            kept.append(n)
        s.tm[tid]["_notes"] = kept

    def write(tid, first, count, text, vel=80, legato=.92):
        got = duration(text)
        if abs(got - count * 4) > 1e-6:
            raise ValueError("bar %d %s: expected %s beats, got %s\n%s" %
                             (first, tid, count * 4, got, text))
        s.mel(tid, first - 1, 0, text, vel=vel, legato=legato)

    def replace(tid, name, text, vel=80, legato=.92):
        x = find(name)
        clear(tid, x["startBar"], x["bars"])
        write(tid, x["startBar"], x["bars"], text, vel, legato)

    def set_chords(first, text):
        for k, spec in enumerate(ch(text)):
            if isinstance(spec, str):
                s.bars[first - 1 + k] = [(0.0, parse_chord(spec, s.T))]
            else:
                s.bars[first - 1 + k] = [(float(o), parse_chord(c, s.T)) for o, c in spec]

    def piano(first, beat, dur, vel=46):
        s.hit("trk_keys", (first - 1) * 4 + beat, dur, s.chord_at(first - 1, beat),
              vel, 52, 67)

    def drum(first, events):
        for o, p, v in events:
            s.add_note("trk_dr", (first - 1) * 4 + o, .22, p, v)

    ALL = ["trk_lead", "trk_other", "trk_keys", "trk_bs", "trk_dr"]

    # Expand the four-bar drum exchange into two rounds of trading fours.
    trade = find("Drum Trade")
    start = trade["startBar"]            # 55
    old_end = start + trade["bars"]      # 59
    extra = 12
    boundary = (old_end - 1) * BAR
    for t in s.tracks:
        for n in t["_notes"]:
            if n["tick"] >= boundary - 12:
                n["tick"] += extra * BAR
    s.bars[old_end - 1:old_end - 1] = [None] * extra
    for x in s.sections:
        if x["startBar"] >= old_end:
            x["startBar"] += extra
    ti = s.sections.index(trade)
    new_sections = [
        {"name": "Trade 1 - Clarinet Four", "startBar": start, "bars": 4, "energy": .7},
        {"name": "Trade 1 - Drum Four", "startBar": start + 4, "bars": 4, "energy": .65},
        {"name": "Trade 2 - French Horn Four", "startBar": start + 8, "bars": 4, "energy": .7},
        {"name": "Trade 2 - Drum Four", "startBar": start + 12, "bars": 4, "energy": .75},
    ]
    s.sections[ti:ti + 1] = new_sections
    set_chords(start,
        "Cmaj9 Dm9 | Dm9 G13 | Cmaj9 Am9 | Am9 G13 | "
        "Cmaj9 Dm9 | Dm9 G13 | Cmaj9 Am9 | Am9 G13 | "
        "Fmaj9 Bbmaj7#11 | Dm9 G13 | Am9 Fmaj9 | Dm9 G13 | "
        "Fmaj9 Bbmaj7#11 | Dm9 G13 | Am9 Fmaj9 | Dm9 G13")
    for tid in ALL:
        clear(tid, start, 16)

    # Intro: bass duet with piano, ending on the clarinet pickup.
    for tid in ALL:
        clear(tid, 1, 2)
    write("trk_bs", 1, 2, """
D3:1.5 A2:0.5 G2:1.5 B2:0.5 |
D3:2 Db3:1 G2:0.5 r:0.5
""", 87)
    piano(1, 0, 1.8, 45)
    piano(1, 2, 1.6, 43)
    piano(2, 0, 1.8, 44)
    write("trk_lead", 1, 2, "r:4 r:3 r:0.5 C4:0.5", 68)

    # Opening head: clarinet enters clearly; horn stays out until the bridge.
    for i, (name, text) in enumerate(HEAD.items()):
        replace("trk_lead", name, text, [80, 81, 75, 83][i])
        clear("trk_other", find(name)["startBar"], 4)

    replace("trk_other", "Head B", """
r:4 |
r:2.5 A3:0.5 C4:1 |
r:3 r:1 |
r:0.5 C4:0.5 A3:0.5 G3:0.5 r:2
""", 59)

    # Head A3: short French horn answers.
    b = find("Head A3")["startBar"]
    replace("trk_other", "Head A3", """
r:4 | r:2.5 B3:0.5 D4:0.5 r:0.5 | r:4 | r:1.5 B3:0.5 G3:1.5 r:0.5
""", 60)

    # Both solos rewritten; opposing horn only answers in the gaps.
    for i in range(4):
        replace("trk_lead", "Clarinet Solo %d" % (i + 1), CLARINET_SOLO[i], [76, 82, 90, 82][i], .94)
        clear("trk_other", find("Clarinet Solo %d" % (i + 1))["startBar"], 4)
        replace("trk_other", "French Horn Solo %d" % (i + 1), HORN_SOLO[i], [88, 91, 99, 91][i], .95)
        clear("trk_lead", find("French Horn Solo %d" % (i + 1))["startBar"], 4)

    replace("trk_other", "Clarinet Solo 1", "r:4 r:0.5 A3:0.5 F3:0.5 r:2.5 | r:8", 57)
    replace("trk_other", "Clarinet Solo 2", "r:4 r:2.5 Bb3:0.5 A3:0.5 G3:0.5 | r:8", 58)
    replace("trk_other", "Clarinet Solo 4", "r:4 r:3 D4:0.5 r:0.5 | r:8", 56)
    replace("trk_lead", "French Horn Solo 3", "r:12 r:3 C4:0.5 G3:0.5", 65)

    # Thin the French horn solo opening to bass, piano and very light drums.
    hs = find("French Horn Solo 1")["startBar"]
    clear("trk_dr", hs, 2)

    # Breakdown: clarinet and bass duet, then piano and a single horn reply.
    bd = find("Breakdown")["startBar"]
    for tid in ALL:
        clear(tid, bd, 4)
    write("trk_lead", bd, 4, """
C4:1 C4:1 D4:1 E4:2 C4:1 r:2 |
D4:1 D4:1 E4:0.5 F4:1.5 r:2 |
Eb4:1 Bb3:0.5 r:0.5
""", 70, .95)
    write("trk_bs", bd, 4, """
C3:2 G2:2 |
A2:2 r:0.5 E2:0.5 A2:0.5 C3:0.5 |
D3:2 A2:1.5 D3:0.5 |
Db3:2 G2:1.5 Ab2:0.5
""", 83, .96)
    piano(bd + 2, 0, 3.6, 40)
    piano(bd + 3, 0, 1.8, 40)
    piano(bd + 3, 2, 1.6, 39)
    write("trk_other", bd, 4, "r:12 F3:1 Ab3:0.5 C4:0.5 r:2", 59)

    # Trading fours.
    write("trk_lead", start, 4, """
E4:1 E4:1 F4:1 G4:1 G4:1 F4:1 E4:1 r:1 |
r:0.5 Eb4:0.5 E4:0.5 G4:0.5 A4:1 G4:1 E4:1 C4:1 D4:1.5 r:0.5
""", 86)
    s.rhythm(start - 1, 4, "head", energy=.7)

    drum1 = [
        # Bar 1 quotes the clarinet's rhythmic pickup-and-hold.
        (0,36,57),(0,45,50),(1,45,47),(2,38,43),(2.5,45,55),
        (3.5,44,38),
        # Bar 2
        (0.5,38,48),(1,38,55),(1.5,38,35),(2,41,54),(2.5,41,38),(3,44,43),
        # Bar 3: low toms answer
        (.5,45,46),(1,45,50),(1.5,38,44),(2,41,57),(3,45,49),(3.5,38,39),
        # Bar 4
        (0,36,56),(0,38,53),(1,38,48),(1.5,45,43),(2,41,56),(2.5,41,48),
        (3,36,58),(3,45,55)
    ]
    cuts = [0, 6, 12, 18, len(drum1)]
    for k in range(4):
        drum(start + 4 + k, drum1[cuts[k]:cuts[k + 1]])

    # French-horn trade uses the horns' descending answer.
    write("trk_other", start + 8, 4, """
C4:1 C4:1 D4:1 E4:2 D4:1 B3:1 r:1 |
A3:1 C4:1 C4:0.5 D4:0.5 E4:1 D4:1 F4:1 D4:1 r:1
""", 96, .94)
    s.rhythm(start + 7, 4, "head", energy=.72)

    drum2 = [
        (0,36,57),(0,41,53),(1,41,49),(2,45,50),(3,45,57),(3.5,44,36),
        (0,38,52),(1,38,55),(1.5,38,36),(2,41,55),(2.5,36,49),
        (3,45,48),(3.5,45,42),
        (0,36,55),(0,45,50),(.5,38,38),(1,38,52),(1.5,38,42),(2,38,56),
        (2.5,45,48),(3,41,57),(3.5,41,51),
        (0,36,59),(0,45,54),(.5,45,48),(1,45,57),(1.5,41,52),
        (2,36,60),(2,41,61),(2.5,38,54),(3,36,62),(3,41,64)
    ]
    cuts = [0, 6, 14, 22, len(drum2)]
    for k in range(4):
        drum(start + 12 + k, drum2[cuts[k]:cuts[k + 1]])
    last_trade = start + 15
    piano(last_trade, 3.5, .4, 54)
    s.add_note("trk_bs", (last_trade - 1) * 4 + 3.5, .38, nn("Ab2") + s.T, 88)

    # Final chorus with a new, mostly long-breathed French horn countermelody.
    oa1 = find("Out A1")["startBar"]
    set_chords(oa1 + 1, "Dm9 E7alt")
    clear("trk_keys", oa1 + 1, 1)
    piano(oa1 + 1, 0, 1.3, 55)
    piano(oa1 + 1, 1.5, .4, 51)
    piano(oa1 + 1, 2, 1.6, 54)
    clear("trk_bs", oa1 + 1, 1)
    write("trk_bs", oa1 + 1, 1, "D3:1 A2:1 E2:1.5 Ab2:0.5", 91)

    for i, name in enumerate(["Out A1", "Out A2", "Out B", "Out A3"]):
        replace("trk_lead", name, OUT[name], [84, 86, 77, 90][i], .94)
        replace("trk_other", name, COUNTER[name], [64, 65, 59, 68][i], .95)

    # Final bridge: remove drums; piano sustains, bass stays in two.
    ob = find("Out B")["startBar"]
    clear("trk_dr", ob, 4)
    clear("trk_keys", ob, 4)
    for k in range(4):
        piano(ob + k, 0, 1.85, 43)
        if k in (1, 3):
            piano(ob + k, 2, 1.8, 41)
    drum(ob + 3, [(3,45,49),(3.5,41,55)])

    # Climax tag: one changed chord lets the Eb theme note cross the barline.
    tag = find("Flat-VI Tag")["startBar"]
    set_chords(tag + 1, "Ebmaj9 C13")
    replace("trk_lead", "Flat-VI Tag", """
C4:1 C4:1 Db4:1 Eb4:1 Eb4:1 Db4:1 C4:1 Bb3:0.5 r:0.5 |
C4:1 C4:1 Ab3:2 Bb3:1 D4:1 E4:0.5 G4:1 r:0.5
""", 93, .94)
    replace("trk_other", "Flat-VI Tag", """
Ab3:2 Eb3:1.5 G3:0.5 G3:2 E3:1 G3:0.5 Bb3:0.5 |
Ab3:2 F3:2 D4:1 Bb3:1 G3:1 E3:1
""", 72, .95)
    clear("trk_keys", tag + 1, 1)
    clear("trk_bs", tag + 1, 1)
    piano(tag + 1, 0, 1.5, 57)
    piano(tag + 1, 2, 1.6, 55)
    write("trk_bs", tag + 1, 1, "Eb3:1 Bb2:1 C3:1 Bb2:0.5 Db3:0.5", 92)

    # Coda: clarinet, bass and piano; drums leave after the first coda bar.
    cd = find("Coda")["startBar"]
    for tid in ["trk_lead", "trk_other"]:
        clear(tid, cd, 4)
    clear("trk_dr", cd + 1, 2)
    write("trk_lead", cd, 4, """
E4:1 E4:0.5 D4:0.5 F4:1.5 r:0.5 |
D4:1 F4:0.5 E4:0.5 D4:1 r:1 |
C4:1 Ab3:1 Bb3:1 r:0.5 D4:0.5 |
C4:0.5 E4:0.5 D4:0.5 C4:2.5
""", 72, .96)
    write("trk_other", cd, 4, "r:8 r:2 F3:1 D4:0.5 r:0.5 | G3:3.5 r:0.5", 55, .96)

    # Written bass approaches into selected section changes.
    # Last beat approaches the following section's first bass note.
    fills = [
        ("Head A1", [(3.5, .5, -1)]),
        ("Head B", [(3, .5, 7), (3.5, .5, 1)]),
        ("Head A3", [(3, 1, 1)]),
        ("Clarinet Solo 4", [(3, .5, -1), (3.5, .5, 1)]),
        ("French Horn Solo 4", [(3, .5, 7), (3.5, .5, 1)]),
        ("Out A2", [(3.5, .5, 1)]),
        ("Out B", [(3, .5, -1), (3.5, .5, 1)]),
    ]
    for name, pattern in fills:
        x = find(name)
        last = x["startBar"] + x["bars"] - 1
        nxt = last + 1
        target_notes = sorted(
            [n for n in s.tm["trk_bs"]["_notes"]
             if (nxt - 1) * BAR - 12 <= n["tick"] < nxt * BAR - 12],
            key=lambda n: n["tick"])
        if not target_notes:
            continue
        target = target_notes[0]["pitch"]
        cut = (last - 1) * BAR + s.tick(pattern[0][0])
        end = last * BAR
        kept = []
        for n in s.tm["trk_bs"]["_notes"]:
            if cut - 8 <= n["tick"] < end - 8:
                continue
            if n["tick"] < cut and n["tick"] + n["duration"] > cut:
                n["duration"] = max(20, cut - n["tick"] - 8)
            kept.append(n)
        s.tm["trk_bs"]["_notes"] = kept
        for j, (o, d, interval) in enumerate(pattern):
            p = target + interval
            while p > 53: p -= 12
            while p < 36: p += 12
            s.add_note("trk_bs", (last - 1) * 4 + o, d * .9, p, 84 + j * 5)

    # Lengthen walking bass slightly for warmth without causing overlaps.
    bass = sorted(s.tm["trk_bs"]["_notes"], key=lambda n: n["tick"])
    for i, n in enumerate(bass[:-1]):
        gap = bass[i + 1]["tick"] - n["tick"]
        if .7 * PPQ <= gap <= 1.05 * PPQ and n["duration"] >= .7 * PPQ:
            n["duration"] = max(n["duration"], gap - 24)

    # Phrase-shaped dynamics, with accents on off-beat syncopations.
    for n in s.tm["trk_lead"]["_notes"]:
        pos = (n["tick"] - 4) / PPQ
        bar = int((n["tick"] + 20) // BAR)
        in_beat = pos - round(pos)
        beat = pos % 4
        if n["duration"] >= 1.4 * PPQ:
            n["velocity"] += 3
        elif abs(in_beat) > .3:
            n["velocity"] += 2 if round(beat) % 2 == 0 else -2
        n["velocity"] = max(45, min(108, int(round(n["velocity"]))))

    # Maintain a clear clarinet while restoring some bass.
    s.tm["trk_bs"]["mix"]["volume"] = 73
    s.form = ("intro-head AABA-clarinet solo-French horn solo-breakdown-"
              "trading fours (clarinet/drums/French horn/drums)-out head-flat-VI tag-coda")
    s.iteration = 2
    s.export(out, "celadon_jubilee.mid")
    return s

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    build(sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "day2"))
