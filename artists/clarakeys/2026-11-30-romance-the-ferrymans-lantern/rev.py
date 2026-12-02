# Revision of draft 1: Romance in D minor, viola and piano, 4/4.
from eng import *
A=[('D:m',"A3:1 D4:1.5 E4:0.5 F4:1"),('Bb:M',"G4:1.5 F4:0.5 D4:2"),('G:m',"Bb3:1 D4:1 G4:1.5 F4:0.5"),('A:7',"C#4:1.5 D4:0.5 E4:1 A3:1"),
   ('D:m',"A3:1 D4:1.5 E4:0.5 F4:1"),('F:M/C',"A4:1.5 G4:0.5 F4:1 C4:1"),('G:m7',"Bb3:0.5 D4:0.5 G4:1 F4:1 E4:1"),('A:7',"C#4:1 E4:1 A3:2")]
B=[('F:M',"C4:1 F4:1 A4:1.5 G4:0.5"),('C:7/E',"G4:1 E4:0.5 F4:0.5 G4:2"),('D:m',"F4:0.5 G4:0.5 A4:1 D5:1.5 C5:0.5"),('Bb:M7',"A4:2 F4:1 D4:1"),
   ('G:m',"Bb3:1.5 D4:0.5 G4:1 F4:1"),('E:hd7',"G4:1 E4:0.5 F4:0.5 E4:2"),('A:7',"A4:1.5 G4:0.5 F4:0.5 E4:0.5 C#4:1"),('A:7',"G4:2 r:1 A3:1")]
A2=A[:4]+[('D:m/F',"F4:1 A4:1.5 G4:0.5 F4:1"),('G:m',"D4:0.5 E4:0.5 F4:0.5 G4:0.5 Bb4:1.5 A4:0.5"),('A:7',"G4:1 E4:1 C#4:1 E4:1"),('D:m',"D4:3 r:1")]
CO=[('Bb:M',"F3:1 Bb3:1 D4:2"),('A:7',"C#4:2 E3:2")]
END=[('D:m',"D3:4")]
L=('broken8o',45,56)
plan=[('A, D minor',A,(54,68),76,L,0),('B, to F major, one peak on D5',B,(60,80),78,L,3),("A' returns, varied",A2,(58,68),76,L,3),('Coda, viola sinks low',CO,(58,46),72,('broken8o',53,65),5),('end',END,(44,44),60,'end',0)]
build(plan,(4,4),solo=('Viola',41),out='rev')
