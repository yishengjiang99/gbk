# Revision of draft 3 "Cobalt Mesa": Horace Silver-style Latin/swing, C minor, 176 BPM. Latin A sections, swing bridge. Tenor + trombone, piano, bass, kit.
import sys,json
from extra4 import *
from extra2 import harm
from lint import lint
V=sys.argv[1];ARC=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
S=Song(176,240,3203)
ST,SW=240,300
A=chart('Cm9 | Abmaj7#11 | Fm9 | G7alt | Cm9 | Abmaj7#11 | Dm7b5 | G7alt')
A3=chart('Cm9 | Abmaj7#11 | Fm9 | G7alt | Ebmaj7 | Abmaj7#11 | Dm7b5 G7alt | Cm9')
B=chart('Ebm7 | Ab13 | Dbmaj7 | Dbmaj7 | Dm7b5 | G7alt | Cm9 | Dm7b5 G7alt')
M4=('>G3:1 Bb3:1 >C4:2 r:1 Eb4:1 >D4:2 r:1 C4:1 >Eb4:2 >D4:3 C4:1 '
    '>Ab3:1 C4:1 >Eb4:2 r:1 G4:1 >F4:2 >Eb4:3 B3:1 >Ab3:4 ')
MA=M4+'>G3:1 Bb3:1 >C4:2 r:1 Eb4:1 >G4:2 r:1 C4:1 >Eb4:1 G4:1 >Bb4:4 >Ab4:3 F4:1 >C4:4 >B3:2 r:6 '
MA3=M4+'>G3:1 Bb3:1 >D4:2 r:1 F4:1 >G4:2 r:1 C4:1 >Eb4:1 G4:1 >Bb4:4 >Ab4:2 F4:2 >Eb4:2 B3:2 >C4:6 r:2 '
MB=('r:1 Bb3:1 >Db4:1 Eb4:1 >Gb4:2 F4:2 >Eb4:3 C4:1 >F4:4 >C4:6 Db4:1 Eb4:1 >F4:6 r:2 '
    'r:1 D4:1 >F4:1 Ab4:1 >C5:2 Ab4:2 >B4:3 Ab4:1 >F4:2 Eb4:2 >D4:3 C4:1 >G3:4 >Ab3:2 C4:2 >B3:2 G3:2 ')
if V=='lint': lint('IR',chart('Cm9 | Abmaj7#11')*4,'r:8 r:8 r:8 r:8 r:4 >G3:1 Bb3:1 >C4:2 r:2 Eb4:1 D4:1 >C4:2 G3:2 r:4 >G3:1 Bb3:1 >C4:2 r:2 Eb4:1 F4:1 >G4:2 r:2 ')
if V=='lint': lint('A',A,MA);lint('A3',A3,MA3);lint('B',B,MB);sys.exit()
LAT=('intro','latin','lsolo','coda','final')
S.section('Intro',chart('Cm9 | Abmaj7#11')*4,'intro',0.4)
h=S.section('Head A1',A,'latin',0.55);S.section('Head A2',A,'latin',0.55);S.section('Head B',B,'swing',0.65);S.section('Head A3',A3,'latin',0.6)
ts=S.section('Tenor solo A',A+A,'lsolo',0.75);S.section('Tenor solo B',B,'ssolo',0.8);S.section('Tenor solo A3',A3,'lsolo',0.8)
bs=S.section('Trombone solo A',A+A,'lsolo',0.75);S.section('Trombone solo B',B,'ssolo',0.8);S.section('Trombone solo A3',A3,'lsolo',0.8)
o=S.section('Head out A',A,'latin',0.65);S.section('Head out B',B,'swing',0.7);S.section('Head out A3',A3,'latin',0.65)
cd=S.section('Coda',chart('Abmaj7#11 | G7alt | Cm9 | Cm9'),'coda',0.4);S.bars[-1]=(S.bars[-1][0],'Coda','final')
def horns(b0,M,v,sw):
  S.SW=sw;S.mel('tenor',b0,melody(M),v,late=6,legato=0.86);harm(S,'tbn',b0,melody(M),v-8,below=True,legato=0.86,late=8)
for off,M,sw in ((0,MA,ST),(8,MA,ST),(16,MB,SW),(24,MA3,ST)): horns(h+off,M,104,sw)
for off,M,sw in ((0,MA,ST),(8,MB,SW),(16,MA3,ST)): horns(o+off,M,106,sw)
for k,b0,lo,hi,v,st,late in (('tenor',ts,53,74,100,63,6),('tbn',bs,45,66,94,52,10)):
  S.SW=ST;S.solo(k,b0+2,14,lo,hi,v,st,arc=(0.5,0.7),late=late,trip=(0.02,0.04))
  S.SW=SW;S.solo(k,b0+16,8,lo,hi,v,st+4,arc=(0.7,0.85),late=late)
  S.SW=ST;S.solo(k,b0+24,7,lo,hi,v,st,arc=(0.8,0.9),late=late,trip=(0.02,0.04))
  S.mel(k,b0+31,melody('>C4:6 r:2' if k=='tenor' else '>G3:6 r:2'),v)
S.SW=ST
IR='r:8 r:8 r:8 r:8 r:4 >G3:1 Bb3:1 >C4:2 r:2 Eb4:1 D4:1 >C4:2 G3:2 r:4 >G3:1 Bb3:1 >C4:2 r:2 Eb4:1 F4:1 >G4:2 r:2 '
S.mel('tenor',0,melody(IR),98,late=6,legato=0.8);harm(S,'tbn',0,melody(IR),90,below=True,legato=0.8,late=8)
S.mel('tenor',ts,melody('>G3:1 Bb3:1 >C4:2 r:1 Eb4:1 >G4:2 r:1 C4:1 >Eb4:2 >D4:4'),100,late=6)
S.mel('tbn',bs,melody('>G3:1 Bb3:1 >C4:2 r:1 Eb4:1 >D4:2 r:1 C4:1 >Eb4:2 >D4:3 C4:1'),98,late=10)
guide(S,'tbn',ts+24,7,64,lo=48,hi=58);guide(S,'tenor',bs+24,7,70,lo=55,hi=65)
S.SW=ST
S.mel('tenor',cd,melody('>C4:1 Eb4:1 >G4:2 >Bb4:4 >B3:8 >C4:16'),98);S.mel('tbn',cd,melody('>G3:1 C4:1 >Eb4:2 >G4:4 >Ab3:8 >G3:16'),90)
# intro: piano + bass riff
tumbao(S,'bass',90,skip_modes=('swing','ssolo'))
montuno(S,'piano',60,lo=55,hi=67,skip_modes=('swing','ssolo'))
sambakit(S,74,ride_modes=LAT,tacet_modes=('swing','ssolo'),modes_vel={'intro':-8,'coda':-6})
S.SW=SW
nb=len(S.tr['bass']);S.bass(lo=28,hi=50,vel=88)
S.tr['bass']=S.tr['bass'][:nb]+[n for n in S.tr['bass'][nb:] if S.bars[n['tick']//BAR][2] in('swing','ssolo')]
S.comp('piano',62,skip_modes=LAT,lo=48,hi=59)
lhroots(S,'piano',48,skip_modes=('intro',))
nd=len(S.tr['drums']);S.drums(74,tacet_modes=LAT)
meta=dict(title='Cobalt Mesa',slug='cobalt_mesa',key='C minor',form='intro-head AABA (Latin A, swing B)-tenor solo-trombone solo-head out-coda',style='Horace Silver-style Latin/swing hard bop',
 mix=[["Tenor Sax","tenor",0,66,124,61],["Trombone","tbn",1,57,66,68],["Piano","piano",3,0,84,70],["Upright Bass","bass",2,32,62,64],["Drums","drums",9,0,70,64]])
S.save(V,meta,ARC)
