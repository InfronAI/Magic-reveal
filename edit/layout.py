from figures import *
from timeline import *
H=718;TOP=135
detail=('理论示意','复现实验')
badge={'live':('原片观察',TEAL),'theory':('复现示意',RUST),'how':('动手练习',TEAL),'open':('魔术揭秘',RUST)}
bookmarks=[0,39,77.23,87.6,154.94,177.78,228.87]
def labstep(k):
 if k in ('parts','fill','prime'):return 1
 if k in ('height','bench','bench2','dose','refilltwo'):return 2
 if k in ('base','pockets','rim','cover'):return 3
 if k in ('test','takeoff','verify','fix'):return 4
 return 5
def side(note,t,key,src):
 nm,col=badge[note.mode]
 with group(1280,0,clip=(0,0,640,1080)):
  icon(73,67,note.mode,col)
  text(109,67,nm,29,col,600,tracking=2)
  after=265
  line(after,67,578,67,alpha(col,.40),1.65)
  star(582,67,10,col)
  if key in ("clean","look"):t+=4.4 if key=="clean" else 269/30
  sy=8*(1-ease(t,0,.38))
  text(55,157+sy,note.title,54,INK,900,'l',SER,maxw=548,emb=.18)
  image(board('plot'),0,216)
  with group(0,214+sy,clip=(25,0,590,502)):
   figure(note,t,key,src)
  line(56,748,582,748,RULE,1.6)
  line(56,748,56+80*ease(t,0,.55),748,col,4)
  text(55,805,note.line,36,col,600,maxw=535)
  for j,st in enumerate(note.rows):
   size=32 if not key=='outro' else 27
   text(56,883+j*53,st,size,INK,500,maxw=534)
def caption(tl,f,s,t,src):
 txt,a,b=tl.caption(f)
 if txt:
  is_action=txt.startswith('〔')
  ct(640,938,txt,37 if is_action else 44,MIST if is_action else WHITE,500 if is_action else 600,maxw=1180)
 elif s.live:
  for j in range(7):
   line(604+12*j,938-7*(.8+.56*cos((j+t)*2)),604+12*j,938+7*(.8+.56*cos((j+t)*2)),alpha(AQUA,.73),4)
 # This bar denotes source progress in the original, local chapter progress in the inserts.
 if s.live:
  x1,x2=56,1224
  p=src/228.8667; marks=[a/228.8667 for a in bookmarks]
  for j in range(6):
   x=x1+(x2-x1)*marks[j];xend=x1+(x2-x1)*marks[j+1]-(8 if j<5 else 0)
   rect(x,1026,xend-x,5.5,'2D484C',2)
   rect(x,1026,(xend-x)*clamp((p-marks[j])/(marks[j+1]-marks[j])),5.5,AQUA,2)
 else:
  pairs=chapters[s.mode];i=[p[0] for p in pairs].index(s.key)
  x1,x2=56,1224
  ww=(x2-x1+9)/len(pairs)
  for j in range(len(pairs)):
   x=x1+j*ww
   rect(x,1026,ww-9,5.5,'2D484C',2)
   rect(x,1026,(ww-9)*clamp(i-j+t/s.duration),5.5,GOLD,2)
def shell(tl,f,s,t,src,mode,note,caption_only=False):
 if not caption_only:
  image(board(),0,0)
  n=chapter(s,src)
  iconlogo(75,68,.99)
  text(125,67,'魔壶拆解',45,WHITE,900,ff=SER,tracking=2,emb=.15)
  line(350,46,350,91,'496067',2)
  label=short_names[n]
  if s.mode=='open':
   text(386,68,'刘谦 · 饭局版',32,GOLD,600)
  else:
   text(385,68,f'{n+1:02}',38,GOLD,700,ff=NUM)
   text(450,68,label,32,FG,600)
  if s.live:
   circle(976,68,6.1,AQUA);text(996,68,'原片',28,AQUA,600)
   rt(1224,67,mmss(src,True),37,WHITE,700,NUM)
  else:
   if s.mode=='lesson':
    lab=labstep(s.key)
    mode=['备料与排气','台面试倒','安装外套','拆卸与检查','进阶与复习'][lab-1]
    rt(1225,68,f'{lab} / 5    '+mode,29,GOLD,600)
   else:
    w=rt(1225,67,mode,30,GOLD,600)
    if '慢放' in mode:
     x=1193-w;poly([(x-18,58),(x-5,67),(x-18,76)],GOLD);poly([(x-3,58),(x+10,67),(x-3,76)],GOLD)
    else:star(1200-w,67,12,GOLD)
  side(note,src-get_live(src)[0] if s.live else t,s.key,src if s.live else None)
 caption(tl,f,s,t,src)
def plate(tl,f):
 s=tl.segment(f);local=(f-s.start)/30
 src=(s.src+f-s.start)/30 if s.live else 0
 note=get_live(src)[1] if s.live else voicecards[s.key]
 return s,local,src,note
if __name__=='__main__':
 from pathlib import Path
 out=Path('work/stills');out.mkdir(exist_ok=True)
 tl=Timeline(True)
 for st in sys.argv[1:]:
  f=round(float(st)*30);surf=begin()
  s,t,src,note=plate(tl,f)
  shell(tl,f,s,t,src,'',note)
  with group(0,TOP,clip=(0,0,1280,H)):
   shot(src);live_marks(src)
  save(surf,out/('src'+st+'.jpg'));print(st,flush=True)
