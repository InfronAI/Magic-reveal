from pathlib import Path
d=Path("research/review")
e=(d/'backups/essay.py').read_text()
e=e.replace(" elif k=='contrast':",""" elif k=='topup':
  context('第四次，他又给红杯添了多少？','谦君一法刘谦工作室   /   BV1Y4411z7wW　·　同一机位，时间以工作室版为准')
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
 elif k=='contrast':""")
e=e.replace("第四次，他又给红杯添了多少？","第四次，留意红杯里的液面")
e=e.replace(" elif k=='balloon':",""" elif k=='recipe':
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
  lines(x,791,['第三至第五杯才用到气球。','这是作者的说明，未用于核算','刘谦的瓶子。'],42,26,MUST,503)
 elif k=='balloon':""")
e=e.replace(" elif k=='burst':",""" elif k=='reserve':
  context('他为什么把奶茶留在最后？',src)
  if t<4.93:
   u=766.85+t
   video('maker',u,'后放的深色可以盖住之前的残色',lab='复演者的原话见画面下方',tc='BV1QkPxzWEkB　'+timecode(u))
   info('颜色有次序','前面先放浅色饮料。|他建议把咖啡、奶茶等|留到最后再倒。','这有助于遮住瓶内残色，|无法解释所有颜色的回切。','复演者的设计',MINT)
  else:
   u=789.55+(t-4.93)
   video('maker',u,'作者展示他推荐的抽签袋',lab='第三方教学',tc='BV1QkPxzWEkB　'+timecode(u))
   info('抽签也有安排','他的目标是让人抽到|备好的饮料名。','刘谦的饭局中，朋友直接|喊出饮料名，没出现抽签袋。','复演者的设计',MINT)
 elif k=='burst':""")
e=e[:e.index(" elif k=='limit':")]+""" elif k=='limit':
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
"""+e[e.index("def comparegao"):]
e=e[:e.index('def beads(t,d):')]+"""def beads(t,d):
 context('杯子里，先后看见了什么？','谦君一法刘谦工作室   /   BV1Y4411z7wW　·　时间以工作室版为准')
 for i,(n,tx1,pointxy,ref) in enumerate([(4225,'先有浅色液流',None,'02:48.47'),(4236,'液面下可见深色点',(591,276),'02:48.93'),(4239,'两点接近杯底',(585,291),'02:49.03'),(4260,'随后出现更多',(576,284),'02:49.87')]):
  x=64+i*453;u=studio_pts[n]
  wh=show('studio',u,(x,161,433,583),(582.5,266,84),track=i)
  if pointxy and t>1.46+i*.84:
   xx,yy=wh(*pointxy)
   bracket(xx,yy,[0,70,126,145][i],[0,68,87,143][i],MUST,smooth(t,1.46+i*.84,1.81+i*.84),3.5)
  flag(x+14,201,timecode(u),PI,sz=22)
  rule(x,767,433,B3)
  label(x,819,tx1,32,PI,600,428);label(x,879,'原片约　'+ref,24,LIGHT)
"""+e[e.index('def unmask'):]
e=e.replace("左　原片原亮度      /      右　2019 年同一画面的另一转码　·　只提亮暗部","左　原片原亮度      /      右　工作室版 · 同一机位 · 暗部提亮").replace("u=min(6182/30,205.1+t/3.76);b=early(u)","u=min(6182/30,205.1+t/3.76);b=studio_time(u)").replace("wh2=split(977,879,'b',b,(485,264,228),'2019 年转载 · 暗部提亮',gamma=2.05,right=timecode(b))","wh2=split(977,879,'studio',b,(489,250,246),'刘谦工作室 · 暗部提亮',gamma=2.05,right=timecode(b))")
e=e.replace("x,y=wh2(495,270)","x,y=wh2(494,255)").replace("point(x-8,y+69,1622,593,'细线',14,MUST,24)","point(x-5,y+65,1652,612,'细线',14,MUST,24)")
e=e.replace("('饭局','日落也会逃逸　／　鹏鹏君驾到','BV18pW968ED5　·　BV1ub411i79w')","('饭局','日落也会逃逸　／　谦君一法刘谦工作室','BV18pW968ED5　·　BV1Y4411z7wW')")
e=e.replace("['第三至第五杯才用到气球。','这是作者的说明，未用于核算','刘谦的瓶子。']","['第三至第五杯才用到气球。','五种效果里，有两种','共用同一份底液。']")
(d/'essay.py').write_text(e)
