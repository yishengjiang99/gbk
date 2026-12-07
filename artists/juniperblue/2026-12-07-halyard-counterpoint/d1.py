# Draft 1 "Mooring Light": dark ballad, C minor, 58 BPM lightly swung. Tenor lead, low clarinet guide tones, lush low piano, bass, brushes.
import sys,json
from extra4 import *
from lint import lint
V=sys.argv[1];ARC=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
S=Song(58,290,1207)
A1=chart('Cm9 | Abmaj7#11 | Fm9 | Dm7b5 G7alt | Ebmaj7 | Am7b5 D7b9 | Dm7b5 G7alt | Cm9')
A3=chart('Cm9 | Abmaj7#11 | Fm9 | Dm7b5 G7alt | Ebmaj7 | Am7b5 D7b9 | Dm7b5 G7alt | CmM7')
B=chart('Abmaj7 | Gm7 C7b9 | Fm9 | Bb13 | Ebmaj7 | Am7b5 D7alt | Abmaj7#11 | Dm7b5 G7alt')
H=('>Eb4:3 D4:1 >G4:4 >D5:3 C5:1 G4:2 Eb4:2 >Ab4:3 G4:1 >C5:2 Bb4:1 Ab4:1 >F4:2 Ab4:1 C5:1 >B4:2 Ab4:2 '
   '>G4:6 r:1 Bb3:1 >C4:2 Eb4:1 G4:1 >F#4:2 Eb4:2 >D4:2 F4:1 Ab4:1 >G4:1 F4:1 Eb4:1 B3:1 ')
MA1=H+'>C4:6 r:2 '
MA2=H+'>C4:4 r:1 Eb4:1 G4:1 Bb4:1 '
MA3=H+'>C4:8 '
MB=('>C5:3 Bb4:1 >Eb5:4 >D5:2 Bb4:1 F4:1 >Db5:2 Bb4:2 >Ab4:3 G4:1 >C5:4 >G4:2 Ab4:1 D4:1 >F4:4 '
    '>Bb4:3 G4:1 >D5:4 >C5:2 A4:1 Eb4:1 >F#4:2 C5:2 >Eb4:2 G4:1 C5:1 >D5:4 >C5:2 Ab4:2 >F4:2 B3:2 ')
if V=='lint': lint('A1',A1,MA1);lint('A2',A1,MA2);lint('A3',A3,MA3);lint('B',B,MB);sys.exit()
S.section('Intro',chart('Cm9 | Abmaj7#11 | Fm9 | Dm7b5 G7alt'),'intro',0.35)
h=S.section('Head A1',A1,'ballad',0.45);S.section('Head A2',A1,'ballad',0.5);S.section('Head B',B,'ballad',0.6);S.section('Head A3',A1,'ballad',0.55)
ps=S.section('Piano solo A',A1+A1,'psolo',0.6)
o=S.section('Out B',B,'ballad',0.65);S.section('Out A3',A3,'ballad',0.55)
cd=S.section('Coda',chart('Abmaj7#11 | Dm7b5 G7alt | Abmaj7#11 | CmM7'),'coda',0.35);S.bars[-1]=(S.bars[-1][0],'Coda','final')
for off,M in ((0,MA1),(8,MA2),(16,MB),(24,MA2)): S.mel('tenor',h+off,melody(M),98,late=14,legato=0.95)
for off,M in ((0,MB),(8,MA3)): S.mel('tenor',o+off,melody(M),102,late=14,legato=0.95)
S.mel('tenor',cd,melody('>Eb4:3 D4:1 >G4:4 >F4:2 Ab4:1 C5:1 >B4:2 Ab4:2 >D5:3 C5:1 G4:2 Eb4:2 >C4:8'),94,late=14,legato=0.97)
# piano intro: hook in the middle register
S.mel('piano',0,melody('>Eb4:3 D4:1 >G4:4 >D5:3 C5:1 G4:2 Eb4:2 >Ab4:3 G4:1 >C5:2 Bb4:1 Ab4:1 >F4:2 Ab4:1 C5:1 >B4:4'),70,late=0)
S.mel('piano',ps,melody('>Eb5:3 D5:1 >G5:4 >D5:3 C5:1 G4:2 Eb4:2 '),78,late=0)
S.solo('piano',ps+2,13,58,80,74,67,arc=(0.35,0.7),late=0,motif_p=0.4,trip=(0.1,0.15))
S.mel('piano',ps+15,melody('>Ab4:2 G4:1 Eb4:1 >C4:2 G3:2'),74,late=0)
guide(S,'clar',h+16,16,72,lo=52,hi=63);guide(S,'clar',o,16,74,lo=52,hi=63)
guide(S,'clar',ps+8,8,64,lo=52,hi=63)
S.comp('piano',58,modes_vel={'psolo':-8,'intro':-4},lo=48,hi=58)
lhroots(S,'piano',56,lo=36,hi=47,skip_modes=('psolo',))
S.bass(lo=28,hi=48,vel=90)
S.tr['bass']=[n for n in S.tr['bass'] if n['tick']>=2*BAR]
S.drums(70,modes_vel={'intro':-8,'psolo':0},brush_modes=('intro','ballad','psolo','coda','final'),fills=False)
meta=dict(title='Mooring Light',slug='mooring_light',key='C minor',form='intro-head AABA-piano solo AA-out BA-coda',style='dark jazz ballad',
 mix=[["Tenor Sax","tenor",0,66,124,62],["Clarinet","clar",1,71,70,68],["Piano","piano",3,0,84,66],["Upright Bass","bass",2,32,62,64],["Drums","drums",9,0,74,64]])
S.save(V,meta,ARC)
