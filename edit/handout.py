"""One printable A4 bench reference. Embedded SC text and pictures from the film."""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor as hexcol
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from pypdf import PdfReader
from math import sin,cos,pi
import shutil
W,H=A4
out=Path('output/pdf/魔壶拆解_双袋练习单.pdf')
out.parent.mkdir(exist_ok=True,parents=True)
C=canvas.Canvas(str(out),pagesize=A4,pageCompression=1)
C.setTitle('魔壶拆解 · 双袋练习单')
C.setSubject('两条独立水路与可拆外套  |  与《魔壶拆解》讲解版配套')
C.setAuthor('魔壶拆解')
dir=Path('/System/Library/Fonts')
for key,name,sub in [('cn','STHeiti Light.ttc',1),('bold','STHeiti Medium.ttc',1),('serif','Supplemental/Songti.ttc',0),('digits','Supplemental/Arial Bold.ttf',0)]:
 fm.registerFont(TTFont(key,str(dir/name),subfontIndex=sub))
ink='122B30'; muted='38545B';teal='09675E';green='0C524F';red='AD3828';gold='9F5819'
paper='FFFEFA';rule='B4C9BF';pale='ECF5F1';cream='F9F0DE'
x0=32;end=W-x0
def fg(color):C.setFillColor(hexcol('#'+color))
def edge(color,thick=1):C.setStrokeColor(hexcol('#'+color));C.setLineWidth(thick)
def tx(x,y,s,size=11,face='cn',color=ink,hal='left',limit=0):
 fg(color)
 missing=[c for c in s if ord(c) not in fm.getFont(face).face.charWidths and ord(c)>127]
 if missing:raise ValueError((s,face,missing))
 w=fm.stringWidth(s,face,size)
 if limit and w>limit+.15:print('overflow:',s,round(w,1),limit,flush=True)
 C.setFont(face,size)
 {'left':C.drawString,'center':C.drawCentredString,'right':C.drawRightString}[hal](x,H-y,s)
 return w
def ln(x1,y1,x2,y2,c=rule,w=.65):
 edge(c,w);C.line(x1,H-y1,x2,H-y2)
def rect(x,y,w,h,c,r=0,stroke=0):
 if stroke:edge(c,stroke)
 else:fg(c)
 C.roundRect(x,H-y-h,w,h,r,fill=0 if stroke else 1,stroke=1 if stroke else 0)
def dot(x,y,r,c):
 fg(c);C.circle(x,H-y,r,fill=1,stroke=0)
def pict(p,cx,cy,w,h,srcw=1280,srch=720):
 C.drawImage('work/art/'+p+'.png',cx-w/2,H-cy-h/2,width=w,height=h,mask='auto',preserveAspectRatio=True,anchor='c')
def sec(n,x,y,title,time):
 tx(x,y+1,n,15,'digits',teal)
 width=tx(x+26,y,title,15.3,'bold',ink)
 if time:
  x1=x+39+width
  tx(x1,y-.8,time,10,'digits',teal)
def mark(x,y,txt):
 rect(x,y-8,7.3,7.3,teal,1.3,.9)
 tx(x+13,y,txt,10.5,'cn',ink,limit=295)
def drawrule(y):ln(x0,y,end,y)
def point(x,y,title,desc):
 tw=tx(x,y,title,10.65,'bold',teal)
 tx(x+tw+6,y,desc,10.65,'cn',ink,limit=end-x-tw-4)
def water(x,y,redwater=False):
 col='CB4A39' if redwater else 'FBFFFC'
 fg(col);edge(red if redwater else teal,.85)
 P=C.beginPath();P.moveTo(x,H-y+9)
 P.curveTo(x+2,H-y+5,x+6.2,H-y+1,x+6.2,H-y-2)
 P.curveTo(x+6.2,H-y-10.5,x-6.2,H-y-10.5,x-6.2,H-y-2)
 P.curveTo(x-6.2,H-y+1,x-2,H-y+5,x,H-y+9);P.close()
 C.drawPath(P,fill=1,stroke=1)
 dot(x-2.07,y+3,1.12,'FFF9F0' if redwater else 'A5D3CE')
C.setLineJoin(1);C.setLineCap(1)
# Heading and inline playback markers.
rect(0,0,W,H,paper)
rect(x0,25,4,11,teal)
tx(x0+11,34,'魔壶拆解   /   动手练习单',11,'bold',teal)
tx(end,34,'对照讲解版  06:22  起',10.8,'bold',teal,'right')
tx(x0,74,'一只透明瓶，两路色水',27.2,'serif',ink)
tx(x0,98,'水从瓶口外侧的软管流出。把水袋和管夹都固定在外套上，就能单独抽出透明瓶。',11.7,'cn',muted,limit=528)
drawrule(112)
# Three-dimensional reverse view and practical checklist.
sec('01',x0,137,'分袋装水，排气后夹紧','06:22')
mark(x0,162,'带管软袋 2 只，每只至少能装 30 mL，软管可双向通水。')
mark(x0,181,'止流夹 2 个、50 mL 无针灌装器、30 mL 透明量杯 2 只。')
mark(x0,200,'透明直筒塑料瓶、软塑料片、薄膜、白纸、胶带。')
mark(x0,219,'魔术贴绑带 2 条、干纸巾、托盘、红白色水。')
tx(x0,247,'先把管夹套上，暂时松开。',11.5,'bold',ink)
tx(x0,266,'用灌装器从管口分袋灌入白色水 30 mL、红色水 25 mL。',10.8,'cn',ink)
tx(x0,285,'管口朝上，轻挤排气。第一滴水刚冒出时，在离出口',10.8,'cn',ink)
tx(x0,304,'约 1 到 2 厘米处夹紧。管头并排固定，不能接成一根管。',10.8,'cn',ink)
# Model positioned to the right of the four checkboxes.
rect(355,122,208,192,'E8F1ED',6)
pict('window',458,211,319,179.45)
for (x,y,el,ey,word,al) in [(455,149,491,143,'独立管夹','left'),(438,241,412,220,'白色水','right'),(473,232,509,211,'红色水','left'),(490,266,513,269,'白纸','left')]:
 ln(x,y,el,ey,green,.8);dot(x,y,1.7,green)
 tx(el+(3 if al=='left' else -3),ey+3,word,9.4,'bold',green,al)
tx(459,307,'背面示意  ·  夹子留在手边',9.3,'bold',green,'center')
drawrule(326)
# Pour schedule and totals.
sec('02',x0,350,'先在托盘上试倒五次','06:46')
tx(x0,372,'把袋子举高，让水面高出管口约 10 到 15 厘米。先确认两管夹紧时都不滴水。',11.1,'cn',ink)
tx(x0,392,'每次只松开一边。接够量就夹紧，等最后一滴落完再移向另一只杯。',11.05,'bold',teal)
cw=(W-2*x0)/5
for j in range(5):
 x=x0+j*cw;isred=j%2==1
 rect(x,405,cw,54,'FCEFE9' if isred else 'EDF5F3')
 if j:ln(x,405,x,459,'FFFFFF',2.4)
 water(x+18,423,isred)
 tx(x+32,427,f'第{["一","二","三","四","五"][j]}次',11.1,'bold',red if isred else teal)
 tx(x+cw/2,447,'红 · 右杯 8 mL' if isred else '白 · 左杯 6 mL',11,'bold',ink,'center')
tx(x0,479,'核对总量',11.1,'bold',teal)
tx(95,479,'左杯白色约 18 mL，右杯红色约 16 mL。两杯颜色应分明，关夹时管口应停流。',10.8,'cn',ink)
tx(x0,498,'装瓶前',11.1,'bold',teal)
tx(95,498,'将两袋补回 30 mL 和 25 mL，再排一次气，夹紧。',10.8,'cn',ink)
drawrule(514)
# Installation and final test.
sec('03',x0,537,'装上可拆外套','07:20')
sec('04',313,537,'做一次干纸巾测试','07:46')
ln(297,528,297,678,rule,.65)
lines1=[
 '按直筒段裁背板，上方留窄条延伸到瓶口。',
 '用胶带封住两片薄膜的三边，插入两个软袋。',
 '把软管用胶带固定在窄条上。管头贴着瓶口外侧，',
 '高出瓶沿约 5 毫米，稍微朝外偏。',
 '背板用两条绑带固定。外包白纸，背面给夹子',
 '留开口。软袋和管子都要跟着背板一起取下。']
lines2=[
 '用小段胶带把干纸巾贴在瓶内壁。朝杯子倾斜，',
 '等两个管口低于水袋，再按上面的顺序试倒。',
 '夹紧两管，扶正瓶子。松开绑带，把两个管头',
 '拨离瓶沿。按住外套，向上抽出透明瓶。',
 '检查两杯是否串色，瓶内纸巾有没有沾水。',
 '练熟后让白纸一面朝向观众，用手遮住背面。']
for i,(s1,s2) in enumerate(zip(lines1,lines2)):
 y=562+(i//2)*42+(i%2)*16.7
 for x,s in [(x0,s1),(313,s2)]:
  if i%2==0:dot(x+2.4,y-3.8,1.94,teal)
  tx(x+10,y,s,10.25,'cn',ink,limit=240)
drawrule(679)
tx(x0,700,'遇到问题先单独检查一条管',12.1,'bold',ink)
for j,(a,b) in enumerate([('持续滴水','检查管夹和接头。'),('不出水','理顺管子，排气，再举高袋子。'),('纸巾湿了','让管头再往外偏一些。')]):
 x=[32,187,410][j]
 tx(x,722,a,10.9,'bold',teal)
 tx(x,740,b,10.15,'cn',ink)
rect(x0,754,W-x0*2,28,'FAEEE4',3)
tx(W/2,772,'实验色水不可饮用。练习用具与饮用容器分开放置。',11.25,'bold',red,'center')
tx(x0,803,'这是根据画面设计的小水量复现方案，未经实物验证，原道具结构仍未知。',9.1,'cn',muted)
tx(end,803,'BV18pW968ED5',9.3,'digits',teal,'right')
C.linkURL('https://www.bilibili.com/video/BV18pW968ED5/',(464,H-810,end,H-789),relative=0,thickness=0)
C.showPage();C.save()
pdf=PdfReader(out);assert len(pdf.pages)==1
body=pdf.pages[0].extract_text()
for a in ('排气后夹紧','高出瓶沿约 5 毫米','红色水 25 mL','实验色水不可饮用','未经实物验证'):assert a in body,a
fonts=pdf.pages[0]['/Resources']['/Font']
for tag in fonts:
 font=fonts[tag];desc=font.get('/FontDescriptor')
 if desc is not None:
  assert '/FontFile2' in desc.get_object()
  print('Embedded:',font['/BaseFont'])
print(out,out.stat().st_size,len(body),'readable characters')
dest=Path('deliverables')/out.name
shutil.copy2(out,dest)
