# Revision of draft 3 "Cinder Strut": Horace Silver-style funky minor groove, G minor, 116 BPM straight. Tenor + trombone, piano, electric-ish upright bass riff, kit.
import sys,json
from extra4 import *
from lint import lint
from extra import funkbass,rhodes
V=sys.argv[1]; ARC=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
S=Song(116,240,3129)
A=chart('Gm7 | Ab7#11 | Gm7 | Ab7#11 | Cm7 | F7 | Bbmaj7 Eb7#11 | Am7b5 D7alt')
A3=chart('Gm7 | Ab7#11 | Gm7 | Ab7#11 | Cm7 | F7 | Cm7 D7alt | Gm7')
B=chart('Cm9 | F13 | Bbmaj7 | Ebmaj7#11 | Am7b5 | D7alt | Gm7 | Ebmaj7 D7alt')
M4=('r:1 >G3:1 Bb3:1 C4:1 >D4:2 F4:1 >G4:1 r:1 >Ab4:2 Gb4:1 >Eb4:2 C4:2 '
    'r:1 >G3:1 Bb3:1 C4:1 >D4:2 F4:1 >A4:1 >Bb4:2 Ab4:1 Gb4:1 >D4:4 ')
MA=M4+'>Eb4:2 G4:1 Bb4:1 >D5:3 C5:1 >A4:3 F4:1 >Eb4:2 C4:2 >D4:3 F4:1 >G4:3 A4:1 >C4:2 Eb4:1 G4:1 >F#4:2 Eb4:1 C4:1 '
MA3=M4+'>Eb4:2 G4:1 Bb4:1 >D5:3 C5:1 >A4:3 F4:1 >Eb4:2 C4:2 >Eb4:3 G4:1 >F#4:2 Eb4:1 C4:1 >D4:2 Bb3:1 >G3:5 '
MB=('>G4:6 F4:1 Eb4:1 >D4:4 r:1 C4:1 D4:1 Eb4:1 >F4:6 D4:1 Bb3:1 >A3:4 r:1 Bb3:1 D4:1 F4:1 '
    '>G4:6 Eb4:1 C4:1 >F#4:4 r:1 C4:1 Eb4:1 F4:1 >D4:3 Bb3:1 G3:2 A3:1 Bb3:1 >G3:3 Bb3:1 >C4:2 F#3:2 ')
RIFF=('G2:3 r:1 Bb2:2 C3:2 D3:3 F3:1 G3:2 F3:1 G2:1 '
      'Ab2:3 r:1 C3:2 D3:2 Eb3:3 Gb3:1 Ab3:2 Gb3:1 A2:1 ')
if V=='lint': lint('A',A,MA);lint('A3',A3,MA3);lint('B',B,MB);sys.exit()
S.section('Intro',chart('Gm7 | Ab7#11')*2,'intro',0.4)
h=S.section('Head A1',A,'head',0.55);S.section('Head A2',A,'head',0.55);S.section('Head B',B,'headB',0.6);S.section('Head A3',A3,'head',0.6)
ts=S.section('Tenor solo',A+A+B+A3,'solo',0.8)
bs=S.section('Trombone solo',A+A3,'solo2',0.75)
o=S.section('Head out B',B,'headB',0.65);S.section('Head out A3',A3,'head',0.65)
cd=S.section('Coda',chart('Gm7 | Ab7#11 | Gm7 | Ab7#11 | Gm7'),'coda',0.45);S.bars[-1]=(S.bars[-1][0],'Coda','final')
def horns(b0,M,v,harmB=False):
  S.mel('tenor',b0,melody(M),v,late=6,legato=0.85)
  harm(S,'tbn',b0,melody(M),v-8,below=True,legato=0.85,late=8)
for off,M,hb in ((0,MA,0),(8,MA,0),(16,MB,1),(24,MA3,0)): horns(h+off,M,100,hb)
S.mel('tenor',ts,melody('r:1 >D4:1 F4:1 G4:1 >Bb4:2 G4:1 >D5:1 r:1 >Eb5:2 C5:1 >Bb4:2 Gb4:2 r:1 >D4:1 F4:1 G4:1 >Bb4:2 C5:1 >D5:1 >Eb5:2 C5:1 Bb4:1 >Gb4:4'),100,late=6,legato=0.85)
S.solo('tenor',ts+4,27,55,74,98,62,arc=(0.5,0.95),late=6)
S.mel('tenor',ts+31,melody('>D5:2 Bb4:1 A4:1 >G4:4'),100,late=6)
S.mel('tbn',bs,melody('r:1 >G3:1 Bb3:1 C4:1 >D4:2 F4:1 >G4:1 r:1 >Ab4:2 Gb4:1 >Eb4:2 C4:2'),92,late=8,legato=0.85)
S.solo('tbn',bs+2,13,48,67,90,58,arc=(0.5,0.9),late=8)
S.mel('tbn',bs+15,melody('>Bb3:2 A3:1 F#3:1 >G3:4'),92,late=8)
# send-in backgrounds under the tenor's bridge and the trombone's 2nd A
guide(S,'tbn',ts+16,8,64,lo=46,hi=58);guide(S,'tenor',bs+8,8,62,lo=55,hi=67)
for off,M,hb in ((0,MB,1),(8,MA3,0)): horns(o+off,M,102,hb)
S.mel('tenor',cd,melody('r:1 >G3:1 Bb3:1 C4:1 >D4:2 F4:1 >G4:1 r:1 >Ab4:2 Gb4:1 >Eb4:4 r:1 >G3:1 Bb3:1 C4:1 >D4:2 F4:1 >G4:1 r:1 >Ab4:2 Gb4:1 >D4:4 >G4:8'),98,late=6)
harm(S,'tbn',cd,melody('r:1 >G3:1 Bb3:1 C4:1 >D4:2 F4:1 >G4:1 r:1 >Ab4:2 Gb4:1 >Eb4:4 r:1 >G3:1 Bb3:1 C4:1 >D4:2 F4:1 >G4:1 r:1 >Ab4:2 Gb4:1 >D4:4 >G4:8'),84,below=True,late=8)
# bass: written riff on the Gm7/Ab7#11 bars, funk line elsewhere
riffbars=[b for b,(c,n,m) in enumerate(S.bars) if c[0][1] in('m7',) and c[0][0]==7 and len(c)==1 and b+1<len(S.bars) and S.bars[b+1][0][0]==(8,'7#11')]
funkbass(S,'bass',88,lo=28,hi=48)
S.tr['bass']=[n for n in S.tr['bass'] if n['tick']//BAR not in riffbars and n['tick']//BAR-1 not in riffbars]
for b in riffbars:
  riff16(S,'bass',b,melody(RIFF),94)
  if S.bars[b][1] in('Intro','Head A1','Head A2','Head A3','Head out A3','Coda'): riff16(S,'piano',b,([(p,n+12,l,a) for p,n,l,a in melody(RIFF)[0]],0),50)
rhodes(S,'piano',56,lo=48,hi=57,sparse_modes=('intro','solo2'))
lhroots(S,'piano',46,skip_modes=())
darkfunk(S,76,modes_vel={'intro':-8,'coda':-6,'solo':2},ride_modes=('solo','solo2','headB'))
meta=dict(title='Cinder Strut',slug='cinder_strut',key='G minor',form='intro-head AABA (8-bar sections)-tenor solo AABA-trombone solo AA-head out B A-coda',style='funky minor hard-bop groove',
 mix=[["Tenor Sax","tenor",0,66,127,64],["Trombone","tbn",1,57,68,62],["Piano","piano",3,0,80,70],["Upright Bass","bass",2,32,58,64],["Drums","drums",9,0,66,64]])
S.save(V,meta,ARC)
