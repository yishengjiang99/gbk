#!/usr/bin/env python3
"""
Celadon Jubilee - Day 1 drafts (Juniper Blue, 2027-01-01).
Source classic: "Ode to Joy", finale of Symphony No. 9 in D minor, Op. 125
(Ludwig van Beethoven, 1822-1824), public domain.
All written material below is in C; each draft transposes it as a whole.
- d1: D major hard bop, 158 BPM - clarinet, French horn, piano, upright bass, jazz kit
- d2: A major bossa nova, 124 BPM - French horn, nylon guitar, Rhodes, upright bass, kit
- d3: Eb major / Lydian modal jazz, 108 BPM - jazz guitar, organ, Rhodes, upright bass, kit
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jb_lib
from jb_lib import Song, nn, parse_chord, PPQ, GUIDE, VOICINGS, FIFTH

SOURCE = "Ode to Joy - Ludwig van Beethoven, Symphony No. 9, Op. 125, finale (1822-1824), public domain"

def ch(s):
    out = []
    for bar in s.split("|"):
        xs = bar.split()
        if len(xs) == 1:
            out.append(xs[0])
        elif len(xs) == 2:
            out.append([(0, xs[0]), (2, xs[1])])
        elif len(xs) == 3:
            out.append([(0, xs[0]), (1, xs[1]), (2, xs[2])])
        elif len(xs) == 4:
            out.append([(i, x) for i, x in enumerate(xs)])
        else:
            raise ValueError(bar)
    return out

def L(s):
    bars = [b.strip() for b in s.strip().strip("|").split("|")]
    for i, b in enumerate(bars):
        total = 0.0
        for tok in b.split():
            ds = tok.split(":")[1]
            if "/" in ds:
                a, c = ds.split("/")
                total += float(a) / float(c)
            else:
                total += float(ds)
        if abs(total - 4) > 1e-6:
            raise ValueError("bar %d lasts %.2f: %s" % (i + 1, total, b))
    return bars

# ---------------- Beethoven theme and written variations ----------------
A1 = L("""
E4:1 E4:1 F4:1 G4:1 |
G4:1 F4:1 E4:1 D4:1 |
C4:1 C4:1 D4:1 E4:1 |
E4:3/2 D4:1/2 D4:2
""")
A2 = L("""
E4:1 E4:1 F4:1 G4:1 |
G4:1 F4:1 E4:1 D4:1/2 C4:1/2 |
C4:1 C4:1 D4:1 E4:1 |
D4:3/2 C4:1/2 C4:3/2 r:1/2
""")
B = L("""
D4:1 D4:1 E4:1 C4:1 |
D4:1 E4:1/2 F4:1/2 E4:1 C4:1 |
D4:1 E4:1/2 F4:1/2 E4:1 D4:1 |
C4:1 D4:1 G3:3/2 r:1/2
""")
A3 = L("""
r:1/2 E4:1 E4:1/2 E4:1/2 F4:1/2 G4:1 |
G4:1 F4:1 E4:1 D4:1 |
C4:1 C4:1 D4:1 E4:1 |
D4:3/2 C4:1/2 C4:1 r:1
""")

OA1 = L("""
E4:1 E4:1 F4:1 G4:1 |
G4:1 F4:1 E4:1 D4:1/2 F4:1/2 |
C4:1 C4:1 D4:1 E4:1 |
E4:3/2 D4:1/2 D4:1 B3:1
""")
OA2 = L("""
A3:1 A3:1 Bb3:1 C4:1 |
C4:1 Bb3:1 A3:1 G3:1 |
C4:1 C4:1 D4:1 E4:1 |
D4:1 D4:1 C4:1 Bb3:1/2 A3:1/2
""")
OB = L("""
D4:1 D4:1 E4:1 C4:1 |
D4:1 E4:1/2 F4:1/2 E4:1 C4:1 |
D4:1/2 E4:1/2 D4:1/2 E4:1/2 F4:1/2 E4:1/2 D4:1 |
C4:1 D4:1 G3:1 B3:1/2 D4:1/2
""")
OA3 = L("""
E4:1 E4:1 F4:1 G4:1 |
G4:1 F4:1 E4:1 D4:1/2 E4:1/2 |
C4:1 C4:1 D4:1 E4:1 |
D4:3/2 C4:1/2 C4:2
""")

SEQ = L("""
A4:1 A4:1 Bb4:1 A4:1 |
G4:1 F4:1 E4:1 D4:1 |
C4:1 D4:1 E4:1 G4:1 |
F4:3/2 E4:1/2 D4:2
""")

# d2: floating bossa syncopations
BO1 = [A1[0], A1[1],
       "C4:1/2 r:1/2 C4:1 D4:1/2 E4:1/2 E4:1",
       "E4:3/2 D4:1/2 D4:3/2 r:1/2"]
BO2 = L("""
E4:3/2 E4:1/2 F4:3/2 G4:1/2 |
G4:3/2 F4:1/2 E4:3/2 D4:1/2 |
C4:3/2 C4:1/2 D4:3/2 E4:1/2 |
D4:3/2 C4:1/2 C4:2
""")
BO3 = L("""
E4:1 E4:3/2 F4:1/2 G4:1 |
r:1/2 G4:1/2 F4:1 E4:1 D4:1 |
C4:3/2 C4:1/2 D4:1 E4:1/2 D4:1/2 |
D4:3/2 B3:1/2 C4:2
""")
BOOUT = L("""
E4:1 E4:1 F4:1 G4:1 |
G4:1 F4:1 E4:3/2 D4:1/2 |
C4:1 C4:1/2 r:1/2 D4:3/2 E4:1/2 |
E4:1 D4:1/2 C4:1/2 D4:1 C4:1
""")

# d3: spacious modal phrasing
MO2 = L("""
E4:1 E4:1 F4:1 G4:1 |
G4:1 F4:1 E4:1 r:1/2 D4:1/2 |
C4:1 C4:1 D4:1 E4:1 |
D4:1 B3:1 D4:1/2 C4:1/2 C4:1
""")
MO3 = L("""
E4:1 E4:1 F4:1 G4:1/2 E4:1/2 |
G4:1 F#4:1/2 F4:1/2 E4:3/2 D4:1/2 |
C4:1 C4:1 D4:1 E4:1 |
D4:3/2 C4:1/2 C4:2
""")
MOOUT = L("""
E4:1 E4:1 F4:1 G4:1 |
G4:1 F4:1 E4:1/2 F4:1/2 D4:1 |
C4:1 C4:1 D4:1 E4:1 |
D4:3/2 C4:1/2 C4:2
""")

# ---------------- harmony ----------------
HA1 = ch("Cmaj9 Dm9 | Dm9 G13 | Cmaj9 Am9 | Am9 G13")
HA2 = ch("Fmaj9 Bbmaj7#11 | Gm9 C13 | Fmaj9 D13 | Dm9 G13 C6/9")
HB  = ch("Dm9 Am9 | Bbmaj7#11 Fmaj9 | Dm9 G13 | Am9 Db9#11")
HA3 = ch("Am9 Bbmaj7#11 | G13 Em9 | Fmaj9 Cmaj9 | Dm9 G13 Cmaj9")

OA1H = ch("Am9 Dm9 | Bm7b5 E7alt | Am9 Fmaj9 | Fmaj9 G13")
OA2H = ch("Dm9 Gm9 | Fmaj9 C13 | Abmaj9 G13 | Fm9 Bb13 Am9")
# fix OA2 bar 3 below; Abmaj9 contains no G? Ab maj9 = Ab C Eb G Bb, G is maj7.
# Melody bar 3 of OA2: C4 C4 D4/E4 G4. G13 second half: E=13, G=root. First half C ok.
OBH = ch("Bbmaj7#11 Am9 | Dm9 Fmaj9 | Gm9 Fmaj9 | Fm9 Db9#11")
OA3H = ch("Fmaj9 Bbmaj7#11 | Dm9 G13 | Am9 Fmaj9 | Fm9 Bb13 C6/9")
# OA3 bar 1: rest, E E F E G -> Fmaj9 and Bbmaj7#11 both contain E F G. Good.

BOSSA_A1 = ch("Cmaj9 Am9 | Fmaj9 Dm9 | Cmaj9 Am9 | Dm9 G13")
BOSSA_A2 = ch("Am9 Dm9 | G13 Cmaj9 | Fmaj7#11 D13 | Fm9 Bb13 C6/9")
BOSSA_B = ch("Bbmaj7#11 Am9 | Gm9 Fmaj9 | Dm9 Bbmaj7#11 | Am9 G7alt")
BOSSA_A3 = ch("Fmaj9 Dm9 | Dm9 G13 | Am9 Fmaj9 | Dm9 Db9#11 C6/9")
# Bossa 3 bar 4: D D... D4:3/2 B3:1/2 C4:2. B3 ends the first? 
# BO3 bar 4: D4:3/2 B3:1/2 | C4:2. Dm9 then Db9#11 is ok for B3? not great.
BOSSA_A3[3] = ch("Dm9 G13 C6/9")[0]

MOD_A1 = ch("Cmaj9 | Bbmaj7#11 Am9 | Fmaj7#11 | Dm9 G13")
# bar2 MOD_A1: G F | E D. Bbmaj7#11 has G, F. Am9 has E, D. Good.
MOD_A2 = ch("Bbmaj7#11 | Dm9 Cmaj9 | Abmaj9 | Fm9 Bb13 C6/9")
# MO2 bar3: C4 C4 D4 E4. Abmaj9 = Ab C Eb G Bb -> D and E clash.
MOD_A2[2] = ch("Fmaj7#11")[0]
# MO2 bar4: D4 B3 D4 C4 C4. B3 over Fm9 clashes.
MOD_A2[3] = ch("Dm9 G13 C6/9")[0]
# Still: D4 (beat0), B3 (beat1), D4 C4 (beat2), C4(beat3). Dm9, G13, C6/9 fits.
MOD_B = ch("Dm9 | Dm11 Gm9 | Fmaj9 | Am9 Db9#11")
MOD_A3 = ch("Cmaj9 Fmaj9 | Dm9 Cmaj9 | Am9 Fmaj9 | Dm9 G13 C6/9")
MOD_OUT = ch("Bbmaj7#11 | Gm9 C13 | Fmaj7#11 | Fm9 Bb13 C6/9")
MOD_SOLO = ch("Cmaj9 | Cmaj9 | Bbmaj7#11 | Bbmaj7#11 | Am9 | Am9 | Dm9 | Db9#11 | "
              "Fmaj7#11 | Fmaj7#11 | Ebmaj9 | Ebmaj9 | Dm9 | Abmaj9 | Dm9 G13 | Db9#11 G7alt")

# Add dm11: same intervals
# ---------------- solos ----------------
SOLO_D1 = L("""
E4:1 E4:1 F4:1 G4:1 |
G4:1 F4:1 E4:1 D4:1/2 B3:1/2 |
C4:1 C4:1 D4:1 E4:1 |
E4:3/2 D4:1/2 D4:1 B3:1 |
E4:1 E4:1 F4:1 G4:1/2 A4:1/2 |
G4:1 F4:1 E4:1 D4:1/2 C4:1/2 |
A3:1/2 C4:1/2 E4:1/2 F4:1/2 F#4:1 E4:1/2 C4:1/2 |
D4:1/2 F4:1/2 D4:1/2 B3:1/2 C4:3/2 r:1/2 |
D4:1 D4:1 E4:1 C4:1 |
D4:1 E4:1/2 F4:1/2 E4:1 C4:1 |
D4:1 F4:1/2 E4:1/2 D4:1/2 F4:1/2 G4:1/2 A4:1/2 |
G4:1 E4:1/2 C4:1/2 Db4:1/2 F4:1/2 G4:1 |
E4:1 E4:1 F4:1 G4:1 |
G4:1 F4:1 E4:1 B3:1 |
C4:1 C4:1 D4:1 E4:1 |
D4:3/2 C4:1/2 C4:2
""")

SOLO_D1_HORN = L("""
r:1 C4:1 D4:1/2 C4:1/2 A3:1 |
D4:1/2 F4:1/2 E4:1 D4:1/2 B3:1/2 G3:1 |
E4:1 G4:1/2 E4:1/2 C4:1 A3:1 |
C4:1/2 D4:1/2 E4:1 D4:2 |
r:1/2 A3:1/2 C4:1/2 E4:1/2 F4:1 D4:1 |
Bb3:1 D4:1/2 F4:1/2 E4:1 C4:1 |
F4:1/2 E4:1/2 C4:1 D4:1/2 F#4:1/2 E4:1 |
D4:1 B3:1 C4:3/2 r:1/2 |
A3:2 r:1/2 A3:1/2 C4:1 |
D4:1/2 F4:1/2 E4:1/2 D4:1/2 C4:1 A3:1 |
D4:1/2 E4:1/2 F4:1 G4:1/2 F4:1/2 D4:1 |
C4:1 E4:1 G3:1/2 Ab3:1/2 G3:1 |
A3:1 C4:1/2 E4:1/2 F4:1 D4:1 |
G3:1/2 B3:1/2 D4:1 E4:3/2 G3:1/2 |
A3:1/2 C4:1/2 E4:1/2 F4:1/2 G4:1 E4:1 |
D4:1/2 F4:1/2 D4:1/2 B3:1/2 C4:2
""")

SOLO_D2 = L("""
E4:1 E4:1 F4:1 G4:1 |
G4:1 F4:1 E4:1 D4:1 |
r:1/2 G3:1/2 C4:1 E4:1/2 C4:1/2 A3:1 |
A3:1/2 C4:1/2 D4:1 B3:1 D4:1 |
E4:1 E4:1 F4:1 G4:1/2 F4:1/2 |
G4:1/2 F4:1/2 D4:1 E4:1 D4:1/2 C4:1/2 |
C4:1 A3:1/2 C4:1/2 D4:1/2 F#4:1/2 E4:1 |
F4:1/2 D4:1/2 D4:1 C4:2 |
D4:1 D4:1 E4:1 C4:1 |
D4:3/2 Bb3:1/2 C4:1 A3:1 |
D4:1 F4:1/2 A4:1/2 F4:1 D4:1 |
E4:1 C4:1 B3:1/2 G3:1/2 Bb3:1 |
E4:1 E4:1 F4:1 G4:1/2 F4:1/2 |
G4:1 F4:1 E4:1 D4:1 |
C4:1/2 E4:1/2 G4:1 F4:1/2 E4:1/2 C4:1 |
D4:1 G3:1/2 B3:1/2 C4:2
""")
SOLO_D2_RHODES = L("""
r:1/2 D4:1/2 F4:1 E4:1/2 D4:1/2 C4:1 |
Bb3:1 D4:1/2 F4:1/2 A4:1 F4:1 |
F4:1/2 E4:1/2 D4:1 F4:1 D4:1/2 Bb3:1/2 |
C4:1 E4:1 Eb4:1/2 D4:1/2 G3:1 |
A3:1/2 C4:1/2 E4:1 F4:1/2 E4:1/2 D4:1 |
D4:3/2 F4:1/2 E4:1/2 D4:1/2 B3:1 |
C4:1 E4:1/2 G4:1/2 F4:3/2 E4:1/2 |
D4:1 B3:1 C4:2
""")

SOLO_D3 = L("""
E4:1 E4:1 F4:1 G4:1 |
r:1/2 B3:1/2 D4:1/2 E4:1/2 G4:1 E4:1 |
D4:1 D4:1 E4:1 F4:1 |
F4:1 E4:1 D4:1 Bb3:1 |
C4:1 C4:1 D4:1 E4:1 |
C4:1/2 E4:1/2 G4:1 E4:1 C4:1 |
D4:1 D4:1/2 E4:1/2 F4:1 A4:1 |
G4:1/2 F4:1/2 Eb4:1 Db4:1 r:1 |
E4:1 E4:1 F4:1 G4:1 |
G4:1 F4:1 E4:1 C4:1 |
G4:1 F4:1/2 Eb4:1/2 D4:1 Bb3:1 |
Eb4:1/2 F4:1/2 G4:1/2 Bb4:1/2 G4:1 F4:1 |
D4:1 D4:1 E4:1 F4:1 |
C4:1 C4:1 D4:1 Eb4:1 |
D4:1 F4:1/2 D4:1/2 G4:1 F4:1/2 E4:1/2 |
G4:1 F4:1 Eb4:1 Db4:1
""")
SOLO_D3_ORGAN = L("""
C4:3/2 E4:1/2 G4:1 E4:1 |
D4:1 F4:1 A4:1/2 F4:1/2 D4:1 |
D4:3/2 F4:1/2 E4:1 C4:1 |
D4:1 B3:1/2 D4:1/2 C4:2 |
r:1 A3:1 C4:1/2 E4:1/2 G4:1 |
F4:1/2 E4:1/2 D4:1 C4:1 A3:1 |
C4:1/2 D4:1/2 E4:1 F4:1 E4:1 |
D4:1 B3:1 C4:2
""")
# Organ solo uses harmonic rhythm matching MOD_A3? I'll assign dedicated chords below.
ORG3H = ch("Cmaj9 | Dm9 | Dm9 Am9 | Dm9 G13 C6/9 | Am9 | Dm9 Am9 | Cmaj9 Fmaj9 | Dm9 G13 C6/9")


# ---------------- arrangement engine ----------------
jb_lib.VOICINGS["6/9"] = [[4, 9, 14, 19], [9, 14, 16, 19], [0, 4, 9, 14], [7, 9, 14, 16]]

class Arrange(Song):
    def voicing(self, chrd, prev=None, lo=50, hi=67):
        v = super().voicing(chrd, prev, lo, hi)
        if min(v) < lo or max(v) > hi:
            # Use a compact three-note voicing when a four-note shape cannot fit.
            pcs = [(chrd["root"] + iv) % 12 for iv in
                   (GUIDE[chrd["q"]][0], GUIDE[chrd["q"]][1], 2 if chrd["q"] != "7alt" else 3)]
            candidates=[]
            for center in range(lo,hi+1):
                notes=[]
                for pc in pcs:
                    opts=[q for q in range(lo,hi+1) if q%12==pc]
                    if opts: notes.append(min(opts,key=lambda q:abs(q-center)))
                if len(set(notes))==3:
                    notes.sort()
                    target=prev if prev else [57,60,64]
                    cost=sum(abs(a-b) for a,b in zip(notes,sorted(target)[:3]))
                    candidates.append((cost,notes))
            if candidates:
                v=min(candidates)[1]
        return v

    def hit(self, tid, beat, dur, chrd, vel, lo, hi, swing=True, roll=4):
        v = self.voicing(chrd, self._prev_voicing.get(tid), lo, hi)
        self._prev_voicing[tid] = v
        start = self.swung(beat) if swing else beat
        end = self.swung(beat + dur) if swing else beat + dur
        for i, p in enumerate(sorted(v)):
            off = i * roll / PPQ
            self.add_note(tid, start + off, max(.12, end - start - off), p,
                          vel + self.R.uniform(-4, 4) - i, swing=False)

    def play(self, tid, bar, lines, vel=82, shift=None, legato=.9):
        if isinstance(lines, str):
            lines = L(lines)
        return self.mel_bars(tid, bar, lines, vel=vel, shift=shift, legato=legato)

    def sec(self, name, chords, energy=.6):
        return self.add_section(name, chords, energy)

    def rhythm(self, bar, n, mode="head", comp=None, energy=.6):
        comp = "trk_keys" if comp is None else comp
        style = self.genre
        for k in range(n):
            b = bar + k
            st = b * 4
            segs = self.bars[b]
            changes = [o for o, _ in segs]
            if mode != "bass":
                if mode in ("sparse", "pedal"):
                    pattern = [(0, 1.85), (2, 1.85)]
                elif style == "bop":
                    pattern = [
                        [(0,.75),(1.5,.8),(2.5,1.1)],
                        [(0,.65),(1,.6),(2.5,1.2)],
                        [(0,1.1),(2,.65),(3.5,.4)],
                        [(.5,.7),(2,.8),(3,.7)],
                    ][k % 4]
                elif style == "bossa":
                    pattern = ([(0,1.25),(1.5,1),(3,.8)] if k % 2 == 0
                               else [(0,.75),(1,1.25),(2.5,1.25)])
                else:
                    pattern = ([(0,1.8),(2.5,1.3)] if k % 2 == 0
                               else [(0,1.4),(1.5,.4),(2,1.8)])
                pattern = sorted(set(pattern))
                for o in changes:
                    if not any(abs(t-o) < .01 for t,_ in pattern):
                        pattern.append((o,.8))
                pattern.sort()
                for j,(o,d) in enumerate(pattern):
                    limit = 4
                    if j+1 < len(pattern):
                        limit = min(limit, pattern[j+1][0])
                    d = min(d, limit-o-.04)
                    if d > .1:
                        self.hit(comp, st+o, d, self.chord_at(b,o),
                                 48 + energy*12 + (4 if o in (1.5,2.5) else 0)
                                 - (5 if mode=="sparse" else 0),52,68)

            if mode == "pedal":
                # Hold one tonic pedal through the section.
                p = self.root_pitch(self.chord_at(bar,0),40)
                self.add_note("trk_bs",st,1.85,p,88+energy*5)
                self.add_note("trk_bs",st+2,1.8,p,82+energy*5)
            elif style == "bop" and mode != "sparse":
                self.bass("trk_bs",b,1,"walk",vel=86+energy*8)
            elif style == "bossa":
                self.bass("trk_bs",b,1,"bossa",vel=87+energy*7)
            elif style == "modal" and mode != "sparse":
                for i,(o,chrd) in enumerate(segs):
                    end = segs[i+1][0] if i+1 < len(segs) else 4
                    r = self.root_pitch(chrd,38)
                    fifth = r + FIFTH.get(chrd["q"],7)
                    if fifth > 51: fifth -= 12
                    nxt = self.chord_at(b,end) if end < 4 else self.chord_at(min(b+1,len(self.bars)-1),0)
                    target = self.root_pitch(nxt,38)
                    length = end-o
                    approach = target + (1 if k%2 else -1)
                    if length >= 3:
                        pat=[(0,1.3,r),(1.5,.4,fifth),(2,1.2,r),(3.5,.4,approach)]
                    elif length >= 2:
                        pat=[(0,1.15,r),(1.5,.4,fifth if i==0 else approach)]
                    else:
                        pat=[(0,length-.08,r)]
                    for off,dur,p in pat:
                        self.add_note("trk_bs",st+o+off,dur,p,84+energy*9+(5 if o+off==0 else 0))
            else:
                self.bass("trk_bs",b,1,"two",vel=86+energy*6)

            e = energy - (.15 if mode in ("sparse","pedal") else 0)
            def dr(o,p,v,d=.2):
                self.add_note("trk_dr",st+o,d,p,v+self.R.uniform(-3,3))
            if style == "bop":
                if mode in ("sparse","pedal"):
                    for o in (0,1,2,3): dr(o,38,25+e*12,.65)
                    for o in (1,3): dr(o,44,30+e*10)
                    dr(0,36,34)
                else:
                    for o,a in [(0,0),(1,5),(1.5,-10),(2,0),(3,5),(3.5,-10)]:
                        dr(o,51,32+e*15+a)
                    for o in (1,3): dr(o,44,34+e*10)
                    for o in (0,2): dr(o,36,31+e*8)
                    for o in [[1.5],[2.5],[.5,3.5],[3]][k%4]:
                        if k%2==0 or energy>.7: dr(o,38,30+e*15)
                    if k%4==3: dr(3,36,48)
            elif style == "bossa":
                for o,v in [(0,54),(1.5,36),(2,49),(3.5,35)]: dr(o,36,v+e*8)
                for o in ([0,1.5,3] if k%2==0 else [1,2.5]): dr(o,37,39+e*12)
                for o in (0,1,2,3):
                    dr(o,51 if mode not in ("sparse","pedal") else 44,25+e*12)
                if mode!="sparse":
                    for o in (.5,2.5): dr(o,44,23+e*8)
            else:
                dr(0,36,52+e*8)
                dr(2.5,36,43+e*8)
                if k%2: dr(1.5,36,36+e*6)
                dr(1,37,43+e*10)
                dr(3,37,46+e*10)
                for o in (0,1,2,3): dr(o,51 if mode!="sparse" else 44,27+e*13)
                if mode!="sparse" and k%2: dr(3.5,51,25+e*8)
            if k==n-1 and mode not in ("sparse","pedal"):
                dr(3,45,43+e*10)
                dr(3.5,41,48+e*10)

    def ending(self,bar,melody,vel=76):
        self.play("trk_lead",bar,melody,vel=vel,legato=.96)
        self.comp("trk_keys",bar,1,"pad",vel=49,lo=52,hi=67)
        root=self.root_pitch(self.chord_at(bar,0),40)
        self.add_note("trk_bs",bar*4,3.6,root,84,swing=False)
        self.add_note("trk_dr",bar*4,.4,36,43,swing=False)

    def export(self,out_dir,mid_name):
        bs=self.tm["trk_bs"]["_notes"]
        for n in bs:
            while n["pitch"] < 36: n["pitch"] += 12
            while n["pitch"] > 53: n["pitch"] -= 12
        for t in self.tracks:
            if t["channel"]==9: continue
            ns=sorted(t["_notes"],key=lambda n:(n["tick"],n["pitch"]))
            mono=t["id"] in ("trk_lead","trk_bs") or (
                t["id"]=="trk_other" and self.genre=="bop")
            for i,n in enumerate(ns):
                for m in ns[i+1:]:
                    if m["tick"] >= n["tick"]+n["duration"]: break
                    if mono or m["pitch"]==n["pitch"]:
                        gap=m["tick"]-n["tick"]
                        if gap>0: n["duration"]=max(20,gap-min(12,gap//4))
                        break
        super().export(out_dir,mid_name)
        path=os.path.join(out_dir,"project.json")
        with open(path) as f: p=json.load(f)
        p["meta"]["descriptors"]["description"]=(
            "A jazz reimagining of Ode to Joy from the finale of Symphony No. 9, Op. 125, "
            "by Ludwig van Beethoven (1822-1824). Public domain.")
        with open(path,"w") as f: json.dump(p,f,indent=1)

INSTR = {
 "bop":dict(key="D major",T=2,bpm=158,swing=.62,style="D major hard-bop swing",
   tracks=[("Clarinet",71,108,60),("French Horn",60,88,43),("Acoustic Piano",0,112,82),
           ("Upright Bass",32,82,64),("Jazz Kit",32,68,64)]),
 "bossa":dict(key="A major",T=-3,bpm=124,swing=.5,style="A major bossa nova",
   tracks=[("French Horn",60,112,60),("Nylon Guitar",24,105,86),("Rhodes",4,116,42),
           ("Upright Bass",32,82,64),("Bossa Kit",0,70,64)]),
 "modal":dict(key="C major",T=0,bpm=108,swing=.5,style="C major / C Lydian modal jazz, straight eighths",
   tracks=[("Jazz Guitar",26,118,59),("Drawbar Organ",16,90,84),("Rhodes",4,113,43),
           ("Upright Bass",32,82,64),("Drum Kit",0,68,64)]),
}
IDS=["trk_lead","trk_other","trk_keys","trk_bs","trk_dr"]

def new_song(genre,tag,form,revision=1):
    c=INSTR[genre]
    name="Celadon Jubilee" if not tag.startswith("d") else "Celadon Jubilee (Draft %s)"%tag[1:]
    pid="juniper_20270101_celadon_jubilee"+("_"+tag if tag.startswith("d") else "")
    s=Arrange(pid,name,c["key"],c["bpm"],swing=c["swing"],seed=20270101+len(genre),
              style=c["style"],form=form,source=SOURCE,T=c["T"],iteration=revision)
    s.genre=genre
    colors=["#4fc3f7","#ffb74d","#81c784","#e57373","#ba68c8"]
    for i,((nm,program,vol,pan),tid) in enumerate(zip(c["tracks"],IDS)):
        s.add_track(tid,nm,9 if tid=="trk_dr" else i,program,colors[i],volume=vol,pan=pan,
                    role="lead" if i==0 else None,lay=4 if i==0 else 0,jit=3)
    return s

COUNTER1=L("""
C4:1/2 r:1/2 A3:1 D4:1 F4:1 |
D4:1 F4:1/2 D4:1/2 B3:1 G#3:1 |
A3:1 E4:1/2 C4:1/2 A3:1 C4:1 |
A3:1 C4:1 B3:1 D4:1 |
F3:1 A3:1 Bb3:1 D4:1 |
A3:1 F3:1 G3:1 E3:1 |
Eb4:1/2 C4:1/2 Ab3:1 B3:1 D4:1 |
C4:1 Ab3:1 E4:1 C4:1 |
F3:1 Bb3:1/2 D4:1/2 C4:1 A3:1 |
A3:1 F3:1/2 A3:1/2 C4:1 A3:1 |
Bb3:1 D4:1 C4:1/2 A3:1/2 F3:1 |
Ab3:1 C4:1/2 Ab3:1/2 F3:1 Db3:1 |
A3:1 C4:1 D4:1 F4:1 |
D4:1 A3:1 B3:1 D4:1 |
A3:1 E4:1 C4:1 A3:1 |
C4:1 D4:1 E4:1 G3:1
""")

def build_d1(out):
    s=new_song("bop","d1","intro-head AABA-clarinet solo-French horn solo-breakdown-out head-coda")
    a=s.sec("Intro",ch("Dm9 G13 | Dm9 Db9#11"),.45)
    s.play("trk_bs",a,"""
D2:1 A2:1 G2:1 B2:1 |
D3:1/2 C3:1/2 A2:1 Db3:1 G2:1
""",vel=91)
    s.play("trk_other",a,"""
r:4 |
D4:1/2 E4:1/2 F4:1 G3:1 r:1
""",vel=70)
    s.comp("trk_keys",a,2,"swing",vel=51,lo=52,hi=68)
    s.drums("trk_dr",a,2,"swing",.35,crash=False,fill=False)

    heads=[("A1",A1,HA1),("A2",A2,HA2),("B",B,HB),("A3",A3,HA3)]
    for i,(n,m,c) in enumerate(heads):
        b=s.sec("Head "+n,c)
        s.play("trk_lead",b,m,vel=82+i)
        s.rhythm(b,4,"sparse" if n=="B" else "head",energy=.55)
        if n=="B":
            s.play("trk_other",b,"""
r:4 | r:2 A3:1 C4:1 | r:4 | r:2 G3:1 F3:1
""",vel=65)
        if n=="A3":
            s.play("trk_other",b,"""
A3:2 r:2 | D4:2 B3:1 r:1 | C4:2 r:2 | A3:1 B3:1 G3:2
""",vel=67)

    for i,c in enumerate([HA1,HA2,HB,HA3]):
        b=s.sec("Clarinet Solo %d"%(i+1),c,.75)
        s.play("trk_lead",b,SOLO_D1[i*4:i*4+4],vel=80+i*3)
        s.rhythm(b,4,"sparse" if i==2 else "head",energy=.72)
        if i in (1,3):
            s.play("trk_other",b+3,"""
r:2 E4:1/2 D4:1/2 E4:1
""",vel=60)

    for i,c in enumerate([HA1,HA2,HB,HA3]):
        b=s.sec("French Horn Solo %d"%(i+1),c,.65)
        s.play("trk_other",b,SOLO_D1_HORN[i*4:i*4+4],vel=88+i*2)
        s.rhythm(b,4,"head" if i!=0 else "sparse",energy=.6)
        if i==2:
            s.play("trk_lead",b+1,"""
r:2 F4:1/2 E4:1/2 C4:1
""",vel=61)

    b=s.sec("Breakdown",ch("Cmaj9 | Am9 | Dm9 | Db9#11 G7alt"),.35)
    s.play("trk_bs",b,"""
C3:2 G2:2 | A2:2 E2:2 | D3:2 A2:2 | Db3:2 G2:2
""",vel=83)
    s.play("trk_other",b,"""
E4:1 E4:1 F4:1 G4:1 | G4:1/2 E4:1/2 E4:2 r:1 | D4:1 D4:1/2 E4:1/2 F4:2 | G3:2 D4:2
""",vel=70)
    s.play("trk_lead",b+1,"""
r:2 C4:1 E4:1 | r:4 | r:2 Bb3:1 G3:1
""",vel=66)
    s.comp("trk_keys",b+2,2,"pad",vel=43,lo=52,hi=67)

    outs=[("A1",OA1,OA1H),("A2",OA2,OA2H),("B",OB,OBH),("A3",OA3,OA3H)]
    for i,(n,m,c) in enumerate(outs):
        b=s.sec("Out "+n,c,.8)
        s.play("trk_lead",b,m,vel=83+i*2)
        s.play("trk_other",b,COUNTER1[i*4:i*4+4],vel=69)
        s.rhythm(b,4,"sparse" if n=="B" else "head",energy=.8)

    b=s.sec("Coda",ch("Fmaj9 Bbmaj7#11 | Dm9 G13 | Fm9 Bb13 | C6/9"),.4)
    s.play("trk_lead",b,"""
E4:1 E4:1/2 D4:1/2 F4:1/2 E4:1/2 D4:1 |
D4:1 F4:1/2 D4:1/2 B3:1 D4:1 |
C4:1 Ab3:1 D4:1 Bb3:1
""",vel=76)
    s.rhythm(b,3,"sparse",energy=.35)
    s.ending(b+3,"C4:1/2 E4:1/2 D4:1/2 C4:5/2",vel=72)
    s.play("trk_other",b+3,"G3:3 r:1",vel=58)
    s.export(out,"celadon_jubilee_d1.mid")


def build_d2(out):
    s=new_song("bossa","d2","nylon-guitar intro-head-French horn solo-Rhodes solo-nylon interlude-out head-coda")
    a=s.sec("Intro",ch("Fmaj7#11 | Dm9 Db9#11"),.4)
    s.play("trk_keys",a,"""
r:4 | D4:1/2 E4:1/2 F4:1 r:2
""",vel=65)
    s.rhythm(a,2,"head",comp="trk_other",energy=.4)

    heads=[("A1",BO1,BOSSA_A1),("A2",BO2,BOSSA_A2),("B",B,BOSSA_B),("A3",BO3,BOSSA_A3)]
    for i,(n,m,c) in enumerate(heads):
        b=s.sec("Head "+n,c)
        s.play("trk_lead",b,m,vel=82+i,legato=.94)
        s.rhythm(b,4,"sparse" if n=="B" else "head",comp="trk_other",energy=.55)
        if n in ("A2","A3"):
            s.comp("trk_keys",b,4,"pad",vel=39,lo=52,hi=65)

    for i,c in enumerate([BOSSA_A1,BOSSA_A2,BOSSA_B,BOSSA_A3]):
        b=s.sec("French Horn Solo %d"%(i+1),c,.7)
        s.play("trk_lead",b,SOLO_D2[i*4:i*4+4],vel=82+i*2,legato=.93)
        s.rhythm(b,4,"head",comp="trk_other" if i%2==0 else "trk_keys",energy=.68)

    for i in range(2):
        b=s.sec("Rhodes Solo %d"%(i+1),(BOSSA_B if i==0 else BOSSA_A3),.6)
        s.play("trk_keys",b,SOLO_D2_RHODES[i*4:i*4+4],vel=85)
        s.rhythm(b,4,"head",comp="trk_other",energy=.55)

    b=s.sec("Nylon Interlude",ch("Am9 | Fmaj7#11 | Dm9 | Dm9 G13"),.35)
    s.play("trk_other",b,"""
E4:3/2 E4:1/2 D4:1 C4:1 |
C4:1 A3:1/2 C4:1/2 E4:2 |
D4:3/2 D4:1/2 F4:1 E4:1/2 D4:1/2 |
D4:2 B3:1 r:1
""",vel=78)
    s.rhythm(b,4,"bass",energy=.3)
    s.play("trk_lead",b+3,"""
r:2 G3:1 B3:1
""",vel=64)

    outs=[
      ("A1",BOOUT,ch("Am9 Dm9 | Gm9 C13 | Fmaj7#11 D13 | Fmaj9 Dm9")),
      ("B",OB,OBH),
      ("A2",BO2,ch("Fmaj9 Bbmaj7#11 | Gm9 C13 | Am9 Fmaj9 | Dm9 G13 C6/9")),
      ("A3",OA3,OA3H),
    ]
    for i,(n,m,c) in enumerate(outs):
        b=s.sec("Out "+n,c,.75)
        s.play("trk_lead",b,m,vel=83+i)
        s.rhythm(b,4,"sparse" if n=="B" else "head",comp="trk_other",energy=.7)
        s.guide("trk_keys",b,4,vel=54,lo=53,hi=65)

    b=s.sec("Coda",ch("Fmaj9 Fm6 | Dm9 Db9#11 | C6/9"),.35)
    s.play("trk_lead",b,"""
E4:3/2 C4:1/2 C4:1 Ab3:1 |
D4:1 F4:1/2 D4:1/2 G3:2
""",vel=73)
    s.rhythm(b,2,"sparse",comp="trk_other",energy=.3)
    s.ending(b+2,"E4:1 D4:1 C4:2",vel=70)
    s.export(out,"celadon_jubilee_d2.mid")


def build_d3(out):
    s=new_song("modal","d3","pedal intro-head-modal guitar solo-organ solo-bass breakdown-reordered out head-coda")
    a=s.sec("Intro",ch("Cmaj9 | Bbmaj7#11"),.4)
    s.play("trk_lead",a,"""
E4:1 E4:1 F4:1 G4:1 | D4:2 r:2
""",vel=78)
    # The first bar is the theme's opening; continue directly into the full statement.
    s.rhythm(a,2,"head",energy=.45)
    s.play("trk_other",a,"""
r:4 | r:1 D4:1 F4:1 G4:1
""",vel=60)

    heads=[("A1",A1,MOD_A1),("A2",MO2,MOD_A2),("B",B,MOD_B),("A3",MO3,MOD_A3)]
    for i,(n,m,c) in enumerate(heads):
        b=s.sec("Head "+n,c)
        s.play("trk_lead",b,m,vel=83+i,legato=.92)
        s.rhythm(b,4,"sparse" if n=="B" else "head",energy=.55)
        if n=="A3":
            s.comp("trk_other",b,4,"pad",vel=36,lo=52,hi=64)

    for i in range(4):
        b=s.sec("Guitar Solo %d"%(i+1),MOD_SOLO[i*4:i*4+4],.75)
        s.play("trk_lead",b,SOLO_D3[i*4:i*4+4],vel=80+i*3)
        s.rhythm(b,4,"head",comp="trk_other" if i==1 else "trk_keys",energy=.7)
    for i in range(2):
        b=s.sec("Organ Solo %d"%(i+1),ORG3H[i*4:i*4+4],.6)
        s.play("trk_other",b,SOLO_D3_ORGAN[i*4:i*4+4],vel=85)
        s.rhythm(b,4,"sparse" if i==0 else "head",energy=.55)

    b=s.sec("Breakdown",ch("Cmaj9 | Bbmaj7#11"),.3)
    s.play("trk_bs",b,"""
C3:3/2 G2:1/2 C3:2 | Bb2:3/2 F2:1/2 Bb2:1 G2:1
""",vel=86)
    s.play("trk_other",b,"""
E4:1 E4:1 D4:1 C4:1 | D4:1 F4:1/2 E4:1/2 D4:2
""",vel=66)
    s.comp("trk_keys",b+1,1,"pad",vel=42,lo=52,hi=66)

    outs=[
      ("B",OB,OBH),
      ("A1",MOOUT,MOD_OUT),
      ("A2",A2,ch("Fmaj9 Bbmaj7#11 | Gm9 C13 | Fmaj9 D13 | Dm9 G13 C6/9")),
      ("A3",OA3,ch("Am9 Bbmaj7#11 | Gm9 C13 | Am9 Fmaj9 | Fm9 Bb13 C6/9")),
    ]
    for i,(n,m,c) in enumerate(outs):
        b=s.sec("Out "+n,c,.8)
        s.play("trk_lead",b,m,vel=84+i*2,legato=.91)
        s.rhythm(b,4,"head",energy=.72)
        if n!="B":
            s.guide("trk_other",b,4,vel=57,lo=50,hi=62)

    b=s.sec("Coda",ch("Fmaj9 | Fm6 | C6/9"),.35)
    s.play("trk_lead",b,"""
E4:1 E4:1/2 F4:1/2 G4:2 |
F4:1 D4:1 C4:1 Ab3:1
""",vel=74)
    s.rhythm(b,2,"sparse",energy=.32)
    s.ending(b+2,"D4:1 E4:1/2 D4:1/2 C4:2",vel=71)
    s.comp("trk_other",b+2,1,"pad",vel=36,lo=52,hi=64)
    s.export(out,"celadon_jubilee_d3.mid")


if __name__=="__main__":
    root=os.path.dirname(os.path.abspath(__file__))
    build_d1(os.path.join(root,"drafts","d1"))
    build_d2(os.path.join(root,"drafts","d2"))
    build_d3(os.path.join(root,"drafts","d3"))
