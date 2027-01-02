# Shared builder for 2026-12-31 drafts. Bass energy is concentrated in 60-250 Hz.
from lib import *
import json, os, uuid, statistics

SCALES = {
 'Gb major': ('Gb', [0,2,4,5,7,9,11]),
 'F major': ('F', [0,2,4,5,7,9,11]),
 'Ab minor': ('Ab', [0,2,3,5,7,8,10]),
}

def nm(x, flats=True):
    names = ['C','Db','D','Eb','E','F','Gb','G','Ab','A','Bb','B'] if flats else ['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
    return names[x % 12] + str(x // 12 - 1)

def dia(s, steps, scale, alter=None):
    """Diatonic transposition of a melody string. scale = set/list of pitch classes."""
    out=[]
    for tok in s.split():
        n,d=tok.split(':')
        if n=='r' or steps==0:
            out.append(tok); continue
        x=p(n); y=x
        direction=1 if steps>0 else -1
        count=0
        while count<abs(steps):
            y+=direction
            if y%12 in scale: count+=1
        out.append(f'{nm(y)}:{d}')
    return ' '.join(out)

def scale_pcs(root, mode='major'):
    ints=[0,2,4,5,7,9,11] if mode=='major' else [0,2,3,5,7,8,10]
    return {(pc(root)+i)%12 for i in ints}

def trch(c, steps, scale):
    parts=[]
    for one in c.split('|'):
        one=one.strip()
        root,rest=one.split(':')
        if '/' in rest:
            q,b=rest.split('/')
        else: q,b=rest,None
        r=pc(root)
        y=60+r
        z=y
        direction=1 if steps>0 else -1
        k=0
        while k<abs(steps):
            z+=direction
            if z%12 in scale: k+=1
        diff=z-y
        nr=(r+diff)%12
        # recompute quality diatonically from the scale for triads and sevenths
        third=(nr+3)%12 if (nr+3)%12 in scale else (nr+4)%12
        t3=(third-nr)%12
        if t3 not in (3,4): t3=Q[q][1]
        f=[(nr+i)%12 for i in range(6,9)]
        fifth=next((i for i in (7,6,8) if (nr+i)%12 in scale),7)
        sev=next((i for i in (10,11,9) if (nr+i)%12 in scale),10)
        if q in ('7',):
            nq='7' if t3==4 and sev==10 else ('M7' if t3==4 else ('m7' if fifth==7 else 'hd7'))
        elif q in ('m7','M7','hd7'):
            nq='7' if t3==4 and sev==10 else ('M7' if t3==4 else ('m7' if fifth==7 else 'hd7'))
        else:
            nq='M' if t3==4 else ('m' if fifth==7 else 'd')
        name=nm(60+nr)[:-1]
        parts.append(f'{name}:{nq}')
    return ' | '.join(parts)

def section(name, bars, dyn, piano, **kw):
    d=dict(name=name,bars=bars,dyn=dyn,piano=piano)
    d.update(kw)
    return d

def build(plan, ts, bpm, title, key, mood, lead, out, others=(), rit=0.84, bass_extra=0, inner= -30, lead_octave=0, postprocess=None):
    """lead=(name, program); others=[(name, program, key_in_section)].
    Section extra lines are lists aligned to bars. Automatic values: @low, @pulse, @counter, @rest."""
    Qn=PPQ
    beats=ts[0]*4/ts[1]
    BAR=int(Qn*beats)
    tracks={}
    def addtrack(name,program,role,pan):
        tracks[name]={'name':name,'program':program,'notes':[], 'ccs':[(91,0,38)],'role':role,'pan':pan}
    lead_name,lead_prog=lead
    addtrack(lead_name,lead_prog,'melody',54 if others else 60)
    for i,(n,pr,_) in enumerate(others):
        addtrack(n,pr,'countermelody',78)
    addtrack('Piano accompaniment' if not others else 'Piano',0,'accompaniment',68 if others else 64)
    piano_name='Piano accompaniment' if not others else 'Piano'

    sections=[]; tempos=[]; chords=[]; warnings=[]
    bar=0
    total=sum(len(s['bars']) for s in plan)
    near=48

    def pitch_in(pc_,lo):
        return next(y for y in range(lo,lo+12) if y%12==pc_)

    for si,s in enumerate(plan):
        sections.append({'name':s['name'],'startBar':bar+1,'bars':len(s['bars'])})
        nsec=len(s['bars'])
        for k,(c,txt) in enumerate(s['bars']):
            gi=bar+k; t=gi*BAR
            x=k/max(1,nsec-1)
            lv=s['dyn'][0]+(s['dyn'][1]-s['dyn'][0])*x
            tempo=s.get('bpm',bpm)
            if si==len(plan)-1:
                # gradual ritardando through the last section
                tempo=bpm*(1-(1-rit)*(k/max(1,nsec-1)))
            elif k==nsec-1:
                tempo=bpm*0.975
            if 'bar_tempos' in s and s['bar_tempos'][k] is not None:
                tempo=s['bar_tempos'][k]
            tempos.append((t,round(tempo,2)))

            cc=[z.strip() for z in c.split('|')]
            seg=beats/len(cc)
            segments=[]
            for j,ch in enumerate(cc):
                bounds=[0,3,5] if ts==(5,4) and len(cc)==2 else [i*seg for i in range(len(cc)+1)]
                a=t+int(round(bounds[j]*Qn)); b=t+int(round(bounds[j+1]*Qn))
                segments.append((a,b,ch))
                chords.append((a,b,ch))

            def chord_at(tt):
                for a,b,ch in segments:
                    if a<=tt<b: return ch
                return segments[-1][2]

            def vel(tt,offset=0,lv=lv,t=t,k=k,s=s):
                # four-bar phrase arch with metrical accents
                pos=((k%4)*BAR+(tt-t))/(4*BAR)
                arch=pos/0.62 if pos<0.62 else (1-pos)/0.38
                ib=(tt-t)/Qn
                if abs(ib)<0.01: acc=4
                elif ts==(4,4) and abs(ib-2)<0.01: acc=2
                elif ts==(6,8) and abs(ib-1.5)<0.01: acc=2
                elif ts==(5,4) and abs(ib-3)<0.01: acc=2
                elif abs(ib-round(ib))>0.01: acc=-3
                else: acc=0
                return max(20,min(116,int(round(lv-5+17*arch+acc+offset))))

            last=gi==total-1
            def add_line(track, text, offset=0, art=0.94):
                ns,te=mel(text,t,Qn,lambda tt:vel(tt,offset))
                assert te==t+BAR,(title,s['name'],gi+1,track,text,(te-t)/Qn)
                for q in ns:
                    raw=q[1]/0.95
                    q[1]=max(30,int(raw*(1.0 if last else art)))
                    tracks[track]['notes'].append(q)
                return ns

            art=s.get('art',0.95)
            leadnotes=add_line(lead_name,txt,6,art)

            for n,pr,keyname in others:
                line=s.get(keyname)
                if line is None:
                    continue
                if isinstance(line,str):
                    mode=line
                else:
                    assert len(line)==nsec,(title,s['name'],keyname,len(line),nsec)
                    mode=line[k]
                if not mode or mode=='@rest':
                    continue
                if not mode.startswith('@'):
                    add_line(n,mode,s.get('counter_offset',-3),0.96)
                    continue
                lo=s.get('counter_lo',36)
                for j,(a,b,ch) in enumerate(segments):
                    P,bs=chord(ch)
                    dur=(b-a)/Qn
                    root=pitch_in(bs,lo)
                    fifth=pitch_in((P[0]+Q[ch.split(':')[1].split('/')[0]][2])%12,root+1)
                    if fifth-root>9: fifth=root+ (12 if False else 0)
                    def put(off,d,pitch,vo=-5):
                        tracks[n]['notes'].append([a+int(off*Qn),int(d*Qn*(1 if last else .96)),pitch,vel(a+int(off*Qn),vo)])
                    if mode=='@low':
                        put(0,dur,root,-3)
                    elif mode=='@pulse':
                        if dur>=3:
                            h=dur/2
                            put(0,h,root,-3); put(h,dur-h,fifth,-7)
                        else:
                            put(0,dur,root if j%2==0 else fifth,-4)
                    elif mode=='@counter':
                        # smooth stepwise-ish inner line; stay below the lead where possible
                        tones=[y for y in range(s.get('ct_lo',43),s.get('ct_hi',58)+1) if y%12 in P]
                        if ts==(6,8):
                            parts=[1.5,1.5] if dur==3 else [dur]
                        elif ts==(4,4):
                            parts=[2,1,1] if dur==4 and (k%2==1) else ([2,2] if dur==4 else [dur])
                        else:
                            parts=[3,2] if dur==5 else [dur]
                        off=0
                        for z,d in enumerate(parts):
                            tt=a+int(off*Qn)
                            sounding=[q[2] for q in leadnotes if q[0]<=tt<q[0]+q[1]]
                            limit=min(sounding)-3 if sounding else 99
                            cand=[y for y in tones if y<=limit] or tones[:1]
                            # prefer consonant intervals against lead
                            good=[y for y in cand if not sounding or (sounding[0]-y)%12 in (3,4,7,8,9,0,5)]
                            cand=good or cand
                            ranked=sorted(cand,key=lambda y:abs(y-near)+(1.5 if y==near else 0))
                            y=ranked[0]
                            near=y
                            put(off,d,y,-6)
                            off+=d
                    else:
                        raise ValueError(mode)

            pat=s['piano']
            PN=tracks[piano_name]['notes']
            for j,(a,b,ch) in enumerate(segments):
                P,bs=chord(ch)
                dur=(b-a)/Qn
                g=pitch_in(bs,31)  # G1-F#2: deeper piano fundamentals with strong low harmonics
                # upper octave remains mostly inside 60-250 Hz
                gu=g+12
                fifthpc=(P[0]+Q[ch.split(':')[1].split('/')[0]][2])%12
                if fifthpc not in P: fifthpc=P[0]
                f=pitch_in(fifthpc,36)
                if f>50: f-=12
                if f<36: f+=12

                mel_here=[q[2] for q in leadnotes if q[0]<b and q[0]+q[1]>a]
                ceiling=min(62, (min(mel_here)-2) if mel_here else 62)
                floor=s.get('inner_floor',48)
                tones=[y for y in range(floor,max(floor+7,ceiling)+1) if y%12 in P]
                # choose three distinct pitch classes, smooth around previous voicing
                chosen=[]
                for y in tones:
                    if y%12 not in [z%12 for z in chosen]:
                        chosen.append(y)
                # favor a compact middle voicing
                options=[]
                for st in range(41,53):
                    v=[]
                    for y in range(st,st+10):
                        if y%12 in P and y%12 not in [z%12 for z in v]:
                            v.append(y)
                        if len(v)==3: break
                    if len(v)==3 and v[-1]<=max(ceiling,55):
                        center=sum(v)/3
                        options.append((abs(center-s.get('center',48)),v))
                options.sort(key=lambda o:o[0])
                v=options[0][1] if options else chosen[:3]
                if len(v)<3:
                    v=[next(y for y in range(46,58) if y%12==q) for q in P[:3]]
                    v=sorted(v)

                def put(off,d,pitch,vo=0):
                    if off>=dur-1e-6: return
                    d=min(d,dur-off)
                    if d<=0: return
                    base=lv
                    if pitch<48:
                        vv=base*1.62+bass_extra+vo
                    elif pitch<53:
                        vv=base*.62+vo
                    else:
                        vv=base+inner+vo
                    PN.append([a+int(round(off*Qn)),max(30,int(round(d*Qn))),pitch,max(18,min(118,int(round(vv))))])

                if last or pat=='end':
                    put(0,dur,g,0)
                    put(0,dur,gu,-5)
                    for i,y in enumerate(v):
                        put(0.12*(i+1),dur-0.12*(i+1),y,-2+i)
                    continue

                # continuous foundation throughout every bar
                put(0,dur-.04,g,0)
                if pat!='sparse':
                    put(0,dur-.04,gu,-4)
                # Renew the bass halfway through longer chords so the low end does not decay away.
                if dur>=3 and pat not in ('dance','drive','full'):
                    half=1.5 if ts==(6,8) else (3 if ts==(5,4) else dur/2)
                    renew=f if f!=gu else g
                    put(half,dur-half-.04,renew,-8)

                if ts==(6,8):
                    step=.5
                else:
                    step=.5

                if pat=='rock':
                    # quarter-note rocking inner chords / single tones
                    if ts==(6,8):
                        grid=[.5,1,1.5,2,2.5]
                    elif ts==(5,4):
                        grid=[1,2,3,4]
                    else:
                        grid=[1,2,3]
                    grid=[z for z in grid if z<dur]
                    for i,z in enumerate(grid):
                        y=v[[1,2,0,1,2,0][i%6]]
                        put(z,min(1.0,dur-z)*.95,y,0)
                elif pat=='flow':
                    count=int(round(dur/step))
                    order=[0,1,2,1,0,2,1,2,0,1]
                    for i in range(1,count):
                        y=v[order[i%len(order)]]
                        put(i*step,step*1.6,y,2 if i%3==0 else -1)
                elif pat=='broad':
                    # broad legato chordal pulses
                    if ts==(4,4) and dur==4:
                        pulses=[(0,2),(2,2)]
                    elif ts==(6,8) and dur==3:
                        pulses=[(0,1.5),(1.5,1.5)]
                    elif ts==(5,4) and dur==5:
                        pulses=[(0,3),(3,2)]
                    else:
                        pulses=[(0,dur)]
                    for i,(off,d) in enumerate(pulses):
                        for y in v[1:]:
                            put(off+.0,d-.05,y,-1-i)
                elif pat=='dance':
                    if ts==(6,8):
                        for start in ([0,1.5] if dur==3 else [0]):
                            for y in v[1:]:
                                put(start+1, .43,y,1)
                            put(start+.5,.43,v[0],-1)
                    if j==0 and dur==3:
                        put(1.5,1.45,f,-6)
                elif pat=='drive':
                    if ts==(6,8):
                        starts=[0,1.5] if dur==3 else [0]
                        for st in starts:
                            put(st+.5,.45,v[1],0)
                            for y in v[1:]:
                                put(st+1,.45,y,1)
                        if dur==3:
                            put(1.5,1.45,f,-3)
                elif pat=='chorale':
                    for y in v:
                        put(0,dur-.05,y,-3)
                elif pat=='sparse':
                    put(dur/2 if dur>=3 else 0, dur/2 if dur>=3 else dur, v[1], -2)
                    put(0,dur-.04,gu,-10)
                elif pat=='full':
                    count=int(round(dur/step))
                    order=[0,1,2,1,2,0,1,2,1,0]
                    for i in range(1,count):
                        put(i*step,step*1.7,v[order[i%len(order)]],1 if i%2==0 else -1)
                    if dur>=3:
                        half=1.5 if ts==(6,8) else (3 if ts==(5,4) else dur/2)
                        put(half,dur-half-.04,f,-7)
                else:
                    raise ValueError(pat)

            # solo-piano inner countermelody
            if 'innerline' in s:
                line=s['innerline']
                text=line[k]
                if text and text!='@rest':
                    add_line(piano_name,text,-12,.94)

            for tr in tracks.values():
                tr['ccs'].append((11,t,min(127,int(78+lv*.45))))
            tracks[piano_name]['ccs'] += [(64,max(0,t-12),0)]
            for a,b,ch in segments:
                if a!=t:
                    tracks[piano_name]['ccs'].append((64,a-12,0))
                if pat not in ('dance','drive'):
                    tracks[piano_name]['ccs'].append((64,a+20,85))
        bar+=nsec

    tracks[piano_name]['ccs'].append((64,total*BAR,0))

    for tn,tr in tracks.items():
        if tr['role']=='countermelody':
            for q in tr['notes']:
                if q[2]<48: q[3]=min(112,q[3]+16)

    if lead_octave:
        for q in tracks[lead_name]['notes']:
            q[2]+=12*lead_octave

    arr=[]
    for tr in tracks.values():
        # remove duplicate onsets of the same pitch, trim overlaps
        clean={}
        for q in sorted(tr['notes'],key=lambda z:(z[0],z[2])):
            kk=(q[0],q[2])
            if kk in clean:
                clean[kk][1]=max(clean[kk][1],q[1])
                clean[kk][3]=max(clean[kk][3],q[3])
            else:
                clean[kk]=q
        notes=list(clean.values())
        by={}
        for q in sorted(notes,key=lambda z:z[0]):
            if q[2] in by:
                prev=by[q[2]]
                if prev[0]+prev[1]>q[0]:
                    prev[1]=max(1,q[0]-prev[0]-5)
            by[q[2]]=q
        tr['notes']=sorted(notes)
        for t,d,pt,vv in tr['notes']:
            assert 21<=pt<=108,(tr['name'],pt)
            if pt>=72: warnings.append(f"high {tr['name']} {nm(pt)}")
        if tr['notes']: arr.append(tr)

    if postprocess:
        postprocess(tracks, chords)
    S={'ts':tuple(ts),'tempos':tempos,'tracks':arr}
    os.makedirs(os.path.dirname(out),exist_ok=True)
    length=to_midi(S,out+'.mid')
    P=project(S,'prj_'+uuid.uuid5(uuid.NAMESPACE_DNS,title).hex[:16],title,key,mood,sections)
    json.dump(P,open(os.path.join(os.path.dirname(out),'project.json'),'w'))
    json.dump({'S':S,'chords':chords,'sections':sections},open(out+'.json','w'))
    print(f'{title}: {length:.2f}s, {total} bars')
    for tr in arr:
        ps=[q[2] for q in tr['notes']]
        print(f"  {tr['name']}: {len(ps)} notes, {nm(min(ps))}-{nm(max(ps))}, median {nm(int(statistics.median(ps)))}")
    LT=tracks[lead_name]
    for t,d,pt,vv in LT['notes']:
        if (t%BAR) in (0,2*Qn if ts==(4,4) else -1) and d>=Qn*.9:
            for a,b,ch in chords:
                if a<=t<b and pt%12 not in chord(ch)[0]:
                    warnings.append(f'NCT bar {t//BAR+1} beat {(t%BAR)/Qn+1:g}: {nm(pt)} over {ch}')
    for w in warnings: print(' ',w)
    return S
