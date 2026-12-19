from vision import *
import score as sc
from bisect import bisect_right
B='101B24';B2='152633';B3='233946';PI='F6F1E6';P2='E9E3D7';P3='D3CDBE'
TX='172731';LIGHT='92A7AD';NEUT='526166';RED='B23522';FLAME='FF7250';MINT='75D6CA';MUST='FFCF78';SEA='126862';BL='266072'
def label(x,y,st,s=21,col=LIGHT,weight=500,maxw=None):
 return text(x,y,st,s,col,weight,maxw=maxw)
def mono(x,y,st,s=23,col=NEUT,align='l',mw=None,wt=500):
 return text(x,y,st,s,col,wt,align,MONO,mw)
def song(x,y,st,s=58,col=TX,mw=None,wt=700,align='l'):
 return text(x,y,st,s,col,wt,align,SER,mw,emb=.42)
def lines(x,y,arr,step=48,s=32,col=NEUT,mw=None,wt=500):
 for i,a in enumerate(arr):text(x,y+i*step,a,s,col,wt,maxw=mw)
def sign(x,y,k=1,dark=True):
 with group(x,y,k):
  col=MUST if dark else RED
  other=PI if dark else TX
  # A sliver of the vase emerges from a paper sleeve.
  poly([(2,-22),(16,-22),(16,-13),(12,-5,6,-3,6,5),(6,21),(12,21)],other,3)
  poly([(23,-22),(32,-22),(32,-14),(32,-6,41,-4,41,4),(41,21),(21,21)],other,3)
  poly([(0,9),(23,-8),(23,0),(0,17)],col)
  poly([(23,0),(41,10),(36,14),(18,4)],col)
def bare(x,y,k=1,col=TX):
 with group(x,y,k):
  body=[(-34,-128),(-30,-111),(-27,-88,-29,-80,-48,-58),(-60,-44,-63,-29,-63,-6),(-63,110),(-63,121,-58,125,-50,125),(50,125),(58,125,63,121,63,110),(63,-6),(63,-29,60,-44,48,-58),(29,-80,27,-88,30,-111),(34,-128)]
  poly(body,col,3.3)
  oval(0,-128,34,5,col,3)
  poly([(-62,108),(-28,116,28,116,62,108)],col,2)
  poly([(-53,91),(-53,6),(-53,-22,-50,-33,-37,-49)],alpha(col,.64),2)
  poly([(50,75),(50,29)],alpha(col,.41),2)
def bracket(x,y,w,h,col=MUST,p=1,sw=3.5,dashline=False):
 if p<.005:return
 w=w*(1+.13*(1-p));h=h*(1+.13*(1-p))
 with group(x,y,opacity=p):
  for i in [1,-1]:
   for j in [1,-1]:
    a=i*w/2;b=j*h/2;r=min(w,h)*.26
    coords=[(a-i*r,b),(a,b),(a,b-j*r)]
    poly(coords,alpha(B,.78),sw+3)
    poly(coords,col,sw)
def flag(x,y,s,col=MUST,right=False,sz=24):
 w=measure(s,sz,600)+28;h=sz*1.63
 if right:x-=w
 rect(x,y-h/2,w,h,alpha(B,.92),4);rect(x,y-h/2,4,h,col,2)
 text(x+14,y-1,s,sz,col,600)
def point(x,y,xt,yt,s,r=21,col=MUST,sz=24):
 circle(x,y,r,alpha(B,.7),6);circle(x,y,r,col,3)
 a=atan2(yt-y,xt-x);xx=x+(r+2)*cos(a);yy=y+(r+2)*sin(a)
 line(xx,yy,xt,yt,alpha(B,.64),6);line(xx,yy,xt,yt,col,2.75)
 flag(xt,yt,s,col,xt<x,sz)
def rule(x,y,w,col=P3):line(x,y,x+w,y,col,1.5)
def header(kicker,rhs='',tag='魔瓶追查',dark=True):
 fg=PI if dark else TX;mut=LIGHT if dark else NEUT
 sign(64,60,.92,dark)
 song(127,58,tag,40,fg)
 line(320,44,320,77,alpha(fg,.25),1.5)
 text(349,60,kicker,28,fg,500)
 if rhs:rt(1856,60,rhs,24,mut,500,maxw=750)
 rule(64,114,1792,B3 if dark else P3)
def caption(tit,x,y,wide=1300,zz=42,dark=True):
 if not tit:return
 effect=tit.startswith('〔')
 ct(x,y,tit,(zz-11 if effect else zz), (LIGHT if dark else NEUT) if effect else (PI if dark else TX),500,maxw=wide)
def timeline(x,y,w,t,d=224.4,base=B3,col=MUST):
 p=clamp(t/d)
 rect(x,y,w,3,base);rect(x,y,w*p,3,col);circle(x+w*p,y+1.5,5,col)
def shown(tag,t,dst,cen=None,gamma=1,track=0,op=1,hi=True,mark=None,lab=None):
 where=show(tag,t,dst,cen,gamma,track,op,hi)
 if mark:
  x,y,w,h=mark;xx,yy=where(x,y);u,v=where(x+w,y+h);bracket(xx,yy,abs(u-xx),abs(v-yy),sw=3)
 if lab:flag(dst[0]+18,dst[1]+34,lab,PI,sz=22)
 return where
def timepin(x,y,t,msg='',col=SEA,mw=400):
 mono(x,y,timecode(t),21,col)
 if msg:label(x+122,y,msg,22,NEUT,500,mw-120)
def flask_panel():
 for i in range(9):
  n=0 if i%4 else 17
  line(68,492+i*39,92+n,492+i*39,alpha(NEUT,.44),1.5)
 bare(232,647,1.25,TX)
 with group(210,679,deg=-9):
  pp=[(-108,-57),(75,-97),(75,83),(-108,132)]
  poly(pp,'E7DFCF')
  poly(pp,RED,3,True)
  for i in range(1,12):
   a=i/12
   line(-108+183*a,-57-40*a,-108+183*a,132-49*a,alpha(RED,.22),1.7)
  poly([(75,-97),(113,-62),(75,-47)],RED)
 poly([(272,472),(327,434),(410,434)],SEA,2)
 rt(411,401,'透明瓶',24,SEA,600)
 line(286,719,367,792,RED,2);line(367,792,410,792,RED,2)
 rt(411,825,'白色外层',24,RED,600)
live_cards=[
 (0,'开场','最后交出去的，|究竟是什么？','先记住花瓶的轮廓。|等外层打开，再看|朋友接过了什么。','外形示意'),
 (22.22,'橙汁','这杯橙汁|去了哪里？','镜头拍到橙汁流进瓶口。|白色外层挡住了内部，|看不出它落到哪里。','灌入时的瓶口'),
 (39.92,'第一轮','先看液流，|再看杯里。','观察瓶口到杯沿之间，|尤其是第一次倒红色。','同一瓶口 · 三次出水'),
 (69.52,'第一次离手','手离开以后，|瓶子还在桌上。','牛奶和番茄汁来回倒了|五次。朋友试喝时，|他放开了白瓶。','第一轮结束 · 两种饮料'),
 (87.91,'第二轮','谁决定了|下一杯？','先听几个人同时喊什么，|再听他接住了哪一个。','按现场报出的名称记录'),
 (128,'第三次离手','白瓶到了|另一个人手里。','第三轮是乌龙茶和西瓜汁。|现在他接过了银壶，|白瓶交给了朋友。','银壶与白瓶同框'),
 (143.7,'第四轮','再拿回白瓶，|会重复哪杯？','目前已经倒过六种。|留意这次的点单里，|有没有要他再倒一次的。','按首次出现的顺序'),
 (162.37,'珍珠奶茶','先有奶茶，|再见深色小点。','盯住杯子下半部。|从出现的先后，看不出|小点是怎么放出来的。','原片局部'),
 (179.34,'爷爷的故事','“一格一格的”|是亲口揭秘吗？','刘谦后来接受采访时，|明确说爷爷的故事|经过了改编。','封面新闻 · 2019 年 3 月'),
 (198.39,'撕开','一条白边，|一整张白套。','先看瓶口撕开的细缝，|再看瓶底下方的白条。','局部跟随'),
 (204.93,'收尾','白条还在摆。','白套已经握在手里。|它上方还有一段窄白条，|看中间露出的黑色背景。','定格 · 未提亮'),
 (213.5,'传看','交出的是瓶子。','传给朋友时，另一只手|仍然握着白色物件。|白套没有摊开给大家看。','下一段 · 对照采访和复演')]
def livepanel(t):
 j=bisect_right([x[0] for x in live_cards],t)-1
 a,k,title,body,foot=live_cards[j];q=t-a
 if j==3 and t>=76.5:
  k='第二轮'; title='再拿起白瓶，|从哪杯开始？'
  body='先听是谁说出饮料名。|这一杯，刘谦自己讲起|爷爷爱喝甜的故事。';foot='第一轮 · 牛奶和番茄汁'
 if j==4 and t>=101.8:
  k='第二次离手';title='放下白瓶，|递出可乐。'
  body='芒果汁和可乐倒完以后，|双手又离开了瓶子。|再听一遍大家的点单。';foot='第二轮结束 · 两种饮料'
 if j==4 and t>=108.25:
  k='第三轮'; title='同样的选择，|这回接哪句？'
  body='又有人喊可乐、乌龙茶。|这一次，他会先倒什么？';foot='按现场报出的名称记录'
 bg=PI
 rect(1432,0,488,1080,PI)
 with group(1432):
  text(40,64,'现场观察',26,RED,600,tracking=2)
  rt(449,65,k,24,NEUT,500)
  rule(40,113,409)
  d=0 if a==0 else 9*(1-ease(q,0,.32))
  with group(0,d):
   for m,str1 in enumerate(title.split('|')):song(38,190+71*m,str1,54,TX,414)
   if j not in [2,10,11]:lines(39,350,body.split('|'),50,31,NEUT,416)
   if j==0:
    with group(0,93):flask_panel()
   elif j==1:
    if t<28.36:
     show('a',t,(40,560,408,287),(529,309,375),track=0,hi=False)
    else:
     u=min(t,33.1);x,y=position(u,'in')
     show('a',u,(40,550,408,342),(x,y,211),track=1 if t>33.1 else 0,hi=False)
     timepin(40,929,u,'橙汁进入瓶口')
   elif j==2:
    lines(39,343,body.split('|'),45,29,NEUT,420)
    for i,(tc,c,liquid,sec) in enumerate([(44.1,(735,360,130),'白色',SEA),(56+26/30,(568,247,123),'红色',RED),(60+7/30,(480,363,132),'白色',SEA)]):
     yy=457+i*164
     if t>=tc:
      show('a',tc,(40,yy,210,144),c,track=2+i,hi=False)
      text(274,yy+46,liquid,34,sec,600)
      mono(274,yy+101,timecode(tc),21,NEUT)
     else:
      rect(40,yy,210,144,P2)
      mono(145,yy+72,'0'+str(i+1),32,NEUT,'c')
      mono(274,yy+72,timecode(tc),21,NEUT)
    if t>=63.93:foot='01:04 续杯时，再看红色液面'
   elif j==3:
    if t>=76.5:
     u=min(t,82.2)
     cen=lerp_keys(u,[(76.5,840,342,459),(77.1,792,309,435),(77.43,683,300,411),(77.72,623,278,417),(78.05,592,288,426),(78.75,549,288,433),(79.39,535,266,434),(79.97,541,260,448),(81.4,513,266,423),(82.2,525,268,407)])
     show('a',u,(40,536,408,328),cen,track=1 if t>82.2 else 0,hi=False)
     if t>82.2:timepin(40,911,82.2,'芒果汁')
    elif t<73.0:show('a',t,(40,536,408,328),(610,340,462),hi=False)
    else:
     show('a',73.0,(40,536,408,328),(606,340,462),track=1)
     timepin(40,911,73,'双手没有握瓶')
   elif j==4:
    zz=[(89.2,'可乐、茶',90.98,'可乐'),(108.6,'可乐、西瓜汁、',111.13,'乌龙茶'),(110.2,'乌龙茶、奶茶',119.12,'西瓜汁')]
    label(40,502,'现场有人喊',24,NEUT)
    rule(40,537,409)
    if t>89.2:label(40,580,'可乐、乌龙茶' if t>=89.9 else '可乐',32,TX,600)
    if t>90.96:label(40,640,'他先接了可乐',30,SEA,600)
    if t>107.42:
     rule(40,706,409)
     if t>108.2:label(40,755,'可乐、西瓜汁、',32,TX,600)
     if t>109.7:label(40,802,'乌龙茶、奶茶',32,TX,600)
     if t>111:label(40,878,'他先接了乌龙茶',30,SEA,600)
    elif t>=101.8:
     u=min(102.33,t)
     show('a',u,(40,698,408,236),(428,348,670),track=1 if t>102.33 else 0,hi=False)
    elif t>92.9:
     u=min(96.14,t)
     show('a',u,(40,698,408,236),(618,278,355),track=1 if t>96.14 else 0,hi=False)
   elif j==5:
    u=min(132.7,t)
    show('a',u,(40,550,408,308),(464,232,604),track=1 if t>132.7 else 0,hi=False)
    if t>132.7:timepin(40,904,132.7,'两件道具')
   elif j==6:
    for i,(nm,tt) in enumerate([('牛奶',43),('番茄汁',56),('芒果汁',81),('可乐',94.6),('乌龙茶',112),('西瓜汁',123.3),('苹果汁',150),('珍珠奶茶',165)]):
     x=40+(i%2)*207;y=554+round(i//2)*95
     rule(x,y,194,P3)
     mono(x,y+45,f'{i+1:02}',19,RED if t>=tt else NEUT)
     text(x+43,y+44,nm if t>=tt else '…',30,TX if t>=tt else NEUT,550)
   elif j==7:
    u=clamp(t,162.37,169.867)
    if t<165.6:show('a',t,(40,538,408,374),(607,273,460),hi=False)
    else:
     xy=position(t,'pearl')
     show('a',u,(40,538,408,374),(xy[0]+14,xy[1]+64,162),track=1 if t>=169.87 else 0)
     if t>169.89:foot='02:49.87　杯里可见几个深色点'
   elif j==8:
    rect(40,574,4,198,RED)
    song(72,614,'“有关爷爷的故事',39,TX,369)
    song(72,676,'是改编。”',39,TX,362)
    rt(441,761,'刘谦　受访原话',24,NEUT)
    lines(40,855,['这句话交代了故事的来历。','他未在采访中公开构造。'],43,27,SEA,410)
   elif j==9:
    xy=lerp_keys(t,[(198.35,554,233,268),(199.67,573,232,205),(200.66,542,285,240),(201.48,531,388,292),(202.31,516,429,250),(203.35,519,402,275),(204.85,540,311,391)])
    show('a',t,(40,522,408,398),xy,hi=False)
   elif j==10:
    lines(39,282,body.split('|'),47,30,NEUT,415)
    where=show('a',205.1,(40,468,408,420),(538,284,268),track=2)
    xx,yy=where(497,288);bracket(xx,yy,142,71,MUST,1,3)
    timepin(40,931,205.1,'白条与白套')
   else:
    lines(39,282,body.split('|'),47,30,NEUT,415)
    if t<216.4:show('a',t,(40,475,408,376),(458,293,510),hi=False)
    else:
     where=show('a',216.4,(40,475,408,376),(555,306,635),track=1)
     xx,yy=where(455,383);bracket(xx,yy,106,89)
     timepin(40,907,216.4,'画面左边的手')
  rule(40,974,409);text(40,1020,foot,24,SEA,550,maxw=415)
def markstage(t):
 opts=[]
 for a,b,key,name in [(28.17,34.09,'in','橙汁'),(43.32,45.56,'A','看瓶口'),(55.99,57.5,'B','红色液流'),(59.56,60.95,'C','再看这里'),(67.34,68.24,'E',''),(166.0,168.78,'pearl','')]:
  if a<=t<=b:
   x,y=position(t,key)
   if key=='in':cy=y-5;cx=x
   else:cy=y+13;cx=x+7
   sz=70 if key in ['A','in'] else 62
   opts.append((a,b,cx,cy,sz,sz,name))
 if 168.78<t<171.06:
  x,y=lerp_keys(t,[(168.78,663,336),(169.45,660,334),(169.93,661,333),(170.28,661,329),(170.57,673,322),(171.06,685,306)])
  opts.append((168.78,170.6,x,y,73,69,''))
 if 201.88<t<203.6:
  x,y=lerp_keys(t,[(201.88,513,493),(202.32,523,492),(202.61,501,495),(202.92,516,490),(203.24,496,489),(203.6,477,491)])
  opts.append((201.89,203.6,x,y,103,78,''))
 for a,b,x,y,w,h,s in opts:
  p=pulse(t,a,b,.18)
  if p<=0:continue
  bracket(x,y,w,h,MUST,p,2.45)
  if s:
   with group(opacity=p):
    line(x-w/2,y-h/2,x-w/2-20,y-h/2-22,MUST,2)
    flag(x-w/2-20,y-h/2-22,s,MUST,True,18)
def live(f):
 t=f/30
 rect(0,0,1920,1080,B)
 sign(48,59,.9)
 song(112,58,'魔瓶追查',41,PI)
 line(319,43,319,77,B3,2)
 text(348,60,'刘谦的饭局表演',29,PI,500)
 mono(594,62,'2019.03.09',22,LIGHT)
 circle(1117,61,6,FLAME)
 label(1138,61,'现场原声',23,PI)
 mono(1384,61,timecode(t,False),27,MUST,'r')
 with group(0,118,1432/960,clip=(0,0,960,538)):
  show('a',t,(0,0,960,538),hi=False)
  markstage(t)
 caption(sc.caption(f),716,981,1340,43)
 timeline(46,1040,1340,t)
 livepanel(t)
def preview(fn,name,w=960):
 surf=g.begin()
 fn()
 im=surf.makeImageSnapshot().toarray(colorType=sk.ColorType.kBGRA_8888_ColorType)
 im=cv2.resize(im[:,:,:3],(w,round(w*9/16)),interpolation=cv2.INTER_AREA)
 cv2.imwrite(str(ROOT/'test'/f'{name}.jpg'),im,[1,94])
if __name__=='__main__':
 for t in [2,28.53,44.8,56.93,60.33,68,75,114,132.77,159,169.85,192,202.5,205.33,216.6]:
  preview(lambda:live(round(t*30)),f'live{int(t)}',852)

