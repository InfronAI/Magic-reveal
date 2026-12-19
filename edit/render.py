"""Render frame-accurate chapters. The live chapters are reused in both cuts."""
from layout import *
import subprocess as sp, time, tempfile, json, argparse, shutil, gc
from itertools import groupby
from collections import OrderedDict
cache=Path('work/render');cache.mkdir(exist_ok=True)
outdir=Path('deliverables');outdir.mkdir(exist_ok=True)
out_names={'live':'魔壶拆解_原速图解版','full':'魔壶拆解_慢放与动手复现'}
long,quick=Timeline(),Timeline(True)
def runs():
 d=OrderedDict()
 for key,segs in groupby(long.segments,key=lambda s:s.key if s.live else 'checks' if s.start>=long.byname['takeoff'].start else s.mode):
  seq=list(segs);s=seq[0]
  if s.live:d[key]=(quick,s.src,s.src+s.end-s.start)
  else:d[key]=(long,s.start,seq[-1].end)
 d['tail']=(quick,d['live5333'][-1],quick.n)
 return d
pieces=runs()
def selection(mode):
 return [k for k,(tl,a,b) in pieces.items() if (mode=='live' and tl.short) or (mode=='full' and k!='tail') or (mode=='inserts' and tl==long)]
def place(tl,f):
 s,t,src,n=plate(tl,f)
 if not s.live:from scenes import insert,marker
 shell(tl,f,s,t,src,'' if s.live else marker(s.key,t),n)
 with group(0,TOP,clip=(0,0,1280,H)):
  if s.live:
   shot(src);live_marks(src)
  else:
   insert(s.key,t,s.duration)
def info(file):
 try:
  fields=sp.check_output(['ffprobe','-loglevel','error','-select_streams','v:0','-show_entries','stream=nb_frames,width,height,r_frame_rate','-of','json',str(file)],stderr=sp.DEVNULL)
  return json.loads(fields)['streams'][0]
 except (sp.CalledProcessError,KeyError,ValueError,IndexError):return {}
def valid(path,num):
 if not path.exists():return False
 r=info(path)
 return r.get('width')==1920 and r.get('height')==1080 and r.get('r_frame_rate')=='30/1' and int(r.get('nb_frames',-1))==num
def render(key,force=False,limit=None):
 tl,a,b=pieces[key]
 path=cache/(key+'.mp4')
 if not force and valid(path,b-a):
  print('Existing',key,b-a,flush=True);return
 if limit:b=min(a+limit,b);path=cache/('test_'+key+'.mp4')
 tmp=cache/('.temp_'+path.name)
 start=time.perf_counter()
 speed=os.getenv('PRESET','fast')
 threads=os.getenv('THREADS','5')
 proc=sp.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30','-i','pipe:0','-an','-filter_threads','1','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','17.5','-preset',speed,'-threads',threads,'-g','60','-bf','3','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-video_track_timescale','90000','-movflags','+faststart',str(tmp)],stdin=sp.PIPE,bufsize=2**20)
 arena=np.zeros((1080,1920,4),np.uint8)
 surf=sk.Surface(arena,colorType=sk.ColorType.kBGRA_8888_ColorType)
 g.c=surf.getCanvas();buf=memoryview(arena).cast('B')
 try:
  for f in range(a,b):
   place(tl,f)
   proc.stdin.write(buf)
   if (f-a+1)%180==0 or f==b-1:
    sec=time.perf_counter()-start
    print(f'{key:<12} {f-a+1:>4}/{b-a}   {sec:5.1f}s   {(f-a+1)/sec:4.1f} fps',flush=True)
 finally:
  proc.stdin.close()
  r=proc.wait()
 assert r==0 and valid(tmp,b-a),(key,info(tmp))
 tmp.replace(path);gc.collect()
def combine(mode):
 assert mode in ('live','full')
 tl=quick if mode=='live' else long
 tl.export()
 inputs=[];total=0
 for key in selection(mode):
  file=cache/(key+'.mp4');_,a,b=pieces[key]
  if not valid(file,b-a):raise ValueError(f'Incomplete or missing clip {file}')
  inputs+=["file '"+file.name+"'",f"duration {(b-a)/30:.9f}"]
  total+=b-a
 assert total==tl.n
 filelist=cache/(mode+'.ffconcat')
 filelist.write_text('ffconcat version 1.0\n'+'\n'.join(inputs)+'\n')
 wav=Path('work/audio')/(mode+'.wav');assert sf.info(wav).frames==tl.n*1600
 final=outdir/(out_names[mode]+'.mp4')
 tmp=cache/('output_'+mode+'.mp4')
 sp.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',str(filelist),'-i',str(wav),'-f','ffmetadata','-i','work/'+mode+'.ffmeta','-map','0:v:0','-map','1:a:0','-map_metadata','2','-map_chapters','2','-c:v','copy','-c:a','aac','-b:a','192k','-metadata:s:a:0','language=zho','-metadata:s:v:0','language=zho','-movflags','+faststart','-video_track_timescale','90000',str(tmp)],check=True)
 assert valid(tmp,tl.n),info(tmp)
 tmp.replace(final)
 print(f'{final} ({final.stat().st_size/1e6:.2f} MB)',flush=True)
def sample(keys):
 out=Path('work/design');out.mkdir(exist_ok=True)
 for expr in keys:
  key,_,atsec=expr.partition(':')
  s=long.byname[key]
  ts=[s.duration*.55] if not atsec else [float(tt) for tt in atsec.split(',')]
  for t in ts:
   f=s.start+min(s.end-s.start-1,round(max(t,0)*30))
   surf=begin();place(long,f)
   path=out/(key+('%.2f'%t if atsec else '')+'.jpg')
   save(surf,path);print(path,flush=True)
if __name__=='__main__':
 p=argparse.ArgumentParser()
 p.add_argument('tasks',nargs='*')
 p.add_argument('--force',action='store_true')
 p.add_argument('--sample',action='store_true')
 p.add_argument('--limit',type=int)
 args=p.parse_args()
 if args.sample:
  sample(args.tasks or [s.key for s in long.segments if not s.live])
 else:
  if os.getenv('DRAFT'):raise ValueError('DRAFT only for sample renders')
  for task in args.tasks:
   if task.startswith('mux-'):combine(task[4:]);continue
   keys=selection(task) if task in ('live','inserts','full') else [task]
   for key in keys:render(key,args.force,args.limit)
