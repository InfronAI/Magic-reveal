from compare import *
from PIL import Image,ImageDraw,ImageFont
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',13)
def inspect(c,idx,x1,x2,y1,y2,z=4):
 c.set(1,idx);ok,b=c.read();assert ok
 out=Image.fromarray(cv2.cvtColor(b[y1:y2,x1:x2],cv2.COLOR_BGR2RGB)).resize(((x2-x1)*z,(y2-y1)*z),Image.Resampling.BICUBIC)
 layer=Image.new('RGBA',out.size)
 dr=ImageDraw.Draw(layer)
 for i in range(x1,x2,5):
  u=(i-x1+.5)*z
  dr.line((u,0,u,out.height),fill=(127,225,232,75 if i%10==0 else 26),width=1)
  if i%10==0:
   for y in [0,out.height-18]:dr.text((u+1,y),str(i),font=font,fill=(255,225,150,220),stroke_width=1,stroke_fill='#091713')
 for j in range(y1,y2,5):
  v=(j-y1+.5)*z
  dr.line((0,v,out.width,v),fill=(127,225,232,75 if j%10==0 else 26),width=1)
  if j%10==0:dr.text((1,v+1),str(j),font=font,fill=(255,225,150,220),stroke_width=1,stroke_fill='#091713')
 dr.text((out.width-110,22),'#'+str(idx),font=font,fill=(255,208,180,230),stroke_width=1,stroke_fill='#091713')
 out.paste(layer,(0,0),layer)
 return out
def panel(l,name,cols=2,z=4):
 c=cap(B)
 for k,line in enumerate(l):
  pic=inspect(c,*line,z=z)
  if k==0:w,h=pic.size;board=Image.new('RGB',(cols*w,h*math.ceil(len(l)/cols)))
  board.paste(pic,((k%cols)*w,(k//cols)*h))
 board.save('research/frames/'+name+'.jpg',quality=97)
 c.release()
if __name__=='__main__':
 panel([(914,360,550,165,405),(4864,450,640,80,320),(5143,455,645,45,285),(5280,275,465,0,240)],'scale1',2,3)
 panel([(5067,375,565,140,380),(5175,435,625,45,285),(5360,430,620,120,360),(5345,385,575,100,340)],'scale2',2,3)
