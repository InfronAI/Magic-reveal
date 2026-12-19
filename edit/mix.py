from timeline import *
import numpy as np,scipy.signal as sig,scipy.ndimage as nd,pyloudnorm as pyln
from math import pi
R=RATE
rng=np.random.default_rng(95112)
def db(x):return 10**(x/20.)
def dbfs(a):return 20*np.log10(np.max(np.abs(a))+1.e-9)
meter=pyln.Meter(R)
def filter_audio(x,hz,mode,n=2):
 return sig.sosfilt(sig.butter(n,hz,btype=mode,fs=R,output='sos'),x,axis=0).astype('float32')
def gaincurve(x,tgt=-20.8):
 u=R//100; n=len(x)//u
 pow=np.mean((x[:n*u].astype(np.float32)**2).reshape(n,-1),axis=1)
 pow=nd.uniform_filter1d(pow,48)
 level=10*np.log10(np.maximum(pow,.0000001)); level=np.maximum(level,.85*nd.maximum_filter1d(level,83)+.15*level)
 delta=np.clip(.82*(tgt-level),-14,7)
 delta=nd.gaussian_filter1d(delta,15)
 return x*np.interp(np.arange(len(x),dtype=np.float32),np.arange(n)*u+u*.5,db(delta)).astype('f')[:,None]
def limit(x,dbmax=-1.3):
 peak=db(dbmax)
 u=R//500;n=len(x)//u
 peak1=np.max(np.abs(x[:u*n]).reshape(n,-1),axis=1)
 peaks=nd.maximum_filter1d(peak1,15)
 gain=np.minimum(peak/(peaks+1.e-6),1.)
 gain=np.minimum(gain,nd.gaussian_filter1d(nd.minimum_filter1d(gain,40),13))
 gain=nd.gaussian_filter1d(gain,2)
 x*=np.interp(np.arange(len(x),dtype='f'),np.arange(n)*u+u*.5,gain).astype('f')[:,None]
 return np.clip(x,-peak,peak)
def fade(x,a=.015,b=.03):
 a=min(len(x)//2,round(a*R));b=min(len(x)//2,round(b*R))
 if a:x[:a]*=np.sin(np.linspace(0,pi/2,a,dtype='f'))[:,None]**2
 if b:x[-b:]*=np.sin(np.linspace(pi/2,0,b,dtype='f'))[:,None]**2
 return x
def add(to,t,y,k=1,pan=0):
 start=int(round(t*R));end=start+len(y)
 if start>=len(to) or end<=0:return
 if y.ndim==1:y=y[:,None]*np.array([math.sqrt(1-pan),math.sqrt(1+pan)],dtype='f')[None,:]
 ii=max(0,-start);jj=min(len(y),len(to)-start)
 to[start+ii:start+jj]+=y[ii:jj]*k
def tone(f,length=1.75,kind='bell'):
 ts=np.arange(int(length*R),dtype='f')/R
 if kind=='bell':
  z=((np.sin(2*pi*f*ts)+.23*np.sin(2*pi*2.004*f*ts)*np.exp(-ts*3.8)+.115*np.sin(2*pi*3.01*f*ts+.6)*np.exp(-ts*6)+.05*np.sin(2*pi*5.01*f*ts+.7)*np.exp(-ts*12))*(1-np.exp(-ts*135))*np.exp(-ts*3.5))
 elif kind=='wood':
  z=(np.sin(2*pi*f*ts)+.44*np.sin(2*pi*2.78*f*ts))*np.exp(-ts*22)*(1-np.exp(-ts*675))
 elif kind=='pad':
  z=(np.sin(2*pi*f*ts)+.55*np.sin(2*pi*f*1.006*ts)+.17*np.sin(4*pi*f*ts))*(np.sin(pi*ts/length)**1.55)
 return np.nan_to_num(z)
def music(dur,block):
 y=np.zeros((round((dur+.2)*R),2),dtype='f')
 ch=[[50,57,62,65,69,76],[46,53,60,62,65,69],[48,55,60,64,67,74],[45,52,57,60,64,69],[43,50,58,62,65,69],[46,53,57,60,65,72],[50,57,62,65,69,74],[48,55,60,62,67,72]]
 k0={'open':0,'switch':2,'orange':4,'orders':1,'pearls':7,'reveal':0,'lesson':2}[block]
 hz=lambda m:440*2**((m-69)/12)
 beat=.72916667
 for bar in range(math.ceil(dur/beat/4)):
  t=bar*beat*4
  c=ch[(k0+bar)%len(ch)]
  for k in [0,1,3]:
   add(y,t+.02,h:=tone(hz(c[k]),beat*5.5,'pad'),.32 if k==0 else .185,(-.26,.35,0,.12)[k])
  seq=[[3,5,4,2],[3,2,4,5],[3,5,4,3],[4,2,3,5]][(bar+k0)%4]
  for j,offset in enumerate([0,1.5,2,3.5]):
   if offset in [1.5,3.5] and bar%3==1:continue
   add(y,t+beat*offset+.035,tone(hz(c[seq[j]]),1.96),[.68,.27,.46,.25][j],.25 if j%2 else -.22)
  for z in [0,2.5]:
   add(y,t+beat*z, tone(hz(c[0]),.34,'wood'),.45)
 if block in ['lesson','open']:
  for k in [50,57,62,65,69,76]:
   add(y,dur-2.6+.049*(k-50),tone(hz(k),1.8),.56)
 feed=filter_audio(y,3300,'lowpass')
 for d,a in [(.18,.17),(.29,.12),(.47,.09),(.61,.05)]:
  add(y,d,feed[:,::-1],a)
 z=fade(y[:round(dur*R)],.44,.72)
 z*=db((-35 if block!='open' else -32.5)-meter.integrated_loudness(z))
 return z
def fx(to,t,name='click',gain=1):
 if name=='slide':
  n=int(.38*R);z=filter_audio(rng.standard_normal(n).astype('f'),[390,3500],'bandpass')
  z*=(np.sin(np.linspace(0,pi,n,dtype='f'))**3)*.059
  add(to,t-.17,z,gain,.14)
 elif name=='chime':
  add(to,t,tone(659,.98),.034*gain,.20);add(to,t+.112,tone(988,.96),.028*gain,-.20)
 elif name=='click':
  add(to,t,tone(790,.3,'wood'),.068*gain,-.22)
  add(to,t+.047,tone(1192,.22,'wood'),.029*gain,.13)
 elif name=='bead':
  for j in range(3):
   add(to,t+.13*j,tone([620,470,520][j],.4,'wood'),.082*gain,.22)
def space_words(x,r):
 # Leave room between the five spoken cues for a pour, a stop and a change of cup.
 cuts=[]
 for t in [7.09,7.61,8.10,8.59]:
  start=round((t-.052)*r)
  data=x[start:round((t+.052)*r)]
  cuts.append(start+np.argmin(nd.uniform_filter1d(data**2,round(.038*r))))
 out=[]
 for i,part in enumerate(np.split(x,cuts)):
  if i:out.append(np.zeros(round(.70*r),dtype='f'))
  y=part.copy();k=round(.011*r)
  env=np.linspace(0,1,k,dtype='f')
  y[:k]*=env;y[-k:]*=env[::-1]
  out.append(y)
 return np.concatenate(out)
def main():
 src,r=sf.read('work/source.wav',dtype='f');assert r==R
 src=filter_audio(src,62,'highpass')
 src=gaincurve(src,-20.45)
 print('Original after riding levels',round(meter.integrated_loudness(src),2),dbfs(src),flush=True)
 src=limit(src);sf.write('work/audio/live.wav',np.pad(src,((0,ORIGINAL_END*(R//FPS)-len(src)),(0,0))),R,subtype='PCM_24')
 tl=Timeline();out=np.zeros((tl.n*(R//FPS),2),dtype='f'); fxtrack=np.zeros_like(out)
 for s in tl.segments:
  start=s.start/FPS;dur=s.duration;a=round(s.src*R/FPS);n=round(dur*R)
  if s.live:
   # A seven-frame J-cut keeps the entire spoken 好 with the following sentence.
   pre=7*(R//FPS) if s.key=='live5333' else 0
   trim=7*(R//FPS) if s.key=='live3802' else 0
   add(out,start-pre/R,fade(src[a-pre:a+n-trim].copy(),.042 if pre else .065,.052 if trim else .082))
  else:
   x,r=sf.read(T/(s.key+'.mp3'),dtype='f')
   if s.key=='test':x=space_words(x,r)
   x=sig.resample_poly(x,R//r,1).astype('f')
   x=filter_audio(x,75,'highpass')
   z=np.column_stack([x,x])
   z*=db(-16.8-meter.integrated_loudness(z));z=limit(z)
   add(out,start,z)
   if s.key==chapters[s.mode][0][0]:
    end=tl.byname[chapters[s.mode][-1][0]].end/FPS
    add(fxtrack,start,music(end-start,s.mode))
    if s.key!='hook':fx(fxtrack,start,'slide',.78)
    fx(fxtrack,start+.04,'chime',.64)
   if s.key in ('sleeve','prime','bench','pockets','test','takeoff','plus','hyp','tips','scale','outro'):
    fx(fxtrack,start,'slide',.56)
   for where in {'five':[.10,.62,1.1,1.6,2.05],'change':[.46,2.75],'pinch':[2.4],'bench':[4.,6.7],'bench2':[2.59,5.36],'dose':[.62,1.82,3.02],'test':[6.66,7.86,9.06,10.26,11.46],'prime':[6.98],'refill':[2.86],'pearldrop':[3.74],'cover':[1.93,3.34]}.get(s.key,[]):
    fx(fxtrack,start+where,'click',.71)
   if s.key=='pearldrop':fx(fxtrack,start+4.24,'bead',.91)
   if s.key in ('verify','outro'):fx(fxtrack,start+.02,'chime',.94)
   if s.key=='hook':fx(fxtrack,start+2.26,'slide',.93)
 print('Writing mix',flush=True)
 out+=fxtrack
 del fxtrack
 out=limit(out)
 sf.write('work/audio/full.wav',out,R,subtype='PCM_24')
 print('full',meter.integrated_loudness(out),dbfs(out),flush=True)
if __name__=='__main__':main()
