from design import *
from collections import OrderedDict
import subprocess as sp,os,sys,time,gc
cache=ROOT/'video';cache.mkdir(exist_ok=True)
segments=['original','ask','dinner','rests','flow','antique','maker','gao','gap','resolve']
jobs={k:(sc.timeline[k].start,sc.timeline[l].start if l else sc.N) for k,l in zip(segments,segments[1:]+[None])}
def drawf(f):
 if f<sc.LIVE:live(f)
 else:
  from essay import essay
  essay(f)
def verify(v,frames):
 if not v.is_file():return False
 a=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=width,height,nb_frames,r_frame_rate','-of','json','-select_streams','v:0',str(v)]))['streams'][0]
 return a['width']==1920 and a['height']==1080 and int(a['nb_frames'])==frames and a['r_frame_rate']=='30/1'
def render(key):
 a,b=jobs[key]
 out=cache/f'{key}.mp4';temp=cache/f'{key}.work.mp4'
 start=time.perf_counter()
 arena=np.empty((1080,1920,4),np.uint8);surf=sk.Surface(arena,colorType=sk.ColorType.kBGRA_8888_ColorType);g.c=surf.getCanvas();bin=memoryview(arena).cast('B')
 p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30','-i','pipe:0','-an','-filter_threads','1','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','17','-preset','fast','-threads','5','-g','60','-bf','3','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-video_track_timescale','90000','-movflags','+faststart',str(temp)],stdin=sp.PIPE,bufsize=2**20)
 try:
  for f in range(a,b):
   drawf(f)
   p.stdin.write(bin)
   if (f-a+1)%450==0 or f==b-1:
    passed=time.perf_counter()-start;print(key,f-a+1,b-a,round(passed,1),'s',round((f-a+1)/passed,2),'fps',flush=True)
 finally:
  p.stdin.close();code=p.wait()
 assert code==0 and verify(temp,b-a)
 temp.replace(out)
 stock.cache_clear();read.cache_clear();gc.collect()
def combine():
 sc.metadata()
 for k,(a,b) in jobs.items():assert verify(cache/f'{k}.mp4',b-a),k
 (cache/'concat.txt').write_text(''.join("file '"+s+".mp4'\n" for s in segments))
 tmp=cache/'mux.mp4'
 sp.run(['ffmpeg','-v','warning','-y','-f','concat','-safe','0','-i',str(cache/'concat.txt'),'-i',str(ROOT/'program.wav'),'-f','ffmetadata','-i',str(ROOT/'chapters.txt'),'-map','0:v:0','-map','1:a:0','-map_chapters','2','-map_metadata','2','-metadata:s:a:0','language=zho','-metadata:s:v:0','language=zho','-c:v','copy','-c:a','aac','-b:a','192k','-video_track_timescale','90000','-movflags','+faststart',str(tmp)],check=True)
 assert verify(tmp,sc.N)
 print(tmp.stat().st_size,sc.N,'frames');tmp.replace(FINAL/'魔瓶追查.mp4')
if __name__=='__main__':
 for s in sys.argv[1:]:
  if s=='combine':combine()
  elif s=='post':
   for k in segments[1:]:render(k)
  else:render(s)

