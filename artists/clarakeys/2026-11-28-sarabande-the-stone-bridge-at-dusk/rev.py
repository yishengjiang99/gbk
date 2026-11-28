# Revision of draft 1: Sarabande in F minor, cello and piano, 3/4.
from eng import *
A=[('F:m',"C4:1 F4:1.5 G4:0.5"),('Bb:m7',"Ab4:1 F4:1.5 Eb4:0.5"),('Db:M',"F4:1 Db4:1.5 Eb4:0.5"),('C:7',"C4:1 E4:2"),
   ('F:m',"Ab3:1 C4:1.5 F4:0.5"),('Bb:m7',"Bb4:1 Ab4:1.5 F4:0.5"),('Db:M7',"F4:1.5 Eb4:0.5 C4:1"),('C:7',"Bb3:1 G3:1 E3:1")]
B=[('Ab:M',"Eb4:1 Ab4:1.5 Bb4:0.5"),('Ab:M/Eb',"C5:2 Bb4:0.5 Ab4:0.5"),('Db:M',"F4:1 Ab4:1 C5:0.5 Bb4:0.5"),('Bb:m7',"Ab4:1 F4:1.5 Db4:0.5"),
   ('Eb:7',"Eb4:0.5 G4:0.5 Bb4:1.5 C5:0.5"),('G:hd7',"Db5:2 Bb4:1"),('C:7',"Bb4:1 G4:1.5 E4:0.5"),('C:7',"G4:1 E4:0.5 C4:0.5 Bb3:1")]
A2=[('F:m',"C4:1 F4:0.5 G4:0.5 Ab4:0.5 G4:0.5"),('Bb:m7',"Ab4:1 F4:1.5 Eb4:0.5"),('Db:M',"Db4:0.5 F4:0.5 Bb4:1.5 Ab4:0.5"),('C:7',"G4:0.5 F4:0.5 E4:2"),
    ('F:m',"Ab3:1 C4:1.5 F4:0.5"),('Bb:m7',"Bb4:1 Ab4:0.5 G4:0.5 F4:0.5 Db4:0.5"),('C:7',"G4:1 E4:1.5 Bb3:0.5"),('F:m',"Ab3:1 F3:2")]
CO=[('Db:M',"Ab3:1 F3:1.5 Db3:0.5"),('Bb:m',"F3:1 Db3:1.5 Bb2:0.5"),('C:7',"C3:1 E3:1 G3:1"),('F:m',"Ab3:1.5 G3:0.5 F3:1")]
END=[('F:M',"F3:3")]
L=('sarab',48,58)
plan=[('A, F minor',A,(54,68),66,L,0),('B, A-flat major',B,(58,88),68,L,3),("A' returns, ornamented",A2,(60,70),66,L,3),('Coda, cello in the bass',CO,(62,48),62,('sarab',53,62),6),('end',END,(46,46),54,'end',0)]
build(plan,(3,4),solo=('Cello',42),out='rev',agogic=[1.0,0.96,1.02])
