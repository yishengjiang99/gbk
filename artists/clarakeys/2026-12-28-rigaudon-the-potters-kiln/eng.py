# Shared builder for today's drafts: melody (solo instrument or piano RH) + piano LH/inner voices.
from lib import *
import json, sys
def build(plan, ts, solo=None, out='d', agogic=None, detach=False, solo_vol=None, counter=None, mscale=1.0, bass_boost=1.0, inner_scale=1.0, dyn_depth=12):
    """counter: (name, program, [mel string per bar], vol) second melodic line, e.g. cello"""
    CM=[]; ccC=[(91,0,40)]+([(7,0,counter[3])] if counter else [])
    """plan: [(name, [(chord, mel)], (v0,v1), bpm, lh, rit)]; solo: None or (name, program)"""
    Qn=PPQ; BAR=Qn*ts[0]*4//ts[1]; beats=ts[0] if ts[1]==4 else ts[0]//3
    bl=BAR//beats
    M=[];PN=[];tempos=[];chords=[];sections=[];bar=0
    ccM=[(91,0,40)]+([(7,0,solo_vol)] if solo_vol else []);ccP=[(91,0,42)]
    for name,bars,dyn,bpm,lh,rit in plan:
        n=len(bars); t0=bar*BAR; sections.append({'name':name,'startBar':bar+1,'bars':n})
        for k,(c,txt) in enumerate(bars):
            t=t0+k*BAR; x=k/max(1,n-1)
            lv=int(dyn[0]+(dyn[1]-dyn[0])*x)
            b=bpm-(rit*(k-n+3) if k>=n-2 else 0)
            if agogic:
                for j,f in enumerate(agogic): tempos.append((t+j*bl,round(b*f,1)))
            else: tempos.append((t,b))
            chords.append((t,t+BAR,c))
            ph=((k%4)*BAR)/(4*BAR)  # 4-bar arch
            arch=lambda tt,lv=lv,t=t: int(lv+10+dyn_depth*(lambda y: y/0.6 if y<0.6 else (1-y)/0.4)((((tt-t0)%(4*BAR))/(4*BAR))))
            ns,te=mel(txt,t,Qn,arch); assert te==t+BAR,(name,k,te-t)
            for q in ns: q[3]=int(q[3]*mscale)
            if counter:
                cn,ce=mel(counter[2][bar+k],t,Qn,lambda tt,lv=lv:lv+2); assert ce==t+BAR,('counter',bar+k,ce-t)
                for q in cn: q[1]=int(q[1]/0.95*0.97)
                CM.extend(cn); ccC+=[(11,t,min(127,70+lv//3)),(11,t+BAR//2,min(127,80+lv//3))]
            if solo:
                for q in ns: q[1]=int(q[1]/0.95*0.97)
                if detach=='all' or (detach and (lh[0] if isinstance(lh,tuple) else lh)=='gav'):
                    for q in ns:
                        if q[1]<=(Qn//2 if detach=='all' else Qn): q[1]=int(q[1]*0.6)
                M.extend(ns); ccM+=[(11,t,min(127,72+lv//3)),(11,t+BAR//2,min(127,84+lv//3)),(11,t+BAR-60,min(127,74+lv//3))]
            else:
                M.extend(ns)
            P,bs=chord(c)
            g=[y for y in range(36,48) if y%12==bs][0]
            mt=[q[2] for q in ns]; top=(min(mt)-3) if mt else 72
            lo,hi,clip=50,72,True
            if isinstance(lh,tuple): lh,lo,hi=lh; clip=False
            ccP+=[(64,max(0,t-10),0)]+([] if lh=='gav' else [(64,t+30,100)])
            if lh=='end':
                PN.append([t,BAR*2,g-12,lv]); PN.append([t,BAR*2,g,lv-4])
                arp=[y for y in (range(50,min(top,79)+1) if clip else range(lo,hi+1)) if y%12 in P]
                for i,y in enumerate(arp): PN.append([t+i*80,BAR*2-i*80,y,lv-8+i])
                continue
            tones=[y for y in range(50,min(top,72)+1) if y%12 in P][-3:]
            if len(tones)<3: tones=[y for y in range(40,max(top,52)+1) if y%12 in P][-3:]
            if not clip: tones=[y for y in range(lo,hi+1) if y%12 in P][-3:]
            if lh=='maz':   # bass on 1, chord on 2 (accented) and 3
                PN.append([t,bl-30,g,lv+2])
                for j,a in ((1,6),(2,-4)):
                    for y in tones: PN.append([t+j*bl,int(bl*0.7),y,lv-12+a])
            elif lh=='maz2':  # fuller: bass octave on 1, accented chord on 2, light staccato 3
                PN.append([t,bl-30,g,lv+4]); PN.append([t,bl-30,g-12 if g>=40 else g+12,lv-2])
                for y in tones: PN.append([t+bl,int(bl*0.8),y,lv-4])
                for y in tones[1:]: PN.append([t+2*bl,int(bl*0.4),y,lv-18])
            elif lh=='arp16':  # sixteenth arpeggio over two octaves, up then down
                fig=[g]+[y for y in range(g+1,g+26) if y%12 in P][:4]
                fig=fig+fig[-2:0:-1]
                for j in range(BAR//(Qn//4)):
                    y=fig[j%len(fig)]
                    PN.append([t+j*Qn//4,int(Qn/4*2.2),y,lv-14+(8 if j%8==0 else 0)])
            elif lh=='gav':  # gavotte: bass octave 1, light chord 2, fifth 3, light chord 4
                PN.append([t,bl-40,g,lv+2]); PN.append([t,bl-40,g-12 if g>=40 else g+12,lv-6])
                f5=[y for y in range(g+1,g+12) if y%12==(P[0]+7)%12] if (P[0]+7)%12 in P else [g+12]
                PN.append([t+2*bl,bl-40,f5[0] if f5 else g,lv-4])
                for j in (1,3):
                    for y in tones: PN.append([t+j*bl,int(bl*0.42),y,lv-14+(2 if j==1 else 0)])
            elif lh=='musette':  # drone on bass and fifth, legato chords on 2 and 4
                PN.append([t,BAR-30,g,lv-4]); PN.append([t,BAR-30,g+7,lv-10])
                for j in (1,3):
                    for y in tones: PN.append([t+j*bl,int(bl*0.85),y,lv-16])
            elif lh=='sicil':  # 6/8: bass, two light eighths; fifth, two light eighths
                e=bl//3
                PN.append([t,bl-30,g,lv]); PN.append([t+bl,bl-30,g+7 if (g+7)%12 in P else g+12,lv-6])
                for j in (1,2,4,5):
                    for y in tones[1:]: PN.append([t+j*e,int(e*0.9),y,lv-16+(2 if j in (1,4) else 0)])
            elif lh=='sicil2':  # 6/8 fuller: bass octave held each beat (fifth on beat 2), light inner eighths
                e=bl//3; f5=g+7 if (g+7)%12 in P else g+12; lo8=lambda y: y-12 if y>=40 else y+12
                for j,y in ((0,g),(1,f5 if f5<48 else g)):
                    PN.append([t+j*bl,bl-20,y,lv+4-4*j]); PN.append([t+j*bl,bl-20,lo8(y),lv-2-4*j])
                for j in (1,2,4,5):
                    for y in tones[1:]: PN.append([t+j*e,int(e*0.9),y,lv-18+(2 if j in (1,4) else 0)])
            elif lh=='sicil3':  # 6/8 climax: deep held low bass octave, fifth octave on beat 2, flowing arpeggiated tenor wave
                e=bl//3; f5=g+7 if (g+7)%12 in P else g+12; lo8=lambda y: y-12 if y>=40 else y+12
                PN.append([t,BAR-30,g,lv+12]); PN.append([t,BAR-30,lo8(g),lv+8])
                f5n=f5 if f5<48 else g
                PN.append([t+bl,bl-20,f5n,lv+5]); PN.append([t+bl,bl-20,lo8(f5n),lv+1])
                for j,k in ((1,0),(2,1),(3,2),(4,1),(5,2)):
                    PN.append([t+j*e,int(e*1.35),tones[k],lv-19+(3 if j==3 else (2 if j==1 else 0))])
            elif lh=='sicilL':  # 6/8 opening, low-grounded: bass held through the whole bar (no extra octave restrike), fifth on beat 2, light inner eighths
                e=bl//3; f5=g+7 if (g+7)%12 in P else g+12
                PN.append([t,BAR-30,g,lv+1])
                PN.append([t+bl,bl-30,f5,lv-6])
                for j in (1,2,4,5):
                    for y in tones[1:]: PN.append([t+j*e,int(e*0.9),y,lv-16+(2 if j in (1,4) else 0)])
            elif lh=='end2':  # closing chord: low bass octave rings for two bars, upper chord rolled gently above it (no bass retrigger)
                PN.append([t,BAR*2,g-12,lv+2]); PN.append([t,BAR*2,g,lv-2])
                arp=[y for y in range(max(lo,g+1),hi+1) if y%12 in P]
                for i,y in enumerate(arp): PN.append([t+(i+1)*80,BAR*2-(i+1)*80,y,lv-8+i])
                continue
            elif lh=='past':  # 6/8 pastorale: low open fifth held as a drone, rocking tenor eighths
                e=bl//3; f5=g+7 if (g+7)%12 in P else g+12
                PN.append([t,BAR-30,g,lv+2]); PN.append([t,BAR-30,f5,lv-8])
                if g>=40: PN.append([t,BAR-30,g-12,lv-4])
                for j,k in ((1,0),(2,1),(3,2),(4,1),(5,0)):
                    PN.append([t+j*e,int(e*1.4),tones[k],lv-17+(3 if j==3 else 0)])
            elif lh=='humo':  # humoresque, fuller: held low octave on 1, fifth octave on 3, light tenor chords off the beat
                e=Qn//2; f5=g+7 if (g+7)%12 in P else g+12
                for j,y in ((0,g),(2*bl,f5 if f5<50 else g)):
                    PN.append([t+j,2*bl-30,y,lv+12-(3 if j else 0)]); PN.append([t+j,2*bl-30,y-12 if y>=40 else y+12,lv+10-(3 if j else 0)])
                for j in range(1,BAR//e,2):
                    for y in tones: PN.append([t+j*e,int(e*0.55),y,lv-10+(2 if j in (1,5) else 0)])
            elif lh=='stacc8':  # humoresque oom-pah with low octave on 1 and fifth on 2
                e=Qn//2; f5=g+7 if (g+7)%12 in P else g+12
                for j in range(BAR//e):
                    if j%2==0:
                        y=g if j%4==0 else f5
                        PN.append([t+j*e,int(e*0.7),y,lv-(0 if j==0 else 6)])
                        if j%4==0: PN.append([t+j*e,int(e*0.7),g-12 if g>=40 else g+12,lv-4])
                    else:
                        for y in tones[1:]: PN.append([t+j*e,int(e*0.45),y,lv-16])
            elif lh=='stacc':  # scherzo oom-pah: bass / chord / fifth / chord in eighths
                e=Qn//2
                for j in range(BAR//e):
                    if j%2==0:
                        y=g if j%4==0 else (g+7 if (g+7)%12 in P else g+12)
                        PN.append([t+j*e,int(e*0.6),y,lv-(0 if j==0 else 6)])
                    else:
                        for y in tones[1:]: PN.append([t+j*e,int(e*0.45),y,lv-16])
            elif lh=='barc':  # 12/8 barcarolle: low note on each beat, two rocking chord eighths
                e=Qn//2; f5=g+7 if (g+7)%12 in P else g+12
                for j in range(beats):
                    low=[g,f5,g+12,f5][j%4]
                    PN.append([t+j*bl,bl+e,low,lv-(0 if j==0 else 7)])
                    pr=(tones[1],tones[2]) if j%2==0 else (tones[2],tones[0]+12 if tones[0]+12<min(mt or [99])-2 else tones[1])
                    for k,y in ((1,pr[0]),(2,pr[1])): PN.append([t+j*bl+k*e,int(e*1.5),y,lv-17+(2 if k==1 else 0)])
            elif lh=='broken8':
                PN.append([t,BAR-40,g,lv+2])
                pat=[0,1,2,1,0,1,2,1]
                for j in range(1,BAR//(Qn//2)):
                    PN.append([t+j*Qn//2,int(Qn/2*1.6),tones[pat[j%8]],lv-14+(2 if j%2==0 else 0)])
            elif lh=='ser':  # serenade: low octave on 1, fifth octave on 3, tenor broken eighths between
                f5=g+7 if (g+7)%12 in P else g+12
                f5=f5 if f5<50 else g
                PN.append([t,2*bl-30,g,lv+10]); PN.append([t,BAR-40,g-12 if g>=40 else g+12,lv+6])
                PN.append([t+2*bl,2*bl-30,f5,lv+6]); PN.append([t+2*bl,2*bl-30,f5-12 if f5>=40 else f5+12,lv+2])
                pat=[0,1,2,1,0,1,2,1]
                for j in range(1,BAR//(Qn//2)):
                    if j==4: continue
                    PN.append([t+j*Qn//2,int(Qn/2*1.6),tones[pat[j%8]],lv-16+(2 if j%2==0 else 0)])
            elif lh=='broken8o2':  # like broken8o with heavier low octave and softer tenor
                PN.append([t,BAR-40,g,lv+9]); PN.append([t,BAR-40,g-12 if g>=40 else g+12,lv+5])
                pat=[0,1,2,1,0,1,2,1]
                for j in range(1,BAR//(Qn//2)):
                    PN.append([t+j*Qn//2,int(Qn/2*1.6),tones[pat[j%8]],lv-15+(2 if j%2==0 else 0)])
            elif lh=='broken8o':  # held low bass octave, tenor broken eighths starting off the beat
                PN.append([t,BAR-40,g,lv+4]); PN.append([t,BAR-40,g-12 if g>=40 else g+12,lv-2])
                pat=[0,1,2,1,0,1,2,1]
                for j in range(1,BAR//(Qn//2)):
                    PN.append([t+j*Qn//2,int(Qn/2*1.6),tones[pat[j%8]],lv-16+(2 if j%2==0 else 0)])
            elif lh=='sarab':  # sarabande: low bass octave held, chord leaning on beat 2, tenor fifth on 3
                PN.append([t,BAR-30,g,lv+2]); PN.append([t,BAR-30,g-12 if g>=40 else g+12,lv-6])
                for y in tones: PN.append([t+bl,2*bl-30,y,lv-6])
                f5=g+7 if (g+7)%12 in P else g+12
                PN.append([t+2*bl,bl-30,f5,lv-14])
            elif lh=='pav':  # pavane: low bass octave, tenor chord in half notes, bass fifth on 3
                f5=g+7 if (g+7)%12 in P else g+12
                PN.append([t,2*bl-30,g,lv+4]); PN.append([t,BAR-30,g-12 if g>=40 else g+12,lv-2])
                PN.append([t+2*bl,2*bl-30,f5 if f5<50 else g,lv-4])
                for j in (0,2):
                    for y in tones: PN.append([t+j*bl+40,2*bl-60,y,lv-14+(2 if j==0 else 0)])
            elif lh=='pav2':  # pavane, heavier: low bass octave held, bass fifth on 3, soft tenor chords
                f5=g+7 if (g+7)%12 in P else g+12
                PN.append([t,2*bl-30,g,lv+10]); PN.append([t,BAR-30,g-12 if g>=40 else g+12,lv+6])
                PN.append([t+2*bl,2*bl-30,f5 if f5<50 else g,lv+4]); PN.append([t+2*bl,2*bl-30,(f5 if f5<50 else g)-12,lv])
                for j in (0,2):
                    for y in tones: PN.append([t+j*bl+40,2*bl-60,y,lv-19+(2 if j==0 else 0)])
            elif lh=='polo':  # polonaise: low octave on 1 (and bass on 3), chords in 8th-16th-16th-8ths
                e=Qn//2; s=Qn//4
                B8=globals().get('POLO_BASS',8); C8=globals().get('POLO_CHORD',0)
                PN.append([t,e-20,g,lv+B8]); PN.append([t,e-20,g-12 if g>=40 else g+12,lv+B8-4])
                PN.append([t+4*e,e-20,g,lv+B8-8]); PN.append([t+4*e,e-20,g-12 if g>=40 else g+12,lv+B8-12])
                for off,d,a in ((e,s,-8),(e+s,s,-12),(2*e,e,-6),(3*e,e,-13),(4*e,e,-9),(5*e,e,-13)):
                    a+=C8
                    for y in tones: PN.append([t+off,int(d*0.75),y,lv+a])
            elif lh=='land':  # 3/4 landler: low bass octave on 1, light chords on 2 and 3 (alt. fifth on bar 2 of pair)
                f5=g+7 if (g+7)%12 in P else g+12; b1=g if (t//BAR)%2==0 else (f5 if f5<50 else g)
                PN.append([t,bl*2-30,b1,lv+8]); PN.append([t,bl*2-30,b1-12 if b1>=40 else b1+12,lv+4])
                for j,a in ((1,-12),(2,-16)):
                    for y in tones: PN.append([t+j*bl,int(bl*0.55),y,lv+a])
            elif lh=='aria':  # 3/4 aria: low bass octave held through the bar, bass fifth on beat 2, soft tenor broken eighths
                e=bl//2; f5=g+7 if (g+7)%12 in P else g+12; f5=f5 if f5<50 else g
                PN.append([t,BAR-30,g,lv+12]); PN.append([t,BAR-30,g-12 if g>=40 else g+12,lv+10])
                PN.append([t+bl,2*bl-30,f5,lv+1])
                for j,k in ((1,0),(2,1),(3,2),(4,1),(5,0)):
                    PN.append([t+j*e,int(e*1.5),tones[k],lv-19+(2 if j==3 else 0)])
            elif lh=='ball':  # 6/8 ballade: low bass octave held through the bar, fifth on beat 2, soft rocking tenor eighths
                e=bl//3; f5=g+7 if (g+7)%12 in P else g+12; f5=f5 if f5<50 else g
                PN.append([t,BAR-30,g,lv+12]); PN.append([t,BAR-30,g-12 if g>=40 else g+12,lv+10])
                PN.append([t+bl,bl-20,f5,lv+2])
                for j,k in ((1,0),(2,1),(4,2),(5,1)):
                    PN.append([t+j*e,int(e*1.3),tones[k],lv-20+(2 if j in (1,4) else 0)])
            elif lh=='chorale':
                PN.append([t,BAR-30,g,lv]); PN.append([t,BAR-30,g-12 if g>=40 else g+12,lv-6])
                for y in tones: PN.append([t+Qn//4,BAR-Qn//4-30,y,lv-12])
            elif lh=='rig':  # rigaudon: full-bar sustained deep low root + dancing beat 1/3 bass, crisp chords on 2 & 4
                f5=g+7 if (g+7)%12 in P else g+12; f5=f5 if f5<50 else g
                b3=f5 if (t//BAR)%2==1 else g
                lo_g=g-12 if g>=40 else g+12
                PN.append([t,BAR-30,lo_g,lv+13])
                PN.append([t,2*bl-40,g,lv+15])
                PN.append([t+2*bl,2*bl-40,b3,lv+9])
                if b3!=g:
                    lo_b3=b3-12 if b3>=40 else b3+12
                    if lo_b3!=lo_g: PN.append([t+2*bl,2*bl-40,lo_b3,lv+5])
                for j,a in ((1,-20),(3,-23)):
                    for y in tones[1:]: PN.append([t+j*bl,int(bl*0.42),y,lv+a])
            elif lh=='rig_b':  # rigaudon B: sustained deep bass octave + walking fifth on 3, light dance chords on 2 & 4
                f5=g+7 if (g+7)%12 in P else g+12; f5=f5 if f5<50 else g
                lo_g=g-12 if g>=40 else g+12
                PN.append([t,BAR-30,lo_g,lv+13])
                PN.append([t,2*bl-40,g,lv+14])
                PN.append([t+2*bl,2*bl-40,f5,lv+8])
                for j,a in ((1,-18),(3,-21)):
                    for y in tones: PN.append([t+j*bl,int(bl*0.48),y,lv+a])
            elif lh=='musette2':  # deep musette drone: full-bar low octave + open fifth, soft legato tenor chords on 2 & 4
                lo_g=g-12 if g>=40 else g+12
                PN.append([t,BAR-30,lo_g,lv+12]); PN.append([t,BAR-30,g,lv+10])
                PN.append([t,BAR-30,g+7 if g+7<52 else g,lv-4])
                for j in (1,3):
                    for y in tones: PN.append([t+j*bl,int(bl*0.85),y,lv-20])
            elif lh=='chorale2':  # rich coda chorale: deep low octave held full bar, warm soft tenor chord
                lo_g=g-12 if g>=40 else g+12
                PN.append([t,BAR-30,g,lv+11]); PN.append([t,BAR-30,lo_g,lv+9])
                for y in tones: PN.append([t+Qn//4,BAR-Qn//4-30,y,lv-16])
            elif lh=='bour':  # bourree: low bass octave held on beats 1 and 3 (walking fifth on 3 in odd bars), short tenor chords on 2 and 4
                f5=g+7 if (g+7)%12 in P else g+12; f5=f5 if f5<50 else g
                b3=f5 if (t//BAR)%2==1 else g
                for j,y,a in ((0,g,14),(2,b3,8)):
                    PN.append([t+j*bl,2*bl-60,y,lv+a]); PN.append([t+j*bl,2*bl-60,y-12 if y>=40 else y+12,lv+a-4])
                for j in (1,3):
                    for y in tones[1:]: PN.append([t+j*bl,int(bl*0.45),y,lv-20])
            elif lh=='cav':  # cavatina 4/4: low bass octave held through the bar, fifth octave on beat 3, soft tenor quarters
                f5=g+7 if (g+7)%12 in P else g+12; f5=f5 if f5<50 else g
                PN.append([t,BAR-30,g,lv+14]); PN.append([t,BAR-30,g-12 if g>=40 else g+12,lv+11])
                PN.append([t+2*bl,2*bl-30,f5,lv+4]); PN.append([t+2*bl,2*bl-30,f5-12 if f5>=40 else f5+12,lv+1])
                pat=[0,1,2,1]
                for j in range(1,4):
                    PN.append([t+j*bl,int(bl*0.9),tones[pat[j]],lv-20])
            elif lh=='bag2':  # bagatelle 2/4: low bass octave on beat 1 (fifth on alternate bars), light tenor eighth chords
                e=bl//2; f5=g+7 if (g+7)%12 in P else g+12; b1=g if (t//BAR)%2==0 else (f5 if f5<50 else g)
                PN.append([t,bl-30,b1,lv+14]); PN.append([t,bl-30,b1-12 if b1>=40 else b1+12,lv+11])
                for j in (2,3):
                    for y in tones[1:]: PN.append([t+j*e,int(e*0.6),y,lv-20])
            elif lh=='hab':  # 2/4 habanera: low bass octave on 1, low fifth octave on 2 (dotted feel), soft low tenor chord on the off-beat eighths
                e=bl//2; f5=g+7 if (g+7)%12 in P else g+12; f5=f5 if f5<50 else g
                for j,y,a in ((0,g,13),(bl,f5,7)):
                    while y>=45: y-=12          # keep the bass voice itself below A2
                    PN.append([t+j,bl-40,y,lv+a]); PN.append([t+j,bl-40,y+12,lv+a-6])
                lt=[y for y in range(43,51) if y%12 in P][-2:]
                for j in (1,3):
                    for y in lt: PN.append([t+j*e,int(e*0.6),y,lv-20])
            if not solo:  # inner voice under strong-beat melody notes
                for q in ns:
                    if (q[0]-t)%bl==0 and q[1]>=Qn*0.9:
                        under=[y for y in range(q[2]-9,q[2]-2) if y%12 in P and y>tones[-1]]
                        for y in under[-1:]: PN.append([q[0]+15,q[1]-30,y,q[3]-22])
        bar+=n
    ccP+=[(64,bar*BAR+BAR,0)]
    for q in PN:  # balance the low end: louder bass below C3, softer inner/tenor piano voices
        if q[2]<48: q[3]=min(120,int(q[3]*bass_boost))
        else: q[3]=int(q[3]*inner_scale)
    for arr in (PN,M,CM):
        last={}
        for nn in sorted(arr,key=lambda q:(q[2],q[0])):
            q=last.get(nn[2])
            if q and nn[0]<q[0]+q[1]: q[1]=max(30,nn[0]-q[0]-10)
            last[nn[2]]=nn
    if solo:
        tr=[{'name':solo[0],'program':solo[1],'notes':sorted(M),'ccs':ccM,'role':'melody','pan':54},
            {'name':'Piano','program':0,'notes':sorted(PN),'ccs':ccP,'role':'accompaniment','pan':70}]
        if counter: tr.insert(1,{'name':counter[0],'program':counter[1],'notes':sorted(CM),'ccs':ccC,'role':'melody','pan':80})
    else:
        tr=[{'name':'Piano','program':0,'notes':sorted(M+PN),'ccs':ccP,'role':'melody','pan':64}]
    tm={};[tm.__setitem__(a,b) for a,b in tempos]
    S={'ts':tuple(ts),'tempos':sorted(tm.items()),'tracks':tr}
    json.dump({'S':S,'chords':chords,'sections':sections,'mel':sorted(M),'acc':sorted(PN),'ctr':sorted(CM)},open(out+'.json','w'))
    L=to_midi(S,out+'.mid'); print(out,'len %.1fs bars %d'%(L,bar))
    for r in check(S,chords,[solo[0] if solo else 'Piano']):
        if 'NCT' in r and not solo: continue
        print(r)
    if solo is None:  # NCT check on melody only
        T={'name':'Mel','notes':M}; S2=dict(S,tracks=[T])
        for r in check(S2,chords,['Mel'])[1:]: print(r)
    import os, uuid
    P = project(S, 'prj_' + uuid.uuid5(uuid.NAMESPACE_DNS, out).hex[:16], os.path.basename(out), '', '', sections)
    out_dir = os.path.dirname(out) or '.'
    os.makedirs(out_dir, exist_ok=True)
    json.dump(P, open(os.path.join(out_dir, 'project.json'), 'w'))
