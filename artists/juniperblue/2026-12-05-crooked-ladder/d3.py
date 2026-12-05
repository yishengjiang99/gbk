# Draft 3 "Pallbearer Strut": New Orleans dirge-to-strut, Eb minor -> Eb major, 100 BPM. Tenor lead, clarinet, trombone, tuba, piano, street drums.
import sys,json
from extra4 import *
from extra2 import harm
from extra import secondline,tuba
from lint import lint
V=sys.argv[1];ARC=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
S=Song(100,240,3205)
D=chart('Ebm6 | Abm6 | Ebm6 | Bb7 | Ebm6 | Gb6 | B7 | Bb7 | Ebm6 | Abm6 | Ebm6 Db7 | Gb6 | Cm7b5 | Bb7 Bb7alt | Ebm6 Abm6 | Ebm6')
MD=('>Bb3:6 Gb3:2 >Ab3:4 Cb4:4 >Bb3:4 Eb4:4 >Ab3:4 >D4:4 >Eb4:4 Gb4:4 >Db4:4 Eb4:4 >Eb4:4 A3:4 >Ab3:4 >D4:4 '
    '>Eb4:6 Gb4:2 >F4:4 Eb4:4 >Gb4:4 F4:4 >Eb4:4 Db4:4 >C4:4 Eb4:4 >D4:4 Db4:4 >Bb3:4 Cb4:4 >Gb3:8 ')
T=chart('Eb6 | Eb6 | Bb7 | Bb7 | Bb7 | Bb7 | Eb6 | Eb6 | Eb7 | Ab6 | Adim7 | Eb6 C7 | F7 | Bb7 | Eb6 | Bb7')
TF=chart('Eb6 | Eb6 | Bb7 | Bb7 | Bb7 | Bb7 | Eb6 | Eb6 | Eb7 | Ab6 | Adim7 | Eb6 C7 | F7 | Bb7 | Eb6 | Eb6')
T15=('r:1 >Bb3:1 Eb4:1 >G4:3 F4:1 Eb4:1 >C4:2 Eb4:1 >C4:2 Bb3:3 r:1 >Ab3:1 Bb3:1 >D4:3 C4:1 Bb3:1 >F4:4 r:2 >Ab4:1 G4:1 '
     '>F4:2 D4:1 >F4:2 Ab3:3 r:1 >C4:1 D4:1 >F4:1 r:1 >Ab4:3 >G4:4 >Eb4:2 >C4:2 >Bb3:4 r:1 Bb3:1 C4:1 D4:1 '
     '>Db4:3 Eb4:1 >G4:2 Bb4:2 >C5:4 >Ab4:2 F4:2 >Gb4:2 Eb4:1 >C4:2 A3:3 >Bb3:2 G3:2 >Bb3:2 E4:2 '
     '>Eb4:3 C4:1 >A3:2 F3:2 r:1 >Ab3:1 Bb3:1 >D4:1 r:1 F4:1 >Ab4:2 ')
MT=T15+'>G4:6 r:2 r:2 >F4:1 D4:1 >Bb3:1 Ab3:1 >F3:2 '
MTF=T15+'>G4:4 >Bb4:4 >Eb4:6 r:2 '
if V=='lint': lint('D',D,MD);lint('T',T,MT);lint('TF',TF,MTF);sys.exit()
d=S.section('Dirge',D,'dirge',0.3)
br=S.section('Roll',chart('Bb7 | Bb7'),'roll',0.5)
h=S.section('Strut head',T+T,'strut',0.6)
bs=S.section('Trombone solo',T,'solo',0.7)
cs=S.section('Clarinet solo',T,'solo',0.75)
o=S.section('Out chorus',T+TF,'shout',0.85)
cd=S.section('Coda',chart('Ab6 | Adim7 | Eb6 | Eb6'),'coda',0.5);S.bars[-1]=(S.bars[-1][0],'Coda','final')
# dirge: straight, hymn in half notes
S.mel('tenor',d,melody(MD),92,late=8,legato=0.96);harm(S,'tbn',d,melody(MD),84,below=True,legato=0.96,late=10);harm(S,'clar',d,melody(MD),74,below=False,legato=0.96,late=12)
for b in range(d,d+16):
  c=S.bars[b][0]
  for i,(r,q) in enumerate(c if len(c)==2 else [c[0],c[0]]):
    S.add('tuba',b*BAR+i*2*Q,2*Q*0.92,S.near(36,[r],31,43),86,4)
    v=S.voicing((r,q),52,48,57)
    for j,p in enumerate(v): S.add('piano',b*BAR+i*2*Q+j*10,2*Q*0.9,p,54,3)
  S.add('drums',b*BAR,300,36,64,3)
  for j in range(0,4): S.add('drums',b*BAR+2*Q+j*60,55,38,34+j*4,2)
  S.add('drums',b*BAR+2*Q+240,200,38,58,2)
# roll into the strut
for j in range(32): S.add('drums',br*BAR+j*120,70,38,40+j,1)
S.add('tuba',br*BAR,Q,34,88);S.add('tuba',br*BAR+2*Q,Q,38,86);S.add('tuba',(br+1)*BAR,Q,41,88);S.add('tuba',(br+1)*BAR+2*Q,Q,43,86);S.add('tuba',(br+1)*BAR+3*Q,Q,44,90)
S.SW=290
for off,M in ((0,MT),(16,MT)):
  S.mel('tenor',h+off,melody(M),100,late=6,legato=0.86);harm(S,'tbn',h+off,melody(M),90,below=True,legato=0.8,late=12)
S.solo('clar',h+16,16,57,72,70,64,arc=(0.3,0.5),late=4)   # obbligato on 2nd head
S.solo('tbn',bs,15,45,65,96,52,arc=(0.5,0.85),late=12,trip=(0.02,0.04))
S.mel('tbn',bs+15,melody('>Bb2:6 r:2'),96)
S.solo('clar',cs,15,57,74,84,64,arc=(0.55,0.9),late=4)
S.mel('clar',cs+15,melody('>F4:4 >D4:4'),86)
guide(S,'tenor',cs,15,66,lo=55,hi=63)
for off,M in ((0,MT),(16,MTF)):
  S.mel('tenor',o+off,melody(M),104,late=6,legato=0.86);harm(S,'tbn',o+off,melody(M),94,below=True,legato=0.8,late=12)
S.solo('clar',o,31,58,74,74,65,arc=(0.6,0.8),late=4)
S.mel('tenor',cd,melody('>C5:4 Ab4:4 >A4:4 C5:4 >Bb4:4 G4:4 >Eb4:8'),100);S.mel('tbn',cd,melody('>Ab3:4 Eb3:4 >Gb3:4 Eb3:4 >G3:4 Bb3:4 >G2:8'),92)
S.mel('clar',cd,melody('>Eb4:4 C4:4 >C4:4 Eb4:4 >Eb4:4 Bb3:4 >G3:8'),76)
STR=('strut','solo','shout','coda','final')
tuba(S,'tuba',88,skip_modes=('dirge','roll'))
S.comp('piano',62,skip_modes=('dirge','roll'),lo=48,hi=58)
lhroots(S,'piano',46,skip_modes=('dirge','roll'))
secondline(S,82,tacet_modes=('dirge','roll'),modes_vel={'solo':-6,'coda':-4})
meta=dict(title='Pallbearer Strut',slug='pallbearer_strut',key='Eb major',form='dirge-roll-strut head x2-trombone solo-clarinet solo-out chorus x2-coda',style='New Orleans dirge-to-strut',
 mix=[["Tenor Sax","tenor",0,66,122,60],["Clarinet","clar",4,71,74,52],["Trombone","tbn",1,57,68,74],["Piano","piano",3,0,80,64],["Tuba","tuba",2,58,74,64],["Drums","drums",9,0,74,64]])
S.save(V,meta,ARC)
