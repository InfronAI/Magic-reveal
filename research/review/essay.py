"""Shots use native frames. Slowdowns hold source frames, with no synthesized in-betweens."""
from design import *
def picbox(x,y,w,h,title,subtitle='',dark=True):
 rule(x,y+h+21,w,B3 if dark else P3)
 text(x,y+h+60,title,29,PI if dark else TX,600,maxw=w*.49 if subtitle else w)
 if subtitle:rt(x+w,y+h+60,subtitle,23,LIGHT if dark else NEUT,500,maxw=w*.5)
def under(x,y,s,col=MUST):text(x,y,s,24,col,600)
def pad(x,y,w,h):rect(x,y,w,h,PI)
def context(type_,source):
 header(type_,source)
def info(title,body,base='',over='核对',c=MUST,x=1340,y=208,w=505,ref=''):
 under(x,y,over,c)
 rule(x,y+54,w,B3)
 tt=title.split('|')
 for i,z in enumerate(tt):song(x,y+134+78*i,z,58,PI,w)
 hi=y+134+len(tt)*78+34
 lines(x,hi,body.split('|'),50,32,'CFDADC',w)
 if base:
  rule(x,779,w,B3)
  lines(x,819,base.split('|'),41,27,c,w)
 if ref:label(x,904,ref,21,LIGHT,500,w)
def video(tag,u,sub,cen=None,lab='',gamma=1,tc=None,track=0):
 dst=64,161,1204,677
 wh=shown(tag,u,dst,cen,gamma,track,lab=lab)
 picbox(*dst,sub,timecode(u) if tc is None else tc)
 return wh
def split(x,w,tag,u,cen,cap,mark=None,gamma=1,track=0,lab='',right='',y=161,h=677):
 wh=shown(tag,u,(x,y,w,h),cen,gamma,track,mark=mark,lab=lab)
 picbox(x,y,w,h,cap,right)
 return wh
def pair(w=879):return [(64,w),(1856-w,w)]
def flatcap(x,w,tag,sub,top=859):
 rule(x,top,w,B3);text(x,top+43,tag,31,PI,600,maxw=w*.7);rt(x+w,top+44,sub,23,LIGHT,500,maxw=w*.37)
def closeinfo(x,y,name,tail):
 song(x,y,name,56,PI,550);label(x,y+78,tail,30,LIGHT)
def clipplate(u,k,s):
 flag(85,197,timecode(u)+'   '+s,PI,sz=23)
def stamp(x,y,txt):
 rect(x,y,124,43,RED,4);ct(x+62,y+20,txt,22,PI,600)
def lit(t,a=.3,b=1):return smooth(t,a,b)
def intro(k,t,d):
 p=t/d
 if k=='ask':
  context('一只空瓶能证明什么？','原片回看   /   饭局结尾')
  u=min(223.77,218.37+t*.92)
  video('a',u,'朋友正在转动透明瓶',lab='现场回看')
  info('朋友拿到了|什么？','把交出去的物件，|和留下的物件分开看。','从传看倒回撕开一刻','问题',MUST)
 elif k=='sleeve':
  context('一只空瓶能证明什么？','原片回看   /   外层分开')
  u=min(204.7,202.65+t/3)
  dst=(64,161,1204,677)
  wh=video('a',u,'白色外层与透明瓶分开',(558,257,471),lab='1/3 速' if u<204.7 else '定格')
  if u>=204.39:
   with group(opacity=smooth(u,204.39,204.69)):
    (x,y),(a,b)=media.separation(u)
    xx,yy=wh(x,y);aa,bb=wh(a,b)
    bracket(xx,yy,241,244,MUST);bracket(aa,bb,245,172,MINT)
  info('透明瓶向上，|白套向下。','拆开前，两样东西叠在一起。|拆开后，只有瓶子被传看。','看清了透明瓶。|外层的内侧仍未展示。','现场观察')
 elif k in ['call','real1']:
  context('刘谦怎么称呼这个节目？','本人原声   /   2023 年 6 月直播片段' if k=='real1' else '资料回看   /   2023 年 6 月直播片段')
  if k=='call':
   u=4.64+t; lab='直播画面'
  else:u=sc.originals[k][1]+t;lab='刘谦原声'
  video('live',u,'刘谦谈巡演节目',lab=lab,tc='BV1XP411v7CF　'+timecode(u))
  if k=='real1':
   info('“魔瓶”','他把白色瓶子和魔壶|区分开来。','看过银壶的解释，|还要核对白瓶的收尾。','本人用词',MINT)
  else:
   info('白瓶，|还是银壶？','有人问巡演能不能|看到魔壶。','听他怎样纠正叫法。','节目名称',MINT)
 elif k=='paper':
  context('“一格一格的”是构造说明吗？','封面新闻   /   杜恩湖采访　2019 年 3 月 10 日')
  u=187.01+t*.84
  wh=show('a',u,(64,161,727,677),(521,221,472))
  picbox(64,161,727,677,'饭局中的爷爷故事',timecode(u))
  pad(821,161,1035,677)
  stamp(880,212,'采访原话');text(1046,231,'刘谦回应饭局视频',27,NEUT,550)
  rule(880,293,908)
  song(872,378,'“有关爷爷的故事是改编。”',54,TX,925)
  song(872,480,'“个中秘密我是不能公开透露的。”',50,TX,925)
  rule(880,571,908)
  lines(884,636,['视频中“里面一格一格的”是故事的一部分。','这篇采访没有确认白瓶的内部分隔。'],61,34,NEUT,898)
  rt(1794,783,'刊载于 2019 年 3 月 11 日　·　新浪转载',24,RED)
  flatcap(821,1035,'采访与表演台词要分开读','两段节引')
def bubbles(x,y,ps,selected=0):
 for i,(name,col) in enumerate(ps):
  dx=x+i*153
  circle(dx,y,43,col)
  circle(dx,y,43,alpha(PI,.56),2)
  ct(dx,y,name,30,TX if col==PI else PI,600)
  if i==selected:
   circle(dx,y,56,MUST,3.5);arrow(dx,y-95,dx,y-66,MUST,3,12)
def triple(t,d,again=False):
 clips=[(44.1,(736,359,135),'第一次 · 白',SEA),(56+26/30,(568,245,130),'第二次 · 红',RED),(60+7/30,(481,357,128),'第三次 · 白',SEA)]
 for j,(u,cen,name,col) in enumerate(clips):
  x=64+j*605
  q=clamp(t*.42-j*.59,-.19,.23) if not again else 0
  at=u+q*(1-smooth(t,4,4.4))
  if not again:
   at=u+min(0,q)
   if j==0:at=u
   if j==1:at=u+min(0,(t-1.9)*.21)
   if j==2:at=u+min(0,(t-3.3)*.18)
  dst=(x,161,581,677)
  wh=show('a',at,dst,cen,track=j)
  x1,y1=wh(*[(735,338),(570,235),(481,350)][j])
  if not again and t>3.46 and j==1:bracket(x1,y1,126,152,MUST,lit(t,3.5,4),4)
  if again and j in (0,2):flag(x+24,207,'同一种颜色',MINT)
  if not again and j==1 and t>=1.9:flag(x+23,205,'尚未入杯',MUST)
  picbox(*dst,name,timecode(at))
def orderfig(t,d):
 # A comparison of the outputs for two hypotheses, not a blueprint.
 for j,(x,w) in enumerate(pair()):
  rect(x,162,w,478,B2,9)
  under(x+44,213,'假设一   /   可以往回切' if j==0 else '假设二   /   只能往前放',MINT if j==0 else MUST)
  rule(x+44,264,w-88,B3)
  song(x+44,334,'两种液体，选三次' if j==0 else '按顺序准备三份',46,PI,700)
  n=int(t>1.75)+int(t>3.47)
  if j==0:
   bubbles(x+354,490,[('白',PI),('红',RED)],n%2)
   arc(x+432,490,94,40,100,LIGHT,2)
  else:
   bubbles(x+288,490,[('白',PI),('红',RED),('白',PI)],n)
  for ii,cc in enumerate([PI,RED,PI]):
   xx=x+284+ii*152
   if ii<=n:
    circle(xx,758,26,cc);circle(xx,758,26,alpha(PI,.55),2)
   else:circle(xx,758,26,LIGHT,2)
   if ii!=2:arrow(xx+49,758,xx+100,758,LIGHT,2,10)
  label(x+44,757,'看见的顺序',26,LIGHT)
  rule(x,848,w,B3)
  label(x,895,['再要白色，可以回到第一路。','第三份装的也可以是白色。'][j],29,PI)
def switching(k,t,d):
 if k=='flow':
  context('颜色在哪里变了？','饭局原片   /   第一次红色液流')
  u=min(56+26/30,55.46+t*.33)
  wh=video('a',u,'从瓶口看向杯沿',(546,244,303-98*ease(t,0,4)),lab='放大回看')
  if t>4.12:
   x,y=wh(569,235);bracket(x,y,126,156,MUST,lit(t,4.24,4.76))
  info('先别看杯底。','只看液体离开瓶口、|还没碰到杯子的这一段。','这里能判断颜色，|无法判断味道。','观察位置')
 elif k=='triple':
  context('颜色在哪里变了？','饭局原片   /   三次出水并排看　·　按原片时间排列')
  triple(t,d)
 elif k=='topup':
  context('第四次，留意红杯里的液面','谦君一法刘谦工作室   /   BV1Y4411z7wW　·　同一机位，时间以工作室版为准')
  for j,(f,cen,name,px,py) in enumerate([(1590,(490,246,137),'给红杯续杯前',487,256),(1635,(539,247,108),'瓶口下有一小段暗红',544,239),(1648,(533,233,137),'杯中液面升高',535,242)]):
   x=64+j*605
   u=studio_pts[f]
   if j==1:
    u=studio_pts[round(1600+35*clamp((t-.95)/3.24))]
   wh=split(x,581,'studio',u,cen,name,right=timecode(u),track=j)
   if j==1 and t>4.17:
    xx,yy=wh(px,py);bracket(xx,yy,148,118,MUST,smooth(t,4.17,4.56),3.5)
   if j!=1 and t>5.91:
    xx,yy=wh(px,py)
    with group(opacity=smooth(t,5.91,6.47)):
     line(xx-159,yy,xx-80,yy,MINT,3.5)
     line(xx+75,yy,xx+161,yy,MINT,3.5)
     flag(x+22,201,'看红色液面',MINT,sz=23)
 elif k=='contrast':
  context('杯底染色能解释这一幕吗？','左　魔术趣玩方信自制教学      /      右　刘谦饭局原片')
  if t<2.88:u=70.1+t
  else:u=min(78.84,74.75+(t-2.88)*.6)
  xx=[(0,210,390,480),(2.85,210,390,480),(2.89,240,460,480),(5.15,246,443,441),(7.0,246,451,410),(9.9,239,451,430)]
  split(64,839,'glass',u,lerp_keys(t,xx),'方信 · 杯中预加色素',right='BV1KXFCe4E7v')
  flag(83,198,'先处理杯子' if t<2.88 else '先看杯口' if t<5.65 else '透明水入杯',MINT,sz=22)
  where=split(937,919,'a',56+26/30,(565,247,158),'饭局 · 红色已在杯外',right='00:56.87',lab='原片定格')
  x,y=where(569,235);bracket(x,y,146,161,MUST)
 elif k=='again':
  context('第三股白色液体，来自第一格吗？','画面可以辨认颜色   /   储液位置不可见')
  triple(t,d,True)
 elif k=='preload':
  context('相同的出水顺序，两种不同的做法','逻辑示意   /   不代表实演内部')
  orderfig(t,d)
def essay(f):
 z=sc.now(f);k=z.k;t=z.tick(f);d=z.d
 rect(0,0,1920,1080,B)
 if k in ('rests','rounds','twocalls','realA','real3','answer'):
  from sequence import rests
  rests(k,t,d)
 elif k in ('knuckle','control'):
  from sequence import gripscreen
  gripscreen(k,t,d)
 elif k=='overlip':
  from upright import demonstrate
  demonstrate(t,d)
 elif k=='inlet':
  from sequence import inlet
  inlet(t,d)
 elif k in ('dinner','stage','revealask'):press(k,t,d)
 elif k in ('workshop','reflection','side'):phoenix(k,t,d)
 elif k in ('lab','tilt','zip'):testing(k,t,d)
 elif f<sc.timeline['flow'].start:intro(k,t,d)
 elif f<sc.timeline['antique'].start:switching(k,t,d)
 elif f<sc.timeline['maker'].start:past(k,t,d)
 elif f<sc.timeline['gao'].start:replica(k,t,d)
 elif f<sc.timeline['resolve'].start:unmask(k,t,d)
 else:ending(k,t,d)
 if k!='credits':
  caption(sc.caption(f),960,993,1730,46)
  timeline(65,1050,1790,(f-sc.LIVE)/30,(sc.N-sc.LIVE)/30)
 else:
  if t>d-.75:rect(0,0,1920,1080,alpha('070C11',smooth(t,d-.75,d)))


@lru_cache(2)
def plate_art(file):
 a=cv2.imread('research/sources/'+file,cv2.IMREAD_GRAYSCALE)
 return g.fromarray(np.dstack([np.full(a.shape,k,np.uint8) for k in (23,39,49)]+[255-a]))
def historic(t):
 context('从一个出酒嘴，选三种酒','《Hocus Pocus Junior》　1635 年版   /   据原书木刻图')
 rect(64,161,954,677,PI,5)
 im=plate_art('1635.png')
 image(im,162,187,735,637,high=True)
 for i,(x,y) in enumerate([(234,119),(264,118),(292,124)]):
  if t>3:
   with group(opacity=smooth(t,3+.39*i,3.38+.39*i)):
    circle(162+x*1.47,187+y*1.47,14,RED,3)
 if t>5.4:
  with group(opacity=smooth(t,5.4,5.86)):
   xx,yy=162+269*1.47,187+67*1.47
   oval(xx,yy,79,36,RED,3)
   line(xx+79,yy,xx+155,yy,RED,2)
   label(xx+167,yy,'旋转的嘴',25,RED,600)
 picbox(64,161,954,677,'原书示意图','Project Gutenberg　34375')
 x=1084
 under(x,201,'装在一个桶里的三格酒',MUST)
 rule(x,248,772,B3)
 song(x,328,'用转动来对准出口',57,PI,760)
 lines(x,428,['两道隔板把桶内分成三格。','每格各有一条管、一个通气孔。'],52,33,'D3DEDD',759)
 for j,(nc,s) in enumerate([('P','左格'),('Q','中格'),('R','右格')]):
  xx=x+105+250*j; yy=647
  a=smooth(t,2.1+j*.46,2.65+j*.46)
  with group(opacity=.48+.52*a):
   circle(xx,yy,51,B3);ct(xx,yy,nc,46,PI,600,LAT);ct(xx,yy+98,s+'气孔',26,LIGHT)
 rule(x,859,772,B3);text(x,899,'转动上方的嘴，接通想要的那一管。',29,MUST,600)
def cells(t):
 context('不转瓶嘴，手指也能选液','霍夫曼《Modern Magic》   /   第 373–375 页')
 rect(64,161,726,677,PI,5)
 image(plate_art('fig205.jpg'),150,237,545,440,high=True)
 text(109,760,'图 205　手指按在瓶身的小气孔上',32,TX,550,maxw=639)
 picbox(64,161,726,677,'原书握法插图','Project Gutenberg　58057')
 x=828;w=1028
 rect(x,161,w,677,B2,5)
 label(x+40,213,'倒置后的工作原理',30,PI,600);rt(x+w-40,214,'省略中央空腔',23,LIGHT)
 rule(x+40,262,w-80,B3)
 for j,hue in enumerate(['EE9962','B74034','598E9B']):
  xx=x+237+j*279;yy=404
  # Animated pinhole opens on one chamber. Narrow outlets illustrate air locking.
  a=smooth(t,6.84,7.39) if j==1 else 0
  q=clamp((t-7.25)/4.92) if j==1 else 0
  with group(xx,yy):
   outline=[(-12,-31),(-12,-6),(-78,-6),(-78,181),(-13,207),(-13,261),(13,261),(13,207),(78,181),(78,-6),(12,-6),(12,-31)]
   fillheight=54+q*117
   poly([(-75,fillheight),(-75,178),(-10,204),(-10,260),(10,260),(10,204),(75,178),(75,fillheight)],hue)
   line(-74,fillheight,74,fillheight,alpha(PI,.75),2)
   poly(outline,'C7D6D5',3)
   rect(-41+a*79,-49,82,18,'F4C69D',9)
   if a>.5:
    arrow(0,-80,0,26,MINT,3.6,15)
    for i in range(2):
     yy1=(t*84+55*i)%112
     circle((i*2-1)*10,yy1+10,6,alpha(MINT,(1-yy1/125)*a),2.5)
    line(0,264,0,264+75*smooth(t,7.26,7.85),hue,12)
    for m in range(3):
     q0=(t*1.35+m/3)%1;circle(0,275+72*q0,4,alpha(PI,.45))
    ct(-48,-69,'进气',23,MINT,600)
    ct(0,383,'松开',28,MINT,600)
   else:ct(0,383,'封住',28,LIGHT,550)
 picbox(x,161,w,677,'每格单独补气','据文字绘制的原理简图')
def straw_ex(t,d):
 context('两根细吸管，试试补气的作用','原理实验   /   只用色水　·　不要饮用')
 rect(64,161,1240,677,PI,5)
 stages=[(0,'插入色水'),(3.97,'封住上口'),(5.6,'提起吸管'),(7.03,'移到托盘'),(8.18,'先松左边'),(9.83,'再松右边')]
 which=bisect_right([i[0] for i in stages],t)-1
 text(112,221,stages[which][1],35,TX,600)
 if t<5:rt(1256,224,'开口在上下两端',24,NEUT)
 # The two beakers remain on the table throughout.
 line(118,742,1254,742,'BEB7A8',2.5)
 poly([(735,698),(753,735),(1218,735),(1236,698)],NEUT,4)
 text(939,781,'托盘',26,NEUT,550)
 for i,col in enumerate(['CB4932','1E8791']):
  cx=265+i*245
  with group(cx,735):
   rect(-83,-155,166,151,alpha(col,.28),3)
   poly([(-87,-213),(-87,-11),(-87,0,-76,0),(76,0),(87,0,87,-11),(87,-213)],NEUT,3)
   line(-83,-155,83,-155,col,2)
   line(-61,-45,-61,-114,alpha(PI,.72),3)
  ins=smooth(t,1.2,3.46);cap=smooth(t,3.96+i*.14,4.48+i*.14)
  lift=smooth(t,5.21,6.47);drift=smooth(t,6.43,7.65)
  out=t-7.96-1.87*i;op=smooth(out,0,.29)
  x=cx+594*drift;bottom=495+191*ins-202*lift;top=bottom-237
  ht=min(106,max(0,bottom-580+202*lift))*(1-smooth(out,.22,1.16))
  with group(x,0):
   line(-15,top,-15,bottom,TX,3);line(15,top,15,bottom,TX,3)
   if ht>0:rect(-12,bottom-ht,24,ht,col,2)
   if cap>0:
    with group(opacity=cap):
     dx=op*94
     rect(dx-44,top-28,88,28,'ECA473',12)
     rect(dx-31,top-19,29,11,'FCD1AD',6)
   if op>.5 and out<1.95:
    arrow(0,top-46,0,top+57,SEA,3.7,12)
   if out>.28:
    for q in range(9):
     age=(out-.27-q*.095)/.56
     if 0<=age<1:drop(0,bottom+11+age**1.65*(720-bottom),9,col)
    a=smooth(out,.71,1.8)
    if a>.001:oval(0,725,81*sqrt(a),7*a,col)
 picbox(64,161,1240,677,'补气实验示意','为便于观察，动作放慢')
 x=1354
 under(x,201,'自己动手试',MUST)
 rule(x,252,502,B3)
 for i,z in enumerate([['两杯色水、两根细吸管','和一个空托盘。'],['吸管竖直插入，封住上端，','再把两根一起提起。'],['移到托盘上方，依次松手，','看哪根先流。']]):
  y=328+i*147
  col=MINT if (i==0 and which==0 or i==1 and 1<=which<=2 or i==2 and which>=3) else PI
  lines(x,y,z,47,30,col,495)
 rule(x,780,502,B3);lines(x,827,['若提前漏水，换更细的管，','确认上口没有漏气。'],44,27,LIGHT,499)
def reservoir(t,d):
 context('一开始灌入的液体，后来去了哪里？','左　霍夫曼的原书描述      /      右　饭局原片')
 rect(64,161,813,677,PI,5)
 under(113,222,'旧式金属瓶',RED);rule(113,273,712,P3)
 song(113,340,'进中央，先倒回',49,TX,691)
 # Central space and two surrounding compartments. The original contains 3-5.
 with group(260,585,.994):
  bare(0,0,1.25,TX)
  for j in [-1,1]:
   rect(-70 if j==-1 else 31,-14,39,145,'C07750',8)
   line(j*48,-15,j*23,-81,'C07750',9)
   line(j*23,-81,j*23,-124,'C07750',9)
  v=1-smooth(t,3.9,6.3)
  rect(-19,132-v*189,38,v*189,'4F91B2')
  arrow(0,-50,0,-205,'296D8E',3,14)
  line(23,7,148,7,'296D8E',2)
  line(65,94,148,94,RED,2)
 text(425,594,'中央空腔临时盛水',30,BL,600)
 text(425,676,'周围隔格保留酒液',30,RED,600)
 rt(824,787,'据文字绘制　·　剖面示意',24,NEUT)
 picbox(64,161,813,677,'中央的水先倒回去','原书第 374 页')
 u=min(33.73,27.65+t*.64)
 wh=split(913,943,'a',u,(571,293,455),'饭局里没有展示橙汁原样倒回',right=timecode(u))
 if t>5.35:flag(944,206,'灌入后去向未明',MUST)
def past(k,t,d):
 if k=='antique':historic(t)
 elif k=='vent':cells(t)
 elif k=='straw':straw_ex(t,d)
 else:reservoir(t,d)


def balloon_fig(t):
 x=1332;w=517
 under(x,206,'复演者说明的装液方法',MINT)
 rule(x,257,w,B3)
 yy=311
 for i,(n,ml) in enumerate([('上段',130),('中段',120),('下段',150)]):
  y=yy+60+123*i
  with group(x+72,y):
   rect(-39,-58,78,116,'5B9A78',38)
   line(-24,-34,-24,25,'91C8A7',2.8)
   if i<2:poly([(-12,51),(10,68),(-10,68),(12,51)],MINT,3,False)
  label(x+157,y,n,30,PI)
  mono(x+279,y,str(ml)+' mL',30,MINT)
 rule(x,740,w,B3)
 lines(x,787,['按作者自报用量绘制。','刘谦白瓶的容量未知。'],45,27,'C9D9D9',497)
def replica(k,t,d):
 src='苹果是什么水果   /   2026 年《最终版 pro 魔瓶》'
 if k=='maker':
  context('有人把自己的装置放到了镜头前',src)
  a=56.59+t*.72;b=880.32+min(t*.54,3.2)
  wh=split(64,875,'maker',a,(384,228,606),'这位作者的餐桌表演',lab='第三方复演',right=timecode(a))
  wh2=split(977,879,'maker',b,(426,221,501),'同一作者的透明样机',right=timecode(b),track=1)
  flag(999,204,'教学时改用水演示',MINT)
 elif k=='recipe':
  context('五种效果，为什么只用三段气球？',src)
  if t<3.4:
   u=713.43+t*.93;txt='他介绍开头的两种饮料'
  elif t<6.55:
   u=401.35+(t-3.4);txt='第一杯用浅色葡萄汁举例'
  else:
   u=434.02+(t-6.55);txt='第二杯用预放色粉的杯子'
  video('maker',u,txt,lab='作者讲解自己的流程',tc='BV1QkPxzWEkB　'+timecode(u))
  x=1340
  under(x,210,'复演者的设计',MINT)
  rule(x,262,507,B3)
  song(x,353,'同一种底液',52,PI,500)
  for i,(title,color,ink) in enumerate([('原色',PI,TX),('加色粉','95342C',PI)]):
   p=x+114+260*i
   with group(p,515,opacity=1 if i==0 or t>6.42 else .29):
    poly([(-77,-82),(-56,82),(56,82),(77,-82)],'ADC6CB',3.6)
    poly([(-64,-15),(-52,76),(52,76),(64,-15)],color)
    ct(0,31,title,28,ink,600)
    ct(0,135,'第一杯' if i==0 else '第二杯',26,PI,500)
  rule(x,736,507,B3)
  lines(x,791,['第三至第五杯才用到气球。','五种效果里，有两种','共用同一份底液。'],42,26,MUST,503)
 elif k=='balloon':
  context('这套复演怎样隔开液体？',src)
  if t<5.75:
   u=880.28+t*.67
   video('maker',u,'透明瓶里的绿色气球',(431,233,589),lab='第三方样机',tc='BV1QkPxzWEkB　'+timecode(u))
  else:
   u=294.08+(t-5.75)*.96
   video('maker',u,'复演者展示磁铁和针头',(410,218,709),lab='仅作研究，请勿用于饮品',tc='BV1QkPxzWEkB　'+timecode(u))
  balloon_fig(t)
 elif k=='reserve':
  context('他为什么把奶茶留在最后？',src)
  if t<4.93:
   u=766.85+t
   video('maker',u,'后放的深色可以盖住之前的残色',lab='复演者的原话见画面下方',tc='BV1QkPxzWEkB　'+timecode(u))
   info('颜色有次序','前面先放浅色饮料。|他建议把咖啡、奶茶等|留到最后再倒。','这有助于遮住瓶内残色，|无法解释所有颜色的回切。','复演者的设计',MINT)
  else:
   u=789.55+(t-4.93)
   video('maker',u,'作者展示他推荐的抽签袋',lab='第三方教学',tc='BV1QkPxzWEkB　'+timecode(u))
   info('抽签也有安排','他的目标是让人抽到|备好的饮料名。','刘谦的饭局中，朋友直接|喊出饮料名，没出现抽签袋。','复演者的设计',MINT)
 elif k=='burst':
  context('第一处失手，第二段没有按时放开',src)
  if t<4.03:
   u=929.97+min(t*.98,3.77)
   video('maker',u,'复演者说明这一段没能刺破',lab='第三方实测',tc='BV1QkPxzWEkB　'+timecode(u))
  else:
   u=948.72+(t-4.03)*.97
   video('maker',u,'转动瓶子，重新调整位置',lab='稍后',tc='BV1QkPxzWEkB　'+timecode(u))
  info('每一段都得|单独放开','磁铁带动瓶内的针头。|位置没对好，|下一段就不会按时放出。','涉及针、磁铁和乳胶碎片，|切勿饮用或给人试喝。','第三方装置',MUST)
 elif k=='slip':
  context('用过的气球皮，怎么从瓶里拿走？','苹果是什么水果   /   左 2024 年教学　右 2026 年失误回放')
  a=min(830.13,819.27+t*1.54)
  b=min(624.36667,621.66+t*.469)
  if t>5.8:b=624.36667
  slot=split(64,879,'first',a,(410,244,543),'瓶口朝下，拉掉外套' if t<4.2 else '注意一直握住瓶口的手' if t<6.72 else '看瓶口旁，手中露出蓝色残件',lab='早期教学 · 1.54 倍速' if a<830.13 else '早期教学 · 定格',right='BV19P1mYyEkj　'+timecode(a))
  wh=split(977,879,'maker',b,(425,233,620),'取出时的遮挡失效',lab='后来的失误回放' if t<5.8 else '后来的失误 · 定格',right='BV1QkPxzWEkB　'+timecode(b))
  if t>7.1:
   xx,yy=slot(399,258)
   bracket(xx,yy,132,115,MINT,smooth(t,7.11,7.48))
  if t>5.79:flag(995,788,'箭头由复演者标注',MUST,sz=23)
 elif k=='limit':
  context('这套做法能原样解释饭局吗？','左　实物复演与教学      /      右　刘谦的两次出水')
  u=1033.88+min(5.76,t*.87)
  split(64,874,'maker',u,(426,228,852),'透明样机跳过了最后一倒',right=timecode(u),lab='苹果是什么水果 · 2026 年教学')
  for j,(name,a,c) in enumerate([('第二次出水，入杯前已是红色',56+26/30,(568,245,195)),('接下来又回到白色',60+7/30,(482,361,191))]):
   x=983;y=161+j*352
   wh=show('a',a,(x,y,873,325),c,track=j)
   flag(x+15,y+32,timecode(a)+'   '+name,PI,sz=23)
   if t>3.5+j*2.34:
    xx,yy=wh(*[(568,234),(483,350)][j])
    bracket(xx,yy,123,110,MUST if not j else MINT,smooth(t,3.5+j*2.34,3.85+j*2.34))
  rule(983,859,873,B3)
  text(983,900,'杯底加色和固定顺序，还解释不全。',30,MUST,600,maxw=870)
def comparegao(t,d):
 context('另一场饭局也演过珍珠奶茶','左　高雨田大魔王-      /      右　刘谦')
 if t<2.17:
  a=54.22+t*.73;b=167.72+t*.83;tag='珍珠奶茶';lcap='同样有浅色饮料';rcap='刘谦倒奶茶'
  c=(261,364,457);e=(590,266,376)
 elif t<4.28:
  a=65.11+(t-2.17)*1.01;b=199.25+(t-2.17)*.51;tag='拆套前';lcap='高雨田擦过瓶口';rcap='刘谦伸手拉白边'
  c=(216,333,384);e=(562,239,360)
 elif t<5.9:
  a=77.77+(t-4.28)*1.03;b=202.64+(t-4.28)*1.12;tag='拆套';lcap='高雨田撕开外层';rcap='刘谦撕开外层'
  c=(259,366,458);e=(549,258,411)
 else:
  a=79.76;b=205.1;tag='拆套后定格';lcap='底部能看到浅色，成分不明';rcap='刘谦手中的透明瓶'
  c=(304,335,248);e=(656,178,286)
 wh=split(64,879,'gao',a,c,lcap,lab='高雨田　'+tag,right=timecode(a))
 wh2=split(977,879,'a',b,e,rcap,lab='刘谦　'+tag,right=timecode(b))
 if t>=5.9:
  xx,yy=wh(313,368);bracket(xx,yy,230,106,MUST)
def beads(t,d):
 context('杯里有深色点时，瓶底已经抬到最高了吗？','谦君一法刘谦工作室   /   BV1Y4411z7wW　·　时间以工作室版为准')
 if t<7.94 or t>=11.89:
  if t<7.94:
   a=round(4225+11*clamp(t/1.7)+37*clamp((t-4.68)/3.13))
   detail='同一帧，放大杯子'
   note='先看液流' if a<4236 else ('杯内已经可以看到一个小点' if a==4236 else '杯底的点变多了，瓶底继续抬高')
   center=(506,209,344)
  else:
   a=round(4228+16*clamp((t-11.9)/3.25))
   detail='这一处的轮廓互相重叠'
   note='瓶口、杯沿和手指靠得很近'
   center=(579,242,130)
  tt=studio_pts[a]
  wh=show('studio',tt,(64,161,1084,633),center,track=0)
  flag(86,206,timecode(tt),PI,sz=26)
  if t<7.94:
   xx,yy=wh(586,268);bracket(xx,yy,95,151,MUST,.96,3.2)
  else:
   xx,yy=wh(578,240);bracket(xx,yy,159,205,MUST,.96,3.2)
  focus=show('studio',tt,(1173,161,683,633),(583,266,86),track=1)
  if a==4236 and t<4.9:
   xx,yy=focus(591,276);bracket(xx,yy,86,80,MUST,smooth(t,1.70,2.12))
  rule(64,819,1084,B3);rule(1173,819,683,B3)
  label(64,878,note,36,PI,600)
  label(1173,878,detail,32,MUST,600)
 else:
  for j,(n,comment,rawtm) in enumerate([(4236,'先看到小点','原片 02:48.93'),(4273,'之后才倾得更斜','原片 02:50.40')]):
   x=64+913*j;tt=studio_pts[n]
   wh=split(x,879,'studio',tt,(511,212,329),comment,right=rawtm,track=j)
   flag(x+21,205,timecode(tt),PI,sz=25)
   xx,yy=wh(*[(442,171),(463,126)][j]);bracket(xx,yy,116,164,MINT,.97)
   xx,yy=wh(589,266);bracket(xx,yy,129,202,MUST,.98)

def unmask(k,t,d):
 if k=='gao':comparegao(t,d)
 elif k=='pearl':beads(t,d)
 elif k=='gap':
  context('白条是从什么时候出现的？','饭局原片   /   半速回放　·　无补帧')
  u=199.23+t*.5
  xy=lerp_keys(u,[(199.23,552,239,316),(200.33,526,275,356),(201.1,533,341,438),(201.8,517,436,324),(202.45,523,437,302),(203.38,494,442,301)])
  wh=video('a',u,'白套仍包着瓶子时，底下已有白条',xy,lab='1/2 速')
  if 201.86<u<203.27:
   x,y=lerp_keys(u,[(201.86,522,492),(202.12,526,487),(202.48,503,493),(202.7,513,489),(202.91,516,489),(203.16,479,486),(203.31,480,492)])
   xx,yy=wh(x,y);bracket(xx,min(yy,692),369,243,MUST,pulse(u,201.86,203.27,.18),3.4)
  info('从瓶口往下看','起先，手沿着外层向下拉。|瓶口出现一道窄缝，|白条随后在瓶底下方摆动。','画面有遮挡，不能把窄缝|直接认作出液管。','沿动作追踪',MINT)
 elif k=='strip':
  context('白套和白条之间有空隙','饭局原片   /   03:25.10　·　原亮度')
  u=min(205.1,204.1+t*(1/2.5))
  wh=split(64,881,'a',u,(562,254,528),'白套在画面左下方',right=timecode(u))
  wh2=split(977,879,'a',u,(522,305,227),'同一帧局部放大',lab='局部',right='第 '+str(round(u*30))+' 帧',track=0)
  if u>=205.099:
   xx,yy=wh2(495,289)
   bracket(xx,yy,339,179,MUST,smooth(t,2.53,2.88),4)
   if t>3.9:
    x,y=wh2(513,312)
    with group(opacity=smooth(t,3.9,4.36)):
     point(x,y,1634,557,'空隙',19,MINT,26)
 elif k=='wire':
  u=min(6182/30,205.1+t/3.76);b=studio_time(u)
  if t<6:
   context('顺着白条的弯头往上看','左　原亮度      /      右　工作室版 · 同一机位 · 暗部提亮')
   wh=split(64,879,'a',u,(559,296,285),'原片',right=timecode(u))
  else:
   context('早四秒，弯头上方也有细线','工作室版   /   两幅都提亮暗部   ·   金色时间按饭局原片')
   earlier=6063/30;te=studio_time(earlier)
   wh=split(64,879,'studio',te,(467,335,375),'白套还裹在瓶身上',right=timecode(te),track=2,gamma=2.05)
   flag(86,206,'原片 '+timecode(earlier),MUST,sz=24)
   if t>7.66:
    with group(opacity=smooth(t,7.66,8.06)):
     x,y=wh(469,382)
     bracket(x,y,99,176,MINT,1,3.3)
     point(x+2,y+61,700,634,'弯头',13,MINT,24)
  wh2=split(977,879,'studio',b,(489,250,246),'刘谦工作室 · 暗部提亮',gamma=2.05,right=timecode(b))
  if t>=3.68:
   with group(opacity=smooth(t,3.68,4.02)):
    x,y=wh2(494,255)
    bracket(x,y,119,225,MUST,1,3.3)
    point(x-5,y+65,1652,612,'细线',14,MUST,24)
    if t<6:flag(93,210,'同一机位',MINT)
    else:flag(1000,206,'原片 '+timecode(u),MUST,sz=24)
 elif k=='hand':
  context('拿着白套的手又回到瓶底','饭局原片   /   四分之一速　·　局部提亮　·　无补帧')
  u=min(208.32,6182/30+t*.25)
  xy=lerp_keys(u,[(206.06,574,282,451),(206.92,564,273,409),(207.4,564,262,417),(207.73,597,251,430),(208.32,565,244,457)])
  wh=video('a',u,'看画面左侧这只手',xy,lab='1/4 速' if t<8.99 else '定格',gamma=1.57)
  if u<207.38:
   xx,yy=wh(565,324)
   bracket(xx,yy,152,175,MUST,pulse(u,206.09,207.38,.25))
  info('手、瓶、线|重叠了','能看到手向瓶底靠近。|细线的上端进入暗处，|和手臂、瓶身的轮廓重叠。','看不到接头或管腔，|也没有拍到液体经过。','观察的边界')
def ending(k,t,d):
 if k=='resolve':
  context('拿到透明瓶，能检查什么？','饭局原片   /   03:36.40　·　同一帧')
  u=216.4
  wh=video('a',u,'一只手递出透明瓶，另一只手仍握着白色物件',lab='原片定格')
  x,y=wh(807,201);a,b=wh(451,387)
  if t>.7:
   with group(opacity=smooth(t,.7,1.23)):
    bracket(x,y,169,229,MUST)
  if t>3.86:
   with group(opacity=smooth(t,3.86,4.39)):
    bracket(a,b,182,162,MINT)
  info('一次传看，|只覆盖一件物品','朋友可以转动透明瓶。|另一只手里还有白色物件，|没有被同时展开检查。','镜头也没有展示|瓶子的完整内壁。','能确定的事',MINT)
 elif k in ['truth','end']:
  context('这只白瓶，查到了哪一步？','公开材料与饭局画面对照   /   截至 2026 年 12 月 19 日')
  for i,(tag,u,cen,title,lt,body,cl) in enumerate([
   ('a',56+26/30,(566,233,168),'原片拍到了','入杯前已有红色',['四轮出水，每轮只有两种饮料名。','只靠杯底染色，解释不全。'],MINT),
   ('maker',882,(450,221,438),'别人做出来了','分段储存，放空后收起',['复演者公开了自己的样机。','他的做法不能直接归给刘谦。'],MINT),
   ('a',205.1,(519,295,245),'仍缺直接证据','白瓶到底怎样装、怎样拆',['橙汁的去向、切换机构、珍珠来源，','以及白套带走了什么，仍待核验。'],MUST)]):
   x=64+i*605
   show(tag,u,(x,166,580,309),cen,track=i if tag=='a' else 1)
   label(x,535,title,26,cl,600)
   rule(x,576,578,B3)
   song(x,643,lt,44,PI,574)
   lines(x,735,body,51,29,'C8D9D8',574)
  if k=='end':
   with group(opacity=smooth(t,0,.55)):
    text(64,895,'能改变结论的证据',29,MUST,600)
    text(362,895,'原瓶和拆下的白套同时展开检查，或由制作者出示与这场演出对应的结构和操作记录。',29,PI,500,maxw=1485)
  else:text(64,892,'目前没有足够的公开证据，把某一套机关认定为这场饭局的真实做法。',34,MUST,600)
 elif k=='credits':
  sign(74,132,1.32);song(164,130,'魔瓶追查',58,PI)
  rt(1845,132,'片段出处、原始时间与对照图见同目录《查证手记》',29,MINT)
  rule(74,217,1771,B3)
  for i,(a,b,z) in enumerate([
  ('饭局','日落也会逃逸　／　谦君一法刘谦工作室','BV18pW968ED5　·　BV1Y4411z7wW'),
  ('走访','凤凰卫视《鲁豫有约》　／　2019 年第二、五集','BV1S34y1X7DU　·　BV1EU4y1K7p7'),
  ('采访','罗永浩的十字路口、封面新闻、刘谦直播','BV1dqkZBhEz3　·　BV1XP411v7CF'),
  ('原声','饭局两次点单，按原速相接','BV18pW968ED5　·　01:27.82　·　01:46.25'),
  ('教学','苹果是什么水果　／　魔术趣玩方信','BV19P1mYyEkj　·　BV1QkPxzWEkB　·　BV1KXFCe4E7v'),
  ('对照','高雨田大魔王-、魔幻诗人、魔力科学小实验','BV1Yr4y1C7G8　·　BV1PgEyzFE6e　·　BV1e14y1u7tn'),
  ('原著','Hocus Pocus Junior　／　Modern Magic','Project Gutenberg　34375　·　58057')]):
   y=271+i*90;label(74,y,a,29,MUST,600);label(241,y,b,31,PI,500,847);rt(1845,y,z,25,LIGHT,500,maxw=720)
  rule(74,884,1771,B3)
  label(74,955,'现场和访谈沿用原声　　讲解使用合成普通话旁白　　器具图为原理示意',27,PI)
  rt(1845,955,'2026.12',24,LIGHT,500,MONO)


def press(k,t,d):
 from intercut import key,interviews
 a=interviews[k][1];u=a+t
 context('白瓶是在争议后才做的吗？' if k=='stage' else '他亲口说过白瓶的做法吗？' if k=='revealask' else '巡演开场，观众能检查什么？','《罗永浩的十字路口》　2025 年 11 月 11 日　/　访谈原声')
 video('press',u-11944,'罗永浩对谈刘谦',lab='',tc='BV1dqkZBhEz3　'+key(u))
 if k=='dinner':
  if u<11977:
   info('是同一场饭局','罗永浩提到朋友聚餐、|撕开包装，还有最后的|透明花瓶。','刘谦确认了这个场景。','先认清谈的是哪一场',MINT)
  elif u<11994.12:
   info('白瓶是争议后|才做出来的？','听到“不服气”时，|别急着下结论。|同一场访谈里，罗永浩|后来又追问了一次。','后一个回答会改变|对前一句的理解。','第一问',MUST)
  elif u<12012.08:
   info('白瓶成了|巡演的开场','刘谦接下来描述的是|巡演流程。入场时，观众|先看到这段饭局视频。','两场演出的环境不同。|无法确认使用同一件道具。','刘谦口述',MINT)
  elif u<12026.8:
   info('观众可以检查|也可以签名','刘谦说，巡演时白瓶|就放在观众席的桌上。|入场时人人都能接触它。','他没说观众可以拆开外层，|也没交代签名最终留在哪里。','巡演开始前',MINT)
  else:
   info('撕开后，送给|观众的是瓶子','按他的描述，巡演也保留了|透明瓶的结尾。|白套去了哪里，访谈没讲。','接下来跳到同场访谈|约三分钟后的追问。','刘谦描述的巡演收尾',MINT)
 elif k=='stage':
  if u<12234.6:
   info('真的是迫于|传闻才升级？','罗永浩把问题问得更具体了。|刘谦明确否认。','和 2019 年采访相符。|白瓶原本就为春晚准备。','再次追问　03:23:43',MUST)
  elif u<12250.63:
   info('饭桌边，|还是舞台上？','这和他在工作室对鲁豫|说的话一致。','观众席可以围观，|舞台上的观看条件不同。','他给出的原因',MINT)
  else:
   info('当年只能|在舞台上演','他说当年没有获准进入|观众席表演。','白瓶和银壶的节目有关联，|两者的机关是否相同仍未知。','刘谦口述',MINT)
 elif k=='revealask':
  if u<12110.54:
   info('能用透明瓶|从头演一次吗？','回到同场访谈的另一个问题。|罗永浩希望他将来停演后，|能用透明瓶展示原理。','这里提到的透明杯，|指的是另一组魔术师的表演。','罗永浩的请求　03:21:34',MUST)
  else:
   info('他笑着回应。','这段对话没有展示白瓶|如何储液、切换和清场。','截至本次核查，尚无原道具|内部结构的公开确证。','刘谦的回答',MINT)


def phoenix(k,t,d):
 if k=='side':
  context('两次看见的都是揭开后的透明瓶','左　饭局视频   /   右　《鲁豫有约》　第二集　·　外形对照，无法核验实物身份')
  if t<6.82:
   va=split(64,879,'a',210.7,(443,161,267),'饭局　刘谦托住瓶底',right='03:30.70')
   vb=split(977,879,'lu2',605.88,(421,287,232),'工作室　鲁豫托住瓶底',right='10:05.88')
   if .3<t<3.8:
    p=smooth(t,.3,.58)*(1-smooth(t,3.3,3.78))
    for where,x,y in [(va,486,89),(vb,430,221)]:
     xx,yy=where(x,y);bracket(xx,yy,168,95,MINT,p)
   if t>2.12:
    for where,x,y in [(va,466,125),(vb,422,255)]:
     xx,yy=where(x,y);bracket(xx,yy,209,93,MUST,smooth(t,2.12,2.5)*(1-smooth(t,4.82,5.28)))
   if t>3.7:
    with group(opacity=smooth(t,3.7,4.17)):
     flag(95,207,'外套已取下',PI)
     flag(1008,207,'外套已取下',PI)
  else:
   u=71.98+(t-6.82)*.67
   video('a',u,'回到白套还在的时候',lab='饭局回放')
   info('套着白纸时，|能检查吗？','在后来的巡演上，|刘谦给过观众一次机会。','接下来他说的是巡演开场。|那一场，也先播放了饭局视频。','六年后的访谈',MINT)
  return
 u=sc.originals[k][1]+t
 if k=='workshop':
  context('鲁豫拿到了哪只瓶子？','凤凰卫视《鲁豫有约》　2019 年　/　第二集《刘谦的春晚情结》')
  wc=video('lu2',u,'鲁豫走访刘谦的工作室',tc='BV1S34y1X7DU　'+timecode(u))
  if u<603.6:
   info('“就是这个”','节目刚重放完饭局片段。|鲁豫接过透明瓶，向刘谦|确认是不是视频里那只。','刘谦在现场连声确认。','当面确认',MINT)
  elif u<612.4:
   info('留意她手中的|玻璃瓶','鲁豫翻转瓶身，托起瓶底。|镜头里看不到明显的|固定隔板。','拿到时瓶子已经是透明的，|没有一起拿到白色外层。','瓶身近景',MINT)
  else:
   info('“这个魔术我们|研究了很久”','刘谦在这里亲自解释，|为什么团队后来自己|拍了饭局视频。','访谈展示了透明瓶，|没有演示怎样装液或换色。','创作经过',MINT)
 elif k=='reflection':
  context('刘谦希望观众怎么想？','凤凰卫视《鲁豫有约》　2019 年　/　第五集《刘谦，魔术大于天》')
  video('lu5',u,'刘谦谈魔术的结尾',tc='BV1EU4y1K7p7　'+timecode(u))
  if u<170.76:
   info('倒饮料的时候','他列举观众可能怀疑的地方。|先是袖子，再是杯子，|还有瓶子本身。','这些是他预想的观众反应。|他没有说机关真在其中一处。','刘谦讲表演设计',MINT)
  else:
   info('撕开以后','他想让观众觉得，|刚想到的那些办法，|好像一下子都行不通了。','再回到朋友接过瓶子的瞬间。|哪些东西真的传过去了？','他说的“大反转”',MUST)


def testing(k,t,d):
 if k=='lab':
  context('同一处出水，怎么切换颜色？','魔力科学小实验　/　两只塑料瓶　·　实验画面节选')
  if t<6.25:
   u=72.19+t*.79
   wh=video('lab',u,'两瓶隔开，各有自己的气孔和出水管',tc='BV1e14y1u7tn　'+timecode(u))
   info('出口并排，|瓶内分开','留意两根细管。|每根只通向一只瓶子，|末端贴在一起。','按住哪一边的气孔，|那一边就不容易继续出水。','实物演示',MINT)
  elif t<9.97:
   u=min(97.2,94.49+(t-6.25)*.93)
   wh=video('lab',u,'食指盖住前面瓶子的气孔',tc='BV1e14y1u7tn　'+timecode(u))
   if t>9.18:
    xx,yy=wh(355,30);bracket(xx,yy,128,82,MUST,smooth(t,9.18,9.48))
   info('第一杯，蓝色','装黄水的瓶子在前。|手指堵着上方的小孔。|后面那一瓶可以补气。','蓝水从较长的管子流出。','盖住黄水的气孔',MINT)
  elif t<12.27:
   u=102.72+(t-9.97)*.84
   wh=video('lab',u,'手移到后方，前面的小孔露出来',tc='BV1e14y1u7tn　'+timecode(u))
   info('第二杯，黄色','换一边控制补气。|黄色液体沿着短管流出。','出水口仍在一起。','盖住蓝水的气孔',MUST)
  else:
   u=min(111.24,108.39+(t-12.27)*.91)
   wh=video('lab',u,'两股色水在出口相遇',tc='BV1e14y1u7tn　'+timecode(u))
   info('第三杯，绿色','两股水一起流出来，|在杯里混合成绿色。','这套实验能解释颜色选择。|它没有演示揭套后如何清空。','两边都进气',MINT)
 elif k=='tilt':
  context('把两场撕套的动作并排看','左　苹果是什么水果 2024 年教学      /      右　刘谦饭局原片')
  a=min(817.48,807.39+2*t)
  xy=lerp_keys(a,[(807.39,363,235,453),(810.42,375,235,454),(814.29,405,216,451),(817.48,399,220,402)])
  where=split(64,879,'first',a,xy,'瓶口朝下，用手接住残件',right=timecode(a),lab='2 倍速' if a<817.48 else '教学定格')
  if t>=3.88:
   xx,yy=where(411,290);bracket(xx,yy,215,152,MINT,smooth(t,3.88,4.47))
  if t<5.24:
   u=171.47
   wh=split(977,879,'a',u,(542,195,372),'最后一杯还没倒完',right=timecode(u),lab='原片定格')
  elif t<8.43:
   u=min(172.6,171.47+(t-5.24)*.39)
   xy=lerp_keys(u,[(171.47,542,195,372),(171.81,526,189,288),(172.23,489,183,237),(172.61,466,176,232)])
   wh=split(977,879,'a',u,xy,'倒完奶茶，把瓶口抬高',right=timecode(u),lab='慢放')
  else:
   u=min(204.7,200.44+t-8.43)
   xy=lerp_keys(u,[(199.19,531,305,351),(201.14,533,317,368),(202.55,543,292,362),(203.56,546,266,397),(204.13,576,249,448),(204.7,600,211,466)])
   wh=split(977,879,'a',u,xy,'撕套时，瓶口在上，瓶底在下',right=timecode(u),lab='原片原速' if u<204.7 else '原片定格')
   if u>=204.69:
    xx,yy=wh(667,132);bracket(xx,yy,140,137,MUST,smooth(t,12.67,13.04))
 elif k=='zip':
  context('撕掉一条窄边，外套就能打开','魔幻诗人　/　2025 年拆套展示　·　与饭局分开核对')
  if t<5.75:
   u=min(10.32,4.64+t)
  elif t<7.25:u=10.32
  elif t<10.73:u=12.63+(t-7.25)*2.25
  else:u=min(21.66,20.46+(t-10.73)*.49)
  wh=video('mask',u,'魔幻诗人展示自己的白色瓶套',tc='BV1PgEyzFE6e　'+timecode(u),lab='定格' if 5.75<=t<7.25 else '加速回看' if 7.25<=t<10.73 else '')
  if t<7.25:
   if t>5.74:
    xx,yy=wh(325,218);bracket(xx,yy,264,262,MUST,smooth(t,5.77,6.02))
   info('一条窄边，|先从瓶口揭起','手沿着外套向下拉，|瓶颈的背面出现一条暗缝。|接着，手中多了一条白边。','这段近景可以对照撕套动作。|没有展示饮料从哪里流出。','另一个人的实物',MINT)
  else:
   info('留下竖缝，|整片就能剥开','只为打开外套，|也能出现一条窄白边。','回到刘谦的画面。|白条上方还有什么？','外观相似，功能待查',MUST)

