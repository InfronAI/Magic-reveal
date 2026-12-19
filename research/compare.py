from inspect_video import *
from alignment import A,B
def read(c,t):
 c.set(cv2.CAP_PROP_POS_FRAMES,round(t*c.get(5)));ok,img=c.read();assert ok;return img
def cap(f):return cv2.VideoCapture(str(f),cv2.CAP_FFMPEG,[cv2.CAP_PROP_N_THREADS,3])
d=np.loadtxt('research/checks/source-alignment.csv',delimiter=',',skiprows=1)
def early(arr):return [(d[round(t*30),3],x,y) for t,x,y in arr]
def ab(list1,name,rw=440,rh=300,width=385,cols=2):
 a=cap(A);b=cap(B);r=int(width*rh/rw)
 m=np.zeros((math.ceil(len(list1)/cols)*(r+17),width*cols*2,3),np.uint8)
 for i,(t,x,y) in enumerate(list1):
  ta=d[round(t*30),3]
  for j,(c,u) in enumerate(((a,t),(b,ta))):
   ob=read(c,u);h,w=ob.shape[:2];x0=int((x*2-rw/2)*w/1920);y0=int((y*2-rh/2)*h/1076)
   im=ob[max(y0,0):max(y0,0)+round(rh*h/1076),max(x0,0):max(x0,0)+round(rw*w/1920)]
   ix=(i%cols*2+j)*width;iy=i//cols*(r+17)
   m[iy:iy+r,ix:ix+width]=cv2.resize(im,(width,r),interpolation=cv2.INTER_LANCZOS4)
   cv2.putText(m,('2019' if j else 'REF')+f'  {u:06.2f}',(ix+4,iy+r+13),cv2.FONT_HERSHEY_SIMPLEX,.44,(160,218,252),1,cv2.LINE_AA)
 a.release();b.release();cv2.imwrite('research/frames/'+name+'.jpg',m,[cv2.IMWRITE_JPEG_QUALITY,97])
if __name__=='__main__':
 ab([(44.1,633,346),(56.9,565,229),(60.22,474,342),(64.4,607,292),(67.7,615,380),(112.9,660,282),(123.76,657,292),(150.82,675,278),(169.3,667,304),(200.83,510,235),(203.24,554,223),(204.9,622,215)],'ab',372,276,308,2)
 crops(early([(t,540,282) for t in (198.5,199.48,199.75,199.96,200.13,200.36,200.57,200.84,201.07,201.38,201.57,201.86,202.16,202.33,202.5,202.78)]),'peel',334,4,229,202,src=str(B))
