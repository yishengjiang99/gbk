# per-section per-track share of energy, from unnormalised stems (NORM=none)
import sys,json,glob,numpy as np,wave
V=sys.argv[1]; P=json.load(open(f'plan_{V}.json')); bs=P['barSec']
stems={}
for row in P['meta']['mix']:
  k=row[1]; f=glob.glob(f"{P['meta']['slug']}_{V}S{k}.wav")
  if not f: continue
  w=wave.open(f[0]);sr=w.getframerate();stems[k]=(np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).mean(1)/32768,sr)
print('%-16s '%'section'+' '.join('%8s'%k for k in stems))
for s in P['sections']:
  row=[]
  for k,(x,sr) in stems.items():
    a=int((s['startBar']-1)*bs*sr);b=int((s['startBar']-1+s['bars'])*bs*sr);seg=x[a:min(b,len(x))]
    row.append(20*np.log10(np.sqrt((seg**2).mean())+1e-9))
  print('%-16s '%s['name']+' '.join('%8.1f'%r for r in row))
