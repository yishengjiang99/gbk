# Draft 1 "Tallow Blues": slow minor blues, D minor, 70 BPM triplet swing. Bari lead, stride-ish piano, bass, brushes.
import sys,json
from extra4 import *
from extra2 import harm
from lint import lint
V=sys.argv[1];ARC=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
S=Song(70,320,1205)
BL=chart('Dm9 | Gm9 | Dm9 | Am7b5 D7alt | Gm9 | Gm9 | Dm9 | Dm9 | Bb7#11 | A7alt | Dm9 Bb7#11 | Em7b5 A7alt')
BLF=chart('Dm9 | Gm9 | Dm9 | Am7b5 D7alt | Gm9 | Gm9 | Dm9 | Dm9 | Bb7#11 | A7alt | Dm9 Bb7#11 | Em7b5 A7alt | Dm9')
H8=('r:1 >A3:1 >C4:1 D4:1 >F4:2 >E4:1 D4:1 >F4:3 D4:1 >Bb3:4 '
    'r:1 >A3:1 >C4:1 D4:1 >F4:2 >G4:1 Ab4:1 >G4:2 Eb4:2 >F#4:2 C4:2 '
    'r:1 >D4:1 >F4:1 G4:1 >Bb4:2 >A4:1 G4:1 >A4:3 F4:1 >D4:4 '
    'r:1 >A3:1 >C4:1 D4:1 >F4:1 E4:1 >D4:2 >A3:6 r:2 ')
MH=H8+'>Ab4:3 G4:1 >E4:2 D4:2 >C#4:2 Bb3:1 C4:1 >F4:2 G4:2 >F4:4 >D4:2 E4:2 >D4:2 Bb3:2 >C#4:2 A3:2 '
MF=H8+'>Ab4:3 G4:1 >E4:2 D4:2 >C#4:2 Bb3:1 C4:1 >F4:2 G4:2 >F4:4 >D4:2 E4:2 >D4:2 Bb3:2 >C#4:2 A3:2 >D4:8 '
if V=='lint': lint('H',BL,MH);lint('F',BLF,MF);sys.exit()
S.section('Intro',chart('Dm9 | Gm9 | Em7b5 A7alt | Dm9 A7alt'),'stride',0.35)
h=S.section('Head 1',BL,'two',0.5);S.section('Head 2',BL,'walk',0.55)
bs=S.section('Bari solo',BL+BL,'walk',0.75)
ps=S.section('Piano solo',BL,'stride',0.6)
o=S.section('Head out',BLF,'walk',0.6)
cd=S.section('Coda',chart('Bb7#11 | A7alt | Dm9'),'coda',0.35);S.bars[-1]=(S.bars[-1][0],'Coda','final')
S.mel('bari',h,melody(MH),96,late=10,legato=0.9);S.mel('bari',h+12,melody(MH),98,late=10,legato=0.9)
S.solo('bari',bs,23,45,67,94,57,arc=(0.4,0.85),late=10,trip=(0.08,0.14))
S.mel('bari',bs+23,melody('>A3:6 r:2'),96)
S.mel('bari',o,melody(MF),100,late=10,legato=0.9)
S.mel('bari',cd,melody('>Ab3:3 G3:1 >E3:4 >C#4:4 >Bb3:4 >D4:8'),94)
# piano: stride in intro / piano solo / coda, comping elsewhere; RH solo line over stride
STR=('stride','coda','final')
for b in range(len(S.bars)):
  if S.bars[b][2] in STR: stride(S,'piano',b,1,64)
S.solo('piano',ps,11,62,77,76,67,arc=(0.45,0.8),late=4,trip=(0.1,0.15))
S.mel('piano',ps+11,melody('>D5:2 A4:2 >F4:4'),78)
S.mel('piano',0,melody('r:4 >A4:1 C5:1 >D5:2 >F5:3 D5:1 >Bb4:4 r:8 r:8'),74)
S.comp('piano',62,skip_modes=STR,lo=48,hi=58,modes_vel={'two':-4})
S.bass(lo=28,hi=50,vel=88)
S.tr['bass']=[n for n in S.tr['bass'] if S.bars[n['tick']//BAR][2] not in('stride','coda')]
S.drums(76,brush_modes=('stride','two','walk','coda','final'),modes_vel={'stride':-6})
meta=dict(title='Tallow Blues',slug='tallow_blues',key='D minor',form='stride intro-two head choruses-two bari choruses-stride piano chorus-head out-coda',style='slow minor blues with stride piano',
 mix=[["Baritone Sax","bari",0,67,82,60],["Piano","piano",3,0,84,70],["Upright Bass","bass",2,32,62,64],["Drums","drums",9,0,72,64]])
S.save(V,meta,ARC)
