from media import *
from story import *
names=['牛奶','番茄汁','芒果汁','可乐','乌龙茶','西瓜汁','苹果汁','珍珠奶茶']
def rose(t,stem=False):
 halo(320,254,193)
 lift=smooth(t,4.9,7) if stem else 0
 bx=320+60*lift
 floor(bx,429,106,13)
 bottle(bx,294,.805)
 with group(bx-100*lift,168-67*lift,.805,-32*lift):
  flower(0,0,.86,t)
 if stem:
  if lift>.03:
   with group(opacity=lift):arrow(266,150,235,108,BRASS,3,15)
  with group(opacity=ease(t,.1,.9)):
   arc(bx,168,48,220,296,TEAL,2.6);line(bx+44,148,bx+102,120,TEAL,2)
   ct(bx+135,104,'瓶口',28,TEAL,600)
 else:
  for j in range(8):
   a=math.radians(200+20*j if j<4 else -80+20*(j-4))
   a=math.radians([142,168,197,224,-44,-17,10,38][j])
   x=320+226*cos(a);y=255+220*sin(a)
   drop(x,y,20*ease(t,.16*j,.45+.16*j)+1.7*sin(t*1.55+j*.66),P[j],INK)
def input_q(t):
 halo(318,253,188)
 bottle(349,316,.83)
 ct(349,342,'?',87,BRASS,700,LAT)
 fill=1-smooth(t,5.12,10.3)
 cup(185,97,1.03,OJ,.16+.61*fill,False,0,63)
 if t>1.4:
  with group(opacity=ease(t,1.4,2.17)):
   poly([(253,98),(315,92,342,113,346,178)],OJ,10)
   line(347,187,347,205,INK,3);dash(347,209,347,256,BRASS,3,7,7)
   circle(348,183,46,BRASS,2.5);leader(391,167,495,119,'入口',BRASS,28,bg=False)
def orangebag(t,view='inlet'):
 halo(318,252,197)
 floor(290,443,158,14)
 bottle(245,288,.91,True)
 bag(425,349,1.03,OJ,3,(.05+.84*smooth(t,.07,2.9)) if view=='refill' else .07+.75*smooth(t,1.3,4.4),False,True)
 running=(view=='refill' and t<2.84) or (view!='refill' and 1.1<t<4.8)
 hose([(357,111),(358,173),(365,220,425,176,425,244)],OJ,t,running)
 valve(358,157,running,.86)
 rise=smooth(t,3.72,4.94) if view=='refill' else 0
 if rise<1:
  with group(-40*rise,-34*rise,1,0,1-rise):
   poly([(285,40),(428,40),(371,93),(368,119),(347,119),(344,93)],'B9DAD1')
   poly([(285,40),(428,40),(371,93),(368,119),(347,119),(344,93),(285,40)],INK,2.5)
   oval(356,40,73,12,'D5E2D9');oval(356,40,73,12,INK,2.5)
   if running:oval(356,41,56,8,OJ)
   ct(503,61,'漏斗',29,TEAL,600)
 ct(245,292,'空',50,TEAL,700,SER)
 ct(244,479,'透明瓶',28,INK,600);ct(426,479,'第三袋',28,BRASS,600)
def reuse(t):
 for j,(x,what) in enumerate([(167,'开场灌入'),(472,'随后倒出')]):
  circle(x,229,119,alpha(OJ,.14))
  bag(x,222,1.05,OJ,3,.49+.34*cos(t*.8+j*pi),False,j==0)
  if j==0:drop(x,57,22,OJ,BRASS);arrow(x,91,x,123,BRASS,3,12)
  else:drop(x,370+sin(t*3)*8,22,OJ,BRASS)
  ct(x,439,what,32,INK,600)
 arrow(271,230,371,230,TEAL,4,17)
def streamcrop(t,style):
 key,freeze,st,en,col= {'whitecrop':('A',44.32,42.91,45.55,GOLD),'redcrop':('B',56.83,55.46,57.32,'FF9A75'),'beadscrop':('pearl',170.21,165.16,170.62,GOLD)}[style]
 sec=clamp(t,st,en)
 if t>en:sec=freeze
 x,y=position(sec,key);extra=42 if key=='pearl' else 19
 w=226 if key!='pearl' else 173
 x0=x+9 if key!='pearl' else x+15;y0=y+extra+(10 if key=='pearl' else 0)
 xy=shot(sec,(55,26,530,356),x0,y0,w,view=2,r=9,hi=True)
 if key=='pearl':
  focus(*xy(x+9,y+74),82,t,col,opacity=smooth(t,168.27,168.65))
 else:focus(*xy(x+6,y+13),72,t,col)
 mini_label(147,66,'局部放大',25)
 ct(320,441,('定格  ' if t>en or t<st else '原片  ')+mmss(round(sec*30)/30,True),31,TEAL,600)
def pair(t,fill=False,k=''):
 for j,x in enumerate([174,466]):
  floor(x,393,98,15)
  v=.84 if j==0 else .72
  if k=='fill':v*=smooth(t,1.38 if not j else 3.79,3.43 if not j else 5.47)
  elif k=='refilltwo':v=mid(.30 if not j else .23,v,smooth(t,.6+.28*j,2.54+.2*j))
  col=WATER if not j else RED
  bag(x,232,1.53,col,j+1,v,False,True)
  if fill:
   ct(x,429,['30 mL','25 mL'][j],51,INK if not j else RUST,700,NUM)
   ct(x,36,'白色水' if not j else '红色水',29,INK if not j else RUST,600)
  else:
   hose([(x,73),(x,37)],col,t,False)
   ct(x,412,'1 号 · 白' if not j else '2 号 · 红',33,INK if not j else RUST,600)
def five(t,k):
 # The two real cups are shown once each; the row of five markers counts pours, not vessels.
 which=5 if k!='five' else sum(t>=v for v in [.06,.59,1.06,1.58,2.03])
 for i,x in enumerate([183,457]):
  floor(x,304,102,13)
  count=sum(1 for n in range(which) if n%2==i)
  cup(x,188,1.43,P[i],.218*count if i==0 else .297*count,False,marks=True)
  ct(x,53,('桌上 · 牛奶','手中 · 番茄汁')[i],30,INK if not i else RUST,600)
 for i in range(5):
  x=107+i*107
  if i!=4:line(x+35,385,x+70,385,RULE,2)
  circle(x,385,35,(P[i%2] if i<which else 'E3E7DE'))
  circle(x,385,35,INK if i%2==0 else RUST,2.3)
  ct(x,385,'白红'[i%2] if i<which else str(i+1),28,INK if (i%2==0 or i>=which) else WHITE,600)
  ct(x,458,('00:44','00:56','01:00','01:04','01:07')[i],25,SUB,600,NUM)
def listcups(t,n):
 for j in range(8):
  x=116+137*(j%4);y=142+214*(j//4)
  amt=smooth(t,.126*j,.62+.126*j)*.69 if j<n else 0
  cup(x,y,.80,P[j],amt,beads=6 if j==7 and n==8 else 0)
  ct(x,y+91,names[j] if j<n else '？',26,SUB if j>=n else INK,600,maxw=131)
  ct(x,y-95,f'{j+1:02}',26,BRASS if j<n else MUTE,700,NUM)
def first3(t):
 for i in range(3):
  x=130+190*i
  cup(x,137,.90,P[i],.65)
  ct(x,232,names[i],29,INK,600)
 ct(320,27,'刘谦先说',29,TEAL,600)
 line(66,280,574,280,RULE,1.6)
 ct(205,380,'朋友点单',32,RUST,600);arrow(291,380,385,380,RUST,3.6,16)
 cup(458,364,.88,P[3],.65*smooth(t,6.9,9.78))
 ct(458,457,'可乐',30,RUST,600)
def callers(t,k,live_t):
 if k=='callers':
  for i,(start,w) in enumerate([(108.76,'可乐'),(109.2,'西瓜汁'),(109.82,'乌龙茶'),(110.32,'奶茶')]):
   x=103;y=89+i*109;active=live_t>start
   if i<3:line(x,y+13,x,y+96,RULE,2)
   circle(x,y,10,TEAL if active else 'AAB8AE')
   text(146,y,mmss(start),32,TEAL if active else SUB,500,ff=NUM)
   text(268,y,w,37,INK if active else '828D82',600)
   if live_t>110.91 and i==2:check(515,y,22)
  return
 for j,(time,idx,txt) in enumerate([('01:53',4,'先倒乌龙茶'),('02:03',5,'再倒西瓜汁')]):
  y=130+j*226;v=1 if live_t is None or not j else smooth(live_t,118.55,119.68)
  with group(opacity=.4+v*.6):
   cup(161,y,1.03,P[idx],.69*(v if live_t is None or not j else smooth(live_t,122.74,124.94)))
   text(272,y-33,time,37,TEAL,700,ff=NUM);text(272,y+29,txt,36,INK,600)
 dash(80,243,560,243,RULE,2,8,8)
def swap(t,back):
 # The white bottle and the silver kettle retrace the exchange.
 ct(161,54,'灰衣朋友',30,INK,600);ct(480,54,'刘谦',30,INK,600)
 v=smooth(t,128.20,130.31) if not back else 1-smooth(t,140.48,142.62)
 a,b=mid(480,161,v),mid(161,480,v)
 y=110*sin(pi*v)**1.3
 bottle(a,233-y,.73-.089*sin(pi*v))
 with group(b,248+y,1.05):
  poly([(-49,-20),(-40,-141,49,-141,53,-20)],INK,8)
  poly([(-52,-5),(-119,-72),(-119,-87),(-100,-83),(-34,-46)],'739490')
  p=path([(-34,-51),(-72,8,-76,47,-49,57),(-19,68,20,68,50,57),(77,47,71,8,34,-51)],True)
  draw_path(p,grad(-65,0,65,0,['486165','BCCDC9','F2F2E4','779496','324F55']))
  draw_path(p,INK,2.4);oval(0,-51,36,9,'ADD0C7');oval(0,-51,36,9,INK,2);circle(0,-63,9,INK)
 if .2<v<.8:return
 ct(a,405,'白瓶',30,TEAL,600);ct(b,405,'银壶',30,INK,600)
def intake_open(t):
 halo(319,243,191);floor(305,424,147,15)
 cup(315,265,2.20,P[7],.73*smooth(t,.5,5.3),False,int(smooth(t,5.9,7.8)*7.98))
 for i in range(3):
  r=9+4*i;circle(240+88*i,76+15*sin(i+t),r,'49302A')
  circle(236+88*i,72+15*sin(i+t),r*.29,'CCA883')
def divided(t):
 halo(310,252,203);bottle(295,260,1.21,True)
 with group(opacity=.47+.32*smooth(t,0,3)):
  for i in range(8):
   rect(233+(i%2)*64,231+(i//2)*49,58,44,P[i],3)
   rect(233+(i%2)*64,231+(i//2)*49,58,44,INK,3,1)
 ct(454,171,'?',90,BRASS,700,LAT)
 ct(474,302,'隔格',30,INK,600);arrow(435,301,376,301,TEAL,2.3,12)
def torn(t,k,source):
 # A paper shell, a line below the lip and two paths out.
 if k=='tear':
  lift=(smooth(source,202.17,204.45) if source!=None else smooth(t,2,4.88))
  bottle(313+67*lift,253-37*lift,.98,True,20*lift)
  with group(312-42*lift,255+42*lift,.98,-12*lift):
   with group(clip=(-90,-168+190*lift,180,342-190*lift)):bottle(0,0,1)
   poly([(39,-128+172*lift),(113,-106+172*lift,65,50+89*lift,108,8+127*lift)],BRASS,5)
  arrow(464,110,464,249,BRASS,4,16)
  ct(490,306,'拉开',29,BRASS,600)
 elif k=='split':
  v=smooth(t,0,1.6) if source is None else 1
  x=mid(310,456,v);y=mid(224,174,v)
  bottle(x,y,.85,True,18*v)
  with group(mid(295,190,v),mid(281,308,v),.78,-13*v):
   poly([(-103,-87),(-26,-117),(59,-84),(104,-28),(83,104),(19,90),(-75,116),(-112,58)],'FFFEF6')
   poly([(-103,-87),(-26,-117),(59,-84),(104,-28),(83,104),(19,90),(-75,116),(-112,58),(-103,-87)],INK,3)
   poly([(-103,-87),(-39,-32),(-72,110),(13,24),(59,-84)],'DFDBCF',5)
  if v>.55:
   ct(447,380,'透明瓶',30,TEAL,600);ct(193,451,'白色外层',30,BRASS,600)
   arrow(326,188,365,105,TEAL,4,14);arrow(156,97,130,175,BRASS,4,14)
 else:
  bottle(206,242,1.03,True,12)
  check(391,136,22);text(431,136,'检查',32,TEAL,600)
  text(365,208,'透明瓶',35,INK,600)
  line(363,261,540,261,RULE,1.5)
  ct(391,314,'?',41,BRASS,700,LAT);text(431,314,'未摊开',30,BRASS,600)
  text(365,386,'白色外层',35,INK,600)
def ports(t):
 for idx in range(8):
  i=idx%4;j=idx//4;x=120+134*i;y=131+211*j
  a=clamp(smooth(t,.06*idx,.7+.06*idx))
  circle(x,y,47,INK);circle(x,y,42,WHITE);circle(x,y,35,mix('D8DEDA',P[idx],a))
  ct(x,y,str(idx+1),32,WHITE if idx in (1,3,4,5) else DARK,700,NUM)
  ct(x,y+85,names[idx] if idx!=7 else '奶茶',27,INK,600)
 ct(320,27,'从瓶口往下看',26,TEAL,600)
def simstate(k,t):
 if k=='pinch':return (1 if t>2.4 else 0,.6*smooth(t,2.4,5.1))
 if k=='change':return (1,.61) if t<.46 else ((2,.64*smooth(t,2.75,4.17)) if t>2.75 else (0,0))
 if k=='bench':return (1 if 4.05<t<6.58 else 0,.53*smooth(t,4.05,6.58))
 if k=='bench2':return (2 if 2.59<t<5.35 else 0,.57*smooth(t,2.59,5.3))
 return 0,0
def gate(t,k):
 small=k=='gateparts'
 if k in ('pearlgate','gateparts'):v=0;w=0
 elif k=='pearlwhere':v=0;w=.48
 elif k=='pearldrop':v=smooth(t,3.50,4.07);w=smooth(t,.29,3.38)
 else:v=smooth(t,2.87,3.46);w=smooth(t,.45,2.78)
 with group(303,209,1.07):
  # A stop tab slides out of a channel. The simulation keeps solids outside the narrow tube.
  rect(11,-161,82,178,alpha(TEAL,.11),7)
  poly([(12,16),(12,-154),(18,-162),(88,-162),(94,-153),(94,16)],INK,3.6)
  rect(6,-168,94,18,TEAL,5)
  if not small:
   hose([(-66,-157),(-66,-65),(-66,12,-35,1,-35,39)],P[7],t,w>0 and w<1,False,16)
   valve(-66,-60,w>0 and w<1,.9)
   ct(-150,-119,'色水',27,INK,600)
  if small:
   dash(-40,-160,-5,-160,SUB,1.6);dash(-40,17,-5,17,SUB,1.6)
   arrow(-31,-72,-31,-159,SUB,2,10);arrow(-31,-72,-31,16,SUB,2,10)
   rt(-54,-76,'约 5 cm',28,TEAL,600)
   arrow(51,-106,14,-106,SUB,2,8);arrow(51,-106,91,-106,SUB,2,8)
   text(112,-102,'12 mm',27,TEAL,600)
   text(117,-68,'内径',24,SUB,500)
  rect(1+99*v,16,124,10,BRASS,4);rect(118+99*v,12,11,18,BRASS,3)
  if not small and v<.04:
   ct(173,-31,'挡片',27,BRASS,600);arrow(148,20,215,20,BRASS,2.9,12)
  q=(3.98 if k=='pearldrop' else 3.43)
  if not small:
   cup(0,160,1.21,P[7],.66*w,False,0)
   if w>.001 and w<1:stream(-35,37,-21,224-91*w,P[7],t,smooth(w,0,.1),12)
  for j in range(3):
   a=clamp((t-q-.135*j)/.43) if v>.66 else 0
   x=mid([41,68,52][j],[29,0,-25][j],a)
   y=mid([-1,-14,-40][j],[213,218,207][j],a*a)
   if a>.96:y-=5*sin(min(1,max(0,t-q-.135*j-.43)*6)*pi)
   circle(x,y,13,'422B25');circle(x-3,y-4,3.5,'A17955')
  if small:
   ct(48,93,'抽拉挡片',28,BRASS,600)
   arrow(32,58,32,28,BRASS,2,12)
   ct(0,174,'3 颗干豆 · 直径约 4 mm',28,INK,600)
def pinchdetail(t,key):
 opened=simstate(key,t)[0]
 isred=key=='bench2' or (key=='change' and t>=2.24)
 v=opened>0
 co=P[1 if isred else 0]
 halo(320,244,177)
 with group(321,214):
  # Section through a soft tube compressed by the jaws.
  for s in [-1,1]:
   with group():
    g.c.scale(s,1)
    w=42 if v else 3
    p=[(43,-130),(43,-40,w,-66,w,0),(w,65,43,42,43,130),(0,130),(0,-130)]
    poly(p,co)
    poly(p[:3],INK,5)
    rect(w+3,-30,83,60,'33AC9D' if v else 'C4763F',11)
    rect(w+3,-30,83,60,INK,11,2.5)
    for i in [26,41,56]:line(w+i,-16,w+i,16,alpha(WHITE,.74),3)
    if not v:arrow(194,0,95,0,BRASS,5,17)
    else:arrow(136,0,220,0,TEAL,5,17)
  if v:
   for i in range(3):
    yy=-99+((t*123+82*i)%242);poly([(-12,yy-10),(0,yy),(12,yy-10)],TEAL if not isred else WHITE,4)
  else:rect(-4,-23,8,46,INK,3)
 ct(320,438,('红管' if isred else '白管')+('已松开' if v else '已夹紧'),36,TEAL if v else RUST,600)
def noconnect(t):
 with group(0,33):
  check(89,91,21);text(135,90,'并排',36,TEAL,600);tubePair(426,87,.96)
  ct(430,175,'两个管口',28,INK,600)
 line(71,251,569,251,RULE,1.6)
 with group(0,244):
  cross(89,115,21);text(135,115,'合并',36,RUST,600)
  hose([(342,25),(342,76,425,80,425,118)],WATER,t,False,False,24)
  hose([(507,25),(507,76,425,80,425,118)],RED,t,False,False,24)
  hose([(425,111),(425,180)],'F89998',t,False,False,24)
  ct(425,224,'残液串色',28,RUST,600)
def beadtime(t):
 for i,(x,nm) in enumerate([(172,'02:47'),(466,'02:50')]):
  ct(x,47,nm,38,SUB,700,NUM)
  cup(x,230,1.64,P[7],.39+.32*i,False,7*i)
  ct(x,416,'已有液体' if i==0 else '可见颗粒',30,TEAL if not i else RUST,600)
 arrow(283,230,354,230,TEAL,3.6,14)
def explanation_rows(items,t,number=True,hot=-1):
 n=len(items); h=(421 if n>=4 else 404)/n
 for i,row in enumerate(items):
  y=248+(i-(n-1)*.5)*h
  if i:line(69,y-h*.49,566,y-h*.49,RULE,1.2)
  if number:
   if hot==i:circle(101,y,36,alpha(TEAL,.13))
   ct(101,y,f'{i+1:02}',38,TEAL if i==hot or hot<0 else SUB,700,NUM)
   x=164
  else:x=78
  if isinstance(row,tuple):
   text(x,y,row[0],32,INK,600,maxw=260)
   rt(557,y,row[1],31,RUST if '红' in row[1] else TEAL,600,maxw=193)
  else:text(x,y,row,35,TEAL if i==hot else INK,600,maxw=558-x)
def outside(t,key):
 # Rim viewed from the side with a true 5 mm projection and two offset tube ends.
 with group(312,269):
  p=[(-27,-111),(-17,-55,-16,70,-63,131),(-95,177)]
  poly(p,alpha(TEAL,.42),19);poly(p,INK,2.3)
  poly([(121,-111),(107,-55,111,72,158,131),(194,177)],alpha(TEAL,.42),19)
  oval(47,-112,76,15,alpha('418B89',.27))
  oval(47,-112,76,15,INK,2.3)
  for j,col in enumerate([RED,WATER]):
   dx=-93-39*j
   hose([(dx,158),(dx+8,48,dx+30,-74,dx,-156)],col,t,False,False,21)
   oval(dx,-156,11,4,INK);oval(dx,-156,7,2,col)
  line(-61,-160,-13,-160,TEAL,1.8);line(-62,-112,-30,-112,TEAL,1.8);line(-51,-160,-51,-112,TEAL,2)
  text(-9,-177,'约 5 mm',30,TEAL,600)
  ct(52,21,'瓶内',31,TEAL,600)
  ct(-162,211,'两根软管',27,INK,600)
  ct(131,211,'真瓶口',27,INK,600)
  arrow(-153,-136,-219,-170,BRASS,3.6,14)
  ct(-189,-205,'向外',28,BRASS,600)
def technical(k,t,key):
 if k=='twostreams':
  for j,x in enumerate([176,462]):
   cup(x,330,1.31,P[j],.41)
   with group(x-7,75):
    rect(-36,-30,72,97,'FFFEF8',3);rect(-36,-30,72,97,INK,3,3)
    oval(0,66,36,8,'B5CCC2');oval(0,66,36,8,INK,3)
    stream(0,68,8,256,P[j],t,1,16)
    circle(0,122,42,TEAL if j==0 else RUST,3.4)
   ct(x,472,'乳白色' if j==0 else '番茄红',31,INK if j==0 else RUST,600)
 elif k=='pick':
  for j,x in enumerate([176,464]):
   cup(x,213,1.49,P[j],.67)
   ct(x,368,['白色','红色'][j],33,TEAL if not j else RUST,600)
  ct(320,215,'或',36,INK,700,SER)
 elif k=='layers':
  for i,(r,col,w) in enumerate([(154,'FDFDF5','外套'),(128,'63968E','背板'),(91,'D9EFEB','空瓶')]):
   circle(244,250,r,col);circle(244,250,r,INK,2.5)
  for j in range(2):
   arc(244,250,109,38+j*57,47,P[j],25)
  for i,(p,q,n) in enumerate([((354,142),(493,86),'白纸'),((357,229),(494,219),'背板'),((295,338),(493,387),'软袋')]):
   leader(*p,*q,n,TEAL,29,bg=False)
  ct(244,247,'透明瓶',29,TEAL,600)
  ct(321,470,'从上面看三层结构',27,SUB,500)
 elif k=='volume':
  ct(320,37,'假设每杯倒 80 毫升',30,SUB,600)
  for j in range(8):
   cup(96+j*64,135,.47,P[j],.69,beads=4 if j==7 else 0)
  for j,(nm,n,col) in enumerate([('8 杯合计',640,RUST),('2 毫米夹层',103,TEAL)]):
   y=250+j*124
   text(67,y,nm,29,INK,600);rt(573,y,str(n)+' mL',36,col,700,NUM)
   rect(69,y+33,502,26,'DFE0D6',5)
   rect(69,y+33,502*(n/640)*ease(t,.05+j*1.14,1.22+j*1.14),26,col,5)
 elif k=='limits':explanation_rows([('能观察','红白切换'),('可尝试','外置软袋'),('未证实','原道具构造')],t,False)
 elif k=='inventory':explanation_rows([('带管软袋','2 只'),('止流夹','2 个'),('透明量杯','2 个'),('无针灌装器','1 支')],t,False)
 elif k=='kitlist':explanation_rows([('透明塑料瓶','1 只'),('软塑料背板','1 片'),('魔术贴绑带','2 条'),('白纸、薄膜','胶带')],t,False)
 elif k=='recap':explanation_rows(['一次只开一路','停滴以后再换杯','机关留在外套上'],t,True,(0 if t<3.18 else 1 if t<4.51 else 2) if key=='outro' else min(2,int(t/2.25)))
 elif k=='dose':
  for i in range(5):
   j=i%2; y=67+i*91
   selected=2 if t<1.61 else 3 if t<2.84 else 4
   if i==selected and t<4.34:rect(61,y-39,513,77,alpha(TEAL,.13),10)
   ct(99,y,str(i+1),31,SUB,700,NUM)
   drop(178,y,21,P[j],INK)
   text(231,y,'白色水' if not j else '红色水',31,INK,600)
   rt(532,y,'6 mL' if not j else '8 mL',36,TEAL if not j else RUST,700,NUM)
   if i<4:line(75,y+45,565,y+45,RULE,1.3)
 elif k=='prime':
  hose([(254,417),(254,98)],WATER,t,False,False,36)
  oval(254,97,18,5,INK);oval(254,97,13,3,MIST)
  closed=t>=6.83
  if t>3.48:oval(254,94,17*smooth(t,3.48,4.23),13*smooth(t,3.48,4.23),'80BDBF')
  valve(254,223,not closed,2)
  arrow(129,380,129,112,TEAL,4,15)
  ct(129,433,'管口朝上',27,TEAL,600)
  for y in [97,223]:line(327,y,412,y,BRASS,2)
  arrow(359,160,359,97,BRASS,2.5,12);arrow(359,160,359,223,BRASS,2.5,12)
  text(379,158,'1–2 cm',33,BRASS,600)
  ct(415,340,'管夹',29,INK,600);arrow(392,309,313,244,TEAL,2.5,12)
 elif k=='height':
  bag(194,139,1.04,WATER,1,.83)
  hose([(194,245),(194,360,301,301,301,402)],WATER,t,False)
  valve(283,352,False,.94,False,-39)
  for y in [87,402]:dash(278 if y==87 else 329,y,528,y,SUB,1.7,6,7)
  arrow(440,218,440,88,BRASS,2.6,13);arrow(440,270,440,402,BRASS,2.6,13)
  ct(440,244,'10–15 cm',32,TEAL,600)
  ct(303,458,'管口',28,TEAL,600)
 elif k=='pockets':
  rect(122,56,397,392,'C6DFD9',22);rect(122,56,397,392,TEAL,22,2.8)
  rect(280,16,82,54,'C6DFD9',4)
  poly([(280,56),(280,16),(362,16),(362,56)],TEAL,2.8)
  for j,x in enumerate([226,417]):
   bag(x,mid(131,279,smooth(t,2.74+j*.3,4.47+j*.4)),.91,P[j],j+1,.87,False,True)
   poly([(x-80,192),(x-80,388),(x+80,388),(x+80,192)],alpha(WHITE,.33))
   poly([(x-80,192),(x-80,388),(x+80,388),(x+80,192)],TEAL,5)
   dash(x-80,192,x+80,192,TEAL,2)
  ct(485,22,'上边留口',28,TEAL,600)
 elif k=='back':
  bottle(316,247,1.16,True)
  for y in [208,382]:
   rect(225,y,182,25,INK,6);rect(301,y,31,25,BRASS,4)
   arrow(460,y+12,415,y+12,BRASS,3,12)
  rect(262,96,108,84,'D2E5DE',8);rect(262,96,108,84,TEAL,8,2)
  for j,x in enumerate([295,337]):
   hose([(x,65),(x,171)],P[j],t,False,False,11);valve(x,129,False,.87)
  leader(375,134,477,98,'开口',TEAL,26,bg=False)
  ct(497,310,'绑带',29,TEAL,600)
  ct(320,464,'从背面看',29,SUB,600)
 elif k in ('tissue','verify'):
  bottle(317,221,1.08,True)
  with group(317,309,1,-8):
   poly([(-43,-23),(-26,-46),(-8,-16),(33,-45),(42,-17),(51,39),(-31,46)],WHITE)
   poly([(-43,-23),(-26,-46),(-8,-16),(33,-45),(42,-17),(51,39),(-31,46),(-43,-23)],INK,2.4)
   poly([(-31,46),(-4,-13),(17,31),(33,-41)],RULE,3.4)
  if k=='verify':
   for j,x in enumerate([131,501]):
    cup(x,319,.96,P[j],.61);check(x,208,17)
   check(317,201,19)
  else:leader(350,301,485,235,'干纸巾',TEAL,29,bg=False)
  if k=='tissue' and t>6.28:
   for j,time in enumerate([6.66,7.86,9.06,10.26,11.46]):
    x=116+j*101; on=t>=time
    circle(x,449,32,(P[j%2] if on else 'E2E1D8')); circle(x,449,32,INK,2.1)
    ct(x,449,'白红'[j%2] if on else str(j+1),28,WHITE if j%2 and on else INK,600)
  else:ct(320,447,'瓶内保持干燥' if k=='verify' else '先放纸巾，再试倒',31,TEAL,600)
 elif k=='unclip':explanation_rows(['夹紧，扶正','松绑带，拨开管头','按住外套，提起瓶子'],t,True,0 if t<2.5 else 1 if t<4.9 else 2)
 elif k=='diagnose':explanation_rows([('漏水','查夹子与接头'),('不出水','排气、理直管'),('瓶内湿','管头再向外')],t,False)
 else:raise KeyError(k)
def figure(note,t,key,src):
 p=note.plate; k=key
 if p in ('intro','rose','stem'):rose(t,p=='stem')
 elif p=='inletq':input_q(t)
 elif p=='orangebag':orangebag(t,k)
 elif p=='inout':reuse(t)
 elif p in ('whitecrop','redcrop','beadscrop'):streamcrop(src,p)
 elif p in ('twosync','twostill'):
  st,frac=pour_state(src) if p=='twosync' else (0,0)
  levels=[.89,.87]
  if src is not None:
   for a,b,_,_,side in Pours[:5]:
    levels[side-1]-=(.15 if side==1 else .19)*smooth(src,a,b)
  two_paths(320,227,1.01,t,state=st,fill=.07+.57*frac,levels=levels)
 elif p=='model':
  circle(304,246,231,radial(300,199,269,['2D5558','0D2831']))
  model('window',303,246,.668)
  leader(308,90,471,77,'管夹',AQUA,27,bg=True)
  leader(268,335,94,363,'软袋',GOLD,27,bg=True)
  leader(395,248,517,280,'白纸',AQUA,27,bg=True)
 elif p in ('pair','fill'):pair(t,p=='fill',k)
 elif p=='pinch':pinchdetail(t,k)
 elif p=='five':five(t,k)
 elif p in ('index7','index8'):listcups(t,7 if p=='index7' else 8)
 elif p=='first3': first3(t)
 elif p in ('callers','orders'):callers(t,p,src)
 elif p in ('swap','swapback'):swap(src,p=='swapback')
 elif p=='bubble':intake_open(t)
 elif p in ('gate','gateparts'):gate(t,k if p=='gate' or not k=='pearlgate' else 'gateparts')
 elif p=='beadtime':beadtime(t)
 elif p=='divided':divided(t)
 elif p in ('tear','split','inspect'):torn(t,p,src)
 elif p=='ports':ports(t)
 elif p=='nogap':noconnect(t)
 elif p=='outside':outside(t,k)
 else:technical(p,t,k)
