"""Check continuous 30 fps timestamps, every decode, track sync and chapter boundaries."""
from timeline import *
import subprocess as sp,sys,json
from fractions import Fraction
def verify(mode):
 tl=Timeline(mode=='live')
 f=next(Path('deliverables').glob('*'+('原速' if tl.short else '慢放')+'*.mp4'))
 print(f,'checking...',flush=True)
 meta=json.loads(sp.check_output(['ffprobe','-loglevel','error','-show_chapters','-show_streams','-show_format','-of','json',str(f)]))
 v,a=meta['streams'][:2]
 assert (v['codec_name'],v['width'],v['height'],v['pix_fmt'],v['color_space'])==('h264',1920,1080,'yuv420p','bt709')
 assert a['codec_name']=='aac' and int(a['sample_rate'])==RATE and a['channels']==2
 assert int(v['nb_frames'])==tl.n
 assert Fraction(v['avg_frame_rate'])==FPS
 assert all(float(s['start_time'])==0 and abs(float(s['duration'])-tl.n/FPS)<.0001 for s in [v,a])
 assert len(meta['chapters'])==len(tl.anchors)
 for c,(start,name) in zip(meta['chapters'],tl.anchors):
  assert abs(float(c['start_time'])*FPS-start)<.001 and c['tags']['title']==name
 pts=sorted(map(int,sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','packet=pts','-of','csv=p=0',str(f)]).split()))
 tick=1/(Fraction(v['time_base'])*FPS)
 assert pts==[tick*i for i in range(tl.n)]
 print('Timing, audio length, colorspace, chapter marks OK:',tl.n,'frames,',len(tl.anchors),'chapters',flush=True)
 report=sp.run(['ffmpeg','-nostdin','-nostats','-hide_banner','-xerror','-threads','3','-i',str(f),'-map','0:v:0','-map','0:a:0','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],capture_output=True,text=True)
 txt=report.stderr
 Path('work/verify-'+mode+'.log').write_text(txt)
 if report.returncode:print(txt[-1000:]);report.check_returncode()
 numbers=re.findall('frame= *([0-9]+)',txt)
 assert not numbers or int(numbers[-1])==tl.n
 print('Full decode passed',mode,txt[txt.rfind('Summary:'):],flush=True)
if __name__=='__main__':
 for mode in sys.argv[1:] or ['live','full']:verify(mode)
