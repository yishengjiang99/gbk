# Revision of draft 3 "Gravel Sermon": Mingus-style bass-led swing, Bb minor, 152 BPM. Tenor + baritone, piano, bass ostinato and bass solo, kit.
import sys,json
from extra4 import *
from lint import lint
V=sys.argv[1]; ARC=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
S=Song(152,300,3301)
A=chart('Bbm7 | Bbm7 | Gb7#11 | F7alt | Bbm7 | Bbm7 | Ebm9 Ab13 | Gb7#11 F7alt')
A3=chart('Bbm7 | Bbm7 | Gb7#11 | F7alt | Bbm7 | Bbm7 | Ebm9 F7alt | Bbm7')
B=chart('Ebm9 | Ab13 | Dbmaj7 | Gbmaj7#11 | Cm7b5 | F7alt | Bbm7 | Gb7#11 F7alt')
M6=('r:2 >F4:1 Ab4:1 >Bb4:2 Db5:1 C5:1 >Bb4:3 Ab4:1 >F4:4 r:1 Db4:1 E4:1 >Gb4:1 >Ab4:2 C5:2 >Db5:3 B4:1 >A4:4 '
    'r:2 >F4:1 Ab4:1 >Bb4:2 Db5:1 Eb5:1 >F5:3 Db5:1 >C5:4 ')
MA=M6+'>Bb4:2 Gb4:2 >F4:2 C4:2 >Bb3:2 Db4:2 >Eb4:2 A3:2 '
MA3=M6+'>Bb4:2 Gb4:2 >A4:2 Eb4:2 >Bb3:6 r:2 '
MB=('>Gb4:6 F4:1 Eb4:1 >C4:4 r:1 Eb4:1 F4:1 Gb4:1 >F4:6 Ab4:2 >Bb4:4 C5:2 Bb4:2 '
    '>Bb4:3 Gb4:1 >Eb4:4 >Eb4:2 Gb4:2 >A3:4 >Bb3:2 Db4:1 F4:1 >Ab4:4 >Gb4:2 E4:2 >Eb4:2 Db4:2 ')
RIFF='>Bb1:2 r:1 F2:1 >Ab2:2 Bb2:1 Db3:1 >C3:3 Bb2:1 Ab2:1 F2:1 >Gb2:1 F2:1 '
if V=='lint': lint('A',A,MA);lint('A3',A3,MA3);lint('B',B,MB);sys.exit()
S.section('Intro',chart('Bbm7')*4,'intro',0.35)
h=S.section('Head A1',A,'head',0.55);S.section('Head A2',A,'head',0.55);S.section('Head B',B,'headB',0.6);S.section('Head A3',A3,'head',0.6)
ts=S.section('Tenor solo',A+A+B+A3,'solo',0.8)
bs=S.section('Bass solo',A+A3,'bsolo',0.6)
o=S.section('Head out B',B,'headB',0.65);S.section('Head out A3',A3,'head',0.65)
cd=S.section('Coda',chart('Bbm7 | Bbm7 | Bbm7 | Bbm7 | Bbm7'),'coda',0.45);S.bars[-1]=(S.bars[-1][0],'Coda','final')
def horns(b0,M,v):
  S.mel('tenor',b0,melody(M),v,late=6,legato=0.88)
  harm(S,'bari',b0,melody(M),v-6,below=True,legato=0.88,late=8)
for off,M in ((0,MA),(8,MA),(16,MB),(24,MA3)): horns(h+off,M,104)
S.mel('tenor',ts,melody('r:2 >F4:1 Ab4:1 >Bb4:2 Db5:1 C5:1 >Bb4:3 Ab4:1 >F4:4'),100,late=6)
S.solo('tenor',ts+2,14,53,74,100,65,arc=(0.5,0.8),late=6)
# bridge of the solo: written call-and-response with the riff, then free to the end
S.mel('tenor',ts+16,melody('>Gb4:2 Bb4:1 Db5:1 >F5:3 Eb5:1 >C5:4 r:1 Eb4:1 F4:1 Gb4:1 >Ab4:2 C5:1 Eb5:1 >F5:3 Db5:1 >C5:2 Ab4:2 r:4'),104,late=6)
S.solo('tenor',ts+20,11,53,75,102,68,arc=(0.75,0.95),late=6)
S.mel('tenor',ts+31,melody('>Db4:2 F4:1 >Bb4:5'),100,late=6)
guide(S,'bari',ts+16,8,72,lo=46,hi=56)
for off,M in ((0,MB),(8,MA3)): horns(o+off,M,106)
cdm='r:2 >F4:1 Ab4:1 >Bb4:2 Db5:1 C5:1 >Bb4:3 Ab4:1 >F4:4 r:2 >F4:1 Ab4:1 >Bb4:2 Db5:1 Eb5:1 >F5:3 Db5:1 >C5:2 Ab4:2 >Bb4:8'
S.mel('tenor',cd,melody(cdm),98,late=6); harm(S,'bari',cd,melody(cdm),90,below=True,late=8)
# bass: walking, written riff on Bbm7 bar pairs (intro, head A, coda), solo in the bass chorus
S.bass(lo=28,hi=50,vel=92)
riffbars=[0,2]+[x+k for x in (h,h+8,h+24,o+8) for k in (0,4)]+[cd,cd+2]
drop=set(); [drop.update((b,b+1)) for b in riffbars]
S.tr['bass']=[n for n in S.tr['bass'] if n['tick']//BAR not in drop and not (bs<=n['tick']//BAR<bs+16)]
for b in riffbars: S.mel('bass',b,melody(RIFF),100,late=0,legato=0.9)
S.mel('bass',bs,melody('>Bb2:2 r:1 F2:1 >Ab2:2 Bb2:1 Db3:1 >C3:3 Bb2:1 Ab2:1 F2:1 >Gb2:1 F2:1'),104,late=0)
S.solo('bass',bs+2,13,34,55,100,46,arc=(0.5,0.9),late=0,trip=(0.03,0.05))
# horn backgrounds behind the bass solo's 2nd A
guide(S,'tenor',bs+8,7,70,lo=58,hi=67);guide(S,'bari',bs+8,7,66,lo=50,hi=58)
S.mel('bass',bs+15,melody('>Bb1:6 r:2'),104,late=0)
S.comp('piano',58,modes_vel={'bsolo':-12,'intro':-30},shell_modes=('bsolo',),lo=48,hi=58)
lhroots(S,'piano',46,skip_modes=('intro','bsolo'))
S.drums(74,modes_vel={'intro':-14,'bsolo':-12,'coda':-4},brush_modes=('bsolo',))
meta=dict(title='Gravel Sermon',slug='gravel_sermon',key='Bb minor',form='bass intro-head AABA-tenor solo AABA-bass solo AA-head out B A-riff coda',style='Mingus-style bass-led minor swing',
 mix=[["Tenor Sax","tenor",0,66,124,61],["Baritone Sax","bari",1,67,70,68],["Piano","piano",3,0,78,72],["Upright Bass","bass",2,32,62,64],["Drums","drums",9,0,72,64]])
S.save(V,meta,ARC)
