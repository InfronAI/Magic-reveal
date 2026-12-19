from vision import *
from PIL import Image,ImageDraw,ImageFont
samp=[
(25,(567.8,246.8),(566.4,398.0)),(65.8,(467.2,207),(457.9,359.0)),(69.43,(540,254.2),(539.1,400.0)),(193.97,(553.4,146),(546,282.0)),
(209.4,(393,26.5),(378.6,170.4)),(210.07,(450,66),(361,187)),(210.23,(436.5,64.3),(353.5,186.7)),(210.8,(431.2,79.2),(354.9,202.6))]
def gg(a,xy,minx,miny,maxx,maxy,k,step=5):
 a=cv2.resize(a[miny:maxy,minx:maxx],(k*(maxx-minx),k*(maxy-miny)),interpolation=cv2.INTER_CUBIC)
 board=Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGR2RGB))
 lay=Image.new('RGBA',board.size)
 g=ImageDraw.Draw(lay)
 font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',12)
 for i in range(math.ceil(minx/step)*step,maxx,step):
  u=(i-minx+.5)*k;g.line([u,0,u,board.height],(70,180,150,136 if i%10==0 else 45))
  if i%10==0:
   for y in (4,board.height-20):g.text((u,y),str(i+xy[0]),fill='#f5dd9a',stroke_fill='#111111',stroke_width=1,font=font,anchor='mt')
 for j in range(math.ceil(miny/step)*step,maxy,step):
  v=(j-miny+.5)*k;g.line([0,v,board.width,v],(70,180,150,141 if j%10==0 else 47))
  if j%10==0:
   for x in (1,board.width-2):g.text((x,v),str(j+xy[1]),fill='#f5dd9a',stroke_fill='#111111',stroke_width=1,font=font,anchor='lm' if x==1 else 'rm')
 board.paste(lay,(0,0),lay)
 return board
def aligned(samp,mag=2,report=True):
 thumb=Image.new('RGB',(4*120*mag,2*214*mag))
 for j,(t,top,bottom)in enumerate(samp):
  tt=studio_time(t);s=raw('studio',tt,1 if t<200 else 1.6)
  y=np.subtract(bottom,top);h=np.linalg.norm(y);y=y/h
  x=np.array([y[1],-y[0]])
  m=np.vstack([x,y]);b=np.array([60,25])-m@top
  result=cv2.warpAffine(s,np.column_stack((m,b)),(120,214),flags=cv2.INTER_CUBIC)
  board=gg(result,(-60,-25),0,0,120,214,mag)
  thumb.paste(board,(j%4*120*mag,j//4*214*mag))
  if report:print(t,round(tt,3),round(h,1))
 thumb.save(str(ROOT/'test/alignVol.jpg'),quality=97)
def xy(t,region,name,mag=5):
 img=raw('studio',studio_time(t),1.35)
 gg(img,(0,0),*region,mag).save(str(ROOT/'test'/f'axis{name}.jpg'),quality=97)
if __name__=='__main__':
 aligned(samp,3)
 xy(65.8,(410,180,588,458),'two')
 xy(69.43,(480,168,635,446),'two2',4)
 xy(210.23,(294,21,495,240),'expose',4)
 xy(209.4,(310,0,465,210),'expose1',4)
