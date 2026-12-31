#!/usr/bin/env python3
"""
Umber Mountain King - Day 3 revision (r3): stem balance, warm tone and final polish.
Source classic: "In the Hall of the Mountain King" (Edvard Grieg, 1875) - public domain.
Rebuilds r2 and applies the final mix and articulation pass before exporting project + MIDI.
"""
import inspect, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import compose_r2 as r2
from jb_lib import Song

BX, EP, GT, BS, DR = r2.BX, r2.EP, r2.GT, r2.BS, r2.DR

# dB = 40 * log10(new / old). R2 Rhodes and guitar were 14-21 LU below the bari.
VOLUMES = {BX: 110, EP: 127, GT: 95, BS: 74, DR: 70}
DESCRIPTION = "A B minor soul-jazz boogaloo reimagining of the theme In the Hall of the Mountain King, composed by Edvard Grieg for Peer Gynt, Op. 23 (1875). Public domain."


def build(out):
    original_export = Song.export
    original_add = Song.add_note
    tags = {}

    def add(self, tid, b, dur, pitch, vel, swing=True, jit=None):
        original_add(self, tid, b, dur, pitch, vel, swing=swing, jit=jit)
        n = self.tm[tid]["_notes"][-1]
        frame = inspect.currentframe().f_back
        loc = frame.f_locals
        if tid == BX and frame.f_code is r2.line.__code__ and "=" in loc.get("m", ""):
            t = loc["t"]
            if abs(b - t) < 1e-6:
                tags[id(n)] = (n, "fall-main", dict(t=t, hold=loc["hold"], d=loc["d"]))
            elif abs(b - (t + loc["hold"])) < 1e-6:
                tags[id(n)] = (n, "fall-1", dict(t=t, hold=loc["hold"], d=loc["d"]))
            else:
                tags[id(n)] = (n, "fall-2", dict(t=t, hold=loc["hold"], d=loc["d"]))
        elif tid == BX and frame.f_code is r2.line.__code__ and "~" in loc.get("m", ""):
            tags[id(n)] = (n, "ghost", {})
        elif tid == EP:
            if frame.f_code is r2.build.__code__:
                tags[id(n)] = (n, "left-hand", {})
            elif frame.f_code is r2.line.__code__:
                tags[id(n)] = (n, "melody", {})

    Song.add_note = add

    def export(self, out_dir, mid_name):
        finish(self, tags)
        original_export(self, out_dir, mid_name)
        path = os.path.join(out_dir, "project.json")
        with open(path) as f:
            p = json.load(f)
        p["meta"]["descriptors"]["iteration"] = 3
        p["meta"]["descriptors"]["description"] = DESCRIPTION
        with open(path, "w") as f:
            json.dump(p, f, indent=1)

    Song.export = export
    try:
        r2.build(out)
    finally:
        Song.export = original_export
        Song.add_note = original_add


def finish(sb, tags):
    sb.iteration = 3
    for tid, v in VOLUMES.items():
        sb.tm[tid]["mix"]["volume"] = v

    def section(n):
        bar = int((n["tick"] + 40) // 1920) + 1
        for s in sb.sections:
            if s["startBar"] <= bar < s["startBar"] + s["bars"]:
                return s["name"]
        return ""

    def tag(n):
        x = tags.get(id(n))
        return (x[1], x[2]) if x and x[0] is n else ("", {})

    for tid in (BX, EP, GT, BS, DR):
        for n in sb.tm[tid]["_notes"]:
            s = section(n)
            v = float(n["velocity"])
            kind, info = tag(n)
            if tid == BX:
                if kind == "fall-main":
                    t, d = info["t"], info["d"]
                    # Two sixteenths on long notes; an eighth-note triplet on short ones.
                    new_fall = 0.25 if d >= 1 else d / 3
                    hold = d - 2 * new_fall
                    n["duration"] = int(round(hold * 480))
                elif kind in ("fall-1", "fall-2"):
                    t, d = info["t"], info["d"]
                    idx = 0 if kind == "fall-1" else 1
                    jitter = n["tick"] - int(round((t + info["hold"] + idx * ((d - info["hold"]) / 2)) * 480))
                    new_fall = 0.25 if d >= 1 else d / 3
                    start = t + d - (2 - idx) * new_fall
                    n["tick"] = max(0, int(round(start * 480)) + jitter)
                    n["duration"] = int(round(new_fall * 0.92 * 480))
                    v += 3
                elif kind == "ghost":
                    v += 4
                    n["duration"] = max(n["duration"], 144)
                # Softer upper-register attacks for a warmer bari; no pitches change.
                if n["pitch"] >= 67 and kind not in ("fall-1", "fall-2", "ghost"):
                    v -= 4
                if s == "Shout Tag":
                    v -= 5
                if s == "Bari Solo 1":
                    v += 3
                if s == "Rhodes Solo":
                    v -= 8
            elif tid == EP:
                if s == "Rhodes Solo":
                    if kind == "left-hand":
                        v -= 5
                    else:
                        v = v * 1.10
                elif s == "Out A2":
                    v += 3
                elif s == "Shout Tag":
                    v -= 5
                elif s == "Coda":
                    v += 4
            elif tid == GT:
                if s == "Shout Tag":
                    v -= 6
                elif s == "Rhodes Solo":
                    v -= 6
                elif s in ("Out A1", "Out A3", "Intro"):
                    n["duration"] = int(n["duration"] * (1.04 if s != "Intro" else 1.35))
                else:
                    n["duration"] = int(n["duration"] * 1.25)
            elif tid == BS:
                if v > 100:
                    v = 100 + (v - 100) * 0.4
                if s == "Rhodes Solo":
                    v -= 6
            elif tid == DR:
                if n["pitch"] in (42, 44, 46, 51):
                    v -= 3
                elif n["pitch"] == 49:
                    v -= 10
                    n["duration"] = min(n["duration"], 240)
            n["velocity"] = max(1, min(127, int(round(v))))

    def at(bar, b=0.0):
        return ((bar - 1) * 4 + b) * 480

    def cut(tid, start, end):
        """Silence a part over a tick interval, releasing notes that ring into it."""
        ns = sb.tm[tid]["_notes"]
        ns[:] = [n for n in ns if not (start - 20 <= n["tick"] < end - 20)]
        for n in ns:
            if n["tick"] < start - 20 and n["tick"] + n["duration"] > start - 12:
                n["duration"] = max(20, int(start - 12 - n["tick"]))

    # Out A2 -> Out A3 (bar 52 -> 53): release the comping before the downbeat and
    # shape the tom fill into a gradual crescendo. Bari rests on beat 1 of bar 53,
    # so the guitar countermelody and a slightly firmer bass carry that downbeat.
    for tid in (EP, GT):
        cut(tid, at(52, 3.88), at(53, 0))
    toms = sorted([n for n in sb.tm[DR]["_notes"]
                   if at(52, 3) - 20 <= n["tick"] < at(53) - 20 and n["pitch"] in (41, 45, 48)],
                  key=lambda n: n["tick"])
    for n, v in zip(toms, (57, 64, 72)):
        n["velocity"] = v
    for n in sb.tm[BS]["_notes"]:
        if at(52, 3.5) - 20 <= n["tick"] < at(53, 0.25):
            n["velocity"] = min(100, n["velocity"] + 2)

    # Shout tag -> coda: make the last half-beat of bar 58 a clean full-band rest.
    for tid in (BX, EP, GT, BS):
        cut(tid, at(58, 3.45), at(59, 0))

    # Coda: keep the quiet four-part texture. Roll the final Bm6 gently from the
    # bottom and release all sustained parts together, with a soft final bari note.
    final_end = int(at(60, 3.15))
    final_rh = sorted([n for n in sb.tm[EP]["_notes"] if n["tick"] >= at(60) - 20],
                      key=lambda n: n["pitch"])
    for i, n in enumerate(final_rh):
        n["tick"] = int(at(60) + i * 30)
        n["duration"] = final_end - n["tick"]
    for tid in (BX, BS):
        for n in sb.tm[tid]["_notes"]:
            if n["tick"] >= at(60) - 20:
                n["duration"] = final_end - n["tick"]
                n["velocity"] -= 3 if tid == BX else 2

    r2.cleanup(sb)


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "r3"))
