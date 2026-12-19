from compare import *
from PIL import Image,ImageDraw,ImageFont
import json
def rectify(c,n,top,end,S=1,H=156,nx=160,ny=224):
 c.set(1,n);ok,f=c.read(); assert ok
 delta=np.subtract(end,top);length=np.linalg.norm(delta);s=H/length
 dy=delta/length;dx=np.array([dy[1],-dy[0]])
 R=np.vstack([dx,dy])*s;b=np.array([nx/2,32])-R@top;M=np.column_stack([R,b])*S
 view=cv2.warpAffine(f,M,(nx*S,ny*S),flags=cv2.INTER_CUBIC)
 return view,s,M
def display(l,nm,z=3,nc=3):
 c=cap(B)
 num=math.ceil(len(l)/nc);nx=160;ny=224
 canvas=Image.new('RGB',(nx*z*nc,ny*z*num))
 for j,(n,t,e) in enumerate(l):
  w,s,b=rectify(c,n,t,e,z)
  im=Image.fromarray(cv2.cvtColor(w,cv2.COLOR_BGR2RGB))
  layer=Image.new('RGBA',im.size)
  d=ImageDraw.Draw(layer); font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',13)
  for i in range(-70,80,5):
   x=(i+80)*z
   d.line((x,0,x,ny*z),fill=(180,220,228,50 if i%10 else 103),width=1)
   if i%10==0:d.text((x,0),str(i),font=font,fill='#ffe688',stroke_fill='#211c0a',stroke_width=1,anchor='mt')
  for i in [*range(0,156,10),156]:
   y=(i+32)*z
   d.line((0,y,nx*z,y),fill=(180,220,228,100 if i in [0,156] else 49),width=1)
   d.text((1,y),str(i),font=font,fill='#ffe688',stroke_fill='#211c0a',stroke_width=1,anchor='lm')
  d.text((8,ny*z-22),f'n {n}  [{t[0]},{t[1]}] to [{e[0]},{e[1]}]',font=font,fill='#ffd982',stroke_fill='#161514',stroke_width=1)
  im.paste(layer,(0,0),layer);canvas.paste(im,(j%nc*nx*z,j//nc*ny*z))
 canvas.save('research/frames/'+nm+'.jpg',quality=98);c.release()
samples=[(643,(564,249),(563,400)),(887,(514,279),(511,429)),(4864,(554,147),(549,283)),(5143,(593,106),(533,206)),(5175,(600,128),(533,230)),(5280,(433,75),(361,196))]
if __name__=='__main__':display(samples,'aligned',3)
