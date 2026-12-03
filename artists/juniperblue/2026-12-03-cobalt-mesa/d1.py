# Draft 1 "Thornwood Waltz": dark jazz waltz, E minor, 144 BPM in 3. Tenor lead, trombone harmony, piano, bass, kit.
import sys,json
from w3 import *
V=sys.argv[1];ARC=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
S=W(144,300,1203)
A=chart('Em9 | Em9 | Cmaj7#11 | Cmaj7#11 | Am9 | D13 | Gmaj7 | Cmaj7#11 | F#m7b5 | B7alt | Em9 | C#m7b5 | Am9 | B7alt | Em9 | B7alt')
A3=chart('Em9 | Em9 | Cmaj7#11 | Cmaj7#11 | Am9 | D13 | Gmaj7 | Cmaj7#11 | F#m7b5 | B7alt | Em9 | C#m7b5 | Am9 | B7alt | Em9 | Em9')
B=chart('Am9 | D13 | Gmaj7 | Cmaj7#11 | F#m7b5 | B7alt | Em9 | E7alt | Am9 | D13 | Bm7 | E7alt | Cmaj7#11 | Cmaj7#11 | F#m7b5 | B7alt')
M12=('r:1 B3:1 >E4:1 F#4:1 >G4:2 >F#4:4 D4:2 r:1 E4:1 >G4:1 A4:1 >B4:2 >F#4:4 E4:2 '
     '>C5:3 B4:1 A4:1 G4:1 >F#4:3 E4:1 D4:1 E4:1 >D4:2 G4:1 B4:1 >F#4:2 >E4:6 '
     'r:1 F#3:1 >A3:1 C4:1 >E4:2 >D#4:3 C4:1 >A3:2 >B3:2 E4:2 >G4:2 >G4:3 E4:1 >C#4:2 ')
MA=M12+'>E4:2 A4:2 >B4:2 >C5:3 A4:1 >G4:2 >F#4:6 >D#4:3 r:3 '
MA3=M12+'>E4:2 A4:2 >B4:2 >C5:3 A4:1 >G4:2 >F#4:3 D4:1 >B3:2 >E4:6 '
MB=('>A3:2 C4:1 E4:1 >G4:2 >F#4:4 E4:2 >D4:2 G4:1 A4:1 >B4:2 >B4:3 G4:1 >F#4:2 '
    '>E4:2 C4:2 >A3:2 >D#4:2 >G4:4 >F#4:3 E4:1 >D4:2 >G#3:2 C4:2 >D4:2 '
    '>C4:2 E4:2 >G4:2 >C5:4 B4:2 >A4:3 F#4:1 >D4:2 >G#4:3 F4:1 >D4:2 '
    '>E4:6 r:1 E4:1 >F#4:1 G4:1 >B4:2 >A4:3 E4:1 >C4:2 >D#4:3 r:3 ')
if V=='lint': lint('A',A,MA);lint('A3',A3,MA3);lint('B',B,MB);sys.exit()
S.section('Intro',chart('Em9 | Cmaj7#11 | Em9 | Cmaj7#11 | Am9 | B7alt | Em9 | B7alt'),'intro',0.35)
h=S.section('Head A1',A,'one',0.5);S.section('Head A2',A,'head',0.55);S.section('Head B',B,'head',0.6);S.section('Head A3',A3,'head',0.6)
ts=S.section('Tenor solo',A+A,'solo',0.75)
bs=S.section('Trombone solo',B+A3,'solo',0.75)
o=S.section('Head out B',B,'head',0.65);S.section('Head out A3',A3,'head',0.6)
cd=S.section('Coda',chart('Cmaj7#11 | B7alt | Cmaj7#11 | B7alt | Em9 | Em9'),'one',0.35);S.bars[-1]=(S.bars[-1][0],'Coda','final')
def horns(b0,M,v):
  S.mel('tenor',b0,melody(M),v,late=6,legato=0.9); harm3(S,'tbn',b0,melody(M),v-8,late=8)
horns(h,MA,100);horns(h+16,MA,102);horns(h+32,MB,104);horns(h+48,MA3,104)
S.solo('tenor',ts,31,52,72,100,64,arc=(0.45,0.85))
S.mel('tenor',ts+31,melody('>E4:6'),100)
S.solo('tbn',bs,31,45,65,94,52,arc=(0.45,0.9),late=10)
S.mel('tbn',bs+31,melody('>B3:6'),96)
guide3(S,'tbn',ts+16,15,66,lo=48,hi=58);guide3(S,'tenor',bs+16,15,72,lo=55,hi=64)
horns(o,MB,104);horns(o+16,MA3,102)
S.mel('tenor',cd,melody('>E4:6 >D#4:6 >E4:3 F#4:3 >D#4:6 >B3:6 >E4:6'),96);S.mel('tbn',cd,melody('>B3:6 >A3:6 >B3:6 >A3:6 >G3:6 >G3:6'),88)
S.bass(lo=28,hi=50,vel=94)
S.comp('piano',58,modes_vel={'intro':-4,'one':-4},lo=48,hi=59)
lh3(S,'piano',50)
S.drums(74,modes_vel={'intro':-8,'one':-6},brush_modes=('intro','one'))
meta=dict(title='Thornwood Waltz',slug='thornwood_waltz',key='E minor',form='intro-head AABA (16-bar)-tenor solo AA-trombone solo BA-head out BA-coda',style='dark jazz waltz',
 mix=[["Tenor Sax","tenor",0,66,124,61],["Trombone","tbn",1,57,66,68],["Piano","piano",3,0,78,70],["Upright Bass","bass",2,32,68,64],["Drums","drums",9,0,72,64]])
S.save(V,meta,ARC)
