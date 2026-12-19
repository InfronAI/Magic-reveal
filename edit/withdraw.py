"""Physical clearance during removal. The bottle only moves sideways after passing the top of the wrap."""
from model import *
out=root/'withdraw';out.mkdir(exist_ok=True)
paper_fibre=mat('Dry tissue','FFF9E6',.93)
tape=mat('Removable tab','61C2BD',.38,0,.12,0,.8)
def paper_patch():
 vs=[];fs=[]
 n=22
 for i in range(n+1):
  for j in range(n+1):
   u,v=j/n*2-1,i/n*2-1
   theta=u*.585+.39+.033*v
   z=1.45+v*.695+.048*sin(2*pi*u)*abs(v)**5-.035*u
   r=.904-.014*sin(5*u+2*v)-.015*cos(10*u+3*v)-.012*sin(u*15-v*3)-.01*sin(v*9+u*6)
   r-=.056*(1-v)*.5*(.5+.45*sin(8*u+v*6))
   vs.append((r*sin(theta),-r*cos(theta),z))
   if i*j:
    a=i*(n+1)+j
    fs.append((a-n-2,a-n-1,a,a-1))
 tissue=mesh('Dry tissue test strip',vs,fs,paper_fibre,bottle,False)
 thick=tissue.modifiers.new('thin fibres','SOLIDIFY');thick.thickness=.004
 ribbon('Tape',.877,.924,2.012,2.27,.18,.60,tape,bottle)
paper_patch()
def smooth(x,l=0,h=1):
 t=max(0,min(1,(x-l)/(h-l)));return t*t*(3-2*t)
def pose(t):
 reset();hide(front)
 release=smooth(t,.051,.249); part=smooth(t,.168,.43)
 up=smooth(t,.428,.848);apart=smooth(t,.839,.989)
 if t>.128:hide(wraps)
 kit.location=(-1.92*apart,-.71*part,0)
 paper.location=(-1.92*apart,0,0)
 # Open the collar before lifting. A narrow gap between bottle and spouts remains all the way up.
 paper.scale=(1+.081*release,1+.081*release,1)
 bottle.location=(1.76*apart,0,6.335*up-.33*apart)
 lens=13.99+10.58*up
 aim(25+17*part-20*up,11-5*up,lens,3.25+2.98*up)
 b.context.view_layer.update()
def xyz(p,*pt):
 u,v,z=world_to_camera_view(sc,cam,p.matrix_world@Vector(pt))
 return [round(u*1280,2),round((1-v)*720,2)]
frames=[];N=96
for i in range(N+1):
 pose(i/N)
 frames.append([i,*xyz(kit,0,-.79,5.99),*xyz(kit,.7,-.95,2.11),*xyz(bottle,0,-.91,1.57),*xyz(bottle,.538,0,3.88),*xyz(bottle,0,0,5.81)])
(out/'pins.json').write_text(json.dumps(frames,ensure_ascii=False))
if 'save' in sys.argv:
 pose(0); b.ops.wm.save_as_mainfile(filepath=str(root/'纸巾测试.blend'))
for i in [0,22,39,48,56,68,76,81,89,96]+list(range(N+1)):
 if (out/f'{i:03}.png').exists():continue
 pose(i/N);draw(f'withdraw/{i:03}')
