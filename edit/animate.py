from model import *
def smooth(x,l=0,h=1):
 t=max(0,min(1,(x-l)/(h-l)));return t*t*(3-2*t)
def interp(a,b,t):return a+(b-a)*t
# The outer cover faces the audience. The cutaway shows two operated clamps on the reverse.
def move(mode,f,last):
 reset(); t=f/last
 if mode=='turn':
  hide(front)
  u=smooth(t)
  aim(interp(168,8,u),interp(5,14,u),12.87,2.97)
 elif mode=='explode':
  hide(front)
  u=smooth(t,.02,.94);a=smooth(t,.06,.99)
  aim(interp(8,-8,u),interp(14,11,u),interp(12.87,13.85,u),interp(2.97,3.34,u))
  bottle.location=(-3.55*a,1.10*sin(a*pi),.59*a)
  kit.location=(-.20*u,-1.52*sin(u*pi),.1*u)
  paper.location=(3.47*u,1.66*sin(u*pi),0)
  kit.rotation_euler[2]=radians(-19*u);paper.rotation_euler[2]=radians(-33*u)
 elif mode=='lift':
  hide(front)
  a=smooth(t,.05,.39);u=smooth(t,.25,.95)
  aim(25-13*u,11-u,13.99,3.31)
  kit.location=(-2*u,-1.06*a*(1-u)-.11*a,0)
  paper.location=(-2*u,.85*a*(1-u),0)
  bottle.location=(1.98*u,0,u*.92+1.25*sin(u*pi))
  if t>.045:hide(wraps)
 elif mode=='join':
  hide(paper.children)
  u=smooth(t,.09,.92)
  aim(24,13,13.2,3.06)
  kit.location=(-1.96*(1-u),-1.22*(1-u),0)
  bottle.location=(2.29*(1-u),.21*(1-u),.31*(1-u))
  if t<.88:hide(wraps)
 elif mode=='nozzle':
  hide(paper.children)
  u=smooth(t)
  aim(interp(19,58,u),interp(16,43,u),interp(5.21,4.61,u),5.13,-.19*u)
 else:raise ValueError(mode)
def sequence(mode,last):
 for i in range(last+1):
  name=f'{mode}/{i:03}'
  if (root/(name+'.png')).exists():continue
  move(mode,i,last)
  draw(name)
for key in sys.argv[1:]:
 if ':' in key:
  a,num=key.split(':');sequence(a,int(num))
 else:scene(key)
