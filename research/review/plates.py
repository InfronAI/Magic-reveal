"""Small offline extracts for the companion. Frames are drawn from named, unmodified sources. WebP for online-like sizing, gamma is applied client-side."""
from vision import *
import base64
from collections import OrderedDict
out=ROOT/'plates';out.mkdir(exist_ok=True)
files['press']=Path('research/clips/LuoV.mp4')
def encode(im,q=90):
 return base64.b64encode(cv2.imencode('.webp',im,[cv2.IMWRITE_WEBP_QUALITY,q])[1].tobytes()).decode()
def film(name,start,end,xy,size,q=88):
 arr={};frames={}
 # Store matching 25fps copy once per native frame.
 b=[(match[f,2],f)for f in range(start,end+1)]
 bv=OrderedDict()
 for j,f in sorted(b):
  j=int(j)
  if str(j) in bv:continue
  cx,cy,w=xy
  bv[str(j)]=encode(crop_img('b',j/25,(int(size[0]*.76),int(size[1]*.76)),(cx*852/960,cy*480/538,w*852/960)),q)
 seq=[[encode(crop_img('a',f/30,size,xy),q),int(j)] for j,f in b]
 dest=out/(name+'.json')
 dest.write_text(json.dumps(dict(first=start,w=size[0],h=size[1],data=seq,early=bv),separators=(',',':')))
 print(dest,dest.stat().st_size,len(seq),len(bv),flush=True)
def thumbs():
 tab={}
 def pic(n,tag,u,cen=None,size=(574,333),q=91):tab[n]=encode(crop_img(tag,u,size,cen),q)
 for j,(u,cen,wd) in enumerate([(44.1,(732,355,150),140),(56+26/30,(574,253,137),145),(60+7/30,(481,357,132),132),(64.4,(602,293,126),130),(67.7,(614,400,168),130)]):
  pic('sp'+str(j),'a',u,(cen[0],cen[1],wd),(348,374))
 pic('glass','glass',77.8,(239,430,419),(351,360))
 pic('splash','a',30.07,(563,308,391))
 pic('vase','a',194,(590,250,337),(355,405))
 pic('pr','press',11988.6-11944)
 pic('sig','press',12023.05-11944)
 pic('correct','press',12230.22-11944)
 pic('can','press',12111.25-11944)
 pic('pass','a',216.4,(571,303,663),(768,506))
 pic('take','a',221.95,(581,254,497),(664,421))
 pic('first','first',369.4,(438,240,590),(544,405))
 pic('snag','maker',624.36,(463,186,467),(544,405))
 pic('held','first',818.95,(384,255,534),(544,405))
 pic('green','maker',882,(434,229,473),(544,405))
 pic('green2','maker',994.2,(479,216,391),(544,405))
 pic('redcap','a',132.8,(467,259,656))
 pic('free','a',73.0,(609,271,582))
 pic('bea','a',169.867,(661,304,164),(438,393))
 pic('gear','a',205.1,(548,247,405),(925,604))
 pic('arm','arm',233.84)
 for j,(tag,t,cen) in enumerate([('gao',66.88,(231,365,412)),('gao',79.76,(289,325,348)),('mask',8.95,(426,239,614)),('ball',3.36,(438,229,650)),('camp',561,(415,239,714)),('camp',711,(426,204,706)),('a',200.366,(542,262,272)),('a',206+2/30,(562,259,323))]):
  pic('cmp'+str(j),tag,t,cen,(440,392))
 for j,(tag,t) in enumerate([('mos',189.2),('liu',318.2),('live',10.4),('int',95.32)]):pic('silver'+str(j),tag,t)
 for file in ['1635.png','fig205.jpg']:
  tab[file.split('.')[0]]=encode(cv2.imread('research/sources/'+file),97)
 dest=out/'pics.json';dest.write_text(json.dumps(tab))
 print('pics',len(tab),dest.stat().st_size)
if __name__=='__main__':
 thumbs()
 film('pearl',5053,5112,(659,298,142),(264,320),95)
 film('strip',5964,6255,(548,273,474),(611,676),88)

