from pathlib import Path
d=Path('research/review')
def change(n,p):
 f=d/n;text=f.read_text()
 for a,b in p:
  assert a in text,a
  text=text.replace(a,b)
 f.write_text(text)
change('note.js',[
 ("[5068,'先看液流','瓶口贴近杯沿，有浅色液流。杯子后侧和手指有重叠，杯底一带尚难分清。',.462,.287,.191,.2],", """[5054,'先看浅色液流','瓶口下方已有浅色液流。杯子后侧和手指有重叠。',.462,.287,.191,.2],
 [5068,'液面下有一点','在右边的工作室版看杯子中间偏右。浅色液面下，能辨认出一个深色点。',.544,.564,.147,.114],"""),
 ("[5074,'下半杯的暗影','杯中的浅色区域里能看见微弱的暗影。关闭标记连续前后走几帧，别把压缩噪点当成颗粒。',.503,.575,.251,.207],","[5071,'杯底附近有两点','工作室版中，深色点靠近杯底。两个视频的亮度与压缩程度不同，左边可能看不清。',.493,.663,.234,.13],"),
 ("[5081,'深色点变清楚'", "[5081,'原片也能看清'"),
 ("[5105,'随杯一起移动','随着杯子向画面左侧移动，深色点仍在杯内。这个角度看不见瓶内的释放方式。',.434,.594,.248,.225]","""[5105,'随杯一起移动','随着杯子向画面左侧移动，深色点仍在杯内。这个角度看不见瓶内的释放方式。',.434,.594,.248,.225]
 ],
 red:[
 [1898,'先看红杯液面','给桌上的白杯加过以后，手里这杯红液的液面还很低。',.245,.418,.163,.157],
 [1911,'瓶口接近杯沿','瓶口现在离透明杯子的边缘很近，两个轮廓即将重叠。',.26,.276,.163,.111],
 [1924,'两边轮廓重叠','这段很难把液流和杯沿单独分开。观察杯中红色区域的高度变化。',.338,.338,.176,.113],
 [1936,'有一小段暗红','对照右图，瓶口下缘有一小段偏红的液流。液面在升高。',.493,.376,.172,.116],
 [1946,'暗红色更显眼','工作室版 01:08.19。暗红色在瓶口下缘连到杯沿。跟第一次的长液流比，这一段很短。',.589,.315,.153,.104],
 [1961,'再看红杯液面','杯里红色区域明显变高。能确定这次给红杯续了杯，不能确定两次红液出自同一格。',.575,.366,.246,.249]"""),
 ("const [src,b]=seq.data[i],names=[mode+'a'+current,mode+'b'+b];","""const [src,early,studio]=seq.data[i],isStudio=$('edition').value==='studio',b=isStudio?studio:early;
 const rightT=isStudio?seq.stime[b]:b/25;
 const names=[mode+'a'+current,mode+(isStudio?'s':'b')+b];"""),
 ("getImage(names[1],seq.early[b])","getImage(names[1],(isStudio?seq.studio:seq.early)[b])"),
 ("$('tb').textContent=clock(b/25);","""$('tb').textContent=clock(rightT);
 $('editionLabel').textContent=isStudio?'工作室版　23.976 帧 / 秒':'3 月转载　25 帧 / 秒';
 $('checkSrc').href='https://www.bilibili.com/video/'+(isStudio?'BV1Y4411z7wW':'BV1ub411i79w')+'/?t='+Math.floor(rightT);"""),
 ("$('peelTab').setAttribute('aria-pressed',String(k==='strip'));","""$('redTab').setAttribute('aria-pressed',String(k==='red'));$('peelTab').setAttribute('aria-pressed',String(k==='strip'));"""),
 ("jump(k==='strip'?6153:5081)", "jump(k==='strip'?6153:(k==='pearl'?5068:1946))"),
 ("$('peelTab').onclick=", """$('edition').onchange=()=>{stop(false);render()};
$('redTab').onclick=()=>changeMode('red');
$$('[data-focus]').forEach(b=>b.onclick=()=>{
 $('edition').value='studio';$('zoom').checked=false;$('lamp').checked=false;changeMode(b.dataset.focus);
 document.querySelector('.modebar').scrollIntoView({block:'start'})
});
$('peelTab').onclick="""),
 ("if(e.target.matches('audio,video,textarea,select,input:not(#scrub):not([type=checkbox])'))","if(e.target.matches('audio,video,textarea,select,input:not(#scrub):not([type=checkbox])'))"),
 ("(yes?52:0)", "(yes?(i?-52:52):0)"),
 ("if($('frameTail').textContent!==description)$('frameTail').textContent=description;","""const desc=$('edition').value==='early'?description.replace('右边的工作室版','右边的转载版').replace('工作室版中','转载版中').replace('工作室版 01:08.19。','') : description;
 if($('frameTail').textContent!==desc)$('frameTail').textContent=desc;""")])
change('checkpage.cjs',[
 ("await wait('#tb','03:26.64');","await wait('#tb','03:35.42');await p.selectOption('#edition','early');await wait('#tb','03:26.64');await p.selectOption('#edition','studio');await wait('#tb','03:35.42');"),
 ("await wait('#frm','帧 5081');await wait('#ta','02:49.37');","await wait('#frm','帧 5068');await wait('#ta','02:48.93');await wait('#tb','02:56.68');"),
 ("await clk('#peelTab');await wait('#frm','帧 6153');","""await clk('#redTab');await wait('#frm','帧 1946');await wait('#tb','01:08.19');await shot('refill','.modebar',82);
 await clk('#peelTab');await wait('#frm','帧 6153');"""),
 ("equal(await p.locator('.srcrow:visible').count(),50)", "equal(await p.locator('.srcrow:visible').count(),await p.locator('.srcrow').count())")])
change('page.html',[('右手拿白瓶，另一只手一直举着先前那杯红液。','一只手拿白瓶，另一只手一直举着先前那杯红液。')])

