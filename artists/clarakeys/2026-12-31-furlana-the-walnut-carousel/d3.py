# Draft 3: Rondoletto in A-flat Minor, "The Orrery at Midnight"
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng import *
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'d3','d3')
AB=scale_pcs('Ab','minor')

# 5/4, grouped 3+2. Hook: rocking neighbour figure around Cb4, then a descent.
H1="Eb4:1 Cb4:0.5 Db4:0.5 Cb4:1 Ab3:1 Cb4:1"
# Harmonize H1 as Ab minor (Eb Cb Db-passing Cb) | Eb7 (Bb, Ab=seventh).

def moved(rootpc, steps):
    y=60+rootpc
    direction=1 if steps>0 else -1
    for _ in range(abs(steps)):
        y+=direction
        while y%12 not in AB:
            y+=direction
    return y%12

def triad(rootpc):
    third=3 if (rootpc+3)%12 in AB else 4
    fifth=7 if (rootpc+7)%12 in AB else 6
    q='d' if fifth==6 else ('m' if third==3 else 'M')
    return nm(60+rootpc)[:-1]+':'+q

def opening(steps):
    # Each sequential statement sits over one chord; the second-last
    # note is a descending passing tone into the root.
    c=triad(moved(pc('Ab'),steps))
    m=dia(H1,steps,AB)
    ns,_=mel(m,0,PPQ,60)
    if max(n[2] for n in ns)>67:
        m=' '.join(f"{nm(p(tok.split(':')[0])-12)}:{tok.split(':')[1]}" if not tok.startswith('r:') else tok for tok in m.split())
    return c,m

A=[
 opening(0),
 ('Db:m | Eb:7', "Ab3:1 Fb3:0.5 Gb3:0.5 Ab3:1 G3:1.5 r:0.5"),
 opening(-2),
 ('Db:m | Ab:m', "Db4:1 Bb3:0.5 Cb4:0.5 Ab3:1 Eb3:1.5 r:0.5"),
 opening(3),
 ('Db:m | Eb:7', "Ab3:0.5 Bb3:0.5 Cb4:1 Ab3:1 Bb3:1.5 r:0.5"),
]

B=[
 opening(2),
 ('Fb:M | Gb:7', "Ab3:1 Cb4:0.5 Db4:0.5 Cb4:1 Bb3:1.5 r:0.5"),
 opening(4),
 ('Fb:M | Cb:M', "Ab3:1 Fb3:0.5 Gb3:0.5 Ab3:1 Gb3:1.5 r:0.5"),
 opening(5),
 ('Db:m | Eb:7', "Fb3:0.5 Gb3:0.5 Ab3:1 Db4:1 Bb3:1 G3:0.5 r:0.5"),
]
# opening(4) would rise high; lower it if needed after checking.
# opening(5): Ab->Fb? scale steps from Ab: 0 Ab,1 Bb,2 Cb,3 Db,4 Eb,5 Fb,6 Gb.
# Use downward transpositions to keep the middle register.
B[2:4]=[
 opening(4),
 ('Fb:M | Cb:M', "Ab3:1 Fb3:0.5 Gb3:0.5 Ab3:1 Gb3:1.5 r:0.5"),
]
B[4:6]=[
 opening(-1),
 ('Db:m | Eb:7', "Fb3:0.5 Gb3:0.5 Ab3:1 Db4:1 Bb3:1 G3:0.5 r:0.5"),
]

A2=[
 ('Fb:M7',       "Eb4:1 Cb4:0.5 Db4:0.5 Cb4:1 Ab3:0.5 Bb3:0.5 Cb4:1"),
 ('Db:m | Eb:7', "Ab3:1 Fb3:0.5 Gb3:0.5 Ab3:1 Bb3:1 G3:0.5 r:0.5"),
 opening(-1),
 ('Db:m | Eb:7', "Ab3:1 Fb3:0.5 Ab3:0.5 Db4:1 Bb3:1.5 r:0.5"),
]
# Fb major seventh = Fb Ab Cb Eb; Eb is the major seventh. OK.

C=[
 opening(3),
 ('Bb:m | Eb:7', "Db4:1 Bb3:0.5 Cb4:0.5 Bb3:1 G3:1.5 r:0.5"),
 opening(-2),
 ('Db:m | Eb:7', "Fb3:1 Ab3:0.5 Cb4:0.5 Db4:1 Bb3:1 G3:0.5 r:0.5"),
]
C[1]=('Bb:hd7 | Eb:7',"Db4:1 Bb3:0.5 Cb4:0.5 Bb3:1 G3:1.5 r:0.5")

CO=[
 opening(0),
 ('Fb:M | Db:m', "Ab3:1 Fb3:0.5 Gb3:0.5 Ab3:1 Fb3:1.5 r:0.5"),
 opening(-2),
 ('Db:m | Eb:7', "Ab3:1.5 Fb3:0.5 Ab3:1 Bb3:1 G3:1"),
 ('Ab:m | Eb:7', "Eb4:1 Cb4:0.5 Db4:0.5 Cb4:1 Bb3:1 G3:1"),
 ('Ab:m',        "Ab3:5"),
]
CO[0]=('Db:m7', "Eb4:1 Cb4:0.5 Db4:0.5 Cb4:1 Ab3:1 Fb3:1")
# Db minor seventh = Db Fb Ab Cb. Eb4 is a ninth; acceptable as passing colour,
# but make the downbeat a chord tone through ornament instead.
CO[0]=('Ab:m | Fb:M',"Eb4:0.5 Fb4:0.5 Eb4:0.5 Cb4:0.5 Ab3:1 Cb4:1 Ab3:1")
CO[0]=opening(0)
# Add variation to the final refrain by filling the second half.
CO[0]=('Fb:M7 | Ab:m',"Eb4:1 Cb4:0.5 Db4:0.5 Cb4:1 Ab3:0.5 Bb3:0.5 Ab3:1")

INNER_A2=[
 "Ab3:3 Fb3:2",
 "Fb3:3 Eb3:2",
 "Db3:3 Fb3:2",
 "Db3:3 Eb3:2",
]
INNER_CO=[
 "Cb3:1.5 Eb3:1.5 Db3:2",
 "Cb3:3 Db3:2",
 "Fb2:3 Db3:2",
 "Fb3:3 Eb3:2",
 "Eb3:3 Eb3:2",
 "@rest",
]

def clean_inner(bars, line):
    # Derive a smooth inner line directly from each chord so it stays consonant
    # and below the melody.
    out=[]; prev=p('Eb3')
    for (c,m),_ in zip(bars,line):
        cs=[z.strip() for z in c.split('|')]
        ds=[3,2] if len(cs)==2 else [5]
        pos=0; toks=[]
        ns,_m=mel(m,0,PPQ,60)
        for ch,d in zip(cs,ds):
            P,_b=chord(ch)
            a=int(pos*PPQ); b=int((pos+d)*PPQ)
            lead=[n[2] for n in ns if n[0]<b and n[0]+n[1]>a]
            top=min(lead)-3 if lead else 57
            cand=[y for y in range(43,min(top,57)+1) if y%12 in P]
            y=min(cand,key=lambda z:abs(z-prev)) if cand else min(P)
            prev=y
            toks.append(f'{nm(y)}:{d}')
            pos+=d
        out.append(' '.join(toks))
    return out

INNER_A2=clean_inner(A2,INNER_A2)
INNER_CO=clean_inner(CO,INNER_CO)
INNER_CO[-1]="@rest"

plan=[
 section('A, A-flat minor refrain',A,(54,66),'rock'),
 section('B, C-flat major episode',B,(58,72),'flow'),
 section('A2, refrain with inner voice',A2,(70,78),'broad',innerline=INNER_A2),
 section('C, D-flat minor episode',C,(48,60),'sparse'),
 section('A3 and coda',CO,(74,38),'full',innerline=INNER_CO),
]
def balance(tracks, chords):
    # Solo piano: soften the upper melody slightly and reinforce the left-hand bass.
    for q in tracks['Piano RH melody']['notes']:
        q[3] = max(20, q[3] - 8)
    acc = tracks['Piano accompaniment']['notes']
    for q in acc:
        if q[2] < 43:
            q[3] = min(120, q[3] + 10)
        elif q[2] >= 48:
            q[3] = max(18, q[3] - 8)

build(plan,(5,4),100,'Rondoletto in A-flat Minor, "The Orrery at Midnight"','Ab minor','intimate, wistful',
      ('Piano RH melody',0),OUT,rit=.82,postprocess=balance)

# In the closing two bars the piano thins to sustained chords; keep the generated line
# but remove doubled-up inner notes that would obscure the final cadence.
