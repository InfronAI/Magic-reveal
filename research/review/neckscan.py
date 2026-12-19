"""Visual index of the final pour and the handling before the reveal. Raw colour motion, local source, image coordinates. Bounds are manual locations aided by colour masks. No hidden line inferred."""
from vision import *
# Select the bright region *roughly*, for assembling stills only. The metric is not calculated from the mask.
anchors=np.array([(171.0,584,185,175),(171.4,578,191,166),(171.73,538,200,132),(172.0,502,194,85),(172.43,473,174,80),(173,433,177,79),(173.85,392,168,80),(175.9,394,163,80),(176.6,414,164,81),(177.3,474,169,82),(177.9,480,175,80),(178.5,483,185,79),(179,475,201,88),(179.53,493,197,87),(179.93,518,206,93),(180.6,516,228,126),(181.2,559,258,162),(182.3,556,248,166),(183,610,281,177),(184.2,592,260,178),(185,546,279,176),(186,575,277,174),(187.3,607,276,159),(188,632,290,173),(189,629,298,161),(190,584,288,167),(191,581,277,165),(192,566,274,172),(192.37,539,278,169),(193.02,658,213,164),(193.6,605,228,166),(194.12,605,227,165),(194.9,646,283,163),(195.8,621,280,171),(196.7,603,299,162),(197.17,558,311,156),(198,552,320,162),(198.6,542,341,164),(199.2,506,326,155),(200.2,532,326,154),(201.28,531,305,160),(202.42,553,303,162),(203.55,533,295,161),(204.4,613,224,155)])
def position(t):
 return np.array([np.interp(t,anchors[:,0],v) for v in anchors.T[1:]])
def sample(t):
 x,y,h=position(t)
 r=raw('a',t);f=cv2.resize(r,(960,538),interpolation=cv2.INTER_AREA)
 h1=cv2.cvtColor(f,cv2.COLOR_BGR2HSV)
 mask=(h1[:,:,2]>178)&(h1[:,:,1]<55)
 array=cv2.connectedComponentsWithStats(np.uint8(mask))[2]
 b=[]
 for xx,yy,w,hh,a in array[1:]:
  if a<h*h*.07 or a>h*h*.58:continue
  cx=xx+w/2;cy=yy+hh/2
  k=((cx-x)/h)**2+((cy-y)/h)**2+(.22-a/(h*h))**2
  b.append((k,cx,cy))
 if b:
  k,cx,cy=min(b)
  if k<.23:
   x=.85*cx+.15*x;y=.85*cy+.15*y
 return crop_img('a',t,(158,184),(x,y,h*1.56))
def boards():
 frames=[]
 for i in range(5130,6121):frames.append(sample(i/30))
 db=np.stack(frames)
 np.save(ROOT/'test'/'lastproof.npy',db)
 for j in range(math.ceil(len(db)/120)):
  a=db[j*120:j*120+120]
  h=math.ceil(len(a)/12)
  canvas=np.zeros((h*108,12*82,3),np.uint8)
  for k,im in enumerate(a):
   x=k%12*82;y=k//12*108
   canvas[y:y+95,x:x+82]=cv2.resize(im,(82,95),interpolation=cv2.INTER_AREA)
   cv2.putText(canvas,str(5130+j*120+k),(x+4,y+106),0,.34,(159,194,205),1,cv2.LINE_AA)
  cv2.imwrite(str(ROOT/'test'/(f'lastreview{j}.jpg')),canvas,[1,94])
  print(j,len(a),flush=True)
if __name__=='__main__':boards()

