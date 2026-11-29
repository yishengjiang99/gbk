# Draft 2 "Ironweed Sunday": Mingus-style 12/8 gospel minor blues, F minor, 72 BPM (dotted quarter). Trombone + baritone sax, piano, bass, kit.
import sys,json
from extra4 import *
V=sys.argv[1]; ARC=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
S=Song(72,320,2911)
BL=chart('Fm7 | Bb13 | Fm7 | F7alt | Bbm7 | Eb13 | Fm7 Ab7 | Db7#11 | Gm7b5 | C7alt | Fm7 Db7 | Gm7b5 C7alt')
# melody in triplet eighths, 12 per bar
MH=('>F3:3 Ab3:2 C4:1 >Eb4:5 C4:1 >D4:6 C4:2 Bb3:1 >Ab3:3 >C4:3 Eb4:2 F4:1 >Ab4:6 >Gb4:3 F4:2 Eb4:1 >A3:4 r:2 '
    '>Bb3:3 Db4:2 F4:1 >Ab4:5 F4:1 >G4:6 F4:2 Eb4:1 >Db4:3 >C4:3 Ab3:2 F3:1 >Eb4:3 C4:2 Gb3:1 >F3:6 G3:3 Ab3:3 '
    '>Bb3:3 Db4:2 F4:1 >G4:4 F4:2 >E4:3 Db4:2 Bb3:1 >Ab3:3 E3:3 >F3:3 Ab3:2 C4:1 >B3:3 Ab3:3 >Bb3:3 G3:2 F3:1 >E3:6 ')
# answer riff for the second head (call: trombone, response: bari + piano)
MH2=('>F3:3 Ab3:2 C4:1 >Eb4:5 C4:1 >D4:6 C4:2 Bb3:1 >Ab3:3 >C4:3 Eb4:2 F4:1 >Ab4:6 >Gb4:3 F4:2 Eb4:1 >A3:4 r:2 '
     '>Bb3:3 Db4:2 F4:1 >Ab4:5 F4:1 >G4:6 F4:2 Eb4:1 >Db4:3 >C4:3 Ab3:2 F3:1 >Eb4:3 C4:2 Gb3:1 >F3:6 G3:3 Ab3:3 '
     '>Bb3:3 Db4:2 F4:1 >G4:4 F4:2 >E4:3 Db4:2 Bb3:1 >Ab3:3 E3:3 >Ab3:3 C4:2 Eb4:1 >B3:3 Ab3:3 >Bb3:3 Db4:2 E4:1 >C4:6 ')
if V=='lint': lint12('H',BL,MH);lint12('H2',BL,MH2);sys.exit()
S.section('Intro',chart('Fm7 | Bbm7 | Fm7 | Gm7b5 C7alt'),'intro',0.35)
h=S.section('Head',BL,'head',0.5);h2=S.section('Head 2',BL,'head2',0.6)
ts=S.section('Trombone solo',BL,'solo',0.75);bs=S.section('Baritone solo',BL,'solo2',0.8)
o=S.section('Head out',BL,'out',0.7)
cd=S.section('Coda',chart('Bbm7 | Bbm7 | Fm7'),'coda',0.4);S.bars[-1]=(S.bars[-1][0],'Coda','final')
mel12(S,'tbn',h,melody(MH),92);mel12(S,'bari',h,melody(MH),84)
mel12(S,'tbn',h2,melody(MH2),96);harm12(S,'bari',h2,melody(MH2),88,lo=41)
S.solo('tbn',ts,12,46,67,92,53,arc=(0.45,0.95),late=10,trip=(0.15,0.25))
S.solo('bari',bs,12,38,62,90,45,arc=(0.45,0.95),late=10,trip=(0.15,0.25))
# backgrounds: long low tones behind the solos
guide(S,'bari',ts,12,62,lo=41,hi=53);guide(S,'tbn',bs,12,60,lo=48,hi=60)
mel12(S,'tbn',o,melody(MH2),98);harm12(S,'bari',o,melody(MH2),90,lo=41)
mel12(S,'tbn',cd,melody('>Db4:12 >C4:12 >C4:12'),88);mel12(S,'bari',cd,melody('>F3:12 >Eb3:12 >Ab3:12'),82)
mel12(S,'piano',0,melody('r:6 >C5:3 Ab4:2 F4:1 >Db5:6 C5:3 Bb4:3 >Ab4:6 r:6 >G4:6 E4:6'),64)
gospelbass(S,'bass',92)
gospelcomp(S,'piano',50,modes_vel={'intro':2,'solo':-6,'solo2':-6,'out':4,'coda':0},sparse_modes=('solo','solo2'))
gospelkit(S,78,modes_vel={'intro':-14,'head':-6,'out':4,'coda':-8},light_modes=('intro','head'))
meta=dict(title='Ironweed Sunday',slug='ironweed_sunday',key='F minor',form='intro-12/8 minor blues head x2 (call, then harmonised)-trombone solo-baritone solo-head out-plagal coda',style='12/8 gospel minor blues',
 mix=[["Trombone","tbn",0,57,100,58],["Baritone Sax","bari",1,67,100,70],["Piano","piano",3,0,76,62],["Upright Bass","bass",2,32,58,64],["Drums","drums",9,0,92,64]])
S.save(V,meta,ARC)
