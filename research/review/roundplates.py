"""Create the contact and release atlas. Images carry the source frame number and independent geometry."""
from plates import *
from hands import samples,axes,flat
p=out/'enhanced.json'
images=json.loads(p.read_text())
def add(n,tag,t,xy=None,size=(630,382),q=94):
 images[n]=encode(crop_img(tag,t,size,xy),q)
def atlas():
 mid=[(631,326,335),(475,222,355),(414,331,335),(518,269,297),(529,360,333),(534,273,336),(505,264,384),(571,300,356),(599,315,356),(550,272,317),(567,266,361)]
 streams=[(736,353,120),(566,245,122),(478,360,148),(604,293,130),(614,397,129),(607,316,149),(608,324,151),(652,312,141),(671,347,138),(639,294,146),(650,296,141)]
 rows=[]
 for i,((name,t,c),h,zoom) in enumerate(zip(samples,mid,streams)):
  f=round(t*30);a,b,c,d=axes[i];tm=f/30
  add(f'round{i}','a',tm,h,(808,521),95)
  add(f'drop{i}','a',tm,zoom,(364,444),96)
  images[f'finger{i}']=encode(flat(i,dims=(654,289),box=(-.023,-.41,1.045)),96)
  rows.append([i+1,name,f,timecode(tm),a,b,c,d,round(math.degrees(math.atan2(d-b,c-a)),1)])
 import csv
 with open('research/checks/round-axes.csv','w') as f:
  w=csv.writer(f);w.writerow(['order','reported','frame','time','base_x','base_y','lip_x','lip_y','angle_2d_only']);w.writerows(rows)
 sheet('allfluid2',[('a',t,zoom)for (_,t,c),zoom in zip(samples,streams)],6,159,183)
for i,(t,xy) in enumerate([(73.,(598,321,660)),(101.98,(400,337,706)),(132.8,(463,234,715))]):add('rests'+str(i),'a',t,xy)
for i,t in enumerate([168.933333,170.4]):add('slope'+str(i),'studio',studio_time(t),(511,212,313),(624,475))
files['Spring']=next(Path('research/clips').glob('BV12Rf4BiECb*mp4'))
for name,tag,t in [('fry18','liu',378.25),('fry19','Spring',331.6),('baseFirst','maker',385.65),('baseNext','maker',396.35),('baseActor','act',183.8)]:
 add(name,tag,t,None,(742,418))
atlas()
p.write_text(json.dumps(images,separators=(',',':')))
print(len(images))

