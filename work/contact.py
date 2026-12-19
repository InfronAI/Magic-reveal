import numpy as np,cv2,os,sys,math
os.makedirs('work/contact',exist_ok=True)
file=os.getenv('VIDEO','source/BV18pW968ED5-HD.mp4')
def contact(name,times,w=360,cols=4,crop=None,grid=False,file=file):
 cap=cv2.VideoCapture(file)
 fps=cap.get(cv2.CAP_PROP_FPS); ih=int(cap.get(4));iw=int(cap.get(3)); h=round(w*ih/iw) if not crop else round(w*(crop[3]-crop[1])/(crop[2]-crop[0]))
 im=np.zeros((math.ceil(len(times)/cols)*(h+25),w*cols,3),np.uint8)
 prev=-100
 for i,t in enumerate(times):
  f=round(t*fps)
  if f-prev>60 or f<=prev:cap.set(cv2.CAP_PROP_POS_FRAMES,f)
  else:
   for _ in range(f-prev-1):cap.grab()
  ok,x=cap.read();prev=f
  if not ok:continue
  if crop:
   a,b,c,d=crop;x=x[round(b*iw/960):round(d*iw/960),round(a*iw/960):round(c*iw/960)]
  x=cv2.resize(x,(w,h),interpolation=cv2.INTER_AREA)
  xx=i%cols*w;yy=i//cols*(h+25)
  if grid:
   for j in range(0,960,80):
    a=round(w*j/960);cv2.line(x,(a,0),(a,h),(94,113,120),1)
    cv2.putText(x,str(j),(a,15),cv2.FONT_HERSHEY_SIMPLEX,.38,(0,255,255),1,cv2.LINE_AA)
   for j in range(0,538,80):
    a=round(w*j/960);cv2.line(x,(0,a),(w,a),(94,113,120),1);cv2.putText(x,str(j),(2,a+11),cv2.FONT_HERSHEY_SIMPLEX,.38,(0,255,255),1,cv2.LINE_AA)
  im[yy:yy+h,xx:xx+w]=x
  cv2.putText(im,f'{f/fps:06.2f}s  frame {f}',(xx+7,yy+h+18),cv2.FONT_HERSHEY_SIMPLEX,.55,(150,220,255),1,cv2.LINE_AA)
 cv2.imwrite('work/contact/'+name+'.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,92]);cap.release()
if __name__=='__main__':
 for a,b,step,name in [(0,40,1,'start'),(40,48,.25,'white'),(54,69,.4,'red'),(69,129,1.5,'middle'),(129,165,1,'swap'),(164,172,.2,'boba'),(172,200,1,'speech'),(199.5,206,.2,'unwrap'),(206,229,.6,'check')]:
  contact(name,np.arange(a,b,step))
