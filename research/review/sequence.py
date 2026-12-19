"""Use the three visible releases of the bottle to compare actual choices in a single timeline."""
from design import *
from hands import flat,samples
from functools import lru_cache
from essay import context,video,under,split,info,picbox,lit
stops=[(73.0,(618,293,559),'试喝牛奶、番茄汁','第一次放桌上'),(102.07,(385,318,701),'把可乐递给朋友','第二次放桌上'),(132.8,(466,246,601),'接过银壶','朋友接手白瓶')]
# Timing samples are frames of pouring, not assertions about the start of a pour.
duets=[
 [(44.1,(629,327,368),'牛奶'),(56+26/30,(476,225,375),'番茄汁')],
 [(82.2,(526,265,374),'芒果汁'),(95+8/30,(517,263,371),'可乐')],
 [(113.0,(548,280,366),'乌龙茶'),(123+7/30,(594,313,349),'西瓜汁')],
 [(150+25/30,(552,272,361),'苹果汁'),(166+14/30,(568,265,367),'珍珠奶茶')]]
def round_list(t,active=-1,right=1245):
 x=right
 label(x,184,'按现场报出的名称记录',25,LIGHT,550)
 label(x+491,184,'出水次数',24,LIGHT,500)
 rule(x,229,608,B3)
 for i,row in enumerate(duets):
  cc=MUST if active==i else MINT if active<0 or i<active else LIGHT
  y=282+i*139
  if i==active:rect(x-24,y-42,5,96,MUST,2)
  mono(x,y,'0'+str(i+1),25,cc)
  song(x+77,y,row[0][2]+'  ·  '+row[1][2],39,PI if active<0 or i<=active else LIGHT,385)
  rt(x+601,y,'5 次' if i==0 else '2 次',32,cc,600)
  label(x+78,y+49,'白、红、白、红、白' if i==0 else '各倒一次',24,cc)
  rule(x,y+86,608,B3)
 label(x,861,'共 8 种，11 次出水。',34,MINT,600)
def framepair(i,a,pad=0):
 for u,(sec,cen,name) in enumerate(duets[i]):
  x=64+577*u
  shotx,shoty,ww=cen
  q=sec
  # Both images are taken at a specific instant in the pour.
  wh=show('a',q,(x,171,555,523),(shotx,shoty+3,ww),track=u+1)
  flag(x+16,211,timecode(q),PI,sz=23)
  rule(x,722,555,B3)
  song(x,780,name,47,PI,550)
 label(64,869,['唯一来回续杯的一轮','白瓶第一次放回桌面之后','白瓶第二次放回桌面之后','从朋友手中接回白瓶之后'][i],32,MUST,600)
def rests(k,t,d):
 if k=='rests':
  context('从第一杯到最后一杯，他什么时候松了手？','饭局原片   /   留意白瓶、两只手和桌面')
  for i,(sec,cen,action,where) in enumerate(stops):
   x=64+i*605
   tm=[min(73.63,70.2+t*.8),min(101.98,101.1+max(t-2.93,0)*.62),min(132.8,129.28+max(t-4.5,0)*.87)][i]
   if i==1:
    cen=lerp_keys(tm,[(101.1,483,288,697),(101.65,399,303,680),(102.06,380,314,691)])
   if i==2:cen=lerp_keys(tm,[(129.28,533,234,648),(130.65,510,249,632),(132.8,466,246,601)])
   if i==0:cen=lerp_keys(tm,[(70.2,617,311,561),(71.43,648,303,576),(72.32,635,292,563),(73.63,617,293,574)])
   w=show('a',tm,(x,161,581,526),cen,track=i+1)
   flag(x+20,205,timecode(tm),PI,sz=23)
   rule(x,713,581,B3)
   label(x,764,action,27,LIGHT,550)
   song(x,848,where,45,PI,565)
   onset=[4.38,5.15,8.64][i]
   if t>onset:
    xx,yy=w(*[(657,362),(383,432),(438,268)][i]);bracket(xx,yy,[96,101,107][i],[196,173,156][i],MUST,smooth(t,onset,onset+.5))
 elif k=='rounds':
  context('三次离手，十一回出水自然分成四轮','左　瓶口与杯子同框     /     右　按出水顺序归在一起')
  i=0 if t<8.3 else 1 if t<11.2 else 2 if t<14.3 else 3
  round_list(t,i if t>4.23 else -1)
  framepair(i,t)
 elif k=='twocalls':
  context('听听桌上的人，点了哪些饮料','饭局原声   /   先听名字，再听刘谦接了哪一句')
  for i,(s,c,word,tail) in enumerate([(87.9,(476,253,903),'第一次点单','芒果汁之后'),(106.3,(504,258,913),'第二次点单','递出可乐之后')]):
   x=64+i*912
   split(x,880,'a',s,c,word,right=tail,track=i,y=170,h=560)
   flag(x+21,214,timecode(s),PI,sz=25)
   label(x,864,'先记下两个声音' if i==0 else '有没有人重复刚才的点单？',32,MINT,570)
 elif k in ('realA','real3'):
  first=k=='realA'
  u=sc.originals[k][1]+t
  context('同一桌人，两次点单','刘谦的饭局表演　 /　 现场原声，按原速播放')
  video('a',u,'第一次 · 芒果汁之后' if first else '第二次 · 递出可乐之后',lab='现场原声')
  under(1340,200,'大家喊出的选项',MUST)
  rule(1340,247,506,B3)
  heard=[(89.08,'可乐'),(89.72,'乌龙茶')] if first else [(108.26,'可乐'),(108.61,'西瓜汁'),(109.64,'乌龙茶'),(110.04,'奶茶')]
  start=90.89 if first else 110.86
  answer='可乐' if first else '乌龙茶'
  for i,(tc,w) in enumerate(heard):
   y=325+i*96
   if u>tc:
    song(1340,y,w,48,MINT if u>=start and w==answer else PI)
    if u>=start and w==answer:label(1579,y,'他接了这句',26,MINT,600)
   else:line(1340,y,1425,y,NEUT,2.5)
  rule(1340,732,506,B3)
  label(1340,795,'多人同时说话，按能听清的',27,LIGHT)
  label(1340,842,'饮料名记录，重名只列一次。',27,LIGHT)
 elif k=='answer':
  context('两次都有人喊可乐和乌龙茶','饭局原片   /   左右各看他接着倒了什么')
  for i,(sec,cen,name) in enumerate([duets[1][1],duets[2][0]]):
   x=64+i*913
   when=sec+min(.44,max(-.41,(t-4.36-i*1.4)*.26))
   show('a',when,(x,292,880,438),cen,track=i)
   flag(x+19,334,timecode(when),PI,sz=24)
   label(x,207,['第一次','第二次'][i],28,LIGHT,600)
   for j,s in enumerate(['可乐','乌龙茶']):
    tz=2.55 if i==0 else 4.47
    high=i==j and t>=tz
    xx=x+197+j*205
    if high:rect(xx-18,163,[131,178][j],87,MINT,6)
    song(xx,207,s,45,TX if high else PI)
   rule(x,757,880,B3)
   song(x,817,'接着倒了'+name,46,MINT if t>2.5+i*2 else PI)
  if t>6.29:
   with group(opacity=smooth(t,6.29,6.71)):text(64,900,'点单里有重复。后三轮的出水里，没有重复前一轮的饮料名。',31,MUST,600)

@lru_cache(24)
def gripphoto(i):
 f=flat(i,dims=(824,362),box=(-.04,-.41,1.08))
 return g.fromarray(cv2.cvtColor(f,cv2.COLOR_BGR2RGBA))
def handpanel(i,x,y,w,name,color,highlight=0):
 h=w*362/824
 image(gripphoto(i),x,y,w,h)
 if highlight>0:
  sx,sy={0:(.269,.157),1:(.307,.295),2:(.278,.402),3:(.341,.294),4:(.294,.416),5:(.229,.36),6:(.23,.282),13:(.217,.345)}[i]
  bracket(x+sx*w,y+sy*h,w*.121,h*.32,color,highlight,3)
 label(x,y+h+40,name,31,color,600,w*.6)
 mono(x+w,y+h+40,timecode(samples[i][1]),23,LIGHT,'r')
def gripscreen(k,t,d):
 if k=='knuckle':
  context('红杯和白杯，小指有什么变化？','按瓶底与瓶口的连线转平、等比缩放   /   原片定格')
  for j,(i,desc,c,sec) in enumerate([(1,'第一次红色',MUST,1.72),(3,'给红杯续杯',MUST,2.9),(2,'给白杯续杯',MINT,5.34),(4,'再给白杯续杯',MINT,6.18)]):
   x=64+(j%2)*595;y=162+(j//2)*406
   handpanel(i,x,y,571,desc,c,smooth(t,sec,sec+.34))
  info('靠瓶底的|那根手指','上排两次，指尖抬起。|下排两次，指尖显得低些。','比较时，别漏掉|另一种饮料。','观察位置',MUST)
 else:
  context('小指翘起来，能选出每轮的第二种吗？','上　转平对照    /    下　同一帧的瓶口和液流')
  for col,(i,drink,place,cen,when) in enumerate([
    (1,'番茄汁','第一轮的第二种',(557,245,197),0.),
    (6,'可乐','第二轮的第二种',(602,311,236),.63),
    (13,'芒果汁','第二轮的第一种',(599,284,209),10.33)]):
   x=64+606*col;w=580
   c=MINT if col==2 else MUST
   if col==2 and t<8.37:
    under(x+36,197,'再试一杯',MINT)
    rule(x+35,251,533,B3)
    song(x+35,344,'把可乐之前',51,PI)
    song(x+35,423,'那杯也找出来',51,PI)
    lines(x+35,588,['刚拿起白瓶时，','这次的小指会放低吗？'],54,32,'C0D1D3',521)
    continue
   with group(opacity=1 if col!=2 else smooth(t,8.37,8.73)):
    handpanel(i,x,162,w,drink,c,smooth(t,when,when+.34))
    show('a',samples[i][1],(x,498,w,272),cen,track=col)
    rule(x,802,w,B3)
    if t>2.5:
     with group(opacity=smooth(t,2.5,3.03)):
      song(x,868,place,41,c,566)
def inlet(t,d):
 context('复演里的第一杯，倒进去之后去了哪里？','苹果是什么水果   /   BV1QkPxzWEkB　·　作者讲解自己的做法')
 if t<3.02:
  u=30.1
  video('a',u,'饭局里的橙色液体，从透明杯中倒入',(555,304,308),lab='刘谦的饭局')
  info('先记住这杯','透明杯里能看见颜色。|橙色液体流进白瓶，|下一杯是白色。','这和复演者的开局|有个重要区别。','原片',MUST)
 else:
  u=374.15+t-3.02 if t<7.25 else 393.15+(t-7.25)
  video('maker',u,'复演者用另一只包装来介绍起始饮料',(390,241,707),lab='教学画面')
  info('先换包装，|再把底液倒入','作者建议另装浅色葡萄汁。|包装上写的饮料，|可以和实际内容不同。','这里讲的是教学流程。|饭局里看不见这样的换装。','复演者的开局',MINT)

