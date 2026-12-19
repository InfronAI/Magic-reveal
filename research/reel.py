from pathlib import Path
import numpy as np,cv2,sys,math
cv2.setNumThreads(1)
def reel(src,start=0,end=0,step=10,nc=4,width=320,crop=None,name=''):
 f=next(Path('research/clips').glob(src+'*.mp4')) if src.startswith("BV") else Path(src)
 c=cv2.VideoCapture(str(f))
 fps=c.get(cv2.CAP_PROP_FPS)
 total=c.get(cv2.CAP_PROP_FRAME_COUNT)/fps
 if not end:end=total-.04
 sec=np.arange(start,min(end,total),step)
 print(f,round(total,2),len(sec),'imgs',flush=True)
 for i,t in enumerate(sec):
  c.set(cv2.CAP_PROP_POS_MSEC,1000*t)
  ok,b=c.read()
  if not ok:continue
  h,w=b.shape[:2]
  if crop:
   x0,y0,x1,y1=crop;b=b[int(h*y0):int(h*y1),int(w*x0):int(w*x1)]
  h,w=b.shape[:2]
  rh=round(h/w*width)
  if i==0:board=np.zeros((math.ceil(len(sec)/nc)*(rh+21),width*nc,3),'uint8')
  y=i//nc*(rh+21);x=i%nc*width
  board[y:y+rh,x:x+width]=cv2.resize(b,(width,rh),interpolation=cv2.INTER_AREA)
  cv2.putText(board,f'{int(t)//60:d}:{t%60:05.2f} ({t:.2f})',(x+5,y+rh+16),cv2.FONT_HERSHEY_SIMPLEX,.5,(20,225,255),1,cv2.LINE_AA)
 cv2.imwrite('research/frames/'+(name or f.stem)+'.jpg',board,[cv2.IMWRITE_JPEG_QUALITY,94]);c.release()
if __name__=='__main__':reel(sys.argv[1],*map(int,sys.argv[2:]))
