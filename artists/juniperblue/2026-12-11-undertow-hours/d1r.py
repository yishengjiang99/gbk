# Draft 1 "Undertow Hours": dark slow ballad, Eb minor, 64 BPM light swing. Tenor sax lead, trombone harmony/guide tones,
# low piano with LH roots, two-feel bass, brushes.
import sys,json
from j11 import *
V=sys.argv[1];ARC=json.loads(sys.argv[2]) if len(sys.argv)>2 and sys.argv[2]!='lint' else {}
LINT='lint' in sys.argv
S=Song(64,300,1211)
A1=chart('Ebm9 | EbmM7 | Ebm7 | Ab13 | Cbmaj7 | Fm7b5 Bb7alt | Ebm9 Cm7b5 | Fm7b5 Bb7alt')
A2=chart('Ebm9 | EbmM7 | Ebm7 | Ab13 | Cbmaj7 | Fm7b5 Bb7alt | Ebm9 Cm7b5 | Ebm9 Eb7alt')
A3=chart('Ebm9 | EbmM7 | Ebm7 | Ab13 | Cbmaj7 | Fm7b5 Bb7alt | Cbmaj7 Bb7alt | Ebm9')
B=chart('Abm9 | Db13 | Gbmaj7 | Ebm7 | Abm7 Db7 | Gbmaj7 Cbmaj7 | Fm7b5 | Bb7alt')
CORE='r:1 Bb3:1 >Eb4:1 F4:1 >Gb4:4 | >F4:2 D4:2 >Bb3:4 | r:1 Bb3:1 Db4:1 Eb4:1 >Gb4:2 Bb4:2 | >Ab4:3 F4:1 >C4:4 | r:1 Gb4:1 Bb4:1 Db5:1 >Eb5:3 Db5:1 | >B4:2 Ab4:2 >Gb4:2 D4:2 '
MA1=CORE+'| >Eb4:3 F4:1 Gb4:2 Eb4:2 | >F4:3 Eb4:1 >D4:4'
MA2=CORE+'| >Eb4:3 F4:1 Gb4:2 Eb4:2 | >Eb4:4 r:1 Db4:1 E4:1 Gb4:1'
MA3=CORE+'| >Eb4:3 F4:1 >Gb4:2 D4:2 | >Eb4:8'
MB=('>B4:3 Bb4:1 >Ab4:2 Gb4:2 | >F4:4 r:1 Ab4:1 Bb4:1 Db5:1 | >F5:3 Eb5:1 >Db5:4 | r:2 Gb4:1 Bb4:1 >Db5:4 '
    '| >B4:2 Ab4:2 >F4:2 Ab4:1 B4:1 | >Bb4:3 Db5:1 >Bb4:2 Gb4:2 | >Ab4:2 B4:2 >Eb5:4 | >D5:2 B4:2 >Ab4:2 Gb4:1 F4:1')
PS=('r:1 Bb4:1 >Eb5:1 F5:1 >Gb5:3 F5:1 | >D5:2 Bb4:1 F4:1 >D5:1 C5:1 Bb4:2 | r:1 Gb4:1 Bb4:1 Db5:1 >F5:2 Eb5:1 Db5:1 | >C5:3 Bb4:1 >F4:2 Gb4:1 Ab4:1 '
    '| >Bb4:2 Db5:1 Eb5:1 >Gb5:3 Eb5:1 | >Eb5:1 B4:1 Ab4:1 F4:1 >D5:1 Db5:1 B4:1 Ab4:1 | >Gb4:3 F4:1 >Eb4:2 Gb4:1 Bb4:1 | >Eb5:4 r:1 Db5:1 B4:1 G4:1')
MBX=('>B4:3 Bb4:1 >Ab4:2 Gb4:1 Eb4:1 | >F4:3 Gb4:1 Ab4:1 Bb4:1 Db5:1 Eb5:1 | >F5:3 Eb5:1 >Db5:2 Bb4:1 Ab4:1 | >Gb4:2 Bb4:1 Db5:1 >F5:3 Db5:1 '
     '| >Eb5:2 B4:1 Ab4:1 >F4:2 Ab4:1 B4:1 | >Bb4:3 Db5:1 >Eb5:2 Bb4:1 Gb4:1 | >Ab4:2 B4:2 >Eb5:3 D5:1 | >D5:2 Db5:1 B4:1 >Ab4:2 Gb4:1 F4:1')
if LINT:
  mlint('PS',A2,PS); mlint('MBX',B,MBX)
  for n,b,m in (('A1',A1,MA1),('A2',A2,MA2),('A3',A3,MA3),('B',B,MB)): mlint(n,b,m)
  sys.exit()
INTRO=chart('Cbmaj7 | Fm7b5 Bb7alt | Ebm9 | Fm7b5 Bb7alt')
S.section('Intro',INTRO,'ballad',0.3)
h=S.section('Head A1',A1,'ballad',0.45);S.section('Head A2',A2,'ballad',0.5);S.section('Head B',B,'ballad',0.6);S.section('Head A3',A3[:6]+A1[6:],'ballad',0.55)
ps=S.section('Piano solo A',A2,'psolo',0.55)
o=S.section('Out B',B,'ballad',0.65);S.section('Out A3',A3,'ballad',0.5)
cd=S.section('Coda',chart('Cbmaj7 | Bb7alt | Ebm9'),'ballad',0.3);S.bars[-1]=(S.bars[-1][0],'Coda','final')
S.mel('piano',0,melody('r:1 Gb4:1 Bb4:1 Db5:1 >Eb5:3 Db5:1 | >B4:2 Ab4:2 >Gb4:2 D4:2 | >Eb4:8 | r:8'),70,late=0)
for off,M in ((0,MA1),(8,MA2),(16,MB),(24,MA1)):
  S.mel('tenor',h+off,melody(M),98,late=14,legato=0.95)
  if off>=16: harm(S,'tbn',h+off,melody(M),76,below=True,legato=0.95,late=18)
guide(S,'tbn',h+8,8,66,lo=50,hi=60)
S.mel('piano',ps,melody(PS),94,late=0,legato=0.9)
S.mel('tenor',o,melody(MBX),100,late=14,legato=0.95); guide(S,'tbn',o,8,70,lo=48,hi=58)
S.mel('tenor',o+8,melody(MA3),98,late=14,legato=0.95); harm(S,'tbn',o+8,melody(MA3),76,below=True,legato=0.95,late=18)
S.mel('tenor',cd,melody('r:1 Gb4:1 Bb4:1 Db5:1 >Eb5:3 Db5:1 | >D5:2 B4:2 >Gb4:2 D4:2 | >Eb4:16'),96,late=14,legato=0.97)
S.mel('tbn',cd,melody('r:2 Eb4:1 Gb4:1 >Bb4:4 | >Ab4:2 Gb4:2 >D4:2 B3:2 | >Bb3:16'),72,late=18,legato=0.97)
balladbass(S,'bass',92,lo=27,hi=45)
S.comp('piano',56,modes_vel={'psolo':-6},lo=48,hi=58)
lhroots(S,'piano',54,lo=34,hi=46,beats=(0,))
balladkit(S,78,ride_modes=('psolo',))
meta=dict(title='Undertow Hours',slug='undertow',key='Eb minor',form='intro-head AABA-piano solo A-out B (paraphrase) A-coda',style='dark slow ballad',
 mix=[["Tenor Sax","tenor",0,66,120,62],["Trombone","tbn",1,57,64,70],["Piano","piano",3,0,80,64],["Upright Bass","bass",2,32,76,64],["Drums","drums",9,0,76,64]])
S.save(V,meta,ARC)
