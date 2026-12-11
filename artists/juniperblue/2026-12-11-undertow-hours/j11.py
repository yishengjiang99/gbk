# 2026-12-11 grooves: ballad brush kit, bolero (bass, comp, percussion), modal helpers.
from extra4 import *
from mlint import mlint
E8=Q//2
def balladkit(s,vel=74,modes_vel=None,tacet_modes=(),ride_modes=()):
  "soft brushes: swish on every beat, taps on 2&4, feathered kick, hh foot; light ride only in ride_modes"
  starts=[x['startBar']-1 for x in s.sections]
  for b,(c,name,mode) in enumerate(s.bars):
    t0=b*BAR; v=vel+(modes_vel or {}).get(mode,0); last=b==len(s.bars)-1
    if mode in tacet_modes: continue
    if last or mode=='final':
      s.add('drums',t0,3000,36,v-12,0); s.add('drums',t0,3000,59,v-26,0); continue
    if b in starts and b>0: s.add('drums',t0,1500,59,v-24,2)
    for bt in range(4):
      s.add('drums',t0+bt*Q,Q*0.95,38,v-40+(3 if bt%2 else 0)+s.R.randint(-3,3),3)   # swish
      if bt in(1,3): s.add('drums',t0+bt*Q+8,120,38,v-22+s.R.randint(-3,3),3)          # tap
      s.add('drums',t0+bt*Q+4,140,36,v-(30 if bt in(0,2) else 40)+s.R.randint(-3,3),3)
    for bt in(1,3): s.add('drums',t0+bt*Q,80,44,v-30,3)
    if mode in ride_modes:
      for bt in range(4):
        s.add('drums',t0+bt*Q,150,59,v-28+s.R.randint(-3,3),3)
        if bt in(1,3): s.add('drums',t0+bt*Q+s.SW,110,59,v-36,3)
    nb=b+1
    if nb in starts and nb<len(s.bars):
      for j,(e,p) in enumerate(((5,45),(6,43),(7,41))): s.add('drums',t0+s.et(e),130,p,v-26+j*4,2)
def balladbass(s,k,vel,lo=28,hi=45,skip_modes=(),walk_modes=()):
  "ballad: half notes root/5th with pickups; walk_modes walk (uses Song.bass logic via temp mode swap)"
  prev=36
  for b,(c,name,mode) in enumerate(s.bars):
    if mode in skip_modes: continue
    t0=b*BAR; last=b==len(s.bars)-1
    if last or mode=='final': s.add(k,t0,BAR*1.8,s.near(prev,[c[0][0]],lo,40),vel+6,2); continue
    nxt=s.bars[b+1][0][0]
    r,q=c[0]; R=s.near(prev,[r],lo,hi-4)
    if len(c)==2: F=s.near(R,[c[1][0]],lo,hi-3)
    else: F=s.near(R+7,[(r+7)%12,(r+CT[q][1])%12],R-5,R+9)
    T=s.near(F,[nxt[0]],lo,hi)
    s.add(k,t0+4,Q*1.85,R,vel+4+s.R.randint(-3,3),3)
    s.add(k,t0+2*Q+4,Q*1.3 if s.R.random()<.5 else Q*1.85,F,vel-4+s.R.randint(-3,3),3)
    if s.R.random()<.5: s.add(k,t0+3*Q+s.SW+4,Q*0.4,T+(1 if T<F else -1),vel-14,3)
    prev=T
# ---------- bolero ----------
def bolerobass(s,k,vel,lo=28,hi=45,skip_modes=()):
  "1 (dotted quarter) . 2& . 3 (quarter) . 4 (approach)"
  prev=36
  for b,(c,name,mode) in enumerate(s.bars):
    if mode in skip_modes: continue
    t0=b*BAR; last=b==len(s.bars)-1
    if last or mode=='final': s.add(k,t0,BAR*1.6,s.near(prev,[c[0][0]],lo,40),vel+6,2); continue
    nxt=s.bars[b+1][0][0]
    r,q=c[0]; R=s.near(prev,[r],lo,hi-4)
    if len(c)==2: F=s.near(R,[c[1][0]],lo,hi-3); F2=F
    else: F=s.near(R+7,[(r+7)%12],R-5,R+8); F2=s.near(F,[(r+CT[q][1])%12,r],lo,hi)
    T=s.near(F2,[nxt[0]],lo,hi); ap=T+(1 if T<F2 else -1) if s.R.random()<.6 else s.near(F2,[(r+7)%12,r],lo,hi)
    for e,l,p,dv in ((0,3,R,6),(3,1,F,-8),(4,2,F2 if len(c)==1 else F,0),(6,2,ap,-6)):
      t=t0+e*E8; s.add(k,t+4,l*E8*0.9,p,vel+dv+s.R.randint(-3,3),3)
    prev=T
def bolerocomp(s,k,vel,lo=50,hi=60,modes_vel=None,skip_modes=(),sparse_modes=()):
  "low block chords on 1, 2&, 3, 4 plus LH root on 1 and fifth on 3; arpeggio bars in sparse modes"
  low=54; prev=40
  for b,(c,name,mode) in enumerate(s.bars):
    if mode in skip_modes: continue
    t0=b*BAR; vb=(modes_vel or {}).get(mode,0)
    if b==len(s.bars)-1 or mode=='final':
      v=s.voicing(c[0],low,lo,hi)
      for j,p in enumerate(v): s.add(k,t0+j*45,BAR*1.8,p,vel+vb+2,2)
      s.add(k,t0,BAR*1.8,s.near(prev,[c[0][0]],33,45),vel+vb,2); continue
    for half in (0,1):
      cc=c[0] if (len(c)==1 or half==0) else c[1]
      r,q=cc; R=s.near(prev,[r] if half==0 or len(c)==2 else [(r+7)%12],33,47); prev=R if half==0 else prev
      s.add(k,t0+half*2*Q,Q*1.7,R,vel+vb-2+s.R.randint(-3,3),3)
    if mode in sparse_modes:
      for e in range(8):
        cc=c[0] if (len(c)==1 or e<4) else c[1]
        v=sorted(s.voicing(cc,low,lo,hi)); low=v[0]
        p=v[[0,1,2,3,2,1,2,3][e]%len(v)]
        s.add(k,t0+e*E8,E8*1.6,p,vel+vb-6+(4 if e in(0,4) else 0)+s.R.randint(-3,3),3)
      continue
    for e,l,dv in ((0,2,-6),(3,1,4),(4,2,-2),(6,2,0)):
      cc=c[0] if (len(c)==1 or e<4) else c[1]
      v=s.voicing(cc,low,lo,hi); low=v[0]
      for j,p in enumerate(v): s.add(k,t0+e*E8+j*6,l*E8*0.8,p,vel+vb+dv+s.R.randint(-4,3),3)
def bolerokit(s,vel,modes_vel=None,tacet_modes=(),light_modes=()):
  "bongo martillo (soft), conga tumbao, cross-stick on 4, soft kick 1 & 3, no hats"
  starts=[x['startBar']-1 for x in s.sections]
  for b,(c,name,mode) in enumerate(s.bars):
    t0=b*BAR; v=vel+(modes_vel or {}).get(mode,0); last=b==len(s.bars)-1
    if mode in tacet_modes: continue
    if last or mode=='final':
      s.add('drums',t0,2000,36,v-6,0); s.add('drums',t0,2000,64,v-8,0); s.add('drums',t0,2500,59,v-26,0); continue
    if b in starts and b>0: s.add('drums',t0,1500,59,v-26,2)
    light=mode in light_modes
    # bongos: eighths, low on downbeats
    for e in range(8):
      p=61 if e in(0,4) else 60
      dv=-18 if e%2==0 else -26
      if light and e%2: continue
      s.add('drums',t0+e*E8,100,p,v+dv+s.R.randint(-4,3),3)
    # conga: slap 2 (mute), open on 4 and 4&
    s.add('drums',t0+Q,100,62,v-14+s.R.randint(-3,3),3)
    s.add('drums',t0+3*Q,140,63,v-8+s.R.randint(-3,3),3)
    s.add('drums',t0+3*Q+E8,140,64,v-6+s.R.randint(-3,3),3)
    # bolero rhythm on cross-stick: 1  2& 3  4 (tresillo-ish), very soft
    for e,dv in ((0,-24),(3,-18),(4,-24),(6,-14)): s.add('drums',t0+e*E8,80,37,v+dv+s.R.randint(-3,3),3)
    for bt,dv in ((0,-8),(2,-14)): s.add('drums',t0+bt*Q,150,36,v+dv+s.R.randint(-3,3),3)
    nb=b+1
    if nb in starts and nb<len(s.bars):
      for j,(e,p) in enumerate(((4,63),(5,63),(6,64),(7,64))): s.add('drums',t0+e*E8,120,p,v-12+j*3,2)
