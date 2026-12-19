import sys,subprocess as sp,time,pathlib,json
out=pathlib.Path('research/yt')
out.mkdir(exist_ok=True)
for key in sys.argv[1:]:
 name=out/(key+'.ndjson')
 if name.is_file() and name.stat().st_size:continue
 print('search',key,flush=True)
 with name.open('w') as f:
  r=sp.run(['.venv/bin/yt-dlp','--flat-playlist','--dump-json','--socket-timeout','10','--retries','1','ytsearch16:'+key],stdout=f,stderr=sp.PIPE,encoding='utf-8')
 if r.stderr:print(r.stderr[:150])
 for line in name.read_text().splitlines():
  j=json.loads(line)
  print(j['id'],j.get('duration'),j.get('channel'),j['title'][:60],flush=True)
 time.sleep(2)
