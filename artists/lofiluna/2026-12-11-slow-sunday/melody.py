# print lead line per bar with chord. usage: python3 melody.py <dir> [bars]
import sys,json
D=sys.argv[1];P=json.load(open(D+"/plan.json"));S=json.load(open(D+"/song.json"))
N="C C# D Eb E F F# G Ab A Bb B".split()
nm=lambda p:N[p%12]+str(p//12-1)
bars={}
for n in P['lead']: bars.setdefault(n['tick']//1920+1,[]).append(nm(n['pitch']))
for b in range(1,S['last']+1):
  if len(sys.argv)<3 or b<=int(sys.argv[2]): print(b,S['chords'][str(b)].ljust(10)," ".join(bars.get(b,[])))
