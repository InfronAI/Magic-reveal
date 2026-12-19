import sys,json,os,time,glob
from pathlib import Path
import mlx_whisper as mx
for prefix in sys.argv[1:]:
 try:
  f=next(Path('research/clips').glob(prefix+'*.mp4'))
  dest=Path('research/transcripts')/(f.stem+'.txt')
  if dest.is_file():continue
  t=time.monotonic()
  print('start',f,flush=True)
  result=mx.transcribe(str(f),path_or_hf_repo='research/models/whisper',language='zh',verbose=None,condition_on_previous_text=False,temperature=0,initial_prompt='刘谦，魔壶，魔瓶，效果。')
  dest.write_text('\n'.join('%6.2f %6.2f %s'%(s['start'],s['end'],s['text'].strip()) for s in result['segments']))
  print('end',dest,round(time.monotonic()-t,1),len(result['segments']),flush=True)
 except Exception as e: print(prefix,repr(e),flush=True)
