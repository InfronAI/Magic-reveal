from pathlib import Path
from sheet import sheet
import cv2,sys
sys.path.append('edit')
from media import *
d=Path('work/atlas');d.mkdir(exist_ok=True)
stills=[p.stem for p in sorted(Path('work/art/').glob('*.png'))]
def modelgrid(motions):
 arr=[]
 for nm in motions:
  k,_,i=nm.partition(':')
  a=begin(1280,718);image(board('studio'),0,0);model(k,q=float(i or 0));f=d/(nm.replace(':','_')+'.jpg');save(a,f);arr.append(f)
 sheet(arr,'assets',None,390,4,5)
if __name__=='__main__':
 if 'img' in sys.argv:
  modelgrid(stills+['turn:0','turn:1','explode:1','nozzle:0','nozzle:0.4'])
 if 'frames' in sys.argv:
  out=[]
  for sec in [29.3,43.3,44.1,45.2,56.1,56.9,57.3,60.2,64.3,67.7,82.4,113.4,123.7,167.6,168.5,169.36,170.2,200.1,201,202,203.4,204.15,204.7,205.8,217.9,218.7,221.5,223]:
   a=begin(960,538);shot(sec,(0,0,960,538));f=d/(str(sec)+'.jpg');save(a,f);out.append(f)
  sheet(out,'raw',None,355,4,7)
