# Draft 3 "Lampblack Bebop": medium-up bebop, Ab major, 184 BPM swing. Flugelhorn lead (warm, low), tenor sax in harmony below on the bridge/out,
# piano comping, walking bass, ride kit.
import sys,json
from extra4 import *
V=sys.argv[1];ARC=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
S=Song(184,300,1211)
A=chart('Abmaj7 | Fm7 | Bbm7 | Eb7 | Abmaj7 | Db7 | Bbm7 Eb7 | Abmaj7')
B=chart('Dbmaj7 | Dm7b5 G7alt | Cm7 | F7 | Bbm7 | Eb7 | Abmaj7 | Bbm7 Eb7')
#          Abmaj7              Fm7                Bbm7               Eb7
HA=('r:1 >C4:1 Eb4:1 G4:1 >Bb4:2 Ab4:1 G4:1 | >Ab4:3 G4:1 >F4:2 C4:2 | >Db4:1 F4:1 Ab4:1 >C5:3 Bb4:1 Ab4:1 | >G4:1 F4:1 Db4:1 Bb3:1 >Bb3:2 D4:1 F4:1 '
#          Abmaj7              Db7                Bbm7 Eb7
   '| >C5:2 Bb4:1 G4:1 >Eb4:2 C4:2 ')
HA2='| >F4:2 Ab4:1 C5:1 >Eb4:2 C4:1 Ab3:1 | >Db4:2 F4:1 Ab4:1 >G4:2 F4:1 D4:1 '
MA1=HA+HA2+'| >Eb4:6 r:2 '
MA2=HA+HA2+'| >Eb4:3 r:1 >C4:2 Eb4:1 G4:1 '
MA3=HA+HA2+'| >C4:8 '
#          Dbmaj7              Dm7b5 G7alt        Cm7                F7
MB=('>F4:1 Ab4:1 C5:1 >Eb5:2 D5:1 C5:1 Ab4:1 | >Ab4:2 F4:1 D4:1 >Ab4:1 F4:1 Db4:1 B3:1 | >G4:2 Eb4:1 C4:1 >Eb4:2 G4:1 Bb4:1 | >A4:2 C5:1 Eb5:1 >D5:2 C5:1 A4:1 '
#          Bbm7                Eb7                Abmaj7             Bbm7 Eb7
   '| >Db5:2 Bb4:1 F4:1 >Ab4:2 F4:1 Db4:1 | >Eb4:2 G4:1 Bb4:1 >Db5:2 Bb4:1 G4:1 | >C5:2 Bb4:1 Ab4:1 >G4:2 Eb4:2 | >F4:2 Ab4:1 C5:1 >Db5:2 Bb4:1 G4:1 ')
S.section('Intro',chart('Bbm7 | Eb7 | Abmaj7 | Abmaj7'),'intro',0.35)
h=S.section('Head A1',A,'head',0.5);S.section('Head A2',A,'head',0.55);S.section('Head B',B,'head',0.6);S.section('Head A3',A,'head',0.55)
fs=S.section('Flugel solo AA',A+A,'solo',0.7);S.section('Flugel solo B',B,'solo',0.75);S.section('Flugel solo A',A,'solo',0.72)
ps=S.section('Piano solo A',A,'psolo',0.7);S.section('Piano solo B',B,'psolo',0.72);S.section('Piano solo A2',A,'psolo',0.7)
o=S.section('Out B',B,'head',0.68);S.section('Out A3',A,'head',0.6)
cd=S.section('Coda',chart('Db7 | Bbm7 Eb7 | Abmaj7 | Abmaj7'),'coda',0.4);S.bars[-1]=(S.bars[-1][0],'Coda','final')
for off,M in ((0,MA1),(8,MA2),(16,MB),(24,MA2)):
  S.mel('flg',h+off,melody(M),100,late=6,legato=0.88)
  if off==16: harm(S,'tenor',h+off,melody(M),86,below=True,legato=0.9,late=8)
for off,M in ((0,MB),(8,MA3)):
  S.mel('flg',o+off,melody(M),102,late=6,legato=0.88); harm(S,'tenor',o+off,melody(M),88,below=True,legato=0.9,late=8)
S.mel('flg',0,melody('>F4:2 Ab4:1 C5:1 >Eb5:2 C5:1 Ab4:1 | >G4:2 F4:1 Db4:1 >Bb3:2 D4:1 F4:1 | >C4:8 | r:4 r:1 >C4:1 Eb4:1 G4:1'),92,late=6)
S.mel('flg',fs,melody(HA),104,late=6)
S.solo('flg',fs+2,28,53,76,102,66,arc=(0.45,0.9),motif_p=0.45)
S.mel('flg',fs+30,melody('>F4:3 Eb4:1 >C4:2 Ab3:2 | >Db4:2 F4:1 Ab4:1 >G4:2 Bb3:1 D4:1 '),104,late=6)
S.mel('piano',ps,melody(HA),88,late=0)
S.solo('piano',ps+2,20,55,79,86,67,arc=(0.45,0.9),motif_p=0.45,late=0)
S.mel('piano',ps+22,melody('>F4:3 Eb4:1 >C4:2 Ab3:2 | >Eb4:6 r:2 '),84,late=0)
guide(S,'tenor',fs+8,24,74,lo=50,hi=62); guide(S,'tenor',ps,24,76,lo=50,hi=62)
S.mel('flg',cd,melody('>F4:3 Eb4:1 >C4:2 Ab3:2 | >Db4:2 F4:1 Ab4:1 >G4:2 Bb3:1 D4:1 | >C4:16'),98,late=6,legato=0.97)
S.bass(lo=28,hi=50,vel=90)
S.comp('piano',58,modes_vel={'psolo':-8,'intro':-4},lo=48,hi=58)
lhroots(S,'piano',56,lo=36,hi=47,skip_modes=('psolo',))
S.drums(76,modes_vel={'intro':-6})
meta=dict(title='Lampblack Bebop',slug='lampblack',key='Ab major',form='intro-head AABA-flugel solo AABA-piano solo ABA-out BA-coda',style='medium-up bebop',
 mix=[["Flugelhorn","flg",0,56,96,62],["Tenor Sax","tenor",1,66,100,66],["Piano","piano",3,0,82,66],["Upright Bass","bass",2,32,64,64],["Drums","drums",9,0,72,64]])
S.save(V,meta,ARC)
