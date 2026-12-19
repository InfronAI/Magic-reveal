import json
from compare import *
def sample_anchors(k,off=0):
 b=cap(next(Path("research/clips").glob(k+"*.mp4"))); a=cap(B)
 # find close frames from audio. Compare registered grayscale high texture features.
 pairs=[]
 for t in (27.5,42.1,51,57.4,64.7,69,73,76,90,108,113,123.6,145,169.8,201.1,204,212.8):
  r=read(a,t);p=read(b,t+off)
  si=cv2.SIFT_create(contrastThreshold=.012)
  kp1,g1=si.detectAndCompute(cv2.cvtColor(r,6),None);kp2,g2=si.detectAndCompute(cv2.cvtColor(p,6),None)
  m=cv2.BFMatcher().knnMatch(g1,g2,2)
  mm=[i for i,j in m if i.distance<.72*j.distance]
  if len(mm)<6:continue
  f=np.float32([kp1[i.queryIdx].pt for i in mm]);g=np.float32([kp2[i.trainIdx].pt for i in mm])
  p0,k0=cv2.estimateAffinePartial2D(f,g,method=cv2.RANSAC,ransacReprojThreshold=2)
  if p0 is None:continue
  if k0.sum()>5:
   pairs.append(np.hstack((f[k0[:,0]>0],g[k0[:,0]>0])))
 x=np.vstack(pairs)
 xy,q=cv2.estimateAffine2D(x[:,:2].copy(),x[:,2:].copy(),method=cv2.RANSAC,ransacReprojThreshold=1.7)
 print(k,len(x),q.sum(),xy,flush=True)
 b.release();a.release()
 return xy
def sample_multi(sources,tt,rect,nc,name,size=279):
 streams=[cap(next(Path("research/clips").glob(k+"*.mp4"))) for k,o,M in sources];nr=math.ceil(len(tt)*len(sources)/nc)
 width,high=rect;rh=round(high*size/width);board=np.full((nr*(rh+20),nc*size,3),17,'uint8')
 for i,(t,x,y) in enumerate(tt):
  n,u=d[round(t*30),:2];idx,tb=d[round(t*30),2:4]
  for j,(k,off,M) in enumerate(sources):
   a=streams[j];fr=read(a,tb+off);z=size/width
   box=np.float32([[1/z,0,x-width/2],[0,1/z,y-high/2],[0,0,1]])
   view=cv2.warpAffine(fr,M@box,(size,rh),flags=cv2.INTER_LANCZOS4+cv2.WARP_INVERSE_MAP)
   l=i*len(sources)+j;iy=l//nc*(rh+20);ix=l%nc*size
   board[iy:iy+rh,ix:ix+size]=view;cv2.putText(board,k+'  '+str(round(tb+off,2))+' T'+str(round(t,2)),(ix+3,iy+rh+14),0,.42,(180,220,250),1,cv2.LINE_AA)
 cv2.imwrite('research/frames/'+name+'.jpg',board,[1,97]);[a.release() for a in streams]
if __name__=='__main__':
 m=[('BV1ub',0,np.eye(2,3))]+[(k,off,sample_anchors(k,off)) for k,off in [('BV1Xv4',-1.995),('BV1wb4',3.133),('BV1Kb4',0)]]
 Path('research/checks/transforms.json').write_text(json.dumps([[k,o,v.tolist()] for k,o,v in m]))
 sample_multi(m,[(56.86,500,213),(64.26,528,253),(64.45,529,252),(168.9,590,259),(169.26,594,270),(199.91,475,209),(201.98,474,237),(203.7,527,207)],(153,111),4,'versions',260)
