from pathlib import Path
import cv2,math,numpy as np,json
from subprocess import check_output
cv2.setNumThreads(1)
A=next(Path('source').glob('*HD.mp4'))
B=next(Path('research/clips').glob('BV1ub*.mp4'))
def features(path):
 f=Path('research/checks')/(path.stem+'-64.npy')
 if f.exists():return np.load(f)
 raw=check_output(['ffmpeg','-v','error','-threads','3','-i',str(path),'-an','-vf','scale=64:36:flags=area,format=gray','-fps_mode','passthrough','-pix_fmt','gray','-c:v','rawvideo','-f','rawvideo','-'])
 d=np.frombuffer(raw,np.uint8).reshape(-1,36,64)
 np.save(f,d);return d
def signature(d):
 d=d[:,5:34,6:60].astype('f').reshape(len(d),-1)
 d-=d.mean(1,keepdims=True)
 return d/(np.linalg.norm(d,axis=1,keepdims=True)+1e-12)
def check():
 a=signature(features(A));b=signature(features(B))
 aa=a[:6732]
 print('totals',len(a),len(b))
 data=[]
 for s in range(0,len(aa),120):
  bb=aa[s:s+120]
  minimum=int(max(0,(s/30-2)*25));maximum=int((s/30+6)*25)
  m=bb@b[minimum:maximum].T
  pos=m.argmax(1)+minimum;strength=m.max(1)
  for i,(j,conf) in enumerate(zip(pos,strength)):
   data.append((s+i,(s+i)/30,j,j/25,j/25-(s+i)/30,conf))
 np.savetxt('research/checks/source-alignment.csv',np.array(data),delimiter=',',header='ref_frame,ref_time,early_frame,early_time,delta_seconds,gray_corr',fmt='%d,%.4f,%d,%.4f,%.4f,%.5f',comments='')
 d=np.array(data)
 print('quantiles delta and ncc',np.quantile(d[:,4:],(0,.01,.05,.25,.5,.75,.95,.99,1),axis=0))
 for i in range(0,len(d),900):
  a=d[i:i+900];print(i//30,'to',(i+len(a))/30,'deltas',np.round(np.quantile(a[:,4],[.05,.5,.95]),3),'min NCC',round(float(a[:,5].min()),4))
 print('weakest',np.round(d[d[:,-1].argsort()[:5]],3))
 for t in (29.6,32.3,44.1,56.88,60.2,64.3,67.7,82.24,95.09,112.9,124,136,150.9,169.4,201.3,204.3,220.0):
  print('source',np.round(d[round(t*30),[1,3,4,5]],4))
if __name__=='__main__':check()
