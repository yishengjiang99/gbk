# Revision of draft 2: Cavatina in F minor, English horn, cello and piano, 4/4.
from eng import *
A=[('F:m',"C4:1 F4:1.5 G4:0.5 Ab4:1"),('Db:M',"F4:2 Eb4:1 Db4:1"),('Bb:m',"Db4:1 F4:1 Bb4:2"),('F:m/C',"Ab4:1.5 G4:0.5 F4:1 C4:1"),
   ('Db:M',"F4:1 Ab4:1 Db5:1.5 C5:0.5"),('Bb:m7',"Bb4:2 Ab4:1 F4:1"),('C:7',"G4:1.5 F4:0.5 E4:1 Db4:1"),('F:m',"C4:3 r:1")]
B=[('Ab:M',"Eb4:1 Ab4:1.5 Bb4:0.5 C5:1"),('Db:M',"F4:2 Eb4:1 Db4:1"),('Bb:m',"Db4:1 F4:1 Ab4:0.5 Bb4:0.5 Ab4:1"),('Eb:7',"G4:2 Bb4:1 Db4:1"),
   ('Ab:M/Eb',"Eb4:1 C5:1 Bb4:1 Ab4:1"),('Bb:m',"F4:1.5 Ab4:0.5 Db5:1 C5:1"),('C:7',"Bb4:1 Ab4:0.5 G4:0.5 E4:1 Db4:0.5 C4:0.5"),('C:7',"G4:1 E4:1 C4:1 r:1")]
A3=[('F:m',"C4:1 F4:1 G4:0.5 Ab4:0.5 Bb4:0.5 Ab4:0.5"),('Db:M',"F4:1.5 Eb4:0.5 Db4:1 F4:1"),('D:hd7',"F4:1 Ab4:1 Cb5:1 Bb4:0.5 Ab4:0.5"),('F:m/C',"Ab4:1 G4:0.5 F4:0.5 C4:2"),
   ('Db:M',"F4:1 Ab4:1 Db5:1.5 C5:0.5"),('G:hd7',"Bb4:1.5 Ab4:0.5 G4:0.5 F4:0.5 Eb4:0.5 Db4:0.5"),('C:7',"E4:1 G4:0.5 Bb4:0.5 Db5:1 C5:1"),('F:m',"C4:4")]
CO=[('Db:M',"F4:1 Ab4:0.5 Bb4:0.5 Ab4:1 F4:1"),('D:hd7',"F4:2 Ab4:1 F4:1"),('C:7',"G4:1 E4:1 Db4:1 C4:1")]
END=[('F:m',"F3:4")]
# cello: bass-register foundation in A; in B it takes the sighing answer figure (F-Eb-Db) in its tenor and echoes the hook's rise
CELA=["F2:4","Ab2:4","F3:2 Db3:2","C3:4",
      "Db3:4","F3:2 Db3:2","C3:2 Bb2:2","C3:2 r:2"]
CELB=["C3:4","F3:2 Eb3:1 Db3:1","F3:4","Eb3:2 Db3:2",
      "Eb3:4","Db3:1 F3:1 Ab3:1 Bb3:1","G3:2 E3:1 Db3:1","C3:3 r:1"]
CELA3=["F2:4","Ab2:2 Db3:2","F3:2 Ab3:2","C3:4",
       "Db3:2 F3:2","Db3:2 Eb3:1 Db3:1","C3:2 Bb2:1 G2:1","C3:4"]
CELCO=["Ab2:4","Ab2:2 F2:2","Bb2:2 G2:2"]
CELEND=["F2:4"]
L=('cav',48,60)
plan=[('A, F minor',A,(54,64),80,L,2),('B, A-flat major',B,(60,70),80,L,2),
      ('A returns, D half-diminished shadow',A3,(66,58),80,L,4),('Coda',CO,(54,46),76,L,5),('end',END,(42,42),66,'end',0)]
build(plan,(4,4),solo=('English Horn',69),out='rev',solo_vol=92,mscale=0.85,bass_boost=1.65,inner_scale=0.75,dyn_depth=16,
      counter=('Cello',42,CELA+CELB+CELA3+CELCO+CELEND,96),agogic=[1.0,0.99,1.0,0.98])
