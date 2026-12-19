"""Build the offline viewing notebook from audited original crops, cited sources and chapter marks."""
from pathlib import Path
import base64,html,io,json,re,subprocess
import numpy as np
from PIL import Image
from collections import Counter
import sources as z
from sources import bv,alink
from intercut import key
root=Path('research/review')
out=Path('deliverables/魔瓶追查')
E=html.escape
def stamp(seconds):
 s=int(seconds)
 return f'{s//60:02d}:{s%60:02d}'
def snip(a,b):
 path=Path('research/clips')/(z.luo+'_1.mp4')
 by=subprocess.check_output(['ffmpeg','-v','error','-ss',str(a),'-i',str(path),'-t',str(round(b-a,5)),'-ar','24000','-ac','1','-b:a','64k','-f','mp3','-'])
 return 'data:audio/mpeg;base64,'+base64.b64encode(by).decode()
def audio_block(k,a,b,title,text):
 url=alink(bv(z.luo,int(a)),'原访谈 '+key(a)+' ↗')
 return f'<article class="quote"><img loading="lazy" data-img="{k}" alt="刘谦在访谈中回答罗永浩"><div><h3>{E(title)}</h3><p>{E(text)}</p></div><div class="sound">{url}<audio controls preload="metadata" aria-label="{E(title)}的访谈原声" src="{snip(a,b)}"></audio></div></article>'
ivs=[
 ('pr',11967.31,11993.95,'饭桌上撕掉白色包装的那一次','罗永浩把争议和“升级版”放在同一个问题里。刘谦先应声，随即谈到不服气。听到这里，很容易以为白瓶是争议之后才做的。'),
 ('sig',12012.15,12038.27,'谁摸过瓶子，谁带走了瓶子？','刘谦描述后来巡演的开场。入场时桌上摆着白瓶，观众可以检查、签名。表演完，他撕开外层，再把透明瓶送出去。'),
 ('can',12094.46,12113.43,'能否从一开始就用透明瓶表演？','罗永浩希望他将来这样做一次，让大家看懂原理。刘谦笑着说自己还没达到那种境界。节目里没有接着做透明演示。'),
 ('correct',12223.36,12261.55,'再问一次，创作时间才说清楚','罗永浩追问白瓶是否因传闻而不得不升级。刘谦明确否认，说白瓶原本就准备上春晚。那年只能在舞台上演，无法让观众像吃火锅那样围坐在他身旁。')]
rep=[
 ('green',z.m,881,'先看瓶里装了什么','绿色长气球分成几段','透明外壳让人看清几段软材料怎样放在一起。作者在这里演示自己的样机。'),
 ('spent',z.e,829,'再看怎么把它拿走','作者把握在手中的蓝色残件摊开给镜头看','拉掉外套时，一只手握住瓶口。等这只手松开，指间就露出蓝色残件。这个细节在刘谦的录像里无法核实。'),
 ('snag',z.m,624,'最后看哪个动作会穿帮','作者在回放里标出了失误','红箭头是作者加的。他回放清理残件时露出破绽的瞬间。这是他自己的实战录像。')]
def replica(k,vid,t,head,alt,note):
 url=alink(bv(vid,t),f'{"2026" if vid==z.m else "2024"} 教学　{stamp(t)} ↗')
 return f'<figure><img loading="lazy" data-img="{k}" alt="{alt}"><figcaption>{url}<h3>{head}</h3><p>{note}</p></figcaption></figure>'
def pours(i,tm,title):
 attr='class="unsure"' if i==3 else ''
 return f'<figure><img loading="lazy" data-img="sp{i}" alt="{tm} 观察瓶口到杯沿之间的液体"><figcaption><small>{tm}</small><span {attr}>{title}</span></figcaption></figure>'
tabs=[('00:44.10','白色'),('00:56.87','红色'),('01:00.23','白色'),('01:04.40','给红杯续杯'),('01:07.70','白色')]
mapping={
 'ATLAS':(z.atlas,'Podcast Atlas 的摘要'),
 'QUESTION':(bv(z.luo,12223),'03:23:43 的第二次追问'),
 'LAYER':(z.sina_density,'一篇 2019 年的文章'),
 'ACS':(z.acs,'美国化学会做过的分层实验'),
 'PALETTE':(bv(z.m,718),'他建议的出场顺序'),
 'POWDER':(bv(z.m,436),'07:16　预先选好杯子'),
 'PICK':(bv(z.m,695),'11:35　抽到哪一种'),
 'PEN':(bv(z.m,772),'12:52　让人签名'),
 'STUDIORED':(bv(z.studio,66),'工作室版 01:06 起的画面'),
 'STUDIOPEARL':(bv(z.studio,176),'工作室版 02:56 起的画面'),
 'STUDIO':(bv(z.studio),'谦君一法刘谦工作室于 2019 年 8 月 28 日上传的一版'),
 'CARTON':(bv(z.carton,30),'魔幻诗人 2024 年的表演'),
 'FIRSTPRESS':(z.A,'2019 年 3 月 10 日的采访'),
 'LUO':(bv(z.luo,11967),'罗永浩当面'),
 'BLOG':(z.P,'2024 年广州一位现场观众的记录'),
 'OMG':(bv('BV1ko4y1s7Wj',460),'2020 年 OMG 访谈'),
 'LIVE':(bv('BV1XP411v7CF',8),'2023 年的直播录屏'),
 'MAKER':(bv(z.m,294),'复演者“苹果是什么水果”'),
 'REPLY':(bv(z.e)+'#reply244076824288','作者在 2024 年教学评论区的回复'),
 'GAO1':(bv(z.gao,65),'高雨田　01:05'),
 'GAO2':(bv(z.gao,79),'高雨田　01:19'),
 'POET1':(bv('BV1PgEyzFE6e',8),'魔幻诗人　00:08'),
 'POET2':(bv('BV1gTT96XEJp'),'同一作者后来上传的片段'),
 'LABREF':(bv(z.lab,14),'“魔力科学小实验”的实拍'),
 'LABPAPER':(z.SE,'《实验教学与仪器》第 2.3 节'),
 'LABPAT':(z.K,'双腔教具专利 CN2534641Y'),
 'OLD':(z.T,'《Hocus Pocus Junior》'),
 'HOFF':(z.H,'霍夫曼《Modern Magic》第 373–375 页'),
 'CN92':(z.C,'冯玉廷《魔瓶与魔壶》'),
 'SHARE':(z.sources[0][1][0][1],'分享对话')}
part={k:alink(*v) for k,v in mapping.items()}
idx=json.loads((root/'index.json').read_text())
seg={k:x[0]/30 for k,x in idx['segments'].items()}
chapters=idx['chapters']
hot=[('dinner','罗永浩问饭局'),('stage','白瓶何时做的'),('maker','透明样机失手'),('gap','撕开后看白条'),('revealask','能否当场揭秘')]
align=np.loadtxt('research/checks/source-alignment.csv',delimiter=',',skiprows=1)
assert align.shape==(6732,6)
part.update(
 LENGTH=stamp(idx['total']/30),
 CHAPTERS=''.join(f'<button data-watch="{f/30:.5f}"><span>{stamp(f/30)}</span>{E(title)}</button>'for f,title in chapters),
 HOT=''.join(f'<button data-watch="{k}"><small>▶ {stamp(seg[k])}</small>{E(title)}</button>' for k,title in hot),
 CORR=f'6,732 组对照的灰度相关系数中位数为 {np.median(align[:,5]):.4f}，最低值为 {np.min(align[:,5]):.4f}',
 INTERVIEWS=''.join(audio_block(*args) for args in ivs),
 POURS=''.join(pours(i,*t) for i,t in enumerate(tabs)),
 REPLICA=''.join(replica(*args)for args in rep),
 COUNT=str(sum(len(r) for g,r in z.sources)),LINKS=z.render(),
 STYLE=(root/'note.css').read_text(),JS=(root/'note.js').read_text())
def readjson(stem):return json.loads((root/'plates'/(stem+'.json')).read_text())
template=(root/'page.html').read_text()
rawdoc=re.sub(r'__([A-Z0-9]+)__',lambda m:part[m[1]] if m[1]!='DB' else m[0],template)
assert re.findall(r'__([A-Z0-9]+)__',rawdoc)==['DB']
p=readjson('enhanced')
photos={k:p[k] for k in sorted(set(re.findall(r'data-img="([^"]+)"',rawdoc)))}
def imgattr(m):
 k=m[1];w,h=Image.open(io.BytesIO(base64.b64decode(photos[k]))).size
 return 'data-img="'+k+f'" width="{w}" height="{h}"'
rawdoc=re.sub(r'data-img="([^"]+)"',imgattr,rawdoc)
db=dict(photos=photos,seg=seg,strip=readjson('dualstrip'),pearl=readjson('dualpearl'),red=readjson('dualred'))
stud=np.loadtxt('research/checks/studio-alignment.csv',delimiter=',',skiprows=1)
for group in ['strip','pearl','red']:
 seq=db[group]
 for i,(_,v,u)in enumerate(seq['data']):
  assert int(stud[seq['first']+i,2])==u and str(u) in seq['studio']
  assert int(align[seq['first']+i,2])==v and str(v) in seq['early']
for val in re.findall(r'data-watch="([^"]+)"',rawdoc):
 if val not in seg:assert 0<=float(val)<idx['total']/30
assert max(Counter(re.findall(r'\bid="([^"]+)"',rawdoc)).values())==1
doc=rawdoc.replace('__DB__',json.dumps(db,separators=(',',':')))
dest=out/'查证手记.html';dest.write_text(doc)
print('built',dest,dest.stat().st_size,'images',len(photos),'sources',part['COUNT'],'chapters',len(chapters),'corr',part['CORR'])
