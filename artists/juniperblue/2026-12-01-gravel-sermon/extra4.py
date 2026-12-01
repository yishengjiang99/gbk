# 2026-11-29 grooves: bossa (bass, comp, kit), 12/8 gospel (melody in triplet units, comp, bass, kit), dark funk kit, piano LH roots.
from extra3 import *
NM='C Db D Eb E F Gb G Ab A Bb B'.split()
U=160  # triplet eighth, 12 per bar
S16=120
def lhroots(s,k,vel,lo=36,hi=47,skip_modes=(),beats=(0,)):
  "piano left-hand root (beat 1, optional beat 3) for low-end weight"
  prev=40
  for b,(c,name,mode) in enumerate(s.bars):
    if mode in skip_modes: continue
    for bt in beats:
      r,q=c[0] if (len(c)==1 or bt<2) else c[1]
      p=s.near(prev,[r],lo,hi); prev=p
      s.add(k,b*BAR+bt*Q,Q*1.7,p,vel+s.R.randint(-3,3),3)
# ---------- bossa ----------
def bossabass(s,k,vel,lo=28,hi=45,skip_modes=()):
  prev=38
  for b,(c,name,mode) in enumerate(s.bars):
    if mode in skip_modes: continue
    t0=b*BAR; last=b==len(s.bars)-1
    if last or mode=='final': s.add(k,t0,BAR*1.3,s.near(prev,[c[0][0]],lo,hi-4),vel+6,2); continue
    r,q=c[0]; R=s.near(prev,[r],lo,hi-5)
    if len(c)==2: F=s.near(R,[c[1][0]],lo,hi)
    else: F=s.near(R+7,[(r+7)%12],R-6,R+8)
    for e,l,p,dv in ((0,3,R,6),(3,1,F if len(c)==2 else R,-12),(4,3,F,0),(7,1,F,-12)):
      t=t0+s.et(e); s.add(k,t,(t0+s.et(e+l)-t)*0.9,p,vel+dv+s.R.randint(-3,3),3)
    prev=F
BP=[[(0,2),(3,2),(6,2)],[(2,2),(5,3)]]
def bossacomp(s,k,vel,lo=48,hi=57,modes_vel=None,skip_modes=(),sparse_modes=()):
  low=52
  for b,(c,name,mode) in enumerate(s.bars):
    if mode in skip_modes: continue
    t0=b*BAR; vb=(modes_vel or {}).get(mode,0)
    if b==len(s.bars)-1 or mode=='final':
      v=s.voicing(c[0],low,lo,hi)
      for j,p in enumerate(v): s.add(k,t0+j*30,BAR*1.6,p,vel+vb+2,2)
      continue
    pat=[(0,6)] if mode in sparse_modes and b%2==0 else ([(3,5)] if mode in sparse_modes else BP[b%2])
    for e,l in pat:
      cc=c[0] if (len(c)==1 or e<4) else c[1]
      if e>=5 and b+1<len(s.bars) and len(c)==1 and s.R.random()<.4: cc=s.bars[b+1][0][0]
      v=s.voicing(cc,low,lo,hi); low=v[0]
      t=t0+s.et(e); d=(t0+s.et(e+l)-t)*0.85
      for j,p in enumerate(v): s.add(k,t+j*6,d,p,vel+vb+(4 if e%2 else 0)+s.R.randint(-4,3),3)
def bossakit(s,vel,modes_vel=None,tacet_modes=(),ride_modes=()):
  starts=[x['startBar']-1 for x in s.sections]; E=Q//2
  RIM=[0,3,6,10,12]
  for b,(c,name,mode) in enumerate(s.bars):
    t0=b*BAR; v=vel+(modes_vel or {}).get(mode,0); last=b==len(s.bars)-1
    if mode in tacet_modes: continue
    if last or mode=='final':
      s.add('drums',t0,2000,36,v-4,0); s.add('drums',t0,2000,51,v-16,0); continue
    if b in starts and b>0: s.add('drums',t0,1200,49,v-18,2)
    if mode in ride_modes:
      for e in range(8): s.add('drums',t0+e*E,100,51,v-22+(4 if e%2==0 else -4)+s.R.randint(-3,3),3)
    else:
      for e in range(8): s.add('drums',t0+e*E,E*0.9,38,v-46+(6 if e%2 else 0)+s.R.randint(-3,3),3)  # brush sweep
    for e,dv in ((0,-4),(3,-14),(4,-6),(7,-14)): s.add('drums',t0+e*E,140,36,v+dv+s.R.randint(-3,3),3)
    for bt in(1,3): s.add('drums',t0+bt*Q,80,44,v-26,3)
    for x in RIM:
      if x//8==b%2: s.add('drums',t0+(x%8)*E,80,37,v-14+s.R.randint(-4,4),3)
    nb=b+1
    if nb in starts and nb<len(s.bars):
      for j,e in enumerate((5,6,7)): s.add('drums',t0+e*E,110,[45,43,41][j],v-12+j*4,2)
# ---------- 12/8 (4/4 with triplets, U=160) ----------
def chord12(s,b,u):
  c=s.bars[min(b,len(s.bars)-1)][0]; return c[0] if (len(c)==1 or u<6) else c[1]
def mel12(s,k,b0,M,vel,trans=0,legato=0.92,late=8,hum=5):
  notes,_=M
  for pos,p,l,acc in notes:
    t=b0*BAR+pos*U+late
    v=vel+(6 if acc else 0)+(2 if l>=4 else 0)-(3 if pos%3 else 0)+s.R.randint(-3,3)
    s.add(k,t,l*U*(legato if l<6 else 0.97),p+trans,v,hum)
def harm12(s,k,b0,M,vel,legato=0.9,late=8,lo=36):
  "chord-tone line a 3rd-6th below the melody"
  notes,_=M
  for pos,p,l,acc in notes:
    r,q=chord12(s,b0+int(pos//12),pos%12)
    cts=[(r+x)%12 for x in CT[q][:4]]+[(r+x)%12 for x in TEN[q]]
    h=max([y for y in range(p-9,p-2) if y%12 in cts] or [p-3])
    while h<lo: h+=12
    mel12(s,k,b0,([(pos,h,l,acc)],0),vel,legato=legato,late=late)
def lint12(name,bars,m):
  notes,tot=melody(m); bad=0
  if tot!=len(bars)*12: print(f'{name}: length {tot}, expected {len(bars)*12}')
  for pos,p,l,acc in notes:
    b=int(pos//12); e=pos%12
    if b>=len(bars): print(f'{name}: past end'); continue
    c=bars[b]; r,q=c[0] if (len(c)==1 or e<6) else c[1]
    rel=(p-r)%12; ok=rel in [x%12 for x in CT[q]]+TEN[q]
    if (e%3==0 or l>=3 or acc) and not ok: bad+=1; print(f'  {name} b{b+1} u{e} {NM[p%12]}{p//12-1} over {NM[r]}{q} len {l}')
  print(f'{name}: {len(notes)} notes, {bad} flagged, range {min(n[1] for n in notes)}-{max(n[1] for n in notes)}')
def gospelcomp(s,k,vel,lo=48,hi=57,modes_vel=None,skip_modes=(),sparse_modes=()):
  "triplet churn: chord on each beat, lighter on the 3rd triplet; LH octave root on 1 and 3"
  low=52; prev=40
  for b,(c,name,mode) in enumerate(s.bars):
    if mode in skip_modes: continue
    t0=b*BAR; vb=(modes_vel or {}).get(mode,0)
    if b==len(s.bars)-1 or mode=='final':
      v=s.voicing(c[0],low,lo,hi)
      for j,p in enumerate(v): s.add(k,t0+j*40,BAR*1.8,p,vel+vb+4,2)
      R=s.near(prev,[c[0][0]],31,43); s.add(k,t0,BAR*1.8,R,vel+vb,2); s.add(k,t0,BAR*1.8,R+12,vel+vb-6,2); continue
    us=[0,3,6,9] if mode in sparse_modes else [0,2,3,5,6,8,9,11]
    for u in us:
      cc=chord12(s,b,u)
      if u==11 and b+1<len(s.bars): cc=s.bars[b+1][0][0]
      v=s.voicing(cc,low,lo,hi); low=v[0]
      ln=U*(1.6 if u%3==0 else 0.8)
      dv=(0 if u%3==0 else -12)+(6 if u in(3,9) else 0)
      for j,p in enumerate(v): s.add(k,t0+u*U+j*5,ln,p,vel+vb+dv+s.R.randint(-4,3),3)
    for u in(0,6):
      r,q=chord12(s,b,u); R=s.near(prev,[r],33,45); prev=R
      s.add(k,t0+u*U,U*2.6,R,vel+vb-4,3); s.add(k,t0+u*U,U*2.6,R+12,vel+vb-10,3)
def gospelbass(s,k,vel,lo=28,hi=45,skip_modes=()):
  prev=36
  for b,(c,name,mode) in enumerate(s.bars):
    if mode in skip_modes: continue
    t0=b*BAR; last=b==len(s.bars)-1
    if last or mode=='final': s.add(k,t0,BAR*1.5,s.near(prev,[c[0][0]],lo,40),vel+6,2); continue
    nxt=s.bars[b+1][0][0]
    (r1,q1)=c[0]; (r2,q2)=c[1] if len(c)==2 else c[0]
    R=s.near(prev,[r1],lo,hi-5)
    if len(c)==2: F=s.near(R,[r2],lo,hi-3)
    else: F=s.near(R+7,[(r1+7)%12],R-5,R+8)
    T=s.near(F,[nxt[0]],lo,hi-3); ap=T+(1 if T<F else -1)
    third=s.near(F,[(r2+CT[q2][1])%12],lo,hi)
    ev=[(0,3,R,8),(5,1,R+12 if R+12<=hi+7 else R,-14),(6,3,F,2),(9,2,third if s.R.random()<.5 else F,-6),(11,1,ap,-8)]
    for u,l,p,dv in ev: s.add(k,t0+u*U,l*U*0.9,p,vel+dv+s.R.randint(-3,3),3)
    prev=T
def gospelkit(s,vel,modes_vel=None,tacet_modes=(),light_modes=()):
  starts=[x['startBar']-1 for x in s.sections]
  for b,(c,name,mode) in enumerate(s.bars):
    t0=b*BAR; v=vel+(modes_vel or {}).get(mode,0); last=b==len(s.bars)-1
    if mode in tacet_modes: continue
    if last or mode=='final':
      s.add('drums',t0,2500,36,v,0); s.add('drums',t0,2500,49,v-10,0); s.add('drums',t0,600,41,v-6,0); continue
    if b in starts and b>0: s.add('drums',t0,1500,49,v-10,2)
    light=mode in light_modes
    for u in(0,3,6,9): s.add('drums',t0+u*U,120,51,v-20+s.R.randint(-3,3),3)
    for u in(2,5,8,11):
      if s.R.random()<.8: s.add('drums',t0+u*U,90,51,v-32+s.R.randint(-4,4),3)
    for u,dv in ((0,0),(5,-18),(6,-6),(11,-22)):
      if light and u in(5,11): continue
      s.add('drums',t0+u*U,150,36,v+dv+s.R.randint(-3,3),3)
    for u in(3,9): s.add('drums',t0+u*U,120,38 if not light else 37,v-(4 if not light else 10)+s.R.randint(-3,3),3)
    for u in(3,9): s.add('drums',t0+u*U,80,44,v-28,3)
    if not light:
      for u in(1,4,7,10):
        if s.R.random()<.25: s.add('drums',t0+u*U,70,38,v-40+s.R.randint(-4,4),3)
    nb=b+1
    if nb in starts and nb<len(s.bars):
      for j,(u,p) in enumerate([(6,45),(7,45),(8,43),(9,43),(10,41),(11,41)]): s.add('drums',t0+u*U,110,p,v-14+j*3,2)
# ---------- dark funk kit (8th hats, soft) ----------
def darkfunk(s,vel=80,modes_vel=None,tacet_modes=(),ride_modes=()):
  starts=[x['startBar']-1 for x in s.sections]
  K=[[0,7,10],[0,3,8,10],[0,7,10,14],[0,6,8,11]]
  for b,(c,name,mode) in enumerate(s.bars):
    t0=b*BAR; dv=(modes_vel or {}).get(mode,0); v=vel+dv; last=b==len(s.bars)-1
    if mode in tacet_modes: continue
    if last or mode=='final': s.add('drums',t0,2500,49,v-8,0); s.add('drums',t0,300,36,v,0); s.add('drums',t0,600,41,v-6,0); continue
    if b in starts and b>0: s.add('drums',t0,1500,49,v-12,2)
    for i in K[b%4]: s.add('drums',t0+i*S16,140,36,v-(0 if i in(0,10) else 8),3)
    for i in(4,12): s.add('drums',t0+i*S16,120,38,v-4+s.R.randint(-3,3),3)
    for i in(7,9,15):
      if s.R.random()<.5: s.add('drums',t0+i*S16,60,38,v-40+s.R.randint(-5,5),3)
    cym=51 if mode in ride_modes else 42
    for i in range(0,16,2): s.add('drums',t0+i*S16,60,cym,v-(24 if i%4==0 else 34)+s.R.randint(-4,4),3)
    nb=b+1
    if nb in starts and nb<len(s.bars):
      for j,p in enumerate([38,38,45,45,43,41]): s.add('drums',t0+(10+j)*S16,90,p,v-14+j*3,2)
def riff16(s,k,b0,M,vel,late=0):
  "melody string in 16ths (16 per bar)"
  notes,_=M
  for pos,p,l,acc in notes:
    s.add(k,b0*BAR+pos*S16+late,l*S16*0.88,p,vel+(6 if acc else 0)+s.R.randint(-3,3),2)
