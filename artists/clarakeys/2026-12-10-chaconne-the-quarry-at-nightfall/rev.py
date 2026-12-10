# Revision of draft 2: Chaconne in C minor, viola, cello and piano, 3/4 (4-bar descending ground C-Bb-Ab-G).
from eng import *
G=['C:m','G:m/Bb','F:m/Ab','G:M']
G5=['Ab:M/C','Eb:M/Bb','Db:M/Ab','G:7']   # variation 5: same ground bass, reharmonised (Neapolitan colour)
V=[["r:3","r:3","r:3","r:3"],
   ["G4:2 Eb4:1","D4:1 Eb4:0.5 D4:0.5 Bb3:1","C4:1.5 D4:0.5 Eb4:1","D4:2 r:1"],
   ["C5:1 Bb4:0.5 Ab4:0.5 G4:1","G4:1 F4:0.5 Eb4:0.5 D4:1","C4:1 F4:1 Ab4:1","G4:1.5 F4:0.5 D4:1"],
   ["Eb4:3","D4:1.5 Bb3:1.5","C4:3","B3:1.5 D4:1.5"],
   ["G4:0.5 C5:0.5 Eb5:0.5 D5:0.5 C5:0.5 G4:0.5","D5:0.5 Bb4:0.5 G4:0.5 Bb4:0.5 D5:0.5 Bb4:0.5","C5:0.5 Ab4:0.5 F4:0.5 Ab4:0.5 C5:0.5 Eb5:0.5","D5:0.75 C5:0.25 B4:1 G4:1"],
   ["Eb5:2 C5:0.5 Ab4:0.5","Bb4:1.5 G4:0.5 Eb4:1","F4:1 Ab4:1 Db5:1","B4:1.5 G4:0.5 F4:1"],
   ["Eb4:1.5 D4:0.5 C4:1","Bb3:2 G3:1","Ab3:0.5 C4:0.5 F4:1 Eb4:1","D4:3"]]
CL=[["C3:2 Eb3:1","Bb2:2 D3:1","Ab2:2 C3:1","G2:2 B2:1"],
    ["C3:3","Bb2:3","Ab2:3","G2:3"],["Eb3:2 G3:1","D3:2 G3:1","C3:2 F3:1","B2:2 D3:1"],
    ["G3:1 Ab3:0.5 G3:0.5 F3:0.5 Eb3:0.5","D3:1 Eb3:0.5 F3:0.5 G3:1","Ab3:1.5 G3:0.5 F3:1","D3:1 F3:1 B2:1"],
    ["C3:1 G3:1 Eb3:1","Bb2:1 G3:1 D3:1","Ab2:1 F3:1 C3:1","G2:1 D3:1 B2:1"],
    ["C3:1.5 Eb3:0.5 Ab3:1","Bb2:1 Eb3:1 G3:1","Ab2:1 Db3:1 F3:1","G2:3"],["Eb3:3","D3:3","C3:3","B2:3"]]
var=lambda i,g=G:[(c,m) for c,m in zip(g,V[i])]
CO=[('F:m/C',"C4:1 Ab3:1 F3:1"),('G:7',"D4:1 B3:1 G3:1")]
END=[('C:M',"C4:3")]
L='sarab'
plan=[('Ground, cello and piano',var(0),(50,56),70,L,0),('Variation 1',var(1),(54,60),70,L,0),('Variation 2',var(2),(58,64),70,L,0),('Variation 3, cello sings',var(3),(60,66),70,L,0),
      ('Variation 4, running',var(4),(66,76),72,L,0),('Variation 5, A-flat and D-flat colour',var(5,G5),(72,64),68,L,3),('Variation 6, quiet',var(6),(56,50),66,L,4),
      ('Coda',CO,(50,46),62,L,4),('end, Picardy third',END,(44,44),50,'end',0)]
cl=[x for v in CL for x in v]+["Ab2:3","G2:3","C3:3"]
build(plan,(3,4),solo=('Viola',41),out='rev',solo_vol=92,mscale=0.93,counter=('Cello',42,cl,96),agogic=[1.0,1.03,0.98])
