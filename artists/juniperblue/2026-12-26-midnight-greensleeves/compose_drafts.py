#!/usr/bin/env python3
"""
Compose 3 genuinely distinct jazz drafts of Midnight Greensleeves (Day 1).
Source classic: Greensleeves (Traditional English, c. 1580, public domain).
- d1: Modal Dorian Jazz Waltz (3/4, 132 BPM) — Tenor Sax + Acoustic Piano + Vibraphone + Upright Bass + Jazz Kit
- d2: Nocturnal Modal Bossa-Jazz (4/4, 114 BPM) — Warm Clarinet + Jazz Guitar + Rhodes EP + Upright Bass + Jazz Kit
- d3: Soul-Jazz 6/8 Pocket Waltz (3/4, 120 BPM) — Baritone Sax + Rhodes EP + Jazz Guitar + Upright Bass + Jazz Kit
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
    octv = int(s[i:])
    return (octv + 1) * 12 + base

VOICINGS = {
    "maj9":    [[4, 7, 11, 14], [11, 14, 16, 19]],
    "maj7#11": [[4, 6, 11, 14], [11, 14, 16, 18]],
    "6/9":     [[4, 9, 14, 19], [9, 14, 16, 19]],
    "m9":      [[3, 7, 10, 14], [10, 14, 15, 19]],
    "m11":     [[3, 7, 10, 17], [10, 14, 15, 17]],
    "m6":      [[3, 7, 9, 14],  [9, 12, 15, 19]],
    "m7b5":    [[3, 6, 10, 14], [10, 12, 15, 18]],
    "13":      [[4, 9, 10, 14], [10, 14, 16, 21]],
    "9#11":    [[4, 6, 10, 14], [10, 14, 16, 18]],
    "7b9":     [[4, 7, 10, 13], [10, 13, 16, 19]],
    "7alt":    [[4, 8, 10, 15], [10, 13, 16, 20]],
    "dim7":    [[3, 6, 9, 12],  [6, 9, 12, 15]],
}

SCALES = {
    "maj9":    [0, 2, 4, 7, 9, 11],
    "maj7#11": [0, 2, 4, 6, 7, 9, 11],
    "6/9":     [0, 2, 4, 7, 9],
    "m9":      [0, 2, 3, 5, 7, 9, 10],
    "m11":     [0, 2, 3, 5, 7, 9, 10],
    "m6":      [0, 2, 3, 5, 7, 9],
    "m7b5":    [0, 2, 3, 5, 6, 8, 10],
    "13":      [0, 2, 4, 5, 7, 9, 10],
    "9#11":    [0, 2, 4, 6, 7, 9, 10],
    "7b9":     [0, 1, 4, 5, 7, 8, 10],
    "7alt":    [0, 1, 3, 4, 6, 8, 10],
    "dim7":    [0, 2, 3, 5, 6, 8, 9, 11],
}

def parse_chord(sym):
    root = NOTE_MAP[sym[0].upper()]
    i = 1
    while i < len(sym) and sym[i] in "#b":
        root = (root + (1 if sym[i] == "#" else -1)) % 12
        i += 1
    q = sym[i:].replace("Maj", "maj")
    if q == "m7": q = "m9"
    if q == "7": q = "13"
    if q not in VOICINGS:
        raise ValueError(f"Unknown chord: {sym} ({q})")
    return {"root": root, "q": q, "sym": sym}

def vlq(n):
    out = [n & 0x7F]
    n >>= 7
    while n:
        out.append((n & 0x7F) | 0x80)
        n >>= 7
    return bytes(reversed(out))

def write_midi(path, bpm, num, den, tracks_data, programs):
    micro = int(round(60_000_000 / bpm))
    den_pow = int(round(math.log2(den)))
    chunks = []
    # Tempo/TimeSig track
    t0 = bytearray()
    t0 += vlq(0) + bytes([0xFF, 0x51, 0x03, (micro >> 16) & 0xFF, (micro >> 8) & 0xFF, micro & 0xFF])
    t0 += vlq(0) + bytes([0xFF, 0x58, 0x04, num, den_pow, 24, 8])
    t0 += vlq(0) + bytes([0xFF, 0x2F, 0x00])
    chunks.append(b"MTrk" + struct.pack(">I", len(t0)) + bytes(t0))

    prog_by_tid = {p["trackId"]: p for p in programs}
    for t in tracks_data:
        evs = []
        ch = t["channel"]
        p = prog_by_tid.get(t["id"])
        if p and ch != 9:
            evs.append((0, 0, bytes([0xC0 | ch, p["program"] & 0x7F])))
        evs.append((0, 1, bytes([0xB0 | ch, 7, t["mix"]["volume"] & 0x7F])))
        evs.append((0, 2, bytes([0xB0 | ch, 10, t["mix"]["pan"] & 0x7F])))
        for n in t["_notes"]:
            st = max(0, int(n["tick"]))
            en = st + max(20, int(n["duration"]))
            evs.append((st, 4, bytes([0x90 | ch, n["pitch"] & 0x7F, n["velocity"] & 0x7F])))
            evs.append((en, 3, bytes([0x80 | ch, n["pitch"] & 0x7F, 0])))
        evs.sort(key=lambda x: (x[0], x[1]))
        buf = bytearray()
        name_b = t["name"].encode("ascii", "ignore")
        buf += vlq(0) + bytes([0xFF, 0x03]) + vlq(len(name_b)) + name_b
        last = 0
        for tk, _, data in evs:
            buf += vlq(max(0, tk - last)) + data
            last = tk
        buf += vlq(0) + bytes([0xFF, 0x2F, 0x00])
        chunks.append(b"MTrk" + struct.pack(">I", len(buf)) + bytes(buf))

    hdr = b"MThd" + struct.pack(">IHHH", 6, 1, len(chunks), PPQ)
    with open(path, "wb") as f:
        f.write(hdr)
        for c in chunks:
            f.write(c)


class SongBuilder:
    def __init__(self, proj_id, name, key_name, bpm, num=3, den=4, swing=0.60, seed=42, style="", form=""):
        self.id = proj_id
        self.name = name
        self.key_name = key_name
        self.bpm = bpm
        self.num = num
        self.den = den
        self.bpb = num
        self.swing = swing
        self.R = random.Random(seed)
        self.style = style
        self.form = form
        self.tracks = []
        self.track_map = {}
        self.programs = []
        self.sections = []
        self.bars = []

    def add_track(self, tid, name, channel, program, color, volume=80, pan=64, role=None, lay=0, jit=5):
        t = {
            "id": tid, "name": name, "channel": channel, "color": color, "visible": True,
            "mix": {"volume": volume, "pan": pan, "expression": 127, "mute": False, "solo": False},
            "_notes": [], "_lay": lay, "_jit": jit,
        }
        if role:
            t["role"] = role
        self.tracks.append(t)
        self.track_map[tid] = t
        self.programs.append({
            "id": f"pg_{len(self.programs)}", "trackId": tid, "channel": channel,
            "tick": 0, "program": program, "bankMsb": 0, "bankLsb": 0
        })
        return t

    def add_section(self, name, chord_bars, energy=0.5):
        start_bar_0 = len(self.bars)
        self.sections.append({"name": name, "startBar": start_bar_0 + 1, "bars": len(chord_bars), "energy": energy})
        for bar_spec in chord_bars:
            if isinstance(bar_spec, str):
                self.bars.append([(0.0, parse_chord(bar_spec))])
            else:
                self.bars.append([(off, parse_chord(sym)) for off, sym in bar_spec])
        return start_bar_0

    def swung(self, beat):
        if self.swing <= 0.501:
            return beat
        i = math.floor(beat + 1e-9)
        f = beat - i
        if abs(f - 0.5) < 1e-5:
            return i + self.swing
        return beat

    def beat_to_tick(self, beat, swing=True):
        return int(round((self.swung(beat) if swing else beat) * PPQ))

    def add_note(self, tid, beat, dur, pitch, vel, swing=True, lay=None, jit=None):
        t = self.track_map[tid]
        l = t["_lay"] if lay is None else lay
        j = t["_jit"] if jit is None else jit
        tk = self.beat_to_tick(beat, swing) + l + (self.R.randint(-j, j) if j > 0 else 0)
        end_tk = self.beat_to_tick(beat + dur, swing)
        d = max(40, end_tk - self.beat_to_tick(beat, swing))
        t["_notes"].append({
            "trackId": tid, "channel": t["channel"],
            "tick": max(0, tk), "duration": int(d),
            "pitch": max(24, min(108, int(pitch))),
            "velocity": max(1, min(127, int(round(vel))))
        })

    def mel(self, tid, bar0, beat_off, text, vel=82, legato=0.92, contour=1.35, shift=0, swing=True):
        pos = bar0 * self.bpb + beat_off
        toks = text.replace("|", " ").split()
        evs = []
        for tok in toks:
            acc = ghost = ten = False
            while tok and tok[0] in ">~^":
                acc |= tok[0] == ">"
                ghost |= tok[0] == "~"
                ten |= tok[0] == "^"
                tok = tok[1:]
            p_str, d_str = tok.split(":")
            if "/" in d_str:
                a, b = d_str.split("/")
                d = float(a) / float(b)
            else:
                d = float(d_str)
            if p_str != "r":
                evs.append((pos, nn(p_str) + shift, d, acc, ghost, ten))
            pos += d
        if evs:
            ps = [e[1] for e in evs]
            mean_p = sum(ps) / len(ps)
            for idx, (b, p, d, acc, ghost, ten) in enumerate(evs):
                arch = math.sin(math.pi * (idx + 0.5) / max(1, len(evs))) * 7.0
                v = (vel - 3.5 + arch
                     + contour * (p - mean_p)
                     + (13 if acc else 0)
                     - (17 if ghost else 0)
                     + (5 if d >= 1.5 else -2)
                     + self.R.uniform(-3, 3))
                dd = d * 0.98 if ten else (d * legato if d < 1.5 else max(0.2, d - 0.10))
                self.add_note(tid, b, dd, p, v, swing=swing)
        return pos

    def pick_voicing(self, chord, prev=None, lo=48, hi=68):
        cands = []
        for form in VOICINGS[chord["q"]]:
            for octv in range(2, 6):
                base = chord["root"] + 12 * octv
                vs = [base + iv for iv in form]
                if min(vs) >= lo and max(vs) <= hi:
                    cands.append(vs)
        if not cands:
            form = VOICINGS[chord["q"]][0]
            base = chord["root"] + 12 * 3
            vs = [base + iv for iv in form]
            while max(vs) > hi and min(vs) - 12 >= lo - 4:
                vs = [x - 12 for x in vs]
            cands = [vs]
        if prev:
            cands.sort(key=lambda v: sum(abs(a - b) for a, b in zip(sorted(v), sorted(prev))))
        return cands[0]

    def add_chord(self, tid, beat, dur, pitches, vel, swing=True, roll=6):
        for i, p in enumerate(sorted(pitches)):
            self.add_note(tid, beat, dur, p, vel + self.R.uniform(-4, 4) - i * 1.0,
                          swing=swing, lay=self.track_map[tid]["_lay"] + i * roll)

    def comp_waltz(self, tid, bar0, nbars, vel=54, lo=48, hi=67, pattern="standard"):
        prev = None
        for b in range(bar0, bar0 + nbars):
            chords = self.bars[b]
            for idx, (off, ch) in enumerate(chords):
                span = (chords[idx + 1][0] - off) if idx + 1 < len(chords) else (self.bpb - off)
                st = b * self.bpb + off
                v = self.pick_voicing(ch, prev, lo=lo, hi=hi)
                prev = v
                if pattern == "sparse":
                    self.add_chord(tid, st, min(span * 0.88, 2.3), v, vel - 4)
                elif pattern == "pad":
                    self.add_chord(tid, st, span * 0.92, v[:3], vel - 6, roll=10)
                elif pattern == "soul":
                    if span >= 2.5:
                        self.add_chord(tid, st, 0.85, v, vel + 3)
                        self.add_chord(tid, st + 1.5, 0.55, v, vel - 6)
                        if (b - bar0) % 2 == 1:
                            self.add_chord(tid, st + 2.5, 0.45, v, vel - 3)
                    else:
                        self.add_chord(tid, st, span * 0.8, v, vel)
                else:
                    if span >= 2.5:
                        if (b - bar0) % 2 == 0:
                            self.add_chord(tid, st, 1.3, v, vel)
                            self.add_chord(tid, st + 1.5, 0.9, v, vel - 7)
                        else:
                            self.add_chord(tid, st + 0.5, 0.9, v, vel - 4)
                            self.add_chord(tid, st + 2.0, 0.8, v, vel - 3)
                    else:
                        self.add_chord(tid, st, span * 0.85, v, vel - 2)

    def comp_bossa(self, tid, bar0, nbars, vel=54, lo=48, hi=67, sparse=False):
        prev = None
        for b in range(bar0, bar0 + nbars):
            chords = self.bars[b]
            for idx, (off, ch) in enumerate(chords):
                span = (chords[idx + 1][0] - off) if idx + 1 < len(chords) else (self.bpb - off)
                st = b * self.bpb + off
                v = self.pick_voicing(ch, prev, lo=lo, hi=hi)
                prev = v
                if sparse:
                    self.add_chord(tid, st, min(span * 0.85, 3.0), v, vel - 5, swing=False)
                elif span >= 3.5:
                    if (b - bar0) % 2 == 0:
                        hits = [(0.0, 1.2, 2), (1.5, 0.9, -4), (3.0, 0.85, -2)]
                    else:
                        hits = [(0.5, 0.85, -3), (2.0, 1.2, 1), (3.5, 0.45, -5)]
                    for h_off, h_dur, dv in hits:
                        self.add_chord(tid, st + h_off, h_dur, v, vel + dv, swing=False)
                else:
                    self.add_chord(tid, st, span * 0.82, v, vel, swing=False)

    def bass_root(self, ch, lo=36, hi=47):
        r = ch["root"] + 36
        while r < lo: r += 12
        while r > hi: r -= 12
        return r

    def walk_bass_waltz(self, tid, bar0, nbars, vel=86, mode="walk", pedal_pitch=None):
        for b in range(bar0, bar0 + nbars):
            chords = self.bars[b]
            ch0 = chords[0][1]
            r0 = self.bass_root(ch0)
            nxt = self.bars[b + 1][0][1] if b + 1 < len(self.bars) else ch0
            rn = self.bass_root(nxt)
            st = b * self.bpb
            if mode == "pedal":
                p = pedal_pitch if pedal_pitch is not None else r0
                self.add_note(tid, st, 1.85, p, vel + 3)
                fifth = p + 7 if p + 7 <= 52 else p - 5
                self.add_note(tid, st + 2.0, 0.88, fifth, vel - 8)
            elif mode == "ostinato":
                self.add_note(tid, st, 1.4, r0, vel + 4)
                self.add_note(tid, st + 1.5, 0.45, r0 + 7, vel - 5)
                app = rn - 1 if rn > r0 else rn + 1
                if app < 35: app += 12
                self.add_note(tid, st + 2.0, 0.85, app, vel - 3)
            else:
                if len(chords) == 1:
                    sc = SCALES[ch0["q"]]
                    mid = r0 + (7 if (b % 2 == 0 and r0 + 7 <= 50) else sc[min(2, len(sc) - 1)])
                    app = rn - 1 if (rn - 1 >= 35 and b % 2 == 0) else (rn + 1 if rn + 1 <= 50 else rn - 2)
                    if app == mid:
                        app = rn - 2 if rn - 2 >= 35 else rn + 2
                    self.add_note(tid, st, 0.94, r0, vel + 4)
                    self.add_note(tid, st + 1.0, 0.92, mid, vel - 4)
                    self.add_note(tid, st + 2.0, 0.90, app, vel - 2)
                else:
                    for idx, (off, ch) in enumerate(chords):
                        span = (chords[idx + 1][0] - off) if idx + 1 < len(chords) else (self.bpb - off)
                        r = self.bass_root(ch)
                        self.add_note(tid, st + off, span * 0.90, r, vel + (3 if idx == 0 else -2))

    def bass_bossa(self, tid, bar0, nbars, vel=86, sparse=False):
        for b in range(bar0, bar0 + nbars):
            chords = self.bars[b]
            st = b * self.bpb
            if len(chords) == 1:
                ch = chords[0][1]
                r = self.bass_root(ch)
                fifth = r + 7 if r + 7 <= 50 else r - 5
                nxt = self.bars[b + 1][0][1] if b + 1 < len(self.bars) else ch
                rn = self.bass_root(nxt)
                if sparse:
                    self.add_note(tid, st, 2.8, r, vel, swing=False)
                    self.add_note(tid, st + 3.0, 0.9, fifth, vel - 8, swing=False)
                else:
                    self.add_note(tid, st, 1.35, r, vel + 4, swing=False)
                    self.add_note(tid, st + 1.5, 0.45, fifth, vel - 8, swing=False)
                    self.add_note(tid, st + 2.0, 1.35, fifth, vel - 3, swing=False)
                    app = rn - 1 if rn - 1 >= 35 else rn + 1
                    self.add_note(tid, st + 3.5, 0.45, app, vel - 6, swing=False)
            else:
                for idx, (off, ch) in enumerate(chords):
                    span = (chords[idx + 1][0] - off) if idx + 1 < len(chords) else (self.bpb - off)
                    r = self.bass_root(ch)
                    self.add_note(tid, st + off, span * 0.88, r, vel + (3 if idx == 0 else -2), swing=False)

    def drums_waltz(self, tid, bar0, nbars, energy=0.6, brush=False):
        RIDE, HH_PED, KICK, SNARE, RIM = 51, 44, 36, 38, 37
        for b in range(bar0, bar0 + nbars):
            st = b * self.bpb
            rv = int(38 + energy * 15)
            # Soft warm waltz ride: 1, 2, 2-and, 3
            self.add_note(tid, st, 0.4, RIDE, rv + 4)
            self.add_note(tid, st + 1.0, 0.35, RIDE, rv - 2)
            if not brush or energy >= 0.55:
                self.add_note(tid, st + 1.5, 0.3, RIDE, rv - 7)
            self.add_note(tid, st + 2.0, 0.35, RIDE, rv)
            # Hi-hat pedal on beat 2
            self.add_note(tid, st + 1.0, 0.25, HH_PED, int(30 + energy * 14))
            # Warm kick on beat 1 (feathered)
            self.add_note(tid, st, 0.4, KICK, int(52 + energy * 18))
            # Snare/rim ghosting
            if (b - bar0) % 2 == 1:
                self.add_note(tid, st + 2.5, 0.25, RIM if brush else SNARE, int(28 + energy * 16))
            if (b - bar0) % 4 == 3:
                self.add_note(tid, st + 2.0, 0.25, SNARE, int(32 + energy * 18))

    def drums_bossa(self, tid, bar0, nbars, energy=0.6):
        HH_CL, KICK, RIM, RIDE = 42, 36, 37, 51
        for b in range(bar0, bar0 + nbars):
            st = b * self.bpb
            hv = int(34 + energy * 12)
            for e in range(8):
                self.add_note(tid, st + e * 0.5, 0.25, HH_CL if e % 2 == 1 else RIDE, hv + (3 if e % 2 == 0 else -5), swing=False)
            # Bossa kick: 1, 2-and, 3, 4-and
            self.add_note(tid, st, 0.35, KICK, int(58 + energy * 16), swing=False)
            self.add_note(tid, st + 1.5, 0.3, KICK, int(44 + energy * 14), swing=False)
            self.add_note(tid, st + 2.0, 0.35, KICK, int(54 + energy * 14), swing=False)
            self.add_note(tid, st + 3.5, 0.3, KICK, int(42 + energy * 12), swing=False)
            # Bossa clave rimshot
            clave = [0.0, 1.5, 3.0] if (b - bar0) % 2 == 0 else [1.0, 2.5]
            for c_off in clave:
                self.add_note(tid, st + c_off, 0.25, RIM, int(38 + energy * 14), swing=False)

    def export(self, out_dir, mid_name):
        os.makedirs(out_dir, exist_ok=True)
        all_notes = []
        for t in self.tracks:
            t["_notes"].sort(key=lambda x: (x["tick"], x["pitch"]))
            for idx, n in enumerate(t["_notes"]):
                all_notes.append({
                    "id": f"n_{t['id']}_{idx:05d}",
                    "trackId": n["trackId"], "channel": n["channel"],
                    "tick": n["tick"], "duration": n["duration"],
                    "pitch": n["pitch"], "velocity": n["velocity"],
                })
        all_notes.sort(key=lambda x: (x["tick"], x["trackId"], x["pitch"]))
        end_tick = max((n["tick"] + n["duration"] for n in all_notes), default=0) + PPQ * self.bpb
        clean_tracks = [{k: v for k, v in t.items() if not k.startswith("_")} for t in self.tracks]
        proj = {
            "schemaVersion": 1, "id": self.id, "revision": 1, "name": self.name,
            "ppq": PPQ, "format": 1, "tracks": clean_tracks, "notes": all_notes,
            "ccs": [], "pitchBends": [], "channelPressure": [], "polyPressure": [],
            "programs": self.programs,
            "tempos": [{"tick": 0, "microPerQuarter": int(round(60_000_000 / self.bpm))}],
            "timeSigs": [{"tick": 0, "numerator": self.num, "denominator": self.den}],
            "raw": [], "endTick": end_tick, "selection": None, "loop": None,
            "meta": {
                "owner": "agent", "key": self.key_name,
                "descriptors": {
                    "style": self.style, "form": self.form,
                    "sourceClassic": "Greensleeves - Traditional English folk tune (c. 1580, public domain)",
                    "iteration": 1
                },
                "sections": self.sections
            }
        }
        with open(os.path.join(out_dir, "project.json"), "w") as f:
            json.dump(proj, f, indent=2)
        write_midi(os.path.join(out_dir, mid_name), self.bpm, self.num, self.den, self.tracks, self.programs)
        dur_s = (len(self.bars) * self.bpb * 60.0) / self.bpm
        print(f"Wrote {out_dir}: {len(self.bars)} bars, {dur_s:.1f}s, {len(all_notes)} notes")


# ============================================================================
# DRAFT 1: Modal Dorian Jazz Waltz (3/4, 132 BPM)
# Tenor Sax (lead) + Acoustic Grand Piano + Vibraphone + Upright Bass + Jazz Kit
# ============================================================================
def build_d1(out_dir):
    sb = SongBuilder(
        "juniper_20261226_midnight_greensleeves_d1", "Midnight Greensleeves (Draft 1)",
        "C Dorian", bpm=132, num=3, den=4, swing=0.61, seed=101,
        style="modal Dorian 3/4 jazz waltz",
        form="intro-A1-A2-B1-B2-interlude-tenor solo-piano/vibes solo-breakdown-out A3-out B3-coda"
    )
    sb.add_track("trk_ts", "Tenor Sax",    0, 66, "#4fc3f7", volume=86, pan=60, role="lead", lay=10, jit=6)
    sb.add_track("trk_pn", "Acoustic Piano",1, 0, "#81c784", volume=66, pan=44, lay=2, jit=5)
    sb.add_track("trk_vb", "Vibraphone",   2, 11, "#ffb74d", volume=56, pan=84, lay=6, jit=5)
    sb.add_track("trk_bs", "Upright Bass", 3, 32, "#e57373", volume=96, pan=64, lay=0, jit=4)
    sb.add_track("trk_dr", "Jazz Kit",     9,  0, "#ba68c8", volume=86, pan=64, lay=0, jit=4)

    A_CHORDS_1 = ["Cm11", "F13", "BbMaj9", "Gm9", "AbMaj7#11", "Fm9", "Dm7b5", "G7alt"]
    A_CHORDS_2 = ["Cm9", "F13", "BbMaj9", "EbMaj9", "AbMaj7#11", "Dm7b5", "G7b9", "Cm9"]
    B_CHORDS_1 = ["BbMaj9", "Am7b5", "AbMaj7#11", "G7alt", "Cm9", "F13", "Dm7b5", "G7alt"]
    B_CHORDS_2 = ["BbMaj9", "Eb9#11", "AbMaj9", "Db9#11", "Cm9", "Fm9", "G7b9", "Cm9"]

    s_intro = sb.add_section("Intro",       ["Cm11", "F13"], energy=0.30)
    s_a1    = sb.add_section("Head A1",     A_CHORDS_1, energy=0.55)
    s_a2    = sb.add_section("Head A2",     A_CHORDS_2, energy=0.62)
    s_b1    = sb.add_section("Head B1",     B_CHORDS_1, energy=0.72)
    s_b2    = sb.add_section("Head B2",     B_CHORDS_2, energy=0.76)
    s_int   = sb.add_section("Interlude",   ["Cm11", "F13", "AbMaj7#11", "G7alt"], energy=0.40)
    s_tsolo = sb.add_section("Tenor Solo",  A_CHORDS_1 + A_CHORDS_2, energy=0.82)
    s_psolo = sb.add_section("Piano Solo",  B_CHORDS_1 + ["Cm11", "F13", "Dm7b5", "G7alt"], energy=0.64)
    s_brk   = sb.add_section("Breakdown",   ["G7alt", "Cm11", "G7b9", "G7alt"], energy=0.25)
    s_oa3   = sb.add_section("Out Head A3", A_CHORDS_2, energy=0.84)
    s_ob3   = sb.add_section("Out Head B3", B_CHORDS_2, energy=0.88)
    s_coda  = sb.add_section("Coda",        ["Cm11", "F13", "AbMaj7#11", "Db9#11", "Cm9", "Cm9"], energy=0.32)

    # Iconic Greensleeves A-melody (pickup on beat 2 of prev bar -> 8 bars)
    MEL_A1 = (
        "C4:1 | >Eb4:2 F4:1 | ^G4:1.5 ~A4:0.5 G4:1 | F4:2 D4:1 | Bb3:1.5 C4:0.5 D4:1 | "
        ">Eb4:2 C4:1 | C4:1.5 ~B3:0.5 C4:1 | ^D4:2 B3:1 | G3:2"
    )
    # Varied A2: ornament on G4, passing fill into authentic cadence on C4
    MEL_A2 = (
        "C4:1 | >Eb4:1.5 F4:0.5 G4:1 | ^A4:0.5 G4:1 ~F4:0.5 G4:1 | F4:1.5 Eb4:0.5 D4:1 | Bb3:1 C4:1 D4:1 | "
        ">Eb4:1.5 D4:0.5 C4:1 | ~B3:0.5 C4:1 D4:0.5 Eb4:1 | ^D4:1.5 B3:0.5 G3:1 | ^C4:2"
    )
    # Iconic Greensleeves B-melody ("Greensleeves was all my joy...")
    MEL_B1 = (
        "r:1 | >Bb4:1.5 A4:0.5 G4:1 | ^F4:2 D4:1 | Bb3:1.5 C4:0.5 D4:1 | >Eb4:2 C4:1 | "
        "C4:1.5 ~B3:0.5 C4:1 | ^D4:2 B3:1 | G3:2 r:1 | r:2"
    )
    # Varied B2: rhythmic displacement + bluesy Gb4 fill + tritone resolution
    MEL_B2 = (
        "r:0.5 G4:0.5 | >Bb4:1 ~A4:0.5 G4:1 F4:0.5 | ^F4:1.5 Eb4:0.5 D4:1 | Bb3:1 C4:0.5 D4:1.5 | "
        ">Eb4:1.5 D4:0.5 C4:1 | ~B3:0.5 C4:0.5 D4:1 Eb4:0.5 D4:0.5 | ^C4:1.5 B3:0.5 G3:1 | ^C4:2.5 r:0.5 | r:2"
    )

    # Intro (2 bars): Bass + Piano Dorian vamp
    sb.walk_bass_waltz("trk_bs", s_intro, 2, vel=84, mode="pedal", pedal_pitch=36)
    sb.comp_waltz("trk_pn", s_intro, 2, vel=50, pattern="sparse")

    # Head A1 (8 bars): Tenor + Piano + Bass + Drums
    sb.mel("trk_ts", s_a1 - 1, 2.0, MEL_A1, vel=82)
    sb.comp_waltz("trk_pn", s_a1, 8, vel=52, pattern="standard")
    sb.walk_bass_waltz("trk_bs", s_a1, 8, vel=86, mode="walk")
    sb.drums_waltz("trk_dr", s_a1, 8, energy=0.50, brush=True)

    # Head A2 (8 bars): Tenor + Piano + Bass + Drums
    sb.mel("trk_ts", s_a2 - 1, 2.0, MEL_A2, vel=84)
    sb.comp_waltz("trk_pn", s_a2, 8, vel=55, pattern="standard")
    sb.walk_bass_waltz("trk_bs", s_a2, 8, vel=88, mode="walk")
    sb.drums_waltz("trk_dr", s_a2, 8, energy=0.58, brush=True)

    # Head B1 (8 bars): All 5 tracks (Vibes enters with warm counter-pad)
    sb.mel("trk_ts", s_b1 - 1, 2.0, MEL_B1, vel=86)
    sb.comp_waltz("trk_pn", s_b1, 8, vel=54, pattern="standard")
    sb.comp_waltz("trk_vb", s_b1, 8, vel=46, lo=52, hi=67, pattern="pad")
    sb.walk_bass_waltz("trk_bs", s_b1, 8, vel=90, mode="walk")
    sb.drums_waltz("trk_dr", s_b1, 8, energy=0.68, brush=False)

    # Head B2 (8 bars): All 5 tracks
    sb.mel("trk_ts", s_b2 - 1, 2.0, MEL_B2, vel=88)
    sb.comp_waltz("trk_pn", s_b2, 8, vel=56, pattern="standard")
    sb.comp_waltz("trk_vb", s_b2, 8, vel=48, lo=52, hi=67, pattern="pad")
    sb.walk_bass_waltz("trk_bs", s_b2, 8, vel=90, mode="walk")
    sb.drums_waltz("trk_dr", s_b2, 8, energy=0.72, brush=False)

    # Interlude (4 bars): Piano + Vibes + Bass (texture drop to 3 tracks!)
    sb.comp_waltz("trk_pn", s_int, 4, vel=48, pattern="sparse")
    sb.mel("trk_vb", s_int, 0.0, "G4:1.5 A4:0.5 G4:1 | F4:2 D4:1 | Eb4:1.5 D4:0.5 C4:1 | ^D4:2 B3:1", vel=56)
    sb.walk_bass_waltz("trk_bs", s_int, 4, vel=82, mode="pedal", pedal_pitch=36)

    # Tenor Solo (16 bars): Hand-written lyrical Dorian waltz solo weaving Greensleeves motifs
    TSOLO = (
        "r:0.5 C4:0.5 Eb4:1 F4:1 | >G4:1.5 A4:0.5 G4:0.5 F4:0.5 | Eb4:1 D4:1 Bb3:1 | C4:1.5 D4:0.5 Eb4:1 | "
        ">F4:1 G4:0.5 Ab4:0.5 G4:1 | F4:1 Eb4:1 D4:1 | C4:1.5 B3:0.5 C4:1 | ^D4:2 G3:1 | "
        "r:0.5 G3:0.5 C4:0.5 D4:0.5 Eb4:1 | >G4:1 F4:0.5 Eb4:0.5 D4:1 | F4:1.5 G4:0.5 A4:1 | >Bb4:1.5 A4:0.5 G4:1 | "
        "Ab4:1 G4:0.5 F4:0.5 Eb4:1 | D4:1 C4:0.5 B3:0.5 A3:1 | G3:0.5 B3:0.5 D4:1 F4:1 | ^Eb4:2 C4:1"
    )
    sb.mel("trk_ts", s_tsolo, 0.0, TSOLO, vel=85)
    sb.comp_waltz("trk_pn", s_tsolo, 16, vel=54, pattern="standard")
    sb.walk_bass_waltz("trk_bs", s_tsolo, 16, vel=90, mode="walk")
    sb.drums_waltz("trk_dr", s_tsolo, 16, energy=0.76, brush=False)

    # Piano / Vibes Solo (12 bars): Tenor rests, Piano & Vibes trade phrases, Tenor answers at bar 11-12
    sb.comp_waltz("trk_pn", s_psolo, 12, vel=52, pattern="standard")
    PSOLO_VB = (
        "r:0.5 F4:0.5 G4:1 A4:1 | >Bb4:1.5 A4:0.5 G4:1 | F4:1.5 Eb4:0.5 D4:1 | ^C4:2 r:1 | "
        "r:1 Eb4:1 F4:1 | >G4:1.5 F4:0.5 Eb4:1 | D4:1.5 C4:0.5 B3:1 | ^C4:2 r:1 | "
        "G4:1.5 A4:0.5 G4:1 | F4:2 D4:1 | r:3 | r:3"
    )
    sb.mel("trk_vb", s_psolo, 0.0, PSOLO_VB, vel=58)
    sb.mel("trk_ts", s_psolo + 10, 0.0, "r:1 C4:1 Eb4:1 | ^D4:2 G3:1", vel=76)
    sb.walk_bass_waltz("trk_bs", s_psolo, 12, vel=88, mode="walk")
    sb.drums_waltz("trk_dr", s_psolo, 12, energy=0.60, brush=True)

    # Breakdown (4 bars): Bass + Piano only (2 tracks, dominant G pedal!)
    sb.walk_bass_waltz("trk_bs", s_brk, 4, vel=82, mode="pedal", pedal_pitch=43)
    sb.comp_waltz("trk_pn", s_brk, 4, vel=46, pattern="sparse")

    # Out Head A3 (8 bars): Full 5 tracks, displaced return + Vibes countermelody
    MEL_A3 = (
        "r:0.5 C4:0.5 | >Eb4:1.5 F4:1 G4:0.5 | ^G4:1 A4:0.5 G4:0.5 F4:1 | F4:1.5 Eb4:0.5 D4:1 | Bb3:1.5 C4:0.5 D4:1 | "
        ">Eb4:2 C4:1 | C4:1 D4:1 Eb4:1 | ^D4:2 B3:1 | ^C4:2"
    )
    VB_CTR_A3 = (
        "r:2 G3:1 | C4:2 D4:1 | Eb4:1.5 F4:0.5 Eb4:1 | D4:2 Bb3:1 | "
        "C4:2 G3:1 | Ab3:2 F3:1 | G3:2 F3:1 | Eb3:2 r:1"
    )
    sb.mel("trk_ts", s_oa3 - 1, 2.0, MEL_A3, vel=88)
    sb.mel("trk_vb", s_oa3, 0.0, VB_CTR_A3, vel=52, shift=12)
    sb.comp_waltz("trk_pn", s_oa3, 8, vel=56, pattern="standard")
    sb.walk_bass_waltz("trk_bs", s_oa3, 8, vel=92, mode="walk")
    sb.drums_waltz("trk_dr", s_oa3, 8, energy=0.78, brush=False)

    # Out Head B3 (8 bars): Full 5 tracks climax
    MEL_B3 = (
        "r:0.5 G4:0.5 | >Bb4:1.5 A4:0.5 G4:1 | ^F4:1.5 G4:0.5 D4:1 | Bb3:1.5 C4:0.5 D4:1 | >Eb4:2 C4:1 | "
        "~B3:0.5 C4:1 D4:0.5 Eb4:1 | ^D4:1.5 B3:0.5 G3:1 | ^C4:2.5 r:0.5 | r:2"
    )
    sb.mel("trk_ts", s_ob3 - 1, 2.0, MEL_B3, vel=90)
    sb.comp_waltz("trk_vb", s_ob3, 8, vel=50, lo=52, hi=67, pattern="pad")
    sb.comp_waltz("trk_pn", s_ob3, 8, vel=58, pattern="standard")
    sb.walk_bass_waltz("trk_bs", s_ob3, 8, vel=92, mode="walk")
    sb.drums_waltz("trk_dr", s_ob3, 8, energy=0.80, brush=False)

    # Coda (6 bars): Drums drop out, Tenor + Piano + Bass whisper the hook and resolve
    MEL_CODA = (
        "C4:1 | >Eb4:2 F4:1 | ^G4:1.5 ~A4:0.5 G4:1 | F4:2 D4:1 | Eb4:1.5 D4:0.5 C4:1 | ^C4:3 | ^C4:2.5"
    )
    sb.mel("trk_ts", s_coda - 1, 2.0, MEL_CODA, vel=72)
    sb.comp_waltz("trk_pn", s_coda, 6, vel=46, pattern="sparse")
    sb.walk_bass_waltz("trk_bs", s_coda, 6, vel=80, mode="pedal", pedal_pitch=36)

    sb.export(out_dir, "midnight_greensleeves_d1.mid")


# ============================================================================
# DRAFT 2: Nocturnal Modal Bossa-Jazz (4/4, 114 BPM)
# Warm Clarinet (lead) + Jazz Guitar + Rhodes EP + Upright Bass + Jazz Kit
# ============================================================================
def build_d2(out_dir):
    sb = SongBuilder(
        "juniper_20261226_midnight_greensleeves_d2", "Midnight Greensleeves (Draft 2)",
        "C Dorian", bpm=114, num=4, den=4, swing=0.50, seed=202,
        style="nocturnal 4/4 modal bossa-jazz",
        form="intro-A1-A2-B1-B2-solo-breakdown-out A3-coda"
    )
    sb.add_track("trk_cl", "Clarinet",     0, 71, "#4fc3f7", volume=84, pan=58, role="lead", lay=8, jit=5)
    sb.add_track("trk_gt", "Jazz Guitar",  1, 26, "#ffb74d", volume=70, pan=84, lay=2, jit=4)
    sb.add_track("trk_ep", "Rhodes EP",    2,  4, "#81c784", volume=60, pan=42, lay=4, jit=4)
    sb.add_track("trk_bs", "Upright Bass", 3, 32, "#e57373", volume=96, pan=64, lay=0, jit=3)
    sb.add_track("trk_dr", "Jazz Kit",     9,  0, "#ba68c8", volume=84, pan=64, lay=0, jit=3)

    A_CH1 = ["Cm9", "F13", "BbMaj9", "EbMaj9", "AbMaj7#11", "Dm7b5", "G7b9", "Cm9"]
    A_CH2 = ["Cm9", "Bm9", "Bbm9", "Eb13", "AbMaj9", "Dm7b5", "G7alt", "Cm9"]
    B_CH1 = ["BbMaj9", "Am7b5", "AbMaj7#11", "G7alt", "Cm9", "F13", "Dm7b5", "G7alt"]
    B_CH2 = ["BbMaj9", "Eb9#11", "AbMaj9", "Db9#11", "Cm9", "Fm9", "G7b9", "Cm9"]

    s_intro = sb.add_section("Intro",       ["Cm9", "F13"], energy=0.30)
    s_a1    = sb.add_section("Head A1",     A_CH1, energy=0.55)
    s_a2    = sb.add_section("Head A2",     A_CH2, energy=0.62)
    s_b1    = sb.add_section("Head B1",     B_CH1, energy=0.72)
    s_b2    = sb.add_section("Head B2",     B_CH2, energy=0.76)
    s_solo  = sb.add_section("Clarinet Solo", A_CH1 + B_CH1[:4], energy=0.80)
    s_brk   = sb.add_section("Breakdown",   ["G7alt", "G7b9"], energy=0.25)
    s_oa3   = sb.add_section("Out Head A3", A_CH2, energy=0.84)
    s_coda  = sb.add_section("Coda",        ["Cm9", "F13", "Db9#11", "Cm9"], energy=0.32)

    MEL_A1 = (
        "C4:1 | >Eb4:2.5 F4:1.5 | ^G4:1.5 ~A4:1 G4:1.5 | F4:2.5 D4:1.5 | Bb3:1.5 C4:1 D4:1.5 | "
        ">Eb4:2.5 C4:1.5 | C4:1.5 ~B3:1 C4:1.5 | ^D4:2.5 B3:1.5 | G3:3"
    )
    MEL_A2 = (
        "C4:1 | >Eb4:2 F4:1 G4:1 | ^A4:1 G4:1.5 F4:0.5 G4:1 | F4:2 Eb4:1 D4:1 | Bb3:1.5 C4:1 D4:1.5 | "
        ">Eb4:2 D4:1 C4:1 | ~B3:1 C4:1 D4:1 Eb4:1 | ^D4:2 B3:1 G3:1 | ^C4:3"
    )
    MEL_B1 = (
        "r:1 | >Bb4:2 A4:0.5 G4:1.5 | ^F4:2.5 D4:1.5 | Bb3:1.5 C4:1 D4:1.5 | >Eb4:2.5 C4:1.5 | "
        "C4:1.5 ~B3:1 C4:1.5 | ^D4:2.5 B3:1.5 | G3:3 r:1 | r:3"
    )
    MEL_B2 = (
        "r:0.5 G4:0.5 | >Bb4:1.5 ~A4:1 G4:1 F4:0.5 | ^F4:2 Eb4:1 D4:1 | Bb3:1 C4:1 D4:2 | "
        ">Eb4:2 D4:1 C4:1 | ~B3:1 C4:1 D4:1 Eb4:1 | ^D4:2 B3:1 G3:1 | ^C4:3.5 r:0.5 | r:3"
    )

    # Intro (2 bars): Bass + Guitar
    sb.bass_bossa("trk_bs", s_intro, 2, vel=84, sparse=True)
    sb.comp_bossa("trk_gt", s_intro, 2, vel=52, sparse=True)

    # Head A1 (8 bars): Clarinet + Guitar + Bass + Drums
    sb.mel("trk_cl", s_a1 - 1, 3.0, MEL_A1, vel=80, swing=False)
    sb.comp_bossa("trk_gt", s_a1, 8, vel=54)
    sb.bass_bossa("trk_bs", s_a1, 8, vel=88)
    sb.drums_bossa("trk_dr", s_a1, 8, energy=0.52)

    # Head A2 (8 bars)
    sb.mel("trk_cl", s_a2 - 1, 3.0, MEL_A2, vel=82, swing=False)
    sb.comp_bossa("trk_gt", s_a2, 8, vel=56)
    sb.bass_bossa("trk_bs", s_a2, 8, vel=88)
    sb.drums_bossa("trk_dr", s_a2, 8, energy=0.58)

    # Head B1 (8 bars): Rhodes enters -> 5 tracks
    sb.mel("trk_cl", s_b1 - 1, 3.0, MEL_B1, vel=84, swing=False)
    sb.comp_bossa("trk_gt", s_b1, 8, vel=56)
    sb.comp_bossa("trk_ep", s_b1, 8, vel=48, sparse=True)
    sb.bass_bossa("trk_bs", s_b1, 8, vel=90)
    sb.drums_bossa("trk_dr", s_b1, 8, energy=0.68)

    # Head B2 (8 bars): 5 tracks
    sb.mel("trk_cl", s_b2 - 1, 3.0, MEL_B2, vel=86, swing=False)
    sb.comp_bossa("trk_gt", s_b2, 8, vel=58)
    sb.comp_bossa("trk_ep", s_b2, 8, vel=50, sparse=True)
    sb.bass_bossa("trk_bs", s_b2, 8, vel=90)
    sb.drums_bossa("trk_dr", s_b2, 8, energy=0.72)

    # Clarinet Solo (12 bars)
    CSOLO = (
        "r:1 C4:1 Eb4:1 F4:1 | >G4:1.5 A4:1 G4:0.5 F4:1 | Eb4:1.5 D4:1 Bb3:1.5 | C4:1 D4:1 Eb4:1 F4:1 | "
        ">G4:1.5 Ab4:0.5 G4:1 F4:1 | Eb4:1 D4:1 C4:1 B3:1 | ^D4:2 G3:1 B3:1 | ^C4:3 r:1 | "
        "r:0.5 F4:0.5 G4:1 A4:1 Bb4:1 | >Bb4:1.5 A4:1 G4:1.5 | F4:1.5 Eb4:1 D4:1.5 | ^C4:3 r:1"
    )
    sb.mel("trk_cl", s_solo, 0.0, CSOLO, vel=84, swing=False)
    sb.comp_bossa("trk_gt", s_solo, 12, vel=56)
    sb.bass_bossa("trk_bs", s_solo, 12, vel=90)
    sb.drums_bossa("trk_dr", s_solo, 12, energy=0.74)

    # Breakdown (2 bars): Bass + Rhodes only (2 tracks)
    sb.bass_bossa("trk_bs", s_brk, 2, vel=82, sparse=True)
    sb.comp_bossa("trk_ep", s_brk, 2, vel=48, sparse=True)

    # Out Head A3 (8 bars): Full 5 tracks + Rhodes counter
    MEL_A3 = (
        "r:0.5 C4:0.5 | >Eb4:2 F4:1.5 G4:0.5 | ^G4:1.5 A4:1 G4:0.5 F4:1 | F4:2 Eb4:1 D4:1 | Bb3:1.5 C4:1 D4:1.5 | "
        ">Eb4:2.5 C4:1.5 | C4:1 D4:1 Eb4:1 D4:1 | ^D4:2 B3:1 G3:1 | ^C4:3"
    )
    sb.mel("trk_cl", s_oa3 - 1, 3.0, MEL_A3, vel=86, swing=False)
    sb.comp_bossa("trk_gt", s_oa3, 8, vel=58)
    sb.comp_bossa("trk_ep", s_oa3, 8, vel=52, sparse=True)
    sb.bass_bossa("trk_bs", s_oa3, 8, vel=92)
    sb.drums_bossa("trk_dr", s_oa3, 8, energy=0.76)

    # Coda (4 bars): Clarinet + Guitar + Bass
    sb.mel("trk_cl", s_coda - 1, 3.0, "C4:1 | >Eb4:2.5 F4:1.5 | ^G4:1.5 A4:1 G4:1.5 | F4:2 D4:2 | ^C4:3.5", vel=72, swing=False)
    sb.comp_bossa("trk_gt", s_coda, 4, vel=48, sparse=True)
    sb.bass_bossa("trk_bs", s_coda, 4, vel=80, sparse=True)

    sb.export(out_dir, "midnight_greensleeves_d2.mid")


# ============================================================================
# DRAFT 3: Soul-Jazz 6/8 Pocket Waltz (3/4, 120 BPM)
# Baritone Sax (lead) + Rhodes EP + Jazz Guitar + Upright Bass + Jazz Kit
# ============================================================================
def build_d3(out_dir):
    sb = SongBuilder(
        "juniper_20261226_midnight_greensleeves_d3", "Midnight Greensleeves (Draft 3)",
        "C minor / C Dorian", bpm=120, num=3, den=4, swing=0.63, seed=303,
        style="soul-jazz 3/4 6/8 pocket",
        form="intro-A1-A2-B1-B2-guitar solo-bari solo-breakdown-out A3-out B3-coda"
    )
    sb.add_track("trk_bsx","Baritone Sax", 0, 67, "#4fc3f7", volume=86, pan=58, role="lead", lay=10, jit=6)
    sb.add_track("trk_ep", "Rhodes EP",    1,  4, "#81c784", volume=66, pan=42, lay=2, jit=5)
    sb.add_track("trk_gt", "Jazz Guitar",  2, 26, "#ffb74d", volume=66, pan=84, lay=5, jit=5)
    sb.add_track("trk_bs", "Upright Bass", 3, 32, "#e57373", volume=96, pan=64, lay=0, jit=4)
    sb.add_track("trk_dr", "Jazz Kit",     9,  0, "#ba68c8", volume=88, pan=64, lay=0, jit=4)

    A_CH1 = ["Cm9", "Fm9", "Bb13", "EbMaj9", "Ab13", "Fm9", "Dm7b5", "G7alt"]
    A_CH2 = ["Cm11", "F13", "Bb13", "EbMaj9", "Ab13", "G7alt", "Cm9", "G7b9"]
    B_CH1 = ["Bb13", "Am7b5", "Ab13", "G7alt", "Cm9", "Fm9", "Dm7b5", "G7alt"]
    B_CH2 = ["Bb13", "Eb9#11", "Ab13", "Db9#11", "Cm9", "Fm9", "G7b9", "Cm9"]

    s_intro = sb.add_section("Intro",       ["Cm9", "Fm9"], energy=0.35)
    s_a1    = sb.add_section("Head A1",     A_CH1, energy=0.58)
    s_a2    = sb.add_section("Head A2",     A_CH2, energy=0.65)
    s_b1    = sb.add_section("Head B1",     B_CH1, energy=0.75)
    s_b2    = sb.add_section("Head B2",     B_CH2, energy=0.80)
    s_gsolo = sb.add_section("Guitar Solo", A_CH1 + ["Cm9", "Fm9", "Dm7b5", "G7alt"], energy=0.72)
    s_bsolo = sb.add_section("Bari Solo",   A_CH1 + B_CH1[:4], energy=0.84)
    s_brk   = sb.add_section("Breakdown",   ["G7alt", "Cm9", "G7b9", "G7alt"], energy=0.25)
    s_oa3   = sb.add_section("Out Head A3", A_CH2, energy=0.86)
    s_ob3   = sb.add_section("Out Head B3", B_CH2, energy=0.90)
    s_coda  = sb.add_section("Coda",        ["Cm9", "Fm9", "Db9#11", "Cm9"], energy=0.35)

    # Baritone Sax sits an octave warm & deep: C3-Bb4? Actually C4-Bb4 on Bari is upper tenor-like; shift=-5? No, shift=0 in G3-Bb4 is super rich, or shift=-12 is G2-Bb3 (too low/muddy). Let's keep G3-Bb4 (or shift=0) — Bari sax plays G3-Bb4 warmly!
    MEL_A1 = (
        "C4:1 | >Eb4:2 F4:1 | ^G4:1.5 ~A4:0.5 G4:1 | F4:2 D4:1 | Bb3:1.5 C4:0.5 D4:1 | "
        ">Eb4:2 C4:1 | C4:1.5 ~B3:0.5 C4:1 | ^D4:2 B3:1 | G3:2"
    )
    MEL_A2 = (
        "C4:1 | >Eb4:1.5 F4:0.5 G4:1 | ^A4:0.5 G4:1 ~F4:0.5 G4:1 | F4:1.5 Eb4:0.5 D4:1 | Bb3:1 C4:1 D4:1 | "
        ">Eb4:1.5 D4:0.5 C4:1 | ~B3:0.5 C4:1 D4:0.5 Eb4:1 | ^D4:1.5 B3:0.5 G3:1 | ^C4:2"
    )
    MEL_B1 = (
        "r:1 | >Bb4:1.5 A4:0.5 G4:1 | ^F4:2 D4:1 | Bb3:1.5 C4:0.5 D4:1 | >Eb4:2 C4:1 | "
        "C4:1.5 ~B3:0.5 C4:1 | ^D4:2 B3:1 | G3:2 r:1 | r:2"
    )
    MEL_B2 = (
        "r:0.5 G4:0.5 | >Bb4:1 ~A4:0.5 G4:1 F4:0.5 | ^F4:1.5 Eb4:0.5 D4:1 | Bb3:1 C4:0.5 D4:1.5 | "
        ">Eb4:1.5 D4:0.5 C4:1 | ~B3:0.5 C4:0.5 D4:1 Eb4:0.5 D4:0.5 | ^C4:1.5 B3:0.5 G3:1 | ^C4:2.5 r:0.5 | r:2"
    )

    # Intro (2 bars): Bass + Rhodes
    sb.walk_bass_waltz("trk_bs", s_intro, 2, vel=86, mode="ostinato")
    sb.comp_waltz("trk_ep", s_intro, 2, vel=52, pattern="sparse")

    # Head A1 (8 bars): Bari + Rhodes + Bass + Drums
    sb.mel("trk_bsx", s_a1 - 1, 2.0, MEL_A1, vel=84)
    sb.comp_waltz("trk_ep", s_a1, 8, vel=56, pattern="soul")
    sb.walk_bass_waltz("trk_bs", s_a1, 8, vel=88, mode="ostinato")
    sb.drums_waltz("trk_dr", s_a1, 8, energy=0.58, brush=False)

    # Head A2 (8 bars)
    sb.mel("trk_bsx", s_a2 - 1, 2.0, MEL_A2, vel=86)
    sb.comp_waltz("trk_ep", s_a2, 8, vel=58, pattern="soul")
    sb.walk_bass_waltz("trk_bs", s_a2, 8, vel=90, mode="ostinato")
    sb.drums_waltz("trk_dr", s_a2, 8, energy=0.64, brush=False)

    # Head B1 (8 bars): Guitar enters -> 5 tracks
    sb.mel("trk_bsx", s_b1 - 1, 2.0, MEL_B1, vel=88)
    sb.comp_waltz("trk_ep", s_b1, 8, vel=58, pattern="soul")
    sb.comp_waltz("trk_gt", s_b1, 8, vel=54, pattern="standard")
    sb.walk_bass_waltz("trk_bs", s_b1, 8, vel=92, mode="walk")
    sb.drums_waltz("trk_dr", s_b1, 8, energy=0.72, brush=False)

    # Head B2 (8 bars)
    sb.mel("trk_bsx", s_b2 - 1, 2.0, MEL_B2, vel=88)
    sb.comp_waltz("trk_ep", s_b2, 8, vel=60, pattern="soul")
    sb.comp_waltz("trk_gt", s_b2, 8, vel=56, pattern="standard")
    sb.walk_bass_waltz("trk_bs", s_b2, 8, vel=92, mode="walk")
    sb.drums_waltz("trk_dr", s_b2, 8, energy=0.76, brush=False)

    # Guitar Solo (12 bars): Bari rests except final 2-bar answer
    GSOLO = (
        "r:0.5 C4:0.5 Eb4:1 F4:1 | >G4:1.5 Gb4:0.5 F4:1 | Eb4:1.5 C4:0.5 Bb3:1 | ^C4:2 r:1 | "
        "r:0.5 Eb4:0.5 F4:1 G4:1 | >Ab4:1.5 G4:0.5 F4:1 | Eb4:1 D4:1 B3:1 | ^C4:2 r:1 | "
        "G4:1.5 F4:0.5 Eb4:1 | D4:2 Bb3:1 | r:3 | r:3"
    )
    sb.mel("trk_gt", s_gsolo, 0.0, GSOLO, vel=76)
    sb.mel("trk_bsx", s_gsolo + 10, 0.0, "r:1 C4:1 Eb4:1 | ^D4:2 G3:1", vel=78)
    sb.comp_waltz("trk_ep", s_gsolo, 12, vel=54, pattern="soul")
    sb.walk_bass_waltz("trk_bs", s_gsolo, 12, vel=90, mode="walk")
    sb.drums_waltz("trk_dr", s_gsolo, 12, energy=0.68, brush=False)

    # Bari Solo (12 bars)
    BSOLO = (
        "r:0.5 C4:0.5 Eb4:1 F4:1 | >G4:1.5 A4:0.5 G4:0.5 F4:0.5 | Eb4:1 D4:1 Bb3:1 | C4:1.5 D4:0.5 Eb4:1 | "
        ">F4:1 Gb4:0.5 F4:0.5 Eb4:1 | D4:1 C4:1 B3:1 | G3:1 B3:1 D4:1 | ^C4:2 r:1 | "
        "r:0.5 F4:0.5 G4:1 A4:1 | >Bb4:1.5 A4:0.5 G4:1 | F4:1.5 Eb4:0.5 D4:1 | ^C4:2 G3:1"
    )
    sb.mel("trk_bsx", s_bsolo, 0.0, BSOLO, vel=86)
    sb.comp_waltz("trk_ep", s_bsolo, 12, vel=56, pattern="soul")
    sb.walk_bass_waltz("trk_bs", s_bsolo, 12, vel=92, mode="walk")
    sb.drums_waltz("trk_dr", s_bsolo, 12, energy=0.78, brush=False)

    # Breakdown (4 bars): Bass + Rhodes only
    sb.walk_bass_waltz("trk_bs", s_brk, 4, vel=82, mode="pedal", pedal_pitch=43)
    sb.comp_waltz("trk_ep", s_brk, 4, vel=48, pattern="sparse")

    # Out Head A3 + B3 (16 bars): All 5 tracks
    MEL_A3 = (
        "r:0.5 C4:0.5 | >Eb4:1.5 F4:1 G4:0.5 | ^G4:1 A4:0.5 G4:0.5 F4:1 | F4:1.5 Eb4:0.5 D4:1 | Bb3:1.5 C4:0.5 D4:1 | "
        ">Eb4:2 C4:1 | C4:1 D4:1 Eb4:1 | ^D4:2 B3:1 | ^C4:2"
    )
    sb.mel("trk_bsx", s_oa3 - 1, 2.0, MEL_A3, vel=88)
    sb.comp_waltz("trk_ep", s_oa3, 8, vel=58, pattern="soul")
    sb.comp_waltz("trk_gt", s_oa3, 8, vel=56, pattern="standard")
    sb.walk_bass_waltz("trk_bs", s_oa3, 8, vel=92, mode="walk")
    sb.drums_waltz("trk_dr", s_oa3, 8, energy=0.80, brush=False)

    sb.mel("trk_bsx", s_ob3 - 1, 2.0, MEL_B2, vel=90)
    sb.comp_waltz("trk_ep", s_ob3, 8, vel=60, pattern="soul")
    sb.comp_waltz("trk_gt", s_ob3, 8, vel=58, pattern="standard")
    sb.walk_bass_waltz("trk_bs", s_ob3, 8, vel=94, mode="walk")
    sb.drums_waltz("trk_dr", s_ob3, 8, energy=0.82, brush=False)

    # Coda (4 bars): Bari + Rhodes + Bass
    sb.mel("trk_bsx", s_coda - 1, 2.0, "C4:1 | >Eb4:2 F4:1 | ^G4:1.5 ~A4:0.5 G4:1 | F4:2 D4:1 | ^C4:2.5", vel=74)
    sb.comp_waltz("trk_ep", s_coda, 4, vel=48, pattern="sparse")
    sb.walk_bass_waltz("trk_bs", s_coda, 4, vel=82, mode="pedal", pedal_pitch=36)

    sb.export(out_dir, "midnight_greensleeves_d3.mid")


if __name__ == "__main__":
    root = "/workspace/juniper-weekly/2026-12-26-midnight-greensleeves"
    build_d1(os.path.join(root, "d1"))
    build_d2(os.path.join(root, "d2"))
    build_d3(os.path.join(root, "d3"))
