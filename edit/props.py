import draw as g
from draw import *
def halo(x,y,r=190):
 circle(x,y,r,alpha(TEAL,.047));circle(x,y,r,alpha(TEAL,.16),1.25)
 for a in [0,90,180,270]:
  with group(x,y,1,a):
   line(r-5,0,r+6,0,alpha(TEAL,.38),1.6)
def floor(x,y,w,h=9,dark=False):
 with group(x,y):
  g.c.scale(1,h/w)
  circle(0,0,w,radial(0,0,w,[alpha(DARK,.35 if dark else .2),alpha(INK,0)]))
def vesselpath():
 return path([(-39,-157),(-33,-134,-34,-124,-34,-113),(-34,-76,-64,-72,-64,-34),(-64,143),(-64,159,-57,164,-46,164),(46,164),(59,164,64,158,64,143),(64,-34),(64,-71,34,-76,34,-113),(34,-125,33,-135,39,-157)],False)
def bottle(x,y,s=1,clear=False,angle=0,dark=False,cap=True,detail=True):
 with group(x,y,s,angle):
  stroke=AQUA if dark else INK
  if not clear:stroke=MIST if dark else INK
  p=vesselpath()
  if clear:
   hi=alpha('CAF8EE',.15) if dark else alpha('E2F4EE',.8)
   shade=alpha('629E9C',.54) if not dark else alpha('73CCBE',.49)
   fill=grad(-62,0,61,0,[shade,hi,alpha('D0EFEB',.19),hi,shade],[0,.13,.64,.89,1])
  else:fill=grad(-64,0,64,0,['CFD4CD','FFFEF6','FAF9F1','DFE3DB','CACEC5'],[0,.19,.58,.91,1])
  draw_path(p,fill);draw_path(p,stroke,3.3)
  if cap:oval(0,-157,39,8,'173C41' if dark else '96B4AE',3 if clear else 0);oval(0,-157,39,8,stroke,3)
  if detail:
   poly([(-22,-121),(-22,-74,-51,-73,-51,-31),(-51,122)],alpha(WHITE,.72),5)
   line(53,-12,53,132,alpha(TEAL,.23),2)
   poly([(-56,143),(-50,153,50,153,56,143)],alpha(stroke,.41),2)
   if clear:oval(0,139,55,9,alpha(stroke,.42),2)
def flower(x,y,s,phase=0):
 with group(x,y,s):
  # Anchor at bottom of stem.
  for i,(dx,dy,r) in enumerate([(-62,-96,27),(36,-116,24),(-13,-148,36)]):
   poly([(0,0),(dx*.12,-66,dx,dy)],TEAL,4)
   with group(dx,dy,1,.6*sin(phase+i)):
    for j in range(7):
     with group(0,0,1,360*j/7):oval(r*.35,.0,r*.66,r*.49,['AA2C29','C24031','D74639'][j%3])
    circle(0,0,r*.62,'D54337');arc(0,0,r*.62,12,200,'F7966D',3);arc(0,0,r*.47,140,190,'9C251F',4);circle(0,0,r*.2,GOLD)
  for i,(xx,yy,theta) in enumerate([(-4,-32,-40),(9,-47,32),(-25,-75,-70),(24,-85,68)]):
   with group(xx,yy,1,theta):
    poly([(0,0),(-17,-13,-10,-35,0,-45),(12,-26,15,-11,0,0)],TEAL if i%2 else '41886D');line(0,-4,0,-35,'8DBE8A',1.5)
def cup(x,y,s,col,amt=.62,dark=False,beads=0,angle=0,outline=None,marks=False):
 with group(x,y,s,angle):
  stroke=outline or ('AFD2CE' if dark else INK)
  r=path([(-51,-60),(-39,55),(-38,65,-33,68,-28,69),(28,69),(35,68,39,65,40,55),(51,-60)],True)
  draw_path(r,alpha('A4DCD6',.085 if dark else .25))
  if amt>.001:
   h=63-amt*117;j=39.5+amt*11
   with crop(r):
    if angle:g.c.rotate(-angle)
    rect(-103,h,206,134-h,grad(-51,0,51,0,[mix(col,INK,.20),col,mix(col,'465A47',.11)],[0,.48,1]))
    oval(0,h,j if not angle else 100,7.6,mix(col,WHITE,.31))
    if beads:
     for bx,by in [(-21,54),(2,54),(21,50),(-11,36),(11,31),(-27,23),(26,21),(5,13)][:int(beads)]:
      circle(bx,by,7,'302921');circle(bx-2.6,by-2.3,1.6,'AC876C')
  draw_path(r,stroke,3.35);oval(0,-60,51,10.5,'183D44' if dark else 'F6F7EC',2)
  oval(0,-60,51.2,10.5,stroke,3.15)
  line(-39,-38,-32,43,alpha('FFFFFF',.78),4.2)
  if marks:
   for j in range(5):line(41-j*1.25,-29+j*18,29-j*1.25+(j%2)*5,-29+j*18,alpha(stroke,.8),1.8)
def bag(x,y,s,col,idx=None,amt=.88,dark=False,flip=False,edge=None):
 with group(x,y,s):
  if flip:g.c.scale(1,-1)
  out=edge or (MIST if dark else INK)
  p=path([(-70,-76),(-66,-86,-61,-88,-51,-87),(51,-87),(67,-88,70,-83,70,-73),(65,-6,72,28,69,70),(69,80,66,85,57,86),(19,86),(12,90),(12,101),(-12,101),(-12,90),(-18,86),(-56,86),(-69,86,-71,78,-69,64),(-65,0,-71,-39,-70,-76)],True)
  draw_path(p,alpha('B0D7CF',.17 if dark else .5));draw_path(p,out,2.8)
  q=path([(-59,-68),(-58,-78,-50,-76,-46,-76),(44,-76),(61,-76,59,-72,59,-63),(57,0,64,48,58,69),(56,75,53,76,46,76),(-42,76),(-59,77,-60,72,-59,62),(-56,14,-61,-36,-59,-68)],True)
  with crop(q):
   if flip:g.c.scale(1,-1)
   h=75-amt*150
   rect(-62,h,124,86-h,grad(-60,0,60,0,[mix(col,INK,.24),col,mix(col,WHITE,.03),mix(col,INK,.17)],[.0,.18,.64,1.0]))
   oval(0,h,61,4,mix(col,WHITE,.27))
   poly([(-48,-57),(-52,-35,-44,35,-46,52)],alpha(WHITE,.63),4.4)
   for i in range(6):line(50,-43+i*17,36+(i%2)*6,-43+i*17,alpha(INK if col==WATER else WHITE,.48),1.7)
  draw_path(q,alpha(out,.55),1.65)
  rect(-14,87,28,15,TEAL,3);rect(-11,97,22,9,alpha(out,.85),2)
  if idx!=None:
   if flip:g.c.scale(1,-1)
   circle(0,7,24,INK if col==WATER else WHITE)
   ct(0,7,str(idx),30,WHITE if col==WATER else INK,700,NUM)
def hose(points,col,t=0,run=False,dark=False,w=15,start=0,end=1):
 under='8FAFB0' if dark else INK
 p=path(points);draw_path(p,under,w+4.5)
 draw_path(p,col,w);draw_path(p,alpha(WHITE,.24),w*.29)
 if run:
  pm=sk.PathMeasure(p,False);L=pm.getLength()
  for j in range(0,int(L/40)+1):
   a=(t*105+j*40)%(int(L/40+1)*40)
   if start*L+4<a<end*L-6:
    pos,tang=pm.getPosTan(a)
    x,y=pos.x(),pos.y()
    with group(x,y,1,math.degrees(atan2(tang.y(),tang.x()))):
     poly([(-4,-4),(2,0),(-4,4)],TEAL if col==WATER else WHITE,2.6)
def valve(x,y,open,s=1,dark=False,angle=0):
 with group(x,y,s,angle):
  edge='B1D9D2' if dark else INK
  body=AQUA if open and dark else TEAL if open else ('EBA856' if dark else 'B96237')
  bx=15 if open else 1
  for sign in [-1,1]:
   with group(0,0):
    g.c.scale(sign,1)
    rect(bx,-14,21,28,body,3);rect(bx,-14,21,28,edge,3,1.8)
    line(bx+13,-6,bx+13,6,alpha(WHITE,.8),2)
  if not open:
   rect(-15,-6,30,12,body,3)
   line(-10,0,10,0,WHITE,2.7)
def stream(x,y,x2,y2,col,t,frac=1,w=11,dark=False):
 if frac<=0:return
 if frac<1:
  x2=mid(x,x2,frac);y2=mid(y,y2,frac)
 pts=[(x,y),(mid(x,x2,.87),y+17,x2,y2)]
 if col in [WATER,P[0]] and not dark:poly(pts,alpha(INK,.56),w+3.6)
 poly(pts,col,w);poly(pts,alpha(WHITE,.23),w*.33)
def tubePair(x,y,s=1,col1=WATER,col2=RED,dark=False):
 with group(x,y,s):
  for v,col in [(-1,col1),(1,col2)]:
   xx=v*53
   circle(xx,0,48,MIST if dark else INK);circle(xx,0,44,alpha(WHITE,.97))
   circle(xx,0,34,mix(INK,col,.61));circle(xx,0,29,col)
   arc(xx,0,26,195,82,alpha(WHITE,.84),3)
def two_paths(x,y,s,t,state=0,fill=.4,dark=False,labels=True,levels=None):
 """Cross section of two hanging bags. The open valve is the sole running side."""
 with group(x,y,s):
  for side,col,num in [(-1,WATER,1),(1,RED,2)]:
   dx=side*146;gap=side*12
   active=num==state
   bright=WHITE if dark else INK
   if labels:
    ct(dx,-190,'白色水' if num==1 else '红色水',30,bright,600)
   hose([(dx,-40),(dx,72),(dx,107,gap,77,gap,135)],col,t,active,dark)
   valve(dx,35,active,1.18,dark)
   bag(dx,-90,.84,col,num,levels[num-1] if levels else (max(.4,.87-fill*.4) if active else .87),dark)
   if labels:
    chip(dx,147,'松开' if active else '夹紧',DARK if (active or not dark) else MIST,AQUA if active else ('24424A' if dark else 'E3E0D3'),26,16)
  cup(0,214,.61,P[max(0,state-1)],fill if state!=0 else 0,dark)
  if state:stream(-12 if state==1 else 12,135,-5 if state==1 else 5,245-65*fill,P[state-1],t,1,9,dark)
def iconlogo(x,y,s=1):
 with group(x,y,s):
  poly([(-10,-27),(-9,-18),(-9,-10,-21,-6,-21,4),(-21,25),(-21,31,-16,31), (15,31),(20,31,20,25),(20,4),(20,0,18,-3,16,-5)],GOLD,3)
  line(-13,-27,9,-27,GOLD,3.5)
  poly([(-19,10),(-4,0,5,17,19,7)],GOLD,2.7);star(11,-12,14,GOLD);star(25,-25,6,AQUA)
def icon(x,y,kind,col):
 with group(x,y):
  if kind=='live':
   poly([(-20,0),(0,-24,20,0),(0,24,-20,0)],col,2.6);circle(0,0,5.5,col)
  elif kind=='theory':
   for i in [-7,2,11]:
    if i==-7:poly([(0,i-10),(17,i), (0,i+10),(-17,i),(0,i-10)],col,2.2)
    else:poly([(-17,i),(0,i+10),(17,i)],col,2.2)
  elif kind=='how':
   poly([(-8,-17),(8,-17),(8,-9),(18,13),(17,17,13,17),(-13,17),(-17,17,-18,13),(-8,-9),(-8,-17)],col,2.6)
   line(-12,-17,12,-17,col,2.6);line(-11,4,11,4,col,2.7)
  else:
   circle(0,0,16,col,2.7);line(-8,0,8,0,col,2.5);line(0,-8,0,8,col,2.5)
def mini_label(x,y,t,sz=28,col=GOLD):
 w=measure(t,sz,600)+34
 rect(x-w*.5,y-sz*.88,w,sz*1.76,alpha('06171D',.88),8)
 ct(x,y-1,t,sz,col,600)
def leader(x,y,tx,ty,t,col=GOLD,sz=30,align='l',bg=True):
 w=measure(t,sz,600)
 z=tx-w*.5-18 if tx>x else tx+w*.5+18
 elbow=max(x,min(z,z-34)) if tx>x else min(x,max(z,z+34))
 points=[(x,y),(elbow,ty),(z,ty)]
 if bg:poly(points,alpha(DARK,.67),5.8)
 poly(points,col,2.7)
 circle(x,y,6,col);circle(x,y,9,alpha(DARK,.42),2)
 if bg:mini_label(tx,ty,t,sz,col)
 else:ct(tx,ty,t,sz,col,600)
def focus(x,y,r,t=0,col=GOLD,opacity=1):
 if opacity<=.01:return
 with group(x,y,opacity=opacity):
  circle(0,0,r+2,alpha(DARK,.48),5);circle(0,0,r,alpha(col,.54),2.4)
  for a in range(4):
   arc(0,0,r,9+a*90+sin(t*2)*13,46,col,4)
  circle(0,0,r+9+(t*20)%17,alpha(col,.31*(1-(t*20)%17/17)),2.2)
def frame(x,y,w,h,col=GOLD,op=1,l=22):
 if op<=0:return
 with group(x,y,opacity=op):
  for xx,yy,d in [(-w*.5,-h*.5,0),(w*.5,-h*.5,90),(w*.5,h*.5,180),(-w*.5,h*.5,270)]:
   with group(xx,yy,1,d):
    poly([(0,l),(0,2),(2,0),(l,0)],alpha(DARK,.57),8)
    poly([(0,l),(0,2),(2,0),(l,0)],col,4)
