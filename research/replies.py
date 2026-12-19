from bili import *
for a in sys.argv[1:]:
 i=BASE/('info_'+a+'.json')
 d=json.loads(i.read_text()) if i.exists() else view(a)
 if not d:continue
 x=get('cm_'+a,'/x/v2/reply',type=1,oid=d['aid'],sort=2,pn=1)
 if not x:continue
 up=d['owner']['mid']
 p=Path('research/notes')/('replies_'+a+'.txt')
 with p.open('w') as f:
  def write(r,indent=0):
   if not r:return
   print((' '*indent)+('[UP]' if r['mid']==up else '')+str(r.get('like','')),r['rpid'],r['content']['message'].replace('\n',' '),file=f)
   for b in r.get('replies') or []:write(b,indent+1)
  write(x.get('upper',{}).get('top'))
  for r in x.get('replies') or []:write(r)
 print(a,len(p.read_text()),flush=True)
 time.sleep(2)
