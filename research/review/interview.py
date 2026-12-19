from pathlib import Path
import mlx_whisper as mx
import time,subprocess
import numpy as np
src=Path('research/clips/BV1dqkZBhEz3_1.mp4')
dst=Path("research/transcripts/luo");dst.mkdir(exist_ok=True)
def transcribe(a,b):
 path=dst/f"{a:05d}.txt"
 if path.exists():return
 buf=subprocess.check_output(['ffmpeg','-v','error','-ss',str(max(a-1,0)),'-i',str(src),'-t',str(b-a+2),'-ar','16000','-ac','1','-f','f32le','-'])
 data=np.frombuffer(buf,'<f4').copy()
 t=time.time()
 result=mx.transcribe(data,path_or_hf_repo='research/models/whisper',language='zh',verbose=None,condition_on_previous_text=False,temperature=0,initial_prompt='刘谦、罗永浩，魔术、春晚。')
 rows=[(seg['start']+max(a-1,0),seg['end']+max(a-1,0),seg['text'].strip()) for seg in result['segments']]
 path.write_text('\n'.join('%8.2f %8.2f %s'%row for row in rows))
 print('OK',a,len(rows),round(time.time()-t,2),[(round(x),s[:62])for x,y,s in rows if any(z in s for z in ['壶','壺','瓶','飲料','可樂','珍珠','花平','饮料','奶茶','魔平','魔评','磨糊','模糊','磨瓶','魔湖','魔評'])][:8],flush=True)
if __name__=='__main__':
 for i in [11940,12000,11880,11820,12060,12120,12180,12240,13620,13800,1800,1980,2400]:
  transcribe(i,i+60)
 for i in [*range(11700,12360,300),*range(13500,14100,300),*range(5100,6300,300),*range(0,16127,300)]:
  if i==12000:
   transcribe(12300,12600)
   continue
  if i==11700:
   transcribe(11700,11820)
   continue
  if i in [1800,2400,13500,13800]:
   if i==1800:
    transcribe(1860,1980);transcribe(2040,2100)
   if i==2400:transcribe(2460,2700)
   if i==13500:transcribe(13500,13620);transcribe(13680,13800)
   if i==13800:transcribe(13860,14100)
   continue
  transcribe(i,min(i+300,16127))
