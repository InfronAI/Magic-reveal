import sys,os
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
def sheet(files,name='proof',crop=None,w=410,ncol=4,nrow=4):
 print(len(files),name)
 for i,f in enumerate(files):
  im=Image.open(f).convert('RGB')
  if crop:im=im.crop(crop)
  h=round(im.height*w/im.width)
  idx=i%(ncol*nrow)
  if idx==0:out=Image.new('RGB',(ncol*w,nrow*(h+25)),'#11282D');d=ImageDraw.Draw(out)
  ix=(idx%ncol)*w;iy=(idx//ncol)*(h+25)
  out.paste(im.resize((w,h),Image.Resampling.LANCZOS),(ix,iy))
  d.text((ix+12,iy+h+2),Path(f).stem,font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',18),fill='#FFE1AE')
  if idx==nrow*ncol-1 or i==len(files)-1:out.save('work/check/%s%02d.jpg'%(name,i//(nrow*ncol)),quality=94)
if __name__=='__main__':sheet(sorted(Path('work/stills').glob('src*.jpg'),key=lambda x:float(x.stem[3:])),'sheet',(1280,0,1920,1080),340,5,3)
