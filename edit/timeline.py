from pathlib import Path
from collections import defaultdict
import bisect,math,re,json,os
from dataclasses import dataclass
import soundfile as sf
from voice import chapters,lines
FPS=30
WW=1920
HH=1080
RATE=48000
T=Path('work/tts')
V=Path('source/BV18pW968ED5-HD.mp4')
ORIGINAL_END=6866
short_names=['开场的花瓶','红白切换','橙汁的去向','现场点单','珍珠奶茶','透明空瓶','动手复现']
@dataclass
class Segment:
 key:str
 mode:str
 start:int
 end:int
 src:int=0
 @property
 def duration(self):return (self.end-self.start)/FPS
 @property
 def live(self):return self.mode=='live'

def split_live(t):
 return 0 if t<39 else 1 if t<77.24 else 2 if t<87.6 else 3 if t<154.97 else 4 if t<177.76 else 5
def chapter(seg,t):
 return split_live(t) if seg.live else dict(open=0,switch=1,orange=2,orders=3,pearls=4,reveal=5,lesson=6)[seg.mode]
def capclean(t):
 return re.sub(r'[。；，、]$','',t)
def letters(t):return re.sub(r'[^0-9A-Za-z\u4e00-\u9fff]','',t)
def clipcaps(seg):
 s=lines[seg.key]
 # Break long subtitles only at phrase boundaries.
 cuts=[]
 for chunk in s.split('|'):
  if len(capclean(chunk))<24:cuts.append(chunk);continue
  pts=[i+1 for i,c in enumerate(chunk) if c in '，、。？！' and i>=5 and i<len(chunk)-5]
  if not pts:cuts.append(chunk);continue
  idx=min(pts,key=lambda i:abs(i-len(chunk)*.5))
  cuts+= [chunk[:idx],chunk[idx:]]
 tokens=json.loads((T/(seg.key+'.json')).read_text())
 joined=''.join(letters(x[2]) for x in tokens)
 if joined!=letters(s):print('word boundaries',seg.key,joined,letters(s))
 pos=[]
 for t,d,w in tokens:
  ww=letters(w)
  for j in range(len(ww)):pos.append(t+d*j/len(ww))
 idx=0;starts=[]
 for chunk in cuts:
  starts.append(seg.start+max(0,round((pos[min(idx,len(pos)-1)]-.035)*FPS)) if idx else seg.start)
  idx+=len(letters(chunk))
 stops=starts[1:]+[seg.end]
 return [(a,b,capclean(w)) for a,b,w in zip(starts,stops,cuts)]
def mmss(t,frac=False):
 x=round(t*1000);return f'{x//60000:02}:{(x//1000)%60:02}'+(f'.{x%1000//10:02}' if frac else '')
def srt_time(f):
 ms=round(1000*f/FPS);return f'{ms//3600000:02}:{(ms//60000)%60:02}:{(ms//1000)%60:02},{ms%1000:03}'
class Timeline:
 def __init__(self,short=False):
  self.short=short
  self.id='live' if short else 'full'
  self.segments=[];self.n=0;self.anchors=[]
  self.caps=[]
  live=[]
  for line in Path('edit/live.tsv').read_text().splitlines():
   if not line.strip():continue
   a,b,w=line.split(' ',2)
   live.append((round(float(a)*FPS),round(float(b)*FPS),w))
  def add(k,mode,n,src=0):
   seg=Segment(k,mode,self.n,self.n+n,src)
   self.segments.append(seg);self.n+=n
   if mode=='live':
    self.caps.extend((seg.start+max(a,src)-src,seg.start+min(b,src+n)-src,w) for a,b,w in live if b>src and a<src+n)
   else:self.caps+=clipcaps(seg)
  def block(k):
   for name,_ in chapters[k]:
    dur=sf.info(T/(name+'.mp3')).duration
    if name in ['tips','return','prompt','pearldrop','limit','look']:dur+=.44
    if name in ['streams','separate','verify','base','sleeve','scale','rim','prime','height','dose','cover','takeoff']:dur+=.28
    if name=='test':dur+=.70*4
    if name=='outro':dur+=2.49
    add(name,k,math.ceil(dur*FPS))
  def source(a,b):
   i=round(a*FPS);j=round(b*FPS);add(f'live{i}','live',j-i,i)
  def anchor(title):self.anchors.append((self.n,title))
  if self.short:
   self.anchors=[(round(t*FPS),w) for t,w in [(0,'白瓶与橙汁'),(39,'观察五次倒水'),(77.25,'芒果汁'),(87.6,'朋友点单'),(127,'换壶插曲'),(155,'珍珠奶茶'),(177.8,'拆开外层')]]
   source(0,ORIGINAL_END/FPS)
  else:
   anchor('一个瓶口，八种饮料');block('open')
   anchor('开场的花瓶');source(0,77.23)
   anchor('慢放对照 · 双管切换');block('switch')
   anchor('开场的橙汁去哪了');source(77.23,87.6);block('orange')
   anchor('谁在决定倒哪一杯');source(87.6,126.75);block('orders')
   anchor('换壶插曲');source(126.75,177.77)
   anchor('慢放对照 · 珍珠的时差');block('pearls')
   anchor('外层和透明瓶分离');source(177.77,224.4)
   anchor('拆解回放 · 两只手的去向');block('reveal')
   anchor('动手复现 · 两袋两管');block('lesson')
   self.anchors.extend((s.start,title) for s in self.segments for k,title in [('height','动手复现 · 台面试倒'),('base','动手复现 · 装上外套'),('test','动手复现 · 干纸巾测试'),('takeoff','动手复现 · 拆卸与排错')] if s.key==k)
   self.anchors.sort()
  self.starts=[s.start for s in self.segments]
  self.cstarts=[x[0] for x in self.caps]
  self.byname={s.key:s for s in self.segments}
  assert all(a<b and (i==0 or a>=self.caps[i-1][1]) for i,(a,b,w) in enumerate(self.caps))
 def segment(self,f):return self.segments[bisect.bisect_right(self.starts,f)-1]
 def caption(self,f):
  i=bisect.bisect_right(self.cstarts,f)-1
  if i<0:return '',0,0
  a,b,w=self.caps[i]
  if f>=b:return '',0,0
  return w,f-a,b-f
 def export(self):
  path=Path('work')/self.id
  path.with_suffix('.srt').write_text(''.join(f'{i+1}\n{srt_time(a)} --> {srt_time(b)}\n{w}\n\n' for i,(a,b,w) in enumerate(self.caps)))
  path.with_suffix('.ffmeta').write_text(';FFMETADATA1\ntitle=魔壶拆解 · '+('原速图解版' if self.short else '慢放与动手复现')+'\n'+''.join(f'[CHAPTER]\nTIMEBASE=1/30\nSTART={f}\nEND={end}\ntitle={w}\n' for (f,w),(end,_) in zip(self.anchors,self.anchors[1:]+[(self.n,'')])))
  path.with_suffix('.txt').write_text('\n'.join([f'{self.n/FPS:.2f}, total {self.n} frames']+[f'{mmss(s.start/FPS,True)} {s.key:>13} {s.start:>5} +{s.duration:4.2f}  {lines.get(s.key,"")}' for s in self.segments]))
if __name__=='__main__':
 for sm in (False,True):
  time=Timeline(sm);time.export()
  print(time.id,time.n,time.n/30,len(time.caps),[(mmss(f/30),w) for f,w in time.anchors])
  print('shortlines',[(mmss(a/30),round((b-a)/30,2),w) for a,b,w in time.caps if (len(w)>23 or b-a<15)])
