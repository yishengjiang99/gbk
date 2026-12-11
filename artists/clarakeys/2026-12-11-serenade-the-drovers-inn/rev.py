# Revision of draft 2: Serenade in E-flat major, horn, cello and piano, 4/4.
from eng import *
A=[('Eb:M',"G4:1.5 F4:0.5 Eb4:1 Bb3:1"),('Ab:M',"C4:1 Eb4:1 Ab4:1.5 G4:0.5"),('Eb:M/Bb',"G4:1 F4:0.5 Eb4:0.5 F4:1 G4:1"),('Bb:7',"F4:2 r:1 Bb3:1"),
   ('Eb:M',"G4:1.5 Ab4:0.5 Bb4:1 Eb5:1"),('C:m',"Eb5:1 D5:0.5 C5:0.5 G4:1 C5:1"),('F:7',"Bb4:1 A4:0.5 C5:0.5 F4:1 Eb4:1"),('Bb:M',"D4:2 r:2")]
# B: the cello takes the tune, the horn answers with held notes
B=[('Ab:M',"r:2 Eb4:2"),('F:m7',"F4:2 Eb4:2"),('Bb:7',"D4:3 r:1"),('Eb:M',"r:2 G4:1.5 F4:0.5"),
   ('C:m',"Eb4:2 G4:2"),('Ab:M',"Ab4:2 Eb4:2"),('F:7',"C5:1 A4:1 F4:1.5 Eb4:0.5"),('Bb:7',"F4:2 D4:1 Bb3:1")]
A2=[('Eb:M',"G4:1.5 F4:0.5 Eb4:0.75 F4:0.25 Bb3:1"),('Ab:M',"C4:0.5 Eb4:0.5 Ab4:1 C5:1.5 Bb4:0.5"),('Eb:M/Bb',"G4:1 Bb4:0.5 G4:0.5 F4:1 Eb4:1"),('Bb:7',"F4:1.5 G4:0.5 Ab4:1 F4:1"),
    ('Eb:M/G',"G4:1 Bb4:1 Eb5:1.5 D5:0.5"),('Ab:M',"C5:1 Ab4:1 Eb4:1 C4:1")]
CO=[('Ab:m/Cb',"Cb4:2 Bb3:1 Ab3:1"),('Eb:M/Bb',"G3:2 Bb3:1 Eb4:1"),('Bb:7',"F4:2 D4:1 Bb3:1")]
END=[('Eb:M',"Eb4:4")]
cA=["Eb3:2 Bb2:2","Ab2:2 C3:1 Eb3:1","Bb2:2 G3:1 Eb3:1","F3:1.5 Eb3:0.5 D3:1 Bb2:1","Eb3:1 G3:1 Bb3:2","C3:2 Eb3:1 G3:1","A3:2 Eb3:2","Bb2:1 C3:0.5 D3:0.5 Eb3:1 F3:1"]
cB=["C4:1.5 Bb3:0.5 Ab3:1 Eb3:1","F3:1 Ab3:1 C4:1.5 Bb3:0.5","Ab3:1 G3:0.5 F3:0.5 D3:1 F3:1","Eb3:1.5 r:0.5 G3:0.5 Bb3:0.5 Eb4:1",
    "C4:1.5 Bb3:0.5 G3:1 Eb3:1","Eb3:1 F3:0.5 G3:0.5 Ab3:1 C4:1","A3:2 C4:1 A3:1","Bb3:1 Ab3:1 F3:1 D3:1"]
cl=cA+cB+["Eb3:2 Bb2:2","Ab2:2 C3:1 Eb3:1","Bb2:2 G3:1 Eb3:1","F3:1.5 Eb3:0.5 D3:1 Bb2:1","G2:1 Bb2:1 Eb3:1 G3:1","Ab2:2 C3:2","Cb3:2 Eb3:2","Bb2:2 G3:2","Ab3:2 D3:2","Eb3:4"]
L=('ser',53,65)
plan=[('A, horn',A,(56,64),76,L,0),('B, cello sings, horn answers',B,(60,70),78,L,2),("A' varied",A2,(62,66),76,L,0),('Coda, A-flat minor colour',CO,(58,48),72,L,4),('end',END,(44,44),60,'end',0)]
build(plan,(4,4),solo=('Horn',60),out='rev',solo_vol=90,mscale=0.94,counter=('Cello',42,cl,96),agogic=[1.0,0.99,1.01,0.98])
