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
   xx,yy=wh(*[(436,193),(460,134)][j]);bracket(xx,yy,122,198,MINT,.97)
   xx,yy=wh(585,266);bracket(xx,yy,129,202,MUST,.98)

