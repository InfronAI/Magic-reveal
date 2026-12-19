from pathlib import Path
import sys,subprocess as sp
sys.path.insert(0,'edit')
import numpy as np
from timeline import *
import cv2
from sheet import sheet
cv2.setNumThreads(1)
def media(name):
 return next(Path('deliverables').glob('*'+('慢放' if name=='full' else '原速')+'*.mp4'))
def packets(path):
 cmd=['ffprobe','-v','error','-select_streams','v:0','-show_entries','packet=pts,data_hash','-show_data_hash','crc32','-of','csv=p=0',str(path)]
 rows=[line.split(',') for line in sp.check_output(cmd).decode().splitlines()]
 return [x[1]for x in sorted(rows,key=lambda r:int(r[0]))]
def compare():
 a=packets(media('full'));b=packets(media('live'))
 tl=Timeline()
 assert len(a)==tl.n and len(b)==ORIGINAL_END
 for s in tl.segments:
  if not s.live:continue
  n=s.end-s.start
  left=a[s.start:s.end];right=b[s.src:s.src+n]
  nbad=sum(x!=y for x,y in zip(left,right))
  print(s.key,n,'mismatched H264 packets',nbad,flush=True)
  assert nbad==0
def frames():
 tl=Timeline()
 d=Path('work/finalcheck');d.mkdir(exist_ok=True)
 pts={}
 for s in tl.segments:
  if not s.live:pts[s.start+round(0.68*(s.end-s.start))]=s.key
 for src in [0.16,14.46,16.8,30.5,38.45,41.05,44.30,51.39,56.83,60.22,64.37,67.69,72.7,81.99,94.96,102.78,110.98,113.36,123.43,128.75,132.4,137.45,139.99,151.38,161.23,166.47,169.95,173.76,191.9,200.9,204.20,204.70,208.46,217.88,222.45]:
  f=round(src*30)
  s=next(s for s in tl.segments if s.live and s.src<=f<s.src+s.end-s.start)
  pts[s.start+f-s.src]='src%.2f'%src
 for k,tt in [('takeoff',7.36),('test',8.03),('pinch',1.4),('dose',6.3),('bench',6.3),('outro',9.22)]:
  pts[tl.byname[k].start+round(tt*30)]=k+'_%s'%tt
 cap=cv2.VideoCapture(str(media('full')),cv2.CAP_FFMPEG,[cv2.CAP_PROP_N_THREADS,3])
 n=0;names=[]
 while cap.grab():
  if n in pts:
   ok,fr=cap.retrieve();assert ok
   basename=pts[n]
   f=d/(basename+'.jpg');names.append(f);cv2.imwrite(str(f),fr,[cv2.IMWRITE_JPEG_QUALITY,96])
  n+=1
 assert n==tl.n and len(names)==len(pts)
 print(n,'frames decoded, selected',len(names),flush=True)
 sheet(names,'master',None,432,3,5)
if __name__=='__main__':compare();frames()
