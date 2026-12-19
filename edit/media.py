from props import *
from timeline import V,FPS,mmss
import cv2,json,os
cv2.setNumThreads(1)
data=json.loads(Path('edit/positions.json').read_text())
class Clip:
 def __init__(self):
  self.i=-1;self.c=cv2.VideoCapture(str(V),cv2.CAP_FFMPEG,[cv2.CAP_PROP_N_THREADS,3])
  if not self.c.isOpened():self.c=cv2.VideoCapture(str(V))
  assert self.c.isOpened()
 def get(self,f):
  if f!=self.i:
   if f<=self.i or f>self.i+96:
    self.c.set(cv2.CAP_PROP_POS_FRAMES,f)
   else:
    for _ in range(f-self.i-1):self.c.grab()
   ok,a=self.c.read();assert ok,(self.i,f)
   self.im=fromarray(cv2.cvtColor(a,cv2.COLOR_BGR2RGBA)); self.i=f
  return self.im
streams={}
@lru_cache(11)
def original(f,view=0):
 if view not in streams:streams[view]=Clip()
 return streams[view].get(f)
def at(t,view=0):return original(int(clamp(round(t*30),0,6865)),view)
def shot(t,dst=(0,0,1280,718),cx=480,cy=269,width=960,view=0,r=0,hi=False,op=1):
 x,y,w,h=dst
 width=min(width,960,538*w/h)
 hh=h*width/w
 lx=clamp(cx-width*.5,0,960-width);top=clamp(cy-hh*.5,0,538-hh)
 im=at(t,view)
 if r:
  g.c.save();g.c.clipRRect(sk.RRect.MakeRectXY(R(x,y,w,h),r,r),doAntiAlias=True)
 image(im,x,y,w,h,(lx*2,top*2,width*2,hh*2),op,hi)
 if r:g.c.restore()
 return lambda u,v:(x+(u-lx)*w/width,y+(v-top)*w/width)
def position(t,key,center=False):
 if key=='in':return lerp_keys(t,[(28,620,305),(28.8,608,309),(29.47,586,307),(30.2,575,307),(31,603,310),(31.69,629,314),(32.31,622,314),(33.2,584,310),(33.7,605,310),(34.4,586,308)])
 if key=='C':return lerp_keys(t,[(59.26,537,353),(59.5,525,358),(59.9,501,351),(60.3,472,342),(60.55,454,339),(60.8,448,339),(61.0,452,333)])
 if key=='E':return lerp_keys(t,[(67.14,576,389),(67.42,598,387),(67.71,611,383),(68.1,609,382),(68.27,605,365)])
 if key=='wulong':return lerp_keys(t,[(111.5,604,249),(111.93,654,269),(112.4,650,263),(112.88,656,284),(113.45,642,290),(113.89,627,285),(114.2,624,285),(114.44,600,283)])
 d=data[key];row=lerp_keys(t*30,d)
 if center:return row[2:4]
 return row[0:2]
Pours=[
 (43.03,45.73,'A','01   牛奶',1), (55.81,57.53,'B','02   番茄汁',2),
 (59.53,60.94,'C','03   续牛奶',1),(63.61,65.14,'D','04   续番茄汁',2),(67.31,68.28,'E','05   续牛奶',1),
 (80.66,83.79,'mango','芒果汁',3),(94.54,97.43,'cola','可乐',4),
 (111.89,114.18,'wulong','乌龙茶',5),(122.80,125.07,'melon','西瓜汁',6),
 (149.95,151.9,'apple','苹果汁',7),(165.56,168.35,'pearl','先有液流',8)]
def pour_state(t):
 for a,b,k,w,n in Pours:
  if a<=t<b:return n,(t-a)/(b-a)
 return 0,0
def tagged(x,y,r,tx,ty,what,t,op=1,col=GOLD,sz=22):
 if op<=.005:return
 with group(opacity=op):
  r=r*(1.10-.10*op)
  focus(x,y,r,t,col)
  angle=math.atan2(ty-y,tx-x)
  leader(x+math.cos(angle)*r,y+math.sin(angle)*r,tx,ty,what,col,sz)
def separation(t):
 clear=lerp_keys(t,[(203.1,551,223),(203.58,573,229),(203.77,589,234),(203.97,598,214),(204.15,600,209),(204.33,608,205),(204.5,628,201),(204.71,648,185),(205,642,183),(205.4,634,184),(205.95,635,200),(206.3,618,196),(206.8,611,211),(207.4,615,218)])
 white=lerp_keys(t,[(203.1,534,301),(203.65,547,295),(203.88,544,277),(204.1,553,301),(204.3,552,320),(204.46,550,396),(204.56,563,424),(204.69,574,380),(204.88,541,365),(205.05,540,352),(205.28,513,348),(205.47,522,357),(205.78,520,347),(206.1,512,354),(206.56,539,349),(206.82,562,346)])
 return clear,white
def live_marks(t):
 with group(s=4/3):
  for a,b,key,w,num in Pours:
   if a-.22<=t<=b+.14:
    x,y=position(t,key)
    col=GOLD if num not in [2,6] else 'FF947A'
    ty=min(y+102,464);tx=max(128,x-220)
    if key in ['B','C','E','mango','pearl']:tx=x-193;ty=min(y+107,473)
    tagged(x+8,y+13,38 if key in ['A','B','cola'] else 33,tx,ty,w,t,pulse(t,a-.19,b+.115,.18),col,22)
  if 15.5<t<19.8:
   x,y=position(t,'flower')
   tagged(x,y+1,44,x+157,y-62,'瓶口',t,pulse(t,15.55,19.79,.29))
  if 28<t<34.62:
   x,y=position(t,'in')
   tagged(x,y-3,42,x+167,y-35,'橙汁入口',t,pulse(t,28.06,34.54,.29))
  if 39.96<t<41.87:
   a=pulse(t,40.17,41.84,.25)
   x,y=lerp_keys(t,[(40.17,403,318),(40.5,458,318),(41,528,369),(41.5,532,379),(41.8,528,369)])
   with group(opacity=a):
    frame(x,y,111,104,GOLD)
    leader(x-56,y,x-226,y+45,'留意握法',GOLD,22)
  if 70.85<t<74.69:
   a=pulse(t,71.25,74.65,.31)
   with group(opacity=a):mini_label(477,463,'两杯分别递出',23,GOLD)
  if 127.7<t<141.62:
   x,y=position(t,'swap',True);y+=7+12*pulse(t,130.19,136.88,.18)
   op=pulse(t,127.72,141.33,.28)
   # Fade when the seated guest passes in front of the white bottle.
   op*=1-pulse(t,136.80,137.82,.19)
   if op>.02:
    with group(opacity=op):
     frame(x,y,84,164,AQUA)
     leader(x-41,y+51,x-167,y+124,'白瓶',AQUA,22)
   if 130.12<t<137.95:
    x,y=lerp_keys(t,[(130.1,498,306),(130.55,501,309),(130.86,503,312),(131.13,522,314),(131.4,534,314),(131.77,538,305),(132.14,537,303),(132.58,542,291),(133.0,542,288),(133.52,542,283),(134,545,289),(134.39,550,294),(134.79,556,292),(135.25,563,288),(135.68,562,284),(136.12,568,277),(136.48,567,267),(136.82,569,254),(137.1,580,236),(137.4,584,232),(137.72,586,237),(138,577,238)])
    with group(opacity=pulse(t,130.14,137.88,.27)):
     frame(x,y,84,105,GOLD,l=16)
     leader(x+41,y+27,x+151,y+83,'银壶',GOLD,22)
  if 168.25<t<171.43:
   x,y=lerp_keys(t,[(168.25,664,323),(169.1,669,322),(169.6,664,319),(170.3,659,318),(171.08,657,317),(171.31,650,308)])
   tagged(x,y,40,x-207,y+64,'再看杯底',t,pulse(t,168.25,171.29,.18),GOLD,22)
  if 199.43<t<203.44:
   x,y=position(t,'wrap')
   tagged(x,y+5,45,x-190,y-46,'白边松开',t,pulse(t,199.53,203.43,.24))
  if 203.85<t<206.92:
   (x,y),(u,v)=separation(t)
   with group(opacity=pulse(t,203.86,206.9,.25)):
    frame(x,y,138,163,AQUA,l=23)
    leader(x+67,y-59,800,89,'透明瓶',AQUA,22)
    frame(u,v,164 if t<205.15 else 116,127,GOLD,l=23)
    leader(u-72,v-14,305,366,'白色外层',GOLD,22)
  if 217.03<t<219.32:
   x,y=lerp_keys(t,[(217.05,632,245),(217.45,632,276),(217.72,669,286),(218,697,290),(218.34,709,289),(218.66,583,271),(219.01,502,248),(219.28,484,254)])
   with group(opacity=pulse(t,217.08,219.27,.24)):
    frame(x,y+10,183,198,AQUA,l=22)
    leader(x-85,y-39,x-232,y-76,'只递出透明瓶',AQUA,22)
def motion_frame(mode,q):
 n={'turn':83,'explode':68,'nozzle':66,'lift':74,'join':55}[mode];f=int(clamp(q)*n+.5)
 name=Path(f'work/art/{mode}/{f:03}.png')
 if name.exists():return name
 if os.getenv('DRAFT'):
  start,end={'turn':('covered','window'),'explode':('window','split'),'nozzle':('mouth','topview'),'lift':('window','separate'),'join':('separate','naked')}[mode]
  return Path('work/art/'+(start if q<.5 else end)+'.png')
 raise FileNotFoundError(name)
@lru_cache(21)
def modelim(name):
 a=cv2.imread(str(name),-1)
 if a is None:raise IOError(str(name))
 # Smooth stochastic alpha on glass only. Do not soften the printed markings.
 b=a[:,:,3].copy()
 soft=cv2.bilateralFilter(b,7,78,2.35)
 a[:,:,3]=np.where((b>0)&(b<247),soft,b)
 return fromarray(cv2.cvtColor(a,cv2.COLOR_BGRA2RGBA))
def model(name,cx=640,cy=359,scale=1,op=1,q=0):
 if op<=0:return
 p=motion_frame(name,q) if name in ['turn','explode','lift','join','nozzle'] else Path('work/art/'+name+'.png')
 image(modelim(p),cx-640*scale,cy-360*scale,1280*scale,720*scale,opacity=op)
