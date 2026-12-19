from reel import *
src='source/BV18pW968ED5-HD.mp4'
def crops(arr,name,width,nc,rw,rh,src=src):
 c=cv2.VideoCapture(src,cv2.CAP_FFMPEG,[cv2.CAP_PROP_N_THREADS,3]);fps=c.get(cv2.CAP_PROP_FPS)
 nh=round(rh/rw*width)
 canvas=np.zeros((math.ceil(len(arr)/nc)*(nh+20),nc*width,3),'uint8')
 for j,(t,x,y) in enumerate(arr):
  i=round(t*fps);c.set(cv2.CAP_PROP_POS_FRAMES,i);ok,b=c.read()
  if not ok:continue
  h,w=b.shape[:2];xx=min(w-rw,max(0,int(x*w/960-rw/2)));yy=min(h-rh,max(0,int(y*h/538-rh/2)))
  img=b[yy:yy+rh,xx:xx+rw]
  xx=j%nc*width;yy=j//nc*(nh+20)
  canvas[yy:yy+nh,xx:xx+width]=cv2.resize(img,(width,nh),interpolation=cv2.INTER_AREA if width<=rw else cv2.INTER_LANCZOS4)
  cv2.putText(canvas,f'{int(t)//60}:{t%60:05.2f}    {i}',(xx+6,yy+nh+15),cv2.FONT_HERSHEY_SIMPLEX,.53,(154,216,255),1,cv2.LINE_AA)
 c.release()
 cv2.imwrite('research/frames/'+name+'.jpg',canvas,[cv2.IMWRITE_JPEG_QUALITY,94])
if __name__=='__main__':
 crops([(15.2,545,241),(17.9,601,324),(20.1,533,317),(24,570,355),(28.9,606,361),(30.6,602,358),(32.2,626,367),(33.9,574,355),(36.7,608,350),(38.1,530,350),(40.5,450,360),(41.5,543,368)],'start',320,4,610,540)
 crops([(t,555 if t<204 else 616,272) for t in [190.8,194.7,197.8,199.53,200.37,201.2,201.96,202.46,203.10,203.37,203.57,203.75,203.91,204.07,204.4,204.7,205.2,206.4,210,215]],'end',302,5,518,586)
 crops([(t,620,285)for t in [163,165.46,166.5,167.50,168.8,169.2,169.4,169.5,169.66,169.8,170,170.36,170.7,171.1,171.4,172.5]],'last',366,4,500,410)
