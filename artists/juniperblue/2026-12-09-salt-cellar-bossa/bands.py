# whole-file band energy: share below 250 Hz vs above 4 kHz, plus 2-4k presence (dB relative to total); accepts wav or mp3
import sys,numpy as np,wave,subprocess,io
for f in sys.argv[1:]:
  if f.endswith('.wav'): w=wave.open(f)
  else: w=wave.open(io.BytesIO(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ar','44100','-ac','2','-f','wav','-'],capture_output=True).stdout))
  sr=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2)/32768;m=x.mean(1)
  n=sr;fr=m[:len(m)//n*n].reshape(-1,n);S=(np.abs(np.fft.rfft(fr*np.hanning(n),axis=1))**2).mean(0);fq=np.fft.rfftfreq(n,1/sr);T=S.sum()
  b=lambda lo,hi:10*np.log10(S[(fq>=lo)&(fq<hi)].sum()/T+1e-12)
  print('%-34s <250 %5.1f  250-1k %5.1f  1-4k %5.1f  >4k %5.1f  low-high %5.1f dB'%(f,b(20,250),b(250,1000),b(1000,4000),b(4000,20000),b(20,250)-b(4000,20000)))
