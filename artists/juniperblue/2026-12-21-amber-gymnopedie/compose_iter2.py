#!/usr/bin/env python3
"""
Amber Gymnopedie — Iteration 2 (Form, Harmony & Reharmonization)
Artist: Juniper Blue | Source Classic: Erik Satie - Gymnopedie No. 1 (1888, PD)
Date: 2026-12-22

Upgrades over Iteration 1 (draft-b):
1. Distinct reharmonization for every A section (A1 Satie pendulum -> A2 chromatic descending
   bass & tritone subs -> A3 Bb2 tonic pedal point & vi11-II13 turnaround -> Out A4 peak
   reharmonization with deceptive cadence into a tightened 4-bar triple-turnaround Out Tag ->
   Coda returning to Satie's pendulum with Bill Evans Ebm(maj9) -> Bb6/9 resolution).
2. Deepened Bridge B: Gbmaj7#11 -> B13#11 -> Fm11 -> Bb13/Bb7alt -> Ebmaj9 ->
   Ebm(maj9)/Ab13 -> Dm9/Db9#11 -> Cm9/F7alt.
3. True voice-leading Rhodes comping engine: Bill Evans rootless Type A/B + quartal voicings,
   minimum-displacement voice leading with common-tone retention, phrase-aware comping rhythms,
   and inner-voice chromatic/diatonic motion within held bars.
4. Upgraded upright bass: slash-chord & Bb2 pedal-point support (all pedals >= E2),
   stepwise scalar/chordal walking lines connecting smoothly to each target root.
5. Tightened form: 84 bars @ 168 BPM (120.0 s notes, ~123 s rendered), eliminating redundant
   8-bar Out Tag repeat and silent final bar.
"""
import json, math, os, random, struct

PPQ = 480
NOTE_MAP = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}

def nn(s):
    base = NOTE_MAP[s[0].upper()]
    i = 1
    while i < len(s) and s[i] in '#b':
        base += 1 if s[i] == '#' else -1
        i += 1
    octv = int(s[i:])
    return (octv + 1) * 12 + base

# Rich Bill Evans rootless Type A (3-up), Type B (7-up), and quartal voicings
VOICINGS = {
    'maj9':     [[4, 7, 11, 14], [11, 14, 16, 19], [4, 9, 11, 14]],
    'maj7#11':  [[4, 6, 11, 14], [11, 14, 16, 18], [6, 11, 14, 16]],
    'maj13':    [[4, 9, 11, 14], [11, 14, 16, 21], [4, 7, 9, 14]],
    '6/9':      [[4, 9, 14, 19], [9, 14, 16, 19],  [4, 7, 9, 14]],
    'm9':       [[3, 7, 10, 14], [10, 14, 15, 19], [3, 5, 10, 14]],
    'm11':      [[3, 7, 10, 17], [10, 14, 15, 17], [5, 10, 14, 15]],
    'm(maj9)':  [[3, 7, 11, 14], [11, 14, 15, 19], [3, 9, 11, 14]],
    'm7b5':     [[3, 6, 10, 14], [10, 12, 15, 18], [6, 10, 14, 15]],
    '13':       [[4, 9, 10, 14], [10, 14, 16, 21], [4, 10, 14, 21]],
    '13b9':     [[4, 9, 10, 13], [10, 13, 16, 21]],
    '13sus':    [[5, 9, 10, 14], [10, 14, 17, 21]],
    '9#11':     [[4, 6, 10, 14], [10, 14, 16, 18]],
    '13#11':    [[4, 6, 10, 14], [10, 14, 18, 21]],
    '7b9':      [[4, 7, 10, 13], [10, 13, 16, 19]],
    '7b13':     [[4, 8, 10, 14], [10, 14, 16, 20]],
    '7alt':     [[4, 8, 10, 15], [10, 13, 16, 20], [4, 8, 10, 13]],
    'dim7':     [[3, 6, 9, 12],  [6, 9, 12, 15]],
}

SCALES = {
    'maj9':     [0, 2, 4, 7, 9, 11],
    'maj7#11':  [0, 2, 4, 6, 7, 9, 11],
    'maj13':    [0, 2, 4, 7, 9, 11],
    '6/9':      [0, 2, 4, 7, 9],
    'm9':       [0, 2, 3, 5, 7, 9, 10],
    'm11':      [0, 2, 3, 5, 7, 9, 10],
    'm(maj9)':  [0, 2, 3, 5, 7, 9, 11],
    'm7b5':     [0, 2, 3, 5, 6, 8, 10],
    '13':       [0, 2, 4, 5, 7, 9, 10],
    '13b9':     [0, 1, 3, 4, 6, 7, 9, 10],
    '13sus':    [0, 2, 5, 7, 9, 10],
    '9#11':     [0, 2, 4, 6, 7, 9, 10],
    '13#11':    [0, 2, 4, 6, 7, 9, 10],
    '7b9':      [0, 1, 4, 5, 7, 8, 10],
    '7b13':     [0, 2, 4, 5, 8, 10],
    '7alt':     [0, 1, 3, 4, 6, 8, 10],
    'dim7':     [0, 2, 3, 5, 6, 8, 9, 11],
}

def parse_pc(tok):
    pc = NOTE_MAP[tok[0].upper()]
    i = 1
    while i < len(tok) and tok[i] in '#b':
        pc = (pc + (1 if tok[i] == '#' else -1)) % 12
        i += 1
    return pc, i

def parse_chord(sym):
    """Parse chord with optional slash bass, e.g. 'Ebmaj9/Bb', 'Ebm(maj9)', 'Db9#11'."""
    if '/' in sym and not sym.endswith('6/9'):
        main, bass_str = sym.split('/', 1)
        bass_pc, _ = parse_pc(bass_str)
    else:
        main = sym
        bass_pc = None
    root, i = parse_pc(main)
    q = main[i:]
    if q == 'm7': q = 'm9'
    if q == '7': q = '13'
    if q not in VOICINGS:
        raise ValueError(f"Unknown chord quality: {sym} ({q})")
    return {'root': root, 'bass': root if bass_pc is None else bass_pc, 'q': q, 'sym': sym, 'is_slash': bass_pc is not None}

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
    def __init__(self, proj_id, name, key_name, bpm, num=4, den=4, swing=0.60, seed=202, style="", form=""):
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

    def mel(self, tid, bar0, beat_off, text, vel=84, legato=0.92, contour=1.3, shift=0, swing=True):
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

    def pick_voicing(self, chord, prev=None, lo=48, hi=68):
        """True minimum-displacement voice-leading across all inversions and rootless forms."""
        cands = []
        for form in VOICINGS[chord['q']]:
            # Generate root-position form + all inversions
            inv_forms = []
            f_cur = sorted(form)
            for _ in range(len(f_cur)):
                inv_forms.append(list(f_cur))
                f_cur = sorted(f_cur[1:] + [f_cur[0] + 12])
            for inv in inv_forms:
                for octv in range(2, 6):
                    base = chord['root'] + 12 * octv
                    vs = [base + iv for iv in inv]
                    # Keep spread reasonable (<= 16 semitones) and strictly inside [lo, hi]
                    if min(vs) >= lo and max(vs) <= hi and (max(vs) - min(vs)) <= 16:
                        cands.append(sorted(vs))
        if not cands:
            form = VOICINGS[chord['q']][0]
            base = chord['root'] + 12 * 3
            vs = [base + iv for iv in form]
            while max(vs) > hi and min(vs) - 12 >= lo - 4:
                vs = [x - 12 for x in vs]
            cands = [sorted(vs)]

        # Deduplicate
        seen = set()
        uniq = []
        for c in cands:
            t = tuple(c)
            if t not in seen:
                seen.add(t)
                uniq.append(c)

        center = (lo + hi) * 0.5
        if prev:
            ps = sorted(prev)
            def cost(v):
                diffs = [abs(a - b) for a, b in zip(v, ps)]
                total = sum(diffs)
                max_jump = max(diffs)
                common = sum(1 for d in diffs if d == 0)
                # Penalize big voice jumps (> 3 st) and drift away from warm center
                center_pen = abs((sum(v) / len(v)) - center) * 0.25
                return total + max(0, max_jump - 3) * 2.5 - common * 0.8 + center_pen
            uniq.sort(key=cost)
        else:
            uniq.sort(key=lambda v: abs((sum(v) / len(v)) - center))
        return uniq[0]

    def inner_voice_shift(self, voicing, chord, lo=48, hi=68):
        """Subtle Bill Evans inner-voice motion on a repeated hit within a bar."""
        v = list(voicing)
        q = chord['q']
        r = chord['root']
        # Shift an upper or inner voice by 1-2 semitones to a valid color tone
        # e.g., maj9: M7->6 (-2) or 9->1 (-2); 13: 13->b13 (-1); m9: 9->11 (+3) or 7->6 (-1)
        for idx in (len(v) - 1, len(v) - 2, 1):
            iv = (v[idx] - r) % 12
            delta = 0
            if q in ('maj9', 'maj7#11', 'maj13') and iv == 11:
                delta = -2  # M7 -> 6 (13)
            elif q in ('maj9', '6/9') and iv == 2:
                delta = -2  # 9 -> root
            elif q in ('13', '13#11') and iv == 9:
                delta = -1  # 13 -> b13
            elif q in ('13', '9#11') and iv == 2:
                delta = -1  # 9 -> b9
            elif q in ('m9', 'm11') and iv == 10:
                delta = -1  # b7 -> 6 (Dorian!)
            elif q == 'm(maj9)' and iv == 11:
                delta = -1  # M7 -> b7 (classic line cliche!)
            if delta != 0:
                np = v[idx] + delta
                if lo <= np <= hi and np not in v:
                    v[idx] = np
                    return sorted(v)
        return v

    def comp_section(self, tid, bar0, nbars, vel=56, lo=48, hi=68, sparse=False, hold_last=False, prev_voicing=None):
        """Phrase-aware swing comping with smooth voice-leading and inner-voice motion."""
        prev = prev_voicing
        for rel_b in range(nbars):
            b = bar0 + rel_b
            chords = self.bars[b]
            phrase_pos = rel_b % 4  # 0,1 = melody active; 2,3 = breathing/answering
            for idx, (off, ch) in enumerate(chords):
                span = (chords[idx + 1][0] - off) if idx + 1 < len(chords) else (self.bpb - off)
                st = b * self.bpb + off
                v = self.pick_voicing(ch, prev, lo=lo, hi=hi)
                prev = v

                if hold_last and rel_b == nbars - 1 and idx == len(chords) - 1:
                    hits = [(0.0, 3.85)]
                elif span < 3.0:
                    hits = [(0.0, span * 0.78)] if sparse else [(0.0, span * 0.70), (span - 0.5, 0.45)] if phrase_pos == 3 and idx == len(chords) - 1 else [(0.0, span * 0.75)]
                elif sparse:
                    if phrase_pos in (0, 2):
                        hits = [(0.0, 2.2), (2.5, 1.1)]
                    else:
                        hits = [(0.0, 1.8), (2.5, 1.2)]
                else:
                    # Phrase-aware comping: calmer on phrase start, syncopated answer on bars 3-4
                    if phrase_pos == 0:
                        hits = [(0.0, 1.35), (2.5, 1.15)]
                    elif phrase_pos == 1:
                        hits = [(0.5, 1.10), (2.5, 1.20)]
                    elif phrase_pos == 2:
                        hits = [(0.0, 0.85), (1.5, 0.95), (3.5, 0.48)]
                    else:
                        hits = [(0.0, 1.25), (2.0, 0.70), (3.5, 0.48)]

                for hi_idx, (h_off, h_dur) in enumerate(hits):
                    if h_off < span - 0.08:
                        actual_dur = min(h_dur, span - h_off + 0.25)
                        # Apply subtle inner-voice motion on the second hit of a 4-beat bar
                        cur_v = self.inner_voice_shift(v, ch, lo=lo, hi=hi) if (hi_idx == 1 and span >= 3.5) else v
                        for ni, pitch in enumerate(cur_v):
                            # Voice top note slightly warmer/clearer; keep inner voices lush
                            boost = 4 if ni == len(cur_v) - 1 else (0 if ni > 0 else -2)
                            self.add_note(tid, st + h_off, actual_dur, pitch, vel + boost + self.R.uniform(-3.5, 3.5), swing=True)
        return prev

    def guitar_shells(self, tid, bar0, nbars, vel=60, lo=50, hi=66):
        """Jim Hall / Freddie Green sparse 2-note guide-tone shells (3rd & 7th) for Trombone Solo."""
        prev = None
        for rel_b in range(nbars):
            b = bar0 + rel_b
            chords = self.bars[b]
            for idx, (off, ch) in enumerate(chords):
                span = (chords[idx + 1][0] - off) if idx + 1 < len(chords) else (self.bpb - off)
                st = b * self.bpb + off
                # Extract 3rd and 7th intervals
                q = ch['q']
                third = 3 if q.startswith('m') or q == 'dim7' else (5 if q == '13sus' else 4)
                seventh = 11 if 'maj' in q else (9 if q in ('6/9', 'dim7') else 10)
                cands = []
                for o3 in range(3, 6):
                    p3 = ch['root'] + third + 12 * (o3 - 1)
                    for o7 in range(3, 6):
                        p7 = ch['root'] + seventh + 12 * (o7 - 1)
                        pair = sorted([p3, p7])
                        if lo <= pair[0] and pair[1] <= hi and 3 <= (pair[1] - pair[0]) <= 10:
                            cands.append(pair)
                if not cands:
                    cands = [[54, 60]]
                if prev:
                    cands.sort(key=lambda pr: abs(pr[0] - prev[0]) + abs(pr[1] - prev[1]))
                else:
                    cands.sort(key=lambda pr: abs((pr[0] + pr[1]) / 2 - 58))
                pair = cands[0]
                prev = pair
                if span >= 3.5:
                    hits = [(1.5, 0.85), (3.0, 0.75)] if rel_b % 2 == 0 else [(0.5, 0.90), (2.5, 1.0)]
                else:
                    hits = [(0.0, span * 0.65)]
                for h_off, h_dur in hits:
                    for p in pair:
                        self.add_note(tid, st + h_off, h_dur, p, vel + self.R.uniform(-4, 4), swing=True)

    def bass_section(self, tid, bar0, nbars, vel=90, lo=40, hi=53, style="walk4", hold_last=False):
        """Warm upright bass in E2 (40) - F3 (53): slash chords, Bb2 pedals (>= E2), smooth walking lines."""
        prev = 46  # Bb2

        def near(pc, ref):
            cands = [pc + 12 * o for o in range(2, 6) if lo <= pc + 12 * o <= hi]
            if not cands:
                cands = [pc + 12 * 3]
            return min(cands, key=lambda x: abs(x - ref))

        def scale_pitches(ch):
            pcs = set((ch['root'] + iv) % 12 for iv in SCALES[ch['q']])
            return [p for p in range(lo, hi + 1) if (p % 12) in pcs]

        for rel_b in range(nbars):
            b = bar0 + rel_b
            chords = self.bars[b]
            next_bar_ch = self.bars[b + 1][0][1] if b + 1 < len(self.bars) else chords[0][1]
            for idx, (off, ch) in enumerate(chords):
                span = (chords[idx + 1][0] - off) if idx + 1 < len(chords) else (self.bpb - off)
                nxt_ch = chords[idx + 1][1] if idx + 1 < len(chords) else next_bar_ch
                st = b * self.bpb + off
                r = near(ch['bass'], prev)
                tgt = near(nxt_ch['bass'], r)
                fifth = r + 7 if r + 7 <= hi else r - 5
                third_iv = 3 if ch['q'].startswith('m') or ch['q'] == 'dim7' else 4
                third = near((ch['root'] + third_iv) % 12, r)

                # Chromatic approach to next bass root from half-step below or above
                cand_app = [tgt - 1, tgt + 1]
                cand_app = [a for a in cand_app if lo <= a <= hi and a != r]
                approach = min(cand_app, key=lambda a: abs(a - (r + tgt) / 2)) if cand_app else fifth

                if hold_last and rel_b == nbars - 1 and idx == len(chords) - 1:
                    self.add_note(tid, st, 3.85, r, vel + 3)
                    prev = r
                elif style == "pedal":
                    # Resonant Bb2 pedal (MIDI 46 >= E2) with gentle fifth/neighbor pulse
                    self.add_note(tid, st, 1.85, r, vel + 4 + self.R.uniform(-3, 3))
                    self.add_note(tid, st + 2.0, 1.45, r, vel - 3 + self.R.uniform(-3, 3))
                    if rel_b % 2 == 1:
                        self.add_note(tid, st + 3.5, 0.45, r + 2 if r + 2 <= hi else r - 2, vel - 9)
                    prev = r
                elif style == "two_feel":
                    if span >= 3.5:
                        self.add_note(tid, st, 1.85, r, vel + 4 + self.R.uniform(-3, 3))
                        mid = r if ch['is_slash'] else fifth
                        self.add_note(tid, st + 2.0, 1.45, mid, vel - 2 + self.R.uniform(-3, 3))
                        if b % 2 == 1:
                            self.add_note(tid, st + 3.5, 0.45, approach, vel - 8 + self.R.uniform(-3, 3))
                        prev = mid
                    else:
                        self.add_note(tid, st, span * 0.90, r, vel + 3 + self.R.uniform(-3, 3))
                        prev = r
                elif style == "walk4":
                    if span >= 3.5:
                        # Smooth stepwise/scalar walking line connecting r -> approach -> tgt
                        sp = scale_pitches(ch)
                        # Pick beat 2 & beat 3 smoothly bridging r to approach
                        if r == approach:
                            b2 = third
                            b3 = fifth
                        else:
                            direction = 1 if approach > r else -1
                            # Find scale notes strictly between r and approach, or step smoothly
                            between = [p for p in sp if (r < p < approach if direction > 0 else approach < p < r)]
                            if direction < 0:
                                between.reverse()
                            if len(between) >= 2:
                                b2, b3 = between[0], between[1]
                            elif len(between) == 1:
                                b2 = between[0]
                                b3 = fifth if abs(fifth - approach) <= 4 and fifth != b2 else (third if third != b2 else b2 + direction)
                            else:
                                # Close target (e.g. half-step or whole-step away): arch up or down then approach
                                b2 = third if third != r else fifth
                                b3 = fifth if fifth != b2 and abs(fifth - approach) <= 5 else (b2 + direction * 2 if lo <= b2 + direction * 2 <= hi else b2 - direction * 2)
                        b2 = max(lo, min(hi, b2))
                        b3 = max(lo, min(hi, b3))
                        line = [r, b2, b3, approach]
                        for bi, p in enumerate(line):
                            acc = 5 if bi == 0 else (2 if bi == 2 else -2)
                            self.add_note(tid, st + bi, 0.92, p, vel + acc + self.R.uniform(-3, 3))
                        prev = approach
                    else:
                        # 2-beat bar: root + smooth chromatic approach to next chord
                        self.add_note(tid, st, 0.92, r, vel + 4 + self.R.uniform(-3, 3))
                        self.add_note(tid, st + 1.0, 0.92, approach, vel - 1 + self.R.uniform(-3, 3))
                        prev = approach

    def drums_section(self, tid, bar0, nbars, vel=50, sparse=False, fill_last=False):
        for rel_b in range(nbars):
            b = bar0 + rel_b
            st = b * self.bpb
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
                self.add_note(tid, st, 0.25, 36, vel + 4 + self.R.uniform(-3, 3))
                self.add_note(tid, st + 2.0, 0.25, 36, vel - 2 + self.R.uniform(-3, 3))
                if b % 2 == 1:
                    self.add_note(tid, st + 2.5, 0.15, 38, vel - 14 + self.R.uniform(-4, 4))

            if fill_last and rel_b == nbars - 1:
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
            "revision": 2,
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
                    "sourceClassic": "Erik Satie - Gymnopedie No. 1 (1888, public domain)",
                    "iteration": 2,
                },
                "sections": self.sections
            }
        }
        with open(os.path.join(out_dir, "project.json"), "w") as f:
            json.dump(proj, f, separators=(",", ":"))
        write_midi(os.path.join(out_dir, midi_name), self.bpm, self.num, self.den, self.tracks, self.programs)
        dur_sec = (len(self.bars) * self.bpb) * 60.0 / self.bpm
        print(f"Exported {out_dir}: {len(all_notes)} notes, {len(self.bars)} bars, ~{dur_sec:.1f}s")


def build_iter2(out_dir):
    s = SongBuilder(
        proj_id="juniper_20261221_amber_gymnopedie",
        name="Amber Gymnopedie",
        key_name="Bb major", bpm=168, num=4, den=4, swing=0.60, seed=202,
        style="medium-up 4/4 cool swing",
        form="intro-A1(pendulum)-A2(chromatic)-B(lydian/backdoor)-A3(pedal)-guitar solo AB-trombone solo-breakdown-out A4(deceptive)-tag(4b)-coda"
    )
    s.add_track("trk_tb", "Trombone",      0, 57, "#4fc3f7", volume=80, pan=56, role="lead", lay=5, jit=5)
    s.add_track("trk_gt", "Jazz Guitar",   1, 26, "#ffb74d", volume=74, pan=84, lay=2, jit=4)
    s.add_track("trk_ep", "Rhodes EP",     2,  4, "#81c784", volume=64, pan=42, lay=0, jit=5)
    s.add_track("trk_bs", "Upright Bass",  3, 32, "#e57373", volume=90, pan=64, lay=-2, jit=4)
    s.add_track("trk_dr", "Jazz Kit",      9, 32, "#ba68c8", volume=96, pan=64, lay=0, jit=3)

    # Distinct, evolving jazz reharmonizations for each section
    Intro_bars = ["Ebmaj7#11", "Bbmaj9"]

    # A1: Honors Satie's iconic IVmaj7-Imaj7 pendulum in bars 1-4, then classic jazz turnaround
    A1_bars = [
        "Ebmaj7#11", "Bbmaj9", "Ebmaj9/Bb", [(0, "Bbmaj9"), (2, "F13sus")],
        "Ebmaj9", [(0, "Dm9"), (2, "G13b9")], [(0, "Cm9"), (2, "F13")], [(0, "Bbmaj9"), (2, "F7alt")],
    ]

    # A2: Descending chromatic bass (Eb -> D -> Db -> C -> F) + tritone sub (B7alt -> Bbmaj9) + V7/bVI launch into Bridge
    A2_bars = [
        "Ebmaj9", "Dm11", "Db9#11", [(0, "Cm9"), (2, "F13b9")],
        "Ebmaj7#11", [(0, "Dm9"), (2, "G7b13")], [(0, "Cm9"), (2, "B7alt")], [(0, "Bbmaj9"), (2, "Db13#11")],
    ]

    # Bridge B: Gb Lydian -> backdoor B13#11 -> Fm11 -> Bb13/Bb7alt -> Ebmaj9 -> Ebm(maj9) Ab13 -> chromatic turnaround
    B_bars = [
        "Gbmaj7#11", "B13#11", "Fm11", [(0, "Bb13"), (2, "Bb7alt")],
        "Ebmaj9", [(0, "Ebm(maj9)"), (2, "Ab13")], [(0, "Dm9"), (2, "Db9#11")], [(0, "Cm9"), (2, "F7alt")],
    ]

    # A3: Bb2 tonic pedal point (bars 1-4) -> Bill Evans vi11-II13-ii9-V13b9 turnaround (bars 5-8)
    A3_bars = [
        "Ebmaj9/Bb", "Bbmaj13", "Cm11/Bb", "Ebm(maj9)/Bb",
        "Ebmaj7#11", [(0, "Gm11"), (2, "C13")], [(0, "Cm9"), (2, "F13b9")], [(0, "Bbmaj9"), (2, "F7alt")],
    ]

    # Guitar Solo A: Active hard-bop / cool-swing changes with IV7 setup & minor-iv backdoor
    G1_bars = [
        "Ebmaj9", [(0, "Dm9"), (2, "G7alt")], [(0, "Cm9"), (2, "F13")], [(0, "Bbmaj9"), (2, "Bb7alt")],
        "Ebmaj7#11", [(0, "Ebm9"), (2, "Ab13")], [(0, "Dm9"), (2, "Db9#11")], [(0, "Cm9"), (2, "F7alt")],
    ]

    # Trombone Solo: Crisp pianoless quartet over chromatic descending changes
    Tbn_bars = [
        "Ebmaj9", "Dm11", "Db9#11", [(0, "Cm9"), (2, "F13b9")],
        "Ebmaj7#11", [(0, "Dm9"), (2, "G7alt")], [(0, "Cm9"), (2, "B7alt")], [(0, "Bbmaj9"), (2, "F7alt")],
    ]

    # Bass & Drums Pocket: Soulful walking outline with slash inversion
    Brk_bars = ["Ebmaj9", "Bbmaj9/D", "Cm9", "F13b9", "Dm9", "G7alt", "Cm9", "F7alt"]

    # Out Head A4: Peak reharmonization ending in deceptive Dm9->G7alt into 4-bar Out Tag
    Out_bars = [
        "Ebmaj7#11", [(0, "Dm9"), (2, "G7b13")], "Db9#11", [(0, "Cm9"), (2, "F13b9")],
        "Ebmaj9", [(0, "Gm11"), (2, "C13")], [(0, "Cm9"), (2, "F7alt")], [(0, "Dm9"), (2, "G7alt")],
    ]

    # Out Tag (tightened 4 bars): Descending chromatic triple turnaround
    Tag_bars = [
        [(0, "Cm9"), (2, "F13b9")],
        [(0, "Dm9"), (2, "Db9#11")],
        [(0, "Cm9"), (2, "B7alt")],
        [(0, "Bbmaj9"), (2, "F13sus")],
    ]

    # Coda (6 bars): Satie pendulum returns, bittersweet Ebm(maj9) sigh -> Bb6/9 -> Bbmaj9
    Coda_bars = ["Ebmaj7#11", "Bbmaj9", "Ebmaj7#11", "Ebm(maj9)", "Bb6/9", "Bbmaj9"]

    b_intro = s.add_section("Intro", Intro_bars, energy=0.30)
    b_a1    = s.add_section("Head A1", A1_bars, energy=0.56)
    b_a2    = s.add_section("Head A2", A2_bars, energy=0.68)
    b_b     = s.add_section("Bridge B", B_bars, energy=0.78)
    b_a3    = s.add_section("Head A3", A3_bars, energy=0.74)
    b_g1    = s.add_section("Guitar Solo A", G1_bars, energy=0.78)
    b_g2    = s.add_section("Guitar Solo B", B_bars, energy=0.86)
    b_tsol  = s.add_section("Trombone Solo", Tbn_bars, energy=0.84)
    b_brk   = s.add_section("Bass & Drums Pocket", Brk_bars, energy=0.36)
    b_out   = s.add_section("Out Head A4", Out_bars, energy=0.86)
    b_tag   = s.add_section("Out Tag", Tag_bars, energy=0.78)
    b_coda  = s.add_section("Coda", Coda_bars, energy=0.28)

    # Track Rhodes voice-leading continuity across adjacent sections
    ep_v = None

    # Intro (2 bars: Rhodes + Bass + sparse drums)
    ep_v = s.comp_section("trk_ep", b_intro, 2, vel=52, lo=48, hi=68, sparse=True, prev_voicing=ep_v)
    s.bass_section("trk_bs", b_intro, 2, vel=84, lo=40, hi=53, style="two_feel")
    s.drums_section("trk_dr", b_intro, 2, vel=46, sparse=True)

    # Head A1 (8 bars: Satie pendulum statement)
    s.mel("trk_tb", b_a1, 0,
        "r:0.5 >D4:1 ^F4:1 Eb4:1.5 | D4:1 A3:1 G3:1 A3:1 | >Bb3:2 ^F3:1.5 r:0.5 | r:1 D4:1.5 C4:1.5 "
        "| r:0.5 >D4:1 ^F4:1 Eb4:1.5 | D4:1 A3:1 G3:1 A3:1 | >Bb3:1.5 C4:1 D4:1.5 | ^Bb3:3 r:1",
        vel=84)
    s.mel("trk_gt", b_a1 + 3, 2.5, "F3:0.5 A3:0.5 C4:0.5", vel=66)
    s.mel("trk_gt", b_a1 + 7, 2.0, "D4:0.5 F4:0.5 Eb4:0.5 C4:0.5", vel=68)
    ep_v = s.comp_section("trk_ep", b_a1, 8, vel=54, lo=48, hi=68, sparse=True, prev_voicing=ep_v)
    s.bass_section("trk_bs", b_a1, 8, vel=88, lo=40, hi=53, style="two_feel")
    s.drums_section("trk_dr", b_a1, 8, vel=50, fill_last=True)

    # Head A2 (8 bars: Descending chromatic reharmonization + walking bass)
    s.mel("trk_tb", b_a2, 0,
        "r:0.5 ~C4:0.5 >D4:1 ^F4:1 Eb4:1 | D4:0.5 Eb4:0.5 D4:0.5 A3:0.5 G3:1 A3:1 | >Bb3:1.5 D4:0.5 ^F3:1.5 r:0.5 | r:0.5 D4:1 Eb4:1 C4:1.5 "
        "| r:0.5 >D4:1 ^F4:1 Eb4:0.5 F4:0.5 G4:0.5 | F4:0.5 D4:1 A3:0.5 G3:1 A3:1 | >Bb3:1 C4:1 D4:1 C4:1 | ^Bb3:3 r:1",
        vel=86)
    s.mel("trk_gt", b_a2, 0,
        "r:4 | r:4 | r:2 B3:1 C4:1 | Bb3:1.5 r:2.5 "
        "| r:4 | r:4 | r:2 F4:1 Eb4:1 | D4:1.5 F4:1 r:1.5",
        vel=68)
    ep_v = s.comp_section("trk_ep", b_a2, 8, vel=58, lo=48, hi=68, prev_voicing=ep_v)
    s.bass_section("trk_bs", b_a2, 8, vel=90, lo=40, hi=53, style="walk4")
    s.drums_section("trk_dr", b_a2, 8, vel=52, fill_last=True)

    # Bridge B (8 bars: Gb Lydian -> B13#11 -> Fm11 -> Bb7alt -> Ebmaj9 -> Ebm(maj9) Ab13 -> Dm9 Db9#11 -> Cm9 F7alt)
    s.mel("trk_tb", b_b, 0,
        "r:0.5 >Db4:1 Eb4:1 ^F4:1.5 | Eb4:1 Db4:1 B3:1 A3:1 | >C4:1.5 Eb4:1 F4:1.5 | ^D4:2.5 r:1.5 "
        "| r:0.5 >Eb4:1 F4:1 ^G4:1.5 | Gb4:1 F4:1 Eb4:1 Db4:1 | >D4:1 F4:1 E4:1 D4:1 | ^C4:3 r:1",
        vel=88)
    s.mel("trk_gt", b_b, 0,
        "Bb3:2 r:2 | A3:2 r:2 | C4:2 r:2 | F4:1.5 Eb4:0.5 D4:1 r:1 "
        "| G4:2 r:2 | F4:2 r:2 | E4:1.5 D4:0.5 B3:1 r:1 | Eb4:1.5 D4:0.5 C4:1 r:1",
        vel=64)
    ep_v = s.comp_section("trk_ep", b_b, 8, vel=60, lo=48, hi=68, prev_voicing=ep_v)
    s.bass_section("trk_bs", b_b, 8, vel=92, lo=40, hi=53, style="walk4")
    s.drums_section("trk_dr", b_b, 8, vel=54, fill_last=True)

    # Head A3 (8 bars: Bb2 pedal point bars 1-4 -> Gm11 C13 | Cm9 F13b9 bars 5-8)
    s.mel("trk_tb", b_a3, 0,
        "r:0.5 >D4:1 ^F4:1 Eb4:0.5 D4:0.5 C4:0.5 | D4:1 A3:1 G3:0.5 A3:0.5 Bb3:1 | >C4:1.5 Bb3:0.5 ^F3:1.5 r:0.5 | r:1 D4:1 Db4:1 C4:1 "
        "| r:0.5 >D4:1 ^F4:1 Eb4:1.5 | D4:0.5 C4:0.5 A3:1 G3:1 A3:1 | >Bb3:1 D4:1 C4:1 A3:1 | ^Bb3:3 r:1",
        vel=86)
    s.mel("trk_gt", b_a3, 0,
        "r:0.5 Bb3:1 D4:1 C4:1.5 | Bb3:1 F3:1 Eb3:1 F3:1 | G3:2 D3:1.5 r:0.5 | r:1 Bb3:1 Gb3:1 F3:1 "
        "| r:0.5 Bb3:1 D4:1 C4:1.5 | Bb3:1 F3:1 E3:1 G3:1 | G3:1 Bb3:1 A3:1 Gb3:1 | F3:3 r:1",
        vel=66)
    ep_v = s.comp_section("trk_ep", b_a3, 8, vel=58, lo=48, hi=68, prev_voicing=ep_v)
    # Bars 1-4 on Bb2 pedal, bars 5-8 release into walking bass!
    s.bass_section("trk_bs", b_a3, 4, vel=90, lo=40, hi=53, style="pedal")
    s.bass_section("trk_bs", b_a3 + 4, 4, vel=92, lo=40, hi=53, style="walk4")
    s.drums_section("trk_dr", b_a3, 8, vel=52, fill_last=True)

    # Guitar Solo A (8 bars: Trombone out; outlines G7alt, Bb7alt, Ebm9 Ab13, Db9#11)
    s.mel("trk_gt", b_g1, 0,
        "r:0.5 >D4:0.5 F4:1 Eb4:0.5 D4:0.5 C4:1 | A3:0.5 C4:0.5 F4:0.5 Eb4:0.5 B3:1 Ab3:1 | >G3:0.5 Bb3:0.5 D4:0.5 C4:0.5 A3:1 C4:1 | ^D4:1.5 r:0.5 Ab3:0.5 B3:0.5 D4:0.5 F4:0.5 "
        "| >G4:0.5 F4:0.5 Eb4:0.5 D4:0.5 C4:0.5 Bb3:0.5 G3:1 | Gb3:0.5 Bb3:0.5 Db4:0.5 F4:0.5 Eb4:1 C4:1 | >D4:0.5 F4:0.5 A4:0.5 G4:0.5 F4:0.5 Eb4:0.5 B3:0.5 G3:0.5 | ^C4:2.5 r:1.5",
        vel=86)
    ep_v = s.comp_section("trk_ep", b_g1, 8, vel=56, lo=48, hi=68, prev_voicing=ep_v)
    s.bass_section("trk_bs", b_g1, 8, vel=90, lo=40, hi=53, style="walk4")
    s.drums_section("trk_dr", b_g1, 8, vel=52, fill_last=True)

    # Guitar Solo B (8 bars: Bridge B + smooth voice-led Trombone guide-tone pads)
    s.mel("trk_gt", b_g2, 0,
        "r:0.5 >Db4:0.5 F4:0.5 Ab4:0.5 Gb4:0.5 F4:0.5 Eb4:1 | D#4:0.5 F#4:0.5 A4:0.5 G#4:0.5 F#4:1 D#4:1 | >Eb4:0.5 F4:0.5 Ab4:0.5 G4:0.5 F4:1 C4:1 | D4:0.5 F4:0.5 Ab4:0.5 Gb4:0.5 ^E4:1.5 r:0.5 "
        "| >G4:0.5 F4:0.5 Eb4:0.5 D4:0.5 C4:0.5 Bb3:0.5 G3:1 | Gb3:0.5 Bb3:0.5 D4:0.5 F4:0.5 Eb4:1 C4:1 | >D4:0.5 F4:0.5 A4:0.5 G4:0.5 F4:0.5 Eb4:0.5 B3:1 | ^C4:2.5 r:1.5",
        vel=90)
    # Chromatically voice-led Trombone guide-tone background (Bb3 -> A3 -> Ab3 -> G3 -> G3 -> Gb3 -> F3 -> Eb3)
    s.mel("trk_tb", b_g2, 0,
        "Bb3:3.5 r:0.5 | A3:3.5 r:0.5 | Ab3:3.5 r:0.5 | G3:1.5 Ab3:2 r:0.5 "
        "| G3:3.5 r:0.5 | Gb3:1.5 F3:2 r:0.5 | F3:1.5 F3:2 r:0.5 | Eb3:3.5 r:0.5",
        vel=62)
    ep_v = s.comp_section("trk_ep", b_g2, 8, vel=60, lo=48, hi=68, prev_voicing=ep_v)
    s.bass_section("trk_bs", b_g2, 8, vel=92, lo=40, hi=53, style="walk4")
    s.drums_section("trk_dr", b_g2, 8, vel=54, fill_last=True)

    # Trombone Solo (8 bars: Rhodes OUT; Guitar plays voice-led 2-note shells!)
    s.mel("trk_tb", b_tsol, 0,
        "r:0.5 >D4:0.5 F4:1 Eb4:0.5 D4:0.5 C4:1 | D4:0.5 A3:0.5 G3:0.5 A3:0.5 C4:1 D4:1 | >B3:0.5 Eb4:0.5 F4:0.5 G4:0.5 F4:1 Eb4:1 | ^D4:2 r:2 "
        "| r:0.5 >D4:0.5 F4:1 Eb4:0.5 D4:0.5 C4:1 | D4:0.5 A3:0.5 G3:0.5 A3:0.5 B3:1 Ab3:1 | >G3:0.5 Bb3:0.5 D4:0.5 C4:0.5 B3:0.5 A3:0.5 F#3:1 | ^D4:2.5 r:1.5",
        vel=90)
    s.guitar_shells("trk_gt", b_tsol, 8, vel=62, lo=50, hi=66)
    s.bass_section("trk_bs", b_tsol, 8, vel=92, lo=40, hi=53, style="walk4")
    s.drums_section("trk_dr", b_tsol, 8, vel=54, fill_last=True)

    # Bass & Drums Pocket (8 bars: 2 tracks for stark textural contrast)
    s.bass_section("trk_bs", b_brk, 8, vel=96, lo=40, hi=55, style="walk4")
    s.drums_section("trk_dr", b_brk, 8, vel=48, sparse=True, fill_last=True)

    # Out Head A4 (8 bars: Peak reharmonization + Guitar countermelody + deceptive cadence)
    s.mel("trk_tb", b_out, 0,
        "r:1 >D4:1 ^F4:1 Eb4:1 | r:0.5 D4:0.5 A3:1 G3:1 A3:1 | >Bb3:2 ^F3:1.5 r:0.5 | r:0.5 D4:1.5 Eb4:1 C4:1 "
        "| r:1 >D4:1 ^F4:1 Eb4:1 | D4:0.5 Eb4:0.5 A3:1 G3:1 A3:1 | >Bb3:1.5 C4:1 D4:1.5 | ^C4:1.5 B3:1.5 r:1",
        vel=88)
    s.mel("trk_gt", b_out, 0,
        "G4:1.5 F4:1 D4:1.5 | F4:1.5 E4:1 B3:1.5 | Eb4:1.5 B3:1 G3:1.5 | A3:1.5 C4:1 Gb4:1.5 "
        "| G4:1.5 F4:1 Eb4:1.5 | F4:1.5 D4:1 E4:1.5 | Eb4:1.5 D4:1 C4:1.5 | F4:1.5 E4:1.5 r:1",
        vel=68)
    ep_v = s.comp_section("trk_ep", b_out, 8, vel=60, lo=48, hi=68, prev_voicing=ep_v)
    s.bass_section("trk_bs", b_out, 8, vel=92, lo=40, hi=53, style="walk4")
    s.drums_section("trk_dr", b_out, 8, vel=52, fill_last=True)

    # Out Tag (4 bars: Tightened triple-turnaround quoting Satie's opening arch twice)
    s.mel("trk_tb", b_tag, 0,
        "r:0.5 >D4:1 ^F4:1 Eb4:1.5 | D4:1 A3:1 G3:1 A3:1 "
        "| r:0.5 >D4:1 ^F4:1 Eb4:1.5 | D4:1 A3:1 G3:1 A3:1",
        vel=84)
    s.mel("trk_gt", b_tag, 0,
        "r:2 C4:1 Gb3:1 | r:2 B3:1 G3:1 "
        "| r:2 Eb4:1 C#4:1 | D4:2.5 r:1.5",
        vel=64)
    ep_v = s.comp_section("trk_ep", b_tag, 4, vel=56, lo=48, hi=68, prev_voicing=ep_v)
    s.bass_section("trk_bs", b_tag, 4, vel=90, lo=40, hi=53, style="walk4")
    s.drums_section("trk_dr", b_tag, 4, vel=48, sparse=True, fill_last=True)

    # Coda (6 bars: 3 tracks — Satie pendulum returns, bittersweet Ebm(maj9) -> Bb6/9 -> Bbmaj9)
    s.mel("trk_tb", b_coda, 0,
        "r:0.5 D4:1 F4:1 Eb4:1.5 | D4:1 A3:1 G3:1 A3:1 | >Bb3:2.5 F3:1.5 "
        "| r:0.5 D4:1.5 Db4:1 C4:1 | ^Bb3:3.5 r:0.5 | ^D4:3.8 r:0.2",
        vel=70)
    ep_v = s.comp_section("trk_ep", b_coda, 6, vel=48, lo=48, hi=68, sparse=True, hold_last=True, prev_voicing=ep_v)
    s.bass_section("trk_bs", b_coda, 6, vel=82, lo=40, hi=53, style="two_feel", hold_last=True)

    s.export(out_dir, "amber_gymnopedie.mid")


if __name__ == "__main__":
    build_iter2("/workspace/juniper-weekly/2026-12-21-amber-gymnopedie")
