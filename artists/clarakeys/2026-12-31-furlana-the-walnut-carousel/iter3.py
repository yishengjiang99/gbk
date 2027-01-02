# Iteration 3 (final, 2027-01-02): Furlana in F Major, "The Walnut Carousel"
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng import *
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'iter3','iter3')
F=scale_pcs('F','major')

H=("A3:1 C4:0.5 F4:1 E4:0.5", "D4:1 Bb3:0.5 G3:1 r:0.5")

def ph(c1,c2,steps=0,second=None,first=None,scale=F):
    a=first if first is not None else dia(H[0],steps,scale)
    b=second if second is not None else dia(H[1],steps,scale)
    return [(c1,a),(c2,b)]

# 6/8, durations in quarter notes: 3 per bar.
A=(
 ph('F:M','Bb:M | C:7') +
 ph('Eb:M','Ab:M | Bb:7',first="G3:1 Bb3:0.5 Eb4:1 D4:0.5",second="C4:1 Ab3:0.5 F3:1 r:0.5") +
 ph('F:M','D:m',second="D4:0.5 E4:0.5 F4:0.5 D4:1 r:0.5") +
 ph('G:m','C:7',steps=-1,second="C4:0.5 Bb3:0.5 A3:0.5 G3:1 r:0.5")
)
# Correct bars 3-4: stay diatonic, sequence on D minor.
A[2:4]=ph('D:m','G:m | A:7',steps=-2,
          first="F3:1 A3:0.5 D4:1 C4:0.5",
          second="Bb3:1 G3:0.5 E3:1 r:0.5")
# A[6] = G minor: dia(-1) of A3 C4 F4 E4 C4 = G3 Bb3 E4 D4 Bb3 -> clashes with G minor.
A[6:8]=ph('G:m','C:7',first="G3:1 Bb3:0.5 D4:1 C4:0.5",second="Bb3:0.5 A3:0.5 G3:0.5 E3:1 r:0.5")

AP=(
 ph('D:m7','Bb:M | C:7',first="A3:1 C4:0.5 F4:1 E4:0.5",second="D4:0.5 C4:0.5 Bb3:0.5 G3:0.5 A3:0.5 Bb3:0.5") +
 ph('C:M','A:m | D:7',first="G3:1 C4:0.5 E4:1 D4:0.5",second="C4:1 A3:0.5 F#3:1 r:0.5") +
 ph('F:M','Bb:M',first="A3:1 C4:0.5 F4:1 E4:0.5",second="D4:0.5 F4:0.5 E4:0.5 D4:1 r:0.5") +
 ph('Bb:M','C:7',first="D4:1 F4:0.5 D4:1 C4:0.5",second="Bb3:0.5 C4:0.5 Bb3:0.5 G3:1 r:0.5")
)

B=(
 ph('D:m','Bb:M | A:7',first="F3:1 A3:0.5 D4:1 C4:0.5",second="Bb3:1 G3:0.5 E3:1 r:0.5") +
 ph('G:m','C:M',first="@",second="@") 
)
B=[
 ('D:m',          "F3:1 A3:0.5 D4:1 C4:0.5"),                  # 17
 ('Bb:M | A:7',   "D4:1 Bb3:0.5 C#4:1 r:0.5"),                 # 18
 ('G:m',          "r:3"),                                      # 19 horn takes the hook
 ('C:M',          "r:1.5 E3:0.5 G3:0.5 C4:0.5"),               # 20
 ('A:m',          "A3:1 C4:0.5 E4:1 D4:0.5"),                  # 21
 ('Bb:M | G:m',   "F4:1 D4:0.5 Bb3:1 r:0.5"),                  # 22
 ('Bb:M',         "Bb3:1 D4:0.5 G4:1 F4:0.5"),                 # 23
 ('C:M | F:M',    "E4:1 C4:0.5 A3:1 r:0.5"),                   # 24
 ('D:m',          "F3:1 A3:0.5 D4:1 C4:0.5"),                  # 25
 ('G:m | C:7',    "Bb3:0.5 A3:0.5 G3:0.5 E3:1 r:0.5"),         # 26
 ('Bb:M',         "D4:1 F4:0.5 D4:0.5 C4:0.5 Bb3:0.5"),        # 27
 ('C:7',          "Bb3:1 G3:0.5 E3:1 r:0.5"),                  # 28
]
# Bar 23 Bb major with G4 is ok-ish (6th) but lower G4 to F4; use Gm instead.
B[6]=('G:m',"Bb3:1 D4:0.5 G4:1 F4:0.5")

A2=(
 ph('F:M','D:m | G:7',second="D4:1 A3:0.5 B3:1 r:0.5") +
 ph('Bb:M','A:m | D:7',first="Bb3:1 D4:0.5 F4:1 E4:0.5",second="C4:1 A3:0.5 F#3:1 r:0.5") +
 ph('F:M/A','Bb:M',second="D4:0.5 E4:0.5 F4:0.5 D4:1 Bb3:0.5") +
 ph('G:m','C:7 | F:M',first="D4:1 C4:0.5 Bb3:1 A3:0.5",second="G3:1 E3:0.5 F3:1 r:0.5")
)
A2[4:6]=ph('Bb:M','F:M',first="Bb3:1 D4:0.5 F4:1 E4:0.5",second="C4:0.5 Bb3:0.5 A3:0.5 F3:1 r:0.5")

EP=[
 ('Bb:M',         "D4:1 F4:0.5 Bb3:1 A3:0.5"),                 # 37
 ('Eb:M | F:7',   "G3:1 Eb3:0.5 A3:1 r:0.5"),                  # 38
 ('Eb:M',         "G3:1 Bb3:0.5 Eb4:1 D4:0.5"),                # 39
 ('C:m | F:7',    "Eb4:1 C4:0.5 A3:1 r:0.5"),                  # 40
 ('Bb:M',         "D4:1 F4:0.5 D4:0.5 C4:0.5 Bb3:0.5"),        # 41
 ('G:m',          "D4:1 Bb3:0.5 G3:1 r:0.5"),                  # 42
 ('C:m',          "C4:1 Eb4:0.5 G4:1 F4:0.5"),                 # 43
 ('C:7',          "E4:1 D4:0.5 Bb3:0.5 G3:0.5 E3:0.5"),        # 44
]
# Make episode hook closer to the original contour.
EP[0]=('Bb:M',"Bb3:1 D4:0.5 F4:1 E4:0.5")
EP[0]=('D:m',"A3:1 C4:0.5 F4:1 E4:0.5") # reharmonized opening over D minor
# Better: start episode in Bb with a transposed hook.
EP[0]=('Bb:M',"F3:1 Bb3:0.5 D4:1 C4:0.5")
EP[0]=('Bb:M',"D4:1 F4:0.5 D4:1 C4:0.5")
# Use Bb: start F3-Bb3... The original is 3-5-8-7. In Bb: D4 F4 Bb4 too high.
# Lower inversion isn't needed. Write horn? Keep clarinet.
EP[0]=('Bb:M',"Bb3:1 D4:0.5 F4:1 Eb4:0.5")
EP[1]=('Eb:M | F:7',"G3:1 Eb3:0.5 F3:1 r:0.5")

CO=[
 ('F:M',          "A3:1 C4:0.5 F4:1 E4:0.5"),                  # 45
 ('Bb:M | D:m',   "D4:0.5 E4:0.5 F4:0.5 D4:1 A3:0.5"),         # 46
 ('Bb:M',         "Bb3:1 D4:0.5 G4:1 F4:0.5"),                 # 47
 ('C:7',          "E4:1 C4:0.5 Bb3:1 r:0.5"),                  # 48
 ('F:M/C',        "A3:1 C4:0.5 F4:1 E4:0.5"),                  # 49
 ('Bb:M | C:7',   "D4:1 Bb3:0.5 G3:1 r:0.5"),                  # 50
 ('F:M | C:7',    "A3:0.5 G3:0.5 F3:0.5 E3:1 G3:0.5"),         # 51
 ('F:M',          "F3:3"),                                     # 52
]
CO[2]=('Bb:M',"Bb3:1 D4:0.5 F4:1 E4:0.5")

H_AP='@pulse'
H_B=[
 "D3:3",
 "D3:1.5 C#3:1.5",
 "D3:1 G3:0.5 Bb3:1 A3:0.5",
 "G3:1 E3:0.5 C3:1 r:0.5",
 "A2:3",
 "Bb2:1.5 G2:1.5",
 "G2:1 Bb2:0.5 D3:1 C3:0.5",
 "C3:1.5 F2:1.5",
 "D3:3",
 "D3:1.5 C3:1.5",
 "Bb2:3",
 "C3:1.5 Bb2:1.5",
]
H_A2=[
 "F3:1.5 C3:1.5",
 "F3:1.5 G2:1.5",
 "D3:1.5 Bb2:1.5",
 "C3:1.5 D3:1.5",
 "D3:1.5 Bb2:1.5",
 "C3:1.5 A2:1.5",
 "G2:1.5 D3:1.5",
 "C3:1.5 F2:1.5",
]
# Check bar 31/32: A[2],A[3] of A2 (bars 31-32) =
# Bb:M, then A:m | D:7. A:m => C3 ok; D:7=D F# A C => D3 ok.
H_EP=[
 "Bb2:3","Eb2:1.5 F2:1.5","Eb2:3","C3:1.5 F2:1.5",
 "Bb2:3","G2:3","C3:3","C3:3",
]
H_CO=[
 "F2:1.5 C3:1.5","Bb2:1.5 D3:1.5","Bb2:1.5 F2:1.5","C3:3",
 "C3:1.5 F2:1.5","@rest","@rest","@rest",
]

# ---- Iteration 2 revisions (2027-01-01) ----
# 1) Vary the rhythm of the hook's first bar on its returns (contour kept: 3-5-8-7).
AP[0]=('D:m7',"A3:1.5 C4:0.5 F4:0.5 E4:0.5")            # A': long-short, lilting variant
# A2 keeps the original rhythm so the hook is anchored at each main return.
# 2) Episode thinned to a quiet, held chorale: longer clarinet values, horn silent, piano chorale.
EP=[
 ('Bb:M',         "Bb3:1 D4:0.5 F4:1 Eb4:0.5"),           # 37 hook
 ('Eb:M | F:7',   "Eb4:1.5 C4:1.5"),                      # 38
 ('Eb:M',         "G3:1 Bb3:0.5 Eb4:1 D4:0.5"),           # 39 hook sequence
 ('C:m | F:7',    "C4:1.5 A3:1.5"),                       # 40
 ('Bb:M',         "D4:3"),                                # 41
 ('G:m',          "Bb3:1.5 G3:1.5"),                      # 42
 ('C:m',          "G3:1 C4:0.5 Eb4:1.5"),                 # 43
 ('C:7',          "E4:1.5 Bb3:1 G3:0.5"),                 # 44
]
H_EP='@rest'
# 3) Independent French horn countermelody (dotted-quarter, stepwise, below the clarinet) in A2 and A3.
H_A2=[
 "F3:1.5 E3:0.5 F3:0.5 A3:0.5",   # 29 F
 "F3:1.5 D3:1.5",                 # 30 Dm | G7
 "D3:1 F3:0.5 Bb3:1.5",           # 31 Bb
 "E3:1 C3:0.5 D3:1.5",            # 32 Am | D7
 "D3:1.5 F3:1.5",                 # 33 Bb
 "F3:1.5 C3:1.5",                 # 34 F
 "G3:1 F3:0.5 D3:1.5",            # 35 Gm
 "Bb2:1.5 A2:1.5",                # 36 C7 | F (7th resolves to 3rd)
]
# 4) Final refrain: new rhythm at bar 49, a different answer at bar 50 (no literal bars 1-2 repeat),
#    and a three-bar close instead of two.
CO=[
 ('F:M',          "A3:1 C4:0.5 F4:1 E4:0.5"),             # 45
 ('Bb:M | D:m',   "D4:0.5 E4:0.5 F4:0.5 D4:1 A3:0.5"),    # 46
 ('Bb:M',         "Bb3:1 D4:0.5 F4:1 E4:0.5"),            # 47
 ('C:7',          "E4:1 C4:0.5 Bb3:1 r:0.5"),             # 48
 ('F:M/C',        "A3:1.5 C4:0.5 F4:0.5 E4:0.5"),         # 49 lilting variant from A'
 ('Bb:M | C:7',   "D4:0.5 C4:0.5 Bb3:0.5 G3:1 C4:0.5"),   # 50
 ('Bb:M | C:7',   "D4:1 C4:0.5 Bb3:1 G3:0.5"),            # 51
 ('F:M/C | C:7',  "A3:1.5 G3:1.5"),                       # 52
 ('F:M',          "F3:3"),                                # 53
]
H_CO=[
 "C3:1.5 F3:1 E3:0.5",            # 45
 "D3:1.5 F3:1.5",                 # 46
 "F3:1 D3:0.5 Bb2:1.5",           # 47
 "Bb2:1.5 G2:1.5",                # 48
 "A2:1 C3:0.5 F3:1.5",            # 49
 "F3:1.5 E3:1.5",                 # 50
]

plan=[
 section('A, F major',A,(54,66),'dance',art=.82,h='@rest'),
 section("A', horn enters",AP,(60,72),'dance',art=.82,h=H_AP),
 section('B, D minor dialogue',B,(58,74),'flow',art=.86,h=H_B),
 section('A2, full carousel',A2,(72,82),'drive',art=.82,h=H_A2),
 section('Episode, B-flat major',EP,(44,56),'chorale',art=.9,h=H_EP),
 section('A3 and coda',CO,(74,42),'drive',art=.82,h=H_CO),
]
# The final two bars of the coda thin out; split into a separate section to change piano texture.
plan[-1]=section('A3 and coda',CO[:6],(74,60),'drive',art=.82,h=H_CO[:6])
plan.append(section('Close',CO[6:],(50,38),'chorale',art=.92,h='@rest'))

for sec in plan:
    sec['counter_lo']=41  # keep automatic French horn notes at or above F2
    sec['c']={
        'A, F major':'@pulse',
        "A', horn enters":'@low',
        'B, D minor dialogue':['@low']*2+['@rest']*4+['@low']*6,
        'A2, full carousel':'@pulse',
        'Episode, B-flat major':'@low',
        'A3 and coda':'@pulse',
        'Close':'@rest',
    }[sec['name']]

def balance(tracks, chords):
    # Keep the cello's automatic accompanying notes in its warm low register.
    for q in tracks['Cello']['notes']:
        if q[2] >= 48:
            q[2] -= 12
        q[3] = min(112, q[3] + 8)
    for q in tracks['Clarinet']['notes']:
        q[3] = max(20, q[3] - 6)
    cello = tracks['Cello']['notes']
    cello.sort()
    # Resolve any same-pitch overlaps created by lowering the accompanying notes.
    last = {}
    for q in cello:
        prev = last.get(q[2])
        if prev and prev[0] + prev[1] > q[0]:
            prev[1] = max(1, q[0] - prev[0] - 5)
        last[q[2]] = q

# ---- Iteration 3 final polish (2027-01-02) ----
# Hook: fill the final refrain with a passing note; retain main returns for motif unity.
CO[2]=('Bb:M',"Bb3:0.5 C4:0.5 D4:0.5 F4:1 E4:0.5")            # 47 fill

# A' horn: independent inner line instead of roots and fifths doubling the cello.
H_AP=[
 "F3:1.5 D3:1.5",     # 9  Dm7
 "D3:1.5 C3:1.5",     # 10 Bb | C7
 "E3:1.5 C3:1.5",     # 11 C
 "C3:1.5 D3:1.5",     # 12 Am | D7
 "C3:1.5 F3:1.5",     # 13 F
 "D3:1.5 F3:1.5",     # 14 Bb
 "D3:1.5 F3:1 D3:0.5",# 15 Bb
 "G2:1.5 C3:1.5",     # 16 C7
]
H_A2[2]="D3:1.5 F3:1.5"          # 31: remove horn's high Bb3, widen gap below clarinet F4

for sec in plan:
    if sec['name']=='B, D minor dialogue':
        sec['h'][7]='C3:3'                       # 24: common C; cello fills in below
        sec['h'][10]='D3:3'                      # 27: avoid doubling cello Bb2
    if sec['name']=='A3 and coda':
        sec['h'][3]='Bb2:1.5 C3:1.5'             # 48: avoid doubling cello G2
    if sec['name']=="A', horn enters":
        sec['h']=H_AP
    if sec['name']=='Episode, B-flat major':
        # Poco meno mosso; regain momentum gradually before the final refrain.
        sec['bar_tempos']=[114,112,112,112,112,112,114,115]
    if sec['name']=='Close':
        # Continue the broadening from bar 50 (117 BPM), without snapping back to 120.
        sec['bar_tempos']=[114,107,96]

def final_balance(tracks, chords):
    balance(tracks, chords)
    BAR=3*PPQ
    cello=tracks['Cello']['notes']

    def set_bar(bar, text, velocity):
        a=(bar-1)*BAR
        cello[:]=[q for q in cello if not (a<=q[0]<a+BAR)]
        ns,end=mel(text,a,PPQ,velocity)
        assert end==a+BAR,(bar,text)
        for j,q in enumerate(ns):
            q[1]=int(round(q[1]/0.95*(1.0 if bar==53 else 0.96)))
            q[3]=velocity if j==0 else max(20,velocity-2)
            cello.append(q)

    # B-section answers in the cello while the clarinet breathes.
    set_bar(24,"C2:1.5 F2:0.5 G2:0.5 A2:0.5",80)       # C | F; A moves by fourth to D2
    set_bar(26,"G2:1.5 C2:0.5 E2:0.5 G2:0.5",82)       # Gm | C7
    set_bar(28,"C2:1.5 G2:1 E2:0.5",80)                # C7; E2 leading tone rises to F2

    # Episode: gentle cello motion under the sustained clarinet note.
    set_bar(41,"Bb2:1.5 F2:1.5",62)
    set_bar(42,"G2:1.5 Bb2:1.5",70)                    # G minor -> C minor

    cello.sort()

    # A steadier crescendo into the final refrain, at the end of the episode.
    for name in ('Clarinet','Cello','Piano'):
        for q in tracks[name]['notes']:
            bar=q[0]//BAR+1
            if bar==44 and q[0]%BAR>=720:
                q[3]=min(112,q[3]+3)
            if bar==53 and name in ('Clarinet','Piano'):
                q[3]=max(20,q[3]-(5 if name=='Clarinet' else 3))

build(plan,(6,8),120,'Furlana in F Major, "The Walnut Carousel"','F major','buoyant, playful',
      ('Clarinet',71),OUT,others=[('French Horn',60,'h'),('Cello',42,'c')],rit=.8,postprocess=final_balance)
