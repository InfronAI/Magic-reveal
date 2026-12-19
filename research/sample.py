from compare import *
def sampler(src='source/BV18pW968ED5-HD.mp4',tt=None,nc=5,size=280,rect=None,name='overview',early_version=False):
 src=B if early_version else src
 c=cap(src);fps=c.get(cv2.CAP_PROP_FPS);w,h=map(int,(c.get(3),c.get(4)));last=-1
 if not rect:rect=(0,0,960,538)
 x,y,x1,y1=rect;x0,x1=round(x*w/960),round(x1*w/960);y0,y1=round(y*h/538),round(y1*h/538)
 hh=round(size*(y1-y0)/(x1-x0))
 board=np.full((math.ceil(len(tt)/nc)*(hh+20),nc*size,3),19,dtype='uint8')
 for i,t in enumerate(tt):
  n=round(t*30)
  k=round(d[n,2]) if early_version else round(t*fps)
  if k>last+120 or k<=last:c.set(1,k)
  else:
   for _ in range(last+1,k):c.grab()
  ok,b=c.read();last=k
  if not ok:continue
  im=b[y0:y1,x0:x1];ix=i%nc*size;iy=i//nc*(hh+20)
  board[iy:iy+hh,ix:ix+size]=cv2.resize(im,(size,hh),interpolation=cv2.INTER_AREA if size<im.shape[1] else cv2.INTER_LANCZOS4)
  cv2.putText(board,f'{t:06.2f}   n{k}',(ix+4,iy+hh+15),cv2.FONT_HERSHEY_SIMPLEX,.47,(116,200,245),1,cv2.LINE_AA)
 c.release()
 cv2.imwrite('research/frames/'+name+'.jpg',board,[cv2.IMWRITE_JPEG_QUALITY,94])
if __name__=='__main__':
 sampler(tt=np.arange(204.2,224.15,.49),nc=5,size=278,name='evaluatepost',early_version=True)
 sampler(tt=[15.4,17.93,19.8,22,26,30,36,39.8,48,51,54,69,72,76,85,89,92,102,105,118,126.8,128,134,142,147,155,161,179,186,188,190,194,197,198,200,201,202,203,203.6,204],nc=5,size=274,name='evaluatepre',early_version=True)
