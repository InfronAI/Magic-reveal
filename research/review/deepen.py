"""Additional original-source comparisons."""
from pathlib import Path
from plates import encode,out,crop_img,json
import re
base=Path('research/review')
def edit(stem,seq):
 p=base/stem;s=p.read_text()
 for a,b in seq:
  if a not in s:raise ValueError(a[:100])
  s=s.replace(a,b,1)
 p.write_text(s)
images=json.loads((out/'enhanced.json').read_text())
images['spent']=encode(crop_img("first",830.13,(544,405),(383,237,347)),96)
for k,t in [('color',437),('ink',783.76),('draw',791.69)]:
 images[k]=encode(crop_img("maker",t,(552,311)),93)
(out/'enhanced.json').write_text(json.dumps(images))
edit('sources.py',[
("sources=[", """atlas='https://podcastatlas.ai/episodes/lkmbnvq3i5s8rvzs22fyi2xhnbte-lkmbnvq3i5s8rvzs22fyi2xhnbte/'
sina_density='https://k.sina.cn/article_6337606111_179c031df00100hly4.html'
acs='https://www.acs.org/education/resources/k-8/inquiryinaction/fifth-grade/substances-have-characteristic-properties/density-of-liquids.html'
sources=["""),
("('广州演出 · 观众记录'", """('Podcast Atlas · 同一访谈的摘要',atlas,'作为转述的例子。检索“白色瓶子”可以看到对“升级版”的概括。核实时间线请直接听 03:23:43 的追问。'),
('广州演出 · 观众记录'"""),
('13:01 起缓慢演示取出残件。','13:01 起演示清理，13:50 左右手中露出蓝色残件。'),
("('同一教学 · 透明样机'", """('同一教学 · 五种效果的来历',bv(m,367),'06:07 起建议以浅色葡萄饮料作底，07:16 展示杯子。11:50 起说前两种，12:00 起说明接下来三段的颜色与顺序。'),
('同一教学 · 抽签与签名',bv(m,695),'11:35 说明如何让观众抽到指定饮料。12:52 解释黑色签名如何遮挡，13:10 展示袋子。这两种安排仅适用于作者的方案。'),
('同一教学 · 透明样机'"""),
("('冯玉廷 · CN2126214U'", """('美国化学会 · The Density of Liquids',acs,'用水、油和糖浆进行分层实验。密度的顺序只能在给定条件下使用，不能仅凭液体颜色判断其密度。'),
('冯玉廷 · CN2126214U'"""),
("('巴渥丹 · 饭局视频次日的解释'", """('新浪看点 · 鸡尾酒分层说',sina_density,'2019 年 10 月刊发的个人观点，既转述密度分层的说法，也提到反复切换颜色的问题。这里仅用于核实该说法曾被提出。'),
('巴渥丹 · 饭局视频次日的解释'""")])
edit('publish.py',[
("('held',z.e,781,'再看空了怎么收','旧版教学展示回收动作','作者在瓶口动手，把已经瘪下来的材料取走。回看刘谦的画面，需要找到相对应的动作。')","('spent',z.e,829,'再看怎么把它拿走','作者把握在手中的蓝色残件摊开给镜头看','拉掉外套时，一只手握住瓶口。等这只手松开，指间就露出蓝色残件。这个细节在刘谦的录像里无法核实。')"),
("mapping={","""mapping={
 'ATLAS':(z.atlas,'Podcast Atlas 的摘要'),
 'QUESTION':(bv(z.luo,12223),'03:23:43 的第二次追问'),
 'LAYER':(z.sina_density,'一篇 2019 年的文章'),
 'ACS':(z.acs,'美国化学会做过的分层实验'),
 'PALETTE':(bv(z.m,718),'他建议的出场顺序'),
 'POWDER':(bv(z.m,436),'07:16　预先选好杯子'),
 'PICK':(bv(z.m,695),'11:35　抽到哪一种'),
 'PEN':(bv(z.m,772),'12:52　让人签名'),"""),
("part.update(\n CHAPTERS","part.update(\n LENGTH=stamp(idx['total']/30),\n CHAPTERS"),
("assert 0<=float(val)<642.1","assert 0<=float(val)<idx['total']/30")])
edit('page.html',[
('10:42</small>', '__LENGTH__</small>'),
('__INTERVIEWS__\n</div>', """__INTERVIEWS__
</div>
<p class="prose">只读__ATLAS__，容易以为白瓶是争议过后才升级出来的。听到__QUESTION__，刘谦明确说白瓶原本就准备上春晚。这个说法也和他 2019 年接受采访时的回答相符。<button class="aslink" data-watch="stage">直接听追问　↗</button></p>"""),
('<details class="inset"><summary>橙汁、换壶插曲',"""<details class="inset"><summary>“鸡尾酒分层”能单独解释白、红、白吗？</summary>
<p>__LAYER__转述了这个猜想，也提到了颜色切回的难题。可以先看__ACS__。将液体静置，仅靠密度差维持稳定分层，密度较小的一层在上，较大的一层在下。</p>
<p>现在假设瓶内只有一个敞开的空间，倒的时候能按自上而下的顺序逐层倒出。头尾两次白液完全相同，密度也相同。排出白、红、白三层，要同时满足两个条件。</p>
<div class="twomethods"><div><strong>上层白液能浮在红液上</strong><span>白液密度 ＜ 红液密度</span></div><div><strong>下层白液能留在红液下</strong><span>白液密度 ＞ 红液密度</span></div></div>
<p><strong>同一种白液无法同时满足这两个条件。</strong>录像只能分辨颜色，测不出密度。若把两种不同密度的液体调成同样的白色，或另加隔层、管路，这个推理就不能直接沿用。它只排除了上面的简单说法。</p></details>
<details class="inset"><summary>橙汁、换壶插曲"""),
('__REPLICA__\n</div>',"""__REPLICA__
</div>
<div class="pourplan">
<h3 class="med">五种效果，为什么只用了三段气球？</h3>
<p>这是复演者讲解的流程。前两杯共用一份浅色葡萄饮料，第二个杯子预放红色粉末。从第三杯开始，才依次放出气球里的三份液体。看__PALETTE__，最后一杯用深色，能盖住前面残留的颜色。</p>
<div class="recipe">
<div class="duo"><div class="rhead">一份浅色底液</div><div class="serve"><b style="--liquid:#e7d7a9"></b>① 原色</div><div class="serve"><b style="--liquid:#a34439"></b>② 杯中变红</div></div>
<div class="trio"><div class="rhead">三段各装一份</div><div class="serve"><b style="--liquid:#e6b85e"></b>③ 浅色饮料</div><div class="serve"><b style="--liquid:#fffcf3"></b>④ 乳白饮料</div><div class="serve"><b style="--liquid:#87523a"></b>⑤ 奶茶或咖啡</div></div>
</div>
<p class="pnote">颜色和杯量仅作顺序示意。<button class="aslink" data-watch="recipe">看片中对照　↗</button></p>
</div>
<details class="inset"><summary>为什么他还要让人抽签、在瓶上签名？</summary>
<div class="three deliberate">
<figure><img data-img="color" alt="作者举着预先放了色粉的杯子" loading="lazy"><figcaption>__POWDER__<br>两次都从同一份底液倒，选中预先处理的杯子才显出红色。</figcaption></figure>
<figure><img data-img="draw" alt="作者展示自己用的抽签袋" loading="lazy"><figcaption>__PICK__<br>他讲的是“强选”，也就是事先控制抽到的饮料名。13:10 展示推荐的抽签袋。</figcaption></figure>
<figure><img data-img="ink" alt="作者的字幕说明黑色签名可以遮挡" loading="lazy"><figcaption>__PEN__<br>他还提到，气球颜色鲜艳时，黑色签名有助于遮挡。仅凭刘谦巡演也有签名，不能反推他用了气球。</figcaption></figure>
</div>
<p>这些安排让作者能用较少的隔间呈现更多结果。它们依赖杯子、报出饮料名的顺序和手上的动作配合。影片里能核实他讲过什么、展示过什么，不能说透明样机连贯地完成了每一步。</p></details>"""),
("作者还谈到在杯中预放材料，以及用抽签组织选择。这些设计可能服务于他自己的节目。饭局里有直接喊单，红色离开瓶口时已清楚可见。两者并不等价。","<strong>把这套流程原封不动用在饭局上，第二杯就对不上。</strong>刘谦的红色在半空已经出现，接下来又倒出白色。朋友也直接喊单，没有看到抽签袋。"),
(r'</p>\n<p>白条段','</p>\n<p>白条段'),
('请以两份视频文件为准。','请以各版视频文件为准。'),
('原片 03:11 那句','原片 03:11 附近那句')])
