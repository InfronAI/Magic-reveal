from studio import *
from plates import encode,film,out
import base64,collections
pts=[float(x.split(',')[0]) for x in Path('research/checks/studio-pts.txt').read_text().splitlines()]
d=reuse()
def cover(mode,rect):
 c=(out/(mode+'.json'));j=json.loads(c.read_text());a=j['first'];data=j['data'];w,h=j['w'],j['h']
 xx,yy,ww=rect
 src=(xx*852/960,yy*480/538,ww*852/960)
 dims=(int(w*.82),int(h*.82))if mode=='strip' else (w,h)
 ns=[int(d[i,2])for i in range(a,a+len(data))]
 assert min(np.diff(ns))>=0
 img={};times={}
 for n in sorted(set(ns)):
  t=pts[n]
  img[str(n)]=encode(crop_img('studio',t,dims,src),93 if mode=='strip' else 97);times[str(n)]=t
 j['studio']=img;j['stime']=times
 for n,row in zip(ns,data): row[:]=row[:2]+[n]
 c=out/('dual'+mode+'.json');c.write_text(json.dumps(j,separators=(',',':')))
 print(mode,len(data),len(j['early']),len(img),c.stat().st_size,flush=True)
if __name__=='__main__':
 film('red',1878,1979,(600,308,177),(336,393),94)
 for mode,rect in [('red',(600,308,177)),('pearl',(659,298,142)),('strip',(548,273,474))]:
  cover(mode,rect)
 images=json.loads((out/'new.json').read_text())
 files['box']=next(Path('research/clips').glob("BV1RBYkeXEbp*mp4"))
 images['box1']=encode(crop_img('box',30.66,(446,337),(363,262,460)),94)
 images['box2']=encode(crop_img('box',54.92,(446,337),(363,262,460)),94)
 for r,n in enumerate([4225,4236,4239,4260]):
  images['pearlx'+str(r)]=encode(crop_img('studio',pts[n],(351,467),(582.5,266,84)),97)
 for r,n in enumerate([1590,1629,1635,1648]):
  images['refill'+str(r)]=encode(crop_img('studio',pts[n],(362,393),[(498,262,108),(530,265,108),(539,259,108),(547,246,108)][r]),95)
 for r,n in enumerate([5139,5143,5171,5188,5196]):
  images['link'+str(r)]=encode(crop_img('studio',pts[n],(434,452),(514,220,172)),95)
 images['preclip']=encode(crop_img('studio',205.3,(530,315)),92)
 (out/'enhanced.json').write_text(json.dumps(images))
 
