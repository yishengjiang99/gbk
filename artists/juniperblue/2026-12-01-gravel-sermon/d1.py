# Draft 1 "Peat Smoke": dark baritone-sax ballad, C minor, 63 BPM, bari, piano, bass, brushes.
import sys,json
from extra4 import *
from lint import lint
V=sys.argv[1]; ARC=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
S=Song(63,290,1201)
A=chart('Cm9 | Fm9 Bb13 | Ebmaj7 | Abmaj7#11 | Dm7b5 | G7alt | Cm9 Am7b5 | Dm7b5 G7alt')
A3=chart('Cm9 | Fm9 Bb13 | Ebmaj7 | Abmaj7#11 | Dm7b5 | G7alt | Dm7b5 G7alt | Cm9')
B=chart('Fm9 | Bb13 | Ebmaj7 | Am7b5 D7alt | Gm7 | C7 | Fm9 | Dm7b5 G7alt')
M6='r:1 G3:1 >Bb3:1 C4:1 >D4:4 >Eb4:3 C4:1 >D4:2 G3:2 >Bb3:6 G3:1 Ab3:1 >G3:4 r:1 C4:1 D4:1 >Eb4:1 >F4:3 Eb4:1 >D4:2 C4:2 >B3:4 r:1 Ab3:1 Bb3:1 B3:1 '
MA=M6+'>C4:3 Eb4:1 >Eb4:2 C4:1 A3:1 >Ab3:4 >G3:4 '
MA3=M6+'>F3:2 Ab3:1 C4:1 >B3:2 Ab3:1 F3:1 >C4:6 r:2 '
MB=('r:1 C4:1 Eb4:1 F4:1 >G4:4 >F4:3 D4:1 >Ab3:4 >G3:2 Bb3:2 >D4:4 >C4:3 Eb4:1 >F#4:2 Eb4:2 '
    '>D4:6 Bb3:1 A3:1 >G3:3 Bb3:1 >E4:4 >Eb4:3 C4:1 >Ab3:2 G3:2 >F3:2 Ab3:1 C4:1 >B3:4 ')
if V=='lint': lint('A',A,MA);lint('A3',A3,MA3);lint('B',B,MB);sys.exit()
S.section('Intro',chart('Cm9 | Abmaj7#11 | Dm7b5 | G7alt'),'ballad',0.3)
h=S.section('Head A1',A,'ballad',0.45);S.section('Head A2',A,'ballad',0.5);S.section('Head B',B,'ballad',0.55);S.section('Head A3',A3,'ballad',0.5)
ts=S.section('Baritone solo',A+A3,'solo',0.7)
o=S.section('Head out B',B,'ballad',0.6);S.section('Head out A3',A3,'ballad',0.5)
cd=S.section('Coda',chart('Abmaj7#11 | Dm7b5 G7alt | Cm9 | Cm9'),'ballad',0.3);S.bars[-1]=(S.bars[-1][0],'Coda','final')
for off,M in ((0,MA),(8,MA),(16,MB),(24,MA3)): S.mel('bari',h+off,melody(M),96,late=10,legato=0.95)
S.mel('bari',ts,melody('r:1 G3:1 >Bb3:1 C4:1 >D4:2 F4:1 >Eb4:1 >G4:4 r:1 F4:1 D4:1 Bb3:1'),96,late=10)
S.solo('bari',ts+2,13,43,65,92,58,arc=(0.45,0.9),late=10,trip=(0.08,0.12))
S.mel('bari',ts+15,melody('>Eb4:2 D4:1 Bb3:1 >C4:4'),96,late=10)
for off,M in ((0,MB),(8,MA3)): S.mel('bari',o+off,melody(M),98,late=10,legato=0.95)
S.mel('bari',cd,melody('>G3:4 r:1 C4:1 D4:1 >Eb4:1 >F4:3 Eb4:1 >B3:4 >C4:16'),92,late=10)
S.bass(lo=28,hi=48,vel=96)
S.comp('piano',58,modes_vel={'solo':-4},lo=48,hi=58)
lhroots(S,'piano',48,beats=(0,))
S.drums(58,brush_modes=('ballad','solo'),modes_vel={'ballad':-6})
meta=dict(title='Peat Smoke',slug='peat_smoke',key='C minor',form='intro-head AABA-baritone solo AA-head out B A-coda',style='dark baritone sax ballad',
 mix=[["Baritone Sax","bari",0,67,100,60],["Piano","piano",3,0,78,70],["Upright Bass","bass",2,32,62,64],["Drums","drums",9,0,60,64]])
S.save(V,meta,ARC)
