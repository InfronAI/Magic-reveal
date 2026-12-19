from pathlib import Path
d=Path('research/review')
def edit(filename,reps):
 p=d/filename
 s=p.read_text()
 for old,new in reps:
  if old not in s:
   assert new in s,old
   continue
  s=s.replace(old,new)
 p.write_text(s)
edit("sources.py",[
("old='BV1ub411i79w'", "old='BV1ub411i79w'\nstudio='BV1Y4411z7wW'\ncarton='BV1RBYkeXEbp'"),
("('同日另一份转载", """('谦君一法刘谦工作室 · 2019 年 8 月',bv(studio),'页面题名《刘谦自黑VLOG最新现场魔术表演》，分段名《火锅魔壶logo版》。末段同一动作约慢 9 秒多，撕开后的白条见 03:34。对照时按画面匹配。'),
('同日另一份转载"""),
("('魔幻诗人 · 2025","""('魔幻诗人 · 2024 年纸盒表演',bv(carton,17),'标题叫“魔瓶”，画面中拿的却是纸盒。约 00:54 拆开纸盒。评论区讨论了能否倒回上一种饮料，不能把这个回答视作白瓶的结论。'),
('魔幻诗人 · 2025""")])
edit('page.html',[
('还缺一件关键证据。哪一份实物或制作记录，能把其中一种做法和饭桌上的白瓶对应起来？','目前没有实物或制作记录，能把其中一种做法和饭桌上的白瓶对应起来。'),
('02　／　同一画面的两个版本','02　／　同一场饭局的三个版本'),
('左边是你给的原片，右边是 2019 年 3 月 9 日的转载。点下方的时刻，或拖动进度条。两边来自同一机位，右边默认只提亮暗部。没有补帧，也没有用生成画面填补遮挡。','左边是你给的原片。右边可选 2019 年 8 月刘谦工作室上传的版本，或 3 月 9 日的转载。三份都是同一个机位。点选关注的时刻，再用方向键前后看。没有补帧，也没有用生成画面填补遮挡。'),
('>杯里的深色点</button></div>', '''>奶茶杯</button><button id="redTab" aria-pressed="false">红杯续杯</button></div>'''),
('<div class="checks"><label><input id="lamp"', '''<div class="checks"><select id="edition" aria-label="选择右侧对照版本"><option value="studio">8 月工作室版</option><option value="early">3 月转载版</option></select><label><input id="lamp"'''),
('aria-label="2019 年转载对应帧"></canvas><figcaption><span>2019 转载　25 帧 / 秒</span>','aria-label="右图对应帧"></canvas><figcaption><span id="editionLabel">工作室版　23.976 帧 / 秒</span>'),
('原片和转载的时间零点不同，右侧时间显示对应帧本身的读数。','两版速度可能不同，右图显示对应视频本身的时间。<a id="checkSrc" target="_blank" rel="noopener" href="https://www.bilibili.com/video/BV1Y4411z7wW/?t=214">在线核对右图 ↗</a>'),
('第四次瓶口几乎贴着杯沿，很难再独立判断液流颜色。这一杯只标为“颜色不明”。','第四次是在已有红液的杯子里续杯。你给的原片中，瓶口几乎贴住杯沿。换到工作室版，才更容易分辨这里的一小段暗红色。'),
('<div class="five">__POURS__</div>', '''<div class="five">__POURS__</div>
<details class="inset"><summary>第四次经过杯沿的是什么颜色？</summary>
<p>先看__STUDIORED__。右手拿白瓶，另一只手一直举着先前那杯红液。看杯中液面与杯底的距离，再看瓶口下缘。01:07.94 到 01:08.19 之间，短短一股暗红色和杯沿重叠。灌入后红色液面升高了。这里可以确认是续杯，对颜色的判断没有第一次红色出水那么清楚。</p>
<div class="four">
<figure><img loading="lazy" data-img="refill0" alt="杯底已有红液"><figcaption>01:06.32　已有红液</figcaption></figure>
<figure><img loading="lazy" data-img="refill1" alt="红色与杯沿相叠"><figcaption>01:07.94　瓶口很近</figcaption></figure>
<figure><img loading="lazy" data-img="refill2" alt="暗红液流"><figcaption>01:08.19　一小段暗红色</figcaption></figure>
<figure><img loading="lazy" data-img="refill3" alt="杯里的液面升高"><figcaption>01:08.74　液面已升高</figcaption></figure></div>
<p><button class="aslink" data-focus="red">对照原片逐帧看这次续杯　↗</button>　颜色和液位还无法证明两次倒出的红液来自同一个容器。</p></details>
<details class="inset"><summary>工作室版里，奶茶的深色点能看多早？</summary>
<p>在__STUDIOPEARL__里，02:56.68 的液面下已经有一个明显的深色点。到 02:56.80，靠近杯底还能看到两个点。它们在杯中出现和移动，比在你给的版本里好辨认。这里没有清楚地拍到颗粒穿过瓶口的一瞬。</p>
<div class="four">
<figure><img loading="lazy" data-img="pearlx0" alt="奶茶浅色液流"><figcaption>02:56.22　浅色液流</figcaption></figure>
<figure><img loading="lazy" data-img="pearlx1" alt="杯内液面以下出现暗点"><figcaption>02:56.68　右侧靠上</figcaption></figure>
<figure><img loading="lazy" data-img="pearlx2" alt="有两个暗点接近底部"><figcaption>02:56.80　接近杯底</figcaption></figure>
<figure><img loading="lazy" data-img="pearlx3" alt="杯内能辨认多枚深色点"><figcaption>02:57.68　数量增多</figcaption></figure>
</div><p><button class="aslink" data-focus="pearl">看原片同一刻的深色点　↗</button>　能辨认的时刻和实际落入的时刻，可能有时间差。</p></details>'''),
('两段分开发表的表演不能合并成一条完整的验证记录。</p></details>', '''两段分开发表的表演不能合并成一条完整的验证记录。</p>
<div class="two pairs carton"><figure><img data-img="box1" alt="纸盒倒出深色液体" loading="lazy"><figcaption>__CARTON__　虽然也叫《魔瓶》，表演时用的是纸盒。</figcaption></figure><figure><img data-img="box2" alt="打开纸盒" loading="lazy"><figcaption>00:54 起，这只纸盒能直接拆开。玻璃花瓶的收尾条件完全不同。</figcaption></figure></div></details>'''),
('白条段采用绝对帧索引 5964–6255，奶茶段用 5053–5112，均从零计数。','另查到__STUDIO__，全长约 236.5 秒。可取得的版本是 852 × 480、每秒约 23.976 帧。比对原片 00:06 至 03:44，原片每经过一秒，工作室版约前进 25 帧。它播放这些帧要约 1.043 秒，差距会逐渐拉大。片头有标识叠加，片尾有“谢谢观赏”。没有找到额外拆解镜头。三份影像来自同一机位，压缩、亮度和时间读数有差异，不能算三个独立视角。</p>\\n<p>白条段采用绝对帧索引 5964–6255，奶茶段用 5053–5112，红杯段用 1878–1979，均从零计数。按相近画面配对，同一帧可能被多次选中，也可能有帧被跳过。'),
('页面内的逐帧图、原声片段和示意可离线使用。','页面内的逐帧图、访谈原声片段和示意可离线使用。饭局、访谈及发言片段保留原声，调查片讲解使用普通话合成旁白。')])
edit("publish.py",[
('controls preload="none"', 'controls preload="metadata"'),
("('01:04.40','颜色不明')","('01:04.40','给红杯续杯')"),
("mapping={","""mapping={
 'STUDIORED':(bv(z.studio,66),'工作室版 01:06 起的画面'),
 'STUDIOPEARL':(bv(z.studio,176),'工作室版 02:56 起的画面'),
 'STUDIO':(bv(z.studio),'谦君一法刘谦工作室于 2019 年 8 月 28 日上传的一版'),
 'CARTON':(bv(z.carton,30),'魔幻诗人 2024 年的表演'),"""),
("p=readjson('new')","p=readjson('enhanced')"),
("strip=readjson('strip'),pearl=readjson('pearl')","strip=readjson('dualstrip'),pearl=readjson('dualpearl'),red=readjson('dualred')"),
("for group in ['strip','pearl']:","""stud=np.loadtxt('research/checks/studio-alignment.csv',delimiter=',',skiprows=1)
for group in ['strip','pearl','red']:"""),
("for i,(_,v)in enumerate(seq['data']):","""for i,(_,v,u)in enumerate(seq['data']):
  assert int(stud[seq['first']+i,2])==u and str(u) in seq['studio']""")])
