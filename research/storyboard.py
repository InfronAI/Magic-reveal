from email.parser import BytesParser
from email.policy import default
from PIL import Image,ImageDraw
import io,pathlib,re,json,sys,math
root=pathlib.Path('research/boards')
def board(key):
 f=next(root.glob(key+'*.mhtml'));x=BytesParser(policy=default).parsebytes(f.read_bytes())
 shots=[]
 for p in x.iter_parts():
  if p.get_content_type()=='text/html':
   durs=[sum(float(c)*60**i for i,c in enumerate(reversed(v.split(':')))) for v in re.findall(r'duration: ([\d.:]+)',p.get_content())]
  elif p.get_content_type().startswith('image/'):
   b=Image.open(io.BytesIO(p.get_payload(decode=True))).convert('RGB')
   if not len(shots):nc=3 if b.width in (960,720) and b.height==540 else 5;w=b.width//nc;h=b.height//nc
   for i in range(b.height//h):
    for j in range(b.width//w):
     a=b.crop((w*j,h*i,w*(j+1),h*(i+1)));shots.append(a)
  else:print('other')
 count=min(len(shots),round(sum(durs)*nc**2/durs[0]))
 return durs[0]/nc**2,shots[:count],f.stem
def grid(keys,n=12,ncols=6,s=134,tag='intro'):
 out=Image.new('RGB',(ncols*s,round(n/ncols)*(round(.622*s)+18)*len(keys)),(17,17,17));p=ImageDraw.Draw(out)
 for ix,key in enumerate(keys):
  sec,shots,name=board(key);print(name,len(shots),round(sec,2))
  for j in range(n):
   k=min(len(shots)-1,round((len(shots)-1)*(.028+j*(.962/(n-1)))))
   a=shots[k];a.thumbnail((s,round(s*.622)))
   px=(j%ncols)*s;py=(j//ncols+ix*n//ncols)*(round(.622*s)+18)
   out.paste(a,(px,py));p.text((px+1,py+round(.622*s)),f'{name[:6]} {k*sec:.1f}s',fill=(237,215,165))
 out.save(root/(tag+'.jpg'),quality=94)
if __name__=='__main__':grid(sys.argv[2:],tag=sys.argv[1])
