import cv2,numpy as np,json
cap=cv2.VideoCapture('source/BV18pW968ED5-HD.mp4')
w=960
runs=[
 (15.4,21,'flower',(645,389)),(27.8,34.6,'in',(618,368)),
 (42.5,45.9,'A',(551,330)),(54.9,57.7,'B',(535,270)),(59,61.1,'C',(446,320)),(62.98,65.25,'D',(500,240)),(67.05,68.55,'E',(491,355)),(80.45,83.95,'mango',(500,265)),(94,97.68,'cola',(484,245)),
 (111.25,114.5,'wulong',(560,265)),(122.5,125.2,'melon',(555,275)),(127.6,141.8,'swap',(499,250)),(149.3,152.05,'apple',(533,262)),(164,171.05,'pearl',(567,250)),
 (199.6,206.45,'wrap',(535,278))]
out={}
for a,b,key,pt in runs:
 cap.set(1,round(a*30));data=[]
 cx,cy=pt
 for f in range(round(a*30),round(b*30)+1):
  ok,fr=cap.read()
  if f%2:continue
  frame=cv2.resize(fr,(960,538),interpolation=cv2.INTER_AREA)
  mask=cv2.inRange(frame,np.array([205,205,205]),np.array([255,255,255]))
  n,can,cc,cen=cv2.connectedComponentsWithStats(mask)
  vals=[]
  for i in range(1,n):
   x,y,ww,hh,area=cc[i];u,v=cen[i]
   if area<700 or ww<18 or hh<17:continue
   dist=np.hypot(cx-u,cy-v)
   if dist>109:continue
   vals.append((dist*.54+abs(np.log(area/8200))*8,i))
  if not vals:continue
  i=min(vals)[1];x,y,ww,hh,area=cc[i];u,v=cen[i]
  cx,cy=u,v
  if key in ['flower','in','swap','wrap']:
   yy=y;xx=np.median(np.nonzero(can[yy:yy+8]==i)[1])
   if key=='in' and yy<275:xx=cx
  else:
   xx=x+ww-1;dy=np.nonzero(can[:,xx-10:xx+1]==i)[0];yy=np.percentile(dy,94)
  data.append([f,*map(lambda a:int(round(a)),[xx,yy,cx,cy,ww,hh])])
 out[key]=data
 print(key,[(round(f/30,2),x,y,u,v) for f,x,y,u,v,_,_ in data[::8]],flush=True)
json.dump(out,open('edit/positions.json','w'))
