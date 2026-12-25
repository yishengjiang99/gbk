#!/usr/bin/env python3
"""
Compose 3 distinct full jazz drafts of Erik Satie's Gymnopedie No. 1 (1888, PD)
for Juniper Blue ("Amber Gymnopedie", Iteration 1, 2026-12-21).
Writes valid gbk project.json + standard MIDI (.mid) into draft-a, draft-b, draft-c.
"""
import json, math, os, random, struct

PPQ = 480

NOTE_MAP = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}

def nn(s):
    """Parse note name like 'F#4', 'Bb3', 'C#4' -> MIDI pitch."""
    base = NOTE_MAP[s[0].upper()]
    i = 1
    while i < len(s) and s[i] in '#b':
        base += 1 if s[i] == '#' else -1
        i += 1
    octv = int(s[i:])
    return (octv + 1) * 12 + base

# Rich jazz chord voicings (intervals from root, rootless or warm 4-note)
VOICINGS = {
    'maj9':   [[4, 7, 11, 14], [11, 14, 16, 19]],
    'maj7#11':[[4, 6, 11, 14], [11, 14, 16, 18]],
    '6/9':    [[4, 9, 14, 19], [9, 14, 16, 19]],
    'm9':     [[3, 7, 10, 14], [10, 14, 15, 19]],
    'm11':    [[3, 7, 10, 17], [10, 14, 15, 17]],
    'm7b5':   [[3, 6, 10, 14], [10, 12, 15, 18]],
    '13':     [[4, 9, 10, 14], [10, 14, 16, 21]],
    '9#11':   [[4, 6, 10, 14], [10, 14, 16, 18]],
    '7b9':    [[4, 7, 10, 13], [10, 13, 16, 19]],
    '7alt':   [[4, 8, 10, 15], [10, 13, 16, 20]],
    'dim7':   [[3, 6, 9, 12],  [6, 9, 12, 15]],
}

SCALES = {
    'maj9':    [0, 2, 4, 7, 9, 11],
    'maj7#11': [0, 2, 4, 6, 7, 9, 11],
    '6/9':     [0, 2, 4, 7, 9],
    'm9':      [0, 2, 3, 5, 7, 9, 10],
    'm11':     [0, 2, 3, 5, 7, 9, 10],
    'm7b5':    [0, 2, 3, 5, 6, 8, 10],
    '13':      [0, 2, 4, 5, 7, 9, 10],
    '9#11':    [0, 2, 4, 6, 7, 9, 10],
    '7b9':     [0, 1, 4, 5, 7, 8, 10],
    '7alt':    [0, 1, 3, 4, 6, 8, 10],
    'dim7':    [0, 2, 3, 5, 6, 8, 9, 11],
}

def parse_chord(sym):
    """Parse e.g. 'Gmaj9', 'F#m7b5', 'B7alt', 'Eb9#11' -> dict."""
    root = NOTE_MAP[sym[0].upper()]
    i = 1
    while i < len(sym) and sym[i] in '#b':
        root = (root + (1 if sym[i] == '#' else -1)) % 12
        i += 1
    q = sym[i:]
    if q == 'm7': q = 'm9'
    if q == '7': q = '13'
    if q not in VOICINGS:
        raise ValueError(f"Unknown chord quality: {sym} ({q})")
    return {'root': root, 'q': q, 'sym': sym}

def vlq(n):
    out = [n & 0x7F]
    n >>= 7
    while n:
        out.append((n & 0x7F) | 0x80)
        n >>= 7
    return bytes(reversed(out))

def write_midi(path, bpm, num, den, tracks_data, programs):
    """Write standard SMF Format 1 MIDI file."""
    micro = int(round(60_000_000 / bpm))
    den_pow = int(round(math.log2(den)))
    chunks = []

    # Track 0: tempo + time sig
    t0 = bytearray()
    t0 += vlq(0) + bytes([0xFF, 0x51, 0x03]) + struct.pack(">I", micro)[1:]
    t0 += vlq(0) + bytes([0xFF, 0x58, 0x04, num, den_pow, 24, 8])
    t0 += vlq(0) + bytes([0xFF, 0x2F, 0x00])
    chunks.append(b"MTrk" + struct.pack(">I", len(t0)) + bytes(t0))

    prog_by_trk = {p['trackId']: p['program'] for p in programs}
    for trk in tracks_data:
        ch = trk['channel']
        prog = prog_by_trk.get(trk['id'], 0)
        evs = []
        evs.append((0, 0, bytes([0xC0 | ch, prog & 0x7F])))
        evs.append((0, 1, bytes([0xB0 | ch, 7, trk['mix']['volume'] & 0x7F])))
        evs.append((0, 2, bytes([0xB0 | ch, 10, trk['mix']['pan'] & 0x7F])))
        for n in trk['_notes']:
            tk = int(n['tick'])
            dur = max(20, int(n['duration']))
            p = max(0, min(127, int(n['pitch'])))
            v = max(1, min(127, int(n['velocity'])))
            evs.append((tk, 4, bytes([0x90 | ch, p, v])))
            evs.append((tk + dur, 3, bytes([0x80 | ch, p, 0])))
        evs.sort(key=lambda e: (e[0], e[1]))
        buf = bytearray()
        name_b = trk['name'].encode('ascii', 'ignore')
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
    def __init__(self, proj_id, name, key_name, bpm, num=4, den=4, swing=0.60, seed=42, style="", form=""):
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
        self.bars = []  # list of list of (beat_offset, chord_dict)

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
        return start_bar_0  # 0-based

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

    def mel(self, tid, bar0, beat_off, text, vel=84, legato=0.92, contour=1.3, shift=0, swing=True):
        """Write expressive hand-crafted melody from token string."""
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
                # Phrase arch + contour + accents -> natural velocity SD >= 8
                arch = math.sin(math.pi * (idx + 0.5) / max(1, len(evs))) * 6.0
                v = (vel - 3.0 + arch
                     + contour * (p - mean_p)
                     + (12 if acc else 0)
                     - (16 if ghost else 0)
                     + (4 if d >= 1.5 else -2)
                     + self.R.uniform(-3, 3))
                dd = d * 0.98 if ten else (d * legato if d < 1.5 else max(0.2, d - 0.12))
                self.add_note(tid, b, dd, p, v, swing=swing)
        return pos

    def pick_voicing(self, chord, prev=None, lo=50, hi=70):
        cands = []
        for form in VOICINGS[chord['q']]:
            for octv in range(2, 6):
                base = chord['root'] + 12 * octv
                vs = [base + iv for iv in form]
                if min(vs) >= lo and max(vs) <= hi:
                    cands.append(vs)
        if not cands:
            form = VOICINGS[chord['q']][0]
            base = chord['root'] + 12 * 3
            vs = [base + iv for iv in form]
            while max(vs) > hi and min(vs) - 12 >= lo - 4:
                vs = [x - 12 for x in vs]
            cands = [vs]
        if prev:
            cands.sort(key=lambda v: sum(abs(a - b) for a, b in zip(sorted(v), sorted(prev))))
        return cands[0]

    def comp_section(self, tid, bar0, nbars, vel=56, lo=50, hi=70, style="waltz", sparse=False):
        prev = None
        for b in range(bar0, bar0 + nbars):
            chords = self.bars[b]
            for idx, (off, ch) in enumerate(chords):
                span = (chords[idx + 1][0] - off) if idx + 1 < len(chords) else (self.bpb - off)
                st = b * self.bpb + off
                v = self.pick_voicing(ch, prev, lo=lo, hi=hi)
                prev = v
                if style == "waltz":
                    if sparse:
                        hits = [(0.0, 2.2)]
                    else:
                        pats = [
                            [(0.0, 0.85), (1.5, 1.1)],
                            [(0.0, 1.6), (2.5, 0.45)],
                            [(0.5, 1.2), (2.0, 0.85)],
                            [(0.0, 2.4)],
                        ]
                        hits = pats[b % len(pats)]
                elif style == "swing":
                    if span < 3.0:
                        hits = [(0.0, span * 0.72)] if not sparse else [(0.0, span * 0.8)]
                    elif sparse:
                        hits = [(0.0, 1.6), (2.5, 1.1)]
                    else:
                        pats = [
                            [(0.0, 0.75), (1.5, 0.9), (3.5, 0.5)],
                            [(0.5, 1.1), (2.5, 1.2)],
                            [(0.0, 1.4), (2.0, 0.65), (3.5, 0.5)],
                            [(1.0, 0.7), (2.5, 1.3)],
                        ]
                        hits = pats[b % len(pats)]
                else:  # latin
                    if span < 3.0:
                        hits = [(0.0, span * 0.78)]
                    elif sparse:
                        hits = [(0.0, 1.5), (2.5, 1.3)]
                    else:
                        pats = [
                            [(0.0, 0.9), (1.5, 1.0), (3.0, 0.8)],
                            [(0.0, 1.3), (1.5, 0.7), (2.5, 1.2)],
                            [(0.5, 0.9), (2.0, 0.8), (3.5, 0.5)],
                        ]
                        hits = pats[b % len(pats)]
                for h_off, h_dur in hits:
                    if h_off < span - 0.1:
                        actual_dur = min(h_dur, span - h_off + 0.3)
                        for ni, pitch in enumerate(v):
                            boost = 4 if ni == len(v) - 1 else 0
                            self.add_note(tid, st + h_off, actual_dur, pitch, vel + boost + self.R.uniform(-4, 4), swing=(style != "latin"))

    def bass_section(self, tid, bar0, nbars, vel=88, lo=40, hi=54, style="waltz_walk"):
        """Strong, warm upright bass in E2 (40) - F#3 (54) for rich 60-250 Hz low-end."""
        prev = 43
        def near(pc, ref):
            cands = [pc + 12 * o for o in range(2, 6) if lo <= pc + 12 * o <= hi]
            if not cands:
                cands = [pc + 12 * 3]
            return min(cands, key=lambda x: abs(x - ref))

        for b in range(bar0, bar0 + nbars):
            chords = self.bars[b]
            next_bar_ch = self.bars[b + 1][0][1] if b + 1 < len(self.bars) else chords[0][1]
            for idx, (off, ch) in enumerate(chords):
                span = (chords[idx + 1][0] - off) if idx + 1 < len(chords) else (self.bpb - off)
                nxt_ch = chords[idx + 1][1] if idx + 1 < len(chords) else next_bar_ch
                st = b * self.bpb + off
                r = near(ch['root'], prev)
                tgt = near(nxt_ch['root'], r)
                fifth = r + 7 if r + 7 <= hi else r - 5
                third = r + (3 if ch['q'].startswith('m') or ch['q'] == 'dim7' else 4)
                if third > hi: third -= 12
                approach = tgt - 1 if tgt - 1 >= lo and tgt - 1 != r else (tgt + 1 if tgt + 1 <= hi else fifth)

                if style == "waltz_pedal":
                    self.add_note(tid, st, 2.75, r, vel + 4 + self.R.uniform(-3, 3))
                    prev = r
                elif style == "waltz_walk":
                    # 3-beat jazz waltz walking: root, chord tone, chromatic/scalar approach
                    if b % 4 == 0:
                        self.add_note(tid, st, 1.85, r, vel + 5 + self.R.uniform(-3, 3))
                        self.add_note(tid, st + 2.0, 0.90, approach, vel - 2 + self.R.uniform(-3, 3))
                        prev = approach
                    else:
                        mid = fifth if b % 2 == 0 else third
                        self.add_note(tid, st, 0.92, r, vel + 4 + self.R.uniform(-3, 3))
                        self.add_note(tid, st + 1.0, 0.92, mid, vel - 2 + self.R.uniform(-3, 3))
                        self.add_note(tid, st + 2.0, 0.92, approach, vel + self.R.uniform(-3, 3))
                        prev = approach
                elif style == "two_feel":
                    if span >= 3.5:
                        self.add_note(tid, st, 1.85, r, vel + 4 + self.R.uniform(-3, 3))
                        self.add_note(tid, st + 2.0, 1.45, fifth, vel - 2 + self.R.uniform(-3, 3))
                        if b % 2 == 1:
                            self.add_note(tid, st + 3.5, 0.45, approach, vel - 8 + self.R.uniform(-3, 3))
                        prev = fifth
                    else:
                        self.add_note(tid, st, span * 0.90, r, vel + 3 + self.R.uniform(-3, 3))
                        prev = r
                elif style == "walk4":
                    if span >= 3.5:
                        step3 = fifth if abs(fifth - approach) <= 5 else third
                        line = [r, third, step3, approach]
                        for bi, p in enumerate(line):
                            acc = 5 if bi == 0 else (2 if bi == 2 else -2)
                            self.add_note(tid, st + bi, 0.92, p, vel + acc + self.R.uniform(-3, 3))
                        prev = approach
                    else:
                        self.add_note(tid, st, 0.92, r, vel + 4 + self.R.uniform(-3, 3))
                        self.add_note(tid, st + 1.0, 0.92, approach, vel - 1 + self.R.uniform(-3, 3))
                        prev = approach
                elif style == "latin":
                    if span >= 3.5:
                        # Classic warm bossa/tumbao bass
                        self.add_note(tid, st, 1.40, r, vel + 5 + self.R.uniform(-3, 3), swing=False)
                        self.add_note(tid, st + 1.5, 0.45, fifth, vel - 4 + self.R.uniform(-3, 3), swing=False)
                        self.add_note(tid, st + 2.0, 1.40, fifth, vel + 1 + self.R.uniform(-3, 3), swing=False)
                        self.add_note(tid, st + 3.5, 0.45, approach, vel - 3 + self.R.uniform(-3, 3), swing=False)
                        prev = approach
                    else:
                        self.add_note(tid, st, 1.40, r, vel + 4 + self.R.uniform(-3, 3), swing=False)
                        self.add_note(tid, st + 1.5, 0.45, approach, vel - 3 + self.R.uniform(-3, 3), swing=False)
                        prev = approach

    def drums_section(self, tid, bar0, nbars, vel=50, style="waltz", sparse=False, fill_last=False):
        """Warm dark jazz kit: keep cymbal/hat velocities modest (42-54) so centroid stays dark <= 1650 Hz."""
        for b in range(bar0, bar0 + nbars):
            st = b * self.bpb
            if style == "waltz":
                # Swung 3/4 jazz waltz
                if sparse:
                    self.add_note(tid, st, 0.25, 36, vel - 4)  # soft kick on 1
                    self.add_note(tid, st + 1.0, 0.2, 37, vel - 6)  # cross-stick on 2
                    self.add_note(tid, st + 2.0, 0.2, 44, vel - 10) # pedal hat on 3
                else:
                    # Ride pattern: 1, 2, & of 2, 3
                    self.add_note(tid, st, 0.3, 51, vel + self.R.uniform(-4, 4))
                    self.add_note(tid, st + 1.0, 0.3, 51, vel + 3 + self.R.uniform(-4, 4))
                    self.add_note(tid, st + 1.5, 0.25, 51, vel - 9 + self.R.uniform(-3, 3))
                    self.add_note(tid, st + 2.0, 0.3, 51, vel - 2 + self.R.uniform(-4, 4))
                    # Pedal hi-hat on 2 & 3
                    self.add_note(tid, st + 1.0, 0.2, 44, vel - 12 + self.R.uniform(-3, 3))
                    self.add_note(tid, st + 2.0, 0.2, 44, vel - 10 + self.R.uniform(-3, 3))
                    # Warm feathered kick on 1
                    self.add_note(tid, st, 0.25, 36, vel + 4 + self.R.uniform(-3, 3))
                    # Occasional soft snare comp
                    if b % 2 == 1:
                        self.add_note(tid, st + 2.5, 0.15, 38, vel - 16 + self.R.uniform(-4, 4))
            elif style == "swing":
                if sparse:
                    self.add_note(tid, st, 0.25, 36, vel - 2)
                    self.add_note(tid, st + 1.0, 0.2, 37, vel - 6)
                    self.add_note(tid, st + 2.0, 0.25, 36, vel - 6)
                    self.add_note(tid, st + 3.0, 0.2, 37, vel - 4)
                    self.add_note(tid, st + 1.0, 0.2, 44, vel - 12)
                    self.add_note(tid, st + 3.0, 0.2, 44, vel - 12)
                else:
                    for bt, acc in [(0.0, 0), (1.0, 3), (1.5, -10), (2.0, -1), (3.0, 3), (3.5, -10)]:
                        self.add_note(tid, st + bt, 0.3, 51, vel + acc + self.R.uniform(-4, 4))
                    self.add_note(tid, st + 1.0, 0.2, 44, vel - 10 + self.R.uniform(-3, 3))
                    self.add_note(tid, st + 3.0, 0.2, 44, vel - 9 + self.R.uniform(-3, 3))
                    # Feathered warm kick
                    self.add_note(tid, st, 0.25, 36, vel + 4 + self.R.uniform(-3, 3))
                    self.add_note(tid, st + 2.0, 0.25, 36, vel - 2 + self.R.uniform(-3, 3))
                    if b % 2 == 1:
                        self.add_note(tid, st + 2.5, 0.15, 38, vel - 14 + self.R.uniform(-4, 4))
            else:  # latin
                # Warm bossa / Afro-Latin cross-stick clave + soft kick + gentle ride/hat
                cym = 42 if sparse else 51
                for i in range(8):
                    bt = i * 0.5
                    acc = 0 if i % 2 == 0 else -10
                    self.add_note(tid, st + bt, 0.2, cym, vel - 8 + acc + self.R.uniform(-3, 3), swing=False)
                # Warm kick (1, & of 2, 3)
                self.add_note(tid, st, 0.25, 36, vel + 8, swing=False)
                self.add_note(tid, st + 1.5, 0.25, 36, vel + 2, swing=False)
                self.add_note(tid, st + 2.0, 0.25, 36, vel + 6, swing=False)
                # 2-bar bossa cross-stick pattern
                xs = [0.0, 1.5, 3.0] if b % 2 == 0 else [0.5, 2.0, 3.5]
                for bt in xs:
                    self.add_note(tid, st + bt, 0.18, 37, vel - 4 + self.R.uniform(-3, 3), swing=False)

            if fill_last and b == bar0 + nbars - 1:
                if self.bpb == 3:
                    for k, (bt, p) in enumerate([(1.5, 38), (2.0, 47), (2.5, 45)]):
                        self.add_note(tid, st + bt, 0.18, p, vel - 8 + k * 3)
                else:
                    for k, (bt, p) in enumerate([(2.5, 38), (3.0, 47), (3.5, 45)]):
                        self.add_note(tid, st + bt, 0.18, p, vel - 8 + k * 3)

    def export(self, out_dir, midi_name):
        os.makedirs(out_dir, exist_ok=True)
        all_notes = []
        max_tick = 0
        for t in self.tracks:
            for idx, n in enumerate(t["_notes"]):
                nid = f"n_{t['id']}_{idx:05d}"
                all_notes.append({
                    "id": nid, "trackId": n["trackId"], "channel": n["channel"],
                    "tick": n["tick"], "duration": n["duration"],
                    "pitch": n["pitch"], "velocity": n["velocity"]
                })
                if n["tick"] + n["duration"] > max_tick:
                    max_tick = n["tick"] + n["duration"]
        all_notes.sort(key=lambda x: (x["tick"], x["trackId"], x["pitch"]))
        clean_tracks = [{k: v for k, v in t.items() if not k.startswith("_")} for t in self.tracks]
        micro = int(round(60_000_000 / self.bpm))
        proj = {
            "schemaVersion": 1,
            "id": self.id,
            "revision": 1,
            "name": self.name,
            "ppq": PPQ,
            "format": 1,
            "tracks": clean_tracks,
            "notes": all_notes,
            "ccs": [],
            "pitchBends": [],
            "channelPressure": [],
            "polyPressure": [],
            "programs": self.programs,
            "tempos": [{"tick": 0, "microPerQuarter": micro}],
            "timeSigs": [{"tick": 0, "numerator": self.num, "denominator": self.den}],
            "raw": [],
            "endTick": max_tick + PPQ,
            "selection": None,
            "loop": None,
            "meta": {
                "owner": "agent",
                "key": self.key_name,
                "descriptors": {
                    "style": self.style,
                    "form": self.form,
                    "sourceClassic": "Erik Satie - Gymnopedie No. 1 (1888, public domain)"
                },
                "sections": self.sections
            }
        }
        with open(os.path.join(out_dir, "project.json"), "w") as f:
            json.dump(proj, f, separators=(",", ":"))
        write_midi(os.path.join(out_dir, midi_name), self.bpm, self.num, self.den, self.tracks, self.programs)
        dur_sec = (len(self.bars) * self.bpb) * 60.0 / self.bpm
        print(f"Exported {out_dir}: {len(all_notes)} notes, {len(self.bars)} bars, ~{dur_sec:.1f}s")


# ==============================================================================
# DRAFT A: Medium-Up 3/4 Jazz Waltz in D major, 156 BPM
# Tenor Sax (lead), Vibraphone, Acoustic Piano, Upright Bass, Jazz Kit
# ==============================================================================
def build_draft_a(out_dir):
    s = SongBuilder(
        proj_id="juniper_20261221_draft_a",
        name="Amber Gymnopedie (Draft A - Jazz Waltz)",
        key_name="D major", bpm=156, num=3, den=4, swing=0.60, seed=101,
        style="medium-up 3/4 jazz waltz",
        form="intro-A1-A2-B-tenor solo-breakdown-out A3-coda"
    )
    s.add_track("trk_ts", "Tenor Sax",     0, 66, "#4fc3f7", volume=78, pan=58, role="lead", lay=4, jit=5)
    s.add_track("trk_vb", "Vibraphone",    1, 11, "#ffb74d", volume=64, pan=84, lay=2, jit=4)
    s.add_track("trk_pn", "Piano",         2,  0, "#81c784", volume=62, pan=44, lay=0, jit=5)
    s.add_track("trk_bs", "Upright Bass",  3, 32, "#e57373", volume=90, pan=64, lay=-2, jit=4)
    s.add_track("trk_dr", "Jazz Kit",      9, 32, "#ba68c8", volume=96, pan=64, lay=0, jit=3)

    # Reharmonized Satie A (16 bars in 3/4)
    A_bars = [
        "Gmaj9", "F#m9", "Em9", "Dmaj9",
        "Bm9", "Em9", "A13", "Dmaj9",
        "Gmaj9", "C9#11", "F#m9", "B7b9",
        "Em9", "A7alt", "Dmaj9", "Em9",
    ]
    A_end = A_bars[:-1] + ["Dmaj9"]
    # Reharmonized B (16 bars in 3/4 - modal/chromatic lift)
    B_bars = [
        "Bbmaj9", "Eb9#11", "Am9", "D13",
        "Gmaj9", "Gm9", "C13", "F#m9",
        "B7alt", "Em9", "A13", "Dmaj9",
        "Bm9", "E9#11", "Em9", "A7alt",
    ]
    Solo_bars = A_bars + B_bars[:8]  # 24 bars
    Break_bars = ["Gmaj9", "Dmaj9", "Em9", "A13", "Bm9", "Gmaj9", "Em9", "A7alt"]
    Coda_bars = ["Gmaj9", "Dmaj9", "Gmaj9", "Dmaj9", "Em9", "A13", "Gmaj9", "Dmaj9", "Dmaj9", "Dmaj9"]

    b_intro = s.add_section("Intro", ["Gmaj9", "Dmaj9"], energy=0.30)
    b_a1    = s.add_section("Head A1", A_bars, energy=0.58)
    b_a2    = s.add_section("Head A2", A_bars, energy=0.68)
    b_b     = s.add_section("Bridge B", B_bars, energy=0.76)
    b_solo  = s.add_section("Tenor Solo", Solo_bars, energy=0.84)
    b_brk   = s.add_section("Bass & Drums Breakdown", Break_bars, energy=0.36)
    b_out   = s.add_section("Out Head A3", A_end, energy=0.82)
    b_coda  = s.add_section("Coda", Coda_bars, energy=0.28)

    # --- Intro (2 bars): Piano + Bass + Sparse Drums (3 tracks) ---
    s.comp_section("trk_pn", b_intro, 2, vel=52, lo=50, hi=69, style="waltz", sparse=True)
    s.bass_section("trk_bs", b_intro, 2, vel=84, lo=40, hi=54, style="waltz_pedal")
    s.drums_section("trk_dr", b_intro, 2, vel=46, style="waltz", sparse=True)

    # --- Head A1 (16 bars): Satie's iconic theme on Tenor Sax ---
    # Statement (bars 1-8) + Filled continuation (bars 9-16)
    s.mel("trk_ts", b_a1, 0,
        "r:1 >F#4:1 ^A4:1 | G4:1 F#4:1 C#4:1 | B3:1 C#4:1 >D4:1 | ^A3:2.5 r:0.5 "
        "| r:0.5 >F#4:2 ~E4:0.5 | D4:1.5 B3:1.5 | C#4:1.5 B3:1 ~A3:0.5 | ^A3:2.5 r:0.5 "
        "| r:1 >F#4:1 ^A4:1 | G4:0.5 A4:0.5 F#4:1 C#4:1 | B3:1 C#4:1 >D4:1 | ^A3:2 C#4:1 "
        "| >F#4:2 E4:1 | D4:1 C#4:1 B3:1 | A3:1.5 F#4:1.5 | ^E4:2.5 r:0.5",
        vel=82)
    # Vibraphone answers the tenor's rests in bars 4, 8, 12, 16
    s.mel("trk_vb", b_a1 + 3, 1.5, "D4:0.5 F#4:1 | E4:1.5 r:1.5", vel=60)
    s.mel("trk_vb", b_a1 + 7, 1.5, "F#4:0.5 A4:1 | G4:1.5 r:1.5", vel=62)
    s.mel("trk_vb", b_a1 + 11, 1.5, "E4:0.5 G4:1 | F#4:1.5 r:1.5", vel=62)
    s.mel("trk_vb", b_a1 + 15, 1.0, "G4:1 F#4:1", vel=64)

    s.comp_section("trk_pn", b_a1, 16, vel=54, lo=50, hi=69, style="waltz")
    s.bass_section("trk_bs", b_a1, 16, vel=88, lo=40, hi=54, style="waltz_walk")
    s.drums_section("trk_dr", b_a1, 16, vel=50, style="waltz", fill_last=True)

    # --- Head A2 (16 bars): Ornamented & syncopated varied return ---
    s.mel("trk_ts", b_a2, 0,
        "r:0.5 ~E4:0.5 >F#4:1 ^A4:1 | G4:0.5 A4:0.5 G4:0.5 F#4:0.5 C#4:1 | B3:1 D4:0.5 C#4:0.5 >D4:1 | ^A3:2 ~B3:0.5 C#4:0.5 "
        "| >F#4:1.5 E4:0.5 D4:1 | B3:1 C#4:1 D4:1 | E4:1.5 D4:0.5 C#4:1 | ^A3:2 r:1 "
        "| r:0.5 F#4:1 >A4:1.5 | G4:1 F#4:0.5 E4:0.5 C#4:1 | B3:0.5 C#4:0.5 D4:1 >F#4:1 | ^E4:2 D4:1 "
        "| >G4:1.5 F#4:0.5 E4:1 | D4:1 B3:1 C#4:1 | >D4:2 A3:1 | ^D4:2.5 r:0.5",
        vel=86)
    # Vibraphone warm counter-echoes
    s.mel("trk_vb", b_a2, 0,
        "r:3 | r:3 | r:1.5 F#4:1.5 | E4:1 D4:1 r:1 "
        "| r:3 | r:1.5 G4:1.5 | F#4:1 E4:1 r:1 | D4:1 F#4:1 r:1 "
        "| r:3 | r:3 | r:1.5 A4:1.5 | G4:1 F#4:1 r:1 "
        "| r:3 | r:1.5 G4:1.5 | F#4:2 r:1 | A3:1 D4:1 r:1",
        vel=62)
    s.comp_section("trk_pn", b_a2, 16, vel=58, lo=50, hi=69, style="waltz")
    s.bass_section("trk_bs", b_a2, 16, vel=90, lo=40, hi=54, style="waltz_walk")
    s.drums_section("trk_dr", b_a2, 16, vel=52, style="waltz", fill_last=True)

    # --- Bridge B (16 bars): Modal/chromatic reharmonization of Satie's second strain ---
    s.mel("trk_ts", b_b, 0,
        "r:1 >F4:1 G4:1 | ^A4:1.5 G4:0.5 F4:1 | E4:1 G4:1 >A4:1 | ^F#4:2 E4:1 "
        "| >G4:1.5 F#4:0.5 D4:1 | Bb3:1 D4:1 >F4:1 | E4:1 G4:1 A4:1 | ^F#4:2 r:1 "
        "| r:0.5 >A4:1 G4:0.5 F#4:1 | E4:1 G4:1 B4:1 | >A4:1.5 G4:0.5 E4:1 | ^F#4:2 D4:1 "
        "| >F#4:1 E4:1 D4:1 | C#4:1 D4:1 E4:1 | >G4:1.5 F#4:0.5 E4:1 | ^E4:2.5 r:0.5",
        vel=88)
    s.mel("trk_vb", b_b, 0,
        "D4:2 r:1 | C4:2 r:1 | C4:2 r:1 | D4:2 r:1 "
        "| B3:2 r:1 | D4:2 r:1 | C4:2 r:1 | C#4:2 r:1 "
        "| D#4:2 r:1 | E4:2 r:1 | G4:2 r:1 | F#4:2 r:1 "
        "| D4:2 r:1 | D4:2 r:1 | E4:2 r:1 | G4:2 r:1",
        vel=56)
    s.comp_section("trk_pn", b_b, 16, vel=60, lo=50, hi=70, style="waltz")
    s.bass_section("trk_bs", b_b, 16, vel=92, lo=40, hi=54, style="waltz_walk")
    s.drums_section("trk_dr", b_b, 16, vel=54, style="waltz", fill_last=True)

    # --- Tenor Sax Solo (24 bars): Hand-written lyrical jazz waltz solo (Vibes OUT for texture contrast) ---
    s.mel("trk_ts", b_solo, 0,
        # Bars 1-8: quote Satie motif, sequence & swing
        "r:0.5 >F#4:0.5 A4:1 G4:0.5 F#4:0.5 | E4:1 C#4:1 A3:1 | B3:0.5 D4:0.5 F#4:1 E4:1 | ^D4:2 r:1 "
        "| r:0.5 D4:0.5 >F#4:0.5 A4:0.5 B4:1 | A4:0.5 G4:0.5 F#4:0.5 E4:0.5 D4:1 | C#4:0.5 E4:0.5 G4:1 F#4:0.5 E4:0.5 | ^F#4:2 r:1 "
        # Bars 9-16: bebop enclosures & chromatic approaches
        "| r:0.5 G4:0.5 B4:0.5 A4:0.5 G4:0.5 F#4:0.5 | E4:0.5 F#4:0.5 G4:1 A4:1 | >A4:1 F#4:0.5 E4:0.5 D4:1 | D#4:0.5 F#4:0.5 A4:1 G4:1 "
        "| >G4:0.5 F#4:0.5 E4:0.5 D4:0.5 C#4:0.5 B3:0.5 | Bb3:0.5 C#4:0.5 E4:1 G4:1 | >F#4:1.5 D4:0.5 A3:1 | B3:1 D4:1 E4:1 "
        # Bars 17-24: climb into Bbmaj9-Eb9#11-Am9-D13-Gmaj9-Gm9-C13-F#m9
        "| >F4:1 A4:1 Bb4:1 | A4:0.5 G4:0.5 F4:1 Eb4:1 | D4:0.5 E4:0.5 G4:1 A4:1 | >F#4:1.5 E4:0.5 D4:1 "
        "| >G4:0.5 A4:0.5 B4:1 A4:0.5 G4:0.5 | F4:0.5 G4:0.5 Bb4:1 A4:0.5 G4:0.5 | E4:0.5 G4:0.5 Bb4:1 A4:1 | ^A4:2 r:1",
        vel=90)
    s.comp_section("trk_pn", b_solo, 24, vel=58, lo=50, hi=69, style="waltz")
    s.bass_section("trk_bs", b_solo, 24, vel=92, lo=40, hi=54, style="waltz_walk")
    s.drums_section("trk_dr", b_solo, 24, vel=54, style="waltz", fill_last=True)

    # --- Bass & Drums Breakdown (8 bars): 2 tracks only for strong texture contrast ---
    s.bass_section("trk_bs", b_brk, 8, vel=96, lo=40, hi=56, style="waltz_walk")
    s.drums_section("trk_dr", b_brk, 8, vel=48, style="waltz", sparse=True, fill_last=True)

    # --- Out Head A3 (16 bars): Rhythmic displacement + Vibraphone countermelody (5 tracks) ---
    s.mel("trk_ts", b_out, 0,
        "r:0.5 >F#4:1.5 ^A4:1 | r:0.5 G4:0.5 F#4:1 C#4:1 | B3:0.5 C#4:0.5 >D4:1.5 E4:0.5 | ^A3:2.5 r:0.5 "
        "| r:1 >F#4:1.5 E4:0.5 | D4:1 B3:1 C#4:1 | >E4:1.5 D4:0.5 C#4:1 | ^D4:2 r:1 "
        "| r:0.5 >F#4:1 ^A4:1.5 | G4:0.5 A4:0.5 F#4:1 C#4:1 | B3:1 C#4:0.5 D4:0.5 >F#4:1 | ^E4:2 D4:1 "
        "| >G4:1.5 F#4:0.5 E4:1 | D4:1 C#4:1 B3:1 | >A3:1.5 F#4:1.5 | ^D4:2.5 r:0.5",
        vel=88)
    s.mel("trk_vb", b_out, 0,
        "D4:2 F#4:1 | E4:2 A3:1 | G4:2 F#4:1 | E4:1.5 D4:1.5 "
        "| D4:2 B3:1 | G4:2 F#4:1 | G4:2 E4:1 | F#4:2 r:1 "
        "| D4:2 F#4:1 | E4:2 G4:1 | F#4:2 D#4:1 | E4:2 F#4:1 "
        "| B4:1.5 A4:0.5 G4:1 | F#4:2 E4:1 | F#4:2 A4:1 | ^F#4:2.5 r:0.5",
        vel=66)
    s.comp_section("trk_pn", b_out, 16, vel=60, lo=50, hi=69, style="waltz")
    s.bass_section("trk_bs", b_out, 16, vel=92, lo=40, hi=54, style="waltz_walk")
    s.drums_section("trk_dr", b_out, 16, vel=52, style="waltz", fill_last=False)

    # --- Coda (10 bars): Tenor + Piano + Bass only (3 tracks) ---
    s.mel("trk_ts", b_coda, 0,
        "r:1 F#4:1 ^A4:1 | G4:1 F#4:1 C#4:1 | B3:1 C#4:1 D4:1 | ^A3:3 "
        "| r:1 E4:1 G4:1 | ^F#4:2.5 r:0.5 | r:1 F#4:1 A4:1 | ^F#4:3 | ^D4:3 | r:3",
        vel=70)
    s.comp_section("trk_pn", b_coda, 10, vel=48, lo=50, hi=69, style="waltz", sparse=True)
    s.bass_section("trk_bs", b_coda, 10, vel=82, lo=40, hi=54, style="waltz_pedal")

    s.export(out_dir, "amber_gymnopedie_a.mid")


# ==============================================================================
# DRAFT B: Medium-Up 4/4 Hard-Bop / Cool Swing in Bb major, 168 BPM
# Trombone (lead), Jazz Guitar, Rhodes EP, Upright Bass, Jazz Kit
# ==============================================================================
def build_draft_b(out_dir):
    s = SongBuilder(
        proj_id="juniper_20261221_draft_b",
        name="Amber Gymnopedie (Draft B - Cool Swing)",
        key_name="Bb major", bpm=168, num=4, den=4, swing=0.60, seed=202,
        style="medium-up 4/4 cool swing",
        form="intro-A1-A2-B-A3-guitar solo AB-trombone solo-breakdown-out A4-tag-coda"
    )
    s.add_track("trk_tb", "Trombone",      0, 57, "#4fc3f7", volume=80, pan=56, role="lead", lay=5, jit=5)
    s.add_track("trk_gt", "Jazz Guitar",   1, 26, "#ffb74d", volume=74, pan=84, lay=2, jit=4)
    s.add_track("trk_ep", "Rhodes EP",     2,  4, "#81c784", volume=64, pan=42, lay=0, jit=5)
    s.add_track("trk_bs", "Upright Bass",  3, 32, "#e57373", volume=90, pan=64, lay=-2, jit=4)
    s.add_track("trk_dr", "Jazz Kit",      9, 32, "#ba68c8", volume=96, pan=64, lay=0, jit=3)

    # 8-bar A section in Bb major (4/4)
    A_bars = [
        "Ebmaj9", "Dm9", "Cm9", "Bbmaj9",
        "Ebmaj9", [(0, "Dm9"), (2, "G7b9")], [(0, "Cm9"), (2, "F13")], "Bbmaj9",
    ]
    A_turn = A_bars[:-1] + [[(0, "Bbmaj9"), (2, "F7alt")]]
    B_bars = [
        "Gbmaj9", "B9#11", "Fm9", "Bb13",
        "Ebmaj9", [(0, "Ebm9"), (2, "Ab13")], [(0, "Dm9"), (2, "G7alt")], [(0, "Cm9"), (2, "F13")],
    ]
    Brk_bars = ["Ebmaj9", "Bbmaj9", "Cm9", "F13", "Dm9", "G7alt", "Cm9", "F7alt"]
    Coda_bars = ["Ebmaj9", "Bbmaj9", "Ebmaj9", "Bbmaj9", "Bbmaj9", "Bbmaj9"]

    b_intro = s.add_section("Intro", ["Ebmaj9", "Bbmaj9"], energy=0.30)
    b_a1    = s.add_section("Head A1", A_turn, energy=0.58)
    b_a2    = s.add_section("Head A2", A_bars, energy=0.68)
    b_b     = s.add_section("Bridge B", B_bars, energy=0.76)
    b_a3    = s.add_section("Head A3", A_bars, energy=0.74)
    b_g1    = s.add_section("Guitar Solo A", A_turn, energy=0.78)
    b_g2    = s.add_section("Guitar Solo B", B_bars, energy=0.86)
    b_tsol  = s.add_section("Trombone Solo", A_bars, energy=0.84)
    b_brk   = s.add_section("Bass & Drums Pocket", Brk_bars, energy=0.36)
    b_out   = s.add_section("Out Head A4", A_turn, energy=0.84)
    b_tag   = s.add_section("Out Tag", A_bars, energy=0.78)
    b_coda  = s.add_section("Coda", Coda_bars, energy=0.28)

    # Intro (3 tracks)
    s.comp_section("trk_ep", b_intro, 2, vel=52, lo=48, hi=68, style="swing", sparse=True)
    s.bass_section("trk_bs", b_intro, 2, vel=84, lo=40, hi=53, style="two_feel")
    s.drums_section("trk_dr", b_intro, 2, vel=46, style="swing", sparse=True)

    # Head A1 (4 tracks -> Guitar answers in bars 4 & 8)
    s.mel("trk_tb", b_a1, 0,
        "r:0.5 >D4:1 ^F4:1 Eb4:1.5 | D4:1 A3:1 G3:1 A3:1 | >Bb3:2 ^F3:1.5 r:0.5 | r:1 D4:1.5 C4:1.5 "
        "| r:0.5 >D4:1 ^F4:1 Eb4:1.5 | D4:1 A3:1 G3:1 A3:1 | >Bb3:1.5 C4:1 D4:1.5 | ^Bb3:3 r:1",
        vel=84)
    s.mel("trk_gt", b_a1 + 3, 2.5, "F3:0.5 A3:0.5 C4:0.5", vel=66)
    s.mel("trk_gt", b_a1 + 7, 2.0, "D4:0.5 F4:0.5 Eb4:0.5 C4:0.5", vel=68)
    s.comp_section("trk_ep", b_a1, 8, vel=54, lo=48, hi=68, style="swing", sparse=True)
    s.bass_section("trk_bs", b_a1, 8, vel=88, lo=40, hi=53, style="two_feel")
    s.drums_section("trk_dr", b_a1, 8, vel=50, style="swing", fill_last=True)

    # Head A2 (5 tracks, ornamented + walking bass)
    s.mel("trk_tb", b_a2, 0,
        "r:0.5 ~C4:0.5 >D4:1 ^F4:1 Eb4:1 | D4:0.5 Eb4:0.5 D4:0.5 A3:0.5 G3:1 A3:1 | >Bb3:1.5 D4:0.5 ^F3:1.5 r:0.5 | r:0.5 D4:1 Eb4:1 C4:1.5 "
        "| r:0.5 >D4:1 ^F4:1 Eb4:0.5 F4:0.5 G4:0.5 | F4:0.5 D4:1 A3:0.5 G3:1 A3:1 | >Bb3:1 C4:1 D4:1 C4:1 | ^Bb3:3 r:1",
        vel=86)
    s.mel("trk_gt", b_a2, 0,
        "r:4 | r:4 | r:2 D4:1 C4:1 | Bb3:1.5 r:2.5 "
        "| r:4 | r:4 | r:2 F4:1 Eb4:1 | D4:2 r:2",
        vel=68)
    s.comp_section("trk_ep", b_a2, 8, vel=58, lo=48, hi=68, style="swing")
    s.bass_section("trk_bs", b_a2, 8, vel=90, lo=40, hi=53, style="walk4")
    s.drums_section("trk_dr", b_a2, 8, vel=52, style="swing", fill_last=True)

    # Bridge B (5 tracks, Coltrane/bop modal lift)
    s.mel("trk_tb", b_b, 0,
        "r:0.5 >Db4:1 Eb4:1 ^F4:1.5 | Eb4:1 Db4:1 B3:1 A3:1 | >C4:1.5 Eb4:1 F4:1.5 | ^D4:2.5 r:1.5 "
        "| r:0.5 >Eb4:1 F4:1 ^G4:1.5 | Gb4:1 F4:1 Eb4:1 Db4:1 | >D4:1 F4:1 E4:1 D4:1 | ^C4:3 r:1",
        vel=88)
    s.mel("trk_gt", b_b, 0,
        "Bb3:2 r:2 | A3:2 r:2 | C4:2 r:2 | F4:1.5 Eb4:0.5 D4:1 r:1 "
        "| G4:2 r:2 | Gb4:2 r:2 | F4:2 r:2 | Eb4:1.5 D4:0.5 C4:1 r:1",
        vel=64)
    s.comp_section("trk_ep", b_b, 8, vel=60, lo=48, hi=68, style="swing")
    s.bass_section("trk_bs", b_b, 8, vel=92, lo=40, hi=53, style="walk4")
    s.drums_section("trk_dr", b_b, 8, vel=54, style="swing", fill_last=True)

    # Head A3 (5 tracks, filled return + guitar harmony)
    s.mel("trk_tb", b_a3, 0,
        "r:0.5 >D4:1 ^F4:1 Eb4:0.5 D4:0.5 C4:0.5 | D4:1 A3:1 G3:0.5 A3:0.5 Bb3:1 | >C4:1.5 Bb3:0.5 ^F3:1.5 r:0.5 | r:1 D4:1 Eb4:1 C4:1 "
        "| r:0.5 >D4:1 ^F4:1 Eb4:1.5 | D4:0.5 C4:0.5 A3:1 G3:1 A3:1 | >Bb3:1 D4:1 C4:1 A3:1 | ^Bb3:3 r:1",
        vel=86)
    s.mel("trk_gt", b_a3, 0,
        "r:0.5 Bb3:1 D4:1 C4:1.5 | Bb3:1 F3:1 Eb3:1 F3:1 | G3:2 D3:1.5 r:0.5 | r:4 "
        "| r:0.5 Bb3:1 D4:1 C4:1.5 | Bb3:1 F3:1 Eb3:1 F3:1 | G3:1 Bb3:1 A3:1 F3:1 | F3:3 r:1",
        vel=66)
    s.comp_section("trk_ep", b_a3, 8, vel=58, lo=48, hi=68, style="swing")
    s.bass_section("trk_bs", b_a3, 8, vel=90, lo=40, hi=53, style="walk4")
    s.drums_section("trk_dr", b_a3, 8, vel=52, style="swing", fill_last=True)

    # Guitar Solo A & B (16 bars: Trombone out in A, soft guide tones in B)
    s.mel("trk_gt", b_g1, 0,
        "r:0.5 >D4:0.5 F4:1 Eb4:0.5 D4:0.5 C4:1 | A3:0.5 C4:0.5 D4:0.5 F4:0.5 E4:1 D4:1 | >Eb4:0.5 D4:0.5 C4:0.5 Bb3:0.5 G3:1 Bb3:1 | ^D4:2.5 r:1.5 "
        "| r:0.5 G4:0.5 F4:0.5 Eb4:0.5 D4:0.5 C4:0.5 Bb3:1 | A3:0.5 C4:0.5 E4:0.5 G4:0.5 F#4:1 E4:1 | >Eb4:0.5 F4:0.5 G4:0.5 A4:0.5 G4:0.5 F4:0.5 Eb4:0.5 D4:0.5 | ^D4:2.5 r:1.5",
        vel=86)
    s.comp_section("trk_ep", b_g1, 8, vel=56, lo=48, hi=68, style="swing")
    s.bass_section("trk_bs", b_g1, 8, vel=90, lo=40, hi=53, style="walk4")
    s.drums_section("trk_dr", b_g1, 8, vel=52, style="swing", fill_last=True)

    s.mel("trk_gt", b_g2, 0,
        "r:0.5 >Db4:0.5 F4:0.5 Ab4:0.5 Gb4:0.5 F4:0.5 Eb4:1 | D#4:0.5 F#4:0.5 A4:0.5 G#4:0.5 F#4:1 D#4:1 | >Eb4:0.5 F4:0.5 Ab4:0.5 G4:0.5 F4:1 C4:1 | D4:0.5 F4:0.5 Ab4:1 ^G4:1.5 r:0.5 "
        "| >G4:0.5 F4:0.5 Eb4:0.5 D4:0.5 C4:0.5 Bb3:0.5 G3:1 | Gb3:0.5 Bb3:0.5 Db4:0.5 F4:0.5 Eb4:1 Db4:1 | >D4:0.5 F4:0.5 A4:0.5 G4:0.5 F4:0.5 E4:0.5 D4:1 | ^C4:2.5 r:1.5",
        vel=90)
    s.mel("trk_tb", b_g2, 0,
        "Bb3:3.5 r:0.5 | A3:3.5 r:0.5 | C4:3.5 r:0.5 | D4:3.5 r:0.5 "
        "| D4:3.5 r:0.5 | Db4:3.5 r:0.5 | C4:3.5 r:0.5 | Eb4:3.5 r:0.5",
        vel=62)
    s.comp_section("trk_ep", b_g2, 8, vel=60, lo=48, hi=68, style="swing")
    s.bass_section("trk_bs", b_g2, 8, vel=92, lo=40, hi=53, style="walk4")
    s.drums_section("trk_dr", b_g2, 8, vel=54, style="swing", fill_last=True)

    # Trombone Solo (8 bars: Rhodes OUT for crisp quartet texture)
    s.mel("trk_tb", b_tsol, 0,
        "r:0.5 >D4:0.5 F4:0.5 G4:0.5 F4:0.5 Eb4:0.5 D4:1 | C4:0.5 A3:0.5 G3:0.5 F3:0.5 A3:1 C4:1 | >Eb4:0.5 D4:0.5 C4:0.5 Bb3:0.5 G3:1 F3:1 | ^Bb3:2 r:2 "
        "| r:0.5 >D4:0.5 F4:1 G4:0.5 F4:0.5 Eb4:1 | D4:0.5 C4:0.5 A3:0.5 Bb3:0.5 B3:1 D4:1 | >Eb4:0.5 F4:0.5 G4:1 F4:0.5 Eb4:0.5 C4:1 | ^D4:2.5 r:1.5",
        vel=90)
    s.mel("trk_gt", b_tsol, 0,
        "r:2 G3:1.5 r:0.5 | r:2 A3:1.5 r:0.5 | r:2 G3:1.5 r:0.5 | D4:1.5 F4:1 r:1.5 "
        "| r:2 G3:1.5 r:0.5 | r:2 B3:1.5 r:0.5 | r:2 A3:1.5 r:0.5 | Bb3:2 r:2",
        vel=60)
    s.bass_section("trk_bs", b_tsol, 8, vel=92, lo=40, hi=53, style="walk4")
    s.drums_section("trk_dr", b_tsol, 8, vel=54, style="swing", fill_last=True)

    # Bass & Drums Pocket (8 bars: 2 tracks)
    s.bass_section("trk_bs", b_brk, 8, vel=96, lo=40, hi=55, style="walk4")
    s.drums_section("trk_dr", b_brk, 8, vel=48, style="swing", sparse=True, fill_last=True)

    # Out Head A4 (8 bars: displaced theme + Guitar countermelody)
    s.mel("trk_tb", b_out, 0,
        "r:1 >D4:1 ^F4:1 Eb4:1 | r:0.5 D4:0.5 A3:1 G3:1 A3:1 | >Bb3:2 ^F3:1.5 r:0.5 | r:0.5 D4:1.5 Eb4:1 C4:1 "
        "| r:1 >D4:1 ^F4:1 Eb4:1 | D4:0.5 Eb4:0.5 A3:1 G3:1 A3:1 | >Bb3:1.5 C4:1 D4:1.5 | ^Bb3:3 r:1",
        vel=88)
    s.mel("trk_gt", b_out, 0,
        "G4:1.5 F4:1 D4:1.5 | F4:1.5 E4:1 C4:1.5 | D4:1.5 C4:1 Bb3:1.5 | A3:1.5 C4:1 F4:1.5 "
        "| G4:1.5 F4:1 Eb4:1.5 | F4:1.5 D4:1 B3:1.5 | C4:1.5 Eb4:1 F4:1.5 | D4:2.5 r:1.5",
        vel=68)
    s.comp_section("trk_ep", b_out, 8, vel=60, lo=48, hi=68, style="swing")
    s.bass_section("trk_bs", b_out, 8, vel=92, lo=40, hi=53, style="walk4")
    s.drums_section("trk_dr", b_out, 8, vel=52, style="swing", fill_last=True)

    # Out Tag (8 bars)
    s.mel("trk_tb", b_tag, 0,
        "r:0.5 >D4:1 ^F4:1 Eb4:1.5 | D4:1 A3:1 G3:1 A3:1 | >Bb3:2 ^F3:2 | r:1 D4:1.5 C4:1.5 "
        "| r:0.5 >D4:1 ^F4:1 Eb4:1.5 | D4:1 A3:1 G3:1 A3:1 | >Bb3:2 C4:2 | ^Bb3:3.5 r:0.5",
        vel=84)
    s.mel("trk_gt", b_tag, 0,
        "r:2 Bb3:2 | r:2 C4:2 | r:2 D4:2 | r:2 Eb4:2 "
        "| r:2 D4:2 | r:2 C4:2 | r:2 A3:2 | D4:3 r:1",
        vel=64)
    s.comp_section("trk_ep", b_tag, 8, vel=56, lo=48, hi=68, style="swing")
    s.bass_section("trk_bs", b_tag, 8, vel=90, lo=40, hi=53, style="two_feel")
    s.drums_section("trk_dr", b_tag, 8, vel=48, style="swing", sparse=True)

    # Coda (6 bars: Trombone + Rhodes + Bass, 3 tracks)
    s.mel("trk_tb", b_coda, 0,
        "r:0.5 D4:1 F4:1 Eb4:1.5 | D4:1 A3:1 G3:1 A3:1 | ^Bb3:3 r:1 | r:1 D4:1.5 C4:1.5 | ^Bb3:4 | r:4",
        vel=70)
    s.comp_section("trk_ep", b_coda, 6, vel=48, lo=48, hi=68, style="swing", sparse=True)
    s.bass_section("trk_bs", b_coda, 6, vel=82, lo=40, hi=53, style="two_feel")

    s.export(out_dir, "amber_gymnopedie_b.mid")


# ==============================================================================
# DRAFT C: Cool Afro-Latin / Bossa-Jazz in C major, 128 BPM
# French Horn (lead), Baritone Sax, Rhodes EP, Upright Bass, Jazz Kit
# ==============================================================================
def build_draft_c(out_dir):
    s = SongBuilder(
        proj_id="juniper_20261221_draft_c",
        name="Amber Gymnopedie (Draft C - Cool Latin Jazz)",
        key_name="C major", bpm=128, num=4, den=4, swing=0.50, seed=303,
        style="warm cool Afro-Latin jazz",
        form="intro-A1-A2-B-baritone solo-breakdown-out A3-coda"
    )
    s.add_track("trk_fh", "French Horn",   0, 60, "#4fc3f7", volume=80, pan=58, role="lead", lay=4, jit=4)
    s.add_track("trk_br", "Baritone Sax",  1, 67, "#ffb74d", volume=74, pan=82, lay=3, jit=4)
    s.add_track("trk_ep", "Rhodes EP",     2,  4, "#81c784", volume=64, pan=42, lay=0, jit=4)
    s.add_track("trk_bs", "Upright Bass",  3, 32, "#e57373", volume=90, pan=64, lay=-2, jit=4)
    s.add_track("trk_dr", "Jazz Kit",      9, 32, "#ba68c8", volume=96, pan=64, lay=0, jit=3)

    A_bars = [
        "Fmaj9", "Em9", "Dm9", "Cmaj9",
        "Fmaj9", [(0, "Em9"), (2, "A7b9")], [(0, "Dm9"), (2, "G13")], "Cmaj9",
    ]
    A_turn = A_bars[:-1] + [[(0, "Cmaj9"), (2, "G7alt")]]
    B_bars = [
        "Abmaj9", "Db9#11", "Gm9", "C13",
        "Fmaj9", [(0, "Fm9"), (2, "Bb13")], [(0, "Em9"), (2, "A7alt")], [(0, "Dm9"), (2, "G13")],
    ]
    Brk_bars = ["Fmaj9", "Cmaj9", "Dm9", "G13", "Em9", "A7alt", "Dm9", "G7alt"]
    Coda_bars = ["Fmaj9", "Cmaj9", "Fmaj9", "Cmaj9", "Dm9", "G13", "Fmaj9", "Cmaj9", "Cmaj9", "Cmaj9"]

    b_intro = s.add_section("Intro", ["Fmaj9", "Cmaj9"], energy=0.30)
    b_a1    = s.add_section("Head A1", A_turn, energy=0.58)
    b_a2    = s.add_section("Head A2", A_bars, energy=0.68)
    b_b     = s.add_section("Bridge B", B_bars, energy=0.76)
    b_solo  = s.add_section("Baritone Solo", A_turn + B_bars, energy=0.84)
    b_brk   = s.add_section("Bass & Drums Tumbao", Brk_bars, energy=0.36)
    b_out   = s.add_section("Out Head A3", A_bars, energy=0.84)
    b_coda  = s.add_section("Coda", Coda_bars, energy=0.28)

    # Intro (3 tracks)
    s.comp_section("trk_ep", b_intro, 2, vel=52, lo=48, hi=68, style="latin", sparse=True)
    s.bass_section("trk_bs", b_intro, 2, vel=86, lo=40, hi=53, style="latin")
    s.drums_section("trk_dr", b_intro, 2, vel=46, style="latin", sparse=True)

    # Head A1 (4-5 tracks, French Horn states Satie's theme in C major)
    s.mel("trk_fh", b_a1, 0,
        "r:0.5 >E4:1 ^G4:1 F4:1.5 | E4:1 B3:1 A3:1 B3:1 | >C4:2.5 ^G3:1.5 | r:1 E4:1.5 D4:1.5 "
        "| r:0.5 >E4:1 ^G4:1 F4:1.5 | E4:1 B3:1 A3:1 B3:1 | >C4:1.5 D4:1 E4:1.5 | ^C4:3 r:1",
        vel=84, swing=False)
    s.mel("trk_br", b_a1 + 3, 2.0, "G3:0.5 B3:0.5 D4:1", vel=66, swing=False)
    s.mel("trk_br", b_a1 + 7, 2.0, "E3:0.5 G3:0.5 B3:0.5 D4:0.5", vel=68, swing=False)
    s.comp_section("trk_ep", b_a1, 8, vel=54, lo=48, hi=68, style="latin", sparse=True)
    s.bass_section("trk_bs", b_a1, 8, vel=88, lo=40, hi=53, style="latin")
    s.drums_section("trk_dr", b_a1, 8, vel=48, style="latin", sparse=True, fill_last=True)

    # Head A2 (5 tracks, ornamented + Baritone Sax deep counterline)
    s.mel("trk_fh", b_a2, 0,
        "r:0.5 ~D4:0.5 >E4:1 ^G4:1 F4:1 | E4:0.5 F4:0.5 E4:0.5 B3:0.5 A3:1 B3:1 | >C4:1.5 E4:0.5 ^G3:1.5 r:0.5 | r:0.5 E4:1 F4:1 D4:1.5 "
        "| r:0.5 >E4:1 ^G4:1 F4:0.5 G4:0.5 A4:0.5 | G4:0.5 E4:1 B3:0.5 A3:1 B3:1 | >C4:1 D4:1 E4:1 D4:1 | ^C4:3 r:1",
        vel=86, swing=False)
    s.mel("trk_br", b_a2, 0,
        "A3:2 G3:2 | G3:2 E3:2 | F3:2 E3:2 | E3:2 G3:2 "
        "| A3:2 G3:2 | G3:2 C#3:2 | D3:2 F3:2 | E3:3 r:1",
        vel=68, swing=False)
    s.comp_section("trk_ep", b_a2, 8, vel=58, lo=48, hi=68, style="latin")
    s.bass_section("trk_bs", b_a2, 8, vel=90, lo=40, hi=53, style="latin")
    s.drums_section("trk_dr", b_a2, 8, vel=50, style="latin", fill_last=True)

    # Bridge B (5 tracks, modal lift)
    s.mel("trk_fh", b_b, 0,
        "r:0.5 >Eb4:1 F4:1 ^G4:1.5 | F4:1 Eb4:1 Db4:1 C4:1 | >D4:1.5 F4:1 G4:1.5 | ^E4:2.5 r:1.5 "
        "| r:0.5 >F4:1 G4:1 ^A4:1.5 | Ab4:1 G4:1 F4:1 Eb4:1 | >E4:1 G4:1 F#4:1 E4:1 | ^D4:3 r:1",
        vel=88, swing=False)
    s.mel("trk_br", b_b, 0,
        "C3:2 Eb3:2 | F3:2 Db3:2 | D3:2 F3:2 | E3:2 G3:2 "
        "| A3:2 F3:2 | Ab3:2 F3:2 | G3:2 E3:2 | F3:2 G3:2",
        vel=70, swing=False)
    s.comp_section("trk_ep", b_b, 8, vel=60, lo=48, hi=68, style="latin")
    s.bass_section("trk_bs", b_b, 8, vel=92, lo=40, hi=53, style="latin")
    s.drums_section("trk_dr", b_b, 8, vel=52, style="latin", fill_last=True)

    # Baritone Sax Solo (16 bars: French Horn OUT for warm deep baritone feature)
    s.mel("trk_br", b_solo, 0,
        "r:0.5 >E3:0.5 G3:1 F3:0.5 E3:0.5 D3:1 | B2:0.5 D3:0.5 E3:0.5 G3:0.5 F#3:1 E3:1 | >F3:0.5 E3:0.5 D3:0.5 C3:0.5 A2:1 C3:1 | ^E3:2.5 r:1.5 "
        "| r:0.5 A3:0.5 G3:0.5 F3:0.5 E3:0.5 D3:0.5 C3:1 | B2:0.5 D3:0.5 F#3:0.5 A3:0.5 G#3:1 F#3:1 | >F3:0.5 G3:0.5 A3:0.5 B3:0.5 A3:0.5 G3:0.5 F3:0.5 E3:0.5 | ^E3:2.5 r:1.5 "
        "| r:0.5 >Eb3:0.5 G3:0.5 Bb3:0.5 Ab3:0.5 G3:0.5 F3:1 | F3:0.5 Ab3:0.5 C4:0.5 Bb3:0.5 Ab3:1 F3:1 | >G3:0.5 A3:0.5 C4:0.5 Bb3:0.5 A3:1 E3:1 | E3:0.5 G3:0.5 Bb3:1 ^A3:1.5 r:0.5 "
        "| >A3:0.5 G3:0.5 F3:0.5 E3:0.5 D3:0.5 C3:0.5 A2:1 | Ab2:0.5 C3:0.5 Eb3:0.5 G3:0.5 F3:1 Eb3:1 | >E3:0.5 G3:0.5 B3:0.5 A3:0.5 G3:0.5 F#3:0.5 E3:1 | ^D3:2.5 r:1.5",
        vel=90, swing=False)
    s.comp_section("trk_ep", b_solo, 16, vel=58, lo=48, hi=68, style="latin")
    s.bass_section("trk_bs", b_solo, 16, vel=92, lo=40, hi=53, style="latin")
    s.drums_section("trk_dr", b_solo, 16, vel=52, style="latin", fill_last=True)

    # Bass & Drums Tumbao Breakdown (8 bars: 2 tracks)
    s.bass_section("trk_bs", b_brk, 8, vel=96, lo=40, hi=55, style="latin")
    s.drums_section("trk_dr", b_brk, 8, vel=48, style="latin", sparse=True, fill_last=True)

    # Out Head A3 (8 bars: Displaced theme + Baritone harmonized countermelody)
    s.mel("trk_fh", b_out, 0,
        "r:1 >E4:1 ^G4:1 F4:1 | r:0.5 E4:0.5 B3:1 A3:1 B3:1 | >C4:2 ^G3:1.5 r:0.5 | r:0.5 E4:1.5 F4:1 D4:1 "
        "| r:1 >E4:1 ^G4:1 F4:1 | E4:0.5 F4:0.5 B3:1 A3:1 B3:1 | >C4:1.5 D4:1 E4:1.5 | ^C4:3 r:1",
        vel=88, swing=False)
    s.mel("trk_br", b_out, 0,
        "A3:1.5 G3:1 E3:1.5 | G3:1.5 F#3:1 D3:1.5 | E3:1.5 D3:1 C3:1.5 | B2:1.5 D3:1 G3:1.5 "
        "| A3:1.5 G3:1 F3:1.5 | G3:1.5 E3:1 C#3:1.5 | D3:1.5 F3:1 G3:1.5 | E3:2.5 r:1.5",
        vel=72, swing=False)
    s.comp_section("trk_ep", b_out, 8, vel=60, lo=48, hi=68, style="latin")
    s.bass_section("trk_bs", b_out, 8, vel=92, lo=40, hi=53, style="latin")
    s.drums_section("trk_dr", b_out, 8, vel=52, style="latin")

    # Coda (10 bars: French Horn + Rhodes + Bass, 3 tracks)
    s.mel("trk_fh", b_coda, 0,
        "r:0.5 E4:1 G4:1 F4:1.5 | E4:1 B3:1 A3:1 B3:1 | ^C4:3 r:1 | r:1 E4:1.5 D4:1.5 "
        "| ^C4:3 r:1 | r:1 D4:1.5 B3:1.5 | r:0.5 E4:1 G4:1 F4:1.5 | ^E4:3 r:1 | ^C4:4 | r:4",
        vel=70, swing=False)
    s.comp_section("trk_ep", b_coda, 10, vel=48, lo=48, hi=68, style="latin", sparse=True)
    s.bass_section("trk_bs", b_coda, 10, vel=82, lo=40, hi=53, style="latin")

    s.export(out_dir, "amber_gymnopedie_c.mid")


if __name__ == "__main__":
    base = "/workspace/juniper-weekly/2026-12-21-amber-gymnopedie"
    build_draft_a(os.path.join(base, "draft-a"))
    build_draft_b(os.path.join(base, "draft-b"))
    build_draft_c(os.path.join(base, "draft-c"))
