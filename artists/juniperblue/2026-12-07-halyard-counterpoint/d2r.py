# Revision of draft 2 "Halyard Counterpoint": pianoless cool-jazz quartet in the Mulligan vein, F major, 148 BPM. Bari lead, trombone counterline above, bass, brushes/sticks.
import sys,json
from extra4 import *
from lint import lint
V=sys.argv[1];ARC=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
S=Song(148,300,1207)
A=chart('F6 | Ab7 | Gm7 | C7 | Am7 D7 | Abm7 Db7 | Gm7 C7 | F6')
B=chart('Bbmaj7 | Bbm7 Eb7 | Am7 | D7b9 | Gm7 | Bbm6 | Am7 D7b9 | Gm7 C7alt')
H=('r:1 >A3:1 C4:1 D4:1 >F4:3 E4:1 >Eb4:2 C4:1 Ab3:1 >Gb3:2 r:2 r:1 >Bb2:1 D3:1 F3:1 >A3:3 G3:1 >Bb3:2 G3:1 E3:1 >C3:4 '
   '>E3:1 G3:1 >C4:2 >F#3:1 A3:1 >C4:2 >Eb4:2 B3:1 Gb3:1 >F3:2 Ab3:2 >G3:2 Bb3:1 D4:1 >E4:2 Bb3:2 ')
MA1=H+'>A3:6 r:2 ';MA2=H+'>A3:2 r:2 r:1 F3:1 A3:1 C4:1 ';MA3=H+'>F3:2 r:1 C3:1 >F2:4 '
MB=('>D4:3 C4:1 >A3:2 F3:2 >Db4:2 Bb3:1 F3:1 >G3:2 Db4:2 >C4:3 B3:1 >G3:2 E3:2 >F#3:2 A3:1 C4:1 >Eb4:4 '
    '>D4:3 C4:1 >Bb3:2 G3:2 >Db4:2 Bb3:1 G3:1 >F3:4 >C4:2 A3:1 E3:1 >Eb3:2 F#3:2 >Bb3:2 F3:1 D3:1 >E3:2 Ab3:2 ')
# trombone counterline for the A sections: long notes where the bari moves, answers where it rests
CA=('>C4:4 D4:4 >C4:2 r:1 Eb4:1 >Gb4:2 F4:1 Eb4:1 >D4:8 >E4:4 G4:2 E4:2 '
    '>G4:4 >F#4:4 >Gb4:4 >F4:4 >F4:4 >E4:4 ')
CA1=CA+'>E4:2 F4:1 G4:1 >A4:2 G4:2 ';CA3=CA+'>C4:4 >A3:4 '
CB=('r:2 >A3:2 C4:2 D4:2 >Ab4:4 >G4:4 >G4:4 C4:4 r:4 >C4:1 D4:1 F#4:1 A4:1 >F4:4 D4:4 r:4 >Bb3:1 Db4:1 F4:1 G4:1 >E4:4 >F#4:2 Eb4:2 >F4:4 >E4:2 Db4:2 ')
if V=='lint': lint('A1',A,MA1);lint('A2',A,MA2);lint('A3',A,MA3);lint('B',B,MB);lint('CA1',A,CA1);lint('CA3',A,CA3);lint('CB',B,CB);sys.exit()
S.section('Intro',chart('F6 | Ab7 | Gm7 | C7'),'intro2',0.35)
h=S.section('Head A1',A,'two',0.5);S.section('Head A2',A,'two',0.5);S.section('Head B',B,'walk',0.55);S.section('Head A3',A,'two',0.55)
bs=S.section('Bari solo AA',A+A,'solo',0.7);S.section('Bari solo B',B,'solo',0.75);S.section('Bari solo A',A,'solo',0.75)
ts=S.section('Trombone solo AA',A+A,'solo',0.72)
tr=S.section('Trading B',B,'solo',0.8);S.section('Trading A',A,'solo',0.8)
o=S.section('Out B',B,'walk',0.65);S.section('Out A3',A,'two',0.6)
cd=S.section('Coda',chart('Abm7 Db7 | Gm7 C7 | F6'),'coda',0.4);S.bars[-1]=(S.bars[-1][0],'Coda','final')
for off,M,C in ((0,MA1,CA1),(8,MA2,CA1),(16,MB,CB),(24,MA3,CA3)):
  S.mel('bari',h+off,melody(M),100,late=8,legato=0.88);S.mel('tbn',h+off,melody(C),90,late=10,legato=0.9)
for off,M,C in ((0,MB,CB),(8,MA3,CA3)):
  S.mel('bari',o+off,melody(M),102,late=8,legato=0.88);S.mel('tbn',o+off,melody(C),94,late=10,legato=0.9)
S.mel('bari',2,melody('r:4 r:1 >C3:1 D3:1 E3:1 >F3:2 r:6 r:1 >A2:1 C3:1 D3:1'),96,late=8)
S.mel('tbn',2,melody('r:8 r:4 >Bb3:4 >Bb3:4 E4:4'),80,late=10)
HK='r:1 >A3:1 C4:1 D4:1 >F4:3 E4:1 >Eb4:2 C4:1 Ab3:1 >Gb3:2 r:2 '
S.mel('bari',bs,melody(HK),102,late=8)
S.solo('bari',bs+2,28,41,65,100,57,arc=(0.45,0.85),motif_p=0.45)
S.mel('bari',bs+30,melody('>Bb3:2 A3:1 G3:1 >E3:2 C3:2 >F3:6 r:2'),102,late=8)
S.mel('tbn',ts,melody(HK),112,late=8)
S.solo('tbn',ts+2,12,50,72,114,62,arc=(0.5,0.85),motif_p=0.45)
S.mel('tbn',ts+14,melody('>D4:2 F4:1 A4:1 >G4:2 E4:2 >F4:4 r:4'),112,late=8)
for i in range(0,14,2):
  if i%4==0: S.solo('bari',tr+i,2,43,65,104,57 if i==0 else 53,arc=(0.7,0.85),motif_p=0.3)
  else: S.solo('tbn',tr+i,2,52,72,114,62,arc=(0.7,0.85),motif_p=0.3)
S.mel('bari',tr+14,melody('>G3:2 Bb3:1 D4:1 >E4:2 Bb3:2 >A3:6 r:2'),102,late=8)
S.mel('tbn',tr+14,melody('>F4:4 >E4:4 >F4:6 r:2'),100,late=10)
guide(S,'tbn',bs+16,16,74,lo=55,hi=67);guide(S,'bari',ts+8,6,72,lo=43,hi=55)
S.mel('bari',cd,melody('>Eb4:2 B3:1 Gb3:1 >F3:2 Ab3:2 >G3:2 Bb3:1 D4:1 >E4:2 Bb3:2 >F2:8'),100,late=8)
S.mel('tbn',cd,melody('>Gb4:4 >F4:4 >F4:4 >E4:4 >D4:8'),92,late=10)
S.bass(lo=28,hi=50,vel=92)
S.drums(76,modes_vel={'intro2':-6,'two':-2},brush_modes=('intro2','two','walk','coda','final'))
meta=dict(title='Halyard Counterpoint',slug='halyard',key='F major',form='intro-head AABA-bari solo-trombone solo-trading-out BA-coda',style='pianoless cool jazz quartet',
 mix=[["Baritone Sax","bari",0,67,74,62],["Trombone","tbn",1,57,70,66],["Upright Bass","bass",2,32,64,64],["Drums","drums",9,0,74,64]])
S.save(V,meta,ARC)
