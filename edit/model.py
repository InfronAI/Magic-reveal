"""Blender 4.5. 1 unit = 40 mm. Three parts are independently removable."""
import bpy as b, os,sys,math,random,sys,time,json
from mathutils import Vector,Euler
from math import pi,cos,sin,exp,sqrt,radians
from pathlib import Path
from bpy_extras.object_utils import world_to_camera_view
root=Path('work/art').resolve()
root.mkdir(parents=True,exist_ok=True)
b.ops.wm.read_factory_settings(use_empty=True)
sc=b.context.scene
sc.render.engine='CYCLES'
if os.getenv('GPU','0')=='1':
 p=b.context.preferences.addons['cycles'].preferences;p.compute_device_type='METAL';p.refresh_devices()
 for d in p.devices:d.use=d.type=='METAL'
 sc.cycles.device='GPU'
sc.render.threads_mode='FIXED';sc.render.threads=7
sc.cycles.samples=int(os.getenv('SPP','16')); sc.cycles.use_denoising=True
sc.cycles.max_bounces=5;sc.cycles.transparent_max_bounces=10;sc.cycles.transmission_bounces=4
sc.cycles.glossy_bounces=3;sc.cycles.diffuse_bounces=1;sc.cycles.sample_clamp_indirect=4
sc.cycles.seed=3
sc.render.resolution_x=1280; sc.render.resolution_y=720;sc.render.resolution_percentage=int(os.getenv('RES','100'))
sc.render.film_transparent=True; sc.render.use_persistent_data=True
sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA'
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=-.2
sc.world=b.data.worlds.new('studio');sc.world.use_nodes=True
sc.world.node_tree.nodes.get('Background').inputs['Color'].default_value=(.065,.105,.125,1)
sc.world.node_tree.nodes.get('Background').inputs['Strength'].default_value=.67
link=sc.collection.objects.link
def rgba(h):
 if type(h)!=str:return (*h,1)
 return (*tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4)),1)
def mat(n,tint,rough=.38,metal=0,coat=0,trans=0,alpha=1):
 m=b.data.materials.new(n);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=rgba(tint)
 for key,v in [('Roughness',rough),('Metallic',metal),('Coat Weight',coat),('Transmission Weight',trans),('Alpha',alpha)]:p.inputs[key].default_value=v
 p.inputs['IOR'].default_value=1.48
 return m
def crystal(n,tint,edge,face):
 m=mat(n,tint,.13,.32,.36)
 nt=m.node_tree;new=nt.nodes.new; ln=nt.links.new
 p=nt.nodes.get('Principled BSDF');p.inputs['Emission Color'].default_value=rgba(tint);p.inputs['Emission Strength'].default_value=.13
 lw=new('ShaderNodeLayerWeight');lw.inputs['Blend'].default_value=.3
 r=new('ShaderNodeMapRange'); r.inputs['To Min'].default_value=face;r.inputs['To Max'].default_value=edge
 ln(lw.outputs['Facing'],r.inputs['Value']);ln(r.outputs['Result'],p.inputs['Alpha'])
 return m
glass=crystal('Transparent PET','90D9D9',.93,.042);glassedge=crystal('Rim','BBE6E9',.97,.27)
board=mat('Carrier sheet','407676',.38,.28,.12,0,.93);gold=mat('Brass','F9B05E',.27,.61,.25);strap=mat('Velcro','113B44',.83,.01)
ivory=mat('Milk','FCFAED',.26,0,.42);red=mat('Red water','DF242F',.24,.04,.46);rededge=mat('Red pouch seal','EE8474',.36,.07,.25)
bgwhite=mat('Paper','FCF6E8',.74);whiteedge=mat('White bag edge','B7D9DB',.35,.15,.23)
steel=mat('Steel','88B9B8',.2,.76);teal=mat('Clip','0F666E',.26,.23,.19)
tt=mat('Teal bright','25B6AD',.24,.2,.2)
def empty(n):
 m=b.data.objects.new(n,None);link(m);return m
bottle=empty('A. removable bottle');kit=empty('B. two independent reservoirs');paper=empty('C. removable paper');covers=[];containers=[];hoses=[];wraps=[]
def mesh(n,vs,faces,m,parent=None,smooth=True,bv=0):
 me=b.data.meshes.new(n+' mesh');me.from_pydata(vs,[],faces);me.update()
 ob=b.data.objects.new(n,me);link(ob);ob.parent=parent;ob.data.materials.append(m)
 if smooth:
  for p in me.polygons:p.use_smooth=True
 if bv:
  q=ob.modifiers.new('soft bounds','BEVEL');q.width=bv;q.segments=3;q.limit_method='ANGLE'
 return ob
def box(n,loc,dims,m,parent,bevel=.025,rot=(0,0,0)):
 b.ops.mesh.primitive_cube_add(size=1,location=loc)
 ob=b.context.object;ob.name=n;ob.scale=dims
 b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 ob.rotation_euler=rot;ob.parent=parent;ob.data.materials.append(m)
 if bevel:
  q=ob.modifiers.new('round','BEVEL');q.width=bevel;q.segments=5
  ob.modifiers.new('normal','WEIGHTED_NORMAL')
 return ob
def ring(n,p,m,parent,lo=-pi,hi=pi,steps=128):
 vs=[];faces=[];N=len(p)
 for i in range(steps+1):
  a=lo+(hi-lo)*i/steps
  for j,(r,z) in enumerate(p):vs.append((r*sin(a),-r*cos(a),z))
 for i in range(steps):
  for j in range(N-1):
   k=i*N+j;faces.append((k,k+N,k+N+1,k+1))
 if hi-lo<2*pi-.0001:faces.extend([tuple(range(N)),tuple(range(len(vs)-1,len(vs)-1-N,-1))])
 return mesh(n,vs,faces,m,parent)
def ribbon(n,r1,r2,z1,z2,lo,hi,mat,parent):
 return ring(n,[(r1,z1),(r2,z1),(r2,z2),(r1,z2),(r1,z1)],mat,parent,lo,hi,80)
def tube(n,points,thick,m,par,kind='BEZIER',cyc=False):
 cr=b.data.curves.new(n,'CURVE');cr.bevel_depth=thick;cr.dimensions='3D';cr.resolution_u=16;cr.bevel_resolution=4;cr.use_fill_caps=True
 path=cr.splines.new(kind)
 if kind=='BEZIER':
  path.bezier_points.add(len(points)-1)
  for pp,co in zip(path.bezier_points,points):
   pp.co=co;pp.handle_right_type=pp.handle_left_type='AUTO'
 else:
  path.points.add(len(points)-1)
  for pp,co in zip(path.points,points):pp.co=(*co,1)
 path.use_cyclic_u=cyc
 ob=b.data.objects.new(n,cr);link(ob);ob.parent=par;ob.data.materials.append(m);return ob
def tor(n,loc,R,r,m,par,rot=(0,0,0)):
 b.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,location=loc,rotation=rot,major_segments=100,minor_segments=14)
 ob=b.context.object;ob.name=n;ob.data.materials.append(m);ob.parent=par
 for p in ob.data.polygons:p.use_smooth=True
 return ob
profile=[(.001,.06),(.60,.06),(.78,.02),(.89,.02),(.945,.034),(.98,.067),(.999,.129),(1,.2),(1,3.76),(.997,3.88),(.978,3.995),(.942,4.093),(.886,4.19),(.804,4.295),(.749,4.391),(.679,4.52),(.625,4.68),(.596,4.834),(.587,4.97),(.587,5.47),(.593,5.595),(.62,5.71),(.648,5.779),(.643,5.80),(.624,5.819),(.59,5.807),(.568,5.77),(.544,5.64),(.532,5.49),(.532,4.96),(.54,4.814),(.566,4.65),(.623,4.50),(.696,4.35),(.75,4.26),(.83,4.16),(.887,4.06),(.92,3.98),(.94,3.865),(.942,3.70),(.942,.26),(.928,.19),(.887,.156),(.78,.153),(.67,.175),(.001,.176),(.001,.06)]
ring('Bottle',profile,glass,bottle)
tor('Lip',(0,0,5.792),.612,.028,glassedge,bottle)
tor('Foot',(0,0,.091),.93,.058,glassedge,bottle)
tor('Foot detail',(0,0,.155),.863,.014,glassedge,bottle)
for z in [.224,.274]:tor('Inlay',(0,0,z),.988,.009,glassedge,bottle)
ribbon('Flexible sheet',1.017,1.055,.16,3.91,-1.27,1.27,board,kit)
for a in [-1.26,1.26]:
 tube('Sheet edge',[(1.044*sin(a),-1.044*cos(a),.19),(1.044*sin(a),-1.044*cos(a),3.9)],.018,steel,kit)
for z in [.29,3.55]:
 wraps.append(ribbon('Releasable strap',1.057,1.09,z,z+.224,-pi+.025,pi-.025,strap,kit))
 for dz in [.03,.194]:wraps.append(ribbon('Binding',1.09,1.096,z+dz,z+dz+.016,-pi+.06,pi-.06,steel,kit))
 for s in [-1,1]:
  a=s*.96;u=(1.112*sin(a),-1.112*cos(a),z+.112)
  wraps.append(box('Loop',u,(.34,.082,.25),gold,kit,.04,(0,0,a)))
  wraps.append(box('Tab',(1.156*sin(a),-1.156*cos(a),z+.112),(.238,.046,.161),strap,kit,.017,(0,0,a)))
for side,material,edge in [(-1,ivory,whiteedge),(1,red,rededge)]:
 a=side*.536;N=58;M=68
 def point(u,v,layer=1):
  af=a+u*.473*(1-.062*abs(u)**5*abs(v)**10)
  z=2.025+v*(1.335-.05*abs(u)**8*abs(v)**3)
  r=1.067
  if layer:
   uu=min(abs(u)/.911,1);vv=min(abs(v)/.946,1)
   f=max(0,(1-uu**2.8)*(1-vv**4.2))**.61
   r+=.017+f*.385
   r+=f*(.010*sin(7*u+6*v)+.009*sin(11*u-4*v)+.016*sin(u*22+v*9)*(vv**4+uu**4))
  return r*sin(af),-r*cos(af),z
 vs=[];face=[];eh=[]
 for layer in [1,0]:
  idx=len(vs)
  for i in range(M+1):
   for j in range(N+1):vs.append(point(2*j/N-1,2*i/M-1,layer))
  for i in range(M):
   for j in range(N):
    f=idx+i*(N+1)+j
    eh.append(min(j,N-1-j)<3 or min(i,M-1-i)<2)
    face.append((f,f+1,f+N+2,f+N+1) if layer else (f+N+1,f+N+2,f+1,f))
 frame=[j for j in range(N)]+[i*(N+1)+N for i in range(M)]+[M*(N+1)+j for j in range(N,0,-1)]+[i*(N+1) for i in range(M,0,-1)]
 off=(N+1)*(M+1)
 for j,k in enumerate(frame):
  l=frame[(j+1)%len(frame)]
  face.append((k,k+off,l+off,l));eh.append(True)
 bag=mesh('Sealed soft pouch',vs,face,material,kit);bag.data.materials.append(edge)
 for pg,h in zip(bag.data.polygons,eh):pg.material_index=int(h)
 containers.append(bag)
 for u in [-.91,.91]:
  containers.append(tube('Seam',[point(u,v) for v in [-.9,-.55,0,.55,.90]],.009,edge,kit))
 for j in range(9):
  v=-.66+j*.164
  containers.append(tube('Markings',[point(u*side,v) for u in [.48,.54,.67 if j%2==0 else .58]],.008,board if side<0 else ivory,kit))
 for j in range(1 if side<0 else 2):
  xx=(j-.5 if side>0 else 0)*.085*side
  containers.append(tube('Tactile ID',[point(u,-.12+.28*i/9) for i,u in enumerate([xx]*10)],.028,board if side<0 else ivory,kit))
 x0=1.186*sin(a);y0=-1.186*cos(a)
 hoses.append(box('Connector',(x0,y0,3.342),(.30,.179,.225),edge,kit,.046,(0,0,a)))
 route=[(x0,y0,3.32),(x0,y0-.026,3.59),(side*.48,-1.114,4.014),(side*.302,-.946,4.45),(side*.197,-.785,4.85),(side*.182,-.735,5.32),(side*.164,-.744,5.64),(side*.089,-.778,5.83),(side*.075,-.80,5.93)]
 hoses.append(tube('Hose',route,.068,material,kit))
 for z in [3.427,3.474]:hoses.append(tor('Barb',(x0,y0-.008,z),.077,.018,steel,kit))
 b.ops.mesh.primitive_cylinder_add(vertices=48,radius=.047,depth=.003,location=(side*.075,-.8,5.938))
 aperture=b.context.object;aperture.name='Open end';aperture.parent=kit;aperture.data.materials.append(strap);hoses.append(aperture)
 hoses.append(tor('Outlet',(side*.075,-.80,5.928),.058,.011,glassedge,kit))
 hoses.append(box('Squeeze clip',(side*.17,-.737,5.46),(.303,.309,.349),teal,kit,.051))
 hoses.append(box('Latch',(side*.17,-.916,5.46),(.229,.102,.233),gold,kit,.036))
 hoses.append(box('Color key',(side*.17,-.977,5.46),(.15,.042,.103),material,kit,.019))
 for z in [5.39,5.53]:hoses.append(box('Rib',(side*.17,-.966,z),(.20,.019,.014),steel,kit,.008))
pout=[(1.529,.019),(1.55,.054),(1.553,.122),(1.553,3.77),(1.535,3.89),(1.48,4.04),(1.375,4.22),(1.177,4.446),(1.066,4.605),(1.009,4.78),(1.065,4.96),(1.064,5.59),(1.078,5.73),(1.095,5.817)]
pin=[(r-.041,z) for r,z in pout[::-1]]
# Retain a gap on the back between sheet edges. All paper moves with the carrier in use.
def shell(a1,a2,target):
 target.append(ring('Paper wrap',pout+pin+[pout[0]],bgwhite,paper,a1,a2,130))
 for z,r in [(.12,1.555),(5.756,1.085)]:
  target.append(ribbon('Fold line',r-.01,r+.006,z,z+.025,a1,a2,whiteedge,paper))
shell(-pi,-1.08,covers);shell(1.08,pi,covers)
front=[]
shell(-1.082,1.082,front)
def look(ob,pt):ob.rotation_euler=(Vector(pt)-ob.location).to_track_quat('-Z','Y').to_euler()
def light(n,pt,w,a,d,tint):
 data=b.data.lights.new(n,'AREA');data.energy=w;data.shape='RECTANGLE';data.size=a;data.size_y=d;data.color=tint
 ob=b.data.objects.new(n,data);link(ob);ob.location=pt;look(ob,(0,0,2.95))
light('Softbox',(-5,-5,10),740,3.5,6,(1,.94,.88))
light('Rim light',(4,2,7),980,1.2,7,(.56,.9,1))
light('Back',(-5,3,5),900,1,6,(.58,.95,1))
light('Top',(1,0,10),530,4,5,(1,.85,.69))
light('Longbox',(5,-6,3),380,1.8,6,(.83,.96,1))
light('Front',(-3,-7,2),190,.65,6,(.94,1,1))
cam=b.data.objects.new('Studio camera',b.data.cameras.new('Studio lens'));link(cam);sc.camera=cam
cam.data.type='ORTHO'; cam.data.lens=55
def aim(az=13,pit=11,scale=12.6,z=2.97,xy=0):
 a=radians(az);p=radians(pit);cam.location=(xy+18*sin(a)*cos(p),-18*cos(a)*cos(p),z+18*sin(p));look(cam,(xy,0,z));cam.data.ortho_scale=scale
def hide(obs,h=True):
 for o in obs:o.hide_render=h
def reset():
 for p in [bottle,kit,paper]:
  p.location=(0,0,0);p.rotation_euler=(0,0,0)
  hide(p.children,False)
 aim()
def draw(name):
 b.context.view_layer.update()
 sc.render.filepath=str(root/(name+'.png'))
 t=time.time();b.ops.render.render(write_still=True);print('DRAWN',name,round(time.time()-t,3),flush=True)
def scene(name):
 reset()
 if name=='covered': aim(170,4,12.6,2.96)
 if name=='window':hide(front)
 if name=='naked':hide(paper.children);aim(21)
 if name=='bottle':hide(paper.children);hide(kit.children)
 if name=='rig':hide(paper.children);hide(bottle.children);aim(22)
 if name=='base':hide(paper.children);hide(bottle.children);hide(containers+hoses);aim(22,21,9.6,2.1)
 if name=='mouth':hide(paper.children);aim(23,24,4.75,5.075,-.05)
 if name=='bag':hide(paper.children);hide(bottle.children);aim(10,9,7.1,2.125)
 if name=='cut':aim(43,24);hide(front)
 if name=='split':
  aim(-8,11,13.85,3.34)
  bottle.location=(-3.55,0,.59);kit.location=(-.20,0,.1);paper.location=(3.47,0,0);hide(front)
  kit.rotation_euler[2]=radians(-19);paper.rotation_euler[2]=radians(-33)
 if name=='topview':
  aim(7,65,6.4,5.5);hide(paper.children)
 if name=='separate':
  aim(12,10,13.99,3.31);hide(front)
  bottle.location=(1.98,0,.92);kit.location=paper.location=(-2.,0,0)
 if name=='dry':
  aim(9,22,11.7,3.0);hide(paper.children);hide(kit.children)
 draw(name)
if __name__=='__main__':
 for n in sys.argv[1:]:
  if n=='save':
   reset(); hide(front)
   b.ops.wm.save_as_mainfile(filepath=str(root/'复现模型.blend'))
  else:scene(n)
