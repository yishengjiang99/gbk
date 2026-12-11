# Draft 2 "Obsidian Stair": modal medium-up swing, F# minor (dorian), 152 BPM. Tenor sax lead with trombone in parallel fourths below,
# quartal piano, two-feel/walking bass, ride kit with tom fills.
import sys,json
from j11 import *
V=sys.argv[1];ARC=json.loads(sys.argv[2]) if len(sys.argv)>2 and sys.argv[2]!='lint' else {}
S=Song(152,300,1212)
A=chart('F#m9 x4 | Dmaj7#11 x2 | Bm9 | C#7alt')
A3=chart('F#m9 x4 | Dmaj7#11 x2 | Bm9 | C#7alt')[:7]+chart('F#m9')
B=chart('Am9 x4 | Fmaj7#11 x2 | Dm9 | C#7alt')
MA0=('>F#3:2 B3:1 E4:1 >A4:3 G#4:1 | >F#4:2 E4:1 C#4:1 >B3:4 | r:1 C#4:1 E4:1 F#4:1 >B4:2 A4:1 G#4:1 | >E4:6 r:2 '
     '| >G#4:3 A4:1 >C#5:4 | >B4:2 A4:1 F#4:1 >E4:4 | >D4:2 F#4:1 A4:1 >C#5:2 B4:2 ')
MA=MA0+'| >A4:3 F4:1 >D4:2 r:2'
MA3=MA0[:MA0.rfind('| >D4')]+'| >D4:2 F#4:1 A4:1 >C#5:2 B4:2 | >F#4:8'
MB=('>A3:2 D4:1 G4:1 >C5:3 B4:1 | >A4:2 G4:1 E4:1 >D4:4 | r:1 E4:1 G4:1 A4:1 >D5:2 C5:1 B4:1 | >G4:6 r:2 '
    '| >B4:3 C5:1 >E5:4 | >D5:2 C5:1 A4:1 >G4:4 | >F4:2 A4:1 C5:1 >E5:2 D5:2 | >B4:2 A4:1 F4:1 >E4:2 D4:2')
if 'lint' in sys.argv:
  for n,b,m in (('A',A,MA),('A3',A3,MA3),('B',B,MB)): mlint(n,b,m)
  sys.exit()
S.section('Intro',chart('F#m9 x4'),'intro',0.35)
h=S.section('Head A1',A,'two',0.5);S.section('Head A2',A,'two',0.55);S.section('Head B',B,'head',0.62);S.section('Head A3',A,'two',0.55)
ts=S.section('Tenor solo A1',A,'solo',0.66);S.section('Tenor solo A2',A,'solo',0.72);S.section('Tenor solo B',B,'solo',0.8);S.section('Tenor solo A3',A,'solo',0.75)
ps=S.section('Piano solo A1',A,'psolo',0.66);S.section('Piano solo A2',A,'psolo',0.72)
o=S.section('Out B',B,'head',0.7);S.section('Out A3',A3,'two',0.6)
cd=S.section('Coda',chart('Dmaj7#11 | Dmaj7#11 | F#m9 | F#m9'),'two',0.4);S.bars[-1]=(S.bars[-1][0],'Coda','final')
for off,M in ((0,MA),(8,MA),(16,MB),(24,MA)):
  S.mel('tenor',h+off,melody(M),100,late=6,legato=0.9)
  if off>=8: S.mel('tbn',h+off,melody(M),88,trans=-5,late=9,legato=0.9)
for off,M in ((0,MB),(8,MA3)):
  S.mel('tenor',o+off,melody(M),104,late=6,legato=0.9); S.mel('tbn',o+off,melody(M),90,trans=-5,late=9,legato=0.9)
S.mel('tenor',ts,melody('>F#3:2 B3:1 E4:1 >A4:3 G#4:1 | >F#4:2 E4:1 C#4:1 >B3:4'),100,late=6)
S.solo('tenor',ts+2,30,52,74,100,64,arc=(0.45,0.9),motif_p=0.45)
S.mel('piano',ps,melody('>F#4:2 B4:1 E5:1 >A5:3 G#5:1 | >F#5:2 E5:1 C#5:1 >B4:4'),86,late=0)
S.solo('piano',ps+2,14,55,79,84,67,arc=(0.45,0.85),motif_p=0.45,late=0)
guide(S,'tbn',ps,16,70,lo=48,hi=58)
S.mel('tenor',cd,melody('>G#4:3 A4:1 >C#5:4 | >B4:2 A4:1 F#4:1 >E4:4 | >F#4:16'),98,late=6,legato=0.97)
S.mel('tbn',cd,melody('>D#4:3 E4:1 >G#4:4 | >F#4:2 E4:1 C#4:1 >B3:4 | >C#4:16'),86,late=9,legato=0.97)
pedal(S,'bass',0,4,6,90,pat=((0,3),(3,1),(5,3)),lo=30,hi=42)
S.bars[:4]=[(c,n,'tacet') for c,n,m in S.bars[:4]]; S.bass(lo=28,hi=50,vel=90); S.bars[:4]=[(c,n,'intro') for c,n,m in S.bars[:4]]
qcomp(S,'piano',60,modes_vel={'psolo':-10,'intro':-2},lo=48,hi=60)
lhroots(S,'piano',54,lo=34,hi=46,skip_modes=('psolo',))
S.drums(66,modes_vel={'intro':-8,'two':-4})
meta=dict(title='Obsidian Stair',slug='obsidian',key='F# minor',form='intro vamp-head AABA-tenor solo AABA-piano solo AA-out BA-coda',style='modal medium-up swing',
 mix=[["Tenor Sax","tenor",0,66,108,62],["Trombone","tbn",1,57,72,68],["Piano","piano",3,0,80,64],["Upright Bass","bass",2,32,66,64],["Drums","drums",9,0,62,64]])
S.save(V,meta,ARC)
