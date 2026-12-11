# Draft 3 "Candlewax Bolero": jazz bolero, B minor, 84 BPM straight eighths. Flugelhorn lead (low, warm), trombone harmony below,
# low piano bolero comp with LH roots, bolero bass, bongos/congas/cross-stick.
import sys,json
from j11 import *
V=sys.argv[1];ARC=json.loads(sys.argv[2]) if len(sys.argv)>2 and sys.argv[2]!='lint' else {}
S=Song(84,240,1213)
A=chart('Bm9 | Bm9 | C#m7b5 | F#7alt | Bm9 | B7alt | Em9 | Em9 | A13 | Dmaj7 | Gmaj7 | C#m7b5 F#7alt | Bm9 | Gmaj7 | C#m7b5 | F#7alt')
B=chart('Dmaj7 | Bm9 | Em9 | A13 | F#m7 | B7alt | Em9 | A13 | Dmaj7 | Am9 D13 | Gmaj7 | Gm6 | F#m7 | B7alt | Em9 | C#m7b5 F#7alt')
MA=('>F#4:3 D4:3 C#4:2 | >B3:4 r:2 C#4:1 D4:1 | >E4:3 G4:3 B4:2 | >A4:3 G4:3 >E4:2 '
    '| >D4:4 r:1 D4:1 E4:1 F#4:1 | >A4:3 G4:3 D#4:2 | >E4:6 r:1 B3:1 | >F#4:3 G4:3 B4:2 '
    '| >C#5:3 B4:3 F#4:2 | >A4:4 F#4:2 E4:2 | >F#4:4 r:1 E4:1 F#4:1 G4:1 | >G4:3 E4:1 >A#4:2 G4:2 '
    '| >B4:3 F#4:3 D4:2 | >F#4:3 E4:3 D4:2 | >E4:3 G4:3 C#4:2 | >A#3:3 D4:3 E4:2')
MB=('>A4:3 F#4:3 E4:2 | >D4:4 r:2 E4:1 F#4:1 | >G4:3 B4:3 D5:2 | >C#5:4 B4:2 A4:2 '
    '| >A4:3 C#5:3 E5:2 | >D#5:3 C5:3 A4:2 | >B4:4 G4:2 F#4:2 | >E4:4 r:2 F#4:1 G4:1 '
    '| >A4:3 F#4:3 E4:2 | >G4:2 E4:2 >F#4:2 C5:2 | >B4:6 r:1 A4:1 | >Bb4:3 G4:3 E4:2 '
    '| >A4:3 C#5:3 B4:2 | >A4:3 G4:3 D#4:2 | >F#4:3 G4:3 B4:2 | >G4:2 E4:2 >A#4:2 G4:2')
if 'lint' in sys.argv:
  for n,b,m in (('A',A,MA),('B',B,MB)): mlint(n,b,m)
  sys.exit()
S.section('Intro',chart('Em9 | F#7alt | Bm9 | F#7alt'),'intro',0.3)
a=S.section('Head A',A,'head',0.5); b=S.section('Head B',B,'head',0.6)
ps=S.section('Piano solo A',A,'psolo',0.55)
o=S.section('Out B',B,'head',0.68)
cd=S.section('Coda',chart('Em9 | F#7alt | Bm9 | Bm9'),'coda',0.35);S.bars[-1]=(S.bars[-1][0],'Coda','final')
S.mel('flg',a,melody(MA),94,late=4,legato=0.94)
S.mel('flg',b,melody(MB),96,late=4,legato=0.94); harm(S,'tbn',b+8,melody(' '.join(MB.split('|')[8:])),84,below=True,legato=0.94,late=8)
guide(S,'tbn',a+8,8,72,lo=48,hi=58)
S.mel('piano',ps,melody(' '.join(MA.split('|')[:2]).replace('4:','5:').replace('B3:','B4:')),76,late=0)
S.solo('piano',ps+2,14,55,77,76,64,arc=(0.4,0.8),motif_p=0.5,late=0,trip=(0.0,0.0))
S.mel('flg',o,melody(MB),100,late=4,legato=0.94); harm(S,'tbn',o,melody(MB),86,below=True,legato=0.94,late=8)
S.mel('flg',cd,melody('>G4:3 F#4:3 E4:2 | >A#3:3 D4:3 E4:2 | >D4:16'),92,late=4,legato=0.97)
S.mel('tbn',cd,melody('>D4:3 B3:3 G3:2 | >E3:3 G3:3 C4:2 | >F#3:16'),82,late=8,legato=0.97)
S.mel('piano',0,melody('>B4:3 G4:3 F#4:2 | >E4:3 G4:3 A#4:2 | >B4:3 F#4:3 D4:2 | >C#4:4 E4:4'),70,late=0)
bolerobass(S,'bass',88,lo=28,hi=45)
bolerocomp(S,'piano',56,lo=50,hi=60,modes_vel={'psolo':-8},sparse_modes=('intro','psolo'))
bolerokit(S,82,light_modes=('intro','coda'))
meta=dict(title='Candlewax Bolero',slug='candlewax',key='B minor',form='intro-head A(16) B(16)-piano solo A-out B-coda',style='jazz bolero',
 mix=[["Flugelhorn","flg",0,56,80,62],["Trombone","tbn",1,57,72,68],["Piano","piano",3,0,80,64],["Upright Bass","bass",2,32,66,64],["Drums","drums",9,0,70,64]])
S.save(V,meta,ARC)
