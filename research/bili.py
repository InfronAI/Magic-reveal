from pathlib import Path
import json,os,re,requests,time,sys,datetime,html,subprocess
BASE=Path('research/bili')
BASE.mkdir(exist_ok=True,parents=True)
s=requests.Session()
s.trust_env=False
s.headers.update({'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36','Referer':'https://www.bilibili.com/','Accept':'application/json, text/plain, */*'})
api='https://api.bilibili.com'
def get(path,url,**params):
 p=BASE/(path+'.json')
 if p.is_file():return json.loads(p.read_text())
 try:
  r=s.get(api+url,params=params,timeout=15)
  if r.status_code!=200:print('response',r.status_code,r.text[:50],flush=True);return
  d=r.json()
  if d.get('code')!=0:print(path,d.get('code'),d.get('message'),flush=True);return
  data=d.get('data') or d.get('result')
  if data:p.write_text(json.dumps(data,ensure_ascii=False))
  return data
 except Exception as e:print(path,str(e)[:90]);return
def view(bv):
 d=get('info_'+bv,'/x/web-interface/view',bvid=bv)
 if not d:return
 print(bv,d['owner']['name'],str(datetime.datetime.fromtimestamp(d['pubdate']))[:10],d['title'],d['desc'][:120],d['stat']['view'],d['stat']['reply'],d['stat']['danmaku'],flush=True)
 for c in d['pages'][:4]:
  print(c['cid'],c['part'],c['duration'],flush=True)
 return d
def search(w,p=1):
 d=get('search_'+w+'_'+str(p),'/x/web-interface/search/type',search_type='video',keyword=w,page=p)
 if not d:return
 print('results',w,d['numResults'],flush=True)
 for c in d.get('result') or []:
  print(c.get('bvid'),c.get('author'),c.get('duration'),html.unescape(re.sub(r'<.*?>','',c.get('title',''))),flush=True)
 return d
def dl(BID,page=1):
 d=view(BID)
 cid=d['pages'][int(page)-1]['cid']
 out=Path('research/clips')/(BID+'_'+str(page)+'.mp4')
 if out.exists():return out
 url='https://www.bilibili.com/video/'+BID+'/'
 s.headers['Referer']=url
 res=s.get(api+'/x/player/playurl',params=dict(bvid=BID,cid=cid,fnver=0,fnval=4048,qn=80,fourk=1),timeout=20).json()
 if res['code']:print(res['code'],res['message']);return
 d=res['data'].get('dash')
 if not d:return
 streams=[]
 for kind in ('video','audio'):
  tracks=d.get(kind) or []
  if not tracks:continue
  v=max(tracks,key=lambda f:(f.get('height',0),f.get('bandwidth',0)))
  print(BID,kind,v.get('width',0),v.get('height',0),v.get('bandwidth',0),flush=True)
  for l in [v['baseUrl']]+(v.get('backupUrl') or []):
   f=str(out)+'.'+kind+'.part'
   code=subprocess.call(['curl','--noproxy','*','-fsSL','--max-time','160','-A',s.headers['User-Agent'],'-e',url,'-o',f,l])
   if not code:streams.extend(['-i',f]);break
  else:return
 subprocess.run(['ffmpeg','-v','error','-y',*streams,'-c','copy','-movflags','+faststart',str(out)],check=True)
 for f in streams[1::2]:Path(f).unlink()
 return out
if __name__=='__main__':
 for a in sys.argv[1:]:
  try:
   if a.startswith('BV'):view(a)
   elif a.startswith('+BV'):dl(*a[1:].split(':'))
   else:search(a)
  except Exception as e:print(str(e)[:200],flush=True)
  time.sleep(1)
