#!/usr/bin/env python3
"""
jb_lib.py - Juniper Blue 4/4 jazz song builder (Umber Mountain King, 2026-12-29).
Pure-Python project.json + MIDI writer for gbk (rendered later with scripts/artist-render.ts).
"""
import json, math, os, random, struct

PPQ = 480
NOTE_MAP = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}

def nn(s):
    base = NOTE_MAP[s[0].upper()]
    i = 1
    while i < len(s) and s[i] in "#b":
        base += 1 if s[i] == "#" else -1
        i += 1
    return (int(s[i:]) + 1) * 12 + base

VOICINGS = {
    "maj9":    [[4, 7, 11, 14], [11, 14, 16, 19]],
    "maj7#11": [[4, 6, 11, 14], [11, 14, 16, 18]],
    "6/9":     [[4, 9, 14, 19], [9, 14, 16, 19]],
    "m9":      [[3, 7, 10, 14], [10, 14, 15, 19]],
    "m11":     [[3, 7, 10, 17], [10, 14, 15, 17]],
    "m6":      [[3, 7, 9, 14],  [9, 14, 15, 19]],
    "m7b5":    [[3, 6, 10, 14], [10, 12, 15, 18]],
    "13":      [[4, 9, 10, 14], [10, 14, 16, 21]],
    "9#11":    [[4, 6, 10, 14], [10, 14, 16, 18]],
    "7b9":     [[4, 7, 10, 13], [10, 13, 16, 19]],
    "7alt":    [[4, 8, 10, 15], [10, 13, 16, 20]],
    "dim7":    [[3, 6, 9, 12],  [6, 9, 12, 15]],
}
GUIDE = {"maj9": (4, 11), "maj7#11": (4, 11), "6/9": (4, 9), "m9": (3, 10), "m11": (3, 10),
         "m6": (3, 9), "m7b5": (3, 10), "13": (4, 10), "9#11": (4, 10), "7b9": (4, 10),
         "7alt": (4, 10), "dim7": (3, 9)}
FIFTH = {"m7b5": 6, "dim7": 6, "7alt": 8}

def parse_chord(sym, T=0):
    root = NOTE_MAP[sym[0].upper()]
    i = 1
    while i < len(sym) and sym[i] in "#b":
        root += 1 if sym[i] == "#" else -1
        i += 1
    q = sym[i:].replace("Maj", "maj")
    if q == "m7": q = "m9"
    if q == "7": q = "13"
    if q not in VOICINGS:
        raise ValueError("Unknown chord " + sym)
    return {"root": (root + T) % 12, "q": q, "sym": sym}

def vlq(n):
    out = [n & 0x7F]
    n >>= 7
    while n:
        out.append((n & 0x7F) | 0x80)
        n >>= 7
    return bytes(reversed(out))

def write_midi(path, bpm, num, den, tracks, programs):
    micro = int(round(60_000_000 / bpm))
    chunks = []
    t0 = bytearray()
    t0 += vlq(0) + bytes([0xFF, 0x51, 0x03, (micro >> 16) & 0xFF, (micro >> 8) & 0xFF, micro & 0xFF])
    t0 += vlq(0) + bytes([0xFF, 0x58, 0x04, num, int(round(math.log2(den))), 24, 8])
    t0 += vlq(0) + bytes([0xFF, 0x2F, 0x00])
    chunks.append(b"MTrk" + struct.pack(">I", len(t0)) + bytes(t0))
    pb = {p["trackId"]: p for p in programs}
    for t in tracks:
        ch = t["channel"]
        evs = []
        p = pb.get(t["id"])
        if p and ch != 9:
            evs.append((0, 0, bytes([0xC0 | ch, p["program"] & 0x7F])))
        evs.append((0, 1, bytes([0xB0 | ch, 7, t["mix"]["volume"] & 0x7F])))
        evs.append((0, 2, bytes([0xB0 | ch, 10, t["mix"]["pan"] & 0x7F])))
        for n in t["_notes"]:
            st = max(0, int(n["tick"]))
            evs.append((st, 4, bytes([0x90 | ch, n["pitch"] & 0x7F, n["velocity"] & 0x7F])))
            evs.append((st + max(20, int(n["duration"])), 3, bytes([0x80 | ch, n["pitch"] & 0x7F, 0])))
        evs.sort(key=lambda x: (x[0], x[1]))
        buf = bytearray()
        nb = t["name"].encode("ascii", "ignore")
        buf += vlq(0) + bytes([0xFF, 0x03]) + vlq(len(nb)) + nb
        last = 0
        for tk, _, d in evs:
            buf += vlq(max(0, tk - last)) + d
            last = tk
        buf += vlq(0) + bytes([0xFF, 0x2F, 0x00])
        chunks.append(b"MTrk" + struct.pack(">I", len(buf)) + bytes(buf))
    with open(path, "wb") as f:
        f.write(b"MThd" + struct.pack(">IHHH", 6, 1, len(chunks), PPQ))
        for c in chunks:
            f.write(c)


class Song:
    def __init__(self, pid, name, key_name, bpm, swing=0.62, seed=1, style="", form="",
                 source="", T=0, iteration=1):
        self.id, self.name, self.key_name, self.bpm = pid, name, key_name, bpm
        self.num, self.den, self.bpb = 4, 4, 4
        self.swing, self.R, self.style, self.form = swing, random.Random(seed), style, form
        self.source, self.T, self.iteration = source, T, iteration
        self.tracks, self.tm, self.programs, self.sections, self.bars = [], {}, [], [], []
        self._prev_voicing = {}
        self.hat_gain = 0.0      # velocity offset for hats/snare (brightness control, r1+)

    # ---------- structure ----------
    def add_track(self, tid, name, channel, program, color, volume=80, pan=64, role=None, lay=0, jit=5):
        t = {"id": tid, "name": name, "channel": channel, "color": color, "visible": True,
             "mix": {"volume": volume, "pan": pan, "expression": 127, "mute": False, "solo": False},
             "_notes": [], "_lay": lay, "_jit": jit}
        if role:
            t["role"] = role
        self.tracks.append(t)
        self.tm[tid] = t
        self.programs.append({"id": "pg_%d" % len(self.programs), "trackId": tid, "channel": channel,
                              "tick": 0, "program": program, "bankMsb": 0, "bankLsb": 0})

    def add_section(self, name, chord_bars, energy=0.5):
        b0 = len(self.bars)
        self.sections.append({"name": name, "startBar": b0 + 1, "bars": len(chord_bars), "energy": energy})
        for spec in chord_bars:
            if isinstance(spec, str):
                self.bars.append([(0.0, parse_chord(spec, self.T))])
            else:
                self.bars.append([(float(o), parse_chord(s, self.T)) for o, s in spec])
        return b0

    def chord_at(self, bar, beat):
        if bar >= len(self.bars):
            bar = len(self.bars) - 1
            beat = 3.99
        c = self.bars[bar][0][1]
        for o, ch in self.bars[bar]:
            if o <= beat + 1e-6:
                c = ch
        return c

    # ---------- timing ----------
    def swung(self, beat):
        if self.swing <= 0.501:
            return beat
        i = math.floor(beat + 1e-9)
        f = beat - i
        if abs(f - 0.5) < 1e-5:
            return i + self.swing
        return beat

    def tick(self, beat, swing=True):
        return int(round((self.swung(beat) if swing else beat) * PPQ))

    def add_note(self, tid, beat, dur, pitch, vel, swing=True, jit=None):
        t = self.tm[tid]
        j = t["_jit"] if jit is None else jit
        st = self.tick(beat, swing)
        tk = st + t["_lay"] + (self.R.randint(-j, j) if j > 0 else 0)
        d = max(40, self.tick(beat + dur, swing) - st)
        t["_notes"].append({"trackId": tid, "channel": t["channel"], "tick": max(0, tk), "duration": int(d),
                            "pitch": max(24, min(108, int(pitch))), "velocity": max(1, min(127, int(round(vel))))})

    # ---------- melody ----------
    def mel(self, tid, bar0, beat_off, text, vel=84, legato=0.9, contour=1.2, shift=None, swing=True):
        if shift is None:
            shift = self.T
        pos = bar0 * self.bpb + beat_off
        evs = []
        for tok in text.replace("|", " ").split():
            acc = ghost = ten = False
            while tok and tok[0] in ">~^":
                acc |= tok[0] == ">"; ghost |= tok[0] == "~"; ten |= tok[0] == "^"
                tok = tok[1:]
            p, ds = tok.split(":")
            if "/" in ds:
                a, b = ds.split("/"); d = float(a) / float(b)
            else:
                d = float(ds)
            if p != "r":
                evs.append((pos, nn(p) + shift, d, acc, ghost, ten))
            pos += d
        if evs:
            mp = sum(e[1] for e in evs) / len(evs)
            for i, (b, p, d, acc, ghost, ten) in enumerate(evs):
                arch = math.sin(math.pi * (i + 0.5) / len(evs)) * 7.0
                v = (vel - 4 + arch + contour * (p - mp) + (12 if acc else 0) - (16 if ghost else 0)
                     + (4 if d >= 1.5 else -1) + (3 if (b % 1.0) < 0.01 else -2) + self.R.uniform(-3, 3))
                dd = d * 0.98 if ten else (d * legato if d < 1.5 else max(0.25, d - 0.12))
                self.add_note(tid, b, dd, p, v, swing=swing)
        return pos

    def mel_bars(self, tid, bar0, bars, vel=84, beat_off=0.0, **kw):
        return self.mel(tid, bar0, beat_off, " | ".join(bars), vel=vel, **kw)

    # ---------- harmony ----------
    def voicing(self, ch, prev=None, lo=50, hi=67):
        cands = []
        for form in VOICINGS[ch["q"]]:
            for o in range(2, 6):
                vs = [ch["root"] + 12 * o + iv for iv in form]
                if min(vs) >= lo and max(vs) <= hi:
                    cands.append(vs)
        if not cands:
            vs = [ch["root"] + 36 + iv for iv in VOICINGS[ch["q"]][0]]
            while max(vs) > hi:
                vs = [x - 12 for x in vs]
            cands = [vs]
        if prev:
            cands.sort(key=lambda v: sum(abs(a - b) for a, b in zip(sorted(v), sorted(prev))))
        else:
            cands.sort(key=lambda v: abs(sum(v) / 4 - (lo + hi) / 2))
        return cands[0]

    def hit(self, tid, beat, dur, ch, vel, lo, hi, swing=True, roll=5):
        v = self.voicing(ch, self._prev_voicing.get(tid), lo, hi)
        self._prev_voicing[tid] = v
        for i, p in enumerate(sorted(v)):
            self.add_note(tid, beat + i * roll / PPQ, dur, p, vel + self.R.uniform(-4, 4) - i, swing=swing)

    def comp(self, tid, bar0, n, style="swing", vel=56, lo=50, hi=67):
        R = self.R
        for k in range(n):
            bar = bar0 + k
            st = bar * 4
            changes = [o for o, _ in self.bars[bar]]
            if style == "swing":
                pats = [[(0, 1.2), (1.5, 0.6), (3.5, 0.5)], [(1.5, 0.6), (2.5, 1.2)], [(0, 0.8), (2.5, 0.5)],
                        [(0.5, 0.5), (2, 1.0), (3.5, 0.4)], [(0, 1.4), (2.5, 0.4), (3.5, 0.5)]]
                hits = list(R.choice(pats))
            elif style == "sparse":
                hits = [(0, 3.6)]
            elif style == "pad":
                hits = []
            elif style == "chop":
                hits = [(1, 0.28), (3, 0.28)] + ([(3.5, 0.2)] if R.random() < 0.35 else [])
            elif style == "boog":
                pats = [[(0, 0.9), (1.5, 0.4), (2.5, 0.4), (3.5, 0.45)], [(0, 1.4), (1.5, 0.4), (3, 0.4), (3.5, 0.45)],
                        [(0.5, 0.4), (1.5, 0.9), (3, 0.4), (3.75, 0.25)]]
                hits = list(R.choice(pats))
            elif style == "bossa":
                hits = [(0, 0.45), (1.5, 0.45), (3, 0.45)] if k % 2 == 0 else [(1, 0.45), (2.5, 0.45), (3.5, 0.45)]
            else:
                raise ValueError(style)
            if style == "pad":
                for i, o in enumerate(changes):
                    end = changes[i + 1] if i + 1 < len(changes) else 4
                    self.hit(tid, st + o, end - o - 0.1, self.bars[bar][i][1], vel, lo, hi, roll=8)
                continue
            # make sure every chord change is sounded
            for o in changes:
                if not any(abs(h[0] - o) < 0.6 for h in hits):
                    hits.append((o, 0.6))
            hits.sort()
            for b, d in hits:
                ch = self.chord_at(bar + 1, 0) if b >= 3.5 and bar + 1 < len(self.bars) and style != "bossa" else self.chord_at(bar, b)
                acc = 6 if b in (1.5, 3.5) else 0
                self.hit(tid, st + b, d, ch, vel + acc, lo, hi)

    def guide(self, tid, bar0, n, vel=60, lo=50, hi=64):
        prev = None
        for k in range(n):
            bar = bar0 + k
            segs = self.bars[bar]
            for i, (o, ch) in enumerate(segs):
                end = segs[i + 1][0] if i + 1 < len(segs) else 4
                tones = []
                for iv in GUIDE[ch["q"]]:
                    for o2 in range(2, 6):
                        p = ch["root"] + iv + 12 * o2
                        if lo <= p <= hi:
                            tones.append(p)
                if not tones:
                    continue
                p = min(tones, key=lambda x: abs(x - (prev if prev else (lo + hi) // 2)))
                prev = p
                self.add_note(tid, bar * 4 + o, end - o - 0.08, p, vel + self.R.uniform(-5, 5) + (6 if o == 0 else 0))

    # ---------- bass ----------
    def root_pitch(self, ch, lo=38):
        r = ch["root"] + 36
        while r < lo:
            r += 12
        while r > lo + 11:
            r -= 12
        return r

    def bass(self, tid, bar0, n, style="walk", vel=90, pedal=None):
        R = self.R
        prev = None
        for k in range(n):
            bar = bar0 + k
            st = bar * 4
            if style == "pedal":
                p = pedal if pedal else self.root_pitch(self.chord_at(bar, 0))
                self.add_note(tid, st, 3.8, p, vel - 4)
                continue
            if style == "walk":
                starts = [o for o, _ in self.bars[bar]]
                for b in range(4):
                    ch = self.chord_at(bar, b)
                    nxt_is_new = (b + 1) in starts or b == 3
                    if b in starts:
                        p = self.root_pitch(ch)
                        if prev is not None and abs(p - prev) > 7 and p + 12 <= 52 and abs(p + 12 - prev) < abs(p - prev):
                            p += 12
                    elif nxt_is_new:
                        tgt_ch = self.chord_at(bar + 1, 0) if b == 3 else self.chord_at(bar, b + 1)
                        tgt = self.root_pitch(tgt_ch)
                        if prev is not None and abs(tgt + 12 - prev) < abs(tgt - prev) and tgt + 12 <= 52:
                            tgt += 12
                        p = tgt + (1 if (prev is not None and prev > tgt) else -1) if R.random() < 0.7 else tgt + 7 - (12 if tgt + 7 > 52 else 0)
                    else:
                        r = self.root_pitch(ch)
                        third, sev = GUIDE[ch["q"]]
                        cand = [r + third, r + FIFTH.get(ch["q"], 7), r + sev - 12, r + 2, r + FIFTH.get(ch["q"], 7) - 12]
                        cand = [c for c in cand if 36 <= c <= 52]
                        p = min(cand, key=lambda c: abs(c - (prev if prev is not None else r)) + R.uniform(0, 3))
                    p = max(36, min(52, p))
                    acc = 5 if b in (0, 2) else 0
                    self.add_note(tid, st + b, 0.9, p, vel + acc + R.uniform(-4, 4))
                    prev = p
                continue
            ch0 = self.chord_at(bar, 0)
            r = self.root_pitch(ch0)
            if style == "two":
                ch2 = self.chord_at(bar, 2)
                r2 = self.root_pitch(ch2)
                p2 = r2 if ch2 is not ch0 else (r + FIFTH.get(ch0["q"], 7) - (12 if r + 7 > 50 else 0))
                self.add_note(tid, st, 1.8, r, vel + 4)
                self.add_note(tid, st + 2, 1.6, p2, vel)
                if R.random() < 0.5:
                    self.add_note(tid, st + 3.5, 0.4, p2 + R.choice([-1, 2]), vel - 14)
            elif style == "boog":
                ch2 = self.chord_at(bar, 2)
                r2 = self.root_pitch(ch2)
                sev = 10 if ch0["q"] not in ("maj9", "maj7#11", "6/9") else 9
                fifth = FIFTH.get(ch0["q"], 7)
                if ch2 is ch0:
                    pat = [(0, 0.7, r), (0.75, 0.2, r), (1.5, 0.45, r + fifth), (2, 0.45, r + sev), (2.5, 0.4, r + 12 if r + 12 <= 52 else r), (3.5, 0.45, r + fifth)]
                else:
                    pat = [(0, 0.7, r), (0.75, 0.2, r), (1.5, 0.45, r + fifth), (2, 0.7, r2), (2.75, 0.2, r2), (3.5, 0.45, r2 + FIFTH.get(ch2["q"], 7))]
                for b, d, p in pat:
                    while p > 52:
                        p -= 12
                    self.add_note(tid, st + b, d, p, vel + (6 if b == 0 else 0) + R.uniform(-4, 4), swing=False)
            elif style == "bossa":
                ch2 = self.chord_at(bar, 2)
                r2 = self.root_pitch(ch2)
                f2 = r2 + FIFTH.get(ch2["q"], 7)
                if f2 > 50:
                    f2 -= 12
                if ch2 is not ch0:
                    f2 = r2
                nxt = self.root_pitch(self.chord_at(bar + 1, 0)) if bar + 1 < len(self.bars) else r
                self.add_note(tid, st, 1.4, r, vel + 5, swing=False)
                self.add_note(tid, st + 1.5, 0.45, f2, vel - 6, swing=False)
                self.add_note(tid, st + 2, 1.4, f2, vel, swing=False)
                self.add_note(tid, st + 3.5, 0.45, nxt, vel - 8, swing=False)
            else:
                raise ValueError(style)

    # ---------- drums ----------
    def drums(self, tid, bar0, n, style="swing", energy=0.6, crash=True, fill=True):
        R = self.R
        KICK, STICK, SN, HHC, HHP, HHO, CR, RIDE, TOML, TOMH, SHK = 36, 37, 38, 42, 44, 46, 49, 51, 45, 48, 70
        e = energy
        for k in range(n):
            bar = bar0 + k
            st = bar * 4
            last = fill and k == n - 1
            if k == 0 and crash and e >= 0.6:
                self.add_note(tid, st, 1.5, CR, 70 + e * 20, swing=False)
            if style in ("swing", "brush"):
                main = RIDE if style == "swing" else SN
                for b, a in [(0, 0), (1, 6), (1.5, -8), (2, 0), (3, 6), (3.5, -8)]:
                    base = (44 + e * 22) if style == "swing" else (24 + e * 14)
                    self.add_note(tid, st + b, 0.3, main, base + a + R.uniform(-4, 4))
                for b in (1, 3):
                    self.add_note(tid, st + b, 0.2, HHP, 44 + e * 18)
                for b in range(4):
                    self.add_note(tid, st + b, 0.2, KICK, 22 + e * 10)
                if style == "swing" and not last:
                    for b in (0.5, 1.5, 2.5, 3.5, 2, 3):
                        if R.random() < 0.18 + 0.2 * e:
                            self.add_note(tid, st + b, 0.2, SN, 30 + e * 28 + R.uniform(-6, 6))
                    if R.random() < 0.25 * e:
                        self.add_note(tid, st + R.choice([1.5, 3.5]), 0.2, KICK, 50 + e * 25)
            elif style == "boog":
                for i in range(8):
                    b = i * 0.5
                    self.add_note(tid, st + b, 0.2, HHC, (40 if i % 2 == 0 else 52) + e * 18 + self.hat_gain + R.uniform(-4, 4), swing=False)
                for b in (1, 3):
                    self.add_note(tid, st + b, 0.3, SN, 78 + e * 24 + self.hat_gain * 0.6 + R.uniform(-4, 4), swing=False)
                kicks = [0, 1.5, 2.5] if k % 2 == 0 else [0, 0.75, 2.5, 3.5]
                for b in kicks:
                    self.add_note(tid, st + b, 0.3, KICK, 74 + e * 22 + R.uniform(-4, 4), swing=False)
                if not last:
                    for b in (0.75, 1.75, 2.25, 3.75):
                        if R.random() < 0.35:
                            self.add_note(tid, st + b, 0.15, SN, 26 + R.uniform(0, 10), swing=False)
                if k % 4 == 3 and not last:
                    self.add_note(tid, st + 3.5, 0.4, HHO, 58 + e * 16 + self.hat_gain, swing=False)
            elif style == "bossa":
                for i in range(8):
                    self.add_note(tid, st + i * 0.5, 0.2, HHC, (30 if i % 2 else 40) + e * 14 + R.uniform(-3, 3), swing=False)
                sticks = [0, 1.5, 3] if k % 2 == 0 else [1, 2.5]
                for b in sticks:
                    self.add_note(tid, st + b, 0.2, STICK, 50 + e * 22 + R.uniform(-4, 4), swing=False)
                for b in (0, 1.5, 2, 3.5):
                    self.add_note(tid, st + b, 0.3, KICK, (62 if b in (0, 2) else 46) + e * 16, swing=False)
                if e > 0.55:
                    for i in range(8):
                        self.add_note(tid, st + i * 0.5, 0.15, SHK, 30 + e * 12 + (6 if i % 2 else 0), swing=False)
            else:
                raise ValueError(style)
            if last:
                sw = style in ("swing", "brush")
                pat = [(2, SN), (2.5, SN), (3, TOMH), (3.33, TOMH), (3.67, TOML)] if sw else [(2, SN), (2.5, SN), (3, TOMH), (3.25, TOMH), (3.5, TOML), (3.75, TOML)]
                for b, p in pat:
                    self.add_note(tid, st + b, 0.2, p, 58 + e * 30 + R.uniform(-5, 5), swing=sw)

    # ---------- export ----------
    def export(self, out_dir, mid_name):
        os.makedirs(out_dir, exist_ok=True)
        notes = []
        for t in self.tracks:
            t["_notes"].sort(key=lambda x: (x["tick"], x["pitch"]))
            for i, n in enumerate(t["_notes"]):
                notes.append(dict(id="n_%s_%05d" % (t["id"], i), **n))
        notes.sort(key=lambda x: (x["tick"], x["trackId"], x["pitch"]))
        end_tick = max(n["tick"] + n["duration"] for n in notes) + PPQ * 4
        tracks = [{k: v for k, v in t.items() if not k.startswith("_")} for t in self.tracks]
        empty = [t["name"] for t in self.tracks if not t["_notes"]]
        if empty:
            raise SystemExit("empty tracks: %s" % empty)
        proj = {
            "schemaVersion": 1, "id": self.id, "revision": self.iteration, "name": self.name,
            "ppq": PPQ, "format": 1, "tracks": tracks, "notes": notes,
            "ccs": [], "pitchBends": [], "channelPressure": [], "polyPressure": [],
            "programs": self.programs,
            "tempos": [{"tick": 0, "microPerQuarter": int(round(60_000_000 / self.bpm))}],
            "timeSigs": [{"tick": 0, "numerator": 4, "denominator": 4}],
            "raw": [], "endTick": end_tick, "selection": None, "loop": None,
            "meta": {"owner": "agent", "key": self.key_name,
                     "descriptors": {"style": self.style, "form": self.form, "sourceClassic": self.source,
                                     "iteration": self.iteration},
                     "sections": [{"name": s["name"], "startBar": s["startBar"], "bars": s["bars"]} for s in self.sections]},
        }
        with open(os.path.join(out_dir, "project.json"), "w") as f:
            json.dump(proj, f, indent=1)
        write_midi(os.path.join(out_dir, mid_name), self.bpm, 4, 4, self.tracks, self.programs)
        dur = len(self.bars) * 4 * 60.0 / self.bpm
        print("Wrote %s: %d bars, %.1fs of form, %d notes" % (out_dir, len(self.bars), dur, len(notes)))
