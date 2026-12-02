# band energy (% of total and dB rel. total) over the whole file. usage: python3 bands.py file.wav
import sys,numpy as np,soundfile as sf
x,sr=sf.read(sys.argv[1]);m=x.mean(1) if x.ndim>1 else x
N=sr*4;F=np.zeros(N//2+1)
for i in range(0,len(m)-N,N//2): F+=np.abs(np.fft.rfft(m[i:i+N]*np.hanning(N)))**2
fr=np.fft.rfftfreq(N,1/sr);tot=F.sum()
B=[("sub20-60",20,60),("bass60-250",60,250),("lowmid250-500",250,500),("mid500-2k",500,2000),("pres2-6k",2000,6000),("air6k+",6000,22050)]
print(sys.argv[1].split('/')[-2] if '/' in sys.argv[1] else sys.argv[1],"  ".join(f"{n} {100*F[(fr>=a)&(fr<b)].sum()/tot:.1f}%" for n,a,b in B),
 "| centroid %.0f Hz"%((F*fr).sum()/tot))
