# Revision of draft 3: Reverie in A-flat major, clarinet, cello and piano, 4/4.
from eng import *
from lib import chord
INTRO=[('Ab:M',"r:4")]
A=[('Ab:M',"C5:1.5 Bb4:0.5 Ab4:1 Eb4:1"),('Db:M',"F4:1 Ab4:1 Db5:1.5 C5:0.25 Bb4:0.25"),('Bb:m7',"Db5:1 Bb4:0.5 F4:0.5 Ab4:1 F4:1"),('Eb:7',"G4:1.5 Eb4:0.5 Bb4:1 Db5:1"),
   ('Ab:M/C',"C5:1 Eb5:1 Db5:0.5 C5:0.5 Bb4:0.5 Ab4:0.5"),('F:m',"Ab4:0.5 G4:0.5 F4:0.5 Eb4:0.5 F4:2"),('Bb:7',"D4:1 F4:1 Ab4:1.5 G4:0.25 F4:0.25"),('Eb:7',"G4:2 Bb4:1 Eb4:1")]
B=[('F:m',"C4:0.5 Db4:0.5 C4:0.5 Bb3:0.5 C4:1 F4:1"),('C:7',"E4:1.5 F4:0.5 G4:1 Bb4:1"),('Db:M',"Ab4:1 F4:0.5 Db4:0.5 F4:2"),('Bb:m7',"Db4:1 F4:1 Bb4:1.5 Ab4:0.5"),
   ('Fb:M',"Ab4:1.5 Cb5:0.5 Ab4:1 Fb4:1"),('Eb:7',"G4:1.5 Ab4:0.5 Bb4:1 Db5:1")]
A2=A[:4]+[('Ab:M',"Ab4:1 C5:0.5 Bb4:0.5 Ab4:1 Eb4:1")]
CO=[('Db:m/Ab',"Fb4:2 Eb4:1 Db4:1"),('Ab:M',"C4:2 Eb4:1 C4:1")]
END=[('Ab:M',"Ab3:4")]
L='broken8o2'
plan=[('Intro, piano and cello',INTRO,(50,52),72,L,0),('A, A-flat major',A,(54,66),72,L,0),('B, F minor to F-flat',B,(56,72),74,L,3),("A' shortened",A2,(56,62),72,L,3),
      ('Coda, D-flat minor colour',CO,(52,46),66,L,5),('end',END,(42,42),52,'end',0)]
allb=[c for _,bs,_,_,_,_ in plan for c,_ in bs]; prev=55; cl=[]
nm=lambda y:['C','C#','D','Eb','E','F','F#','G','Ab','A','Bb','B'][y%12]+str(y//12-1)
for c in allb:
    P,_=chord(c); pr=[P[1]]+P[3:]+[P[2]]
    a=sorted([y for y in range(43,58) if y%12 in pr],key=lambda y:(abs(y-prev),pr.index(y%12)))[0]
    b=sorted([y for y in range(43,58) if y%12 in P and y!=a],key=lambda y:abs(y-a))[0]
    cl.append(f"{nm(a)}:2 {nm(b)}:2"); prev=b
cl[0]="Eb3:1 F3:0.5 G3:0.5 Ab3:2"   # cello announces the hook's contour in the intro
cl[-1]=cl[-1].split()[0].split(':')[0]+":4"
build(plan,(4,4),solo=('Clarinet',71),out='rev',solo_vol=84,mscale=0.9,counter=('Cello',42,cl,98),agogic=[1.0,1.02,0.99,0.98])
