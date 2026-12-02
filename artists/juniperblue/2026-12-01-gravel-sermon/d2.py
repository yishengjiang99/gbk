# Draft 2 "Oxbow Vespers": low-clarinet chamber jazz, E minor, 92 BPM straight eighths. Clarinet (chalumeau), trombone counterline, quartal piano, bass, brushes.
import sys,json
from extra4 import *
from lint import lint
V=sys.argv[1]; ARC=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
S=Song(92,250,2207)
A=chart('Em9 | Cmaj7#11 | Am9 | D13 | Gmaj7 | Cmaj7#11 | F#m7b5 | B7alt')
A3=chart('Em9 | Cmaj7#11 | Am9 | D13 | Gmaj7 | Cmaj7#11 | F#m7b5 B7alt | Em9')
B=chart('Cmaj7#11 | Bm7 | Am9 | Gmaj7 | F#m7b5 | B7alt | Em9 | F#m7b5 B7alt')
M6='>B3:3 E4:1 >F#4:4 >G4:2 F#4:1 E4:1 >B3:4 r:1 C4:1 E4:1 G4:1 >B4:4 >A4:3 F#4:1 >C4:4 >B3:2 D4:2 >F#4:4 >E4:3 F#4:1 >G4:4 '
MA=M6+'>A4:3 G4:1 >E4:2 C4:2 >D#4:4 r:1 C4:1 D4:1 D#4:1 '
MA3=M6+'>A4:2 E4:2 >D#4:2 C4:2 >E4:6 r:2 '
MB=('>G4:3 F#4:1 >E4:4 >D4:2 F#4:2 >A4:4 >G4:3 E4:1 >C4:2 B3:2 >D4:6 r:2 '
    'r:1 A3:1 C4:1 E4:1 >A4:4 >G4:3 D#4:1 >C4:4 >B3:3 G3:1 >F#3:4 >A3:2 C4:2 >D#4:4 ')
if V=='lint': lint('A',A,MA);lint('A3',A3,MA3);lint('B',B,MB);sys.exit()
S.section('Intro',chart('Em9 | Cmaj7#11 | Em9 | Cmaj7#11'),'intro2',0.3)
h=S.section('Head A1',A,'two',0.45);S.section('Head A2',A,'two',0.5);S.section('Head B',B,'head',0.55);S.section('Head A3',A3,'two',0.5)
ts=S.section('Clarinet solo',A+A3,'solo',0.7)
bs=S.section('Trombone solo',A3,'solo',0.65)
o=S.section('Head out B',B,'head',0.6);S.section('Head out A3',A3,'two',0.5)
cd=S.section('Coda',chart('Em9 | Cmaj7#11 | Em9 | Em9'),'intro2',0.3);S.bars[-1]=(S.bars[-1][0],'Coda','final')
def head(b0,M,v,hb):
  S.mel('clar',b0,melody(M),v,late=8,legato=0.92)
  if hb: harm(S,'tbn',b0,melody(M),v-10,below=True,legato=0.92,late=10)
  else: guide(S,'tbn',b0,8,v-26,lo=46,hi=57)
for off,M,hb in ((0,MA,0),(8,MA,0),(16,MB,1),(24,MA3,0)): head(h+off,M,96,hb)
S.mel('clar',ts,melody('>B3:3 E4:1 >F#4:4 >G4:2 F#4:1 E4:1 >B3:2 D4:2'),96,late=8)
S.solo('clar',ts+2,13,52,72,90,59,arc=(0.45,0.9),late=8,trip=(0.04,0.08))
S.mel('clar',ts+15,melody('>G4:2 F#4:2 >E4:4'),96,late=8)
guide(S,'tbn',ts,16,62,lo=46,hi=57)
S.mel('tbn',bs,melody('>B2:3 E3:1 >F#3:4 >G3:2 F#3:1 E3:1 >B2:4'),92,late=10)
S.solo('tbn',bs+2,5,45,62,88,52,arc=(0.5,0.85),late=10,trip=(0.03,0.06))
S.mel('tbn',bs+7,melody('>E3:8'),90,late=10)
for off,M,hb in ((0,MB,1),(8,MA3,0)): head(o+off,M,98,hb)
S.mel('clar',cd,melody('>B3:3 E4:1 >F#4:4 >G4:2 F#4:1 E4:1 >B3:4 r:4 >E4:12'),90,late=8)
pedal(S,'bass',0,4,4,92)
S.tr['bass']=S.tr.get('bass',[])
b4=list(S.tr['bass']); S.bass(lo=28,hi=47,vel=94)
S.tr['bass']=b4+[n for n in S.tr['bass'] if n['tick']>=4*BAR]
qcomp(S,'piano',56,lo=48,hi=58,sparse_modes=('intro2',))
lhroots(S,'piano',46)
S.drums(56,brush_modes=('two','intro2','head','solo'),modes_vel={'intro2':-10})
meta=dict(title='Oxbow Vespers',slug='oxbow_vespers',key='E minor',form='intro-head AABA-clarinet solo AA-trombone solo A-head out B A-coda',style='low-register chamber jazz, straight eighths',
 mix=[["Clarinet","clar",0,71,96,58],["Trombone","tbn",1,57,62,72],["Piano","piano",3,0,78,66],["Upright Bass","bass",2,32,62,64],["Drums","drums",9,0,60,64]])
S.save(V,meta,ARC)
