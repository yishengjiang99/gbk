# Revision of draft 2 "Crooked Ladder": Monk-ish angular medium swing, G, 132 BPM. Tenor lead with trombone an octave below, low clustered piano, bass, kit.
import sys,json
from extra4 import *
from lint import lint
V=sys.argv[1];ARC=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
S=Song(132,300,2205)
A=chart('G6 | Eb7 D7 | G6 | Bb7 A7 | Am7 D7 | Bm7 E7 | A7 Ab7 | G6')
A3=A
B=chart('E7 | Eb7 | D7 | Db7 | C7 | B7 | Bb7 | A7 Ab7')
A4=('>B3:1 C4:1 >B3:2 r:1 G3:1 >E4:2 r:1 Db4:1 >G4:2 >F#4:2 C4:2 '
    '>B3:1 C4:1 >B3:2 r:1 D4:1 >A4:2 >Ab4:2 D4:2 >G4:2 C#4:2 '
    '>C4:1 E4:1 >A4:2 >F#4:1 C4:1 >A3:2 >D4:3 F#4:1 >G#4:2 D4:2 >C#4:2 G4:2 >Gb4:2 C4:2 ')
MA=A4+'>B3:6 r:2 '
MA3=A4+'>G3:1 B3:1 >E4:4 r:2 '
MB=('r:1 >D4:1 D4:1 >D4:1 r:1 G#3:1 >B3:2 r:1 >Db4:1 Db4:1 >Db4:1 r:1 G3:1 >Bb3:2 '
    'r:1 >C4:1 C4:1 >C4:1 r:1 F#3:1 >A3:2 >F3:2 Ab3:1 B3:1 >Db4:4 '
    'r:1 >Bb4:1 Bb4:1 >Bb4:1 r:1 E4:1 >G4:2 r:1 >A4:1 A4:1 >A4:1 r:1 D#4:1 >F#4:2 '
    '>Ab4:2 F4:1 D4:1 >Bb3:2 Ab3:2 >G3:2 C#4:2 >C4:2 Gb4:2 ')
if V=='lint': lint('A',A,MA);lint('A3',A,MA3);lint('B',B,MB);sys.exit()
def monk(s,k,vel,skip_modes=(),lo=50,hi=60):
  "sparse low shells (3rd+7th) with a half-step crush grace under the top note"
  P=[[(0,2),(5,1)],[(1,1),(4,2)],[(3,1),(7,1)],[(0,1),(3,1),(6,2)],[(2,2)],[(1,2),(5,1)]]
  low=54
  for b,(c,name,mode) in enumerate(s.bars):
    if mode in skip_modes: continue
    t0=b*BAR
    if b==len(s.bars)-1 or mode=='final':
      r,q=c[0]; v=s.voicing((r,q),low,lo,hi)
      for j,p in enumerate(v): s.add(k,t0+j*30,BAR*1.5,p,vel+4,2)
      s.add(k,t0,BAR*1.5,s.near(40,[r],36,47),vel,2); continue
    for e,l in s.R.choice(P):
      r,q=c[0] if (len(c)==1 or e<4) else c[1]
      sh=sorted({s.near(low,[(r+CT[q][1])%12],lo,hi),s.near(low+5,[(r+CT[q][3])%12],lo,hi+4)})
      low=sh[0]; t=t0+s.et(e); d=(t0+s.et(e+l)-t)*0.75
      top=sh[-1]
      if s.R.random()<.45: s.add(k,t-25,40,top-1,vel-12,0)
      for j,p in enumerate(sh): s.add(k,t+j*6,d,p,vel+(6 if e%2 else 0)+s.R.randint(-4,3),3)
      if s.R.random()<.3: s.add(k,t,d,s.near(40,[r],38,47),vel-6,2)
S.section('Intro',chart('G6 | Bb7 A7 | Am7 D7 | A7 Ab7')*2,'intro',0.4)
h=S.section('Head A1',A,'head',0.55);S.section('Head A2',A,'head',0.55);S.section('Head B',B,'head',0.6);S.section('Head A3',A3,'head',0.6)
ts=S.section('Tenor solo A',A+A,'solo',0.75);S.section('Tenor solo B',B,'solo',0.8);S.section('Tenor solo A3',A3,'solo',0.8)
ps=S.section('Piano solo AA',A+A,'psolo',0.65);S.section('Piano solo B',B,'psolo',0.7);S.section('Piano solo A3',A3,'psolo',0.7)
o=S.section('Head out A',A,'head',0.65);S.section('Head out B',B,'head',0.65);S.section('Head out A3',A3,'head',0.65)
cd=S.section('Coda',chart('A7 Ab7 | A7 Ab7 | G6'),'coda',0.4);S.bars[-1]=(S.bars[-1][0],'Coda','final')
def horns(b0,M,v):
  S.mel('tenor',b0,melody(M),v,late=6,legato=0.82);S.mel('tbn',b0,melody(M),v-4,trans=-12,late=9,legato=0.82)
for off,M in ((0,MA),(8,MA),(16,MB),(24,MA3)): horns(h+off,M,102)
for off,M in ((0,MA),(8,MB),(16,MA3)): horns(o+off,M,104)
S.mel('tenor',ts,melody('>B3:1 C4:1 >B3:2 r:1 G3:1 >E4:2 r:1 Db4:1 >G4:2 >F#4:1 C4:1 >A3:2 '),102,late=6,legato=0.82)
S.solo('tenor',ts+2,29,53,72,102,62,arc=(0.45,0.85),motif_p=0.4)
S.mel('tenor',ts+31,melody('>B3:6 r:2'),100)
S.mel('piano',ps,melody('>B4:1 C5:1 >B4:2 r:1 G4:1 >E5:2 r:1 Db5:1 >G4:2 >F#4:1 C5:1 >A4:2 '),92,late=0)
S.solo('piano',ps+2,22,62,79,90,67,arc=(0.45,0.8),late=0,motif_p=0.45)
S.mel('piano',ps+24,melody('>B4:1 C5:1 >B4:2 r:1 G4:1 >E5:2 r:1 Db5:1 >G5:2 >F#5:2 C5:2 >B4:1 C5:1 >B4:2 r:1 D5:1 >A5:2 >Ab5:2 D5:2 >G5:2 C#5:2 '),94,late=0)
S.solo('piano',ps+28,3,62,79,92,72,arc=(0.8,0.85),late=0)
RIF='r:8 r:8 r:8 >Ab4:2 D4:2 >G4:2 C#4:2 r:8 r:8 >C#4:2 G4:2 >Gb4:2 C4:2 r:8 '
S.mel('tenor',ps+24,melody(RIF),86,late=6,legato=0.7);S.mel('tbn',ps+24,melody(RIF),84,trans=-12,late=9,legato=0.7)
S.mel('piano',ps+31,melody('>B4:1 C5:1 >B4:6'),92)
guide(S,'tbn',ts+16,8,66,lo=46,hi=56);guide(S,'tbn',ts+24,7,62,lo=46,hi=56)
# intro: piano alone states the crush motif over its own shells
S.mel('piano',0,melody('>B4:1 C5:1 >B4:2 r:1 G4:1 >E5:2 >Ab4:2 D4:2 >G4:2 C#4:2 >C4:1 E4:1 >A4:2 >F#4:1 C4:1 >A3:2 >C#4:2 G4:2 >Gb4:2 C4:2 '),74)
S.mel('tenor',4,melody('>B3:1 C4:1 >B3:2 r:1 G3:1 >E4:2 >Ab4:2 D4:2 >G4:2 C#4:2 >C4:1 E4:1 >A4:2 >F#4:1 C4:1 >A3:2 >C#4:2 G4:2 >Gb4:2 C4:2 '),96,late=6,legato=0.8)
S.mel('tenor',cd,melody('>C#4:2 G4:2 >Gb4:2 C4:2 >C#4:2 G4:2 >Gb4:2 C4:2 >B3:8'),98);S.mel('tbn',cd,melody('>C#3:2 G3:2 >Gb3:2 C3:2 >C#3:2 G3:2 >Gb3:2 C3:2 >G2:8'),94)
monk(S,'piano',64,skip_modes=('psolo',))
# piano solo: LH shells only (no crush) under the line
S2=[b for b in range(len(S.bars)) if S.bars[b][2]=='psolo']
for b in S2:
  c=S.bars[b][0]
  for i,(r,q) in enumerate(c if len(c)==2 else [c[0]]):
    t=b*BAR+(i*2*Q)+S.et(S.R.choice([0,1,3]) if len(c)==1 else 0)
    for p in (S.near(48,[(r+CT[q][1])%12],46,55),S.near(53,[(r+CT[q][3])%12],50,58)): S.add('piano',t,Q*1.2,p,62,3)
lhroots(S,'piano',46,skip_modes=('intro','psolo'))
S.add('piano',(len(S.bars)-1)*BAR-30,40,72,70,0);S.add('piano',(len(S.bars)-1)*BAR,BAR*1.5,71,80,0)
S.bass(lo=28,hi=50,vel=90)
S.tr['bass']=[n for n in S.tr['bass'] if n['tick']>=4*BAR]
S.drums(80,modes_vel={'intro':-10,'psolo':-6},brush_modes=('intro',))
meta=dict(title='Crooked Ladder',slug='crooked_ladder',key='G major',form='intro-head AABA-tenor solo-piano solo-head out-coda',style='Monk-ish angular medium swing',
 mix=[["Tenor Sax","tenor",0,66,124,60],["Trombone","tbn",1,57,70,68],["Piano","piano",3,0,84,66],["Upright Bass","bass",2,32,62,64],["Drums","drums",9,0,76,64]])
S.save(V,meta,ARC)
