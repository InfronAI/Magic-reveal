"""Download public interview video track for room detail. Narration and timings are in the audio-only extracts."""
from pathlib import Path
import sys
sys.path.insert(0,'research')
import bili,json,time,subprocess as sp
lu=['BV1Vg411w7YZ','BV1S34y1X7DU','BV1uQ4y1v7Uf','BV11L411L7s6','BV1EU4y1K7p7']
def footage(i):
 bv=lu[i-1]
 target=Path('research/clips')/('lu'+str(i)+'support.mp4')
 if target.is_file():return target
 v=bili.view(bv)
 cid=v['pages'][0]['cid'];site=f'https://www.bilibili.com/video/{bv}/'
 s=bili.s;s.headers['Referer']=site
 d=s.get(bili.api+'/x/player/playurl',params=dict(bvid=bv,cid=cid,fnver=0,fnval=4048,qn=80,fourk=1),timeout=21).json()
 if d.get('code')!=0:print('Unavailable',d.get('code'));return
 track=max(d['data']['dash']['video'],key=lambda x:(x['height'],x['bandwidth']))
 print(i,track['width'],track['height'],track['bandwidth'],track['frameRate'],flush=True)
 temp=Path(str(target)+'.part')
 for url in [track['baseUrl']]+(track.get('backupUrl') or []):
  status=sp.call(['curl','--noproxy','*','-fsSL','--max-time','350','-A',s.headers['User-Agent'],'-e',site,'-o',str(temp),url])
  if status!=0:continue
  audio=Path('research/clips')/(bv+'_1.mp4')
  sp.run(['ffmpeg','-nostdin','-loglevel','error','-i',str(temp),'-i',str(audio),'-c','copy','-movflags','+faststart',str(target)],check=True)
  temp.unlink()
  print('done',i,target.stat().st_size,flush=True)
  return target
if __name__=='__main__':
 for i in sys.argv[1:]:footage(int(i));time.sleep(2)
