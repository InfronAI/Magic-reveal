"""A single sequence for all eleven pours, grouped only by a visible break in handling."""
import html,csv
from pathlib import Path
rows=list(csv.DictReader(Path('research/checks/round-axes.csv').open()))
assert len(rows)==11
beginnings=[42.3,54.4,58.2,62.14,66.17,79.8,93,111,121.49,149.12,163.86]
notes=[
 '第一杯白液流在半空已经很明显。这时杯子举在手上，后来两次续白杯都在桌面上。',
 '重点看右图。瓶口和透明杯沿之间隔着一小段空气，红色就在这一段里，杯底的色粉解释不了它。',
 '同一只手还举着红杯，白瓶转向桌上的杯子，白色液流第二次出现。',
 '瓶口贴近红杯，看起来几乎重叠。续杯后液面更高。这次液流的颜色不如第一次红色出水清楚。',
 '又回到白色。第一轮到这里共倒五次。注意接下来他空出了握瓶的手，把饮料递出去。',
 '重新拿起白瓶后，流出的是黄色液体。这个名字是刘谦借爷爷爱喝甜的故事自己带出来的。',
 '大家同时报了可乐和乌龙茶。他接了可乐。再看下面的指尖，和给红杯倒时一样，也翘了起来。',
 '第二次又有人喊可乐，他接的是乌龙茶。只看这一杯较深的液流，很难判断与先前的可乐成分有何不同。',
 '第二次点单时也有人喊过西瓜汁。这里能看到偏红的液流。乌龙茶和西瓜汁是站起来后的这一轮。',
 '接回白瓶，先倒苹果汁。记住瓶身在画面里的倾斜程度，再按右箭头看奶茶。',
 '这次和上一杯的瓶身几乎一样平，液流却更浅。再过两秒多，杯里能辨认出深色小点。']
def cells():
 htmlrows=[];imgs=[]
 for j,(lo,hi,txt) in enumerate([(0,5,'开头'),(5,7,'试喝以后'),(7,9,'起身以后'),(9,11,'接回白瓶')]):
  buttons=[]
  for i in range(lo,hi):
   r=rows[i]
   buttons.append(f'<button type="button" data-pour="{i}" aria-pressed="false" aria-label="第 {i+1} 次出水，{r["reported"]}，{r["time"]}"><span>{r["reported"]}</span><small>{r["time"]}</small></button>')
   imgs.append(f'<div class="pourshot" data-entry="{i}" hidden><img class="pourframe" data-img="round{i}" alt="{r["reported"]}，原片瓶身与接水杯"><img class="pourhand" data-img="finger{i}" alt="{r["reported"]}，转平后观察握法"><img class="pourdrop" data-img="drop{i}" alt="{r["reported"]}，同一时刻的液流局部"></div>')
  htmlrows.append(f'<div class="aline" data-cycle="{j}"><div class="atag"><b>第{"一二三四"[j]}轮</b><small>{txt}</small></div><div class="aset">{"".join(buttons)}</div></div>')
 return ''.join(htmlrows),''.join(imgs)
def parts():
 return [dict(frame=int(r['frame']),t=r['time'],name=r['reported'],fromsec=beginnings[i],note=notes[i]) for i,r in enumerate(rows)]
