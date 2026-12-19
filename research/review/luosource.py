from pathlib import Path
import sys,os,json,time,subprocess,requests
sys.path.insert(0,'research')
from bili import s,api,BASE
b='BV1dqkZBhEz3';cid=33957086171
out=Path('research/clips/')/('LuoV.mp4')
s.headers['Referer']='https://www.bilibili.com/video/'+b+'/'
r=s.get(api+'/x/player/playurl',params=dict(bvid=b,cid=cid,fnver=0,fnval=4048,qn=80,fourk=1),timeout=20)
print(r.status_code,flush=True)
v=r.json()['data']['dash']['video']
print([(i['width'],i['height'],i['bandwidth'],i['frameRate'],i['codecs']) for i in v][:12],flush=True)
if __name__=='__main__' and not out.is_file():
 tr=sorted((i for i in v if i['height']>=360),key=lambda k:(-k['height'],not k['codecs'].startswith('avc')))[0]
 # Only the public interview segment. The first 3 h of the video are not needed.
 cmd=['ffmpeg','-y','-v','error','-user_agent',s.headers['User-Agent'],'-referer',s.headers['Referer'],'-ss','11944.0','-i',tr['baseUrl'],'-t','337','-an','-filter_threads','1','-r','25','-pix_fmt','yuv420p','-c:v','libx264','-crf','13','-threads','4','-preset','fast',str(out)]
 r=subprocess.run(cmd,timeout=300,capture_output=True)
 if r.returncode:print('Error',r.returncode,r.stderr.decode('utf8','ignore').split('\n')[0][:130])
 else:print('done',out.stat().st_size)
