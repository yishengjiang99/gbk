# Draft 3 "Ashfall Vigil": modal 6/8 slow burn (12/8 grid), B minor, dotted quarter = 60. Tenor lead, bari ostinato/harmony, quartal low piano, pedal-point bass, mallet-ish 6/8 kit.
import sys,json
from extra4 import *
V=sys.argv[1];ARC=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
S=Song(60,320,1207)
A=chart('Bm9 x8')
B=chart('Gmaj7#11 x2 | Em9 x2 | Cmaj7#11 x2 | F#7alt x2')
MA=('r:3 B3:2 D4:1 >F#4:6 E4:2 F#4:1 >A4:5 G#4:1 F#4:3 >D4:3 E4:2 F#4:1 >B4:6 A4:2 F#4:1 >E4:3 D4:2 C#4:1 >B3:3 '
    'r:3 D4:2 F#4:1 >A4:6 B4:2 A4:1 >C#5:3 >D5:6 C#5:2 B4:1 >A4:3 F#4:2 E4:1 >D4:3 ')
MA1=MA+'>C#4:3 D4:2 C#4:1 >B3:6 ';MA3=MA+'>B3:12 '
MB=('>B4:6 A4:2 G4:1 >F#4:3 >C#5:6 B4:3 F#4:3 >G4:6 F#4:2 E4:1 >D4:3 >B3:3 D4:2 E4:1 >F#4:6 '
    '>E4:6 D4:2 C4:1 >B3:3 >F#4:6 E4:3 B3:3 >A#3:3 >D4:3 >E4:3 G4:3 >A4:6 G4:2 E4:1 >D4:3 ')
if V=='lint': lint12('A1',A,MA1);lint12('A3',A,MA3);lint12('B',B,MB);sys.exit()
S.section('Intro',chart('Bm9 x4'),'intro',0.35)
h=S.section('Head A',A,'head',0.5);S.section('Head B',B,'head',0.6);S.section('Head A2',A,'head',0.6)
ts=S.section('Tenor solo A',A,'solo',0.7);S.section('Tenor solo B',B,'solo',0.8)
bs=S.section('Bari solo A',A,'bsolo',0.75)
o=S.section('Out B',B,'head',0.7);S.section('Out A',A,'head',0.6)
cd=S.section('Coda',chart('Gmaj7#11 | Bm9 | Bm9 | Bm9'),'coda',0.35);S.bars[-1]=(S.bars[-1][0],'Coda','final')
def osti(k,b0,nb,vel,lo=28,hi=47,oct=0):
  "12/8 pedal ostinato: root, 5th pickup, octave, b7, 5th, approach"
  for b in range(b0,b0+nb):
    (r,q)=S.bars[b][0][0]; R=S.near(35+oct,[r],lo,hi)
    if b==len(S.bars)-1: S.add(k,b*BAR,BAR*1.4,R,vel+6,2); continue
    nr=S.bars[b+1][0][0][0] if b+1<len(S.bars) else r
    ap=S.near(R,[(nr-1)%12],R-3,R+12) if nr!=r else R+7
    for u,l,p,dv in ((0,5,R,8),(5,1,R+7,-12),(6,2,R+12,2),(8,1,R+10,-10),(9,2,R+7,-2),(11,1,ap,-8)):
      S.add(k,b*BAR+u*U,l*U*0.9,p,vel+dv+S.R.randint(-3,3),3)
nb=len(S.bars); osti('bass',0,nb,92)
for b0,n in ((0,4),(h,8),(h+16,8),(o+8,8)): osti('bari',b0,n,72,lo=40,hi=59,oct=12)
for off,M in ((0,MA1),(8,MB),(16,MA1)): mel12(S,'tenor',h+off,melody(M),100,late=10,legato=0.95)
for off,M in ((0,MB),(8,MA3)): mel12(S,'tenor',o+off,melody(M),104,late=10,legato=0.95)
harm12(S,'bari',h+8,melody(MB),78,lo=43);harm12(S,'bari',o,melody(MB),80,lo=43)
mel12(S,'tenor',ts,melody('r:3 B3:2 D4:1 >F#4:6 E4:2 F#4:1 >A4:5 G#4:1 F#4:3 '),102,late=10)
S.solo('tenor',ts+2,14,55,74,100,66,arc=(0.45,0.9),motif_p=0.4,trip=(0.12,0.15))
mel12(S,'bari',bs,melody('r:3 B2:2 D3:1 >F#3:6 E3:2 F#3:1 >A3:5 G#3:1 F#3:3 '),96,late=10)
S.solo('bari',bs+2,6,42,62,96,50,arc=(0.6,0.9),motif_p=0.4,trip=(0.12,0.15))
mel12(S,'tenor',cd,melody('>B4:6 A4:2 G4:1 >F#4:3 >C#5:6 B4:3 F#4:3 >D4:6 C#4:3 >B3:15'),96,late=10)
# piano: quartal stabs on the 12/8 grid, low register
PP=[[(0,6),(9,3)],[(3,3),(8,4)],[(0,2),(5,1),(6,6)],[(0,9)],[(2,1),(3,5),(9,2)]]
low=52
for b,(c,name,mode) in enumerate(S.bars):
  vb={'intro':-8,'bsolo':4,'coda':-4}.get(mode,0)
  pat=[(0,14)] if mode=='final' else ([(0,9)] if mode=='intro' and b%2 else S.R.choice(PP))
  for u,l in pat:
    cc=chord12(S,b,u); v=quartal(S,cc,low,48,60); low=v[0]
    for j,p in enumerate(v): S.add('piano',b*BAR+u*U+j*8,l*U*0.92,p,64+vb+(6 if u%3 else 0)+S.R.randint(-4,3),3)
  if mode!='final' and S.R.random()<.5:
    r,q=cc; scl=[(r+x)%12 for x in SC[q]]; p=S.near(76,scl,72,80)
    for j in range(3): S.add('piano',b*BAR+(9+j)*U,U*0.8,S.near(p-2*j,scl,62,80),52+S.R.randint(-3,3),3)
# kit: soft 6/8 ride bell-ish pattern, toms, kick, cross-stick on 4
RIDE=[0,2,4,6,8,10,11]
starts=[x['startBar']-1 for x in S.sections]
for b,(c,name,mode) in enumerate(S.bars):
  t0=b*BAR; v={'intro':-10,'head':0,'solo':4,'bsolo':4,'coda':-8}.get(mode,0)+72
  if mode=='final': S.add('drums',t0,2500,41,v,0);S.add('drums',t0,2500,51,v-12,0);S.add('drums',t0,300,36,v,0);continue
  if b in starts and b>0: S.add('drums',t0,1500,49,v-16,2)
  if mode!='intro':
    for u in RIDE: S.add('drums',t0+u*U,120,51,v-24+(6 if u in(0,6) else 0)+S.R.randint(-3,3),3)
  for u in(3,9): S.add('drums',t0+u*U,80,44,v-26,3)
  for u,dv in ((0,-2),(5,-18),(6,-8)): S.add('drums',t0+u*U,150,36,v+dv+S.R.randint(-3,3),3)
  for u in(3,9): S.add('drums',t0+u*U,90,37,v-14+S.R.randint(-3,3),3)
  if mode in('intro','bsolo') or S.R.random()<.35:
    for u,p in ((7,45),(8,45),(10,41),(11,41)): S.add('drums',t0+u*U,110,p,v-14+S.R.randint(-4,4),2)
  if b+1 in starts:
    for j,(u,p) in enumerate([(6,47),(7,45),(8,45),(9,43),(10,41),(11,41)]): S.add('drums',t0+u*U,110,p,v-10+j*2,2)
meta=dict(title='Ashfall Vigil',slug='ashfall',key='B minor',form='intro-head ABA-tenor solo-bari solo-out BA-coda',style='modal 6/8 slow burn',
 mix=[["Tenor Sax","tenor",0,66,122,60],["Baritone Sax","bari",1,67,70,68],["Piano","piano",3,0,84,66],["Upright Bass","bass",2,32,62,64],["Drums","drums",9,0,72,64]])
S.save(V,meta,ARC)
