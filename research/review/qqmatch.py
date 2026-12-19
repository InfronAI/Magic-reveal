from vision import *
sys.path.insert(0,'research')
from alignment import *
files['qq']=Path('research/clips/b08476xveyi.mp4')
def compare():
 a=signature(features(files['a']))[:6732];s=signature(features(files['qq']))
 print(a.shape,s.shape)
 chunks=[]
 for i in range(0,len(a),100):
  left=max(0,i-80);right=min(len(s),i+185)
  c=a[i:i+100]@s[left:right].T;j=c.argmax(1)+left;r=c.max(1);f=np.arange(i,i+len(j));seconds=f/30;time=j/30
  chunks.append(np.stack([f,seconds,j,time,time-seconds,r,j-f],axis=1))
 data=np.vstack(chunks)
 op=Path('research/checks/qq-alignment.csv')
 np.savetxt(op,data,delimiter=',',header='ref_frame,ref_time,qq_frame,qq_time,dt,corr,index_gap',fmt='%d,%.6f,%d,%.6f,%.5f,%.7f,%.4f',comments='')
 print('quantiles',np.round(np.quantile(data[:,4:],(0,.01,.05,.25,.5,.75,.95,.99,1),axis=0),5))
 print('tails',data[[0,1706,1932,5068,5081,6008,6075,6153,6182,6229,6731]])
 return data
if __name__=='__main__':
 a=compare()
 sheet('qqmoney',[('qq',a[i,3],(x,y,s),g) for i,x,y,s,g in [
 (1706,496,218,137,1),(1932,530,220,198,1),(5068,579,232,111,1),(5072,579,232,111,1),(5075,579,232,111,1),(5080,579,232,111,1),(6008,450,217,256,1),(6075,454,303,343,1),(6133,472,232,326,1.85),(6153,466,248,304,2.3),(6182,491,252,255,2.3),(6229,511,243,297,2.3)]],3,266,201)

