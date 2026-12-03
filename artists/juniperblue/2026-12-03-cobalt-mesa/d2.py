# Draft 2 "Velvet Ash": slow bossa, Db major, 116 BPM straight. Trombone lead, tenor counterline, piano, bass, brush bossa kit.
import sys,json
from extra4 import *
from extra2 import harm
from lint import lint
V=sys.argv[1];ARC=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
S=Song(116,240,2203)
A=chart('Dbmaj7 | Dbmaj7 | Ebm9 | Ab13 | Fm7 | Bb7alt | Ebm9 | Ab13 | Dbmaj7 | Gb7#11 | Fm7 | Bb7alt | Ebm9 | Ab13 | Dbmaj7 | Ab13')
B=chart('Gbmaj7 | Gbmaj7 | Gbm7 | Cb7#11 | Fm7 | Bb7alt | Ebm9 | Ab13 | Dbmaj7 | Bbm7 | Ebm9 | Ab13 | Fm7 Bb7alt | Ebm9 | Ab13 | Dbmaj7')
MA=('>F3:3 Ab3:1 >C4:4 r:2 Ab3:1 Bb3:1 >C4:2 Ab3:2 >Gb3:3 Bb3:1 >Db4:4 >C4:2 Bb3:2 >F3:4 '
    '>Ab3:3 C4:1 >Eb4:4 >D4:2 >Db4:2 B3:2 >Ab3:2 >Gb3:2 F3:2 >Db4:4 >C4:6 r:2 '
    '>F3:3 Ab3:1 >C4:4 >Bb3:2 C4:2 >E4:4 >Eb4:3 C4:1 >Ab3:4 >Gb3:2 Ab3:2 >B3:4 '
    '>Bb3:3 Db4:1 >F4:4 >Eb4:2 C4:2 >Gb3:4 >F3:8 r:4 Ab3:1 Bb3:1 >C4:2 ')
MB=('>Db4:3 Bb3:1 >F4:4 >Db4:2 Bb3:2 >Gb3:4 >A3:3 Db4:1 >E4:4 >Eb4:2 Db4:2 >A3:4 '
    '>Ab3:3 C4:1 >Eb4:4 >Db4:2 B3:2 >D4:4 >Db4:3 Bb3:1 >Gb3:4 >F3:4 Gb3:2 Ab3:2 '
    '>C4:6 r:2 >Db4:3 F4:1 >Ab4:4 >Gb4:3 F4:1 >Db4:4 >C4:2 Bb3:2 >Gb3:2 F3:2 '
    '>Ab3:2 C4:2 >D4:2 B3:2 >Bb3:3 Gb3:1 >F3:4 >Gb3:4 >C4:4 >Db4:8 ')
if V=='lint': lint('A',A,MA);lint('B',B,MB);sys.exit()
S.section('Intro',chart('Dbmaj7 | Gb7#11 | Dbmaj7 | Gb7#11'),'intro',0.3)
h=S.section('Head A',A,'head',0.5);S.section('Head B',B,'head',0.55)
ts=S.section('Tenor solo',A,'solo',0.65);bs=S.section('Trombone solo',B,'solo',0.7)
o=S.section('Head out A',A,'head',0.6);S.section('Head out B',B,'head',0.55)
cd=S.section('Coda',chart('Gb7#11 | Gb7#11 | Dbmaj7 | Dbmaj7'),'coda',0.3);S.bars[-1]=(S.bars[-1][0],'Coda','final')
for b0,M,v in ((h,MA,98),(h+16,MB,100),(o,MA,100),(o+16,MB,100)): S.mel('tbn',b0,melody(M),v,late=8,legato=0.95)
# tenor answers in the head-out and harmonises the B sections
harm(S,'tenor',h+16,melody(MB),84,below=False,late=10)
harm(S,'tenor',o,melody(MA),84,below=False,late=10);harm(S,'tenor',o+16,melody(MB),86,below=False,late=10)
S.SW=240
S.solo('tenor',ts,15,52,70,98,60,arc=(0.4,0.75),trip=(0.02,0.04))
S.mel('tenor',ts+15,melody('>Ab3:2 C4:2 >Eb4:4'),96)
S.solo('tbn',bs,15,44,63,92,51,arc=(0.45,0.8),late=10,trip=(0.02,0.04))
S.mel('tbn',bs+15,melody('>F3:8'),94)
S.mel('tenor',cd,melody('>Bb3:8 >C4:8 >F4:16'),88);S.mel('tbn',cd,melody('>E3:8 >Ab3:8 >C4:16'),90)
bossabass(S,'bass',94)
bossacomp(S,'piano',58,lo=48,hi=58,modes_vel={'intro':-2})
lhroots(S,'piano',48)
bossakit(S,72,modes_vel={'intro':-6,'coda':-6})
meta=dict(title='Velvet Ash',slug='velvet_ash',key='Db major',form='intro-head AB (16+16)-tenor solo A-trombone solo B-head out AB-coda',style='slow bossa nova jazz',
 mix=[["Trombone","tbn",0,57,72,61],["Tenor Sax","tenor",1,66,116,70],["Piano","piano",3,0,78,68],["Upright Bass","bass",2,32,68,64],["Drums","drums",9,0,70,64]])
S.save(V,meta,ARC)
