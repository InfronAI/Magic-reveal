from alignment import *
from compare import cap, read
import sys
def match(pre):
 path=next(Path('research/clips').glob(pre+'*.mp4'))
 dest=Path('research/checks')/(path.stem+'-pass.csv')
 if dest.exists():return np.loadtxt(dest,skiprows=1,delimiter=',')
 b=cap(path);fps=b.get(5);b.release(); v=signature(features(path));u=signature(features(A))[:6732]
 data=[]
 for start in range(0,len(u),180):
  w=u[start:start+180]
  p=w[::6] @ v.T
  indices=p.argmax(axis=1); shifts=(indices/fps-(start+np.arange(len(indices))*6)/30)
  mask=(p.max(axis=1)>.84)
  ss=np.median(shifts[mask]) if mask.any() else 0.0
  a=max(0, int((start/30+ss-3)*fps));z=int(min(len(v),(start/30+ss+11)*fps))
  m=w@v[a:z].T
  pos=m.argmax(1)+a;strength=m.max(1)
  t=np.arange(start,start+len(w))
  data.append(np.column_stack([t,t/30,pos,pos/fps,pos/fps-t/30,strength]))
 data=np.vstack(data)
 np.savetxt(dest,data,delimiter=',',header='ref_frame,ref_time,alt_frame,alt_time,delta_seconds,gray_corr',fmt='%d,%.4f,%d,%.4f,%.4f,%.5f',comments='')
 k=(data[:,5]>.965)
 print(path.name,'N',len(v),'fps',fps,'Strong',k.sum(),'Ranges',np.round(np.quantile(data[:,4:],(0,.02,.5,.98,1),axis=0).T,4),flush=True)
 print('Breaks',np.where(np.abs(np.diff(data[:,4]))>.5)[0][:10]/30,flush=True)
 return data
def show(pre,ts,basename,nc=3,sz=340,box=(225,170)):
 v=cap(next(Path('research/clips').glob(pre+'*.mp4')));m=match(pre)
 sh=round(sz*box[1]/box[0]);out=np.zeros((math.ceil(len(ts)/nc)*(sh+21),nc*sz,3),'uint8')
 for i,(t,xc,yc) in enumerate(ts):
  a,b,c,at,off,corr=m[round(t*30)];v.set(1,int(c));ok,k=v.read();h,w=k.shape[:2]
  x=round((xc-box[0]/2)*w/960);y=round((yc-box[1]/2)*h/538)
  r=k[max(y,0):y+round(h*box[1]/538),max(x,0):x+round(w*box[0]/960)];ix=(i%nc)*sz;iy=(i//nc)*(sh+21)
  out[iy:iy+sh,ix:ix+sz]=cv2.resize(r,(sz,sh),interpolation=cv2.INTER_LANCZOS4)
  cv2.putText(out,f'{b:06.2f} ~ {at:06.2f}   n{c:.0f} {corr:.3f}',(ix+3,iy+sh+15),0,.43,(130,222,232),1,cv2.LINE_AA)
 cv2.imwrite('research/frames/'+basename+'.jpg',out,[1,97]);v.release()
if __name__=='__main__':
 for src in sys.argv[1:]:
  show(src,[(44.8,643,370),(56.87,560,234),(60.22,470,339),(64.17,603,289),(64.36,604,292),(64.47,605,290),(112.9,660,282),(123.76,657,292),(150.82,675,278),(169.1,664,292),(169.27,669,301),(169.75,664,291),(200.23,529,249),(202.4,554,236),(203.75,567,241)],src+'plus')
