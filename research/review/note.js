'use strict';
const $=s=>document.getElementById(s);
const $$=s=>Array.from(document.querySelectorAll(s));
const pad=s=>String(s).padStart(2,'0');
function clock(sec){let n=Math.round(sec*100);return pad(Math.floor(n/6000))+':'+pad(Math.floor(n/100)%60)+'.'+pad(n%100)}
const limit=(v,min,max)=>Math.min(max,Math.max(min,v));
const webp=src=>'data:image/webp;base64,'+src;
$$('img[data-img]').forEach(im=>{im.src=webp(db.photos[im.dataset.img])});
const steps={
 strip:[
 [6008,'瓶口的暗缝','手往下拉，深色窄缝出现在白色边缘。仅凭暗色，看不出它是什么材质。',.469,.52,.113,.112],
 [6028,'手捏住窄白边','看指尖与白色瓶身之间。白边斜上方露出一截细线状轮廓，白套的主体还没剥开。',.488,.687,.095,.11],
 [6063,'先看这个弯头','白套还裹在瓶身上。弯头下方有一截朝右下方斜出的白条，上方有很淡的一条线。再点 03:26.07 比较。',.464,.817,.097,.161],
 [6075,'下方已有白条','白套还包着瓶子。看黑衣下缘，一道白条已经垂下来。往前后各走几帧，比横穿腰间的白边更容易辨认。',.405,.922,.098,.149],
 [6124,'透明瓶露出来','上方是已经露出的瓶身。留意还没有被手攥紧的白套下缘，旁边又能看见一小段白色。',.438,.699,.115,.073],
 [6153,'白条横在半空','白条和手里的一团白套之间，露出一块黑色背景。看得见间隙，还不能确定白条的两端接在哪里。',.397,.544,.212,.107],
 [6182,'上方有细线状轮廓','顺着弯头往上看。暗背景上有很淡的一段线，视线再往上就受遮挡。提亮暗部只能帮助辨认轮廓。',.52,.602,.104,.153],
 [6229,'手回到瓶底','这只手移向透明瓶底，白条垂在下面。继续向后拖，观察手指接触的位置。画面没有拍到内部部件。',.536,.616,.16,.145]
 ],
 pearl:[
 [5054,'先看浅色液流','瓶口下方已有浅色液流。杯子后侧和手指有重叠。',.462,.287,.191,.2],
 [5068,'液面下有一点','在右边的工作室版看杯子中间偏右。浅色液面下，能辨认出一个深色点。',.544,.564,.147,.114],
 [5071,'杯底附近有两点','工作室版中，深色点靠近杯底。两个视频的亮度与压缩程度不同，左边可能看不清。',.493,.663,.234,.13],
 [5081,'原片也能看清','浅色背景上出现清楚的深色点。这里标的是容易辨认的时刻，不能把它当成颗粒第一次进入杯口的时刻。',.486,.656,.235,.148],
 [5096,'能分开数出几点','杯子下半部有几个分散的深色点。注意上方杯沿受瓶口和手指遮挡。',.444,.601,.237,.214],
 [5105,'随杯一起移动','随着杯子向画面左侧移动，深色点仍在杯内。这个角度看不见瓶内的释放方式。',.434,.594,.248,.225]
 ],
 red:[
 [1898,'先看红杯液面','给桌上的白杯加过以后，手里这杯红液的液面还很低。',.245,.418,.163,.157],
 [1911,'瓶口接近杯沿','瓶口现在离透明杯子的边缘很近，两个轮廓即将重叠。',.26,.276,.163,.111],
 [1924,'两边轮廓重叠','这段很难把液流和杯沿单独分开。观察杯中红色区域的高度变化。',.338,.338,.176,.113],
 [1936,'有一小段暗红','对照右图，瓶口下缘有一小段偏红的液流。液面在升高。',.493,.376,.172,.116],
 [1946,'暗红色更显眼','工作室版 01:08.19。暗红色在瓶口下缘连到杯沿。跟第一次的长液流比，这一段很短。',.589,.315,.153,.104],
 [1961,'再看红杯液面','杯里红色区域明显变高。能确定这次给红杯续了杯，不能确定两次红液出自同一格。',.575,.366,.246,.249]
 ]
};
const canv=[$('va'),$('vb')];
const contexts=canv.map(c=>c.getContext('2d',{willReadFrequently:true,alpha:false}));
const gamma=Uint8Array.from({length:256},(_,v)=>Math.round(255*Math.pow(v/255,1/2.05)));
const cache=new Map();
function getImage(key,data){
 if(cache.has(key))return cache.get(key);
 const im=new Image(); im.src=webp(data);
 const promise=im.decode().then(()=>im);
 cache.set(key,promise);
 if(cache.size>40)cache.delete(cache.keys().next().value);
 return promise;
}
let mode='strip',current=6153,serial=0,loop=0,focus=null,view=null;
function marker(ctx,x,y,w,h){
 const t=limit(Math.min(w,h)*.32,10,21);
 ctx.save();ctx.beginPath();
 for(const dx of [-1,1])for(const dy of [-1,1]){
   const a=x+dx*w/2,b=y+dy*h/2;
   ctx.moveTo(a-dx*t,b);ctx.lineTo(a,b);ctx.lineTo(a,b-dy*t);
 }
 ctx.lineJoin='round';ctx.strokeStyle='rgba(14,24,29,.78)';ctx.lineWidth=7;ctx.stroke();
 ctx.strokeStyle='#ffd06e';ctx.lineWidth=4;ctx.stroke();ctx.restore()
}
function nearby(n){
 return steps[mode].reduce((acc,s)=>Math.abs(n-s[0])<Math.abs(n-acc[0])?s:acc);
}
function selection(){
 const nearest=nearby(current),atKey=nearest[0]===current;
 const x=atKey?nearest[1]:'逐帧观察',description=atKey?nearest[2]:'标记仅在指定帧出现。点击「'+nearest[1]+'」回到最近的观察点。';
 if($('frameName').textContent!==x)$('frameName').textContent=x;
 let desc=description;
 if($('edition').value!=='studio'){
   desc=desc.replace('在右边的工作室版看杯子中间偏右。','看杯子中间偏右。');
   if(atKey&&mode==='pearl'&&current===5068)desc='请切到工作室版核验最早的小点。右图当前版本的压缩和反光会影响辨认。';
   if(atKey&&mode==='red'&&current===1946)desc='切到工作室版 01:08.19 最容易看到暗红。其他版本很容易把杯沿的颜色看成液流。';
 }
 if($('frameTail').textContent!==desc)$('frameTail').textContent=desc;
 $$('#marks button').forEach(b=>{
  const selected=+b.dataset.frame===current;
  b.classList.toggle('active',selected);b.setAttribute('aria-pressed',String(selected))
 });
 $('prev').disabled=current===db[mode].first;$('next').disabled=current===db[mode].first+db[mode].data.length-1;
}
async function render(){
 const n=++serial,seq=db[mode],i=current-seq.first;
 const [src,early,studio,qq]=seq.data[i],ed=$('edition').value,isStudio=ed==='studio',b={studio,early,qq}[ed];
 const rightT=isStudio?seq.stime[b]:b/(ed==='qq'?30:25);
 const names=[mode+'a'+current,mode+ed+b];
 $('scrub').value=i;$('scrub').setAttribute('aria-valuetext','原片 '+clock(current/30));
 const nearest=nearby(current),s=nearest[0]===current?nearest:null;
 let pics;
 try{pics=await Promise.all([getImage(names[0],src),getImage(names[1],seq[ed][b])])}
 catch(e){if(n===serial)$('frameName').textContent='此浏览器无法读取 WebP 局部图片。';return}
 if(n!==serial)return;
 $('ta').textContent=clock(current/30);$('tb').textContent=clock(rightT);
 $('editionLabel').textContent=isStudio?'工作室版　23.976 帧 / 秒':ed==='qq'?'腾讯版　30 帧 / 秒':'3 月转载　25 帧 / 秒';
 $('checkSrc').textContent=ed==='qq'?'专访内嵌视频 ↗':'在线核对右图 ↗';$('checkSrc').href=ed==='qq'?'https://v.qq.com/x/page/b08476xveyi.html':'https://www.bilibili.com/video/'+(isStudio?'BV1Y4411z7wW':'BV1ub411i79w')+'/?t='+Math.floor(rightT);$('frm').textContent='帧 '+current;
 if(!loop)selection();
 const z=$('zoom').checked?2:1, factor=1/z;
 const cx=focus?focus.x:nearest[3],cy=focus?focus.y:nearest[4];
 const x0=limit(cx-factor/2,0,1-factor),y0=limit(cy-factor/2,0,1-factor);
 view={x0,y0,factor};
 document.querySelector('.twin').classList.toggle('zoomed',z>1);
 for(let q=0;q<2;q++){
  const el=canv[q],ctx=contexts[q],im=pics[q],w=el.width,h=el.height;
  ctx.drawImage(im,x0*im.width,y0*im.height,factor*im.width,factor*im.height,0,0,w,h);
  if(q===1&&$('lamp').checked){
    const patch=ctx.getImageData(0,0,w,h),a=patch.data;
    for(let j=0;j<a.length;j+=4){a[j]=gamma[a[j]];a[j+1]=gamma[a[j+1]];a[j+2]=gamma[a[j+2]]}
    ctx.putImageData(patch,0,0)
  }
  if(s&&$('track').checked&&!loop)marker(ctx,(s[3]-x0)*w*z,(s[4]-y0)*h*z,s[5]*w*z,s[6]*h*z)
 }
}
function stop(repaint=true){
 if(!loop)return;clearInterval(loop);loop=0;$('slow').textContent='▶ 慢放';$('slow').setAttribute('aria-pressed','false');
 if(repaint)render()
}
function jump(f,reset=true){
 stop(false);if(reset)focus=null;
 const seq=db[mode];current=limit(f,seq.first,seq.first+seq.data.length-1);render()
}
function changeMode(k){
 stop(false);mode=k;const seq=db[k];
 $('redTab').setAttribute('aria-pressed',String(k==='red'));$('peelTab').setAttribute('aria-pressed',String(k==='strip'));$('pearlTab').setAttribute('aria-pressed',String(k==='pearl'));
 $('scrub').max=seq.data.length-1;
 for(const v of canv){
  v.width=seq.w;v.height=seq.h;v.style.aspectRatio=seq.w+'/'+seq.h;
 }
 $('marks').replaceChildren();
 for(const s of steps[k]){
   const b=document.createElement('button');b.dataset.frame=s[0];
   const t=document.createElement('span');t.textContent=clock(s[0]/30);b.append(t,document.createTextNode(s[1]));
   b.onclick=()=>jump(s[0]);$('marks').append(b)
 }
 jump(k==='strip'?6153:(k==='pearl'?5068:1946))
}
$('edition').onchange=()=>{stop(false);render()};
$('redTab').onclick=()=>changeMode('red');
$$('[data-inspect]').forEach(b=>b.onclick=()=>{
 $('edition').value='studio';$('zoom').checked=false;$('lamp').checked=true;$('track').checked=true;
 changeMode('strip');jump(Number(b.dataset.inspect));document.querySelector('#trace .modebar').scrollIntoView({block:'start'})
});
$$('[data-focus]').forEach(b=>b.onclick=()=>{
 $('edition').value=b.dataset.ed||'studio';$('zoom').checked=false;$('lamp').checked=false;changeMode(b.dataset.focus);
 document.querySelector('.modebar').scrollIntoView({block:'start'})
});
$('peelTab').onclick=()=>changeMode('strip');$('pearlTab').onclick=()=>changeMode('pearl');
$('lamp').onchange=$('track').onchange=render;
$('zoom').onchange=()=>{focus=null;render()};
$('scrub').oninput=()=>jump(db[mode].first+Number($('scrub').value),false);
$('prev').onclick=()=>jump(current-1,false);$('next').onclick=()=>jump(current+1,false);
$('slow').onclick=()=>{
 if(loop){stop();return}
 const seq=db[mode];
 $('slow').textContent='Ⅱ 暂停';$('slow').setAttribute('aria-pressed','true');
 $('frameName').textContent='慢放中';$('frameTail').textContent='暂停后可以逐帧查看。慢放时隐藏标记，便于观察物件原来的轮廓。';
 $$('#marks button').forEach(b=>{b.classList.remove('active');b.setAttribute('aria-pressed','false')});
 $('prev').disabled=$('next').disabled=false;
 if($('zoom').checked&&!focus)focus={x:view.x0+.25,y:view.y0+.25};
 loop=setInterval(()=>{current=seq.first+(current-seq.first+1)%seq.data.length;render()},1000/7.5)
};
for(const item of canv){
 function cell(e){
  const box=item.getBoundingClientRect(),k=Math.min(box.width/item.width,box.height/item.height);
  return {x:limit((e.clientX-box.x-box.width/2)/(item.width*k)+.5,0,1),y:limit((e.clientY-box.y-box.height/2)/(item.height*k)+.5,0,1)}
 }
 item.addEventListener('click',e=>{
  const p=cell(e);
  if($('zoom').checked&&view&&e.pointerType!=='mouse')focus={x:view.x0+p.x*view.factor,y:view.y0+p.y*view.factor};
  else focus=p;
  $('zoom').checked=true;stop(false);render()
 });
 let raf=0;
 item.addEventListener('pointermove',e=>{
  if(e.pointerType!=='mouse'||!$('zoom').checked||loop)return;
  focus=cell(e);
  if(!raf)raf=requestAnimationFrame(()=>{raf=0;render()})
 });
}
document.addEventListener('keydown',e=>{
 if(!['ArrowLeft','ArrowRight'].includes(e.key)||e.altKey||e.ctrlKey||e.metaKey||$('player').open)return;
 if(e.target.matches('audio,video,textarea,select,input:not(#scrub):not([type=checkbox])'))return;
 const rect=$('va').getBoundingClientRect();
 if(rect.top>=window.innerHeight-55||rect.bottom<=96)return;
 e.preventDefault();jump(current+(e.key==='ArrowLeft'?-1:1),false)
});
document.addEventListener('visibilitychange',()=>{if(document.hidden)stop()});
if('IntersectionObserver'in window)new IntersectionObserver(events=>{if(!events[0].isIntersecting)stop()}).observe($('trace'));
changeMode('strip');

const opened=[false,false], recipes=[[],[1,2,1,2,1],[1,2,2,1,1]];
let routine=0,progressCups=0,currentFill=0;
const colours=['','蓝','黄','绿'];
function choosePractice(v){
 routine=v;progressCups=0;currentFill=0;
 opened.fill(false);
 $$('[data-practice]').forEach(b=>b.setAttribute('aria-pressed',String(+b.dataset.practice===v)));
 $('runpractice').hidden=v===0;
 const targets=$('targets');targets.replaceChildren();
 for(const [i,c] of recipes[v].entries()){
  const t=document.createElement('span');t.setAttribute('role','listitem');t.dataset.ink=c;
  t.innerHTML='<b>'+colours[c]+'</b><small>'+(i+1)+'</small>';targets.append(t)
 }
 if(!v)$('runfeedback').textContent='蓝水代替白色，黄水代替红色。选“按原顺序”，再试试临时改点。';
 vents()
}
function recordFill(j){
 if(!routine)return j;
 const todo=recipes[routine],note=$('runfeedback'),step=$('runstep');
 const need=todo[progressCups];
 currentFill|=j;
 let notice='';
 if(j===0&&currentFill&&need){
  if(currentFill===need){progressCups++;notice='已接好'+colours[currentFill]+'水。'}
  else if(currentFill===3)notice='两种水流进同一杯，混成了绿色。换一个空杯重试。';
  else notice='刚才接的是'+colours[currentFill]+'水。换一个空杯重试。';
  currentFill=0
 }
 if(progressCups===todo.length){
  step.textContent='完成五次';
  note.textContent=routine===1?'五次交替都做到了。预先排好蓝、黄、蓝、黄、蓝也能得到同样的结果。试试“第三次改点”。':'第三次临时改要黄水，后面两次再要蓝水。两路能应对。若只按原定的五份依次释放，第三次就会倒出蓝水。';
  $('toggle0').disabled=$('toggle1').disabled=$('restart').disabled=true
 }else{
  step.textContent='第 '+(progressCups+1)+' 次，接'+colours[todo[progressCups]]+'水';
  if(currentFill===3)note.textContent='这杯已经混色。点“都封住”换杯，重试这一次。';
  else if(currentFill)note.textContent=(currentFill===need?'颜色对了！':'颜色不对。')+'点“都封住”，等尾滴停下，再换杯。';
  else note.textContent=notice+(progressCups===0?'只开一个气孔，接好后点“都封住”。':routine===2&&progressCups===2?'临时改点，再来一次黄水。':'换好空杯，再开一个孔。');
 }
 [...$('targets').children].forEach((el,i)=>{
  const finished=i<progressCups;
  el.className=finished?'caught':i===progressCups?'needed':'';
  el.setAttribute('aria-label','第'+(i+1)+'次，'+colours[todo[i]]+'水'+(finished?'，已接好':i===progressCups?'，当前':''));
  el.lastChild.textContent=finished?'✓':String(i+1)
 });
 return currentFill
}
function vents(){
 $('toggle0').disabled=$('toggle1').disabled=$('restart').disabled=false;
 for(let i=0;i<2;i++){
  const yes=opened[i],name=i?'右':'左';
  $('toggle'+i).setAttribute('aria-pressed',String(yes));
  $('toggle'+i).textContent=(yes?'封':'开')+name+'孔';
  $('shaft'+i).style.transform='translateX('+(yes?(i?-52:52):0)+'px)';
  $('tag'+i).textContent=yes?'已打开':'已封住';
  $('drop'+i).style.visibility=$('air'+i).style.visibility=yes?'visible':'hidden'
 }
 const j=Number(opened[0])+2*Number(opened[1]);
 const level=recordFill(j);
 $('liquid').style.visibility=level?'visible':'hidden';
 $('liquid').setAttribute('fill',['transparent','#518ed3','#edbf52','#459d79'][level]);
 $('outcome').textContent=[
  '两个气孔都堵上。少量水流出后，压差会阻止水继续流出。',
  '左边补气，蓝水流出。右边没有空气补入，黄水留在瓶里。',
  '右边补气，黄水流出。左边的蓝水被留住了。',
  '两边都补气，两股水一起流进杯里。蓝色和黄色混成绿色。'
 ][j]
}
[0,1].forEach(i=>$('toggle'+i).onclick=()=>{opened[i]=!opened[i];vents()});
$('restart').onclick=()=>{opened.fill(false);vents()};vents();
$$('[data-practice]').forEach(b=>b.onclick=()=>choosePractice(+b.dataset.practice));
$('again').onclick=()=>choosePractice(routine);
function volume(){
 const n=Number($('thick').value),vol=Math.PI*20*((4+n/10)**2-16);
 $('millis').textContent=n.toFixed(1)+' mm';$('milliliters').textContent=Math.round(vol)+' 毫升';
 $('sizefill').style.width=Math.min(100,vol/10)+'%';
 $('thick').setAttribute('aria-valuetext',n.toFixed(1)+' 毫米，理论容量 '+Math.round(vol)+' 毫升')
}
$('thick').oninput=volume;volume();

const groups=$$('.srcgroup'),rows=$$('.srcrow');
const fold=()=>{$('allopen').textContent=groups.some(el=>!el.hidden&&!el.open)?'全部展开':'全部收起'};
const normalize=s=>s.toLocaleLowerCase().normalize('NFKC').trim();
function lookup(){
 let n=0,terms=normalize($('filter').value).split(/\s+/).filter(Boolean);
 groups.forEach(g=>{
   const head=g.querySelector('summary').firstChild.nodeValue;
   let count=0;
   g.querySelectorAll('.srcrow').forEach(el=>{
     const hay=normalize(head+' '+el.textContent+' '+el.querySelector('a').href);
     el.hidden=!terms.every(t=>hay.includes(t));if(!el.hidden)count++
   });
   g.hidden=count===0;g.querySelector('i').textContent=count;g.open=terms.length>0&&count>0;n+=count;
 });
 $('nfound').textContent=n+' / '+rows.length+' 条';
 $('allopen').disabled=!n;fold()
}
$('filter').oninput=lookup;
$('allopen').onclick=()=>{const open=groups.some(g=>!g.hidden&&!g.open);groups.forEach(g=>g.open=!g.hidden&&open);fold()};
groups.forEach(g=>g.addEventListener('toggle',fold));lookup();
const observerTargets=$$('.links a').map(a=>[a,document.querySelector(a.hash)]);
function progress(){
 const amount=limit(window.scrollY/Math.max(1,document.documentElement.scrollHeight-innerHeight),0,1);
 $('progress').style.width=(amount*100).toFixed(2)+'%';
 const pair=observerTargets.filter(([a,s])=>s.getBoundingClientRect().top<innerHeight*.31).pop();
 for(const [a,s] of observerTargets)a.classList.toggle('here',!!pair&&pair[0]===a)
}
window.addEventListener('scroll',progress,{passive:true});window.addEventListener('resize',progress);window.addEventListener('load',progress);
if('ResizeObserver' in window)new ResizeObserver(progress).observe(document.body);
const modal=$('player'),movie=$('film'),chapterButtons=$$('#chapterList button'),message=document.querySelector('.playererror');
let pending=0,activeChapter=null;
function reflect(t){
 const next=chapterButtons.filter(b=>+b.dataset.watch<=t+.003).pop();
 if(next&&next!==activeChapter){
   if(activeChapter){activeChapter.classList.remove('active');activeChapter.removeAttribute('aria-current')}
   next.classList.add('active');next.setAttribute('aria-current','true');activeChapter=next;
   const container=$('chapterList');
   container.scrollLeft+=next.getBoundingClientRect().left-container.getBoundingClientRect().left-(container.offsetWidth-next.offsetWidth)/2
 }
}
const snippets=$$('audio');
function silence(other){snippets.forEach(m=>{if(m!==other)m.pause()})}
snippets.forEach(a=>a.addEventListener('play',()=>{silence(a);stop()}));
function startSegment(target){
 const t=Object.hasOwn(db.seg,target)?db.seg[target]:Number(target);if(!Number.isFinite(t))return;
 stop();silence();if(!modal.open){modal.showModal();document.body.classList.add('watching')}
 pending=t;
 if(!movie.hasAttribute('src')){
   movie.src='魔瓶追查.mp4';movie.preload='auto';movie.load()
 }
 if(movie.readyState>=1){movie.currentTime=pending;pending=null}
 reflect(t);
 movie.play().catch(e=>{if(e.name==='NotSupportedError')message.hidden=false})
}
movie.addEventListener('loadedmetadata',()=>{
 if(pending!==null){const t=pending;movie.currentTime=t;pending=null;reflect(t)}
});
movie.addEventListener('timeupdate',()=>{if(modal.open&&pending===null)reflect(movie.currentTime)});
movie.addEventListener('error',()=>message.hidden=false);
$$('button[data-watch]').forEach(b=>b.onclick=()=>startSegment(b.dataset.watch));
$('close').onclick=()=>modal.close();
modal.addEventListener('click',e=>{if(e.target===modal){const r=modal.getBoundingClientRect();if(e.clientX<r.x||e.clientX>r.right||e.clientY<r.y||e.clientY>r.bottom)modal.close()}});
modal.addEventListener('close',()=>{movie.pause();document.body.classList.remove('watching');activeChapter=null;chapterButtons.forEach(b=>{b.classList.remove('active');b.removeAttribute('aria-current')})});
let printStates;
window.addEventListener('beforeprint',()=>{printStates=$$('details').map(d=>d.open);$$('details').forEach(d=>{if(!d.hidden)d.open=true})});
window.addEventListener('afterprint',()=>{if(printStates)$$('details').forEach((d,i)=>d.open=printStates[i])});

$('showMeasures').onchange=e=>$('widths').classList.toggle('noMeasures',!e.target.checked);
function vcalc(){
 const n=+$('nservings').value,d=+$('testwidth').value,h=+$('testheight').value;
 const q=n*(d/54)**2*h/154,f=Math.sqrt(Math.max(0,1-q)),r=85.5*f;
 $('servingsLabel').textContent=n+' 份';$('testwidthLabel').textContent=d+' px';$('testheightLabel').textContent=h+' px';
 $('innerglass').setAttribute('r',r);
 $('glassdiam').setAttribute('d','M'+(119.5-r)+' 115h'+(r*2));
 $('innernum').textContent=(54*f).toFixed(1);$('innernum').style.visibility=f>.32?'visible':'hidden';
 $('vfrac').textContent=(100*q).toFixed(1)+'%';$('dfrac').textContent=(100*f).toFixed(1)+'%';
 $('sizeResult').textContent='在这个模型里，外瓶宽 54，留给内瓶的宽度至多约 '+(54*f).toFixed(1)+'。同高并排，内瓶会窄约 '+Math.round(100*(1-f))+'%。';
}
for(const k of ['nservings','testwidth','testheight'])$(k).oninput=vcalc;
$$('button[data-serve]').forEach(b=>b.onclick=()=>{
 const [n,d,h]=b.dataset.serve.split(',');$('nservings').value=n;$('testwidth').value=d;$('testheight').value=h;vcalc();
});
vcalc();


$('gotoWidth').onclick=()=>{$('widths').open=true};

const poursHere=$$('button[data-pour]');
let pourindex=1;
function choosePour(z){
 const p=db.sequence[z];if(!p)return;
 pourindex=z;
 $('whichdrink').textContent='第 '+(z+1)+' 次　'+p.t;
 $('thisdrink').textContent=p.name;
 $('pourobs').textContent=p.note;
 $('playone').setAttribute('aria-label','播放第 '+(z+1)+' 次出水的现场原片');
 $$('.pourshot').forEach(el=>{el.hidden=Number(el.dataset.entry)!==z});
 poursHere.forEach((b,i)=>{b.setAttribute('aria-pressed',String(i===z))});
 $$('.aline').forEach(el=>el.classList.toggle('listeningto',!!el.querySelector('[aria-pressed=true]')));
 $('backpour').disabled=z===0;$('nextpour').disabled=z===db.sequence.length-1;
}
for(const btn of poursHere)btn.addEventListener('click',()=>choosePour(+btn.dataset.pour));
$('backpour').onclick=()=>choosePour(pourindex-1);
$('nextpour').onclick=()=>choosePour(pourindex+1);
$('playone').onclick=()=>startSegment(db.sequence[pourindex].fromsec);
choosePour(1);


// The two-container photographs depict an end-to-end arrangement, unlike the side-by-side practice diagram.
const realExp=['','按前瓶，让后瓶补气。蓝水走长管，从靠近黄瓶的地方流出来。','按后瓶，让前瓶补气。黄水走短管，蓝水停止流出。','两个气孔都松开。两根管口几乎挨着，水在管口外相遇，一起流进第三个杯子。'];
$$('[data-actual]').forEach(btn=>btn.onclick=()=>{
 const v=btn.dataset.actual;
 $$('[data-actual]').forEach(el=>el.setAttribute('aria-pressed',String(el===btn)));
 $$('[data-hold]').forEach(fig=>fig.hidden=fig.dataset.hold!==v);
 $('ventdetail').textContent=realExp[+v]
});
for(const [key,parent] of [['picturemarks','realvents'],['buildmarks','buildsteps']]){
 const toggle=()=>$(parent).classList.toggle('nomarks',!$(key).checked);
 $(key).onchange=toggle;toggle()
}

// Each side uses its own timebase. Load frames from the offline document on demand.
const lipserial=[0,0];
async function showLip(idx,n){
 const batch=db.lips[idx],label=$('liptime'+idx),slider=$('rimbar'+idx),screen=$('rim'+idx),seq=++lipserial[idx];
 n=limit(n,0,batch.length-1);
 slider.value=n;
 const [fr,time,pic]=batch[n],ctx=screen.getContext('2d');
 const img=await getImage('close'+idx+'_'+fr,pic);
 if(seq!==lipserial[idx])return;
 ctx.drawImage(img,0,0);screen.dataset.frame=String(fr);label.textContent=time;slider.setAttribute('aria-valuetext',time);
 const notes=idx===0?[
 '上方那只手盖着瓶口。手指下面已经露出一小截蓝色。',
 '手向上提，蓝色部分横跨瓶沿。回到 10:26.07，能看见它弯向手指。',
 '手往右移，蓝色很快从瓶口消失。画面没有展示残件被取走后的全貌。'
 ]:[
 '窄缝逐渐打开。两只手的手指在瓶身附近。',
 '瓶口上方没有手。白套已经剥开一侧，透明瓶颈露出来了。',
 '一只手从侧面靠过来，握住露出的瓶颈。看不见同样的蓝色残件。'
 ];
 const choice=idx===0?(n<9?0:n<16?1:2):(n<7?0:n<22?1:2);
 $('rimtext'+idx).textContent=notes[choice];
 $$('button[data-rim="'+idx+'"]').forEach(b=>{
  if('pos'in b.dataset)b.setAttribute('aria-pressed',String(n===Number(b.dataset.pos)));
  else b.disabled=n+Number(b.dataset.move)<0||n+Number(b.dataset.move)>=batch.length;
 })
}
for(const i of [0,1]){
 const slider=$('rimbar'+i);slider.max=db.lips[i].length-1;
 slider.oninput=()=>showLip(i,Number(slider.value));
 $$('button[data-rim="'+i+'"]').forEach(b=>b.onclick=()=>showLip(i,'pos'in b.dataset?Number(b.dataset.pos):Number(slider.value)+Number(b.dataset.move)));
 showLip(i,12)
}
