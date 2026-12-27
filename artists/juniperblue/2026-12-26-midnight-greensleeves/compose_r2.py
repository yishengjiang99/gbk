#!/usr/bin/env python3
"""
Midnight Greensleeves — Revision r2 (Day 2: melody phrasing, hand-written solos, arrangement contrast).
Source classic: Greensleeves (Traditional English, c. 1580, public domain).
Key: C Dorian / C minor | 3/4 jazz waltz | 132 BPM
"""
import os, sys
sys.path.insert(0, "/workspace/juniper-weekly/2026-12-26-midnight-greensleeves")
from compose_drafts import SongBuilder

def build_r2(out_dir):
    sb = SongBuilder(
        "juniper_20261226_midnight_greensleeves",
        "Midnight Greensleeves",
        "C Dorian", bpm=132, num=3, den=4, swing=0.61, seed=212,
        style="modal Dorian 3/4 jazz waltz",
        form=("intro(bass+piano, tenor hook pickup)-A1(tenor/piano/bass/brushes)-A2(piano answers)-"
              "B1(vibes enters)-B2-interlude(piano/vibes/bass)-tenor solo(hand-written, vibes out)-"
              "piano solo(hand-written RH, tenor out, vibes replies)-trading 2s(piano/vibes)-"
              "breakdown(bass feature)-out A3(vibes countermelody)-out B3(climax)-coda")
    )
    # Warmer balance: bring tenor + piano mids forward, ease bass a touch (still strong low end)
    sb.add_track("trk_ts", "Tenor Sax",      0, 66, "#4fc3f7", volume=96, pan=60, role="lead", lay=10, jit=6)
    sb.add_track("trk_pn", "Acoustic Piano", 1,  0, "#81c784", volume=80, pan=44, lay=2, jit=5)
    sb.add_track("trk_vb", "Vibraphone",     2, 11, "#ffb74d", volume=56, pan=84, lay=6, jit=5)
    sb.add_track("trk_bs", "Upright Bass",   3, 32, "#e57373", volume=78, pan=64, lay=0, jit=4)
    sb.add_track("trk_dr", "Jazz Kit",       9,  0, "#ba68c8", volume=84, pan=64, lay=0, jit=4)

    A_CHORDS_1 = [
        "Cm11", "F13", "BbMaj9", [(0.0, "Gm9"), (2.0, "C13")],
        "AbMaj7#11", "Fm9", "Dm7b5", "G7alt"
    ]
    A_CHORDS_2 = [
        "Cm9", "F13", [(0.0, "BbMaj9"), (2.0, "Am7b5")], "EbMaj9",
        "AbMaj7#11", [(0.0, "Dm7b5"), (1.5, "G7b9")], "Cm9", [(0.0, "Fm9"), (1.5, "Bb13")]
    ]
    B_CHORDS_1 = [
        "BbMaj9", "Am7b5", "AbMaj7#11", "G7alt",
        "Cm9", "F13", [(0.0, "Dm7b5"), (1.5, "G7alt")], [(0.0, "Cm9"), (2.0, "G7b9")]
    ]
    B_CHORDS_2 = [
        "BbMaj9", "Eb9#11", "AbMaj9", "Db9#11",
        "Cm9", "Fm9", [(0.0, "Dm7b5"), (1.5, "G7alt")], "Cm9"
    ]
    A_OUT_CHORDS = [
        "Cm11", "F13", [(0.0, "BbMaj9"), (2.0, "Eb9#11")], "AbMaj7#11",
        "Fm9", [(0.0, "Dm7b5"), (1.5, "G7b9")], "Cm9", [(0.0, "AbMaj7#11"), (1.5, "Db9#11")]
    ]

    s_intro = sb.add_section("Intro",        ["Cm11", "F13"], energy=0.25)
    s_a1    = sb.add_section("Head A1",      A_CHORDS_1, energy=0.52)
    s_a2    = sb.add_section("Head A2",      A_CHORDS_2, energy=0.62)
    s_b1    = sb.add_section("Head B1",      B_CHORDS_1, energy=0.72)
    s_b2    = sb.add_section("Head B2",      B_CHORDS_2, energy=0.78)
    s_int   = sb.add_section("Interlude",    ["Cm11", "F13", "AbMaj7#11", [(0.0, "Dm7b5"), (1.5, "G7alt")]], energy=0.35)
    s_tsolo = sb.add_section("Tenor Solo",   A_CHORDS_1 + A_CHORDS_2, energy=0.84)
    s_psolo = sb.add_section("Piano Solo",   B_CHORDS_1, energy=0.62)
    s_trade = sb.add_section("Trading Twos", ["Cm11", "F13", "Dm7b5", "G7alt"], energy=0.70)
    s_brk   = sb.add_section("Breakdown",    ["G7alt", "Cm11", "AbMaj7#11", "G7alt"], energy=0.22)
    s_oa3   = sb.add_section("Out Head A3",  A_OUT_CHORDS, energy=0.86)
    s_ob3   = sb.add_section("Out Head B3",  B_CHORDS_2, energy=0.92)
    s_coda  = sb.add_section("Coda",         ["Cm11", "F13", "AbMaj7#11", "Db9#11", "Cm11", "Cm9"], energy=0.28)

    def beats(text):
        tot = 0.0
        for tok in text.replace("|", " ").split():
            tok = tok.lstrip(">^~")
            d = tok.split(":")[1]
            tot += (float(d.split("/")[0]) / float(d.split("/")[1])) if "/" in d else float(d)
        return tot

    def check(name, text, expect):
        b = beats(text)
        if abs(b - expect) > 1e-6:
            print(f"{name}: {b} beats (window {expect})")

    # ---------------- HEAD MELODIES (phrasing: breaths, sustained cadences, anticipations) -------------
    # A1: plain, singing statement. Breath after the first 4-bar phrase; cadence note held.
    MEL_A1 = (
        "~C4:1 | >Eb4:2 F4:1 | ^G4:1.5 ~A4:0.5 G4:1 | F4:2 ~D4:0.5 r:0.5 | Bb3:1.5 ~C4:0.5 D4:1 | "
        ">Eb4:2 C4:1 | C4:1.5 ~B3:0.5 C4:1 | ^D4:2.5 ~B3:0.5 | G3:2"
    )
    # A2: answer. Upper-neighbour turn on G4, anticipations pushed across the barline (beat 3 -> next downbeat held)
    MEL_A2 = (
        "~C4:1 | >Eb4:1.5 F4:0.5 G4:1 | ^A4:0.5 G4:1 ~F4:0.5 G4:1 | F4:1.5 ~Eb4:0.5 D4:1 | Bb3:1 ~C4:1 D4:1 | "
        ">Eb4:1.5 D4:0.5 C4:1 | ~B3:0.5 C4:1 D4:0.5 Eb4:1 | ^D4:1.5 ~B3:0.5 G3:1 | ^C4:2"
    )
    # B1: "all my joy" — sustained Bb4 peak, breath, then the descending answer
    MEL_B1 = (
        "r:1 | >Bb4:2 ~A4:0.5 G4:0.5 | ^F4:2 ~D4:0.5 r:0.5 | Bb3:1.5 ~C4:0.5 D4:1 | >Eb4:2 C4:1 | "
        "C4:1.5 ~B3:0.5 C4:1 | ^D4:2.5 ~B3:0.5 | G3:2 r:1 | r:2"
    )
    # B2: syncopated answer — pickup on the 'and' of 3, bluesy Gb passing fill, held final C4
    MEL_B2 = (
        "r:0.5 ~G4:0.5 | >Bb4:1.5 ~A4:0.5 G4:0.5 ~F4:0.5 | ^F4:1.5 ~Eb4:0.5 D4:1 | Bb3:1 ~C4:0.5 D4:1 ~Eb4:0.5 | "
        ">Eb4:1.5 D4:0.5 C4:1 | ~B3:0.5 C4:0.5 D4:1 Eb4:0.5 ~D4:0.5 | ^C4:1.5 ~B3:0.5 G3:1 | ^C4:2.5 r:0.5 | r:2"
    )

    # ---------------- INTRO (2 bars): bass + piano only; tenor states a soft hook pickup in bar 2 ------
    sb.walk_bass_waltz("trk_bs", s_intro, 2, vel=74, mode="pedal", pedal_pitch=43)  # G2 pedal (>= E2)
    sb.comp_waltz("trk_pn", s_intro, 2, vel=44, pattern="sparse")

    # ---------------- HEAD A1 -----------------------------------------------------------------------
    check("A1", MEL_A1, 24)
    sb.mel("trk_ts", s_a1 - 1, 2.0, MEL_A1, vel=78, contour=1.6)
    sb.comp_waltz("trk_pn", s_a1, 8, vel=50, pattern="standard")
    sb.mel("trk_pn", s_a1 + 7, 2.0, "~B3:0.5 D4:0.5 F4:1", vel=54)
    sb.walk_bass_waltz("trk_bs", s_a1, 8, vel=82, mode="walk")
    sb.drums_waltz("trk_dr", s_a1, 8, energy=0.44, brush=True)

    # ---------------- HEAD A2 -----------------------------------------------------------------------
    check("A2", MEL_A2, 24)
    sb.mel("trk_ts", s_a2 - 1, 2.0, MEL_A2, vel=82, contour=1.6)
    sb.comp_waltz("trk_pn", s_a2, 8, vel=54, pattern="standard")
    sb.mel("trk_pn", s_a2 + 7, 2.5, "~Eb4:0.5 F4:0.5", vel=58)
    sb.walk_bass_waltz("trk_bs", s_a2, 8, vel=84, mode="walk")
    sb.drums_waltz("trk_dr", s_a2, 8, energy=0.54, brush=True)
    # brush pickup into B1 (last bar of A2): soft snare sweep on 3 & 3-and
    sb.add_note("trk_dr", (s_a2 + 7) * 3 + 2.5, 0.25, 38, 48)

    # ---------------- HEAD B1: vibes enters --------------------------------------------------------
    check("B1", MEL_B1, 24)
    sb.mel("trk_ts", s_b1 - 1, 2.0, MEL_B1, vel=86, contour=1.6)
    sb.comp_waltz("trk_pn", s_b1, 8, vel=54, pattern="standard")
    sb.comp_waltz("trk_vb", s_b1, 8, vel=46, lo=52, hi=67, pattern="pad")
    sb.mel("trk_pn", s_b1 + 7, 0.5, "~D4:0.5 Eb4:0.5 F4:0.5 G4:1", vel=58)
    sb.walk_bass_waltz("trk_bs", s_b1, 8, vel=86, mode="walk")
    sb.drums_waltz("trk_dr", s_b1, 8, energy=0.66, brush=False)

    # ---------------- HEAD B2 -----------------------------------------------------------------------
    check("B2", MEL_B2, 24)
    sb.mel("trk_ts", s_b2 - 1, 2.0, MEL_B2, vel=88, contour=1.6)
    sb.comp_waltz("trk_pn", s_b2, 8, vel=58, pattern="standard")
    sb.comp_waltz("trk_vb", s_b2, 8, vel=48, lo=52, hi=67, pattern="pad")
    sb.walk_bass_waltz("trk_bs", s_b2, 8, vel=88, mode="walk")
    sb.drums_waltz("trk_dr", s_b2, 8, energy=0.72, brush=False)

    # ---------------- INTERLUDE: tenor + drums drop out; vibes carries a fragment of the hook --------
    sb.comp_waltz("trk_pn", s_int, 4, vel=44, pattern="sparse")
    sb.mel("trk_vb", s_int, 0.5, "~G4:1.5 A4:0.5 G4:1 | F4:2 ~D4:1 | Eb4:1.5 ~D4:0.5 C4:1 | ^D4:2 ~B3:1", vel=52)
    sb.walk_bass_waltz("trk_bs", s_int, 4, vel=76, mode="pedal", pedal_pitch=43)

    # ---------------- TENOR SOLO (16 bars), hand-written, narrative arc ------------------------------
    # 1-4  statement: the rising Greensleeves cell (C-Eb-F-G), sung long, answered by a sigh down to Bb3
    # 5-8  development: triplet pickup, enclosure of D4, sequence a third lower, half-cadence breath on D4
    # 9-12 tension: cross-barline anticipations, climb to the Bb4 peak (bar 12), chromatic enclosure
    # 13-16 release: descending line back into the hook fragment (G-A-G / F-D), settle on Eb4
    TSOLO = (
        "r:1 ~C4:0.5 Eb4:0.5 F4:1 | >G4:1.5 ~A4:0.5 G4:1 | F4:2 ~D4:0.5 r:0.5 | Bb3:1 ~C4:0.5 D4:1.5 | "
        ">Eb4:2 C4:0.5 r:0.5 | D4:1/3 Eb4:1/3 F4:1/3 G4:1 ~F4:0.5 Eb4:0.5 | E4:0.5 F4:0.5 Eb4:0.5 D4:1.5 | ^D4:2 r:1 | "
        "r:0.5 G3:0.5 Bb3:0.5 C4:0.5 D4:1 | Eb4:1 F4:0.5 G4:1 A4:0.5 | >F4:0.5 G4:0.5 A4:0.5 ^Bb4:1.5 | Ab4:1 G4:0.5 ~F4:0.5 Eb4:1 | "
        "D4:1 C4:0.5 ~B3:0.5 A3:1 | ~G3:0.5 B3:0.5 D4:1 F4:1 | Eb4:1 D4:0.5 C4:0.5 ~B3:1 | ^C4:2.5 r:0.5"
    )
    check("TSOLO", TSOLO, 48)
    sb.mel("trk_ts", s_tsolo, 0.0, TSOLO, vel=86, contour=1.5, legato=0.9)
    sb.comp_waltz("trk_pn", s_tsolo, 16, vel=54, pattern="standard")
    sb.walk_bass_waltz("trk_bs", s_tsolo, 16, vel=88, mode="walk")
    sb.drums_waltz("trk_dr", s_tsolo, 16, energy=0.76, brush=False)
    # drum pickup into the solo's second chorus (bar 8 -> 9): snare + low tom
    sb.add_note("trk_dr", (s_tsolo + 8) * 3 + 0.0, 0.3, 45, 62)  # crash-free accent on low tom with downbeat

    # ---------------- PIANO SOLO (8 bars, B changes): hand-written RH; LH sparse shells; tenor OUT ----
    # 1-4  lyrical B-theme paraphrase in the piano's warm middle, triplet turn, breath
    # 5-8  development: bebop enclosure, syncopated anticipation, descending release to C4
    PSOLO = (
        "r:0.5 ~D4:0.5 F4:0.5 G4:0.5 Bb4:1 | >Bb4:1.5 ~A4:0.5 G4:1 | F4:1.5 ~Eb4:0.5 D4:1 | ^C4:2 r:1 | "
        "r:0.5 Eb4:0.5 F4:1/3 G4:1/3 Ab4:1/3 G4:1 | F4:0.5 Eb4:0.5 D4:1 ~C4:0.5 B3:0.5 | C4:1 D4:0.5 Eb4:0.5 F4:1 | ^Eb4:1.5 D4:0.5 C4:1"
    )
    check("PSOLO", PSOLO, 24)
    sb.mel("trk_pn", s_psolo, 0.0, PSOLO, vel=74, contour=1.4, legato=0.9)
    # LH shells (3rds/7ths) on beats 1 and 2-and, only under the solo — keeps harmony without crowding
    LH = [(48, 55), (45, 52), (44, 51), (43, 53), (48, 55), (45, 51), (50, 56), (43, 53)]
    for i, (a, b) in enumerate(LH):
        st = (s_psolo + i) * 3
        sb.add_note("trk_pn", st, 1.3, a, 50); sb.add_note("trk_pn", st, 1.3, b, 48)
        if i % 2 == 1:
            sb.add_note("trk_pn", st + 2.0, 0.8, a, 44); sb.add_note("trk_pn", st + 2.0, 0.8, b, 43)
    # vibes: sparse conversational replies in the piano's breaths (bars 4 and 8)
    sb.mel("trk_vb", s_psolo + 3, 2.0, "~G4:0.5 F4:0.5", vel=48)
    sb.mel("trk_vb", s_psolo + 7, 2.5, "~D4:0.5", vel=46)
    sb.walk_bass_waltz("trk_bs", s_psolo, 8, vel=84, mode="walk")
    sb.drums_waltz("trk_dr", s_psolo, 8, energy=0.52, brush=True)

    # ---------------- TRADING TWOS (4 bars): piano 2 / vibes 2, interactive build --------------------
    TR_PN = "Eb4:0.5 F4:0.5 G4:1 A4:0.5 G4:0.5 | F4:1 ~Eb4:0.5 D4:0.5 C4:1"
    TR_VB = "r:0.5 ~G4:0.5 Bb4:1 A4:0.5 G4:0.5 | F4:0.5 Eb4:0.5 D4:1 ~B3:0.5 D4:0.5"
    check("TR_PN", TR_PN, 6); check("TR_VB", TR_VB, 6)
    sb.mel("trk_pn", s_trade, 0.0, TR_PN, vel=76, contour=1.4)
    sb.mel("trk_vb", s_trade + 2, 0.0, TR_VB, vel=58, contour=1.3)
    # LH shells under piano's two bars; piano comp under vibes' two bars
    for i, (a, b) in enumerate([(48, 55), (45, 51)]):
        st = (s_trade + i) * 3
        sb.add_note("trk_pn", st, 1.4, a, 48); sb.add_note("trk_pn", st, 1.4, b, 46)
    sb.comp_waltz("trk_pn", s_trade + 2, 2, vel=52, pattern="standard")
    sb.walk_bass_waltz("trk_bs", s_trade, 4, vel=86, mode="walk")
    sb.drums_waltz("trk_dr", s_trade, 4, energy=0.66, brush=False)
    # fill into the breakdown: snare -> low toms, decrescendo
    sb.add_note("trk_dr", (s_trade + 3) * 3 + 2.5, 0.25, 43, 48)

    # ---------------- BREAKDOWN (4 bars): bass feature, piano shells, drums out ----------------------
    # Hand-written bass solo: G pedal dominant -> rising Dorian line -> sigh -> chromatic approach back to G
    BFEAT = [
        (43, 1.5, 80), (50, 0.5, 70), (53, 1.0, 74),        # G2 . D3 F3
        (55, 1.0, 78), (51, 0.5, 68), (48, 1.5, 74),        # G3 Eb3 C3
        (44, 1.0, 72), (48, 0.5, 66), (51, 1.0, 72), (53, 0.5, 68),  # Ab2 C3 Eb3 F3
        (50, 0.5, 70), (47, 0.5, 66), (45, 0.5, 68), (43, 1.5, 78),  # D3 B2 A2 G2
    ]
    pos = s_brk * 3
    for p, d, v in BFEAT:
        sb.add_note("trk_bs", pos, d * 0.92, p, v)
        pos += d
    assert abs(pos - (s_brk + 4) * 3) < 1e-6
    sb.comp_waltz("trk_pn", s_brk, 4, vel=42, pattern="sparse")

    # ---------------- OUT HEAD A3: full band, displaced return + vibes countermelody -----------------
    MEL_A3 = (
        "r:0.5 ~C4:0.5 | >Eb4:1.5 F4:1 ~G4:0.5 | ^G4:1 A4:0.5 ~G4:0.5 F4:1 | F4:1.5 ~Eb4:0.5 D4:1 | Bb3:1.5 ~C4:0.5 D4:1 | "
        ">Eb4:2 C4:1 | C4:1 ~D4:1 Eb4:1 | ^D4:2.5 ~B3:0.5 | ^C4:2"
    )
    VB_CTR_A3 = (
        "r:2 G3:1 | C4:2.5 r:0.5 | Eb4:1.5 D4:0.5 C4:1 | D4:2 Bb3:1 | "
        "C4:2 G3:1 | Ab3:2 F3:1 | G3:1.5 F3:0.5 Eb3:1 | F3:1 G3:1 r:1"
    )
    check("A3", MEL_A3, 24)
    sb.mel("trk_ts", s_oa3 - 1, 2.0, MEL_A3, vel=90, contour=1.6)
    sb.mel("trk_vb", s_oa3, 0.0, VB_CTR_A3, vel=54)
    sb.comp_waltz("trk_pn", s_oa3, 8, vel=58, pattern="standard")
    sb.walk_bass_waltz("trk_bs", s_oa3, 8, vel=90, mode="walk")
    sb.drums_waltz("trk_dr", s_oa3, 8, energy=0.80, brush=False)
    # pickup fill into out head (last bar of breakdown): low tom -> snare crescendo
    sb.add_note("trk_dr", (s_brk + 3) * 3 + 1.5, 0.25, 43, 44)
    sb.add_note("trk_dr", (s_brk + 3) * 3 + 2.0, 0.25, 38, 52)
    sb.add_note("trk_dr", (s_brk + 3) * 3 + 2.5, 0.25, 38, 62)

    # ---------------- OUT HEAD B3: climax, vibes countermelody continues in contrary motion ----------
    MEL_B3 = (
        "r:0.5 ~G4:0.5 | >Bb4:2 ~A4:0.5 G4:0.5 | ^F4:1.5 ~G4:0.5 D4:1 | Bb3:1.5 ~C4:0.5 D4:1 | >Eb4:2 C4:1 | "
        "~B3:0.5 C4:1 D4:0.5 Eb4:1 | ^D4:1.5 ~B3:0.5 G3:1 | ^C4:2.5 r:0.5 | r:2"
    )
    VB_CTR_B3 = (
        "r:2 D4:1 | F4:2 Eb4:1 | D4:2 Bb3:1 | G3:1.5 Ab3:0.5 Bb3:1 | "
        "C4:2 G3:1 | G3:1.5 F3:0.5 Eb3:1 | F3:1 G3:1 Ab3:1 | G3:2.5 r:0.5"
    )
    check("B3", MEL_B3, 24)
    sb.mel("trk_ts", s_ob3 - 1, 2.0, MEL_B3, vel=94, contour=1.7)
    sb.mel("trk_vb", s_ob3, 0.0, VB_CTR_B3, vel=54)
    sb.comp_waltz("trk_pn", s_ob3, 8, vel=62, pattern="standard")
    sb.walk_bass_waltz("trk_bs", s_ob3, 8, vel=92, mode="walk")
    sb.drums_waltz("trk_dr", s_ob3, 8, energy=0.86, brush=False)

    # ---------------- CODA: drums out, hushed hook echo, ritardando-like held notes, final Cm9 --------
    MEL_CODA = (
        "~C4:1 | >Eb4:2 F4:1 | ^G4:1.5 ~A4:0.5 G4:1 | F4:2.5 r:0.5 | Eb4:1.5 ~D4:0.5 C4:1 | ^C4:3 | ~C4:3"
    )
    check("CODA", MEL_CODA, 19)
    sb.mel("trk_ts", s_coda - 1, 2.0, MEL_CODA, vel=66, contour=1.4)
    sb.comp_waltz("trk_pn", s_coda, 6, vel=42, pattern="sparse")
    # bass: G2 pedal for the tag, dropping to the low C2 root only on the final chord for weight
    sb.walk_bass_waltz("trk_bs", s_coda, 5, vel=72, mode="pedal", pedal_pitch=43)
    sb.add_note("trk_bs", (s_coda + 5) * 3, 2.9, 36, 78)

    sb.export(out_dir, "midnight_greensleeves.mid")
    # mark iteration
    import json
    pj = os.path.join(out_dir, "project.json")
    proj = json.load(open(pj))
    proj["meta"]["descriptors"]["iteration"] = 2
    proj["revision"] = 2
    json.dump(proj, open(pj, "w"), indent=2)


if __name__ == "__main__":
    build_r2(sys.argv[1] if len(sys.argv) > 1 else "/workspace/juniper-weekly/2026-12-26-midnight-greensleeves/r2")
