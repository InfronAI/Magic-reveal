"""Timed mechanical illustrations for the small-volume learning model."""
from layout import *
PEACH='FFA78C'
GLASS='BCE4DF'
def stage(plain=False):image(board('studio' if plain else 'stage'),0,0)
def label(nm,x,y,size=32,col=WHITE):
 ct(x,y,nm,size,col,600)
def numeral(num,x,y,sz=36,col=GOLD):
 ct(x,y,num,sz,col,700,NUM)
def marker_step(i,x,y,nm,active=True):
 col=GOLD if active else MIST
 numeral(f'{i:02}',x,y,37,col)
 line(x+34,y-13,x+34,y+13,alpha(col,.52),1.6)
 text(x+60,y,nm,31,col,600)
def liquid(x,y,cy,co,t,start,end,width=13,tail=.45):
 # Gravity bends the jet down. On closure the last droplet falls before the spouts move.
 if t<start:return
 if t<end:
  frac=clamp((t-start)/.114)
  stream(x,y,x+2,cy,co,t,frac,width,True)
  if frac>.96:
   oval(x+2,cy,14+5*sin(t*24),4.5,alpha(WHITE,.51),1.8)
 elif t<end+tail:
  u=clamp((t-end)/tail)
  if u<.23:
   poly([(x,y+2+(cy-y-3)*(u/.23)**2),(x+2,cy)],co,width*.92)
  if u<.90:drop(x,y+6+(cy-y-7)*(u/.90)**2,7.8,co,alpha(WHITE,.46))
  else:oval(x+2,cy,10+(u-.9)*130,5,alpha(WHITE,.62*(1-u)/.1),2)
def bench(t,k,d):
 stage()
 # Time bases are continuous at the joins. 6+8+6+8+6 mL yields 18 mL white, 16 mL red.
 lesson=k not in ('pinch','change')
 if lesson:
  z={'height':-7.433333333,'bench':0,'bench2':7.6,'dose':14.0333333333}[k]+t
  events=[(4.05,6.58,0,1.90),(10.19,12.95,1,.60),(14.65,15.15,0,.21),(15.85,16.35,1,.21),(17.05,17.55,0,.21)]
  move=[(2.46,3.49,-1),(8.88,9.91,2),(14.15,14.58,-2),(15.39,15.78,2),(16.57,16.97,-2)]
  start=0
 else:
  z=t+(5.233333333 if k=='change' else 0)
  events=[(2.4,5.693333333,0,1.48),(7.98333333,9.4,1,.45)]
  move=[(7.22,7.87,2)]
  start=-1
 slide=start+sum((smooth(z,a,b)*p for a,b,p in move))
 xpair=640+143*slide
 join=smooth(t,.86,3.3) if k=='height' else 1
 raiseby=62*(1-smooth(t,3.48,5.5)) if k=='height' else 0
 levels=[0,0];active=-1
 for a,b,j,tail in events:
  if a<z<b:active=j
  levels[j]+=(6 if j==0 else 8)*smooth(z,a+.085,b+min(.24,tail*.56))
 if k=='height':
  state='管头并排固定' if t<3.37 else '袋子举高，管口向下'
 elif k=='pinch':state='管口低于水袋' if active<0 else '只松开白管'
 elif k=='change':state='夹紧白管' if t<1 else '等尾滴落下' if t<1.99 else '对准右杯' if t<2.75 else '只松开红管'
 elif k=='bench':state='两夹关紧，先看漏不漏' if t<2.58 else '移到左杯上方' if t<4.05 else '第 1 次 · 白' if t<6.58 else '夹紧白管'
 elif k=='bench2':state='等最后一滴落完' if t<1.28 else '移动管口' if t<2.54 else '第 2 次 · 红' if t<5.35 else '夹紧红管'
 else:state='第 3 次 · 白' if t<1.61 else '第 4 次 · 红' if t<2.84 else '第 5 次 · 白' if t<4.26 else '完成五次倾倒'
 chip(640,72,state,DARK,GOLD,32,27)
 for j,sgn in enumerate((-1,1)):
  x=640+sgn*312; y=135+raiseby
  col=[WATER,RED][j];accent=[AQUA,PEACH][j]
  v=active==j
  opened='松开' if v else '夹紧'
  # Both tips stay apart even while lashed together.
  tip=xpair+sgn*(16+68*(1-join))
  stem=tip+sgn*51
  points=[(x,y+104),(x,300+raiseby*.25,stem,260+raiseby*.73,stem,326),(stem,362),(stem,391,tip,379,tip,417)]
  hose(points,col,z,v,True,17)
  level=(30 if j==0 else 25)-levels[j]
  bag(x,y,1.115,col,j+1,level/34,True)
  valve(stem,340,v,1.27,True)
  tx=142 if not j else 1139
  label('白色水' if j==0 else '红色水',tx,127,31,accent)
  if lesson:numeral(('%.0f'%round(level))+' mL',tx,179,33,FG)
  if k!='height':chip(tx,340,('白管' if j==0 else '红管')+' · '+opened,INK if v else GOLD,AQUA if v else '25464E',28,18)
  if k!='height':
   dash(tx-sgn*105,340,stem+sgn*53,340,alpha(accent,.6),2)
   circle(stem+sgn*48,340,4,accent)
  cx=640+sgn*143
  floor(cx,630,108,15,True);cup(cx,540,1.21,col,levels[j]/25,True,marks=lesson)
  lab='左杯' if j==0 else '右杯'
  if lesson:
   label(lab,cx-49,666,28,MIST)
   numeral(f'{int(round(levels[j]))} mL',cx+39,666,33,accent if levels[j] else MIST)
  else:label(lab,cx,666,30,accent)
  for a,b,side,tail in events:
   if side!=j or z<a or z>=b+tail:continue
   liquid(tip,422,540+1.21*(63-levels[j]*117/25),col,z,a,b,13,tail)
 if join>.12:
  with group(opacity=join):
   rect(xpair-31,397,62,11,'479088',4)
   rect(xpair-31,397,62,11,MIST,4,1.7)
 if k=='height':
  if t>3.1:
   with group(opacity=ease(t,3.14,3.79)):
    for y in [96+raiseby,418]:dash(1004 if y<200 else 935,y,1060,y,MIST,2)
    arrow(1042,236+raiseby*.5,1042,96+raiseby,AQUA,3,14)
    arrow(1042,268+raiseby*.5,1042,418,AQUA,3,14)
    numeral('10–15 cm',1145,248+raiseby*.5,35,AQUA)
  elif t>.66:focus(640,400,84+62*(1-join),t,GOLD,ease(t,.66,1.1)*(1-smooth(t,2.88,3.1)))
 if k=='dose' and t>4.24:
  for j,x in enumerate([497,783]):
   v=ease(t,4.26+j,4.52+j)
   if v>.02:check(x+(-108 if j==0 else 108),544,24*v,TEAL)
def funnel(t):
 stage()
 # Front of the bottle looks solid to the audience. A second, reversible route remains outside it.
 bottle(419,411,1.49,True,dark=True)
 label('透明瓶',419,437,36,AQUA);label('保持空瓶',419,492,30,MIST)
 v=smooth(t,.13,2.85);run=t<2.85
 hose([(667,236),(667,320),(667,370,816,293,816,405)],OJ,t,run,True,21)
 bag(816,508,1.23,OJ,3,.03+.72*v,True,True)
 valve(667,289,run,1.72,True)
 u=smooth(t,3.61,4.91)
 if u<.999:
  with group(667+69*u,170-87*u,1,0,1-u):
   poly([(-106,-26),(106,-26),(18,42),(15,84),(-15,84),(-18,42)],'81AAA7')
   poly([(-106,-26),(106,-26),(18,42),(15,84),(-15,84),(-18,42),(-106,-26)],GLASS,3.1)
   oval(0,-26,105,17,'254F52');oval(0,-26,105,17,GLASS,3.3)
   if run:oval(0,-26,92*(1-smooth(t,2.12,2.8)),13,OJ)
   leader(51,-5,269,-4,'可拆小漏斗',GOLD,31)
  if run:
   a=58+27*v
   with group(404,82,1,0):
    r=math.radians(a);x0=.88*(52*cos(r)+60*sin(r));y0=.88*(52*sin(r)-60*cos(r))
    cup(0,0,.88,OJ,(63-y0/.88)/117,True,angle=a)
    poly([(x0-4,y0),(173,y0,234,38+v*6,262,62)],OJ,10)
 else:
  focus(667,226,37,t,GOLD);leader(704,216,963,122,'灌入口兼出水口',GOLD,30)
 leader(716,289,948,271,'开夹灌水' if run else '夹紧停流',AQUA if run else GOLD,33)
 text(961,475,'第三袋',32,MIST,600);text(958,538,f'{round(20*v)} mL',46,GOLD,700,ff=NUM)
 line(205,656,992,656,alpha(GLASS,.34),2)
def twochoices(t):
 stage(True)
 # The choice is genuinely free because both offered options are already loaded.
 q=smooth(t,3.27,4.18)
 for j,x in enumerate([397,883]):
  c=[WATER,RED][j];a=smooth(t,j*.32,.85+j*.32)
  floor(x,519,164,26,True);cup(x,367,2.04,c,.69*a,True)
  label('白色' if j==0 else '红色',x,579,37,AQUA if not j else PEACH)
  if q>.05:
   with group(opacity=q):
    arc(x,368,175,-130,82,alpha(AQUA if j==0 else PEACH,.52),3)
    arc(x,368,175,52,76,alpha(AQUA if j==0 else PEACH,.52),3)
    star(x+156,275,18,AQUA if not j else PEACH)
 ct(640,366,'或',55,GOLD,900,SER)
 if q<.97:
  with group(opacity=1-q):
   ct(640,99,'先备好两种颜色',47,FG,900,SER)
 if q>.02:
  with group(opacity=q):
   ct(640,99,'“红的和白的，先来哪一种？”',47,GOLD,900,SER)
def bean(x,y,r=13):
 circle(x,y,r,radial(x-r*.45,y-r*.5,r*1.4,['A97752','58392B','2B1D18']))
 circle(x,y,r,alpha('F3B67D',.48),1.5)
 oval(x-r*.25,y-r*.34,r*.269,r*.16,alpha('FFF4DC',.65))
def pipe_tube(opening):
 # Local axis points from the sealed end to the shutter.
 rect(-146,-44,295,88,grad(0,-44,0,44,['457A81','518A90','387177','346469']),5)
 poly([(149,-44),(-144,-44),(-150,-44,-150,-36),(-150,36),(-150,44,-144,44),(149,44)],GLASS,3.1)
 line(-143,-33,146,-33,alpha(WHITE,.42),5)
 rect(-162,-53,26,106,TEAL,6);rect(-162,-53,26,106,GLASS,6,2.3)
 for j in (-1,1):
  rect(135,37*j-5,50,10,'569995',3);rect(135,37*j-5,50,10,GLASS,3,1.7)
 rect(152,-113-opening,12,177,GOLD,4)
 rect(146,-127-opening,24,19,'CC8D45',4);rect(146,-127-opening,24,19,GOLD,4,2)
def beans(t,k):
 stage()
 if k=='pearlgate':
  v=smooth(t,3.17,4.51)
  with group(587,365,1.95):
   pipe_tube((1-v)*127)
   for j in range(3):
    a=smooth(t,1.12+.46*j,2.36+.36*j)
    bean(mid(257+37*j,-101+35*j,a),mid(1,26,a),14.1)
  leader(273,320,181,166,'封死',AQUA,32)
  label('粗吸管',564,200,35,GLASS)
  if t<3:
   arrow(1059,283,927,283,GOLD,4,16);label('装入干豆',1038,218,31,GOLD)
  else:
   leader(896,354,1102,251,'插入挡片' if t<4.7 else '挡住开口',GOLD,32)
  with group(opacity=smooth(t,1.86,2.76)):
   leader(463,428,510,555,'3 颗干豆',GOLD,32)
  with group(opacity=smooth(t,4.14,5.04)):
   text(740,604,'两条胶带留出插槽',29,AQUA,600)
   arrow(862,564,856,457,AQUA,3,14)
 else:
  p=smooth(t,2.01,3.14);v=smooth(t,3.50,4.07)
  w=smooth(t,.38,3.29);amt=.58*w
  cx=643;cy=515;sz=2.24
  floor(cx,673,183,22,True)
  cup(cx,cy,sz,P[7],amt,True)
  hose([(393,-13),(393,98),(393,170,577,76,577,217),(577,272)],P[7],t,.29<t<3.28,True,24)
  valve(393,94,.29<t<3.28,1.57,True)
  liquid(577,280,cy+(63-117*amt)*sz,P[7],t,.29,3.28,15,.31)
  x=mid(837,693,p);y=mid(202,180,p)
  with group(x,y,1,p*90):
   pipe_tube(145*v)
   for i,j in enumerate([2,1,0]):
    a=clamp((t-3.98-i*.135)/.56)
    bx=mid(-98+36*j,132-i*28,smooth(p,.05+.10*i,.78+.065*i))
    by=mid(26,[16,-11,21][i],p)
    if a<=0:bean(bx,by,14.1)
  for i,endx in enumerate([682,634,596]):
   a=clamp((t-3.98-i*.135)/.56)
   if a<=0:continue
   by=[16,-11,21][i]
   u=(t-3.98-i*.135-.56)
   bx=mid(x-by,endx,smooth(a,.32,1))
   yy=mid(y+132-28*i,cy+120+(7 if i==1 else 0),a*a)
   if u>0:yy-=17*max(0,sin(min(u,.24)/.24*pi))*(1-min(u,.24)/.24)
   bean(bx,yy,14.1)
  if t<2.22:
   leader(502,139,193,285,'先倒米色水',GOLD,34)
   label('干豆暂时留在管内',967,392,30,GLASS)
  elif t<4.51:
   if p>.85:
    arrow(875,294,1056,294,GOLD,4,17);label('抽开挡片',980,231,32,GOLD)
   else:label('开口朝下',996,351,35,GOLD)
  else:
   leader(729,559,1044,504,'后落入干豆',GOLD,34)
   label('仅作演示，不可食用',262,626,28,MIST)
def workshop(k,t,d):
 if k in ('pinch','change','height','bench','bench2','dose'):bench(t,k,d)
 elif k=='refill':funnel(t)
 elif k=='prompt':twochoices(t)
 elif k in ('pearlgate','pearldrop'):beans(t,k)
 elif k in ('parts','fill','prime','refilltwo'):preparation(t,k,d)
 elif k in ('base','pockets','cover','takeoff'):assembly(k,t,d)
 elif k=='test':bottletest(t,d)
 elif k=='verify':confirmed(t,d)
 elif k=='fix':issues(t,d)
 elif k=='plus':morecolors(t,d)
 elif k=='outro':recap(t,d)
 else:raise KeyError(k)
def injector(x,y,s=1,col=WATER,v=0):
 # Needle-free filling syringe. Its nose is the origin.
 with group(x,y,s):
  poly([(-61,-21),(-30,-12),(1,-10),(1,10),(-30,12),(-61,21)],'A3CFCB')
  poly([(-61,-21),(-30,-12),(1,-10),(1,10),(-30,12),(-61,21)],GLASS,2.6)
  rect(-301,-42,243,84,'325860',8);rect(-301,-42,243,84,GLASS,8,3)
  a=mid(-282,-70,v)
  rect(a+8,-36,-62-(a+8),72,col,3)
  rect(a-15,-37,21,74,INK,4);rect(a-15,-37,21,74,GLASS,4,1.4)
  rect(a-274,-12,257,24,'679C99',3);rect(a-274,-12,257,24,GLASS,3,2.6)
  rect(a-290,-48,17,96,TEAL,7);rect(a-290,-48,17,96,GLASS,7,2.7)
  rect(-317,-59,16,118,TEAL,6);rect(-317,-59,16,118,GLASS,6,2.5)
  for i in range(11):
   xx=-83-i*19.2
   line(xx,-38,xx,-14 if i%2==0 else -22,INK if xx>a and col==WATER else MIST,2)
def preparation(t,k,d):
 stage()
 if k=='parts':
  ct(640,84,'红白两色练习',48,FG,900,SER)
  for j,x in enumerate([319,741,1037]):
   glow=ease(t,1.56 if j==0 else 4.18 if j==1 else 5.40,2.18 if j==0 else 4.68 if j==1 else 6.0)
   with group(opacity=.55+.45*glow):
    if j==0:
     for i,dx in enumerate([-100,100]):
      c=[WATER,RED][i]
      bag(x+dx,354,1.13,c,i+1,.02,True,True)
      hose([(x+dx,238),(x+dx,160,x+dx*.39,196,x+dx*.39,143)],'8BB9B6',t,False,True,12)
     label('带管软袋 × 2',x,506,32,GOLD if glow>.5 else MIST)
    elif j==1:
     for i,dq in enumerate([-64,66]):valve(x,300+dq,i==0,2.30,True)
     label('止流夹 × 2',x,506,32,GOLD if glow>.5 else MIST)
    else:
     for i in [-1,1]:cup(x+66*i,354,1.09,WATER,0,True,marks=True)
     label('透明量杯 × 2',x,506,32,GOLD if glow>.5 else MIST)
  for x in (573,867):line(x,173,x,487,alpha(MIST,.37),2)
  line(132,560,1153,560,alpha(MIST,.29),1.4)
  injector(711,629,.60,WATER,.32)
  text(768,628,'无针灌装器',30,FG,600)
 elif k=='fill':
  idx=0 if t<3.72 else 1
  amt=[30,25][idx];col=[WATER,RED][idx]
  u=smooth(t,1.38,3.43) if not idx else smooth(t,3.79,5.47)
  a=smooth(t,5.63,6.04)
  cx=704
  bag(cx,484,1.69,col,idx+1,.883*u if not idx else .735*u,True,True)
  hose([(565,127),(cx-27,127,cx,138,cx,201),(cx,308)],col,t,0<u<1,True,19)
  valve(cx,223,True,1.66,True)
  injector(565-53*a,127,.88,col,u)
  leader(367,160,241,283,'无针灌装器',GOLD,30)
  leader(746,223,977,185,'管夹先松开',AQUA,31)
  label('一号袋' if not idx else '二号袋',991,396,35,MIST)
  numeral(f'{round(amt*u):02} mL',991,474,68,AQUA if not idx else PEACH)
  if t<5.9:
   text(146,485,'从管口灌入',36,FG,600)
   arrow(148,536,414,536,GOLD,3.2,17)
  else:
   with group(opacity=ease(t,5.86,6.32)):
    cross(159,488,25,RUST);text(209,488,'严禁饮用',41,'FFA07F',600)
    text(139,560,'只用色水模拟饮料',32,MIST,500)
 elif k=='prime':
  v=smooth(t,1.19,3.69);c=t>=6.83
  cx=630
  hose([(cx,349),(cx,115)],WATER,t,False,True,38)
  # A visible translucent bubble travels up to the lip.
  if v<.998:
   for i in range(3):
    h=338+i*49-269*smooth(t,1.01+i*.25,2.95+i*.25)
    if h>=120 and h<350:circle(cx,h,9,'64B3AF');circle(cx-1.5,h-2.8,3,WHITE)
  valve(cx,222,not c,2.21,True)
  oval(cx,115,19,6,TEAL);oval(cx,115,19,6,GLASS,2.8)
  # A compliant pouch deforms slightly under pressure.
  with group(cx,505):
   g.c.scale(1-.09*v,1)
   bag(0,0,1.56,WATER,1,.86+.115*v,True,True)
  if t>3.48:
   u=smooth(t,3.48,4.23)
   oval(cx,114,19*u,17*u,WHITE)
   focus(cx,110,51,t,GOLD,u)
   leader(cx+48,95,896,74,'第一滴',GOLD,33)
  if not c:
   arrow(326+48*v,525,468+48*v,525,AQUA,5,19)
   arrow(934-48*v,525,792-48*v,525,AQUA,5,19)
   label('轻挤',320,458,34,AQUA)
   label('轻挤',943,458,34,AQUA)
  else:
   check(883,420,23);text(923,421,'已夹紧',32,AQUA,600)
  arrow(422,300,422,121,GOLD,4.2,17)
  label('管口朝上',280,178,34,GOLD)
  if t>4.33:
   with group(opacity=ease(t,4.33,4.94)):
    line(713,115,872,115,MIST,2);line(713,222,872,222,MIST,2)
    arrow(830,163,830,115,GOLD,3,13);arrow(830,175,830,222,GOLD,3,13)
    text(897,167,'1–2 cm',43,GOLD,600)
  if c:label('另一袋也照做',269,548,33,FG)
 else:
  for j,x in enumerate([392,888]):
   n=[12,9][j];inc=[18,16][j];col=[WATER,RED][j]
   a=smooth(t,.6+.28*j,2.54+.2*j)
   amt=n+inc*a
   close=t>3.86
   bag(x,374,1.42,col,j+1,amt/34,True,True)
   hose([(x,95),(x,237)],col,t,.01<a<.99,True,17)
   valve(x,151,not close,1.54,True)
   if t>3.32:oval(x,91,10,8,col)
   label('白色水' if not j else '红色水',x-135,170,32,AQUA if j==0 else PEACH)
   numeral(str(round(amt))+' mL',x,562,52,FG)
   label('补入约 '+str(inc)+' 毫升' if not close else '排气后夹紧',x,631,31,GOLD if not close else AQUA)
   if close:check(x+106,149,21)
  line(640,105,640,617,alpha(MIST,.31),1.8)
def assembly(k,t,d):
 stage(True)
 if k=='base':
  model('bottle',221,309,.85)
  a=smooth(t,.25,1.02)
  # A paper template includes the carrier tab. The flexible sheet bends around the cylinder.
  rect(136,263,169,284,alpha(AQUA,.072),6)
  for y in [263,547]:dash(126,y,480,y,MIST,2)
  arrow(380,378,380,263,GOLD,3,15);arrow(380,434,380,547,GOLD,3,15)
  label('直筒段',376,405,28,GOLD)
  with group(opacity=.36+.64*a):
   shape=[(513,263),(609,263),(609,100),(671,100),(671,263),(767,263),(767,547),(513,547),(513,263)]
   poly(shape,grad(513,100,767,547,['287C79','1F5860','153D46']));poly(shape,GLASS,3.0)
   rect(610,101,60,160,alpha(AQUA,.23))
   dash(612,264,668,264,MIST,2)
   if t>.83:
    with group(opacity=ease(t,.84,1.34)):leader(642,139,914,92,'留窄片固定软管',GOLD,31)
   for y in (299,504):
    for x in (533,747):rect(x-3,y-12,6,24,DARK,3)
   ct(640,401,'软背板',32,GLASS,600)
  with group(0,18*(1-a),opacity=.35+.65*ease(t,1.5,2.2)):
   model('base',1026,364,.703)
   leader(1092,532,1162,417,'绑带',GOLD,27)
   arrow(801,402,867,402,GOLD,3,15)
  for x,txt in [(221,'按瓶身量高度'),(640,'展开裁剪'),(1026,'弯曲后绑紧')]:ct(x,642,txt,32,FG,600)
 elif k=='pockets':
  if t<3.00:
   # Three sides of tape and an open loading edge.
   rect(333,100,515,513,grad(333,100,854,612,['28585C','40827C','25505A']),21)
   rect(333,100,515,513,GLASS,21,2.5)
   rect(544,24,93,91,'347671',4)
   poly([(544,101),(544,24),(637,24),(637,101)],GLASS,3.2)
   for i,x in enumerate([479,702]):
    y=257;v=clamp((t-.44-.29*i)/1.53)
    rect(x-93,y,186,294,alpha(GLASS,.21),4)
    line(x-82,y+14,x-82,y+257,alpha(WHITE,.3),4)
    for j in range(3):
     a=clamp(v*3-j);bx,by,ex,ey=[(x-93,y,x-93,y+294),(x-93,y+294,x+93,y+294),(x+93,y+294,x+93,y)][j]
     if a>0:line(bx,by,mid(bx,ex,a),mid(by,ey,a),GOLD,13)
    dash(x-93,y,x+93,y,FG,3,8,8)
    arrow(x,143,x,212,AQUA,4,16)
   leader(703,257,1016,201,'上边开口',AQUA,32)
   leader(794,454,1044,488,'三边贴牢',GOLD,32)
   label('薄膜',194,330,33,GLASS)
   arrow(243,361,407,388,GLASS,3,16)
  else:
   q=.815*clamp((t-3.64)/3.22)
   model('join',q=q)
   if t<4.8:
    with group(opacity=1-smooth(t,4.04,4.77)):
     leader(350,434,157,356,'袋子',AQUA,31)
     leader(911,402,1099,305,'空瓶',GLASS,31)
   if t>5.56:
    with group(opacity=ease(t,5.56,6.32)):
     leader(621,245,953,176,'软管向上',GOLD,33)
 elif k=='cover':
  if t<2.65:
   model('join',q=.805+.195*clamp(t/1.66))
   for j,y in enumerate([311,626]):
    with group(opacity=ease(t,.81+j*.49,1.36+j*.49)):
     leader(702,y,1001,y-60,'扣紧上方绑带' if not j else '扣紧下方绑带',GOLD,31)
  else:
   q=clamp((t-3.43)/2.84)
   model('turn',q=q)
   if q<.35:
    with group(opacity=1-smooth(q,.16,.35)):
     leader(762,380,1029,292,'白纸遮住正面',GOLD,32)
   if q>.78:
    with group(opacity=smooth(q,.78,.97)):
     leader(644,101,961,124,'手指能碰到管夹',AQUA,33)
     leader(788,443,1043,511,'背面留口',GOLD,32)
     frame(632,139,169,173,AQUA,l=21)
 elif k=='takeoff':
  if t<2.2:
   bottletest(t,d,True);return
  q=clamp((t-2.2)/5.13)
  i=round(96*q)
  pts=pins()
  if os.getenv('DRAFT'):
   i=min((f for f in range(97) if Path(f'work/art/withdraw/{f:03d}.png').exists()),key=lambda v:abs(v-i))
  _,px,py,bx,by,tx,ty,gx,gy,ux,uy=pts[i]
  model(f'withdraw/{i:03d}')
  
  if t<3.44:
   with group(opacity=1-smooth(t,3.02,3.44)):
    for y in (339,632):
     arrow(832,y,721,y,GOLD,4,19)
    label('松开上下绑带',959,479,32,GOLD)
  elif t<4.74:
   with group(opacity=pulse(t,3.44,4.74,.16)):
    focus(px,py+10,47,t,AQUA)
    leader(px-34,py+22,301,228,'拨开管头',AQUA,33)
  elif t<6.43:
   with group(opacity=pulse(t,4.74,6.43,.19)):
    leader(bx-53,by-22,273,414,'按住外套',GOLD,33)
    arrow(901,454,901,211,AQUA,4,17)
    label('向上提瓶',903,152,33,AQUA)
  else:
   a=ease(t,6.43,6.92)
   with group(opacity=a):
    leader(bx-10,by,273,485,'水袋留在外套上',GOLD,32)
    leader(gx,gy,990,127,'透明瓶取出',AQUA,32)
    leader(tx+26,ty-10,982,336,'检查纸巾',FG,31)
@lru_cache(None)
def pins():return json.loads(Path('work/art/withdraw/pins.json').read_text())
def tissue(x,y,s=1,angle=-9):
 with group(x,y,s,angle):
  poly([(-39,-47),(-19,-38),(-4,-47),(14,-39),(39,-47),(36,36),(23,46),(-2,39),(-31,45),(-42,36)],'FCFAEE')
  poly([(-39,-47),(-19,-38),(-4,-47),(14,-39),(39,-47),(36,36),(23,46),(-2,39),(-31,45),(-42,36),(-39,-47)],'94B4AF',2)
  poly([(-18,-37),(-2,-8),(-27,42),(1,21),(20,42),(14,-38)],'D6E4DF',3.5)
  rect(-16,-56,34,21,alpha(AQUA,.57),3);rect(-16,-56,34,21,alpha(TEAL,.63),2,1.8)
def bottletest(t,d,off=False):
 stage()
 end=13.0
 z=end if off else t
 a=smooth(z,3.04,5.6)*(1-smooth(t,1.03,1.99) if off else 1)
 angle=121*a
 base=6.66;step=1.2
 now=int(clamp(math.floor((z-base)/step),0,4))
 counts=[0,0];flows=[];active=-1
 motion=0
 for j in range(5):
  side=j%2;start=base+j*step;stop=start+.60
  motion+=([0,1,-1,1,-1][j])*smooth(z,start-.39,start-.02)
  counts[side]+=smooth(z,start+.06,stop+.08)
  if start<=z<stop:active=side
  if start<=z<stop+.195:flows.append((start,stop,side))
 # Rigid rotation around the centre of the bottle. Streams fall in world space only after the tip is below the pouch.
 bx=403+70*a+239*motion;by=314-78*a;sz=1.37
 co=cos(math.radians(angle));si=sin(math.radians(angle))
 def world(x,y):return bx+(x*co-y*si)*sz,by+(x*si+y*co)*sz
 cxs=[650,889];cy=547
 for i,xx in enumerate(cxs):
  floor(xx,633,114,15,True);cup(xx,cy,1.19,[WATER,RED][i],counts[i]*[.24,.32][i],True,marks=True)
  label('左杯' if not i else '右杯',xx,671,29,AQUA if i==0 else PEACH)
 # Side view with a cross section of the hanging sleeve and tissue visible through the PET wall.
 with group(bx,by,sz,angle):
  bottle(0,0,1,True,dark=True)
  tissue(0,82,.68)
  m=smooth(z,2.13,2.98)
  if m>0:
   with group(opacity=m):
    poly([(-90,-54),(-98,157),(95,157),(98,-54)],alpha(DARK,.52))
    poly([(-90,-54),(-98,157),(95,157),(98,-54)],AQUA,2.7)
    for j,sign in enumerate([-1,1]):
     c=[WATER,RED][j];x=sign*46;tip=53+19*j
     hose([(x,-22),(x,-81,tip,-54,tip,-121),(tip,-155),(tip+7,-171)],c,z,active==j,True,8)
     # Soft bags collapse as water leaves. Their fill stays against the outlet.
     remaining=1-counts[j]*[.2,.32][j]
     with group(x,-16):
      g.c.scale(1,.46+.54*remaining)
      bag(0,75,.687,c,j+1,.945,True,True)
     valve(tip,-117-21*j,active==j,.53,True)
    for y in (-25,140):
     rect(-96,y,191,11,'27585B',3);rect(-96,y,191,11,GLASS,3,1.2)
 for start,stop,side in flows:
  x,y=world(60+19*side,-171)
  dest=cy+1.19*(63-117*counts[side]*[.24,.32][side])
  liquid(x,y+5,dest,[WATER,RED][side],z,start,stop,12,.194)
 if off:
  chip(900,83,'两夹关紧' if t<1.06 else '瓶身扶正',INK,GOLD,32,25)
 elif t<2.3:
  leader(*world(22,64),775,237,'把纸巾贴在内壁',GOLD,32)
  label('用一小段胶带固定',889,319,31,MIST)
 elif t<5.98:
  x,y=world(70,-171)
  if t<4.79:
   label('向杯子倾斜',937,174,36,GOLD)
   arc(477,280,245,-75,57,GOLD,4)
   arrow(707,192,721,224,GOLD,4,17)
  else:
   leader(x,y,963,291,'管口低于水袋',GOLD,33)
   dash(741,132,839,132,GLASS,2);dash(741,y,839,y,GLASS,2)
   arrow(781,148,781,y-13,GLASS,3,15)
 else:
  label('五次试倒',176,435,33,MIST)
  for j in range(5):
   on=z>=base+step*j
   xx=101+67*j
   circle(xx,524,25,([WATER,RED][j%2] if on else '24484F'));circle(xx,524,25,GLASS if (on or j!=now) else GOLD,2)
   ct(xx,524,('白红'[j%2] if on else str(j+1)),24,INK if on and not j%2 else WHITE,600)
  text(98,605,'停滴后再换杯',31,GOLD,600)
def confirmed(t,d):
 stage(True)
 floor(373,530,281,32,True)
 for j,x in enumerate((238,509)):
  cul=[WATER,RED][j];amount=[18,16][j]
  cup(x,372,1.96,cul,amount/25,True,marks=True)
  numeral(f'{amount} mL',x,570,43,AQUA if not j else PEACH)
  a=ease(t,.17+.39*j,.63+.38*j)
  if a>.05:check(x,161,25*a,TEAL)
 label('两杯不串色',376,651,33,FG)
 line(680,134,680,592,alpha(MIST,.25),2)
 model('bottle',934,313,.864)
 tissue(934,416,1.03)
 u=smooth(t,1.14,1.91)
 if u>.01:
  focus(934,415,75,min(t,3.8),GOLD,u)
  with group(opacity=u):
   leader(994,375,1110,219,'干纸巾',GOLD,32)
   check(934,329,24)
 label('瓶内保持干燥',934,651,33,FG)
def issues(t,d):
 stage()
 line(640,98,640,622,alpha(MIST,.31),2)
 for j,x in enumerate((318,949)):
  a=(1-smooth(t,3.38,3.91)) if not j else smooth(t,3.41,3.93)
  with group(opacity=.48+.52*a):
   label('管口一直滴水' if not j else '管口不出水',x,79,39,PEACH if not j else GOLD)
   if j==0:
    close=t>2.61
    hose([(x,160),(x,405)],RED,t,False,True,38)
    valve(x,272,not close,2.31,True)
    oval(x,401,19,6,RED);oval(x,401,19,6,GLASS,2.6)
    if not close:
     z=(t%.69)/.69
     drop(x,409+132*z*z,14,RED)
     if t>1.11:
      arrow(109,272,210,272,GOLD,4,16);arrow(527,272,426,272,GOLD,4,16)
    else:check(x+115,414,26)
    label('重新夹紧，检查接头',x,615,34,FG)
   else:
    v=smooth(t,4.63,5.56);u=smooth(t,5.91,6.95)
    y=309-108*u
    xx=x-84
    active=t>6.41
    hose([(xx,y+76),(xx,y+168,xx+45,y+86,x+27,400-23*u),(x+88,435-58*u-116*(1-v)),(x+128,449-17*u),(x+128,476)],WATER,t,active,True,14)
    bag(xx,y,.87,WATER,1,.75-.22*smooth(t,6.51,7.8),True)
    if v<.97:focus(x+69,360,71,t,GOLD,1-v)
    if t>5.51:arrow(x-209,351,x-209,167,AQUA,4,16)
    if active:stream(x+128,475,x+128,542,WATER,t,clamp((t-6.4)*6),10,True)
    label('理直软管，抬高水袋',x,615,34,FG)
def morecolors(t,d):
 stage()
 for i in range(8):
  row=i//4;j=i%4
  x=218+j*281;y=222+row*273
  v=ease(t,.12*i,.59+.12*i)
  with group(x,y+19*(1-v),opacity=v):
   col=P[i] if i else WATER
   hose([(-41,-76),(-35,-110),(19,-115,25,-104,71,-104),(89,-104)],col,t,False,True,11)
   bag(-41,5,.79,col,i+1,.81 if i==0 else (.69 if i==1 else .56),True,True)
   z=smooth(t,4.76,5.68)
   xclip=53+(-1 if (j+row)%2==0 else 1)*z*21
   valve(xclip,-104,False,.925,True,90)
   text(41,-23,names[i] if i!=7 else '奶茶',30,FG,600)
   text(41,31,['30','25'][i]+' mL' if i<2 else '20 mL',31,GOLD if i!=2 else OJ,700,ff=NUM)
  if j<3 and i%4<3:line(x+174,y-92,x+174,y+65,alpha(MIST,.18),1.5)
 line(107,352,1159,352,alpha(MIST,.37),1.5)
 label('八袋共 175 毫升，第三袋在开场时灌入',643,650,32,MIST)
def recap(t,d):
 stage(True)
 # Reread the original visual evidence before holding on the removable parts and a final checklist.
 q=smooth(t,4.20,4.81)
 if q<1:
  for j,(sec,key) in enumerate([(44.10,'A'),(56.96,'B')]):
   cx,cy=position(sec,key)
   x=42+610*j
   xy=shot(sec,(x,42,584,522),cx-42,cy+20,308,view=3+j,r=8,hi=True)
   col=AQUA if not j else PEACH
   focus(*xy(cx+8,cy+14),68,min(t,3.8),col)
   label('第一杯 · 牛奶' if not j else '第二杯 · 番茄汁',x+292,633,34,col)
  rect(598,245,83,83,INK,41)
  arrow(610,286,670,286,GOLD,4,18)
 if q>0:
  with group(opacity=q):
   stage(True)
   model('split',640,321,.91)
   for i,(x,word) in enumerate([(347,'透明瓶'),(627,'软袋和管夹'),(940,'可拆外套')]):
    label(word,x,654,34,AQUA if i!=1 else GOLD)
