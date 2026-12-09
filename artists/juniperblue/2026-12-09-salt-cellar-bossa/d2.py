# Draft 2 "Front Porch Shuffle": soul-jazz gospel shuffle (12/8), Eb major, dotted quarter = 76. Trombone lead, tenor sax in sixths/thirds below,
# piano triplet churn with LH octaves, gospel bass, shuffle kit.
import sys,json
from extra4 import *
V=sys.argv[1];ARC=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
S=Song(76,320,1210)
A1=chart('Eb6 | Eb6 | Ab7 | Eb6 | Eb6 | Fm7 Bb7 | Eb6 C7 | Fm7 Bb7')
A3=chart('Eb6 | Eb6 | Ab7 | Eb6 | Eb6 | Fm7 Bb7 | Eb6 | Eb6')
B=chart('Abmaj7 | Abmaj7 | Db7 | Db7 | Gm7 | C7 | Fm7 | Bb7')
#           Eb6                Eb6                  Ab7                  Eb6
HA=('r:3 >Bb3:2 C4:1 >Eb4:6 | >G4:3 >F4:3 Eb4:3 C4:3 | >Eb4:6 C4:3 Bb3:3 | >Bb3:3 G3:3 Bb3:3 Eb4:3 '
#           Eb6                Fm7 Bb7              Eb6 C7               Fm7 Bb7
   '| >G3:2 Bb3:1 >Eb4:3 G4:3 F4:3 | >Ab4:3 F4:3 Eb4:3 C4:3 | >Eb4:3 C4:3 Bb3:6 ')
MA1=HA+'| >Bb3:3 D4:3 >F4:3 >Ab4:3 '
MA2=HA+'| >G4:3 F4:3 D4:3 F4:3 '
MA3=HA+'| >Eb4:12 '
#           Abmaj7             Abmaj7               Db7                  Db7
MB=('>C5:6 >Bb4:3 Ab4:3 | >G4:3 Eb4:3 F4:6 | >Ab4:6 >B4:3 Ab4:3 | >F4:3 Ab4:3 B4:3 Db5:3 '
#           Gm7                C7                   Fm7                  Bb7
   '| >Bb4:6 A4:3 G4:3 | >F4:3 E4:3 D4:3 Bb3:3 | >C4:3 Eb4:3 Ab4:6 | >G4:3 F4:3 D4:3 Ab3:3 ')
S.section('Intro',chart('Ab7 | Bb7 | Eb6 | Eb6'),'intro',0.35)
h=S.section('Head A1',A1,'head',0.5);S.section('Head A2',A1,'head',0.55);S.section('Head B',B,'head',0.6);S.section('Head A3',A1,'head',0.55)
ts=S.section('Trombone solo A',A1,'tsolo',0.7);S.section('Trombone solo B',B,'tsolo',0.75)
os_=S.section('Organ solo A',A1,'osolo',0.72);S.section('Organ solo B',B,'osolo',0.78)
o=S.section('Out B',B,'head',0.7);S.section('Out A3',A3,'head',0.6)
cd=S.section('Coda',chart('Ab7 | Bb7 | Eb6 | Eb6'),'coda',0.45);S.bars[-1]=(S.bars[-1][0],'Coda','final')
for off,M in ((0,MA1),(8,MA2),(16,MB),(24,MA2)):
  mel12(S,'tbn',h+off,melody(M),100,late=0,legato=0.9)
  if off>=8: harm12(S,'tenor',h+off,melody(M),84,lo=50)
for off,M in ((0,MB),(8,MA3)):
  mel12(S,'tbn',o+off,melody(M),104,late=0,legato=0.9); harm12(S,'tenor',o+off,melody(M),86,lo=50)
# intro: piano and organ call, trombone answers with the hook pickup
mel12(S,'tbn',0,melody('r:12 | r:12 | r:3 >Bb2:2 C3:1 | >Eb3:9 r:3'),96,late=0)
mel12(S,'tbn',ts,melody(HA),104,late=0)
S.solo('tbn',ts+2,14,46,70,104,60,arc=(0.45,0.9),motif_p=0.45)
mel12(S,'organ',os_,melody('>C5:3 Bb4:3 G4:3 | >Eb4:6 G4:3 '),86,late=0)
S.solo('organ',os_+2,14,55,77,86,66,arc=(0.5,0.9),motif_p=0.45)
guide(S,'tenor',ts+8,8,74,lo=50,hi=62)
mel12(S,'tbn',cd,melody('>F3:3 Eb3:3 C3:3 | >D3:3 F3:3 Ab3:3 | >G3:12 | >Eb3:12'),98,late=0,legato=0.97)
mel12(S,'tenor',cd,melody('>C3:3 Bb2:3 Ab2:3 | >Bb2:3 D3:3 F3:3 | >Eb3:12 | >Bb2:12'),86,late=0,legato=0.97)
gospelbass(S,'bass',90,lo=28,hi=45)
gospelcomp(S,'piano',60,lo=48,hi=57,modes_vel={'osolo':-6,'intro':-4})
gospelkit(S,76,light_modes=('intro','coda'))
meta=dict(title='Front Porch Shuffle',slug='front_porch',key='Eb major',form='intro-head AABA-trombone solo AB-organ solo AB-out BA-coda',style='soul-jazz gospel shuffle 12/8',
 mix=[["Trombone","tbn",0,57,68,62],["Tenor Sax","tenor",1,66,100,66],["Piano","piano",3,0,80,66],["Organ","organ",4,16,70,66],["Upright Bass","bass",2,32,64,64],["Drums","drums",9,0,72,64]])
S.save(V,meta,ARC)
