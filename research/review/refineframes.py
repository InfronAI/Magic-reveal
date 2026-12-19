"""Choose a synchronous Tencent frame using content and an increasing clock.
Files are never blended. The geometry only enters the search, not the images in the notebook."""
from vision import *
from plates import encode,out
files['qq']=Path('research/clips/b08476xveyi.mp4')
def gray(path,w,h,fil):
 r=subprocess.check_output(['ffmpeg','-v','error','-threads','3','-i',str(path),'-an','-vf',fil+',format=gray','-filter_threads','1','-fps_mode','passthrough','-pix_fmt','gray','-c:v','rawvideo','-threads','1','-f','rawvideo','-'])
 return np.frombuffer(r,np.uint8).reshape(-1,h,w)
def optimum(aa,bb):
 dmin=8;span=14
 g=[]
 for j in range(0,len(aa),128):
  a=aa[j:j+128]
  b=bb[j+dmin:j+dmin+len(a)+span]
  x=a.reshape(len(a),-1).astype('f')
  y=b.reshape(len(b),-1).astype('f')
  for z in (x,y):
   z-=z.mean(1,keepdims=True);z/=np.linalg.norm(z,axis=1,keepdims=True)+1e-12
  # compute local similarity, including known neighbouring duplicate frames
  mat=x@y.T
  g.append(np.stack([np.diag(mat,k=i) for i in range(span)],1))
 m=np.vstack(g);L=len(m)
 ds=np.arange(dmin,dmin+span)
 intensity=1-m
 remain=(np.abs(ds-14)**2)*1.e-5
 scores=np.zeros_like(m);parents=np.zeros_like(m,dtype='i')
 scores[0]=intensity[0]+remain
 trans=np.abs(ds[None,:]-ds[:,None])
 costs=np.where(trans<=1,trans*.00012,np.inf)
 for n in range(1,L):
  cp=scores[n-1,:,None]+costs
  parents[n]=cp.argmin(0);scores[n]=cp.min(0)+intensity[n]+remain
 path=np.zeros(L,'i');path[-1]=np.argmin(scores[-1])
 for n in range(L-1,0,-1):path[n-1]=parents[n,path[n]]
 a=np.arange(L);b=a+ds[path]
 return np.array([a,a/30,b,b/30,(b-a)/30,m[a,path],b-a]).T
def sync():
 a=gray(files['a'],284,160,'scale=284:160:flags=area')[:6732,20:154,8:276]
 q=gray(files['qq'],278,160,'scale=278:160:flags=area')[:,20:154,5:273]
 d=optimum(a,q)
 np.savetxt('research/checks/qq-synchronous.csv',d,delimiter=',',header='ref_frame,ref_time,qq_frame,qq_time,dt,corr,index_gap',fmt='%d,%.6f,%d,%.6f,%.5f,%.7f,%.4f',comments='')
 print(np.quantile(d[:,5],[0,.1,.5,.9,1]),np.unique(d[:,-1],return_counts=True),flush=True)
 print(d[[1706,1946,5068,6008,6075,6153,6182,6229]],flush=True)
 assert np.all(np.diff(d[:,2])>=0)
 return d
def extend(d):
 for mode,(x,y,w) in [('red',(600,308,177)),('pearl',(659,298,142)),('strip',(548,273,474))]:
  j=json.loads((out/('dual'+mode+'.json')).read_text())
  pref=j['first'];hscale=852/960
  qs=[int(n) for n in d[pref:pref+len(j['data']),2]]
  rect=(x*hscale-9,y*480/538,w*hscale)
  size=(j['w'],j['h']) if mode!='strip' else (500,553)
  j['qq']={str(n):encode(crop_img('qq',n/30,size,rect),93 if mode=='strip' else 97) for n in sorted(set(qs))}
  for ix,n in enumerate(qs):j['data'][ix]=j['data'][ix][:3]+[n]
  o=out/('quad'+mode+'.json');o.write_text(json.dumps(j,separators=(',',':')))
  print(mode,len(qs),len(j['qq']),o.stat().st_size,flush=True)
if __name__=='__main__':
 d=sync()
 extend(d)

