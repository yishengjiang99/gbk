# Draft 1: Consolation in G-flat Major, "The Last Page of the Almanac"
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng import *
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'d1','d1')
GB=scale_pcs('Gb','major')

# The falling fifth Db4-Bb3-Gb3 and its rise Ab3-Bb3 form the hook.
A=[
 ('Gb:M',          "Db4:1.5 Bb3:0.5 Gb3:1 Ab3:0.5 Bb3:0.5"),
 ('Cb:M | Db:7',   "Eb4:1 Db4:0.5 Cb4:0.5 Ab3:1.5 r:0.5"),
 ('Eb:m',          "Bb3:1.5 Gb3:0.5 Eb3:1 F3:0.5 Gb3:0.5"),
 ('Ab:m | Gb:M/Bb',"Cb4:1 Bb3:0.5 Ab3:0.5 Gb3:1.5 r:0.5"),
 ('Gb:M',          "Db4:1.5 Bb3:0.5 Gb3:1 Ab3:0.5 Bb3:0.5"),
 ('Ab:m7 | Eb:m7', "Eb4:1 Db4:0.5 Cb4:0.5 Bb3:1 Gb3:0.5 r:0.5"),
 ('Cb:M',          "Eb4:1.5 Cb4:0.5 Gb3:1 Ab3:0.5 Gb3:0.5"),
 ('Db:7',          "F3:1 Ab3:0.5 Cb4:0.5 Ab3:1.5 r:0.5"),
]
# Bar 5-6 is the allowed exact repeat? No: change bar 5 slightly to an ornament while keeping the motif.
A[4]=('Gb:M',"Db4:1.5 Bb3:0.5 Gb3:1 Ab3:0.5 Bb3:0.5")
A[5]=('Ab:m7 | Eb:m7',"Eb4:0.5 F4:0.5 Eb4:0.5 Cb4:0.5 Bb3:1 Gb3:0.5 r:0.5")
A[6]=('Eb:m',"Bb3:1.5 Gb3:0.5 Eb3:1 F3:0.5 Gb3:0.5")
A[7]=('Db:7',"Ab3:1 Gb3:0.5 F3:0.5 F3:1.5 r:0.5")
A[7]=('Db:7',"Ab3:1 Gb3:0.5 F3:0.5 Db3:1.5 r:0.5")

B=[
 ('Eb:m',          "Bb3:1.5 Gb3:0.5 Eb3:1 F3:0.5 Gb3:0.5"),
 ('Ab:m | Bb:7',   "Cb4:1 Bb3:0.5 Ab3:0.5 F3:1.5 r:0.5"),
 ('Eb:m',          "Bb3:1.5 Gb3:0.5 Eb3:1 F3:0.5 Gb3:0.5"),
 ('Ab:m | Db:7',   "Eb4:1 Db4:0.5 Cb4:0.5 Ab3:1 F3:0.5 r:0.5"),
 ('Ab:m',          "Eb4:1.5 Cb4:0.5 Ab3:1 Bb3:0.5 Cb4:0.5"),
 ('Db:7',          "Ab3:1 Gb3:0.5 F3:0.5 Db3:1 F3:0.5 r:0.5"),
]
A2=[
 ('Eb:m7',         "Db4:1.5 Bb3:0.5 Gb3:1 Ab3:0.5 Bb3:0.5"),
 ('Cb:M | Ab:m',   "Eb4:1 Db4:0.5 Cb4:0.5 Eb4:1 Cb4:0.5 r:0.5"),
 ('Gb:M/Db',       "Db4:1 Eb4:0.5 Db4:0.5 Bb3:0.5 Gb3:1 Ab3:0.5"),
 ('Bb:m | Eb:7',   "Bb3:1 Ab3:0.5 F3:0.5 G3:1 Db4:0.5 r:0.5"),
 ('Ab:m',          "Eb4:1.5 Cb4:0.5 Ab3:1 Bb3:0.5 Cb4:0.5"),
 ('Db:7 | Gb:M',   "Ab3:1 Gb3:0.5 F3:0.5 Gb3:1.5 r:0.5"),
]
CO=[
 ('Eb:m',          "Bb3:1.5 Gb3:0.5 Eb3:1 F3:0.5 Gb3:0.5"),
 ('Ab:m | Db:7',   "Cb4:1 Bb3:0.5 Ab3:0.5 F3:1 Ab3:1"),
 ('Gb:M | Cb:M',   "Db4:1.5 Bb3:0.5 Eb3:1 Gb3:1"),
 ('Gb:M',          "Gb3:4"),
]

B_bass=[
 "Eb2:2 Bb2:2",
 "Cb3:1.5 Ab2:0.5 Eb3:1 D3:0.5 F2:0.5",
 "Gb2:2 Cb3:2",
 "Ab2:2 Ab2:1 F2:1",
 "Ab2:2 Eb3:1 Cb3:1",
 "Db2:2 Ab2:1 Db3:1",
]
A2_bass=[
 "Gb2:2 Bb2:1 Eb3:1",
 "Cb3:2 Ab2:1 Eb3:1",
 "Db3:2 Bb2:1 Db3:1",
 "Bb2:2 G2:1 Bb2:1",
 "Ab2:2 Cb3:2",
 "Ab2:2 Gb2:2",
]
CO_bass=[
 "Gb2:2 Cb3:2",
 "Ab2:2 F2:2",
 "Gb2:2 Eb2:2",
 "Gb2:4",
]

English_B=[
 "Gb3:2 Bb3:2",
 "Ab3:2 F3:2",
 "Gb3:1.5 Bb3:0.5 Eb3:0.5 F3:0.5 Gb3:1",
 "Ab3:2 Ab3:1 F3:1",
 "Eb3:0.5 Gb3:0.5 Ab3:1 Cb4:1 Ab3:1",
 "Ab3:2 F3:2",
]
English_B[2]="Gb3:1.5 Bb3:0.5 Gb3:1 Bb3:1"
English_B[4]="Ab3:2 Gb3:1 Ab3:1"
English_A2=[
 "Bb3:2 Db4:1 Bb3:1",
 "Gb3:2 Ab3:1 Cb4:1",
 "Db4:2 Bb3:1 Db3:1",
 "F3:2 G3:1 Bb3:1",
 "Ab3:2 Cb4:2",
 "Ab3:2 Bb3:2",
]
English_A2[2]="Db4:2 Bb3:2"

plan=[
 section('A, G-flat major',A,(54,68),'rock',c='@low'),
 section('B, E-flat minor dialogue',B,(56,72),'broad',e=English_B,c=B_bass),
 section('A2, fuller return',A2,(70,80),'flow',e=English_A2,c='@pulse'),
 section('Coda',CO,(60,40),'chorale',c='@rest'),
]
build(plan,(4,4),72,'Consolation in G-flat Major, "The Last Page of the Almanac"','Gb major','tender, reflective',
      ('Cello',42),OUT,others=[('Cello II',42,'c'),('English Horn',69,'e')],rit=.82,lead_octave=-1)
