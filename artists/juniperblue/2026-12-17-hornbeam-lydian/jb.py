# Juniper Blue 2026-12-17 toolkit: write a gbk project.json + .mid from hand-written heads, voice-led comping,
# walking/latin/gospel bass, groove drums and arc-shaped solos. Positions are in quarter-note beats from bar 1.
import json, random, re, math, os
import mido

PPQ = 480
PC = {'C':0,'C#':1,'Db':1,'D':2,'D#':3,'Eb':3,'E':4,'F':5,'F#':6,'Gb':6,'G':7,'G#':8,'Ab':8,'A':9,'A#':10,'Bb':10,'B':11,'Cb':11}

def nn(s):
    m = re.fullmatch(r'([A-G][b#]?)(-?\d)', s)
    if not m: raise ValueError('bad note ' + s)
    return PC[m.group(1)] + 12 * (int(m.group(2)) + 1)

# chord qualities: chord tones, tensions (for voicings) and scale
Q = {
 'maj7':   dict(ct=[0,4,7,11], sc=[0,2,4,7,9,11,5], v=[[4,7,11,14],[11,14,16,19],[4,9,11,14]]),
 'maj7#11':dict(ct=[0,4,7,11], sc=[0,2,4,6,7,9,11], v=[[4,6,11,14],[11,14,16,18],[6,11,14,16]]),
 '6/9':    dict(ct=[0,4,7,9],  sc=[0,2,4,7,9,11], v=[[4,9,14,19],[2,7,9,16],[4,7,9,14]]),
 'm7':     dict(ct=[0,3,7,10], sc=[0,2,3,5,7,9,10], v=[[3,7,10,14],[10,14,15,19],[5,10,15,19]]),
 'm9':     dict(ct=[0,3,7,10], sc=[0,2,3,5,7,9,10], v=[[3,7,10,14],[10,14,15,19]]),
 'm11':    dict(ct=[0,3,7,10], sc=[0,2,3,5,7,9,10], v=[[5,10,15,19],[3,7,10,14],[10,15,19,26],[3,10,14,17]]),
 'm6':     dict(ct=[0,3,7,9],  sc=[0,2,3,5,7,9,11], v=[[3,9,14,19],[9,14,15,19]]),
 'mM7':    dict(ct=[0,3,7,11], sc=[0,2,3,5,7,9,11], v=[[3,7,11,14],[11,14,15,19]]),
 'm7b5':   dict(ct=[0,3,6,10], sc=[0,2,3,5,6,8,10], v=[[3,6,10,14],[10,15,18,20],[0,6,10,15]]),
 '7':      dict(ct=[0,4,7,10], sc=[0,2,4,5,7,9,10], v=[[4,9,10,14],[10,14,16,21]]),
 '9':      dict(ct=[0,4,7,10], sc=[0,2,4,5,7,9,10], v=[[4,9,10,14],[10,14,16,21]]),
 '13':     dict(ct=[0,4,7,10], sc=[0,2,4,5,7,9,10], v=[[4,9,10,14],[10,14,16,21]]),
 '7#11':   dict(ct=[0,4,7,10], sc=[0,2,4,6,7,9,10], v=[[4,6,10,14],[10,14,16,18]]),
 '7#9':    dict(ct=[0,4,7,10], sc=[0,1,3,4,6,8,10], v=[[4,10,15,19],[10,15,16,20]]),
 '7alt':   dict(ct=[0,4,10],   sc=[0,1,3,4,6,8,10], v=[[4,8,10,15],[10,13,16,20],[4,10,13,20]]),
 '7b9':    dict(ct=[0,4,7,10], sc=[0,1,4,5,7,9,10], v=[[4,9,10,13],[10,13,16,21]]),
 '7sus':   dict(ct=[0,5,7,10], sc=[0,2,4,5,7,9,10], v=[[5,10,14,19],[10,14,17,21],[-2,5,10,14]]),
 'dim7':   dict(ct=[0,3,6,9],  sc=[0,2,3,5,6,8,9,11], v=[[3,6,9,12],[9,12,15,18]]),
}
ALIAS = {'':'maj7','maj':'maj7','M7':'maj7','m':'m7','-7':'m7','alt':'7alt','sus':'7sus','7sus4':'7sus','9sus':'7sus','13sus':'7sus','69':'6/9','6':'6/9','maj9':'maj7','min7':'m7'}

def chord(sym):
    m = re.fullmatch(r'([A-G][b#]?)([^/]*)(?:/([A-G][b#]?))?', sym)
    if not m: raise ValueError('bad chord ' + sym)
    q = ALIAS.get(m.group(2), m.group(2))
    if q not in Q: raise ValueError('unknown quality ' + sym)
    root = PC[m.group(1)]
    bass = PC[m.group(3)] if m.group(3) else root
    return dict(sym=sym, root=root, q=q, bass=bass, ct=[(root + i) % 12 for i in Q[q]['ct']], sc=[(root + i) % 12 for i in Q[q]['sc']])

def chart(s):
    """'Em11 | Em11 | B7sus B7alt | x2 repeats previous bar' -> list of bars, each a list of (beat_offset, chord) pairs."""
    bars = []
    for b in [x.strip() for x in s.split('|') if x.strip()]:
        toks = b.split()
        if re.fullmatch(r'x\d+', toks[-1]):
            n = int(toks[-1][1:]); toks = toks[:-1]
        else:
            n = 1
        cs = [chord(t) for t in toks]
        step = 4 / len(cs)
        bars += [[(i * step, c) for i, c in enumerate(cs)]] * n
    return bars


class Track:
    def __init__(s, name, program, channel, bank=0, vol=90, pan=64, role=None, lay=0, jit=6):
        s.name, s.program, s.channel, s.bank, s.vol, s.pan, s.role = name, program, channel, bank, vol, pan, role
        s.lay, s.jit = lay, jit
        s.notes = []


class Song:
    def __init__(s, name, bpm, key, swing=0.62, seed=1, beats_per_bar=4):
        s.name, s.bpm, s.key, s.swing = name, bpm, key, swing
        s.R = random.Random(seed)
        s.bpb = beats_per_bar
        s.tracks = {}
        s.sections = []
        s.bars = []        # per bar: list of (beat_offset, chord)
        s.descr = {}

    # ----- structure -----
    def track(s, key, *a, **k):
        s.tracks[key] = Track(*a, **k); return s.tracks[key]

    def section(s, name, chart_bars, energy=0.5, **tags):
        start = len(s.bars)
        s.sections.append(dict(name=name, startBar=start + 1, bars=len(chart_bars), energy=energy, **tags))
        s.bars += chart_bars
        return start  # 0-based bar index

    def sec(s, name):
        for x in s.sections:
            if x['name'] == name: return x
        raise KeyError(name)

    def chord_at(s, beat):
        b = int(beat // s.bpb); off = beat - b * s.bpb
        if b >= len(s.bars): b = len(s.bars) - 1; off = 3.99
        cur = s.bars[b][0][1]
        for o, c in s.bars[b]:
            if o <= off + 1e-6: cur = c
        return cur

    # ----- time -----
    def swung(s, beat):
        """Swing offbeat eighths; leave triplets and 16ths that aren't on the & alone."""
        i = math.floor(beat + 1e-9); f = beat - i
        if abs(f - 0.5) < 1e-6: return i + s.swing
        return beat

    def tick(s, beat, swing=True):
        return int(round((s.swung(beat) if swing else beat) * PPQ))

    def add(s, key, beat, dur, pitch, vel, swing=True, lay=None, jit=None):
        t = s.tracks[key]
        tk = s.tick(beat, swing) + (t.lay if lay is None else lay) + s.R.randint(-(t.jit if jit is None else jit), (t.jit if jit is None else jit))
        end = s.tick(beat + dur, swing)
        d = max(40, end - s.tick(beat, swing))
        t.notes.append(dict(tick=max(0, tk), duration=int(d), pitch=int(pitch), velocity=max(1, min(127, int(round(vel))))))

    # ----- melody -----
    def mel(s, key, bar, beat, text, vel=84, legato=0.94, contour=1.0, shift=0, swing=True):
        """Tokens: PITCH:DUR, r:DUR, prefix > accent, ~ ghost, ^ tenuto (full length). DUR in beats, may be a/b.
        '|' are visual only. bar is 1-based. Returns the end position in beats."""
        pos = (bar - 1) * s.bpb + beat
        toks = text.replace('|', ' ').split()
        evs = []
        for t in toks:
            acc = ghost = ten = False
            while t[0] in '>~^':
                acc |= t[0] == '>'; ghost |= t[0] == '~'; ten |= t[0] == '^'; t = t[1:]
            p, d = t.split(':')
            if '/' in d: a, b = d.split('/'); d = float(a) / float(b)
            else: d = float(d)
            if p != 'r': evs.append((pos, nn(p) + shift, d, acc, ghost, ten))
            pos += d
        if evs:
            ps = [e[1] for e in evs]; mean = sum(ps) / len(ps)
            for (b, p, d, acc, ghost, ten) in evs:
                v = vel + contour * 1.1 * (p - mean) + (10 if acc else 0) - (16 if ghost else 0) + (3 if d >= 1.5 else 0) + s.R.uniform(-3, 3)
                dd = d if ten else (d * legato if d < 1.5 else d - 0.12)
                s.add(key, b, dd, p, v, swing=swing)
        return pos

    # ----- harmony helpers -----
    def voicing(s, c, prev=None, lo=55, hi=71, kind=None):
        cands = []
        forms = Q[c['q']]['v'] if kind is None else [Q[c['q']]['v'][kind % len(Q[c['q']]['v'])]]
        for form in forms:
            for octv in range(2, 7):
                base = c['root'] + 12 * octv
                vs = [base + i for i in form]
                if min(vs) >= lo and max(vs) <= hi: cands.append(vs)
        if not cands:
            form = forms[0]
            base = c['root'] + 12 * ((lo - c['root']) // 12 + 1)
            vs = [base + i for i in form]
            while min(vs) - 12 >= lo and max(vs) > hi: vs = [x - 12 for x in vs]
            cands = [vs]
        if prev:
            cands.sort(key=lambda v: sum(abs(a - b) for a, b in zip(sorted(v), sorted(prev))) + s.R.random() * 0.5)
        else:
            s.R.shuffle(cands)
        return cands[0]

    def lead_busy(s, key, beat0, beat1):
        """Fraction of [beat0,beat1) during which the lead track has a note sounding or starting."""
        if key not in s.tracks: return 0
        t0, t1 = beat0 * PPQ, beat1 * PPQ; cov = 0
        for n in s.tracks[key].notes:
            a, b = n['tick'], n['tick'] + n['duration']
            ov = min(b, t1) - max(a, t0)
            if ov > 0: cov += ov
        return min(1, cov / (t1 - t0))

    def onsets(s, key, beat0, beat1):
        if key not in s.tracks: return 0
        return sum(1 for n in s.tracks[key].notes if beat0 * PPQ <= n['tick'] < beat1 * PPQ)

    # ----- comping -----
    def comp(s, key, bar0, nbars, listen=(), vel=58, density=0.5, lo=55, hi=71, style='swing', top_boost=6):
        """Voice-led rootless comping that answers the lead: busy lead -> sparse/short, lead resting -> stabs and anticipations."""
        prev = getattr(s, '_prevv_' + key, None)
        for b in range(bar0, bar0 + nbars):
            for (off, c) in s.bars[b]:
                span = 4 / len(s.bars[b])
                st = b * 4 + off
                busy = max([s.onsets(l, st, st + span) / (span * 2) for l in listen] + [0])
                sus = max([s.lead_busy(l, st, st + span) for l in listen] + [0])
                v = s.voicing(c, prev, lo, hi); prev = v
                gap = busy < 0.25
                if style == 'swing':
                    if span >= 4:
                        pats = ([[(0, 1.5)], [(-0.5, 1.0)], [(1.5, 0.5)], [(0, 0.66), (2.5, 1.2)]] if not gap else
                                [[(0, 0.66), (1.5, 0.6), (3.5, 1.0)], [(-0.5, 0.9), (2.5, 0.5), (3, 0.9)], [(1, 0.5), (2.5, 1.2)], [(0, 0.66), (1.5, 2.0)], [(-0.5, 1.4), (2, 0.4), (3.5, 0.8)]])
                    else:
                        pats = ([[(0, 1.2)], [(-0.5, 1.2)]] if not gap else [[(0, 0.6), (1.5, 0.5)], [(-0.5, 1.0), (1, 0.5)], [(0.5, 1.2)]])
                    if not gap and s.R.random() > density + 0.2: pats = [[]]
                    if gap and s.R.random() < density * 0.3: pats = [p + [(2.75, 0.2)] for p in pats if p and p[-1][0] < 2.5] or pats
                elif style == 'held':
                    pats = [[(0, span - 0.1)]]
                elif style == 'ballad':
                    pats = [[(0, span - 0.2)], [(0, 1.4), (2.5, span - 2.6)]] if gap else [[(0, span - 0.1)]]
                pat = s.R.choice(pats)
                for (o, d) in pat:
                    bt = st + o
                    if bt < 0 or (o < 0 and b == bar0 and off == 0): continue   # never spill into the previous section
                    vv = vel + s.R.uniform(-6, 6) + (5 if o < 0 or (o % 1) else 0)
                    roll = 0
                    for i, p in enumerate(sorted(v)):
                        s.add(key, bt, d, p, vv + (top_boost if i == len(v) - 1 else 0) - (4 if i == 0 else 0), lay=s.tracks[key].lay + roll)
                        roll += s.R.choice([0, 0, 5, 9])
        setattr(s, '_prevv_' + key, prev)

    # ----- bass -----
    def walk(s, key, bar0, nbars, vel=88, lo=28, hi=50, feel='walk', ghosts=0.12):
        prev = getattr(s, '_prevb_' + key, None)
        def near(pc, ref, lo=lo, hi=hi):
            best = None
            for o in range(0, 9):
                p = pc + 12 * o
                if lo <= p <= hi and (best is None or abs(p - ref) < abs(best - ref)): best = p
            return best if best is not None else pc + 36
        for b in range(bar0, bar0 + nbars):
            nxt = s.bars[b + 1][0][1] if b + 1 < len(s.bars) else s.bars[b][0][1]
            for (off, c) in s.bars[b]:
                span = 4 / len(s.bars[b])
                st = b * 4 + off
                ref = prev if prev is not None else 36
                root = near(c['bass'], ref if s.R.random() < 0.7 else 38)
                if feel == 'two':
                    s.add(key, st, min(1.9, span - 0.05), root, vel + 2 + s.R.uniform(-3, 3))
                    if span >= 4:
                        fifth = near((c['root'] + 7) % 12, root) if c['q'] != 'm7b5' else near((c['root'] + 6) % 12, root)
                        if s.R.random() < 0.3:
                            s.add(key, st + 2, 1.4, fifth, vel - 4 + s.R.uniform(-3, 3))
                            s.add(key, st + 3.5, 0.45, near((nxt['bass'] + s.R.choice([1, -1])) % 12, fifth), vel - 8)
                        else:
                            s.add(key, st + 2, 1.9, fifth, vel - 3 + s.R.uniform(-3, 3))
                    prev = root
                    continue
                # walking: beats
                nb = int(round(span))
                tgt_c = nxt if (off + span >= 3.99) else s.bars[b][[o for o, _ in s.bars[b]].index(off) + 1][1]
                tgt = near(tgt_c['bass'], root)
                line = [root]
                cur = root
                for i in range(1, nb):
                    if i == nb - 1:
                        # approach: chromatic from above/below, or the target's fifth
                        r = s.R.random()
                        if r < 0.55: p = tgt + s.R.choice([1, -1])
                        elif r < 0.8: p = tgt + (7 if tgt + 7 <= hi else -5)
                        else:
                            cand = [x for x in range(cur - 4, cur + 5) if x % 12 in c['sc'] and x != cur and abs(x - tgt) <= 3]
                            p = s.R.choice(cand) if cand else tgt - 1
                    else:
                        step = 1 if tgt > cur else -1
                        cand = [x for x in range(cur - 5, cur + 6) if x % 12 in c['ct'] and x != cur] if i == 2 and s.R.random() < 0.5 else \
                               [x for x in range(cur + step, cur + step * 4, step) if x % 12 in c['sc']]
                        if s.R.random() < 0.2: cand = [x for x in range(cur - 7, cur + 8) if x % 12 in c['ct'] and x != cur]
                        p = s.R.choice(cand[:3]) if cand else cur + step
                    p = max(lo, min(hi, p))
                    line.append(p); cur = p
                for i, p in enumerate(line):
                    vv = vel + (4 if i == 0 else 0) + (2 if i % 2 else -1) + s.R.uniform(-4, 4)
                    s.add(key, st + i, 0.92, p, vv)
                    if s.R.random() < ghosts and i < nb - 1:
                        # skip note (triplet rake) into the next beat
                        s.add(key, st + i + 2 / 3, 0.25, line[i + 1] + s.R.choice([1, -1, 0]) if i + 1 < len(line) else p, vv - 26, swing=False)
                prev = line[-1]
        setattr(s, '_prevb_' + key, prev)

    # ----- drums -----
    def swing_kit(s, key, bar0, nbars, vel=70, comp=0.3, crash_first=True, fill_last=True, hat=True, ride=51, brushes=False):
        for b in range(bar0, bar0 + nbars):
            st = b * 4
            if ride:
                for bt, a in [(0, 0), (1, 6), (1.5, -10), (2, 0), (3, 6), (3.5, -10)]:
                    if s.R.random() < 0.05 and bt % 1: continue
                    s.add(key, st + bt, 0.3, ride, vel + a + s.R.uniform(-5, 5))
                if s.R.random() < 0.12: s.add(key, st + 2.5, 0.2, ride, vel - 14)
            if hat:
                s.add(key, st + 1, 0.2, 44, vel - 8 + s.R.uniform(-4, 4)); s.add(key, st + 3, 0.2, 44, vel - 6 + s.R.uniform(-4, 4))
            for bt in (0, 1, 2, 3):  # feathered kick
                if s.R.random() < 0.7: s.add(key, st + bt, 0.2, 36, 26 + s.R.uniform(-4, 6))
            for bt in [0.5, 1 + 2 / 3, 2.5, 3 + 2 / 3, 1.5, 3.5]:
                if s.R.random() < comp * 0.35:
                    s.add(key, st + bt, 0.15, 38 if not brushes else 38, vel - 28 + s.R.uniform(-6, 10), swing=bt % 1 == 0.5)
            if crash_first and b == bar0:
                s.add(key, st, 1.0, 49 if not brushes else 49, vel + 4); s.add(key, st, 0.2, 36, vel - 6)
            if fill_last and b == bar0 + nbars - 1:
                s.fill(key, st, vel)

    def trip_kit(s, key, bar0, nbars, vel=70, cym=51, backbeat=38, crash_first=True, fill_last=True, kick=True, sparse=False):
        """12/8 soul-jazz: triplet cymbal, backbeat on 2 and 4, kick on 1 and the last triplet of 2."""
        for b in range(bar0, bar0 + nbars):
            st = b * 4
            for i in range(12):
                if sparse and i % 3: continue
                a = 8 if i % 3 == 0 else (-12 if i % 3 == 1 else -4)
                s.add(key, st + i / 3, 0.2, cym, vel - 6 + a + s.R.uniform(-4, 4), swing=False)
            if backbeat:
                for bt in (1, 3): s.add(key, st + bt, 0.2, backbeat, vel + 2 + s.R.uniform(-3, 3), swing=False)
            s.add(key, st + 1, 0.2, 44, vel - 18); s.add(key, st + 3, 0.2, 44, vel - 18)
            if kick:
                s.add(key, st, 0.2, 36, vel - 2, swing=False); s.add(key, st + 1 + 2 / 3, 0.2, 36, vel - 14, swing=False)
                s.add(key, st + 2, 0.2, 36, vel - 6, swing=False)
                if s.R.random() < 0.5: s.add(key, st + 3 + 2 / 3, 0.2, 36, vel - 16, swing=False)
            for bt in (2 / 3, 2 + 2 / 3, 3 + 1 / 3):
                if s.R.random() < 0.25: s.add(key, st + bt, 0.1, 38, vel - 34 + s.R.uniform(-4, 6), swing=False)
            if crash_first and b == bar0: s.add(key, st, 1.5, 49, vel + 2)
            if fill_last and b == bar0 + nbars - 1:
                for i, p in enumerate([38, 38, 47, 47, 45, 45]):
                    s.add(key, st + 2 + i / 3, 0.15, p, vel - 12 + i * 3, swing=False)

    def gospel_bass(s, key, bar0, nbars, vel=90, lo=28, hi=50):
        """12/8 bass: dotted root, triplet pickup through the fifth/octave, chromatic approach into the next chord."""
        prev = getattr(s, '_prevb_' + key, 36)
        def near(pc, ref):
            c = [pc + 12 * o for o in range(9) if lo <= pc + 12 * o <= hi]
            return min(c, key=lambda p: abs(p - ref))
        for b in range(bar0, bar0 + nbars):
            nxt = s.bars[b + 1][0][1] if b + 1 < len(s.bars) else s.bars[b][0][1]
            for idx, (off, c) in enumerate(s.bars[b]):
                span = 4 / len(s.bars[b]); st = b * 4 + off
                tgt_c = nxt if idx == len(s.bars[b]) - 1 else s.bars[b][idx + 1][1]
                r = near(c['bass'], prev if s.R.random() < 0.6 else 33)
                fifth = r + 7 if r + 7 <= hi else r - 5
                tgt = near(tgt_c['bass'], r)
                if span >= 4:
                    pat = s.R.choice([
                        [(0, r, 1.6, 6), (1 + 2 / 3, r, 1 / 3, -14), (2, fifth, 1.3, 0), (3 + 1 / 3, r + 12 if r + 12 <= hi else fifth - 2, 1 / 3, -10), (3 + 2 / 3, tgt + s.R.choice([1, -1]), 1 / 3, -6)],
                        [(0, r, 1.0, 6), (1, r + 12 if r + 12 <= hi else r, 2 / 3, -8), (1 + 2 / 3, fifth, 1 / 3, -10), (2, fifth, 1.0, 0), (3, r + 4 if c['q'] not in ('m7', 'm9', 'm11', 'm6', 'm7b5', 'dim7') else r + 3, 2 / 3, -6), (3 + 2 / 3, tgt - 1, 1 / 3, -4)],
                    ])
                else:
                    pat = [(0, r, 1.3, 6), (1 + 2 / 3, tgt + s.R.choice([1, -1, 7 - 12]), 1 / 3, -8)]
                for (o, p, d, a) in pat:
                    s.add(key, st + o, d * 0.94, max(lo - 2, p), vel + a + s.R.uniform(-3, 3), swing=False)
                prev = pat[-1][1]
        setattr(s, '_prevb_' + key, prev)

    def fill(s, key, st, vel, kind=None):
        kind = kind or s.R.choice(['trip', 'snare', 'toms'])
        if kind == 'trip':
            seq = [(2 + i / 3, [38, 38, 47][i % 3]) for i in range(6)]
        elif kind == 'snare':
            seq = [(3, 38), (3 + 1 / 3, 38), (3 + 2 / 3, 38), (2.5, 38)]
        else:
            seq = [(3, 50), (3 + 1 / 3, 47), (3 + 2 / 3, 45), (2 + 2 / 3, 38)]
        for i, (bt, p) in enumerate(sorted(seq)):
            s.add(key, st + bt, 0.15, p, vel - 16 + i * 3 + s.R.uniform(-4, 4), swing=False)

    def drum_solo(s, key, bar0, nbars, vel=78, seed_motif=None):
        """Melodic 4-bar drum break: a snare/tom motif stated, displaced, then a triplet build to a crash on the next 1."""
        motif = seed_motif or [(0, 38, 8), (0.5, 38, -6), (1 + 2 / 3, 47, 0), (2.5, 45, 4)]
        for k in range(nbars):
            st = (bar0 + k) * 4
            s.add(key, st + 1, 0.2, 44, vel - 14); s.add(key, st + 3, 0.2, 44, vel - 14)
            if k in (0, 2):
                for (bt, p, a) in motif:
                    s.add(key, st + bt, 0.15, p, vel + a + s.R.uniform(-4, 4))
                s.add(key, st, 0.2, 36, vel - 4)
                s.add(key, st + 3.5, 0.2, 38, vel - 18)
            elif k == 1:
                for (bt, p, a) in motif:
                    s.add(key, st + bt + 1, 0.15, p if p != 38 else 50, vel + a - 2 + s.R.uniform(-4, 4))
                s.add(key, st + 3 + 2 / 3, 0.15, 38, vel - 10, swing=False)
            else:
                for i in range(12):
                    s.add(key, st + i / 3, 0.12, [38, 38, 50, 38, 47, 47, 38, 45, 45, 38, 41, 41][i], vel - 12 + i * 1.5 + s.R.uniform(-3, 3), swing=False)
                s.add(key, st, 0.2, 36, vel); s.add(key, st + 2, 0.2, 36, vel - 6)

    # ----- solos -----
    def solo(s, key, bar0, nbars, lo=55, hi=74, motif=None, vel=82, peak_at=0.75, ceil_peak=76, seed_pitch=None, sub=0.5):
        """Arc-shaped improvised line. motif: list of (beat_offset, interval_from_anchor, dur) to develop.
        Low energy: motif statements with space; mid: eighth lines with enclosures onto chord tones on strong beats;
        high: sequenced riff, triplets and short double-time bursts; then come down to a long note."""
        R = s.R
        motif = motif or [(0, 0, 1), (1, 2, 0.5), (1.5, 3, 1.5)]
        pos = bar0 * 4
        end = (bar0 + nbars) * 4
        cur = seed_pitch or (lo + hi) // 2
        def scale_notes(beat, a=lo, b=hi):
            c = s.chord_at(beat); return [p for p in range(a, b + 1) if p % 12 in c['sc']], c
        def nearest_ct(beat, ref, a=lo, b=hi):
            c = s.chord_at(beat); cs = [p for p in range(a, b + 1) if p % 12 in c['ct']]
            return min(cs, key=lambda p: abs(p - ref)) if cs else ref
        riff = None
        while pos < end - 0.5:
            prog = (pos - bar0 * 4) / (end - bar0 * 4)
            e = prog / peak_at if prog < peak_at else 1 - (prog - peak_at) / (1 - peak_at) * 0.7
            top = int(hi + (ceil_peak - hi) * max(0, e - 0.75) * 4)
            v = vel - 8 + 16 * e
            # phrase length in beats
            plen = R.choice([4, 6, 8]) if e < 0.4 else R.choice([6, 8, 8, 10])
            plen = min(plen, end - pos - 0.5)
            pend = pos + plen
            kind = 'motif' if e < 0.35 else ('line' if e < 0.7 else R.choice(['riff', 'line', 'burst']))
            if prog > 0.93: kind = 'land'
            if kind == 'motif':
                anchor = nearest_ct(pos, cur + R.choice([-3, 0, 2, 4]))
                sc, _ = scale_notes(pos)
                idx = min(range(len(sc)), key=lambda i: abs(sc[i] - anchor))
                reps = 2 if plen >= 6 else 1
                for r in range(reps):
                    base = pos + r * (plen / reps)
                    sh = R.choice([0, 1, -1, 2]) if r else 0
                    for (o, iv, d) in motif:
                        sc2, _ = scale_notes(base + o)
                        j = min(range(len(sc2)), key=lambda i: abs(sc2[i] - sc[min(len(sc) - 1, max(0, idx + sh))]))
                        p = sc2[max(0, min(len(sc2) - 1, j + iv))]
                        if base + o < pend: s.add(key, base + o, d * 0.95, p, v + R.uniform(-5, 5) + (6 if o == 0 else 0)); cur = p
                pos = pend + R.choice([1, 1.5, 2])
            elif kind in ('line', 'riff', 'burst'):
                b = pos + R.choice([0, sub, sub])
                direction = R.choice([1, -1]) if cur < top - 5 else -1
                if riff is None or kind == 'line':
                    riff = None
                while b < pend:
                    sc, c = scale_notes(b, lo, top)
                    if not sc: break
                    strong = abs(b - round(b)) < 1e-6 and int(round(b)) % 2 == 0
                    if kind == 'burst' and R.random() < 0.5 and b + 1 <= pend:
                        # double-time burst: 6-8 sixteenths, scalar with a turn, ends on chord tone
                        n = R.choice([4, 6, 8]); p = cur
                        for k in range(n):
                            cand = [x for x in sc if (x - p) * direction > 0]
                            p = (min(cand, key=lambda x: abs(x - p)) if cand else p - direction * 2)
                            if k == n // 2: direction = -direction
                            s.add(key, b + k * sub / 2, sub / 2 - 0.03, p, v - 4 + R.uniform(-6, 6) + (6 if k == 0 else 0), swing=False)
                        b += n * sub / 2; cur = p
                        if abs((b / sub) - round(b / sub)) > 1e-6: b = math.ceil(b / sub - 1e-6) * sub
                        continue
                    if kind != 'burst' and R.random() < 0.18 and b + 1 <= pend and abs(b - round(b)) < 1e-6:
                        # triplet turn
                        t = nearest_ct(b + 1, cur)
                        for k, p in enumerate([t + 2 if (t + 2) % 12 in sc_pc(sc) else t + 1, t, t - 1]):
                            s.add(key, b + k / 3, 0.3, p, v + R.uniform(-5, 4), swing=False)
                        cur = t - 1; b += 1; continue
                    if strong and R.random() < 0.35:
                        # enclosure onto a chord tone
                        t = nearest_ct(b + 1, cur + direction * 2, lo, top)
                        above = min([x for x in sc if x > t] or [t + 2]); below = t - 1
                        if b + 1.5 <= pend:
                            s.add(key, b + 1 - 2 * sub, sub - 0.05, above, v - 2 + R.uniform(-4, 4)); s.add(key, b + 1 - sub, sub - 0.05, below, v - 6 + R.uniform(-4, 4))
                            s.add(key, b + 1, 0.9 if R.random() < 0.4 else 0.45, t, v + 6 + R.uniform(-3, 3)); cur = t; b += 1.5 if R.random() < 0.6 else 2
                            continue
                    cand = [x for x in sc if 0 < (x - cur) * direction <= 4]
                    if not cand or R.random() < 0.12:
                        direction = -direction
                        cand = [x for x in sc if 0 < (x - cur) * direction <= 4] or sc
                    p = min(cand, key=lambda x: abs(x - cur)) if R.random() < 0.75 else R.choice(cand)
                    if p >= top - 1 or p <= lo + 1: direction = -direction
                    d = sub
                    if R.random() < 0.15 + 0.2 * (1 - e): d = R.choice([1, 1 + sub])
                    s.add(key, b, d * 0.92, p, v + R.uniform(-7, 5) + (5 if abs(b % 1) > 1e-6 and R.random() < 0.3 else 0))
                    cur = p; b += d
                pos = max(b, pend) + R.choice([0.5, 1, 1, 1.5] if e > 0.6 else [1.5, 2, 2.5])
            else:  # land: long note on a chord tone, a short pickup first
                t = nearest_ct(pos + 1, (lo + hi) // 2 - 2)
                s.add(key, pos + 1 - sub, sub - 0.05, t + 2 if (t + 2) % 12 in s.chord_at(pos)['sc'] else t + 1, v - 4)
                s.add(key, pos + 1, min(3.5, end - pos - 1.2), t, v + 2)
                pos = end
        return pos

    # ----- output -----
    def build(s, outdir, midi_name):
        os.makedirs(outdir, exist_ok=True)
        uid = lambda p, i: f'{p}_{abs(hash((s.name, p, i))) % 36**10:010d}'[:16]
        tracks, notes, programs = [], [], []
        end = 0
        for i, (k, t) in enumerate(s.tracks.items()):
            if not t.notes: continue
            tid = f'trk_jb{i:02d}{k[:6]}'
            tr = dict(id=tid, name=t.name, channel=t.channel, color=['#4fc3f7', '#ffb74d', '#81c784', '#e57373', '#ba68c8', '#fff176', '#90a4ae'][i % 7],
                      visible=True, mix=dict(volume=t.vol, pan=t.pan, expression=127, mute=False, solo=False))
            if t.role: tr['role'] = t.role
            tracks.append(tr)
            programs.append(dict(id=f'pg_jb{i:02d}', trackId=tid, channel=t.channel, tick=0, program=t.program, bankMsb=t.bank, bankLsb=0))
            for j, n in enumerate(sorted(t.notes, key=lambda n: (n['tick'], n['pitch']))):
                notes.append(dict(trackId=tid, tick=n['tick'], duration=n['duration'], pitch=n['pitch'], velocity=n['velocity'], channel=t.channel, id=f'n_jb{i:02d}_{j:05d}'))
                end = max(end, n['tick'] + n['duration'])
        notes.sort(key=lambda n: (n['tick'], n['trackId'], n['pitch']))
        mpq = int(round(60_000_000 / s.bpm))
        proj = dict(schemaVersion=1, id='prj_jb20261217' + re.sub(r'[^a-z]', '', s.name.lower())[:10], revision=1, name=s.name, ppq=PPQ, format=1,
                    tracks=tracks, notes=notes, ccs=[], pitchBends=[], channelPressure=[], polyPressure=[], programs=programs,
                    tempos=[dict(tick=0, microPerQuarter=mpq)], timeSigs=[dict(tick=0, numerator=s.bpb, denominator=4)], raw=[], endTick=end,
                    selection=dict(trackIds=[], startTick=0, endTick=0, noteIds=[]), loop=dict(enabled=False, startTick=0, endTick=0),
                    meta=dict(owner='agent', key=s.key, descriptors=s.descr, sections=[{k: v for k, v in x.items() if k in ('name', 'startBar', 'bars', 'energy')} for x in s.sections]),
                    sound=dict(tracks={}, effects=dict(enabled=True, roomSize=0.45, damping=0.55, reverbLevel=0.16, chorusLevel=0, chorusDepthMs=1.2, chorusRateHz=0.35, chorusDelayMs=10)))
        json.dump(proj, open(os.path.join(outdir, 'project.json'), 'w'))
        # MIDI
        mf = mido.MidiFile(type=1, ticks_per_beat=PPQ)
        meta = mido.MidiTrack(); mf.tracks.append(meta)
        meta.append(mido.MetaMessage('track_name', name=s.name, time=0))
        meta.append(mido.MetaMessage('set_tempo', tempo=mpq, time=0))
        meta.append(mido.MetaMessage('time_signature', numerator=s.bpb, denominator=4, time=0))
        last = 0
        for x in s.sections:
            t = (x['startBar'] - 1) * s.bpb * PPQ
            meta.append(mido.MetaMessage('marker', text=x['name'], time=t - last)); last = t
        for k, t in s.tracks.items():
            if not t.notes: continue
            tr = mido.MidiTrack(); mf.tracks.append(tr)
            tr.append(mido.MetaMessage('track_name', name=t.name, time=0))
            ch = t.channel
            evs = [(0, 0, mido.Message('control_change', channel=ch, control=0, value=t.bank if ch != 9 else 0)),
                   (0, 0, mido.Message('program_change', channel=ch, program=t.program)),
                   (0, 0, mido.Message('control_change', channel=ch, control=7, value=min(127, t.vol))),
                   (0, 0, mido.Message('control_change', channel=ch, control=10, value=t.pan))]
            for n in t.notes:
                evs.append((n['tick'], 2, mido.Message('note_on', channel=ch, note=n['pitch'], velocity=n['velocity'])))
                evs.append((n['tick'] + n['duration'], 1, mido.Message('note_off', channel=ch, note=n['pitch'], velocity=0)))
            evs.sort(key=lambda e: (e[0], e[1]))
            last = 0
            for (tk, _, m) in evs:
                m.time = tk - last; last = tk; tr.append(m)
        mf.save(os.path.join(outdir, midi_name))
        return proj

def sc_pc(sc):
    return set(p % 12 for p in sc)

def report(s):
    """Quick self-critique numbers per track and section."""
    out = []
    allt = sum(n['duration'] for t in s.tracks.values() if t.channel != 9 for n in t.notes) or 1
    hi = sum(n['duration'] for t in s.tracks.values() if t.channel != 9 for n in t.notes if n['pitch'] >= 72)
    out.append(f"bars {len(s.bars)}  dur {len(s.bars)*s.bpb*60/s.bpm:.1f}s  >=C5 {100*hi/allt:.1f}%")
    for k, t in s.tracks.items():
        if not t.notes: continue
        ps = [n['pitch'] for n in t.notes]; vs = [n['velocity'] for n in t.notes]
        m = sum(vs) / len(vs); sd = (sum((v - m) ** 2 for v in vs) / len(vs)) ** .5
        out.append(f"  {t.name:14s} n={len(ps):4d} range {min(ps)}-{max(ps)} med {sorted(ps)[len(ps)//2]} vel {m:.0f}±{sd:.1f}")
    for x in s.sections:
        b0, b1 = (x['startBar'] - 1) * s.bpb * PPQ, (x['startBar'] - 1 + x['bars']) * s.bpb * PPQ
        act = [t.name.split()[0] for t in s.tracks.values() if any(b0 <= n['tick'] < b1 for n in t.notes)]
        cnt = sum(1 for t in s.tracks.values() for n in t.notes if b0 <= n['tick'] < b1)
        out.append(f"  [{x['startBar']:3d}+{x['bars']:2d}] {x['name']:18s} {cnt/(x['bars']*s.bpb):5.2f} n/beat  {','.join(act)}")
    return '\n'.join(out)
