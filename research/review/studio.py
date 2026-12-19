from vision import *
sys.path.insert(0,'research')
from alignment import signature,features
files['studio']=studio=next(Path('research/clips').glob('BV1Y4411z7wW*mp4'))
def find():
 a=signature(features(files['a']))[:6732];s=signature(features(studio))
 print(a.shape,s.shape,flush=True)
 # frame count drifts across exports. Independent search within approx 6 s of 25 to 23.976 map
 chunks=[]
 for i in range(0,len(a),100):
  left=max(0,int((i/30)*25-110));right=int((i/30+9)*25)
  c=a[i:i+100]@s[left:right].T;j=c.argmax(axis=1)+left;r=c.max(axis=1);f=np.arange(i,i+len(j));seconds=f/30;time=j*1001/24000
  chunks.append(np.stack([f,seconds,j,time,time-seconds,r,j-seconds*25],axis=1))
 data=np.vstack(chunks)
 op=Path('research/checks/studio-alignment.csv')
 np.savetxt(op,data,delimiter=',',header='ref_frame,ref_time,studio_frame,studio_time,dt,corr,index_gap',fmt='%d,%.6f,%d,%.6f,%.5f,%.7f,%.4f',comments='')
 print('quantiles',np.round(np.quantile(data[:,4:],(0,.01,.05,.25,.5,.75,.95,.99,1),axis=0),5),flush=True)
 for i in range(0,6732,600):
  part=data[i:i+600];print(i//30,part[0,2:5],np.round(np.quantile(part[:,6],[.03,.5,.97]),3),'mincorr',round(float(part[:,5].min()),4))
 print('worst',data[data[:,5].argsort()[:4]])
 print('tails',data[[0,31,1706,1932,5068,5081,6008,6075,6153,6182,6229,6731]])
 return data
def comp(data):
 for j,sets in enumerate([
  [(44.1,733,348,135),(56.87,573,239,135),(60.23,487,353,135),(64.43,603,287,135),(67.7,616,390,135)],
  [(169.13,664,298,128),(169.37,664,298,128),(169.87,664,298,128),(200.27,538,253,199)],
  [(202.5,521,402,253),(204.1,550,308,236),(205.1,545,247,252),(206.07,563,265,253),(207.0,562,265,241)]
 ]):
  arr=[]
  for t,x,y,w in sets:
   for tag,tm in [('a',t),('b',early(t)),('studio',data[round(t*30),3])]:
    p=1 if tag=='a' else 852/960
    arr.append((tag,float(tm),(x*p,y*p,w*p),1 if j!=2 else 1.7))
  sheet('studio_cmp'+str(j),arr,3,305,245 if j<2 else 279)
def reuse():
 return np.loadtxt('research/checks/studio-alignment.csv',delimiter=',',skiprows=1)
if __name__=='__main__':
 d=find();comp(d)
