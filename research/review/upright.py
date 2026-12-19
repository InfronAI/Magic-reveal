"""Compare the upright handling, including the nine frames immediately after the creator's arrow."""
from essay import context,split,flag,bracket,MUST,MINT,PI,timecode,lerp_keys,smooth,studio_time
def demonstrate(t,d):
 ref=18782/30 # 10:26.07 at 30 fps
 if t<10.83:
  context('后来这一次，瓶口也朝上','苹果是什么水果 2026 年教学　／　左右同一帧，右侧放大')
  if t<3.8:u=620.6+t
  elif t<6.33:u=624.4+(t-3.8)*(.566)
  elif t<7.96:u=625.833333+(ref-625.833333)*(t-6.33)/1.63
  elif t<9.32:u=ref
  else:u=min(626.40,ref+(t-9.32)*.28)
  u=round(u*30)/30
  on=abs(u-ref)<.01
  where=split(64,879,'maker',u,(425,231,623),'作者标出了自己的失误' if u<625.8 else '看手和瓶沿之间',lab='失手回放' if not on else '停在这里',right='BV1QkPxzWEkB　'+timecode(u))
  if u>=623.61:flag(85,787,'大箭头是作者加的',MUST,sz=22)
  cen=lerp_keys(u,[(620.6,541,154,280),(621.65,537,155,263),(622.65,519,167,235),(624.4,500,192,211),(625.3,503,212,188),(625.8,508,236,176),(626.4,508,236,176)])
  tag='手在瓶口上方' if u<624.26 else '蓝色的一截露出来了' if u<625.94 else '蓝色部分横跨瓶沿' if u<626.16 else '手向右落下，蓝色消失'
  wh=split(977,879,'maker',u,cen,tag,lab='瓶口局部' if t<6.33 else '逐帧慢放' if not on and t<10.48 else '局部定格',right=timecode(u))
  if on:
   x,y=wh(516,236);bracket(x,y,186,181,MINT,smooth(t,7.84,8.14))
 else:
  context('看清他抓住瓶口的时机','左　复演者的蓝色残件　　　　右　刘谦饭局 · 工作室版')
  wh=split(64,879,'maker',ref,(508,236,176),'手在上，蓝色部分跨过瓶沿',right=timecode(ref),lab='复演者 · 定格')
  x,y=wh(516,236);bracket(x,y,186,181,MINT)
  # Compare only the release of the neck as the outer sheet is opened. 
  f=round(min(6112,6058+max(0,t-10.83)*7.35))
  u=studio_time(f/30)
  cen=lerp_keys(f,[(6058,481,232,227),(6088,481,229,225),(6096,492,227,222),(6106,497,218,224),(6112,495,211,226)])
  tag='白套开缝，双手在瓶身' if f<6084 else '瓶口露出来了' if f<6099 else '这只手从侧面握住瓶颈'
  wh=split(977,879,'studio',u,cen,tag,lab='刘谦 · 慢放' if f<6112 else '刘谦 · 定格',right='工作室版　'+timecode(u))
  if f>=6084 and f<6098:
   a=smooth(f,6084,6087)*(1-smooth(f,6096,6098));x,y=wh(482,198);bracket(x,y,178,124,MUST,a)
  if f>=6103:
   x,y=wh(503,190);bracket(x,y,244,146,MUST,smooth(f,6103,6108))
  flag(997,789,'对应原片　'+timecode(f/30),PI,sz=22)

