from vision import *
from volume import gg
from PIL import Image
# Hand, bottle and corresponding cup. Coordinates in the 960 x 538 viewing space.
samples=[
 ('牛奶',44.23,(603,307)),
 ('番茄汁',56.87,(463,198)),
 ('续牛奶',60.23,(375,305)),
 ('续番茄汁',64.4,(503,247)),
 ('续牛奶',67.70,(504,342)),
 ('芒果汁',82.2,(493,257)),
 ('可乐',95.27,(496,228)),
 ('乌龙茶',113.0,(550,271)),
 ('西瓜汁',123.24,(544,304)),
 ('苹果汁',150.84,(527,237)),
 ('珍珠奶茶',166.47,(520,228)),
 ('杯内有点',168.933333,(546,236)),
 ('末段',170.3,(551,209)),
 ('芒果汁',2440/30,(489,224))]
def sampleboard():
 for row in [0,1,2]:
  im=Image.new('RGB',(960,900))
  for j,(name,t,(x,y)) in enumerate(samples[6*row:6*row+6]):
   f=raw("a",t);f=cv2.resize(f,(960,538),interpolation=cv2.INTER_AREA)
   pic=gg(f,(0,0),x-160,y-100,x+160,y+100,2,20)
   pic=pic.resize((480,300))
   im.paste(pic,(j%2*480,j//2*300))
  im.save(ROOT/'test'/f'handmeasure{row}.jpg',quality=97)
if __name__=='__main__':
 sampleboard()

# Approximate centers of visible base and lip. Rotate only to see hand postures together.
axes=[(528,338,733,318),(350,197,563,211),(334,312,472,330),(465,227,598,257),
 (435,343,606,384),(434,242,598,261),(393,271,606,261),(510,296,654,278),
 (527,306,672,296),(490,238,633,245),(480,237,645,245),(495,193,651,232),(524,145,647,242)]
axes.append((431,252,597,254))
def flat(i,tag='a',dims=(532,311),box=(-.15,-.557,1.205)):
 n,t,_=samples[i]
 x1,y1,x2,y2=axes[i]
 dx=x2-x1;dy=y2-y1
 ratio=read(tag).w/960
 if tag=='studio':
  t=studio_time(t)
  # registered separately by feature check when used for comparisons
 im=raw(tag,t)
 x0,y0,w=box;sw=w/dims[0]
 ax=np.array([[dx*sw,-dy*sw,x1+dx*x0-dy*y0],[dy*sw,dx*sw,y1+dy*x0+dx*y0]])*ratio
 return cv2.warpAffine(im,ax,dims,flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP)
def grips():
 im=np.zeros((155*7,317*3,3),dtype=np.uint8)+25
 sequence=[(0,1,2),(3,4,None),(5,6,None),(7,8,None),(9,10,None),(11,12,None)]
 for row,ids in enumerate(sequence):
  for col,i in enumerate(ids):
   if i is None:continue
   im[row*155:row*155+150,col*317:col*317+312]=flat(i,dims=(312,150),box=(-.08,-.497,1.12))
   cv2.putText(im,timecode(samples[i][1]),(col*317+8,row*155+17),0,.4,(159,213,234),1,cv2.LINE_AA)
 cv2.imwrite(str(ROOT/'test/rawgrips.jpg'),im[:155*6],[1,97])
if __name__=='__main__':grips()

