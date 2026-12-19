from vision import *
import score,subprocess as sp
import soundfile as sf
from scipy import signal
def ff(*args):return sp.check_output(['ffmpeg','-loglevel','error','-xerror',*map(str,args)])
def movie_check():
 p=FINAL/'魔瓶追查.mp4'; out={}
 meta=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_format','-show_chapters','-of','json',str(p)]))
 out['video']=dict((k,meta['streams'][0][k]) for k in ['width','height','duration','nb_frames','r_frame_rate','codec_name'])
 out['audio']=dict((k,meta['streams'][1][k]) for k in ['duration','codec_name','sample_rate','channels'])
 out['chapters']=len(meta['chapters'])
 assert abs(float(out['video']['duration'])-float(out['audio']['duration']))<=1/30
 for i,(f,nm) in enumerate(score.chapters):
  ch=meta['chapters'][i]
  assert ch['tags']['title']==nm and abs(float(ch['start_time'])-f/30)<.0001
 frames=np.frombuffer(ff('-threads',4,'-i',p,'-an','-vf','crop=1432:802:0:118,scale=64:36:flags=area,format=gray','-fps_mode','passthrough','-c:v','rawvideo','-pix_fmt','gray','-f','rawvideo','-'),np.uint8).reshape(-1,36,64)
 assert len(frames)==score.N
 def unit(x):
  x=x[:,2:34,2:62].reshape(len(x),-1).astype('f')
  x-=x.mean(axis=1,keepdims=True)
  return x/(np.linalg.norm(x,axis=1,keepdims=True)+1.e-9)
 a=unit(frames[:score.LIVE]);b=unit(np.load('research/checks/'+RAW.stem+'-64.npy')[:score.LIVE])
 m=(a*b).sum(axis=1)
 out['live_correlations']=dict(zip(['min','median','max'],np.quantile(m,[0,.5,1]).tolist()))
 out['weakest_frame']=int(np.argmin(m))
 assert min(m)>.97 and np.median(m)>.999
 assert out['chapters']==len(score.chapters)
 assert out['audio']['channels']==2
 assert out['video']['width']==1920 and out['video']['height']==1080
 y=np.frombuffer(ff('-i',p,'-vn','-ac',1,'-ar',16000,'-f','f32le','-'),'<f4')
 ref=np.frombuffer(ff('-i',ROOT/'program.wav','-vn','-ac',1,'-ar',16000,'-f','f32le','-'),'<f4')
 def ac(x,y):
  co=signal.correlate(x,y,'full',method='fft')
  i=np.argmax(co);return int(i-len(y)+1),round(float(co[i]/(np.linalg.norm(x)*np.linalg.norm(y))),5)
 out['wave']=dict()
 for key in score.timeline:
  z=score.timeline[key]; i=round(z.start*16000/30);j=round(min(z.end,z.start+270)*16000/30);out['wave'][key]=ac(y[i:j],ref[i:j])
 # Compare all of the audio in consecutive, non-overlapping one-second windows including the tail.
 n=min(len(y),len(ref)); audio_cor=[]
 assert abs(len(y)-len(ref))<1000
 for i in range(0,n,16000):
  u=y[i:i+min(n-i,16000)].astype('float64')
  v=ref[i:i+min(n-i,16000)].astype('float64')
  if np.linalg.norm(v)<.003:continue
  audio_cor.append((float((u*v).sum()/(np.linalg.norm(u)*np.linalg.norm(v)+1e-16)),i//16000))
 out['audio_full']=dict(duration=n/16000,tested_intervals=len(audio_cor),minimum_correlation=min(audio_cor)[0],weakest_second=min(audio_cor)[1],median_correlation=float(np.median([q for q,_ in audio_cor])),largest_offset_in_segment_samples=int(max(abs(z[0]) for z in out['wave'].values())))
 out['nonchronological_subtitles']=[(a,b,c) for (a,b,c),(t,_,_) in zip(score.caps,score.caps[1:]) if b>t]
 gaps=[(a,b,c) for a,b,c in score.caps if a>=b]
 assert not gaps
 out['subtitle_count']=len(score.caps)
 print(json.dumps(out,ensure_ascii=False,indent=1))
 (ROOT/'verification.json').write_text(json.dumps(out,ensure_ascii=False,indent=1))
if __name__=='__main__':movie_check()
