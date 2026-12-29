#!/usr/bin/env python3
"""
Umber Mountain King - Day 1 drafts (Juniper Blue, 2026-12-29).
Source classic: "In the Hall of the Mountain King" from Peer Gynt, Op. 23 (Edvard Grieg, 1875;
Suite No. 1, Op. 46, 1888) - public domain. Theme kept recognizable (B-C#-D-E-F#-D-F# ostinato,
E#-C#-E# / E-C-E answer, octave leap, A-F#-D-F#-A cadence, and Grieg's own up-a-fifth sequence).
- d1: Minor soul-jazz boogaloo (straight 8ths, 112 BPM, B minor) - Baritone Sax, Rhodes, Jazz Guitar, Fingered Bass, Kit
- d2: Hard-bop two-horn swing (160 BPM, A minor) - French Horn lead, Trombone, Acoustic Piano, Upright Bass, Ride Kit
- d3: Dark minor bossa nova (132 BPM, B minor) - Clarinet lead, Nylon Guitar, Rhodes, Upright Bass, Bossa Kit
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jb_lib import Song

SOURCE = "In the Hall of the Mountain King - Edvard Grieg, Peer Gynt Op. 23 (1875) / Suite No. 1 Op. 46 (1888), public domain"

# ---------------- theme material (written in B minor; T shifts it) ----------------
# A1: the statement (Grieg's ostinato, verbatim pitches)
A1 = ["B3:1/2 C#4:1/2 D4:1/2 E4:1/2 >F#4:1/2 D4:1/2 F#4:1",
      "F4:1/2 C#4:1/2 F4:1 E4:1/2 C4:1/2 E4:1",
      "B3:1/2 C#4:1/2 D4:1/2 E4:1/2 F#4:1/2 D4:1/2 F#4:1/2 >B4:1/2",
      "A4:1/2 F#4:1/2 D4:1/2 F#4:1/2 ^A4:2"]
# A2: ornament (upper neighbour on the long F#) + fill (passing G) + descending answer w/ space
A2 = ["B3:1/2 C#4:1/2 D4:1/2 E4:1/2 F#4:1/2 D4:1/2 G4:1/2 F#4:1/2",
      "F4:1/2 C#4:1/2 F4:1/2 D4:1/2 E4:1/2 C4:1/2 E4:1/2 G4:1/2",
      "B3:1/2 C#4:1/2 D4:1/2 E4:1/2 F#4:1/2 D4:1/2 F#4:1/2 >B4:1/2",
      "A4:1/2 G4:1/2 F#4:1/2 E4:1/2 ^D4:1 r:1"]
# B: shift - Grieg's own sequence up a fifth (F# minor), written in the low octave
B = ["F#3:1/2 G#3:1/2 A3:1/2 B3:1/2 >C#4:1/2 A3:1/2 C#4:1",
     "C4:1/2 G#3:1/2 C4:1 B3:1/2 G3:1/2 B3:1",
     "F#3:1/2 G#3:1/2 A3:1/2 B3:1/2 C#4:1/2 A3:1/2 C#4:1/2 >F#4:1/2",
     "E4:1/2 C#4:1/2 A3:1/2 C#4:1/2 E4:1/2 F#4:1/2 E4:1/2 A#3:1/2"]
# A3: rhythmic displacement (an eighth late) + reharm + cadence on the tonic
A3 = ["r:1/2 B3:1/2 C#4:1/2 D4:1/2 E4:1/2 F#4:1/2 D4:1/2 F#4:1/2",
      "~F#4:1/2 F4:1/2 C#4:1/2 F4:1/2 E4:1/2 C4:1/2 ^E4:1",
      "B3:1/2 C#4:1/2 D4:1/2 E4:1/2 F#4:1/2 A4:1/2 G4:1/2 E4:1/2",
      "F#4:1/2 E4:1/2 C#4:1/2 A#3:1/2 ^B3:2"]
# OUT A: fill (sixteenth turns on the long notes) for the out-head
OA = ["B3:1/2 C#4:1/2 D4:1/2 E4:1/2 F#4:1/2 D4:1/2 F#4:1/2 E4:1/4 F#4:1/4",
      "F4:1/2 C#4:1/2 F4:1/2 G4:1/4 F4:1/4 E4:1/2 C4:1/2 E4:1",
      "B3:1/2 C#4:1/2 D4:1/2 E4:1/2 F#4:1/2 D4:1/2 F#4:1/2 >B4:1/2",
      "A4:1/2 F#4:1/2 D4:1/2 F#4:1/2 A4:1 B4:1/2 A4:1/2"]
# OUT B: shift + ornament (sequence with turn figures)
OB = ["F#3:1/2 G#3:1/2 A3:1/2 B3:1/2 C#4:1/2 A3:1/2 C#4:1/2 D4:1/4 C#4:1/4",
      "C4:1/2 G#3:1/2 C4:1/2 D4:1/2 B3:1/2 G3:1/2 B3:1",
      "F#3:1/2 G#3:1/2 A3:1/2 B3:1/2 C#4:1/2 E4:1/2 D4:1/2 >F#4:1/2",
      "E4:1/2 D4:1/2 C#4:1/2 A3:1/2 E4:1/2 F#4:1/2 E4:1/2 A#3:1/2"]

# hand-written lead solo (16 bars over the head changes), quotes the ostinato at bars 3, 7, 13
SOLO_LEAD = [
    "r:1 F#4:1/2 A4:1/2 B4:1 A4:1/2 F#4:1/2",
    "F4:1/2 D4:1/2 C#4:1/2 B3:1/2 E4:1/2 F#4:1/2 G4:1/2 E4:1/2",
    "D4:1 B3:1/2 C#4:1/2 D4:1/2 E4:1/2 F#4:1/2 D4:1/2",
    "A4:3/2 F#4:1/2 G4:1/2 E4:1/2 D4:1/2 A#3:1/2",
    "B3:1/2 D4:1/2 F#4:1/2 A4:1/2 G4:1 F#4:1",
    "r:1/2 F4:1/2 A4:1/2 F4:1/2 E4:1/2 G4:1/2 E4:1/2 C4:1/2",
    "B3:1/2 C#4:1/2 D4:1/2 E4:1/2 F#4:1/2 D4:1/2 F#4:1",
    "G4:1/2 F#4:1/2 E4:1/2 D4:1/2 F4:1/2 D4:1/2 B3:1/2 G#3:1/2",
    "C#4:1 E4:1/2 F#4:1/2 A4:1 G#4:1/2 F#4:1/2",
    "C4:1/2 D4:1/2 E4:1/2 F#4:1/2 B4:1/2 A4:1/2 F4:1/2 D4:1/2",
    "C#4:1/2 E4:1/2 A4:1/2 G#4:1/2 F#4:1/2 E4:1/2 C#4:1/2 A3:1/2",
    "E4:1/2 C#4:1/2 A3:1/2 C#4:1/2 E4:1/2 G4:1/2 F#4:1/2 A#3:1/2",
    "B3:1/2 C#4:1/2 D4:1/2 E4:1/2 F#4:1/2 B4:1/2 A4:1/2 F#4:1/2",
    "F4:1/2 C#4:1/2 F4:1 E4:1/2 C4:1/2 G4:1",
    "F#4:1/2 A4:1/2 B4:1 A4:1/2 G4:1/2 E4:1",
    "E4:1/2 C#4:1/2 A#3:1/2 C#4:1/2 ^B3:2",
]
# hand-written second solo (comping instrument right hand), bluesier, more space
SOLO_2 = [
    "D4:1/2 F#4:1/2 A4:1/2 F#4:1/2 B3:1 r:1",
    "F4:1/2 F4:1/2 C#4:1 E4:1/2 E4:1/2 C4:1",
    "r:1/2 B3:1/2 D4:1/2 F#4:1/2 A4:1/2 G4:1/2 F#4:1/2 D4:1/2",
    "A4:1 F#4:1/2 D4:1/2 E4:1/2 G4:1/2 A#3:1",
    "B3:1/2 D4:1/2 F#4:1/2 C#4:1/2 r:1 F#4:1/2 G4:1/2",
    "A4:1/2 F4:1/2 D4:1/2 C#4:1/2 E4:1/2 G4:1/2 B4:1/2 A4:1/2",
    "F#4:1 D4:1/2 B3:1/2 r:1 C#4:1/2 D4:1/2",
    "E4:1/2 G4:1/2 B4:1/2 G4:1/2 F4:1/2 D4:1/2 B3:1/2 G#3:1/2",
    "A3:1/2 C#4:1/2 E4:1/2 G#4:1/2 A4:1 r:1",
    "C4:1/2 D4:1/2 C4:1/2 G#3:1/2 B3:1/2 D4:1/2 F4:1/2 A4:1/2",
    "G#4:1/2 F#4:1/2 E4:1/2 C#4:1/2 A3:1 C#4:1",
    "E4:1/2 F#4:1/2 E4:1/2 C#4:1/2 G4:1/2 E4:1/2 C#4:1/2 A#3:1/2",
    "B3:1/2 C#4:1/2 D4:1/2 E4:1/2 F#4:1/2 D4:1/2 F#4:1",
    "F4:1/2 C#4:1/2 F4:1 E4:1/2 C4:1/2 G4:1",
    "F#4:1/2 E4:1/2 D4:1/2 B3:1/2 E4:1/2 G4:1/2 B4:1",
    "A4:1/2 F#4:1/2 E4:1/2 C#4:1/2 B3:2",
]
# short lead answer (hook fragment) played in the gaps while another instrument solos
ANSWER = "B3:1/2 C#4:1/2 D4:1/2 E4:1/2 F#4:1/2 D4:1/2 ^F#4:1"
ANSWER_B = "F4:1/2 C#4:1/2 F4:1 E4:1/2 C4:1/2 ^E4:1"

# ---------------- changes (B minor) ----------------
H_A1 = ["Bm9", [(0, "C#7alt"), (2, "C9#11")], "Bm9", [(0, "DMaj9"), (2, "F#7alt")]]
H_A2 = ["GMaj7#11", [(0, "C#7alt"), (2, "C9#11")], "Bm9", [(0, "Em9"), (2, "C#7alt")]]
H_B = ["F#m9", [(0, "G#7alt"), (2, "G9#11")], [(0, "F#m9"), (2, "DMaj7#11")], [(0, "AMaj9"), (2, "F#7alt")]]
H_A3 = ["Bm9", [(0, "C#7alt"), (2, "C9#11")], [(0, "GMaj7#11"), (2, "Em9")], [(0, "C#m7b5"), (1, "F#7alt"), (2, "Bm6")]]
HEAD = H_A1 + H_A2 + H_B + H_A3
# out-head reharm (tritone subs / modal colour)
O_A1 = ["Bm11", [(0, "C#7b9"), (2, "C9#11")], "GMaj7#11", [(0, "DMaj9"), (2, "F#7alt")]]
O_A2 = ["Bm9", [(0, "G9#11"), (2, "C9#11")], "Bm11", [(0, "Em9"), (2, "C#7alt")]]
O_B = ["F#m11", [(0, "G#7alt"), (2, "G9#11")], [(0, "DMaj7#11"), (2, "F#m9")], [(0, "AMaj9"), (2, "F#7alt")]]
O_A3 = ["Bm9", [(0, "C#7alt"), (2, "C9#11")], [(0, "GMaj7#11"), (2, "Em9")], [(0, "C#m7b5"), (1, "F#7alt"), (2, "Bm6")]]


def head_sections(sb, prefix, chords4, energies):
    starts = []
    for (nm, ch), e in zip(chords4, energies):
        starts.append(sb.add_section(prefix + nm, ch, e))
    return starts


# =====================================================================
# DRAFT 1 - minor soul-jazz boogaloo, 112 BPM straight, B minor
# =====================================================================
def build_d1(out):
    sb = Song("juniper_20261229_umber_mountain_king_d1", "Umber Mountain King (Draft 1)", "B minor", 112,
              swing=0.5, seed=1229, style="minor soul-jazz boogaloo (straight 8ths)", source=SOURCE,
              form="intro(bass ostinato)-head A1 A2 B A3-bari solo(8)-Rhodes solo(8, bari answers)-breakdown(4)-out head(guitar guide-tone countermelody)-coda")
    sb.add_track("trk_bx", "Baritone Sax", 0, 67, "#4fc3f7", volume=118, pan=60, role="lead", lay=6, jit=5)
    sb.add_track("trk_ep", "Rhodes", 1, 4, "#81c784", volume=70, pan=44, lay=2, jit=4)
    sb.add_track("trk_gt", "Jazz Guitar", 2, 26, "#ffb74d", volume=62, pan=86, lay=4, jit=4)
    sb.add_track("trk_bs", "Fingered Bass", 3, 33, "#e57373", volume=100, pan=64, jit=3)
    sb.add_track("trk_dr", "Drum Kit", 9, 0, "#ba68c8", volume=86, pan=64, jit=3)

    s_in = sb.add_section("Intro", ["Bm9", [(0, "Bm9"), (2, "F#7alt")]], 0.4)
    a1, a2, b, a3 = head_sections(sb, "Head ", [("A1", H_A1), ("A2", H_A2), ("B", H_B), ("A3", H_A3)], [0.6, 0.65, 0.5, 0.75])
    s_sx = sb.add_section("Bari Solo", H_A1 + H_A2, 0.8)
    s_ep = sb.add_section("Rhodes Solo", H_B + H_A3, 0.65)
    s_bd = sb.add_section("Breakdown", ["Bm9", "Bm9", [(0, "C#7alt"), (2, "C9#11")], "F#7alt"], 0.35)
    o1, o2, ob, o3 = head_sections(sb, "Out ", [("A1", O_A1), ("A2", O_A2), ("B", O_B), ("A3", O_A3)], [0.85, 0.85, 0.7, 0.95])
    s_co = sb.add_section("Coda", ["Bm9", "Bm6"], 0.4)

    # intro: bass states the ostinato, drums + guitar chops; bari enters at bar 3 (4.3 s)
    sb.mel("trk_bs", s_in, 0, "B2:1/2 C#3:1/2 D3:1/2 E3:1/2 F#3:1/2 D3:1/2 F#3:1 | F3:1/2 C#3:1/2 F3:1 E3:1/2 C3:1/2 F#2:1", vel=96, legato=0.85)
    sb.comp("trk_gt", s_in, 2, "chop", vel=58)
    sb.drums("trk_dr", s_in, 2, "boog", 0.5, crash=False)
    # head
    for st, ph, gt in [(a1, A1, "chop"), (a2, A2, "chop"), (b, B, None), (a3, A3, "chop")]:
        sb.mel_bars("trk_bx", st, ph, vel=88)
    sb.comp("trk_ep", a1, 8, "boog", vel=56)
    sb.comp("trk_gt", a1, 8, "chop", vel=56)
    sb.bass("trk_bs", a1, 8, "boog", vel=92)
    sb.drums("trk_dr", a1, 8, "boog", 0.65)
    sb.comp("trk_ep", b, 4, "sparse", vel=52)           # B: guitar out, Rhodes holds, bass in two
    sb.bass("trk_bs", b, 4, "two", vel=90)
    sb.drums("trk_dr", b, 4, "boog", 0.45, crash=False)
    sb.comp("trk_ep", a3, 4, "boog", vel=58)
    sb.comp("trk_gt", a3, 4, "chop", vel=58)
    sb.bass("trk_bs", a3, 4, "boog", vel=94)
    sb.drums("trk_dr", a3, 4, "boog", 0.75)
    # bari solo
    sb.mel_bars("trk_bx", s_sx, SOLO_LEAD[:8], vel=90)
    sb.comp("trk_ep", s_sx, 8, "boog", vel=54)
    sb.comp("trk_gt", s_sx, 8, "chop", vel=54)
    sb.bass("trk_bs", s_sx, 8, "boog", vel=94)
    sb.drums("trk_dr", s_sx, 8, "boog", 0.8)
    # Rhodes solo, bari answers with the hook fragment
    sb.mel_bars("trk_ep", s_ep, SOLO_2[8:], vel=74)
    sb.mel("trk_bx", s_ep + 3, 0, ANSWER, vel=74)
    sb.mel("trk_bx", s_ep + 7, 0, ANSWER_B, vel=76)
    sb.comp("trk_gt", s_ep, 8, "chop", vel=56)
    sb.bass("trk_bs", s_ep, 8, "boog", vel=92)
    sb.drums("trk_dr", s_ep, 8, "boog", 0.65)
    # breakdown: bass + drums + bari low ostinato fragments
    sb.mel("trk_bs", s_bd, 0, "B2:1/2 C#3:1/2 D3:1/2 E3:1/2 F#3:1/2 D3:1/2 F#3:1 | B2:1/2 C#3:1/2 D3:1/2 E3:1/2 F#3:1/2 D3:1/2 F#3:1 | F3:1/2 C#3:1/2 F3:1 E3:1/2 C3:1/2 E3:1 | F#2:2 C#3:1 A#2:1", vel=96, legato=0.85)
    sb.mel("trk_bx", s_bd + 1, 0, "r:2 F#4:1/2 D4:1/2 F#4:1", vel=72)
    sb.mel("trk_bx", s_bd + 3, 0, "r:2 F4:1/2 C#4:1/2 F4:1", vel=74)
    sb.drums("trk_dr", s_bd, 4, "boog", 0.35, crash=False)
    # out head, guitar plays a guide-tone countermelody
    for st, ph in [(o1, OA), (o2, A2), (ob, OB), (o3, A3)]:
        sb.mel_bars("trk_bx", st, ph, vel=92)
    sb.comp("trk_ep", o1, 16, "boog", vel=58)
    sb.guide("trk_gt", o1, 16, vel=66, lo=52, hi=64)
    sb.bass("trk_bs", o1, 16, "boog", vel=96)
    sb.drums("trk_dr", o1, 16, "boog", 0.85)
    # coda
    sb.mel("trk_bx", s_co, 0, "B3:1/2 C#4:1/2 D4:1/2 E4:1/2 F#4:1/2 D4:1/2 F#4:1 | ^B3:3", vel=80)
    sb.comp("trk_ep", s_co, 2, "sparse", vel=48)
    sb.bass("trk_bs", s_co, 2, "pedal", vel=88, pedal=47)
    sb.drums("trk_dr", s_co, 1, "boog", 0.4, crash=False, fill=False)
    sb.add_note("trk_dr", (s_co + 1) * 4, 2, 49, 74, swing=False)
    sb.add_note("trk_dr", (s_co + 1) * 4, 0.5, 36, 80, swing=False)
    sb.export(out, "umber_mountain_king_d1.mid")


# =====================================================================
# DRAFT 2 - hard-bop two-horn swing, 160 BPM, A minor (T = -2)
# =====================================================================
def build_d2(out):
    sb = Song("juniper_20261229_umber_mountain_king_d2", "Umber Mountain King (Draft 2)", "A minor", 160,
              swing=0.63, seed=2291, T=-2, style="hard-bop medium-up swing, two horns", source=SOURCE,
              form="intro(piano vamp)-head A1 A2 B A3 (trombone guide tones)-French horn solo(16)-piano solo(16, horn answers)-out head-tag coda")
    sb.add_track("trk_fh", "French Horn", 0, 60, "#4fc3f7", volume=122, pan=58, role="lead", lay=8, jit=5)
    sb.add_track("trk_tb", "Trombone", 1, 57, "#90a4ae", volume=78, pan=78, lay=8, jit=5)
    sb.add_track("trk_pn", "Acoustic Piano", 2, 0, "#81c784", volume=68, pan=44, lay=2, jit=4)
    sb.add_track("trk_bs", "Upright Bass", 3, 32, "#e57373", volume=104, pan=64, jit=3)
    sb.add_track("trk_dr", "Jazz Kit", 9, 0, "#ba68c8", volume=84, pan=64, jit=3)

    s_in = sb.add_section("Intro", ["Bm9", "Bm9", [(0, "C#7alt"), (2, "C9#11")], "F#7alt"], 0.45)
    a1, a2, b, a3 = head_sections(sb, "Head ", [("A1", H_A1), ("A2", H_A2), ("B", H_B), ("A3", H_A3)], [0.6, 0.65, 0.5, 0.75])
    s_fh = sb.add_section("Horn Solo", HEAD, 0.8)
    s_pn = sb.add_section("Piano Solo", HEAD, 0.6)
    o1, o2, ob, o3 = head_sections(sb, "Out ", [("A1", O_A1), ("A2", O_A2), ("B", O_B), ("A3", O_A3)], [0.85, 0.85, 0.7, 0.95])
    s_co = sb.add_section("Tag Coda", [[(0, "C#m7b5"), (2, "F#7alt")], [(0, "C#m7b5"), (2, "F#7alt")], "Bm9", "Bm6"], 0.5)

    sb.comp("trk_pn", s_in, 4, "swing", vel=60)
    sb.bass("trk_bs", s_in, 4, "walk", vel=92)
    sb.drums("trk_dr", s_in, 4, "swing", 0.5, crash=False)
    sb.mel("trk_tb", s_in + 2, 0, "F3:1/2 C#3:1/2 F3:1 E3:1/2 C3:1/2 E3:1 | F#3:2 A#2:2", vel=70)  # pickup taste of the answer figure
    for st, ph in [(a1, A1), (a2, A2), (b, B), (a3, A3)]:
        sb.mel_bars("trk_fh", st, ph, vel=88)
    sb.guide("trk_tb", a1, 8, vel=62, lo=50, hi=62)
    sb.mel_bars("trk_tb", b, [p.replace("3:", "2:").replace("4:", "3:") for p in B], vel=70)  # B: trombone doubles 8vb
    sb.guide("trk_tb", a3, 4, vel=64, lo=50, hi=62)
    sb.comp("trk_pn", a1, 16, "swing", vel=58)
    sb.bass("trk_bs", a1, 16, "walk", vel=94)
    sb.drums("trk_dr", a1, 8, "swing", 0.65)
    sb.drums("trk_dr", b, 4, "brush", 0.5, crash=False)
    sb.drums("trk_dr", a3, 4, "swing", 0.75, crash=False)
    # horn solo with trombone backgrounds on the last 4
    sb.mel_bars("trk_fh", s_fh, SOLO_LEAD, vel=90)
    sb.comp("trk_pn", s_fh, 16, "swing", vel=56)
    sb.bass("trk_bs", s_fh, 16, "walk", vel=96)
    sb.drums("trk_dr", s_fh, 16, "swing", 0.8)
    sb.guide("trk_tb", s_fh + 12, 4, vel=60, lo=50, hi=62)
    # piano solo, horn answers
    sb.mel_bars("trk_pn", s_pn, SOLO_2, vel=76)
    sb.comp("trk_pn", s_pn, 16, "sparse", vel=44, lo=48, hi=60)
    for k, ph in [(3, ANSWER), (7, ANSWER_B), (11, ANSWER), (15, ANSWER_B)]:
        sb.mel("trk_fh", s_pn + k, 0, ph, vel=72)
    sb.bass("trk_bs", s_pn, 16, "walk", vel=94)
    sb.drums("trk_dr", s_pn, 16, "swing", 0.6, crash=False)
    # out head - trombone guide tones throughout, louder
    for st, ph in [(o1, OA), (o2, A2), (ob, OB), (o3, A3)]:
        sb.mel_bars("trk_fh", st, ph, vel=94)
    sb.guide("trk_tb", o1, 16, vel=70, lo=50, hi=62)
    sb.comp("trk_pn", o1, 16, "swing", vel=60)
    sb.bass("trk_bs", o1, 16, "walk", vel=98)
    sb.drums("trk_dr", o1, 16, "swing", 0.9)
    # tag coda
    sb.mel("trk_fh", s_co, 0, "F#4:1/2 E4:1/2 C#4:1/2 A#3:1/2 B3:2 | F#4:1/2 E4:1/2 C#4:1/2 A#3:1/2 D4:1 C#4:1 | ^B3:4 | r:4", vel=82)
    sb.mel("trk_tb", s_co, 0, "C#3:2 A#2:2 | C#3:2 E3:2 | D3:4 | D3:3", vel=64)
    sb.comp("trk_pn", s_co, 4, "sparse", vel=50)
    sb.bass("trk_bs", s_co, 3, "walk", vel=90)
    sb.bass("trk_bs", s_co + 3, 1, "pedal", vel=86, pedal=47)
    sb.drums("trk_dr", s_co, 3, "brush", 0.5, crash=False)
    sb.add_note("trk_dr", (s_co + 3) * 4, 2, 49, 72, swing=False)
    sb.export(out, "umber_mountain_king_d2.mid")


# =====================================================================
# DRAFT 3 - dark minor bossa nova, 132 BPM straight, B minor
# =====================================================================
def build_d3(out):
    sb = Song("juniper_20261229_umber_mountain_king_d3", "Umber Mountain King (Draft 3)", "B minor", 132,
              swing=0.5, seed=3292, style="dark minor bossa nova", source=SOURCE,
              form="intro(guitar/bass/kit, clarinet hook taste)-head A1 A2 B A3-guitar solo(8)-clarinet solo(8)-interlude(4)-out head(Rhodes guide-tone countermelody)-coda")
    sb.add_track("trk_cl", "Clarinet", 0, 71, "#4fc3f7", volume=116, pan=60, role="lead", lay=6, jit=5)
    sb.add_track("trk_ng", "Nylon Guitar", 1, 24, "#ffb74d", volume=84, pan=40, lay=2, jit=4)
    sb.add_track("trk_ep", "Rhodes", 2, 4, "#81c784", volume=60, pan=84, lay=2, jit=4)
    sb.add_track("trk_bs", "Upright Bass", 3, 32, "#e57373", volume=104, pan=64, jit=3)
    sb.add_track("trk_dr", "Bossa Kit", 9, 0, "#ba68c8", volume=78, pan=64, jit=3)

    s_in = sb.add_section("Intro", ["Bm9", "Bm9", [(0, "C#7alt"), (2, "C9#11")], "F#7alt"], 0.4)
    a1, a2, b, a3 = head_sections(sb, "Head ", [("A1", H_A1), ("A2", H_A2), ("B", H_B), ("A3", H_A3)], [0.5, 0.55, 0.6, 0.65])
    s_gs = sb.add_section("Guitar Solo", H_A1 + H_A2, 0.55)
    s_cs = sb.add_section("Clarinet Solo", H_B + H_A3, 0.7)
    s_il = sb.add_section("Interlude", ["GMaj7#11", "GMaj7#11", [(0, "C#m7b5"), (2, "C9#11")], "F#7alt"], 0.35)
    o1, o2, ob, o3 = head_sections(sb, "Out ", [("A1", O_A1), ("A2", O_A2), ("B", O_B), ("A3", O_A3)], [0.7, 0.75, 0.7, 0.8])
    s_co = sb.add_section("Coda", ["Bm9", "GMaj7#11", "Bm9", "Bm6"], 0.35)

    sb.comp("trk_ng", s_in, 4, "bossa", vel=60)
    sb.bass("trk_bs", s_in, 4, "bossa", vel=92)
    sb.drums("trk_dr", s_in, 4, "bossa", 0.4, crash=False)
    sb.mel("trk_cl", s_in + 2, 0, "B3:1/2 C#4:1/2 D4:1/2 E4:1/2 F#4:1/2 D4:1/2 ^F#4:1 | r:2 C#4:1/2 E4:1/2 F#4:1/2 A#3:1/2", vel=74)
    for st, ph in [(a1, A1), (a2, A2), (b, B), (a3, A3)]:
        sb.mel_bars("trk_cl", st, ph, vel=86)
    sb.comp("trk_ng", a1, 16, "bossa", vel=60)
    sb.comp("trk_ep", b, 4, "pad", vel=46, lo=48, hi=62)   # B: Rhodes pad enters
    sb.bass("trk_bs", a1, 16, "bossa", vel=94)
    sb.drums("trk_dr", a1, 16, "bossa", 0.55, crash=False)
    # guitar solo (Rhodes takes the comp), clarinet answers
    sb.mel_bars("trk_ng", s_gs, SOLO_2[:8], vel=80)
    sb.comp("trk_ep", s_gs, 8, "bossa", vel=52, lo=48, hi=62)
    sb.mel("trk_cl", s_gs + 3, 0, ANSWER, vel=70)
    sb.mel("trk_cl", s_gs + 7, 0, ANSWER_B, vel=70)
    sb.bass("trk_bs", s_gs, 8, "bossa", vel=92)
    sb.drums("trk_dr", s_gs, 8, "bossa", 0.5, crash=False)
    # clarinet solo
    sb.mel_bars("trk_cl", s_cs, SOLO_LEAD[8:], vel=88)
    sb.comp("trk_ng", s_cs, 8, "bossa", vel=58)
    sb.comp("trk_ep", s_cs, 8, "pad", vel=42, lo=48, hi=62)
    sb.bass("trk_bs", s_cs, 8, "bossa", vel=94)
    sb.drums("trk_dr", s_cs, 8, "bossa", 0.7, crash=False)
    # interlude: Rhodes + bass, guitar plays the ostinato low
    sb.comp("trk_ep", s_il, 4, "pad", vel=48, lo=48, hi=62)
    sb.mel("trk_ng", s_il, 0, "B2:1/2 C#3:1/2 D3:1/2 E3:1/2 F#3:1/2 D3:1/2 F#3:1 | r:4 | F3:1/2 C#3:1/2 F3:1 E3:1/2 C3:1/2 E3:1 | r:4", vel=70)
    sb.mel("trk_cl", s_il + 1, 0, "r:2 F#4:1/2 D4:1/2 ^F#4:1", vel=66)
    sb.mel("trk_cl", s_il + 3, 0, "r:2 E4:1/2 C#4:1/2 A#3:1", vel=66)
    sb.bass("trk_bs", s_il, 4, "pedal", vel=86)
    sb.drums("trk_dr", s_il, 4, "bossa", 0.3, crash=False, fill=False)
    # out head with Rhodes countermelody
    for st, ph in [(o1, OA), (o2, A2), (ob, OB), (o3, A3)]:
        sb.mel_bars("trk_cl", st, ph, vel=90)
    sb.comp("trk_ng", o1, 16, "bossa", vel=62)
    sb.guide("trk_ep", o1, 16, vel=60, lo=52, hi=64)
    sb.bass("trk_bs", o1, 16, "bossa", vel=96)
    sb.drums("trk_dr", o1, 16, "bossa", 0.75, crash=False)
    # coda
    sb.mel("trk_cl", s_co, 0, "B3:1/2 C#4:1/2 D4:1/2 E4:1/2 F#4:1/2 D4:1/2 F#4:1 | ^D4:2 C#4:2 | B3:1/2 C#4:1/2 D4:1/2 E4:1/2 F#4:1 D4:1 | ^B3:3", vel=74)
    sb.comp("trk_ng", s_co, 4, "bossa", vel=52)
    sb.comp("trk_ep", s_co, 4, "pad", vel=40, lo=48, hi=62)
    sb.bass("trk_bs", s_co, 3, "bossa", vel=88)
    sb.bass("trk_bs", s_co + 3, 1, "pedal", vel=84, pedal=47)
    sb.drums("trk_dr", s_co, 3, "bossa", 0.3, crash=False, fill=False)
    sb.export(out, "umber_mountain_king_d3.mid")


if __name__ == "__main__":
    root = os.path.dirname(os.path.abspath(__file__))
    build_d1(os.path.join(root, "drafts", "draft-a"))
    build_d2(os.path.join(root, "drafts", "draft-b"))
    build_d3(os.path.join(root, "drafts", "draft-c"))
