#!/usr/bin/env python3
"""
Midnight Greensleeves — Revision r1 (Day 1 deepened revision of d1).
Source classic: Greensleeves (Traditional English, c. 1580, public domain).
Key: C Dorian / C minor | 3/4 jazz waltz | 132 BPM
Deepenings over d1:
  1. Richer jazz reharmonization: 2-chords-per-bar turnarounds (Dm7b5->G7alt, Fm9->Bb13 backdoor,
     AbMaj7#11->Db9#11 tritone sub, Cm9->Am7b5->Dm7b5->G7alt) and smoother voice-leading.
  2. Bill Evans-style piano answer fills in melody breath gaps (call-and-response).
  3. Vibes countermelody brought into warm C4-A4 register (0% >= C5, max pitch Bb4=70).
  4. Wider dynamic arc across sections (softer Intro/Interlude/Breakdown/Coda, lifted Out Head climax).
  5. Deeper Blue Note-style Coda tag with tritone-sub resolution to Cm9.
"""
import os, sys
sys.path.insert(0, "/workspace/juniper-weekly/2026-12-26-midnight-greensleeves")
from compose_drafts import SongBuilder

def build_r1(out_dir):
    sb = SongBuilder(
        "juniper_20261226_midnight_greensleeves",
        "Midnight Greensleeves",
        "C Dorian", bpm=132, num=3, den=4, swing=0.61, seed=111,
        style="modal Dorian 3/4 jazz waltz",
        form="intro-A1(Dorian)-A2(ii-V reharm)-B1(chromatic bass)-B2(tritone sub)-interlude-tenor solo-piano/vibes solo-breakdown-out A3(countermelody)-out B3(backdoor climax)-coda(tag)"
    )
    # Warm, full, dark-without-muddy balance
    sb.add_track("trk_ts", "Tenor Sax",     0, 66, "#4fc3f7", volume=88, pan=60, role="lead", lay=10, jit=6)
    sb.add_track("trk_pn", "Acoustic Piano",1,  0, "#81c784", volume=70, pan=44, lay=2, jit=5)
    sb.add_track("trk_vb", "Vibraphone",    2, 11, "#ffb74d", volume=58, pan=84, lay=6, jit=5)
    sb.add_track("trk_bs", "Upright Bass",  3, 32, "#e57373", volume=92, pan=64, lay=0, jit=4)
    sb.add_track("trk_dr", "Jazz Kit",      9,  0, "#ba68c8", volume=88, pan=64, lay=0, jit=4)

    # Deepened jazz reharmonizations with 2-chord turnarounds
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

    s_intro = sb.add_section("Intro",       ["Cm11", "F13"], energy=0.25)
    s_a1    = sb.add_section("Head A1",     A_CHORDS_1, energy=0.52)
    s_a2    = sb.add_section("Head A2",     A_CHORDS_2, energy=0.62)
    s_b1    = sb.add_section("Head B1",     B_CHORDS_1, energy=0.72)
    s_b2    = sb.add_section("Head B2",     B_CHORDS_2, energy=0.78)
    s_int   = sb.add_section("Interlude",   ["Cm11", "F13", "AbMaj7#11", [(0.0, "Dm7b5"), (1.5, "G7alt")]], energy=0.35)
    s_tsolo = sb.add_section("Tenor Solo",  A_CHORDS_1 + A_CHORDS_2, energy=0.84)
    s_psolo = sb.add_section("Piano Solo",  B_CHORDS_1 + ["Cm11", "F13", "Dm7b5", "G7alt"], energy=0.62)
    s_brk   = sb.add_section("Breakdown",   ["G7alt", "Cm11", "AbMaj7#11", "G7alt"], energy=0.22)
    s_oa3   = sb.add_section("Out Head A3", A_OUT_CHORDS, energy=0.86)
    s_ob3   = sb.add_section("Out Head B3", B_CHORDS_2, energy=0.92)
    s_coda  = sb.add_section("Coda",        ["Cm11", "F13", "AbMaj7#11", "Db9#11", "Cm11", "Cm9"], energy=0.28)

    # Melodies with wider dynamic expression (>, ~, ^) and authentic Greensleeves contour
    MEL_A1 = (
        "~C4:1 | >Eb4:2 F4:1 | ^G4:1.5 ~A4:0.5 G4:1 | F4:2 ~D4:1 | Bb3:1.5 ~C4:0.5 D4:1 | "
        ">Eb4:2 C4:1 | C4:1.5 ~B3:0.5 C4:1 | ^D4:2 ~B3:1 | G3:2"
    )
    MEL_A2 = (
        "~C4:1 | >Eb4:1.5 F4:0.5 G4:1 | ^A4:0.5 G4:1 ~F4:0.5 G4:1 | F4:1.5 ~Eb4:0.5 D4:1 | Bb3:1 ~C4:1 D4:1 | "
        ">Eb4:1.5 D4:0.5 C4:1 | ~B3:0.5 C4:1 D4:0.5 Eb4:1 | ^D4:1.5 ~B3:0.5 G3:1 | ^C4:2"
    )
    MEL_B1 = (
        "r:1 | >Bb4:1.5 ~A4:0.5 G4:1 | ^F4:2 ~D4:1 | Bb3:1.5 ~C4:0.5 D4:1 | >Eb4:2 C4:1 | "
        "C4:1.5 ~B3:0.5 C4:1 | ^D4:2 ~B3:1 | G3:2 r:1 | r:2"
    )
    MEL_B2 = (
        "r:0.5 ~G4:0.5 | >Bb4:1 ~A4:0.5 G4:1 ~F4:0.5 | ^F4:1.5 ~Eb4:0.5 D4:1 | Bb3:1 ~C4:0.5 D4:1.5 | "
        ">Eb4:1.5 D4:0.5 C4:1 | ~B3:0.5 C4:0.5 D4:1 Eb4:0.5 ~D4:0.5 | ^C4:1.5 ~B3:0.5 G3:1 | ^C4:2.5 r:0.5 | r:2"
    )

    # Intro (2 bars): soft dark pedal vamp (2 tracks)
    sb.walk_bass_waltz("trk_bs", s_intro, 2, vel=76, mode="pedal", pedal_pitch=36)
    sb.comp_waltz("trk_pn", s_intro, 2, vel=44, pattern="sparse")

    # Head A1 (8 bars): Tenor + Piano + Bass + Drums (4 tracks) + piano answer fill in bar 8
    sb.mel("trk_ts", s_a1 - 1, 2.0, MEL_A1, vel=78, contour=1.6)
    sb.comp_waltz("trk_pn", s_a1, 8, vel=50, pattern="standard")
    sb.mel("trk_pn", s_a1 + 7, 1.0, "~B3:0.5 D4:0.5 F4:1", vel=54)
    sb.walk_bass_waltz("trk_bs", s_a1, 8, vel=84, mode="walk")
    sb.drums_waltz("trk_dr", s_a1, 8, energy=0.46, brush=True)

    # Head A2 (8 bars): Tenor + Piano + Bass + Drums (4 tracks) + piano answer fill in bar 8
    sb.mel("trk_ts", s_a2 - 1, 2.0, MEL_A2, vel=82, contour=1.6)
    sb.comp_waltz("trk_pn", s_a2, 8, vel=54, pattern="standard")
    sb.mel("trk_pn", s_a2 + 7, 1.0, "~Eb4:0.5 F4:0.5 G4:1", vel=58)
    sb.walk_bass_waltz("trk_bs", s_a2, 8, vel=86, mode="walk")
    sb.drums_waltz("trk_dr", s_a2, 8, energy=0.56, brush=True)

    # Head B1 (8 bars): All 5 tracks, Vibes enters with warm pad + bar 8 answer fill
    sb.mel("trk_ts", s_b1 - 1, 2.0, MEL_B1, vel=86, contour=1.6)
    sb.comp_waltz("trk_pn", s_b1, 8, vel=54, pattern="standard")
    sb.comp_waltz("trk_vb", s_b1, 8, vel=46, lo=52, hi=67, pattern="pad")
    sb.mel("trk_pn", s_b1 + 7, 0.5, "~D4:0.5 Eb4:0.5 F4:0.5 G4:1", vel=58)
    sb.walk_bass_waltz("trk_bs", s_b1, 8, vel=88, mode="walk")
    sb.drums_waltz("trk_dr", s_b1, 8, energy=0.68, brush=False)

    # Head B2 (8 bars): All 5 tracks
    sb.mel("trk_ts", s_b2 - 1, 2.0, MEL_B2, vel=88, contour=1.6)
    sb.comp_waltz("trk_pn", s_b2, 8, vel=58, pattern="standard")
    sb.comp_waltz("trk_vb", s_b2, 8, vel=48, lo=52, hi=67, pattern="pad")
    sb.walk_bass_waltz("trk_bs", s_b2, 8, vel=90, mode="walk")
    sb.drums_waltz("trk_dr", s_b2, 8, energy=0.74, brush=False)

    # Interlude (4 bars): 3 tracks (Piano + Vibes + Bass), intimate texture drop
    sb.comp_waltz("trk_pn", s_int, 4, vel=44, pattern="sparse")
    sb.mel("trk_vb", s_int, 0.0, "~G4:1.5 A4:0.5 G4:1 | F4:2 ~D4:1 | Eb4:1.5 ~D4:0.5 C4:1 | ^D4:2 ~B3:1", vel=54)
    sb.walk_bass_waltz("trk_bs", s_int, 4, vel=78, mode="pedal", pedal_pitch=36)

    # Tenor Solo (16 bars): Hand-written lyrical waltz solo quoting Greensleeves cells
    TSOLO = (
        "r:0.5 ~C4:0.5 Eb4:1 F4:1 | >G4:1.5 ~A4:0.5 G4:0.5 F4:0.5 | Eb4:1 D4:1 ~Bb3:1 | C4:1.5 ~D4:0.5 Eb4:1 | "
        ">F4:1 G4:0.5 ~Ab4:0.5 G4:1 | F4:1 ~Eb4:1 D4:1 | C4:1.5 ~B3:0.5 C4:1 | ^D4:2 ~G3:1 | "
        "r:0.5 ~G3:0.5 C4:0.5 D4:0.5 Eb4:1 | >G4:1 F4:0.5 ~Eb4:0.5 D4:1 | F4:1.5 ~G4:0.5 A4:1 | >Bb4:1.5 ~A4:0.5 G4:1 | "
        "Ab4:1 G4:0.5 ~F4:0.5 Eb4:1 | D4:1 C4:0.5 ~B3:0.5 A3:1 | ~G3:0.5 B3:0.5 D4:1 F4:1 | ^Eb4:2 ~C4:1"
    )
    sb.mel("trk_ts", s_tsolo, 0.0, TSOLO, vel=86, contour=1.6)
    sb.comp_waltz("trk_pn", s_tsolo, 16, vel=56, pattern="standard")
    sb.walk_bass_waltz("trk_bs", s_tsolo, 16, vel=90, mode="walk")
    sb.drums_waltz("trk_dr", s_tsolo, 16, energy=0.78, brush=False)

    # Piano / Vibes Solo (12 bars): Tenor rests, Vibes plays lyrical solo, Tenor answers at bars 11-12
    sb.comp_waltz("trk_pn", s_psolo, 12, vel=52, pattern="standard")
    PSOLO_VB = (
        "r:0.5 ~F4:0.5 G4:1 A4:1 | >Bb4:1.5 ~A4:0.5 G4:1 | F4:1.5 ~Eb4:0.5 D4:1 | ^C4:2 r:1 | "
        "r:1 ~Eb4:1 F4:1 | >G4:1.5 ~F4:0.5 Eb4:1 | D4:1.5 ~C4:0.5 B3:1 | ^C4:2 r:1 | "
        ">G4:1.5 ~A4:0.5 G4:1 | F4:2 ~D4:1 | r:3 | r:3"
    )
    sb.mel("trk_vb", s_psolo, 0.0, PSOLO_VB, vel=58)
    sb.mel("trk_ts", s_psolo + 10, 0.0, "r:1 ~C4:1 Eb4:1 | ^D4:2 ~G3:1", vel=74)
    sb.walk_bass_waltz("trk_bs", s_psolo, 12, vel=86, mode="walk")
    sb.drums_waltz("trk_dr", s_psolo, 12, energy=0.58, brush=True)

    # Breakdown (4 bars): 2 tracks (Bass + Piano), hushed dominant G pedal
    sb.walk_bass_waltz("trk_bs", s_brk, 4, vel=74, mode="pedal", pedal_pitch=43)
    sb.comp_waltz("trk_pn", s_brk, 4, vel=42, pattern="sparse")

    # Out Head A3 (8 bars): Full 5 tracks, displaced return + warm mid-register Vibes countermelody (strictly <= A4!)
    MEL_A3 = (
        "r:0.5 ~C4:0.5 | >Eb4:1.5 F4:1 ~G4:0.5 | ^G4:1 A4:0.5 ~G4:0.5 F4:1 | F4:1.5 ~Eb4:0.5 D4:1 | Bb3:1.5 ~C4:0.5 D4:1 | "
        ">Eb4:2 C4:1 | C4:1 ~D4:1 Eb4:1 | ^D4:2 ~B3:1 | ^C4:2"
    )
    VB_CTR_A3 = (
        "r:2 G3:1 | C4:2 D4:1 | Eb4:1.5 F4:0.5 Eb4:1 | D4:2 Bb3:1 | "
        "C4:2 G3:1 | Ab3:2 F3:1 | G3:2 F3:1 | Eb4:2 r:1"
    )
    sb.mel("trk_ts", s_oa3 - 1, 2.0, MEL_A3, vel=90, contour=1.6)
    sb.mel("trk_vb", s_oa3, 0.0, VB_CTR_A3, vel=54, shift=0)
    sb.comp_waltz("trk_pn", s_oa3, 8, vel=58, pattern="standard")
    sb.walk_bass_waltz("trk_bs", s_oa3, 8, vel=92, mode="walk")
    sb.drums_waltz("trk_dr", s_oa3, 8, energy=0.82, brush=False)

    # Out Head B3 (8 bars): Full 5 tracks climax with expressive turn on Bb4
    MEL_B3 = (
        "r:0.5 ~G4:0.5 | >Bb4:1.5 ~A4:0.5 G4:1 | ^F4:1.5 ~G4:0.5 D4:1 | Bb3:1.5 ~C4:0.5 D4:1 | >Eb4:2 C4:1 | "
        "~B3:0.5 C4:1 D4:0.5 Eb4:1 | ^D4:1.5 ~B3:0.5 G3:1 | ^C4:2.5 r:0.5 | r:2"
    )
    sb.mel("trk_ts", s_ob3 - 1, 2.0, MEL_B3, vel=94, contour=1.7)
    sb.comp_waltz("trk_vb", s_ob3, 8, vel=52, lo=52, hi=67, pattern="pad")
    sb.comp_waltz("trk_pn", s_ob3, 8, vel=62, pattern="standard")
    sb.walk_bass_waltz("trk_bs", s_ob3, 8, vel=94, mode="walk")
    sb.drums_waltz("trk_dr", s_ob3, 8, energy=0.86, brush=False)

    # Coda (6 bars): Drums out, hushed hook echo + tritone-sub tag resolving to warm Cm9
    MEL_CODA = (
        "~C4:1 | >Eb4:2 F4:1 | ^G4:1.5 ~A4:0.5 G4:1 | F4:2 ~D4:1 | Eb4:1.5 ~D4:0.5 C4:1 | ^C4:3 | ~C4:2.5"
    )
    sb.mel("trk_ts", s_coda - 1, 2.0, MEL_CODA, vel=68, contour=1.4)
    sb.comp_waltz("trk_pn", s_coda, 6, vel=42, pattern="sparse")
    sb.walk_bass_waltz("trk_bs", s_coda, 6, vel=74, mode="pedal", pedal_pitch=36)

    sb.export(out_dir, "midnight_greensleeves.mid")


if __name__ == "__main__":
    build_r1("/workspace/juniper-weekly/2026-12-26-midnight-greensleeves/r1")
