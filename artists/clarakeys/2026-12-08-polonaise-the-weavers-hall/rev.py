# Revision of draft 1: Polonaise in A minor, solo piano, 3/4.
import eng
from eng import *
eng.POLO_BASS=20; eng.POLO_CHORD=4   # heavier low octave and tenor chords
INTRO=[('A:m',"r:3")]
A=[('A:m',"A4:0.5 C5:0.25 B4:0.25 A4:0.5 E4:0.5 A4:0.5 B4:0.5"),('E:7',"C5:1 B4:0.5 G#4:0.25 A4:0.25 B4:1"),('A:m',"C5:0.5 E5:0.25 D5:0.25 C5:0.5 A4:0.5 B4:0.5 C5:0.5"),('D:m',"D5:1.5 C5:0.25 B4:0.25 F4:0.5 A4:0.5"),
   ('F:M',"C5:0.5 A4:0.25 F4:0.25 A4:0.5 C5:0.5 F5:1"),('B:hd7',"D5:0.75 C5:0.25 B4:0.5 A4:0.5 F4:0.5 G#4:0.5"),('E:7',"A4:0.5 B4:0.25 G#4:0.25 E4:1 D5:0.5 B4:0.5"),('A:m',"A4:1 E4:0.5 A4:1 r:0.25 E4:0.25")]
B=[('C:M',"E4:1.5 F4:0.5 G4:1"),('G:7',"F4:1 D4:0.5 E4:0.25 F4:0.25 B3:1"),('A:m',"C4:0.5 E4:0.5 A4:1.5 G4:0.5"),('F:M',"A4:1.5 G4:0.25 F4:0.25 C5:1"),
   ('D:m7',"C5:0.5 D5:0.25 C5:0.25 A4:0.5 F4:0.5 D4:1"),('G:7',"B3:0.5 D4:0.5 F4:0.5 G4:0.5 B4:1"),('F:M7',"A4:1.5 G4:0.25 F4:0.25 E4:0.5 C4:0.5"),('E:7',"B3:0.5 D4:0.25 C4:0.25 B3:0.5 G#3:0.5 B3:0.5 E4:0.5")]
# A': Neapolitan B-flat colour replaces B half-diminished before the cadence
A2=A[:5]+[('Bb:M',"D5:0.75 C5:0.25 Bb4:0.5 A4:0.5 F4:0.5 G#4:0.5"),('E:7',"A4:0.5 B4:0.25 G#4:0.25 E4:1 B3:0.5 D4:0.5"),('A:m',"C4:1 B3:0.5 A3:1 r:0.25 E4:0.25")]
CO=[('D:m/A',"F4:0.5 A4:0.25 G4:0.25 F4:0.5 D4:0.5 F4:1"),('E:7',"E4:0.5 G#4:0.25 F4:0.25 E4:0.5 D4:0.5 B3:1"),('A:m',"C4:0.5 B3:0.25 A3:0.25 E3:0.5 A3:1.5")]
END=[('A:m',"A3:3")]
plan=[('Intro, polonaise rhythm alone',INTRO,(60,62),74,'polo',0),('A, A minor',A,(62,72),74,'polo',0),('B, C major',B,(56,70),72,('polo',43,55),3),("A' with Neapolitan B-flat",A2,(62,72),74,'polo',4),
      ('Coda',CO,(58,50),70,('polo',40,52),5),('end',END,(46,46),54,'end',0)]
build(plan,(3,4),out='rev',mscale=0.85,agogic=[1.0,1.02,0.99])
