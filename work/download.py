from fetch import h
import json,requests, pathlib, subprocess,os,concurrent.futures
from urllib.parse import urlparse
s=requests.Session();s.trust_env=False
h.update(Referer='https://www.bilibili.com/video/BV18pW968ED5/')
r=s.get("https://api.bilibili.com/x/player/playurl",params=dict(bvid="BV18pW968ED5",cid=43536810728,fnver=0,fnval=4048,qn=80,fourk=1),headers=h,timeout=25)
print(r.status_code,r.text[:199],flush=True)
p=r.json()["data"]
json.dump(p,open('work/play.json','w'))
print(p.keys(),p.get('quality'),flush=True)
for fmt in ['video','audio']:
 print([(f['id'],f.get('width'),f.get('height'),f['codecs'],f['bandwidth']) for f in p['dash'][fmt]],flush=True)
def dl(fmt):
 v=max(p['dash'][fmt],key=lambda f:(f.get('height',0),f['bandwidth']))
 for url in [v["baseUrl"]]+(v.get('backupUrl') or []):
  print('fetch',fmt,urlparse(url).netloc,flush=True)
  code=subprocess.call(['curl','--noproxy','*','-fsSL','--max-time','120','-A',h['User-Agent'],'-e',h['Referer'],'-o','work/'+fmt+'.m4s',url])
  if not code:return True
 return False
with concurrent.futures.ThreadPoolExecutor(2) as th:
 if all(th.map(dl,['video','audio'])):
  subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-i","work/video.m4s","-i","work/audio.m4s","-c","copy","-movflags","+faststart","source/BV18pW968ED5.mp4"],check=True)
