#!/usr/bin/env python3
"""
Umber Mountain King - Day 1 deepening pass (r1) of the winning draft d1 (minor soul-jazz boogaloo).
Source classic: "In the Hall of the Mountain King" (Edvard Grieg, Peer Gynt Op. 23, 1875) - public domain.
Changes vs d1:
  * Out-head A2 rewritten: hook answer shifted down a half step (E-C-E -> D#-B-D#) over C9#11 -> B7b9,
    then the ostinato sequenced into E minor (iv) over Em9 -> A13 -> C#7alt (Grieg-style sequence, new reharm).
  * Out-head A3 rewritten: displaced entry, sixteenth turn into the answer, climactic B4 peak, longer tonic cadence.
  * Stop-time send-off: first 2 bars of the bari solo are band hits on beat 1 only (bari solos in the gap).
  * Grieg's crescendo: out-head lead velocity climbs section by section (84 -> 88 -> 92 -> 96).
  * Intro: guitar answers the bass ostinato with the tritone-sub figure; intro bar 2 is now F#7alt -> C9#11 colour.
  * Brightness control: hats/snare/open-hat velocity -22 (stem test: drums added ~330 Hz of centroid),
    bari phrase velocities -5 with CC7 118 -> 124 (softer, darker sax layer at the same level), guitar chops -6. No notes moved.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jb_lib import Song
from compose_drafts import (SOURCE, A1, A2, B, A3, OA, OB, SOLO_LEAD, SOLO_2, ANSWER, ANSWER_B,
                            H_A1, H_A2, H_B, H_A3, O_A1, O_B, O_A3, head_sections)

OUT_A2 = ["B3:1/2 D4:1/2 F#4:1 E4:1/2 D4:1/2 ^F#4:1",
          "E4:1/2 C4:1/2 E4:1 D#4:1/2 B3:1/2 D#4:1",
          "E4:1/2 F#4:1/2 G4:1/2 A4:1/2 >B4:1/2 G4:1/2 B4:1",
          "A4:1/2 G4:1/2 E4:1/2 C#4:1/2 F4:1/2 D4:1/2 B3:1/2 G#3:1/2"]
O_A2_R1 = ["Bm9", [(0, "C9#11"), (2, "B7b9")], "Em9", [(0, "A13"), (2, "C#7alt")]]
OUT_A3 = ["r:1/2 B3:1/2 C#4:1/2 D4:1/2 E4:1/2 F#4:1/2 D4:1/2 F#4:1/2",
          "F#4:1/4 G4:1/4 F4:1/2 C#4:1/2 F4:1/2 E4:1/2 C4:1/2 E4:1/2 G4:1/2",
          ">B4:1 A4:1/2 F#4:1/2 G4:1/2 E4:1/2 F#4:1/2 D4:1/2",
          "C#4:1/2 E4:1/2 A#3:1/2 C#4:1/2 ^B3:2"]
ANSWER_SHIFT = "E4:1/2 C4:1/2 E4:1 D#4:1/2 B3:1/2 ^D#4:1"


def build(out, iteration=1):
    sb = Song("juniper_20261229_umber_mountain_king", "Umber Mountain King", "B minor", 112,
              swing=0.5, seed=1229, style="minor soul-jazz boogaloo (straight 8ths)", source=SOURCE, iteration=iteration,
              form="intro(bass ostinato + guitar answer)-head A1 A2 B A3-bari solo(8, stop-time send-off)-Rhodes solo(8, bari answers)-breakdown(bass ostinato)-out head(new A2 sequence into E minor, guitar guide tones, Grieg crescendo)-coda")
    sb.hat_gain = -22
    sb.add_track("trk_bx", "Baritone Sax", 0, 67, "#4fc3f7", volume=124, pan=60, role="lead", lay=6, jit=5)
    sb.add_track("trk_ep", "Rhodes", 1, 4, "#81c784", volume=70, pan=44, lay=2, jit=4)
    sb.add_track("trk_gt", "Jazz Guitar", 2, 26, "#ffb74d", volume=62, pan=86, lay=4, jit=4)
    sb.add_track("trk_bs", "Fingered Bass", 3, 33, "#e57373", volume=100, pan=64, jit=3)
    sb.add_track("trk_dr", "Drum Kit", 9, 0, "#ba68c8", volume=86, pan=64, jit=3)

    s_in = sb.add_section("Intro", ["Bm9", [(0, "F#7alt"), (2, "C9#11")]], 0.4)
    a1, a2, b, a3 = head_sections(sb, "Head ", [("A1", H_A1), ("A2", H_A2), ("B", H_B), ("A3", H_A3)], [0.6, 0.65, 0.5, 0.75])
    s_sx = sb.add_section("Bari Solo", H_A1 + H_A2, 0.8)
    s_ep = sb.add_section("Rhodes Solo", H_B + H_A3, 0.65)
    s_bd = sb.add_section("Breakdown", ["Bm9", "Bm9", [(0, "C#7alt"), (2, "C9#11")], "F#7alt"], 0.35)
    o1, o2, ob, o3 = head_sections(sb, "Out ", [("A1", O_A1), ("A2", O_A2_R1), ("B", O_B), ("A3", O_A3)], [0.85, 0.85, 0.7, 0.95])
    s_co = sb.add_section("Coda", ["Bm9", "Bm6"], 0.4)

    # intro
    sb.mel("trk_bs", s_in, 0, "B2:1/2 C#3:1/2 D3:1/2 E3:1/2 F#3:1/2 D3:1/2 F#3:1 | F3:1/2 C#3:1/2 F3:1 E3:1/2 C3:1/2 F#2:1", vel=96, legato=0.85)
    sb.comp("trk_gt", s_in, 1, "chop", vel=52)
    sb.hit("trk_gt", (s_in + 1) * 4, 0.4, sb.chord_at(s_in + 1, 0), 56, 52, 64)
    sb.hit("trk_gt", (s_in + 1) * 4 + 2, 0.4, sb.chord_at(s_in + 1, 2), 58, 52, 64)
    sb.drums("trk_dr", s_in, 2, "boog", 0.5, crash=False)
    # head
    for st, ph in [(a1, A1), (a2, A2), (b, B), (a3, A3)]:
        sb.mel_bars("trk_bx", st, ph, vel=83, contour=1.5)
    sb.comp("trk_ep", a1, 8, "boog", vel=56)
    sb.comp("trk_gt", a1, 8, "chop", vel=50)
    sb.bass("trk_bs", a1, 8, "boog", vel=92)
    sb.drums("trk_dr", a1, 8, "boog", 0.65)
    sb.comp("trk_ep", b, 4, "sparse", vel=52)
    sb.bass("trk_bs", b, 4, "two", vel=90)
    sb.drums("trk_dr", b, 4, "boog", 0.45, crash=False)
    sb.comp("trk_ep", a3, 4, "boog", vel=58)
    sb.comp("trk_gt", a3, 4, "chop", vel=52)
    sb.bass("trk_bs", a3, 4, "boog", vel=94)
    sb.drums("trk_dr", a3, 4, "boog", 0.75)
    # bari solo: 2-bar stop-time send-off, then the groove
    sb.mel_bars("trk_bx", s_sx, SOLO_LEAD[:8], vel=85, contour=1.5)
    for k in range(2):
        bar = s_sx + k
        sb.hit("trk_ep", bar * 4, 0.5, sb.chord_at(bar, 0), 66, 50, 67)
        sb.hit("trk_gt", bar * 4, 0.4, sb.chord_at(bar, 0), 56, 52, 64)
        sb.add_note("trk_bs", bar * 4, 0.6, sb.root_pitch(sb.chord_at(bar, 0)), 100, swing=False)
        sb.add_note("trk_dr", bar * 4, 0.5, 36, 96, swing=False)
        sb.add_note("trk_dr", bar * 4, 1.2, 49 if k == 0 else 46, 76, swing=False)
        for bb in (1, 3):
            sb.add_note("trk_dr", bar * 4 + bb, 0.2, 44, 54, swing=False)
    sb.comp("trk_ep", s_sx + 2, 6, "boog", vel=54)
    sb.comp("trk_gt", s_sx + 2, 6, "chop", vel=48)
    sb.bass("trk_bs", s_sx + 2, 6, "boog", vel=94)
    sb.drums("trk_dr", s_sx + 2, 6, "boog", 0.8)
    # Rhodes solo, bari answers (straight fragment, then the half-step-shifted answer)
    sb.mel_bars("trk_ep", s_ep, SOLO_2[8:], vel=74)
    sb.mel("trk_bx", s_ep + 3, 0, ANSWER, vel=74)
    sb.mel("trk_bx", s_ep + 7, 0, ANSWER_B, vel=76)
    sb.comp("trk_gt", s_ep, 8, "chop", vel=50)
    sb.bass("trk_bs", s_ep, 8, "boog", vel=92)
    sb.drums("trk_dr", s_ep, 8, "boog", 0.65)
    # breakdown
    sb.mel("trk_bs", s_bd, 0, "B2:1/2 C#3:1/2 D3:1/2 E3:1/2 F#3:1/2 D3:1/2 F#3:1 | B2:1/2 C#3:1/2 D3:1/2 E3:1/2 F#3:1/2 D3:1/2 F#3:1 | F3:1/2 C#3:1/2 F3:1 E3:1/2 C3:1/2 E3:1 | F#2:2 C#3:1 A#2:1", vel=96, legato=0.85)
    sb.mel("trk_bx", s_bd + 1, 0, "r:2 F#4:1/2 D4:1/2 F#4:1", vel=72)
    sb.mel("trk_bx", s_bd + 3, 0, "r:2 F4:1/2 C#4:1/2 F4:1", vel=74)
    sb.drums("trk_dr", s_bd, 4, "boog", 0.35, crash=False)
    # out head - Grieg crescendo, guitar guide-tone countermelody
    for st, ph, v in [(o1, OA, 84), (o2, OUT_A2, 88), (ob, OB, 92), (o3, OUT_A3, 96)]:
        sb.mel_bars("trk_bx", st, ph, vel=v, contour=1.5)
    sb.comp("trk_ep", o1, 16, "boog", vel=58)
    sb.guide("trk_gt", o1, 16, vel=64, lo=52, hi=64)
    sb.bass("trk_bs", o1, 16, "boog", vel=96)
    sb.drums("trk_dr", o1, 16, "boog", 0.85)
    # coda
    sb.mel("trk_bx", s_co, 0, "B3:1/2 C#4:1/2 D4:1/2 E4:1/2 F#4:1/2 D4:1/2 F#4:1 | ^B3:3", vel=80)
    sb.comp("trk_ep", s_co, 2, "sparse", vel=48)
    sb.bass("trk_bs", s_co, 2, "pedal", vel=88, pedal=47)
    sb.drums("trk_dr", s_co, 1, "boog", 0.4, crash=False, fill=False)
    sb.add_note("trk_dr", (s_co + 1) * 4, 2, 49, 70, swing=False)
    sb.add_note("trk_dr", (s_co + 1) * 4, 0.5, 36, 80, swing=False)
    sb.export(out, "umber_mountain_king.mid")


if __name__ == "__main__":
    build(os.path.join(os.path.dirname(os.path.abspath(__file__)), "r1"))
