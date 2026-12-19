from pathlib import Path
import sys,cv2,math,numpy as np,json,subprocess
from functools import lru_cache
sys.path.insert(0,'edit')
import draw as g
from draw import *
import media
from media import shot,position
cv2.setNumThreads(1)
ROOT=Path('research/review')
FINAL=Path('deliverables/魔瓶追查')
RAW=next(Path('source').glob('*HD.mp4'))
files=dict(a=RAW,studio=next(Path('research/clips').glob('BV1Y4411z7wW*.mp4')))
files['lu2']=Path("research/clips/lu2support.mp4")
files['lab']=next(Path('research/clips').glob('BV1e14y1u7tn*.mp4'))
files['lu5']=Path("research/clips/lu5support.mp4")
studio_map=np.loadtxt('research/checks/studio-alignment.csv',delimiter=',',skiprows=1)
studio_pts=[float(row.split(',')[0]) for row in Path('research/checks/studio-pts.txt').read_text().splitlines()]
def studio_time(raw_time):
 return studio_pts[int(studio_map[round(raw_time*30),2])]
for tag,frag in [('b','BV1ub411i79w'),('maker','BV1QkPxzWEkB'),('first','BV19P1mYyEkj'),('gao','BV1Yr4y1C7G8'),('live','BV1XP411v7CF'),('int','BV1EM411c77a'),('full','BV1ko4y1s7Wj'),('mos','BV1XW41177ro'),('liu','BV1RW41177iw'),('glass','BV1KXFCe4E7v'),('mask','BV1PgEyzFE6e'),('ball','BV1gTT96XEJp'),('arm','BV1Rb411Y7BU'),('camp','BV1Nr4y1a7Lv'),('other','BV1Kb411i7P3'),('act','BV1BCZKB8EBw'),('hist','BV1mX4y1J7uj')]:
 files[tag]=next(Path('research/clips').glob(frag+'*.mp4'))
match=np.loadtxt('research/checks/source-alignment.csv',delimiter=',',skiprows=1)
def early(t):
 return match[round(t*30),3]
def timecode(t,ms=True):
 v=round(t*100)
 return f'{v//6000:02d}:{v%6000//100:02d}'+(f'.{v%100:02d}' if ms else '')
class Reader:
 def __init__(self,tag):
  self.tag=tag; self.n=-1
  self.cap=cv2.VideoCapture(str(files[tag]),cv2.CAP_FFMPEG,[cv2.CAP_PROP_N_THREADS,2])
  self.fps=self.cap.get(5);self.frames=int(self.cap.get(7)); self.w=int(self.cap.get(3));self.h=int(self.cap.get(4))
  assert self.cap.isOpened(),tag
  self.unit=self.w/960 if tag=='a' else 1
  self.shape=(self.w//self.unit,self.h//self.unit)
 def get(self,n):
  n=int(clamp(n,0,self.frames-1))
  if n!=self.n:
   if n<=self.n or n-self.n>72:self.cap.set(1,n)
   else:
    for _ in range(n-self.n-1):self.cap.grab()
   ok,self.im=self.cap.read();assert ok,(self.tag,self.n,n)
   self.n=n
  return self.im
@lru_cache(22)
def read(tag,track=0):return Reader(tag)
@lru_cache(12)
def lut(gamma):return np.uint8(np.round(255*(np.arange(256)/255)**(1/gamma)))
def raw(tag,t,gamma=1,track=0):
 r=read(tag,track);im=r.get(t if type(t)==int and t>10000 else round(t*r.fps))
 return cv2.LUT(im,lut(gamma)) if gamma!=1 else im
@lru_cache(20)
def stock(tag,n,gamma=1,track=0):
 a=read(tag,track).get(n)
 if gamma!=1:a=cv2.LUT(a,lut(gamma))
 return g.fromarray(cv2.cvtColor(a,cv2.COLOR_BGR2RGBA))
def box(sh,dst,cen=None):
 x,y,w,h=dst;iw,ih=sh
 if cen is None:cen=(iw/2,ih/2,iw)
 cx,cy,span=cen
 span=min(iw,ih*w/h,span)
 ht=span*h/w
 x0=clamp(cx-span/2,0,iw-span);y0=clamp(cy-ht/2,0,ih-ht)
 return x0,y0,span,ht
def show(tag,t,dst,cen=None,gamma=1,track=0,op=1,hi=True):
 r=read(tag,track); x0,y0,span,ht=box(r.shape,dst,cen)
 a=stock(tag,round(t*r.fps),gamma,track)
 g.image(a,*dst,tuple(u*r.unit for u in (x0,y0,span,ht)),op,hi)
 x,y,w,h=dst;return lambda u,v:(x+(u-x0)*w/span,y+(v-y0)*h/ht)
def crop_img(tag,t,shape,cen=None,gamma=1):
 r=read(tag);w,h=shape;a=raw(tag,t,gamma)
 x0,y0,span,ht=box(r.shape,(0,0,w,h),cen)
 xx,yy,xx1,yy1=[round(u*r.unit) for u in (x0,y0,x0+span,y0+ht)]
 return cv2.resize(a[yy:yy1,xx:xx1],(w,h),interpolation=cv2.INTER_AREA if xx1-xx>w else cv2.INTER_CUBIC)
def sheet(name,ls,nc=4,w=224,h=144):
 board=np.zeros((math.ceil(len(ls)/nc)*(h+20),nc*w,3),np.uint8)+19
 for j,arg in enumerate(ls):
  k,t,*a=arg;x=j%nc*w;y=j//nc*(h+20)
  board[y:y+h,x:x+w]=crop_img(k,t,(w,h),*a)
  cv2.putText(board,k+' '+str(round(t,3)),(x+6,y+h+14),cv2.FONT_HERSHEY_SIMPLEX,.42,(168,212,255),1,cv2.LINE_AA)
 cv2.imwrite(str(ROOT/'test'/(name+'.jpg')),board,[1,96])
if __name__=='__main__':
 for k in files:
  if k=='full':continue
  r=read(k);print(k,r.shape,round(r.fps,3),round(r.frames/r.fps,2))
 sheet('milk',[('a',ii/30,(656,277,85)) for ii in range(5068,5088)],5,161,208)
 sheet('top',[('b',ii/25,(505,190,217),2.0) for ii in [5141,5158,5165,5173,5186,5201,5213,5242,5263]],3,262,244)
 sheet('field',[('a',t) for t in [6,26,44.1,56.87,60.23,64.43,67.7,73,81,92,109.45,112.8,123.66,132,137,151,168,194,201.6,204.1,205.1,206.07,211,222]],4,240,134)
 sheet('edit',[('live',11.4),('int',95.3),('mos',188),('liu',320),('glass',62.8),('glass',68),('maker',604.66),('maker',624.33),('maker',881.5),('maker',905),('maker',963),('maker',994.6)],3,294,167)

