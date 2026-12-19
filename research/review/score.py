from vision import Path,ROOT,FINAL,files,timecode
from vo import lines
from intercut import interviews,placement
files["pressAudio"]=Path("research/clips/BV1dqkZBhEz3_1.mp4")
files["press"]=Path("research/clips/LuoV.mp4")
import re,sys,json,math,subprocess,os
import numpy as np,soundfile as sf
from pathlib import Path
from dataclasses import dataclass
from bisect import bisect_right
from collections import OrderedDict
from timeline import letters,capclean,srt_time
from functools import lru_cache
FPS=30; RATE=48000; F=RATE//FPS
LIVE=6732
tts=ROOT/'tts'
@dataclass
class Seq:
 k:str
 start:int
 end:int
 @property
 def d(self):return (self.end-self.start)/FPS
 def tick(self,n):return (n-self.start)/FPS
@lru_cache(None)
def wav(k):
 d,r=sf.read(tts/(k+'.mp3'),dtype='float32')
 assert r==24000 and d.ndim==1
 return d
# Key, source, start, audio length and transcript fragments. All times in the named copy.
insert={
 'call':('real1','live',8.84,4.62,[(0,'其实叫魔瓶啦，不叫魔壶啦'),(2.66,'就是白色的瓶子嘛')]),
 'orderA':('realA','a',87.82,4.55,[(0,'好，还想喝什么？'),(1.28,'可乐！　乌龙茶！　可乐！'),(3.02,'可乐是不是？　／　还真是芒果')]),
 'orderB':('real3','a',106.25,5.78,[(0,'还要喝什么？还要喝什么？'),(2.05,'可乐！　西瓜汁！'),(3.4,'乌龙茶！　奶茶！'),(4.72,'乌龙茶')])}
placement['twocalls']=['realA','real3']
originals={r[0]:r[1:] for r in insert.values()}
originals.update(interviews)
def wordcuts(k,s,e):
 offsets=json.loads((tts/(k+'.json')).read_text())
 tokens=''.join(letters(j[2]) for j in offsets)
 if tokens!=letters(lines[k]):print('check',k,tokens,letters(lines[k]))
 pp=[t+d*i/len(letters(w)) for t,d,w in offsets for i in range(len(letters(w)))]
 segs=lines[k].split('|');n=0; starts=[s]
 for x in segs[:-1]:
  n+=len(letters(x));starts.append(s+round((pp[min(n,len(pp)-1)]-.045)*30))
 return [(a,b,re.sub('[，。；、]$','',ss)) for a,b,ss in zip(starts,starts[1:]+[e-3],segs)]
caps=[]
for row in Path('edit/live.tsv').read_text().splitlines():
 if row:
  a,b,t=row.split(' ',2);a=float(a);b=float(b)
  if a==106.40:b=108.3
  if a==108.64:a=108.3
  if a==89.14:t='可乐！　乌龙茶！　可乐！'
  if a==60.42:t='〔给桌上的杯子续杯〕'
  if t=='〔撕开外层〕':t='〔白色外层打开〕'
  if t=='〔撕开声〕':t='〔撕开声〕'
  caps.append((round(a*30),round(b*30),t))
timeline=OrderedDict()
def add(k,n):
 i=list(timeline.values())[-1].end if timeline else 0
 timeline[k]=Seq(k,i,i+n)
 return timeline[k]
add('original',LIVE)
for k in lines:
 d=len(wav(k))/24000
 endpad=.18 if k in ['ask','rounds','answer','control','orang','limit','pearl','hand','truth','end'] else .06
 z=add(k,math.ceil((d+endpad)*FPS))
 caps.extend(wordcuts(k,z.start,z.end))
 for key in placement.get(k,([insert[k][0]] if k in insert else [])):
  src,offset,d,sub=originals[key]
  r=add(key,round(d*FPS));t0=r.start
  for j,(t,txt) in enumerate(sub):
   stop=r.end-1 if j==len(sub)-1 else t0+round(sub[j+1][0]*30)
   caps.append((t0+round(t*30),stop,txt))
add('credits',156)
N=timeline['credits'].end
cap_starts=[x[0] for x in caps]
starts=[s.start for s in timeline.values()];seqs=list(timeline.values())
def now(f):return seqs[bisect_right(starts,f)-1]
def caption(f):
 j=bisect_right(cap_starts,f)-1
 if j>=0 and f<caps[j][1]:return caps[j][2]
 return ''
def sec(k):return timeline[k].start/30
chapters=[(0,'饭局现场 · 刘谦的白瓶'),(42*30,'牛奶和番茄汁'),(88*30,'现场的点单声'),(155*30,'珍珠什么时候出现'),(199*30,'撕开外套'),*[(timeline[k].start,t) for k,t in [('ask','空瓶交给了谁'),('workshop','鲁豫在工作室拿到透明瓶'),('dinner','巡演前能否拿起白瓶检查'),('rests','三次离手，四轮出水'),('twocalls','把两次点单接起来听'),('flow','颜色在哪里变了'),('knuckle','翘起的小指在选红色吗'),('antique','两本魔术书与吸管实验'),('lab','双瓶实测 · 两种色水倒出三色'),('maker','透明样机 · 五种效果与两处失手'),('tilt','同一作者的两种收尾，盯住瓶口'),('gao','深色小点先出现，还是瓶底先抬高'),('gap','追踪白条与细线'),('reflection','刘谦亲自讲结尾想让人怎么想'),('revealask','能否直接用透明瓶演一次')]]]
def metadata():
 p=ROOT/'chapters.txt'
 md=';FFMETADATA1\ntitle=魔瓶追查｜刘谦饭局表演与实物复演对照\ncomment=保留饭局原声。后半段含真实采访片段、第三方复演引述与普通话合成旁白。公开资料未证实原道具内部。\n'
 for (f,t),(f2,_) in zip(chapters,chapters[1:]+[(N,'')]):
  md+=f'[CHAPTER]\nTIMEBASE=1/30\nSTART={f}\nEND={f2}\ntitle={t}\n'
 p.write_text(md)
 (ROOT/'index.json').write_text(json.dumps(dict(total=N,segments={k:[s.start,s.end] for k,s in timeline.items()},chapters=chapters,captions=caps),ensure_ascii=False,indent=1))
 (ROOT/'captions.srt').write_text('\n\n'.join(f'{j+1}\n{srt_time(a)} --> {srt_time(b)}\n{t}' for j,(a,b,t) in enumerate(caps))+'\n')
def make():
 import mix as mx
 import scipy.signal as sig
 metadata()
 src,r=sf.read('work/audio/live.wav',frames=LIVE*F,dtype='float32')
 assert r==48000 and len(src)==LIVE*F
 mx.fade(src,.033,.31)
 print('现场',mx.meter.integrated_loudness(src),mx.dbfs(src))
 post=np.zeros(((N-LIVE)*F,2),np.float32)
 transitions=['ask','call','rests','flow','antique','maker','gao','gap','resolve']
 for j,k in enumerate(transitions):
  s=timeline[k].start;e=timeline[transitions[j+1]].start if j+1<len(transitions) else N
  bed=mx.music((e-s)/30,['switch','open','lesson','orange','reveal','orders','switch','pearls','lesson'][j])
  bed*=mx.db(-37.8-mx.meter.integrated_loudness(bed))
  if k in ['call','rests','flow','gap','resolve']:
   for k1 in originals:
    r=timeline[k1];lo=(r.start-s)*F;hi=(r.end-s)*F
    if lo<0 or lo>=len(bed):continue
    bed[lo:hi]*=.17
    m=round(.43*48000);aa=max(0,lo-m);bed[aa:lo]*=np.linspace(1,.17,lo-aa)[:,None]
    bb=min(hi+m,len(bed));bed[hi:bb]*=np.linspace(.17,1,bb-hi)[:,None]
  if k=='resolve':
   lo=(timeline['credits'].start-s)*F
   bed[lo:lo+RATE]*=np.linspace(1,2.4,RATE)[:,None];bed[lo+RATE:]*=2.4
  mx.add(post,(s-LIVE)/30,bed)
 for k,s in timeline.items():
  if k in ('original','credits'):continue
  count=(s.end-s.start)*F
  t=(s.start-LIVE)/30
  if k in originals:
   tag,a,d,_=originals[k]
   if tag=='a':v=src[round(a*RATE):round(a*RATE)+count].copy()
   else:
    raw=subprocess.check_output(['ffmpeg','-hide_banner','-v','error','-ss',str(a),'-i',str(files[tag]),'-t',str(s.d+.036),'-f','f32le','-ac','2','-ar',str(RATE),'-'])
    v=np.frombuffer(raw,'<f4').reshape(-1,2)[:count].copy()
   v=mx.filter_audio(v,70,'highpass')
   if k in interviews:v=mx.gaincurve(v,-20.9)
   mx.fade(v,.045,.057)
  else:
   m=sig.resample_poly(wav(k),2,1)
   v=mx.filter_audio(np.stack([m,m],axis=1),66,'highpass')
   mx.fade(v,.009,.037)
  v*=mx.db(-19.95-mx.meter.integrated_loudness(v))
  v=mx.limit(v,-2.8)
  mx.add(post,t,v)
  if k in transitions:mx.fx(post,t+.035,'click',.44)
 print('讲解',mx.meter.integrated_loudness(post),mx.dbfs(post))
 with sf.SoundFile(ROOT/'program.wav',mode='w',samplerate=RATE,channels=2,subtype='PCM_24') as out:
  out.write(src);out.write(mx.limit(post,-1.9))
 print('total',N,N/30,timecode(N/30))
if __name__=='__main__':
 for s in timeline.values():print(s.k,timecode(s.start/30),round(s.d,2),flush=True)
 make()
