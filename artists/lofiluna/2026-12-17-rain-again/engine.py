S=D[DR]
for r in range(1,REV+1): S.update(REVS.get((DR,r),{}))
random.seed(S['seed']+REV)
SW=S['sw'];C=S['C'];SEC=S['sections'];LAST=SEC[-1][1]+SEC[-1][2]-1
RV=S.get('rev',{})
def sec(b):
  for n,s,l in SEC:
    if s<=b<s+l:return n,s
  return SEC[-1][0],SEC[-1][1]
def chord(b):
  s,st=sec(b)
  if s=="Intro": return S['intro'][b-st]
  if s=="Outro": return S['outro'][b-st]
  if s=="B": return S['B'][(b-st)%len(S['B'])]
  return S['A'][(b-st)%len(S['A'])]
tr={k:[] for k in("comp","pad","bass","lead","drums","ctr")}
def add(k,bar,tick,dur,p,v,swing=True):
  t=int(tick)
  if sec(bar)[0]=="B": v+=S.get('Blead',0) if k=="lead" else S.get('Bvel',0)
  v+=RV.get("v_"+k,0)
  if swing and t%240==120: t+=SW
  tr[k].append(dict(tick=(bar-1)*BAR+t,duration=max(20,int(dur)),pitch=int(p),velocity=max(1,min(127,int(v)))))
E=lambda s,d:S.get(s,d)
# ---------------- pad ----------------
for b in range(1,LAST+1):
  s,_=sec(b);_,vo=C[chord(b)]
  v={"Intro":56,"Outro":54,"B":52}.get(s,44)+RV.get('pad',0)
  for p in vo[1:]: add("pad",b,0,BAR-40 if b<LAST else 1800,p,v,False)
# ---------------- comp ----------------
def strum(b,t,notes,v,gap=22,dur=X*6):
  for i,p in enumerate(notes): add("comp",b,t+i*gap,dur-i*gap,p,v-i*2,False)
for b in range(1,LAST+1):
  s,st=sec(b);root,vo=C[chord(b)];base={"Intro":66,"B":70,"Outro":62}.get(s,66)+RV.get('comp',0)
  low=root+12 if root+12<vo[0]-2 else root
  if S.get('nolow'): low=vo[0]
  if b==LAST or s=="Outro":
    strum(b,0,[low]+vo,base-4,40,X*14 if b<LAST else 1750);continue
  if S['comp']=='strum':
    strum(b,0,[low]+vo,base+random.randint(-3,3))
    strum(b,6*X+SW,vo[1:],base-12+random.randint(-3,3),18,X*3)
    if (b-st)%2==1: strum(b,10*X,vo[1:],base-16,16,X*2)
    if s=="B" and (b-st)%4==3: strum(b,14*X+SW,vo[2:],base-14,14,X*1.5)
  elif S['comp']=='keys':
    v0=base+random.randint(-3,3)
    strum(b,0,[low]+vo,v0,8,X*7)
    strum(b,7*X+SW,vo,v0-10,6,X*4)
    if (b-st)%4==3: strum(b,14*X+SW,vo[1:],v0-14,6,X*1.5)
  elif S['comp']=='arp':
    pat=[vo[0],vo[1],vo[2],vo[3],vo[3]+12,vo[3],vo[2],vo[1]]
    if s=="B": pat=[vo[0],vo[2],vo[1],vo[3],vo[2]+12,vo[3]+12,vo[2],vo[3]]
    add("comp",b,0,X*8,low,base-8,False)
    for i,p in enumerate(pat): add("comp",b,i*240,X*3,p,base-6-(i%2)*8+random.randint(-3,3))
  elif S['comp']=='pulse':
    v0=base+random.randint(-3,3)
    strum(b,0,vo,v0,4,X*7.5)
    strum(b,8*X,vo,v0-6,4,X*5.5)
    if (b-st)%4==3: strum(b,14*X+SW,vo[1:],v0-8,4,X*1.6)
  elif S['comp']=='chop':
    for st8 in (2,6,10,14):
      if st8==10 and (b-st)%2==0: continue
      for i,p in enumerate(vo[1:]): add("comp",b,st8*X,90,p,base-4+random.randint(-4,4)-i*2)
    if s=="B" and (b-st)%2==1:
      for i,p in enumerate(vo[1:]): add("comp",b,15*X,70,p,base-14)
# ---------------- bass ----------------
for b in range(1,LAST+1):
  root,_=C[chord(b)];s,st=sec(b);r=root if root>=36 else root+12
  nxt,_=C[chord(min(b+1,LAST))];nx=nxt if nxt>=36 else nxt+12
  ap=nx-1 if abs(nx-1-r)<8 else nx+1
  bv=RV.get('bass',0)
  if b==LAST: add("bass",b,0,1700,r,76+bv,False);continue
  if s=="Intro" and b<S.get("introBass",3): continue
  if s in("Intro","Outro"): add("bass",b,0,X*7,r,74+bv);add("bass",b,8*X,X*6,r+7 if s=="Intro" else r,64+bv);continue
  BS=S.get('bassB',S['bass']) if s=="B" else S['bass']
  if BS=='two':
    add("bass",b,0,X*7,r,86+bv+random.randint(-3,3));add("bass",b,8*X,X*4,r+7 if r+7<52 else r-5,72+bv+random.randint(-3,3))
    if s!="A" or (b-st)>=4: add("bass",b,12*X,X*1.7,r+(3 if 'm' in chord(b) and 'maj' not in chord(b) else 4),62+bv);add("bass",b,14*X,X*1.7,ap,66+bv)
  elif BS=='long':
    add("bass",b,0,X*9,r,84+bv+random.randint(-3,3));add("bass",b,10*X,X*3,r+12 if r<44 else r,62+bv)
    if (b-st)%2==1: add("bass",b,14*X,X*1.6,ap,62+bv)
  elif BS=='walk':
    cn=chord(b);mi=('m' in cn and 'maj' not in cn) or 'dim' in cn
    th=r+(3 if mi else 4);fi=r+(6 if 'dim' in cn or 'b5' in cn else 7)
    if fi>55: fi-=12
    pat=[r,th,fi,ap] if (b-st)%2==0 else [r,fi,r+12 if r+12<=55 else th,ap]
    for i,p in enumerate(pat): add("bass",b,i*4*X,X*3.4,p,(88 if i==0 else 74)+bv+random.randint(-3,3))
  elif BS=='synco':
    add("bass",b,0,X*3,r,90+bv+random.randint(-3,3));add("bass",b,3*X,X*1,r,58+bv)
    add("bass",b,6*X,X*2.5,r+7 if r+7<52 else r-5,76+bv);add("bass",b,10*X,X*1.5,r+12 if r<45 else r,66+bv)
    add("bass",b,12*X,X*1.5,r,72+bv);add("bass",b,14*X,X*1.6,ap,66+bv)
# ---------------- lead ----------------
SC=S['scale']
def degree_pitch(d):
  base=S['tonic'];octv,idx=divmod(d,7)
  tpc=SC[0];pc=SC[idx];off=(pc-tpc)%12
  return base+octv*12+off
def snap(p,ch,strong):
  _,vo=C[ch];root,_=C[ch];cpcs={x%12 for x in vo}|{root%12}
  if strong:
    cand=[q for q in range(p-4,p+5) if q%12 in cpcs]
    return min(cand,key=lambda q:(abs(q-p),q))
  # scale tone not clashing a semitone with a chord tone (unless chord tone)
  if p%12 in cpcs: return p
  bad=any(((p-c)%12) in(1,11) for c in cpcs if (c not in set(SC)))
  if not bad and p%12 in set(SC): return p
  cand=[q for q in range(p-3,p+4) if q%12 in cpcs]
  return min(cand,key=lambda q:(abs(q-p),q))
def phrase(b0,motif,vel,shift=0,octave=0,k="lead"):
  prev=None
  for st,d,deg in motif:
    b=b0+st//16;t=(st%16)*X
    if b>LAST: return
    ch=chord(b);p=degree_pitch(deg+shift)+12*octave
    p=snap(p,ch,(st%8==0) or d>=4)
    vv=vel+(6 if st%16==0 else 0)+random.randint(-4,4)+int(round((deg-2)*S.get('contour',2)))+(5 if d>=6 else 0)-(6 if d<=1 else 0)
    L=tr[k][-1] if tr[k] else None;tk=(b-1)*BAR+t
    if S.get('tieRepeats') and L and L['pitch']==p and 0<=tk-(L['tick']+L['duration'])<=X*2 and tk-L['tick']<=X*8:
      L['duration']=int(tk-L['tick']+d*X*0.92);continue
    add(k,b,t,d*X*0.92,p,vv)
    if S.get("oct") and k=="lead": add("lead",b,t,d*X*0.92,p-12,vv-S["oct"])
def orn(m):
  # upper-neighbour turn on the longest note
  i=max(range(len(m)),key=lambda j:(m[j][1],-j));st,d,g=m[i]
  if d<4: return list(m)
  return m[:i]+[(st,d-3,g),(st+d-3,1,g+1),(st+d-2,2,g)]+m[i+1:]
def fill(m):
  out=[];n=0
  for j,(st,d,g) in enumerate(m):
    nx=m[j+1] if j+1<len(m) else None
    if nx and n<3 and abs(nx[2]-g)>=2 and d>=4 and nx[0]==st+d:
      out+=[(st,d-1,g),(st+d-1,1,g+(1 if nx[2]>g else -1))];n+=1
    else: out.append((st,d,g))
  return out
def disp(m):
  out=[]
  for st,d,g in m:
    if st+2>=64: continue
    if S.get('dispMerge') and out and out[-1][2]==g and out[-1][0]+out[-1][1]==st+2: out[-1]=(out[-1][0],out[-1][1]+d,g);continue
    out.append((st+2,d,g))
  if out: st,d,g=out[-1];out[-1]=(st,max(2,min(d,64-st)),g)
  return out
lv=80+RV.get('lead',0)
TA,TA2,TB=S['themeA'],S['themeA2'],S['themeB']
for n,s,l in SEC:
  if n=="A":
    phrase(s,TA,lv-6);phrase(s+4,TA2,lv-2);phrase(s+8,orn(TA),lv-2);phrase(s+12,S.get('tag',TA2),lv-6)
  if n=="B":
    phrase(s,TB,lv+2);phrase(s+4,S['themeB2'],lv-2);phrase(s+8,S['themeB3'],lv+4);phrase(s+12,fill(S['themeB2']),lv)
  if n=="A2":
    phrase(s,fill(TA),lv);phrase(s+4,orn(TA2),lv);phrase(s+8,disp(TA),lv-4);phrase(s+12,fill(S.get('tag',TA2)),lv-6)
    if 'counter' in S:
      for k4 in range(0,l,4): phrase(s+k4,S['counter'],62,0,0,"ctr")
if 'outroPh' in S: phrase(SEC[-1][1],S['outroPh'],lv-10)
if 'counter' in S and S.get('counterB'):
  for k4 in range(8,16,4): phrase(21+k4,S['counter'],56,0,0,"ctr")
for tb in S.get('teaseBars',[2]): phrase(tb,S['tease'],lv-8)
for i,p in enumerate(S['outroTop']): add("lead",LAST,i*120,1600,p,56,False)
# ---------------- drums ----------------
for b in range(1,LAST+1):
  s,st0=sec(b);dv=RV.get('drums',0);k=b-st0
  if b==LAST: add("drums",b,0,800,36,62);add("drums",b,0,900,(49 if S['drums']!='brush' else 51),40);continue
  if s=="Intro":
    if b<S.get("introDrumsFrom",3): continue
    if b>=3:
      for st in range(0,16,2): add("drums",b,st*X,X*0.3,(51 if S['drums']=='brush' else 42),36+b*3+dv)
    if b>=4: add("drums",b,0,X,36,64+dv);add("drums",b,12*X,X,37,48+dv)
    continue
  if s=="Outro":
    add("drums",b,0,X,36,58+dv)
    for st in range(0,16,4): add("drums",b,st*X,X*0.3,(51 if S['drums']=='brush' else 42),36+dv)
    continue
  sty=S['drums']
  if S.get('a2drop') and s=="A2" and k<2:
    for st in range(0,16,2): add("drums",b,st*X,X*0.3,42,(40 if st%4==0 else 28)+random.randint(-3,3)+dv)
    add("drums",b,0,X,36,58+dv)
    if k==1:
      for st in (13,14,15): add("drums",b,st*X,X*0.4,38,40+st+dv)
    continue
  if sty=='brush':
    for st in range(0,16,2): add("drums",b,st*X,X*0.5,51,(52 if st%4==0 else 40)+random.randint(-4,4)+dv)
    for st in ([0,10] if k%2==0 else [0,7,10]): add("drums",b,st*X,X,36,(80 if st==0 else 62)+random.randint(-3,3)+dv)
    sn=38 if s=="B" else 37
    for st in (4,12): add("drums",b,st*X,X,sn,(60 if sn==38 else 62)+random.randint(-2,2)+dv)
    for st in (3,11): 
      if random.random()<0.35: add("drums",b,st*X,X*0.4,38,22)
    if s=="B": add("drums",b,8*X,X,44,44+dv)
    if s=="B" and S.get('Bshaker'):
      for st in range(16): add("drums",b,st*X,X*0.3,82,(30 if st%4==2 else 20)+random.randint(-3,3))
  elif sty=='rim':
    for st in range(0,16,2): add("drums",b,st*X,X*0.3,42,(46 if st%4==0 else 32)+random.randint(-3,3)+dv)
    for st in range(1,16,2): add("drums",b,st*X,X*0.3,70,22+random.randint(-3,3)+dv)
    for st in ([0,10] if k%2==0 else [0,7,10]): add("drums",b,st*X,X,36,(84 if st==0 else 66)+random.randint(-3,3)+dv)
    sn=38 if s=="B" else 37
    for st in (4,12): add("drums",b,st*X,X,sn,(58 if sn==38 else 64)+random.randint(-2,2)+dv)
    if k%4==3: add("drums",b,14*X,X*0.8,46,36+dv)
  elif sty=='soft':
    for st in range(0,16,(1 if s=="B" else 2)): add("drums",b,st*X,X*0.3,42,(44 if st%4==0 else 30)+random.randint(-3,3)+dv)
    for st in ([0,9] if k%2==0 else [0,6,9]): add("drums",b,st*X,X,36,(76 if st==0 else 60)+random.randint(-3,3)+dv)
    for st in (4,12): add("drums",b,st*X,X,38,56+random.randint(-2,2)+dv)
    if k%4==3: add("drums",b,14*X,X*0.8,46,38+dv)
  elif sty=='boombap':
    for st in range(0,16,2): add("drums",b,st*X,X*0.35,42,(56 if st%4==0 else 40)+random.randint(-4,4)+dv)
    for st in range(1,16,2): add("drums",b,st*X,X*0.3,70,28+random.randint(-3,3)+dv)
    for st in ([0,7,10] if k%2==0 else [0,3,10]): add("drums",b,st*X,X,36,(88 if st==0 else 70)+random.randint(-3,3)+dv)
    for st in (4,12): add("drums",b,st*X,X,38,(80 if s!="A" else 72)+random.randint(-2,2)+dv)
    if random.random()<0.3: add("drums",b,15*X,X*0.4,38,26)
    if k%4==3: add("drums",b,14*X,X*0.8,46,44+dv)
  elif sty=='half':
    for st in range(0,16,2): add("drums",b,st*X,X*0.35,42,(42 if st%4==0 else 28)+random.randint(-3,3)+dv)
    for st in ([0,7] if k%2==0 else [0,3,11]): add("drums",b,st*X,X,36,(84 if st==0 else 66)+random.randint(-3,3)+dv)
    add("drums",b,8*X,X,38,(74 if s=="B" else 68)+random.randint(-2,2)+dv)
    if random.random()<0.5: add("drums",b,14*X,X*0.4,37,30+dv)
    if k%2==1: add("drums",b,14*X,X*0.8,46,34+dv)
  if k%8==7 and s!="A2" or (s=="A2" and k==15):
    for st in (13,14,15): add("drums",b,st*X,X*0.4,38,36+st+dv)
  if k==0 and s in("A","B","A2"): add("drums",b,0,600,(49 if sty!='brush' else 51),44)
# ---------------- cleanup + write ----------------
for kk,N in tr.items():
  by={}
  for n in N: by.setdefault(n["pitch"],[]).append(n)
  keep=[]
  for p,L in by.items():
    L.sort(key=lambda n:n["tick"]);out=[]
    for n in L:
      if out and n["tick"]-out[-1]["tick"]<30: continue
      if out and out[-1]["tick"]+out[-1]["duration"]>n["tick"]: out[-1]["duration"]=max(20,n["tick"]-out[-1]["tick"]-6)
      out.append(n)
    keep+=out
  tr[kk]=sorted(keep,key=lambda n:(n["tick"],n["pitch"]))
  for n in tr[kk]: n["duration"]=min(n["duration"],BAR*2)
OD=f"{DR}{'_r'+str(REV) if REV else ''}";os.makedirs(OD,exist_ok=True)
json.dump(tr,open(OD+"/plan.json","w"))
song=dict(title=S['title'],bpm=S['bpm'],key=S['key'],style=S['style'],fx=S['fx'],
  sections=[dict(name=n,startBar=s,bars=l,energy={"Intro":0.35,"A":0.55,"B":0.75,"A2":0.6,"Outro":0.3}[n]) for n,s,l in SEC],
  tracks=[dict(name=T[0],key=T[1],ch=T[2],prog=T[3],vol=T[4]+RV.get('vol_'+T[1],0),pan=T[5],lp=(T[6] if len(T)>6 else None)) for T in S['tracks']],
  chords={b:chord(b) for b in range(1,LAST+1)},last=LAST)
json.dump(song,open(OD+"/song.json","w"),indent=1)
mf=mido.MidiFile(type=1,ticks_per_beat=Q);t0=mido.MidiTrack();mf.tracks.append(t0)
t0+=[mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(S['bpm'])),mido.MetaMessage('time_signature',numerator=4,denominator=4),mido.MetaMessage('key_signature',key=S['mkey']),mido.MetaMessage('track_name',name=S['title'])]
for a,k,ch,prog,v,pn,*_ in S['tracks']:
  t=mido.MidiTrack();mf.tracks.append(t);t.append(mido.MetaMessage('track_name',name=a))
  t.append(mido.Message('program_change',channel=ch,program=prog));ev=[]
  for n in tr[k]: ev+=[(n["tick"],1,mido.Message('note_on',channel=ch,note=n["pitch"],velocity=n["velocity"])),(n["tick"]+n["duration"],0,mido.Message('note_off',channel=ch,note=n["pitch"]))]
  ev.sort(key=lambda e:(e[0],e[1]));l=0
  for tk,_,m in ev: t.append(m.copy(time=tk-l));l=tk
mf.save(OD+"/song.mid")
print(OD,{k:len(v) for k,v in tr.items()},"len_sec",round(mf.length,2),"maxdur",max(n["duration"] for N in tr.values() for n in N))
