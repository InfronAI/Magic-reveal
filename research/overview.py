from reel import *
for a in sys.argv[1:]:
 try:
  f=next(Path('research/clips').glob(a+'*.mp4'));c=cv2.VideoCapture(str(f));dur=c.get(7)/c.get(5);h=c.get(4);w=c.get(3);c.release()
  reel(str(f),min(3,dur/15),0,dur/12,4,215 if w>h else 99,name=a+'survey')
 except Exception as e: print(a,e)
