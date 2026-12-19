"""All drawing coordinates are in a 1920x1080 master, vector antialiasing in Skia."""
import skia as sk, math, numpy as np, functools, os,sys
from math import pi,sin,cos,sqrt,atan2
from pathlib import Path
from functools import lru_cache
from contextlib import contextmanager
INK='122A30'; SUB='39545A'; DARK='0A1B21'; MUTE='557073'; PAPER='F5F1E6'; WHITE='FFFCF1'
RUST='AD3728'; CORAL='F36956'; RED='D33B2C'; TEAL='096C64'; AQUA='72DDCF'; GOLD='F9C267'; BRASS='A26722'
WATER='F9FAF3'; RULE='B6C3B9'; FG='F6F4EC'; MIST='B6CBC9'; OJ='F5A533'
P=['FBFBF3','D83F32','F4A332','502F26','9B511F','F65768','ECC56B','D8A678']
CN='PingFang SC';SER='Songti SC';NUM='DIN Alternate';MONO='Menlo';LAT='Georgia'
R=sk.Rect.MakeXYWH
c=None
@lru_cache(2048)
def color(h):
 if type(h)==int:return h
 if h.startswith('#'):h=h[1:]
 if len(h)==8:return int(h,16)
 return int(h,16)|0xff000000
def alpha(h,a):
 return (max(0,min(255,round(255*a)))<<24)|(color(h)&0xffffff)
def mix(a,b,t):
 a=color(a);b=color(b);return sum((round(((a>>i)&255)*(1-t)+((b>>i)&255)*t)<<i) for i in (0,8,16,24))
def clamp(x,l=0,h=1):return min(h,max(l,x))
def smooth(v,a=0,b=1):
 v=clamp((v-a)/(b-a));return v*v*(3-2*v)
def ease(v,a=0,b=1):return 1-(1-clamp((v-a)/(b-a)))**3
def mid(a,b,p):return a+(b-a)*p
def pulse(t,a,b,w=.18):return min(smooth(t,a,a+w),1-smooth(t,b-w,b))
def lerp_keys(t,arr):
 if t<=arr[0][0]:return arr[0][1:]
 for a,b in zip(arr,arr[1:]):
  if t<=b[0]:return [mid(x,y,(t-a[0])/(b[0]-a[0])) for x,y in zip(a[1:],b[1:])]
 return arr[-1][1:]
@lru_cache(1000)
def paint0(h,w=0):
 p=sk.Paint(Color=h,AntiAlias=True)
 if w:p.setStyle(sk.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeJoin(sk.Paint.kRound_Join);p.setStrokeCap(sk.Paint.kRound_Cap)
 return p
def paint(h,w=0):return h if isinstance(h,sk.Paint) else paint0(color(h),w)
def grad(x,y,xx,yy,cols,pos=None):
 return sk.Paint(Shader=sk.GradientShader.MakeLinear([(x,y),(xx,yy)],[color(h) for h in cols],pos),AntiAlias=True)
def radial(x,y,r,cols,pos=None):
 return sk.Paint(Shader=sk.GradientShader.MakeRadial((x,y),r,[color(h) for h in cols],pos),AntiAlias=True)
@contextmanager
def group(x=0,y=0,s=1,deg=0,opacity=1,clip=None):
 c.save()
 if opacity<.9999:c.saveLayerAlpha(None,round(clamp(opacity)*255))
 if x or y:c.translate(x,y)
 if deg:c.rotate(deg)
 if s!=1:c.scale(s,s)
 if clip:c.clipRect(R(*clip),doAntiAlias=True)
 try:yield
 finally:
  if opacity<.9999:c.restore()
  c.restore()
@contextmanager
def crop(p):
 c.save();c.clipPath(p,doAntiAlias=True)
 try:yield
 finally:c.restore()
def rect(x,y,w,h,col,r=0,sw=0):
 if w<=0 or h<=0:return
 if not r:c.drawRect(R(x,y,w,h),paint(col,sw))
 else:c.drawRoundRect(R(x,y,w,h),r,r,paint(col,sw))
def circle(x,y,r,col,w=0):
 if r>0:c.drawCircle(x,y,r,paint(col,w))
def oval(x,y,rx,ry,col,w=0):
 if rx>0 and ry>0:c.drawOval(R(x-rx,y-ry,2*rx,2*ry),paint(col,w))
def line(x1,y1,x2,y2,col,w=2):c.drawLine(x1,y1,x2,y2,paint(col,w))
def dash(x1,y1,x2,y2,col,w=1.7,d=8,gap=8):
 p=sk.Paint(paint(col,w));p.setPathEffect(sk.DashPathEffect.Make([d,gap],0));c.drawLine(x1,y1,x2,y2,p)
def path(pts,close=False):
 p=sk.Path();p.moveTo(*pts[0])
 for q in pts[1:]:
  if len(q)==2:p.lineTo(*q)
  elif len(q)==4:p.quadTo(*q)
  else:p.cubicTo(*q)
 if close:p.close()
 return p
def draw_path(p,col,w=0):c.drawPath(p,paint(col,w))
def poly(pts,col,w=0,close=None):draw_path(path(pts,not w if close is None else close),col,w)
def arc(x,y,r,a,s,col,w=2):c.drawArc(R(x-r,y-r,2*r,2*r),a,s,False,paint(col,w))
def arrow(x1,y1,x2,y2,col,w=3,tip=12):
 d=atan2(y2-y1,x2-x1);q=cos(d);s=sin(d)
 line(x1,y1,x2-q*tip*.55,y2-s*tip*.55,col,w)
 poly([(x2,y2),(x2-q*tip-s*tip*.56,y2-s*tip+q*tip*.56),(x2-q*tip*.77,y2-s*tip*.77),(x2-q*tip+s*tip*.56,y2-s*tip-q*tip*.56)],col)
def star(x,y,r,col):
 poly([(x,y-r),(x+.12*r,y-.1*r,x+r*.86,y),(x+r*.12,y+.1*r,x,y+r),(x-r*.12,y+.1*r,x-r*.86,y),(x-r*.12,y-r*.1,x,y-r)],col)
@lru_cache(None)
def face(family,w):
 return sk.FontMgr.RefDefault().matchFamilyStyle(family,sk.FontStyle(int(w),5,sk.FontStyle.kUpright_Slant))
@lru_cache(2000)
def font(family,size,w):
 f=sk.Font(face(family,w),size);f.setSubpixel(True);f.setHinting(sk.FontHinting.kNone);f.setEdging(sk.Font.Edging.kAntiAlias);f.setLinearMetrics(True);return f
@lru_cache(8000)
def measure(txt,size,wt=500,ff=CN):
 return font(ff,size,wt).measureText(str(txt))
def text(x,y,t,size=36,col=INK,wt=500,align='l',ff=CN,maxw=None,tracking=0,emb=0):
 if not t:return 0
 t=str(t);m=measure(t,size,wt,ff)+tracking*(len(t)-1)
 if maxw and m>maxw:
  size=round(size*maxw/m,2);m=measure(t,size,wt,ff)+tracking*(len(t)-1)
 f=font(ff,size,wt)
 x-=0 if align=='l' else (m if align=='r' else m*.5)
 # Optical centering for Han stems versus sans numerals
 y+=size*(.351 if ff==CN else .334 if ff==SER else .347)
 p=paint(col)
 if tracking:
  for l in t:
   c.drawString(l,x,y,f,p);x+=f.measureText(l)+tracking
 else:
  c.drawString(t,x,y,f,p)
  if emb>0:c.drawString(t,x,y,f,paint(col,emb))
 return m
def ct(x,y,t,size=36,col=INK,wt=500,ff=CN,maxw=None,**kw):return text(x,y,t,size,col,wt,'c',ff,maxw,**kw)
def rt(x,y,t,size=36,col=INK,wt=500,ff=CN,maxw=None,**kw):return text(x,y,t,size,col,wt,'r',ff,maxw,**kw)
def chip(x,y,t,col=TEAL,bg=WHITE,size=26,pad=16,style='round'):
 w=measure(t,size,600)+pad*2;h=size*1.64
 rect(x-w/2,y-h/2,w,h,bg,h*.48 if style=='round' else 6);ct(x,y-1,t,size,col,600)
def check(x,y,r=16,col=TEAL):
 circle(x,y,r,col);poly([(x-r*.48,y),(x-r*.11,y+r*.36),(x+r*.52,y-r*.4)],WHITE,r*.172)
def cross(x,y,r=16,col=RUST):
 circle(x,y,r,col);line(x-r*.38,y-r*.38,x+r*.38,y+r*.38,WHITE,r*.17);line(x-r*.38,y+r*.38,x+r*.38,y-r*.38,WHITE,r*.17)
def drop(x,y,r,col,outline=None):
 p=path([(x,y-r*1.21),(x+r*.27,y-r*.52,x+r*.76,y-r*.12,x+r*.76,y+r*.34),(x+r*.76,y+r*1.32,x-r*.76,y+r*1.32,x-r*.76,y+r*.34),(x-r*.76,y-r*.12,x-r*.27,y-r*.52,x,y-r*1.21)],True)
 draw_path(p,col)
 if outline:draw_path(p,outline,r*.09)
 arc(x,y+.24*r,r*.49,97,57,alpha(WHITE,.67),max(1,r*.111))
sam=sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kNone)
sharp=sk.SamplingOptions(sk.CubicResampler.Mitchell())
def image(im,x,y,w=None,h=None,src=None,opacity=1,high=False):
 if im is None or opacity<=0:return
 if w is None:w=im.width()
 if h is None:h=im.height()*w/im.width()
 p=None if opacity>=.999 else sk.Paint(Alphaf=clamp(opacity))
 if src:c.drawImageRect(im,R(*src),R(x,y,w,h),sharp if high else sam,p)
 else:c.drawImageRect(im,R(x,y,w,h),sharp if high else sam,p)
def fromarray(ar):
 return sk.Image.fromarray(np.ascontiguousarray(ar),colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kUnpremul_AlphaType,copy=True)
@lru_cache(36)
def fileim(name):
 return sk.Image.MakeFromEncoded(sk.Data.MakeFromFileName(str(name)))
def begin(w=1920,h=1080):
 global c
 surf=sk.Surface(w,h);c=surf.getCanvas()
 return surf
def capture(surf):return surf.makeImageSnapshot()
def save(surf,path,quality=95):
 im=capture(surf);data=im.encodeToData(sk.kJPEG if str(path).endswith('jpg') else sk.kPNG,quality)
 Path(path).write_bytes(bytes(data))
@lru_cache(5)
def board(kind='base'):
 global c
 prev=c
 if kind=='base':
  s=begin();rect(0,0,1280,1080,grad(0,0,1160,1075,['0A1D24','0D252C','0A191F']))
  rect(1280,0,640,1080,grad(0,0,0,1080,['FAF6EB','F2EEE1']))
  rect(1280,0,640,1080,grad(1280,0,1322,0,[alpha('A1845D',.09),alpha('A1845D',0)]))
  rect(0,0,1280,1080,radial(290,520,800,[alpha('3E8F93',.13),alpha('193337',0)]))
 elif kind in ('stage','studio'):
  s=begin(1280,718)
  rect(0,0,1280,718,radial(627,296,710,['244D54','12343C','0A2029']))
  if kind=='stage':
   for i in range(0,1281,50):line(i,0,i,718,alpha('B1E1D4',.048),1)
   for j in range(8,719,50):line(0,j,1280,j,alpha('B1E1D4',.048),1)
  for x,y in [(39,41),(1241,41),(39,678),(1241,678)]:
   line(x-6,y,x+6,y,alpha(AQUA,.35),1.3);line(x,y-6,x,y+6,alpha(AQUA,.35),1.3)
 elif kind=='plot':
  s=begin(640,500);c.clear(0)
  for x in range(40,607,24):
   for y in range(18,490,24):circle(x,y,1.1,alpha(INK,.128))
 im=capture(s)
 if kind not in ('plot',):
  arr=im.toarray(colorType=sk.ColorType.kRGBA_8888_ColorType)
  rng=np.random.default_rng(87)
  noise=rng.normal(0,1.19,arr.shape[:2]).astype('float32')
  arr[:,:,:3]=np.clip(arr[:,:,:3].astype('float32')+noise[:,:,None],0,255)
  im=fromarray(arr)
 c=prev;return im
