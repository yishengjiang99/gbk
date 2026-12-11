# sub layer + tone EQ (+presence dip arg 10) + limiter, then master.py. usage: python3 post.py <dir> out.wav [sub_db] [hs_db] [lp_hz] [fade]
import sys,json,subprocess,numpy as np,soundfile as sf
D=sys.argv[1];out=sys.argv[2];sub_db=float(sys.argv[3]) if len(sys.argv)>3 else -14
hs=float(sys.argv[4]) if len(sys.argv)>4 else -3;lp=float(sys.argv[5]) if len(sys.argv)>5 else 11000;fade=sys.argv[6] if len(sys.argv)>6 else "3.5"
x,sr=sf.read(D+"/gbk_raw.wav");S=json.load(open(D+"/song.json"));P=json.load(open(D+"/plan.json"))
if x.ndim==1:x=np.stack([x,x],1)
rms=np.sqrt((x**2).mean());x=x*(0.07/rms)  # rough level
spt=60/S['bpm']/480;sub=np.zeros(len(x))
for n in P['bass']:
  f=440*2**((n['pitch']-69)/12)
  while f>100: f/=2
  i=int(n['tick']*spt*sr);L=int(n['duration']*spt*sr)+int(0.06*sr)
  if i>=len(sub):continue
  L=min(L,len(sub)-i);t=np.arange(L)/sr
  env=np.minimum(1,t/0.012)*np.exp(-t/1.2)*(n['velocity']/100)
  rel=int(0.06*sr);env[-rel:]*=np.linspace(1,0,rel)
  sub[i:i+L]+=np.sin(2*np.pi*f*t)*env
from scipy.signal import butter,sosfilt
sub=sosfilt(butter(4,110/(sr/2),output='sos'),sub)
sub*=10**(sub_db/20)*0.07/ (np.sqrt((sub**2).mean())+1e-9) * 1.0
y=x+sub[:,None]
sf.write('/tmp/_p.wav',y,sr,subtype='FLOAT')
lm=float(sys.argv[7]) if len(sys.argv)>7 else 0
md=float(sys.argv[8]) if len(sys.argv)>8 else 0
pg=float(sys.argv[9]) if len(sys.argv)>9 else 0
pr=float(sys.argv[10]) if len(sys.argv)>10 else 0  # presence dip @2.8k (dB)
af=f"highpass=f=28:p=2,equalizer=f=350:t=q:w=1:g={lm},equalizer=f=1000:t=q:w=1.2:g={md},equalizer=f=2800:t=q:w=0.9:g={pr},treble=g={hs}:f=5000:t=s,lowpass=f={lp}:p=1,volume={pg}dB,alimiter=limit=0.7:attack=5:release=80:level=false"
subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-i","/tmp/_p.wav","-af",af,"-c:a","pcm_f32le","/tmp/_p2.wav"],check=True)
subprocess.run(["python3","master.py","/tmp/_p2.wav",out,fade],check=True)
