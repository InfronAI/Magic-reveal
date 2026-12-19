"""The replay panel. Time stamps always refer back to the original performance."""
from layout import *
from workshop import workshop
W=1280
peach='FF9982'
def marker(k,t):
 if k in ('hook','clean','look'):return '精彩回看' if k!='look' or t<2.07 else '三维示意'
 if k in ('streams','pearltime','separate'):return '0.25× 慢放'
 if k=='choose' and t<2.75:return '原片回看'
 if k in ('five','pearlwhere','choose'):return '定格对照'
 if k in ('inlet','return','inspect'):return '局部回看' if k!='return' or t<4.16 else '定格对照'
 if k=='neck':return '0.60× 慢放'
 if k in ('sleeve','hyp','sacks','tips','dry'):return '三维拆解'
 if k in ('pinch','change','refill','pearldrop'):return '原理演示'
 if k=='prompt':return '话术练习'
 if k=='pearlgate':return '装配示意'
 if k=='scale':return '容量估算'
 if k=='limit':return '模型与原片'
 return ''
def screen(sec,tx=54,ty=57,title='原片',col=WHITE,sz=27):
 # Tab with separate DIN digits so they remain stationary in the moving picture.
 tw=measure(title,sz,600);bw=tw+sz*5.15+37
 rect(tx,ty-27,bw,54,alpha('081E26',.85),6)
 text(tx+17,ty,title,sz,col,600);text(tx+tw+35,ty-1,mmss(round(sec*FPS)/FPS,True),sz+3,WHITE,700,ff=NUM)
def match(k,t):
 first=t<2.26
 sec=43.08+t*.94 if first else 55.86+(t-2.26)*.713
 key='A' if first else 'B'
 col=GOLD if first else peach
 x,y=position(sec,key);xx,yy=position((43.08+t*.94 if first else 55.86+(t-2.26)*.713),key)
 # Keep the stream at the same screen position across a match cut.
 xy=shot(sec,cx=xx-100,cy=yy-3,width=537-21*ease(t if first else t-2.26,0,2.2),hi=True)
 local=t if first else t-2.26
 screen(sec)
 a=ease(local,.01,.36)
 bx,by=xy(x+10,y+13)
 tagged(bx,by,84,1058,205,'牛奶' if first else '番茄汁',t,a,col,38)
def hands(sec,t,labels=True,still=False):
 xy=shot(sec,cx=564,cy=266,width=765,hi=True)
 screen(sec,title='定格' if still else '原片')
 (x,y),(u,v)=separation(sec);x,y=xy(x,y);u,v=xy(u,v)
 a=smooth(sec,203.76,203.97)
 if a<.97:
  with group(opacity=1-a):
   frame(*xy(557,257),285,342,GOLD,l=31)
   mini_label(939,365,'注意两只手',32,GOLD)
 if a<=.01:return
 with group(opacity=a):
  frame(x,y,222,270,AQUA,l=40)
  frame(u,v,(239 if sec<205.15 else 183),203,GOLD,l=35)
  if labels:
   leader(x+110,y-78,1079,131,'透明瓶',AQUA,34)
   leader(u-119 if sec<205.15 else u-90,v-38,225,505,'白色外层',GOLD,34)
def double(a,b,t,d1,d2,k1,k2,speed=False):
 rect(0,0,1280,718,DARK)
 for j,(sec,title,k) in enumerate([(a,d1,k1),(b,d2,k2)]):
  x0=644*j;w=636
  col=GOLD if j==0 else peach
  cx,cy=position(sec,k)
  if speed:
   xx,yy=cx-26,cy+18;size=247 if j==0 else 240
   r=77
  else:
   xx,yy=cx-48,cy-20;size=387
   r=58
  if k=='in':xx,yy=cx-48,cy-40
  xy=shot(sec,(x0,0,w,718),xx,yy,size,view=3+j,hi=True)
  rect(x0,510,w,208,grad(0,510,0,718,[alpha(DARK,0),alpha(DARK,.88)]))
  secname='原片' if speed else '定格'
  screen(sec,x0+28,47,secname,col=col,sz=24)
  u,v=xy(cx+(10 if k!='in' else 0),cy+(14 if k!='in' else -5))
  focus(u,v,r,t,col)
  ct(x0+w*.5,651,title,39,col,600)
def fiveframe(t):
 image(board('studio'),0,0)
 n=sum(t>=v for v in [.06,.59,1.06,1.58,2.03])
 for i,sec in enumerate([44.10,56.87,60.26,64.22,67.73]):
  x=36+244*i
  key='ABCDE'[i];cx,cy=position(sec,key)
  on=i<n;col=GOLD if i%2==0 else peach
  width=177 if i<2 else 152
  xy=shot(sec,(x,123,232,412),cx+3,cy+17,width,view=5,hi=True,r=7)
  if not on:rect(x,123,232,412,alpha(DARK,.83),7)
  if on:
   focus(*xy(cx+7,cy+13),43 if i<2 else 36,t,col)
   line(x+4,546,x+228,546,col,4)
  ct(x+116,69,f'{i+1:02}',47,col if on else MUTE,700,NUM)
  ct(x+116,595,mmss(round(sec*30)/30,True),30,FG if on else MUTE,700,NUM)
  ct(x+116,654,('白','红')[i%2] if on else '',35,col,600)
def nectar(k,t):
 if k=='return' and t>=4.16:return double(30.66,82.4,t,'开场倒入橙汁','后来倒出芒果汁','in','mango')
 inlet=k=='inlet'
 sec=(28.45+t*.913) if inlet else (80.79+t*.68)
 x,y=position(sec,'in' if inlet else 'mango')
 xy=shot(sec,cx=526 if inlet else 500,cy=267 if inlet else 263,width=501-32*ease(t,0,4.2),hi=True)
 screen(sec)
 bx,by=xy(x,y-3) if inlet else xy(x+7,y+13)
 tagged(bx,by,91 if inlet else 73,1029 if inlet else 1040,208 if inlet else 170,'橙汁倒入' if inlet else '芒果汁',t,ease(t,0,.34),GOLD,34)
def choices(t):
 if t<2.75:
  sec=108.49+min(t,2.43)
  shot(sec)
  screen(sec,988)
  for j,(st,w) in enumerate([(.15,'可乐'),(.57,'西瓜汁'),(1.15,'乌龙茶'),(1.7,'奶茶')]):
   a=ease(t,st,st+.22)
   if a>0:
    x=241+j*264
    with group(x,605+20*(1-a),opacity=a):
     mini_label(0,0,'“'+w+'”',34,GOLD if j==2 else WHITE)
  return
 double(112.96,123.67,t,'先倒乌龙茶','再倒西瓜汁','wulong','melon')
 if t<4.65:rect(644,0,636,718,alpha(DARK,.58*(1-smooth(t,4.25,4.65))))
def pearlview(k,t):
 if k=='pearltime':
  sec=168.76+t*.25
  xy=shot(sec,cx=625,cy=265,width=362,hi=True)
  x,y=lerp_keys(sec,[(168.4,666,319),(169.15,666,321),(169.7,664,318),(170.32,658,318)])
  screen(sec)
  u,v=xy(x,y)
  tagged(u,v,104,383,475,'留意杯底' if sec<169.50 else '深色颗粒',t,1,GOLD,33)
 else:
  for j,sec in enumerate([167.66,170.18]):
   x=644*j;xx,yy=(667,321) if not j else (659,318)
   xy=shot(sec,(x,0,636,718),xx-3,yy-39,201,view=3+j,hi=True)
   screen(sec,x+28,47,'定格',sz=24)
   rect(x,552,636,166,grad(0,552,0,718,[alpha(DARK,0),alpha(DARK,.94)]))
   ct(x+318,651,'已有奶茶' if j==0 else '可见深色颗粒',37,WHITE if not j else GOLD,600)
   if j:focus(*xy(xx,yy),102,t,GOLD)
def neckview(t):
 sec=199.79+t*.6
 xy=shot(sec,cx=558,cy=267,width=477,hi=True)
 screen(sec);u,v=position(sec,'wrap')
 tagged(*xy(u,v+5),105,1012,199,'看白边' if sec<201.65 else '开口变宽',t,1,GOLD if sec<201.65 else AQUA,33)
def passed(t):
 if t<3.17:
  sec=217.27+t*.99
  shot(sec);screen(sec,988);live_marks(sec)
  if sec>=219.27:mini_label(309,611,'传递的是透明瓶',32,AQUA)
 else:
  for j,sec in enumerate([205.64,221.5]):
   x=644*j
   cx,cy=(518,344) if j==0 else (359,298)
   xy=shot(sec,(x,0,636,718),cx,cy-25,383 if j==0 else 528,view=3+j,hi=True)
   screen(sec,x+28,47,'定格',sz=24)
   frame(*xy(cx,cy),233 if j==0 else 342,220 if j==0 else 285,GOLD if j==0 else AQUA,l=30)
   mini_label(x+318,643,'外层被收拢' if j==0 else '透明瓶被传看',34,GOLD if j==0 else AQUA)
def studio(t,style='studio'):
 image(board(style),0,0)
def turn(t,dur,hook):
 studio(t)
 q=clamp((t-(.05 if hook else 1.0))/(2.77 if hook else 3.08))
 model('turn',640,347,1,q=q)
 if q<.44:
  with group(opacity=1-smooth(q,.25,.44)):
   leader(763,383,1019,338,'正面 · 白纸',GOLD,33)
 if q>.78:
  with group(opacity=smooth(q,.78,.96)):
   leader(573,446,269,378,'白色水',AQUA,34)
   leader(699,400,1008,319,'红色水',peach,34)
   if not hook:leader(627,103,914,95,'两个出口',GOLD,32)
def rigview(t,dur):
 studio(t)
 z=.96+.076*smooth(t,0,dur)
 model('rig',scale=z)
 def tag(x,y,tx,ty,txt,col=GOLD):
  leader(640+(x-640)*z,359+(y-359)*z,tx,ty,txt,col,35)
 tag(546,421,261,464,'白色水',AQUA)
 tag(665,421,1005,464,'红色水',peach)
 v=ease(t,1.51,2.16)
 if v>.001:
  with group(opacity=v):
   tag(581,206,272,173,'一号软管',AQUA)
   tag(633,201,1011,173,'二号软管',peach)
def spout(t,dur,key):
 studio(t)
 if key=='tips':q=clamp((t-.96)/3.28)
 elif key=='rim':q=clamp((t-1)/2.8)
 else:q=1-clamp((t-2.5)/2.64)
 model('nozzle',q=q)
 with group(opacity=1-smooth(q,.03,.22)):
  leader(551,216,263,159,'白管出口',AQUA,33)
  leader(602,223,1013,122,'红管出口',peach,33)
  leader(578,353,236,434,'独立管夹',GOLD,31)
 if q>.65:
  a=smooth(q,.65,.91)
  with group(opacity=a):
   leader(698,230,1049,176,'真瓶口',AQUA,36)
   leader(460,290,206,195,'两个管口',GOLD,34)
   focus(487,303,62,t,GOLD)
   if key=='tips':mini_label(980,572,'并排，各走各的',32,GOLD)
   elif key=='dry':mini_label(999,565,'水不经过瓶内',32,AQUA)
   else:mini_label(987,572,'略高于瓶沿',32,GOLD)
def layerparts(t):
 studio(t)
 q=clamp((t-1.18)/3.1)
 model('explode',640,mid(351,322,smooth(q)),mid(1,.91,smooth(q)),q=q)
 if q>.72:
  for j,(x,w) in enumerate([(343,'透明空瓶'),(624,'背板和水袋'),(939,'白纸外套')]):
   a=ease(t,3.48+.27*j,4.09+.27*j)
   if a<=0:continue
   with group(opacity=a):
    star(x-89-measure(w,31,600)/2+65,663,9,AQUA if j!=1 else GOLD)
    ct(x,663,w,32,AQUA if j!=1 else GOLD,600)
def room(t):
 studio(t,'stage')
 # Full annulus. The shell is exaggerated in the drawing and distinguished from the 2 mm example.
 model('bottle',303,308,.82)
 for yy in (149,547):dash(389,yy,508,yy,MIST,2)
 arrow(455,293,455,149,GOLD,3,15);arrow(455,381,455,547,GOLD,3,15)
 ct(456,336,'20 cm',33,GOLD,600)
 ct(303,638,'假设有效高度',32,FG,600)
 v=smooth(t,.86,2.29)
 x=887;y=299;r=174
 circle(x,y,r+19,alpha(GOLD,.16*v));circle(x,y,r+19,GOLD,3*v+.01)
 circle(x,y,r,'113E46');circle(x,y,r,AQUA,3)
 line(x,y,x+r,y,AQUA,3);circle(x,y,5,AQUA);ct(x+86,y-31,'4 cm',34,AQUA,600)
 if v>.01:
  arc(x,y,r+9,-92,359*v,alpha(GOLD,.67),16)
  with group(opacity=v):
   leader(x+129,y-131,1102,94,'2 mm',GOLD,29)
   ct(x,y+65,'从上往下看',27,MIST,500)
 ct(888,537,'夹层厚度已放大',26,MIST,500)
 a=smooth(t,2.68,3.42)
 with group(opacity=a):ct(888,632,'π × (4.2² − 4²) × 20 ≈ 103 mL',36,GOLD,600)
def limits(t):
 studio(t)
 x=307
 model('window',x,307,.84)
 xy=shot(205.14,(617,42,619,547),529,263,498,r=10,hi=True)
 ct(x,648,'少量色水的复现模型',33,GOLD,600)
 ct(927,648,'原片没有展示内部',33,AQUA,600)
 screen(205.14,633,82,'定格',sz=23)
def insert(k,t,d):
 if k=='hook':match(k,t)
 elif k=='clean':hands(203.22+t*.569,t)
 elif k=='look':
  if t<2.07:hands(204.74,t,still=True)
  else:turn(t-2.07,d-2.07,True)
 elif k=='streams':double(43.49+t*.25,55.82+t*.25,t,'第一杯 · 牛奶','第二杯 · 番茄汁','A','B',True)
 elif k=='five':fiveframe(t)
 elif k=='hyp':turn(t,d,False)
 elif k=='sacks':rigview(t,d)
 elif k in ('tips','dry','rim'):spout(t,d,k)
 elif k in ('inlet','return'):nectar(k,t)
 elif k=='choose':choices(t)
 elif k in ('pearltime','pearlwhere'):pearlview(k,t)
 elif k=='neck':neckview(t)
 elif k=='separate':hands(203.21+t*.25,t)
 elif k=='inspect':passed(t)
 elif k=='sleeve':layerparts(t)
 elif k=='scale':room(t)
 elif k=='limit':limits(t)
 else:workshop(k,t,d)
