from pathlib import Path
d=Path('research/review')
def update(name,pairs):
 p=d/name;s=p.read_text()
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s)
update('page.html',[
 ('同一场饭局的三个版本','同一场饭局的四个版本'),
 ('右边可选 2019 年 8 月刘谦工作室上传的版本，或 3 月 9 日的转载。三份都是同一个机位。','右边有三份对照，可以选 8 月工作室版、3 月转载版，或 3 月专访里的腾讯视频版。四份都是同一个机位。'),
 ('<option value="early">3 月转载版</option>','<option value="early">3 月转载版</option><option value="qq">3 月腾讯版</option>'),
 ('00:57.37　红色液流','00:57.33　红色液流'),
 ('6,732 个时刻的灰度相关性中位数约 0.9688。三个典型时刻相差约 0.5 秒。','该版两侧裁切略多。根据固定背景和人物特征对齐画幅，在相近时刻找相似画面，并让匹配到的帧顺序始终向前或停留。6,732 个时刻中，4,624 个相差 14 帧，约 0.47 秒。这一版匹配区域的灰度相关性中位数约 0.9812。'),
 ('这三处动作都能在同一机位的其他版本里找到。','<button class="aslink" data-focus="strip" data-ed="qq">将逐帧对照切到腾讯版　↗</button>　这三处动作都能在同一机位的其他版本里找到。'),
 ('六年后，罗永浩当面问了三次。','六年后，罗永浩也追问了这个瓶子。')])
update('note.js',[
 ("const desc=$('edition').value==='early'?description.replace('右边的工作室版','右边的转载版').replace('工作室版中','转载版中').replace('工作室版 01:08.19。','') : description;", """let desc=description;
 if($('edition').value!=='studio'){
   desc=desc.replace('在右边的工作室版看杯子中间偏右。','看杯子中间偏右。').replace('工作室版中，','工作室版中，');
   if(atKey&&mode==='pearl'&&current===5068)desc='请切到工作室版核验最早的小点。右图当前版本的压缩和反光会影响辨认。';
   if(atKey&&mode==='red'&&current===1946)desc='切到工作室版 01:08.19 最容易看到暗红。其他版本很容易把杯沿的颜色看成液流。';
 }"""),
 (".replace('工作室版中，','工作室版中，')",""),
 ("const [src,early,studio]=seq.data[i],isStudio=$('edition').value==='studio',b=isStudio?studio:early;", """const [src,early,studio,qq]=seq.data[i],ed=$('edition').value,isStudio=ed==='studio',b={studio,early,qq}[ed];"""),
 ("const rightT=isStudio?seq.stime[b]:b/25;", "const rightT=isStudio?seq.stime[b]:b/(ed==='qq'?30:25);"),
 ("mode+(isStudio?'s':'b')+b","mode+ed+b"),
 ("(isStudio?seq.studio:seq.early)[b]", "seq[ed][b]"),
 ("isStudio?'工作室版　23.976 帧 / 秒':'3 月转载　25 帧 / 秒'","isStudio?'工作室版　23.976 帧 / 秒':ed==='qq'?'腾讯版　30 帧 / 秒':'3 月转载　25 帧 / 秒'"),
 ("$('checkSrc').href='https://www.bilibili.com/video/'","$('checkSrc').textContent=ed==='qq'?'专访内嵌视频 ↗':'在线核对右图 ↗';$('checkSrc').href=ed==='qq'?'https://v.qq.com/x/page/b08476xveyi.html':'https://www.bilibili.com/video/'"),
 ("$('edition').value='studio';$('zoom')","$('edition').value=b.dataset.ed||'studio';$('zoom')")])
update('sources.py',[('00:57.37 见红色','00:57.33 见红色')])
update('publish.py',[
 ("readjson('dual","readjson('quad"),
 ("for group in ['strip','pearl','red']:","tencent=np.loadtxt('research/checks/qq-synchronous.csv',delimiter=',',skiprows=1)\nfor group in ['strip','pearl','red']:"),
 ("for i,(_,v,u)in enumerate(seq['data']):","for i,(_,v,u,n)in enumerate(seq['data']):\n  assert int(tencent[seq['first']+i,2])==n and str(n) in seq['qq']")])
update('checkpage.cjs',[
 ("await wait('#tb','03:26.64');await p.selectOption('#edition','studio');","await wait('#tb','03:26.64');await p.selectOption('#edition','qq');await wait('#tb','03:26.57');await shot('tencent','.modebar',81);await p.selectOption('#edition','studio');"),
 ("await shot('pearl','.modebar',82);","await shot('pearl','.modebar',82);await p.selectOption('#edition','qq');await wait('#tb','02:49.40');await p.selectOption('#edition','studio');await wait('#tb','02:56.68');"),
 ("await shot('refill','.modebar',82);","await shot('refill','.modebar',82);await p.selectOption('#edition','qq');await wait('#tb','01:05.37');await p.selectOption('#edition','studio');await wait('#tb','01:08.19');")])

