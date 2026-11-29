# Draft 1 "Low Tide Letters": slow minor bossa, D minor, 128 BPM straight. Tenor sax, piano, bass, bossa kit.
import sys,json
from extra4 import *
from lint import lint
V=sys.argv[1]; ARC=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
S=Song(128,240,1129)
A=chart('Dm9 x2 | Em7b5 | A7alt | Dm9 x2 | Gm7 | C7 | Fmaj7 x2 | Bbmaj7#11 x2 | Em7b5 | A7alt | Dm9 | D7alt')
B=chart('Gm7 x2 | C7 | Fmaj7 | Bbmaj7 x2 | Em7b5 | A7alt | Dm7 | G7#11 | Cm7 | F7 | Bbmaj7 | Eb7#11 | Em7b5 A7alt | Dm9')
MA=('r:1 A3:1 D4:1 E4:1 >F4:4 E4:2 D4:1 >E4:5 r:1 G4:1 Bb4:1 A4:1 >G4:4 F4:1 Eb4:1 C#4:1 Bb3:1 >C#4:4 '
    'r:1 A3:1 D4:1 E4:1 >F4:3 A4:1 >C5:4 A4:2 F4:2 >Bb4:3 A4:1 G4:2 F4:2 >E4:3 G4:1 Bb4:2 D5:2 '
    '>C5:5 A4:1 G4:1 E4:1 >F4:6 r:2 r:1 F4:1 A4:1 C5:1 >E5:3 D5:1 >A4:6 r:2 '
    'r:2 G4:1 Bb4:1 >D5:3 C5:1 >Bb4:3 G4:1 F4:2 C#4:2 >D4:6 r:2 r:2 C4:1 Eb4:1 F#4:1 Bb4:1 >C5:2 ')
MB=('>D5:6 Bb4:1 A4:1 >G4:4 r:1 F4:1 G4:1 A4:1 >Bb4:3 G4:1 E4:2 D4:1 E4:1 >F4:6 r:2 '
    'r:1 D4:1 F4:1 A4:1 >C5:4 >A4:3 F4:1 D4:2 r:2 r:1 E4:1 G4:1 Bb4:1 >D5:4 >C#5:3 Bb4:1 >F4:4 '
    'r:1 A3:1 D4:1 F4:1 >A4:3 C5:1 >B4:4 A4:1 F4:1 >C#5:2 >Bb4:3 G4:1 Eb4:2 D4:2 >A4:3 C5:1 Eb5:2 C5:2 '
    '>D5:6 C5:1 Bb4:1 >A4:4 G4:2 Bb4:2 >G4:2 Bb4:2 >C#5:2 Bb4:1 G4:1 >F4:6 r:2 ')
if V=='lint': lint('A',A,MA);lint('B',B,MB);sys.exit()
S.section('Intro',chart('Dm9 | Bbmaj7#11')*4,'intro',0.35)
h=S.section('Head A',A,'head',0.5);S.section('Head B',B,'head',0.55)
ts=S.section('Tenor solo A',A,'solo',0.7);S.section('Tenor solo B',B,'solo',0.8)
ps=S.section('Piano solo',A,'psolo',0.65)
o=S.section('Head out A',A[:14],'head',0.55)
cd=S.section('Coda',chart('Dm9 | Bbmaj7#11 | Dm9 | Bbmaj7#11 | Dm9 | Dm9'),'coda',0.4);S.bars[-1]=(S.bars[-1][0],'Coda','final')
S.mel('tenor',h,melody(MA),92,late=10,legato=0.95);S.mel('tenor',h+16,melody(MB),94,late=10,legato=0.95)
S.solo('tenor',ts,32,50,72,90,57,arc=(0.35,0.9),late=10)
S.solo('piano',ps,16,55,74,74,62,arc=(0.35,0.8),late=4)
S.mel('tenor',o,melody(MA.rsplit('r:2 G4:1',1)[0]+'r:2 G4:1 Bb4:1 >D5:3 C5:1 >Bb4:3 G4:1 F4:2 C#4:2'),92,late=10,legato=0.95)
S.mel('tenor',cd,melody('>F4:6 E4:1 D4:1 >E4:8 >F4:4 A4:2 C5:2 >A4:8 >D4:16'),86,late=10)
S.mel('piano',4,melody('r:1 A4:1 D5:1 E5:1 >F5:4 >E5:8 r:1 A4:1 D5:1 E5:1 >F5:3 A5:1 >E5:8'),62,late=4)
bossabass(S,'bass',90)
bossacomp(S,'piano',56,modes_vel={'intro':-2,'psolo':-14,'coda':-4},sparse_modes=('intro','coda'))
lhroots(S,'piano',48,skip_modes=('psolo',))
bossakit(S,72,modes_vel={'intro':-10,'coda':-10,'solo':2},ride_modes=('solo',))
meta=dict(title='Low Tide Letters',slug='low_tide_letters',key='D minor',form='intro-head AB (16+16)-tenor solo AB-piano solo A-head out A-coda',style='slow minor bossa nova',
 mix=[["Tenor Sax","tenor",0,66,127,64],["Piano","piano",1,0,78,60],["Upright Bass","bass",2,32,58,64],["Drums","drums",9,0,92,66]])
S.save(V,meta,ARC)
