# Revision of draft 1 "Salt Cellar Bossa": dark bossa nova, D minor, 126 BPM straight eighths. Tenor lead, bari in sixths/thirds below the melody,
# low piano bossa comp, bossa bass (root/fifth), soft cross-stick kit. Written tenor and piano solos.
import sys,json
from extra4 import *
V=sys.argv[1];ARC=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
S=Song(126,240,1209)
A1=chart('Dm9 | Ebdim7 | Dm9 | Em7b5 A7alt | Dm9 | Ebdim7 | Em7b5 A7alt | Dm9')
A3=chart('Dm9 | Ebdim7 | Dm9 | Em7b5 A7alt | Dm9 | Ebdim7 | Em7b5 A7alt | Dm6')
B=chart('Gm9 | Gm9 | C9 | C9 | Fmaj7 | Fm6 | Em7b5 | A7alt')
#          Dm9                 Ebdim7              Dm9                 Em7b5 A7alt
H=  'r:2 >A3:2 >D4:4 | >F4:3 E4:1 >C4:2 A3:2 | >D4:4 >F4:4 | >G4:3 F4:1 >E4:2 G4:2 '
#          Dm9                 Ebdim7              Em7b5 A7alt
H2= '| >D4:6 >C4:2 | >A3:4 >Gb3:2 F3:2 | >Bb3:3 A3:1 >G3:2 Bb3:2 '
MA1=H+H2+'| >F3:6 r:2 '
MA2=H+H2+'| >D4:3 r:1 >A3:2 D4:2 '
MA3=H+H2+'| >D4:8 '
#          Gm9                 Gm9                 C9                  C9
MB=('>D4:3 F4:1 >G4:2 Bb4:2 | >A4:4 >G4:2 F4:2 | >E4:3 D4:1 >Bb3:2 D4:2 | >E4:6 G4:2 '
#          Fmaj7               Fm6                 Em7b5               A7alt
    '| >A4:3 G4:1 >F4:2 E4:2 | >Ab4:4 >F4:2 D4:2 | >G4:2 F4:1 E4:1 >D4:4 | >C#4:2 Bb3:2 >G3:2 A3:2 ')
# ---- written tenor solo, bossa phrasing, quotes the hook in bars 1-2 and at the turnaround
#           Dm9                 Ebdim7              Dm9                 Em7b5 A7alt
TS=('r:2 >A3:2 >D4:4 | >F4:3 E4:1 >C4:2 A3:2 | >E4:2 F4:1 E4:1 >D4:2 C4:1 A3:1 | >D4:2 Bb3:1 G3:1 >C#4:2 E4:1 G4:1 '
#           Dm9                 Ebdim7              Em7b5 A7alt         Dm9
   '| >F4:3 E4:1 >D4:3 A3:1 | >C4:2 A3:1 Gb3:1 >A3:2 C4:2 | >Bb3:2 D4:1 F4:1 >E4:2 C#4:1 Bb3:1 | >A3:4 r:2 D4:1 E4:1 ')
TSB=('>G4:2 Bb4:1 D5:1 >C5:2 Bb4:1 A4:1 | >Bb4:3 A4:1 >G4:2 D4:2 | >G4:2 E4:1 D4:1 >C4:2 Bb3:1 G3:1 | >Bb3:2 D4:1 E4:1 >G4:2 Bb4:1 C5:1 '
    '| >A4:3 G4:1 >E4:2 C4:2 | >F4:2 Ab4:1 C5:1 >Ab4:2 F4:1 D4:1 | >E4:2 D4:1 Bb3:1 >A3:2 G3:2 | >Bb3:2 C#4:1 E4:1 >G4:2 E4:1 C#4:1 ')
# ---- written piano solo (RH), opens on the hook; LH is a light root/fifth bossa comp
PSA2=('>A4:3 G4:1 >F4:2 E4:1 D4:1 | >C4:2 Eb4:1 Gb4:1 >A4:2 C5:2 | >D5:3 C5:1 >A4:2 F4:2 | >G4:2 Bb4:1 D5:1 >C#5:2 E5:1 G5:1 '
     '| >F5:3 E5:1 >D5:2 A4:2 | >C5:2 A4:1 Gb4:1 >A4:2 C4:2 | >Bb3:2 D4:1 F4:1 >E4:2 C#4:1 Bb3:1 | >A3:6 r:2 ')
PS=('r:2 >A4:2 >D5:4 | >F4:3 E4:1 >C4:2 A3:2 | >A4:2 C5:1 D5:1 >E5:2 D5:1 C5:1 | >Bb4:2 A4:1 G4:1 >E4:2 C#4:2 '
   '| >D4:2 F4:1 A4:1 >C5:2 A4:1 F4:1 | >C5:2 A4:1 Gb4:1 >A4:2 C5:1 Eb5:1 | >D5:2 C#5:1 Bb4:1 >A4:2 G4:2 | >F4:3 E4:1 >D4:3 r:1 ')
PSB=('>D5:2 Bb4:1 G4:1 >Bb4:2 D5:1 F5:1 | >E5:2 D5:1 Bb4:1 >A4:2 G4:1 F4:1 | >E5:3 D5:1 >C5:2 Bb4:1 G4:1 | >Bb4:2 C5:1 D5:1 >E5:2 G4:2 '
    '| >F5:2 E5:1 C5:1 >A4:2 G4:1 E4:1 | >Ab4:2 C5:1 Eb5:1 >D5:2 C5:1 Ab4:1 | >G4:2 Bb4:1 D5:1 >C#5:2 Bb4:1 G4:1 | >A4:4 r:2 G4:1 A4:1 ')
S.section('Intro',chart('Dm9 | Ebdim7 | Em7b5 A7alt | Dm9'),'intro',0.35)
h=S.section('Head A1',A1,'bossa',0.5);S.section('Head A2',A1,'bossa',0.55);S.section('Head B',B,'bossa',0.6);S.section('Head A3',A3,'bossa',0.55)
ts=S.section('Tenor solo A',A1,'solo',0.7);S.section('Tenor solo B',B,'solo',0.75)
ps=S.section('Piano solo A',A1,'psolo',0.65);S.section('Piano solo B',B,'psolo',0.68);S.section('Piano solo A2',A3,'psolo',0.66)
o=S.section('Out B',B,'bossa',0.65);S.section('Out A3',A3,'bossa',0.6)
cd=S.section('Coda',chart('Ebdim7 | A7alt | Dm6 | Dm6'),'coda',0.4);S.bars[-1]=(S.bars[-1][0],'Coda','final')
def bajos(k,b0,M,vel): harm(S,k,b0,M,vel,below=True,octave=0,legato=0.9,late=8)
for off,M in ((0,MA1),(8,MA2),(16,MB),(24,MA2)):
  S.mel('tenor',h+off,melody(M),100,late=0,legato=0.9)
  bajos('bari',h+off,melody(M),84)
for off,M in ((0,MB),(8,MA3)):
  S.mel('tenor',o+off,melody(M),102,late=0,legato=0.9); bajos('bari',o+off,melody(M),86)
S.mel('bari',0,melody('r:2 >A2:2 >D3:4 >F3:3 E3:1 >C3:2 A2:2 >D3:4 >F3:4 >F3:8'),88,late=0)
S.mel('tenor',ts,melody(TS),102,late=0); S.mel('tenor',ts+8,melody(TSB),104,late=0)
bajos('bari',ts+8,melody(TSB),80)
S.mel('piano',ps,melody(PS),88,late=0); S.mel('piano',ps+8,melody(PSB),90,late=0)
bajos('bari',ps+8,melody(PSB),80)
S.mel('piano',ps+16,melody(PSA2),88,late=0)
S.mel('tenor',cd,melody('>C4:4 >A3:4 | >Bb3:2 G#3:1 F3:1 >G#3:4 | >A3:16'),96,late=0,legato=0.97)
S.mel('bari',cd,melody('>A3:4 >Eb3:4 | >D3:4 >C#3:4 | >D3:16'),80,late=0,legato=0.97)
bossabass(S,'bass',90,lo=28,hi=45)
bossacomp(S,'piano',60,lo=48,hi=57,modes_vel={'psolo':-6,'intro':-4,'coda':-6},sparse_modes=('psolo',))
lhroots(S,'piano',58,lo=36,hi=47,skip_modes=('psolo',))
bossakit(S,74,ride_modes=('solo','psolo'))
meta=dict(title='Salt Cellar Bossa',slug='salt_cellar',key='D minor',form='intro-head AABA-tenor solo AB-piano solo AB-out BA-coda',style='dark bossa nova',
 mix=[["Tenor Sax","tenor",0,66,124,62],["Baritone Sax","bari",1,67,76,66],["Piano","piano",3,0,84,66],["Upright Bass","bass",2,32,64,64],["Drums","drums",9,0,72,64]])
S.save(V,meta,ARC)
