const {chromium}=require('../../tmp/qa/node_modules/playwright-core');
const {pathToFileURL}=require('url'), assert=require('node:assert/strict'),path=require('path'),fs=require('fs');
const target=pathToFileURL(path.resolve(process.env.MAGIC_PREVIEW_DIR||'deliverables/魔瓶追查','查证手记.html')).href;
const save=p=>path.join(__dirname,'test','page_'+p+'.jpg');
const browserPath='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const idx=require('./index.json');
const log={failures:[],voices:[],views:[],jumps:[]};
const fail=s=>{log.failures.push(s);console.log('issue',s)};
(async()=>{
 const b=await chromium.launch({headless:true,executablePath:browserPath,args:['--autoplay-policy=no-user-gesture-required','--disable-background-networking']});
 try{
 const p=await b.newPage({viewport:{width:1400,height:950},locale:'zh-CN',reducedMotion:'reduce'});
 p.setDefaultTimeout(6500);
 p.on('pageerror',e=>fail(e.stack));
 p.on('console',m=>{if(m.type()==='error')fail(m.text().slice(0,200))});
 await p.goto(target);await p.addStyleTag({content:'html{scroll-behavior:auto!important}*{animation:none!important;transition:none!important}'});
 await p.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(el=>{el.loading='eager';return el.decode()}))});
 const goto=async(s,by=87)=>{await p.locator(s).first().evaluate((el,by)=>window.scrollBy({top:el.getBoundingClientRect().top-by,behavior:'instant'}),by);await p.waitForTimeout(75)};
 const shot=async(n,s,by)=>{if(s)await goto(s,by);await p.screenshot({path:save(n),quality:86,animations:'disabled'})};
 const clk=async s=>p.locator(s).first().click();
 const data=async s=>p.locator(s).first().textContent();
 const wait=async (s,w)=>p.waitForFunction(([s,w])=>document.querySelector(s).textContent===w,[s,w]);
 const layout=async(w,h)=>{
   await p.setViewportSize({width:w,height:h});
   await p.waitForTimeout(60);
   const dims=await p.evaluate(()=>({w:innerWidth,h:innerHeight,docW:document.documentElement.scrollWidth,docH:document.documentElement.scrollHeight,images:document.images.length,nav:document.querySelector('nav').offsetHeight}));
   console.log(dims);log.views.push(dims);assert.equal(dims.docW,w);
 };
 await layout(1400,950);
 await wait('#ta','03:25.10');
 await shot('home');await shot('voices','#voice h2');await shot('lyvoice','#workshop');await clk('#lookglass summary');await shot('lookglass','#lookglass',83);await clk('#macau summary');await shot('macaushow','#macau',83);await shot('roomvoices','.visit',88);await shot('trace','#trace h2',77);
 await clk('#curl summary');await shot('folded','#curl');
 for(const [fr,sa,sb] of [[6028,'03:20.93','03:30.04'],[6063,'03:22.10','03:31.25'],[6182,'03:26.07','03:35.42']]){
   await clk('[data-inspect="'+fr+'"]');await wait('#ta',sa);await wait('#tb',sb);assert(await p.locator('#lamp').isChecked());await shot('before'+fr,'.modebar')
 }
 await shot('rounds','#rounds h2');await shot('both','#rounds .stops',83);
 for(let j=0;j<11;j++){
  await clk('[data-pour="'+j+'"]');assert.equal(await p.locator('.pourshot:visible').count(),1);assert.equal(await p.locator('.pourshot:visible').getAttribute('data-entry'),String(j));
  assert.equal((await p.locator('[data-pour="'+j+'"] span').textContent()),await data('#thisdrink'));
 }
 assert(await p.locator('#nextpour').isDisabled());await clk('#backpour');await wait('#thisdrink','苹果汁');await clk('#nextpour');await wait('#thisdrink','珍珠奶茶');await clk('[data-pour="0"]');assert(await p.locator('#backpour').isDisabled());
 await clk('[data-pour="1"]');await clk('#fingercheck summary');await shot('compare','#fingercheck');await clk('#silverline summary');await shot('silver','#silverline');await clk('#starter summary');await shot('openingred','#starter');
 assert.equal(await p.locator('audio').count(),13);
 for(const [i,expected] of [4.55,5.78,22.13,13.81,15.63,26.64,26.12,18.97,38.19,14.77,6.24,14.48,26.38].entries()){
   const t=await p.locator('audio').nth(i).evaluate(async a=>{await a.play();return a.duration});log.voices.push(t);assert(Math.abs(expected-t)<.55)
 }
 await p.evaluate(()=>document.querySelectorAll('audio').forEach(a=>a.pause()));
 const hash=sel=>p.evaluate(s=>{const canvas=document.querySelector(s);let data=canvas.getContext('2d').getImageData(0,0,canvas.width,canvas.height).data;let t=0;for(let i=0;i<data.length;i+=44)t+=data[i];return t},sel);
 await clk('[data-frame="6182"]');await wait('#ta','03:26.07');await wait('#tb','03:35.42');await p.selectOption('#edition','early');await wait('#tb','03:26.64');await p.selectOption('#edition','qq');await wait('#tb','03:26.57');await shot('tencent','.modebar',81);await p.selectOption('#edition','studio');await wait('#tb','03:35.42');
 const ra=await hash('#va'), rb=await hash('#vb');
 await clk('#lamp');await p.waitForTimeout(80);assert.equal(await hash('#va'),ra);assert((await hash('#vb'))<rb*.92);
 await clk('#lamp');await clk('#zoom');
 await p.waitForTimeout(60);assert.notEqual(await hash('#va'),ra);
 await shot('zoom','.modebar',84);await clk('#zoom');
 await clk('#prev');await wait('#frm','帧 6181');await p.keyboard.press('ArrowRight');await wait('#frm','帧 6182');
 await clk('#slow');await p.waitForTimeout(443);await clk('#slow');assert(Number((await data('#frm')).split(' ')[1])>6182);
 await clk('#pearlTab');await wait('#frm','帧 5068');await wait('#ta','02:48.93');await wait('#tb','02:56.68');await shot('pearl','.modebar',82);await p.selectOption('#edition','qq');await wait('#tb','02:49.40');await p.selectOption('#edition','studio');await wait('#tb','02:56.68');
 await p.locator('#scrub').fill('59');await wait('#frm','帧 5112');assert(await p.locator('#next').isDisabled());
 await clk('#redTab');await wait('#frm','帧 1946');await wait('#tb','01:08.19');await shot('refill','.modebar',82);await p.selectOption('#edition','qq');await wait('#tb','01:05.37');await p.selectOption('#edition','studio');await wait('#tb','01:08.19');
 await clk('#peelTab');await wait('#frm','帧 6153');await shot('flow','.five',350);
 await clk('#widths summary');await shot('scalerow','.scalerow');await shot('rings','.caliber',148);
 assert.equal(await data('#vfrac'),'42.3%');assert.equal(await data('#innernum'),'41.0');
 await clk('#showMeasures');assert.equal(await p.locator('.fromvideo svg:visible').count(),0);await clk('#showMeasures');
 await clk('[data-serve="2,25,38"]');assert.equal(await data('#dfrac'),'94.6%');
 await clk('[data-serve="8,20,30"]');assert.equal(await data('#vfrac'),'21.4%');
 await clk('[data-serve="8,25,38"]');assert.equal(await data('#dfrac'),'76.0%');
 await p.locator('#testheight').fill('54');await p.locator('#testwidth').fill('32');assert(/^[0-9.]+%$/.test(await data('#vfrac')));
 await clk('[data-serve="8,25,38"]');
 await shot('demo','#demo h2');await shot('plan','.pourplan');await shot('fitblue','#realvents');assert.equal(await p.locator('#buildsteps img').count(),6);
 for(const [n,word] of [[2,'黄水走短管'],[3,'第三个杯子'],[1,'蓝水走长管']]){
  await clk('[data-actual="'+n+'"]');assert((await data('#ventdetail')).includes(word));assert.equal(await p.locator('[data-hold]:visible').getAttribute('data-hold'),String(n));await shot('actual'+n,'#realvents')
 }
 await clk('#picturemarks');assert.equal(await p.locator('#realvents svg:visible').count(),0);await clk('#picturemarks');
 await shot('rebuild','#labdetail');await shot('fillcheck','#labdetail .band',405);
 await clk('#buildmarks');assert.equal(await p.locator('#buildsteps svg:visible').count(),0);await clk('#buildmarks');
 await clk('#simpler summary');await shot('simplemodel','#simpler');await clk('#simpler summary');await shot('lab','.workbench');await clk('#toggle0');assert.match(await data('#outcome'),/左边补气/);await clk('#toggle1');assert.match(await data('#outcome'),/绿色/);
 await shot('mixed','.workbench');await clk('#toggle0');assert.match(await data('#outcome'),/右边补气/);await clk('#restart');assert.equal(await p.locator('#liquid').evaluate(x=>x.style.visibility),'hidden');
 const practice=async i=>clk('[data-practice="'+i+'"]'),serve=async i=>{await clk('#toggle'+i);await clk('#restart')};
 await practice(1);await clk('#toggle0');await clk('#toggle1');await clk('#toggle0');assert.equal(await p.locator('#liquid').getAttribute('fill'),'#459d79');await clk('#restart');assert.match(await data('#runfeedback'),/绿色/);
 await serve(1);assert.equal(await p.locator('#targets .caught').count(),0);assert.match(await data('#runfeedback'),/黄水/);
 for(const v of [0,1,0,1,0])await serve(v);
 await wait('#runstep','完成五次');assert(await p.locator('#toggle0').isDisabled());await shot('originalorder','.toggle',340);
 await clk('#again');await wait('#runstep','第 1 次，接蓝水');await practice(2);
 for(const v of [0,1])await serve(v);
 await wait('#runstep','第 3 次，接黄水');await shot('switchorder','.toggle',380);
 for(const v of [1,0,0])await serve(v);await wait('#runstep','完成五次');assert.match(await data('#runfeedback'),/第三次就会倒出蓝水/);
 await shot('switchdone','.toggle',334);await practice(0);assert(!(await p.locator('#toggle1').isDisabled()));assert(await p.locator('#runpractice').isHidden());
 await shot('book','#history h2');await clk('#history .inset summary');await p.locator('#thick').fill('2');assert.equal(await data('#milliliters'),'103 毫升');await p.locator('#thick').fill('11.2');assert.equal(await data('#milliliters'),'642 毫升');await shot('math','.calc',337);
 await shot('removal','#removal');await shot('upright','#pickup');await shot('lipcompare','.closepair');
 log.lipframes=[];
 for(const [g,first,z,sizes] of [[0,18770,'10:26.07',25],[1,5074,'03:32.13',34]]){
  const gotoLip=async i=>{await p.locator('#rimbar'+g).fill(String(i));await p.waitForFunction(([g,n])=>Number(document.querySelector('#rim'+g).dataset.frame)===n,[g,first+i])};
  await wait('#liptime'+g,z);
  const pref='[data-rim="'+g+'"]';
  await clk(pref+'[data-move="1"]');await p.waitForFunction(([g,n])=>Number(document.querySelector('#rim'+g).dataset.frame)===n,[g,first+13]);
  await clk(pref+'[data-move="-1"]');await wait('#liptime'+g,z);
  const hashes=new Set();
  for(let i=0;i<sizes;i++){await gotoLip(i);hashes.add(await hash('#rim'+g))}
  assert(await p.locator(pref+'[data-move="1"]').isDisabled());await gotoLip(0);assert(await p.locator(pref+'[data-move="-1"]').isDisabled());
  log.lipframes.push({g,count:sizes,distinct:hashes.size});assert(hashes.size>sizes*.55)
 }
 await clk('[data-rim="0"][data-pos="19"]');await clk('[data-rim="1"][data-pos="27"]');await wait('#liptime0','10:26.30');await wait('#liptime1','03:32.75');await shot('lifted','.closepair');
 await clk('[data-rim="0"][data-pos="12"]');await clk('[data-rim="1"][data-pos="12"]');
 await clk('[data-inspect="6088"]');await wait('#ta','03:22.93');await wait('#tb','03:32.13');
 await clk('#pickup [data-watch="overlip"]');await p.waitForFunction(()=>{const v=document.querySelector('video');return !v.seeking&&v.currentTime>=604.24&&v.currentTime<605.4&&v.readyState>1});await p.keyboard.press('Escape');await p.waitForTimeout(150);
 await clk('#zipproof summary');await shot('wrapper','#zipproof .three');await clk('#oldbottom summary');await shot('oldbottom','#oldbottom');await clk('#oldbottom summary');
 await goto('#sources h2');await p.fill('#filter','气球');log.found=await data('#nfound');assert(log.found&&!log.found.startsWith('0 '));await shot('sources','#sources h2');
 await p.fill('#filter','未查询到的词00');assert.equal(await p.locator('.srcrow:visible').count(),0);
 await p.fill('#filter','');await clk('#allopen');assert.equal(await p.locator('.srcrow:visible').count(),await p.locator('.srcrow').count());await clk('#allopen');
 log.pours=[];
 for(const [j,targetTime] of [42.3,54.4,58.2,62.14,66.17,79.8,93,111,121.49,149.12,163.86].entries()){
  await clk('[data-pour="'+j+'"]');await clk('#playone');await p.waitForFunction(t=>{let f=document.querySelector('#film');return !f.seeking&&f.currentTime>=t-.05&&f.currentTime<t+1.05&&f.readyState>=2},targetTime);
  log.pours.push([j,targetTime,await p.evaluate(()=>document.querySelector('video').currentTime)]);await p.keyboard.press('Escape');await p.waitForTimeout(70);
 }
 await goto('#opening');await clk('.jumpline button[data-watch="workshop"]');
 await p.waitForFunction(()=>document.querySelector('#film').currentTime>=258.4&&document.querySelector('#film').readyState>=2);
 assert.equal(await p.locator('#film').evaluate(v=>Math.floor(v.duration)),Math.floor(idx.total/30));
 await shot('video');assert.equal(await p.locator('#chapterList button').count(),idx.chapters.length);
 for(let i=0;i<idx.chapters.length;i++){
   const el=p.locator('#chapterList button').nth(i);const dest=+(await el.getAttribute('data-watch'));
   await el.click();await p.waitForFunction(t=>{const m=document.querySelector('video');return m.currentTime>=t-.055&&m.currentTime<t+.9&&!m.seeking&&m.readyState>=2},dest);
   log.jumps.push([i,dest,await p.evaluate(()=>document.querySelector('video').currentTime)]);
 }
 await p.keyboard.press('Escape');await p.waitForTimeout(150);assert(await p.evaluate(()=>document.querySelector('video').paused));
 await p.evaluate(()=>document.querySelectorAll('.inset').forEach(d=>d.open=true));
 for(const w of [1728,1190,1024,833,768,744,510,400,390,360,320]){
   await layout(w,844);
   if(w===390){await shot('rounds390','.rounddesk',78);await shot('both390','#rounds .stops',77);await shot('room390','#voice h2');await shot('macau390','#macau');await shot('par390','#guestpours');await practice(2);await serve(0);await serve(1);await clk('#toggle1');await shot('practice390','.toggle',360);await shot('folded390','#curl');await shot('actual390','#realvents');await shot('rebuild390','#labdetail');await shot('nip390','#labdetail .band',186);await shot('lip390','#caught0');await shot('lip391','#caught1')}
   if([1024,768,390].includes(w)){
    await shot('home'+w,'#start');await shot('pair'+w,'.modebar',72);await shot('lab'+w,'.workbench',82)
   }
   if(w===390){await shot('scale390','.scalerow');await shot('ring390','.caliber');await shot('plan390','.recipe',103);await shot('quotes390','.quotes');await shot('books390','.books');await shot('calc390','.calc',268);await shot('source390','#sources h2');await clk('.navplay');await p.waitForTimeout(285);await shot('play390');await clk('#close')}
 }
 console.log('PASS',JSON.stringify(log).slice(0,830));assert(!log.failures.length);
 }finally{fs.writeFileSync(path.join(__dirname,'qa-page.json'),JSON.stringify(log,null,2));await b.close()}
})().catch(e=>{console.error(e);process.exit(1)})
