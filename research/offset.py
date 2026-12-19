from scipy import signal
import numpy as np, subprocess as sp
from pathlib import Path
def read(k,rate=2000):
 f=str(next(Path('research/clips').glob(k+'*.mp4')))
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',f,'-ar',str(rate),'-ac','1','-f','s16le','-']),dtype='<i2').astype('f')/32768
if __name__=='__main__':
 a=read('BV1EM');b=read('BV1ko4')
 for i in (0,22,44,77,88,94,108,195,377,629):
  y=a[i*2000:(i+10)*2000];z=signal.correlate(b,y,mode='valid',method='fft');k=int(z.argmax());x=b[k:k+len(y)]
  print(i,k/2000,'shift',k/2000-i,'corr',round(float(np.corrcoef(y,x)[1,0]),4),flush=True)
