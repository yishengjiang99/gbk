# waltz helpers for 2026-12-03: harmony line, piano LH roots.
from waltz import *
def harm3(s,k,b0,M,vel,legato=0.9,late=8,lo=40):
  for pos,p,l,acc in M[0]:
    r,q=s.bars[b0+int(pos//EPB)][0][0]
    cts=[(r+x)%12 for x in CT[q][:4]]+[(r+x)%12 for x in TEN[q]]
    h=max([y for y in range(p-9,p-2) if y%12 in cts] or [p-3])
    while h<lo: h+=12
    s.mel(k,b0,([(pos,h,l,acc)],0),vel,legato=legato,late=late)
def lh3(s,k,vel,lo=36,hi=47,skip=()):
  prev=40
  for b,(c,name,mode) in enumerate(s.bars):
    if mode in skip or b==len(s.bars)-1: continue
    p=s.near(prev,[c[0][0]],lo,hi);prev=p;s.add(k,b*BAR,Q*2.6,p,vel+s.R.randint(-3,3),3)
def guide3(s,k,b0,n,vel,lo=50,hi=60):
  p=(lo+hi)//2
  for b in range(b0,b0+n):
    r,q=s.bars[b][0][0];p=s.near(p,[(r+CT[q][1])%12,(r+CT[q][3])%12],lo,hi);s.add(k,b*BAR+10,BAR*0.95,p,vel,5)
