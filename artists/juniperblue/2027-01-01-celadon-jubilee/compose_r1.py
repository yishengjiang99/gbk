#!/usr/bin/env python3
"""
Celadon Jubilee - Day 1 revision r1 of d1 (D major hard bop).
Source: Ode to Joy, Ludwig van Beethoven, Symphony No. 9, Op. 125 (1822-1824), public domain.
Deepens harmony with new French-horn solo changes and a flat-VI sequence;
adds a stop-time solo send-off, a clarinet/drum trade and a four-bar climax tag.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from compose_drafts import *

VOLUMES = {"trk_lead":120, "trk_other":106, "trk_keys":105, "trk_bs":66, "trk_dr":112}

# Reharmonized French-horn chorus (written in C, transposed to D by the builder).
HORN_CHANGES = [
 ch("Am9 Fmaj9 | Bm7b5 G13 | Cmaj9 Fmaj7#11 | Fmaj9 G13"),
 ch("Am9 Bbmaj7#11 | Gm9 C13 | Dm9 D13 | Dm9 G7alt C6/9"),
 ch("Fmaj7#11 Am9 | Dm9 Fmaj9 | Bbmaj7#11 G13 | Am9 Db9#11"),
 ch("Cmaj9 Dm9 | G13 Cmaj9 | Dm9 Cmaj9 | Bm7b5 G13 C6/9"),
]

def build(out, iteration=1):
    s=new_song("bop","r1","intro-head AABA-clarinet solo(stop-time opening)-French horn solo(reharmonized)-breakdown-drum trade-out head-flat-VI tag-coda",revision=iteration)
    a=s.sec("Intro",ch("Dm9 G13 | Dm9 Db9#11"),.45)
    s.play("trk_bs",a,"""
D2:1 A2:1 G2:1 B2:1 |
D3:1/2 C3:1/2 A2:1 Db3:1 G2:1
""",vel=91)
    s.play("trk_other",a,"""
r:4 |
D4:1/2 E4:1/2 F4:1 G3:1 r:1
""",vel=70)
    s.comp("trk_keys",a,2,"swing",vel=51,lo=52,hi=68)
    s.drums("trk_dr",a,2,"swing",.35,crash=False,fill=False)

    heads=[("A1",A1,HA1),("A2",A2,HA2),("B",B,HB),("A3",A3,HA3)]
    for i,(n,m,c) in enumerate(heads):
        b=s.sec("Head "+n,c)
        s.play("trk_lead",b,m,vel=82+i)
        s.rhythm(b,4,"sparse" if n=="B" else "head",energy=.55)
        if n=="B":
            s.play("trk_other",b,"""
r:4 | r:2 A3:1 C4:1 | r:4 | r:2 G3:1 F3:1
""",vel=65)
        if n=="A3":
            s.play("trk_other",b,"""
A3:2 r:2 | D4:2 B3:1 r:1 | C4:2 r:2 | A3:1 B3:1 G3:2
""",vel=67)

    for i,c in enumerate([HA1,HA2,HB,HA3]):
        b=s.sec("Clarinet Solo %d"%(i+1),c,.75)
        s.play("trk_lead",b,SOLO_D1[i*4:i*4+4],vel=80+i*3)
        if i==0:
            # Send-off: two bars of stop-time, clarinet alone between band punches.
            for k in range(2):
                st=(b+k)*4
                s.hit("trk_keys",st,.45,s.chord_at(b+k,0),62,52,68)
                s.add_note("trk_bs",st,.55,s.root_pitch(s.chord_at(b+k,0),40),94)
                s.add_note("trk_dr",st,.3,36,62)
                s.add_note("trk_dr",st+1,.2,44,39)
                s.add_note("trk_dr",st+3,.2,44,39)
            s.rhythm(b+2,2,"head",energy=.72)
        else:
            s.rhythm(b,4,"sparse" if i==2 else "head",energy=.72)
        if i==2:
            # French horn background riff derived from the bridge.
            s.play("trk_other",b,"""
r:2 A3:1 C4:1 | r:4 | r:2 G3:1 B3:1 | r:4
""",vel=59)
        if i in (1,3):
            s.play("trk_other",b+3,"""
r:2 E4:1/2 D4:1/2 E4:1
""",vel=60)

    for i,c in enumerate(HORN_CHANGES):
        b=s.sec("French Horn Solo %d"%(i+1),c,.65)
        s.play("trk_other",b,SOLO_D1_HORN[i*4:i*4+4],vel=88+i*2)
        s.rhythm(b,4,"head" if i!=0 else "sparse",energy=.6)
        if i==2:
            s.play("trk_lead",b+1,"""
r:2 F4:1/2 E4:1/2 C4:1
""",vel=61)

    b=s.sec("Breakdown",ch("Cmaj9 | Am9 | Dm9 | Db9#11 G7alt"),.35)
    s.play("trk_bs",b,"""
C3:2 G2:2 | A2:2 E2:2 | D3:2 A2:2 | Db3:2 G2:2
""",vel=83)
    s.play("trk_other",b,"""
E4:1 E4:1 F4:1 G4:1 | G4:1/2 E4:1/2 E4:2 r:1 | D4:1 D4:1/2 E4:1/2 F4:2 | G3:2 D4:2
""",vel=70)
    s.play("trk_lead",b+1,"""
r:2 C4:1 E4:1 | r:4 | r:2 Bb3:1 G3:1
""",vel=66)
    s.comp("trk_keys",b+2,2,"pad",vel=43,lo=52,hi=67)

    b=s.sec("Drum Trade",ch("Fmaj9 Bbmaj7#11 | Dm9 G13 | Cmaj9 | Dm9 G13"),.65)
    s.play("trk_lead",b,"""
E4:1 E4:1 F4:1 G4:1 |
A4:1/2 G4:1/2 F4:1 E4:1 D4:1
""",vel=87)
    s.rhythm(b,2,"head",energy=.72)
    # Two-bar drum reply, with a final band pickup into the out-head.
    drum_reply=[
      (0,36,58),(0,45,48),(0.5,38,36),(1,38,52),(1.5,38,34),
      (2,36,56),(2.5,45,45),(3,38,55),(3.5,41,50),
      (4,36,58),(4.5,38,42),(5,38,57),(5.5,45,48),
      (6,45,55),(6.5,45,57),(7,41,61),(7.5,41,65)
    ]
    for o,pch,v in drum_reply:
        s.add_note("trk_dr",(b+2)*4+o,.2,pch,v+s.R.uniform(-3,3))
    for k in range(2):
        for o in (1,3):
            s.add_note("trk_dr",(b+2+k)*4+o,.2,44,40)
    s.hit("trk_keys",(b+3)*4+3.5,.4,s.chord_at(b+3,3),55,52,68)
    s.add_note("trk_bs",(b+3)*4+3,.8,nn("Ab2")+s.T,85)

    outs=[("A1",OA1,OA1H),("A2",OA2,OA2H),("B",OB,OBH),("A3",OA3,OA3H)]
    for i,(n,m,c) in enumerate(outs):
        b=s.sec("Out "+n,c,.8)
        s.play("trk_lead",b,m,vel=83+i*2)
        s.play("trk_other",b,COUNTER1[i*4:i*4+4],vel=69)
        s.rhythm(b,4,"sparse" if n=="B" else "head",energy=.8)

    b=s.sec("Flat-VI Tag",ch("Abmaj9 | Gm9 C13 | Fm9 Dbmaj9 | Gm9 C13"),.85)
    s.play("trk_lead",b,"""
C4:1 C4:1 Db4:1 Eb4:1 |
Eb4:1 Db4:1 C4:1 Bb3:1 |
C4:1 C4:1 Ab3:1 C4:1 |
Bb3:1 D4:1 E4:1 G4:1
""",vel=90)
    s.play("trk_other",b,"""
Ab3:2 Eb4:2 |
D4:2 C4:1 G3:1 |
Ab3:2 F3:2 |
F3:2 G3:2
""",vel=72)
    s.rhythm(b,4,"head",energy=.85)

    b=s.sec("Coda",ch("Fmaj9 Bbmaj7#11 | Dm9 G13 | Fm9 Bb13 | C6/9"),.4)
    s.play("trk_lead",b,"""
E4:1 E4:1/2 D4:1/2 F4:1/2 E4:1/2 D4:1 |
D4:1 F4:1/2 D4:1/2 B3:1 D4:1 |
C4:1 Ab3:1 D4:1 Bb3:1
""",vel=76)
    s.rhythm(b,3,"sparse",energy=.35)
    s.ending(b+3,"C4:1/2 E4:1/2 D4:1/2 C4:5/2",vel=72)
    s.play("trk_other",b+3,"G3:3 r:1",vel=58)
    # Shape a wider dynamic arc across the clarinet phrases.
    for n in s.tm["trk_lead"]["_notes"]:
        bar=int((n["tick"]+40)//1920)+1
        sec=next(x["name"] for x in s.sections if x["startBar"]<=bar<x["startBar"]+x["bars"])
        v=n["velocity"]
        v=82+(v-82)*1.35
        if sec.startswith("Head"): v-=3
        elif sec=="Coda": v-=5
        elif sec in ("Out A3","Flat-VI Tag"): v+=2
        n["velocity"]=max(45,min(108,int(round(v))))
    for pg in s.programs:
        if pg["trackId"]=="trk_dr":
            pg["program"]=0  # standard kit; the jazz-kit patch was much quieter in d1
    for n in s.tm["trk_dr"]["_notes"]:
        # Give the ride and backbeat a defined but still subdued presence.
        boost=17 if n["pitch"] in (36,45,41) else 11
        n["velocity"]=min(100,n["velocity"]+boost)
    for n in s.tm["trk_other"]["_notes"]:
        bar=int((n["tick"]+40)//1920)+1
        sec=next(x["name"] for x in s.sections if x["startBar"]<=bar<x["startBar"]+x["bars"])
        if sec.startswith("French Horn Solo"):
            n["velocity"]=min(110,n["velocity"]+10)

    for tid,vol in VOLUMES.items():
        s.tm[tid]["mix"]["volume"]=vol
    s.export(out,"celadon_jubilee.mid")



if __name__=="__main__":
    build(os.path.join(os.path.dirname(os.path.abspath(__file__)),"r1"))
