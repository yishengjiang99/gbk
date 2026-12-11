# per-bar melody lint: prints each bar's notes with chord, flags strong-beat notes outside chord tones+tensions, checks bar lengths
import sys
from jazz import *
NM='C Db D Eb E F Gb G Ab A Bb B'.split()
def pn(p): return f'{NM[p%12]}{p//12-1}'
def mlint(name,bars,m,epb=8):
  out=[]
  for i,seg in enumerate(m.split('|')):
    tot=sum(float(t.split(':')[1]) for t in seg.replace('>',' ').split())
    if abs(tot-epb)>1e-6: out.append(f'  !! bar {i+1}: {tot} units')
  notes,tot=melody(m.replace('|',' ')); bad=0
  barnotes={}
  for pos,p,l,acc in notes:
    b=int(pos//epb); e=pos%epb
    if b>=len(bars): out.append('  !! note past end'); continue
    c=bars[b]; r,q=c[0] if (len(c)==1 or e<epb/2) else c[1]
    rel=(p-r)%12; ok=rel in [x%12 for x in CT[q]]+TEN[q]; sc=rel in SC[q]
    strong=(e%2==0 and epb==8) or l>=epb/4 or acc
    flag=''
    if strong and not ok: flag=' ?scale' if sc else ' ?OUT'; bad+=1
    barnotes.setdefault(b,[]).append(f'{pn(p)}/{l:g}{"^" if acc else ""}{flag}')
  for b in sorted(barnotes):
    cs=' '.join(NM[r]+q for r,q in bars[b])
    print(f'  b{b+1:2d} [{cs:14s}] '+' '.join(barnotes[b]))
  for o in out: print(o)
  print(f'{name}: {len(notes)} notes, {bad} flagged')
