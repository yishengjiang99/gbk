import json,sys
P=json.load(open(sys.argv[1]));NM='C Db D Eb E F Gb G Ab A Bb B'.split()
for row in P['meta']['mix']:
  k=row[1];N=P['tracks'].get(k,[])
  if not N or k=='drums': continue
  ps=sorted(n['pitch'] for n in N)
  top=[n for n in N if n['pitch']>=84]
  print('%-8s %-11s %s - %s   notes>=C6: %d'%(k,row[0],f"{NM[ps[0]%12]}{ps[0]//12-1}",f"{NM[ps[-1]%12]}{ps[-1]//12-1}",len(top)))
