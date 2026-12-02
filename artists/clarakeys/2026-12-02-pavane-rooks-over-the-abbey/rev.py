# Revision of draft 1: Pavane in B-flat minor, bassoon and piano, 4/4.
from eng import *
A=[('Bb:m',"F3:1.5 Gb3:0.5 F3:1 Db3:1"),('Eb:m/Gb',"Eb3:1 Gb3:1 Bb3:1.5 Ab3:0.5"),('F:7',"A3:1 Bb3:0.5 C4:0.5 A3:1 F3:1"),('Bb:m',"Db4:2 C4:0.5 Bb3:0.5 F3:1"),
   ('Gb:M',"Bb3:1.5 Ab3:0.5 Gb3:1 Db3:1"),('Eb:m',"Gb3:0.5 F3:0.5 Eb3:0.5 F3:0.5 Gb3:1 Bb2:1"),('C:hd7',"Eb3:1.5 Gb3:0.5 Bb3:0.5 A3:0.5 Bb3:0.5 C4:0.5"),('F:7',"A3:2 C4:1 r:1")]
B=[('Db:M',"F3:1 Ab3:1 Db4:1.5 C4:0.5"),('Gb:M',"Bb3:0.5 Db4:0.5 Bb3:0.5 Ab3:0.5 Gb3:1 Bb3:1"),('Eb:m7',"Db4:1 Eb4:1.5 Db4:0.5 Bb3:1"),('Ab:7',"C4:1.5 Ab3:0.5 Gb3:1 Eb3:1"),
   ('Db:M',"F3:1 Ab3:0.5 Bb3:0.5 Db4:2"),('Bb:m',"Db4:0.75 C4:0.25 Bb3:0.5 Ab3:0.5 F3:2"),('C:hd7',"Gb3:0.5 F3:0.5 Eb3:0.5 Db3:0.5 C3:1 Eb3:1"),('F:7',"A2:1.5 C3:0.5 F3:2")]
A2=A[:4]+[('Gb:M',"Bb3:1 Db4:1 C4:1 Bb3:1"),('Eb:m',"Gb3:1 Bb3:0.5 Ab3:0.5 Gb3:0.5 F3:0.5 Eb3:1"),('F:7',"C4:1.5 Bb3:0.5 A3:0.5 G3:0.5 F3:0.5 Eb3:0.5"),('Bb:m',"Db3:2 F3:1 Db3:1")]
CO=[('Eb:m7',"Gb3:1 F3:0.5 Eb3:0.5 Db3:2"),('F:7',"C3:1 Eb3:1 A2:2")]
END=[('Bb:M',"Bb2:4")]
L=('pav2',55,65)
plan=[('A, B-flat minor',A,(54,66),74,L,0),('B, D-flat major, peak on E-flat 4',B,(58,76),76,L,3),("A' returns",A2,(56,64),74,L,3),('Coda',CO,(52,46),66,L,5),('end',END,(44,44),54,'end',0)]
build(plan,(4,4),solo=('Bassoon',70),out='rev',solo_vol=80)
