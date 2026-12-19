import subprocess as sp,time,sys,pathlib,json
for entry in sys.argv[1:]:
 item=entry.split(':');key=item[0];qty=int(item[1]) if len(item)>1 else 480
 dest='research/clips/'+key+'_1.%(ext)s'
 if pathlib.Path(dest.replace('%(ext)s','mp4')).is_file():continue
 cmd=['.venv/bin/yt-dlp','--no-warnings','--no-progress','--no-playlist','--socket-timeout','14','--retries','1','--fragment-retries','1','-f',f'bv[height<={qty}][ext=mp4]+ba[ext=m4a]/b[height<={qty}]/b','--merge-output-format','mp4','--remux-video','mp4','-o',dest,'https://www.youtube.com/watch?v='+key]
 print('getting',key,flush=True)
 r=sp.run(cmd,timeout=260,stdout=sp.PIPE,stderr=sp.PIPE,encoding='utf-8')
 print('result',key,r.returncode, (r.stdout or '')[-180:],(r.stderr or '')[:176], flush=True)
 time.sleep(3)
