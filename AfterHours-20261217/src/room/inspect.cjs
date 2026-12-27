// Offline, private test profile and file URLs only. Exercise our own build with the existing project test runner.
const {chromium}=require(process.env.KTGAME+'/node_modules/playwright');
const path=require('node:path'),fs=require('node:fs'),{pathToFileURL}=require('node:url');
const root=process.env.KTROOT,shots=path.join(root,'proof');
const p=(file)=>path.join(shots,file);
function assert(test,note){if(!test)throw Error(note)}
process.env.PLAYWRIGHT_BROWSERS_PATH=path.join(root,'cache/browsers');
process.env.HOME=process.env.USERPROFILE=path.join(root,'cache');
const origin=pathToFileURL(path.join(root,'Screening.html')).href;
async function run(){
 const exe='C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe';
 const engine=await chromium.launch({timeout:24000,headless:true,executablePath:exe,args:['--disable-gpu','--disable-crash-reporter','--disable-breakpad','--disable-background-networking','--no-first-run','--no-default-browser-check','--disable-component-update','--disable-sync','--disable-extensions','--disable-features=OptimizationHints,Translate','--disk-cache-dir='+path.join(root,'cache','cinema-smoke-cache')],env:{...process.env,TEMP:path.join(root,'cache','tmp')}});console.log('launched');
 const browser=await engine.newContext({acceptDownloads:false,viewport:{width:1440,height:920}});
 try{
 const page=browser.pages()[0]||await browser.newPage(),errors=[],fail=[];
 page.setDefaultTimeout(35000);console.log('page');
 page.on('pageerror',e=>errors.push(e.message));
 page.on('console',m=>{if(m.type()==='error')errors.push(m.text().slice(0,280))});
 page.on('requestfailed',r=>{let x=r.failure().errorText;if(x!=='net::ERR_ABORTED')fail.push([r.url().slice(-77),x])});
 await page.goto(origin);console.log('loaded',errors);await page.evaluate(async()=>{await document.fonts.ready; return document.fonts.status});
 await page.evaluate(()=>{localStorage.clear()});await page.reload({waitUntil:'load'});
 const shot=async n=>{await page.evaluate(async()=>{await document.fonts.ready;return 1});await page.waitForTimeout(210);await page.screenshot({path:p('room-'+n+'.jpg'),quality:93,animations:'disabled'})};
 const visible=async id=>page.locator(id).isVisible();
 const open=async b=>{await page.locator(b).click();await page.locator('#player').evaluate(el=>{el.muted=true});await page.waitForFunction(()=>{const p=document.querySelector('#player');return p.readyState>1&&p.currentTime>0},null,{timeout:35000});await page.locator('#player').evaluate(p=>p.pause());};
 assert(await page.evaluate(()=>{const ids=[...document.querySelectorAll('[id]')].map(el=>el.id);return ids.length===new Set(ids).size}),'ID reuse');
 const report={title:await page.title(),films:await page.locator('.card').count(),errors,fail,viewports:[]};
 assert(report.films>=15,'Not all reviews found');
 await shot('wide');console.log('wide');
 if(await visible('#trailer')){
  await open('#trailer');assert(await page.locator('#filmEN').innerText()==='After Hours','Promo title');
  assert(await page.locator('#player').evaluate(p=>Math.abs(p.duration-30)<.04),'Trailer length');
  assert(!await visible('#like')&&!await visible('.transport'),'Trailer UI');
  await page.locator('#closebtn').click()
 }
 if(await page.evaluate(()=>films.find(f=>f.id===12)?.options.some(o=>o.key==='again'))){
  await open('[data-id="12"]');await page.locator('#cuts [data-cut="1"]').click();
  assert((await page.locator('#post').innerText()).includes('Last time'),'Alternate caption');
  await page.waitForFunction(()=>{const v=document.querySelector('video');return v.readyState>1&&v.currentTime>0&&Math.abs(v.duration-13.1)<.04});
  await page.locator('#closebtn').click();
 }
 await open('#hero');await shot('modal');
 await page.locator('#street summary').click();
 for(const id of ['#winfolder','#winbuild']){const ref=await page.getAttribute(id,'href');assert(fs.existsSync(path.join(root,ref)),'Player reference '+ref)}
 await page.locator('#street summary').click();
 await page.locator('#cuts button',{hasText:'横版 24'}).click();await page.waitForFunction(()=>document.querySelector('video').currentTime>.12);
 await page.locator('#player').evaluate(p=>p.pause());
 await shot('landscape');await page.locator('#like').click();
 assert(page.url().endsWith('#19B'),'wrong cut address');
 assert(await visible('#chapters'),'chapter controls');
 if(process.argv.includes('--chapters')){
  await page.locator('#closebtn').click();
  await page.waitForFunction(()=>!location.hash);
  await page.goto(origin+'#19C');
  await page.waitForFunction(()=>document.querySelector('dialog').open&&document.querySelector('video').duration===49);
  assert(await page.locator('video').evaluate(el=>el.paused&&el.videoWidth===2160),'Direct link to full track');
  await page.locator('video').evaluate(el=>el.muted=true);
  await page.locator('[data-beat="3"]').click();
  await page.waitForFunction(()=>{const el=document.querySelector('video');return el.readyState>=2&&!el.seeking&&el.currentTime>=21.86},null,{timeout:45000});
  await page.locator('video').evaluate(el=>el.pause());
  await shot('music');
  await page.locator('#cuts [data-cut="3"]').click();
  await page.waitForFunction(()=>document.querySelector('video').videoWidth===3840&&location.hash==='#19D',null,{timeout:18000});
  await page.locator('[data-beat="2"]').click();
  await page.waitForFunction(()=>{const el=document.querySelector('video');return el.readyState>=2&&!el.seeking&&el.currentTime>18.74},null,{timeout:45000});
  await page.locator('video').evaluate(el=>el.pause());
  report.musicJump=true;
 }
 await page.locator('#closebtn').click();
 await page.locator('#saved').click();
 assert(await page.locator('.item').count()===1,'Saved films');
 assert((await page.evaluate(()=>selectionText())).includes('19B  ')&&(await page.evaluate(()=>selectionText())).includes('19-The-Last-Turn-Wide.mp4'),'Saved widescreen version');
 await open('[data-ref="19B"]');
 assert(page.url().endsWith('#19B'),'Open saved version');
 await page.locator('#cuts [data-cut="1"]').click();
 await page.locator('#cuts [data-cut="0"]').click();
 await page.locator('#like').click();
 await page.locator('#closebtn').click();
 await page.waitForFunction(()=>document.querySelectorAll('.item').length===2);
 assert(await page.locator('[data-ref="19B"]').count()===1&&await page.locator('[data-ref="19"]').count()===1,'Multiple versions saved');
 await page.locator('[data-pick="19"]').click();
 await page.locator('#saved').click();await page.locator('[data-cat="推荐"]').click();
 assert(await page.locator('.item').count()===await page.evaluate(()=>films.filter(f=>f.cat==='推荐').length),'Categories');
 await open('[data-id="13"]');
 await page.locator('[data-app="yt"]').click();
 assert((await page.locator('#post').innerText()).includes('\n\n'),'Caption breaks');
 await page.locator('#closebtn').click();await page.locator('[data-cat="全部"]').click();
 if(await page.evaluate(()=>films.some(f=>f.id===15&&f.options.some(o=>o.key==='creator')))){
  await open('[data-id="15"]');await page.locator('#cuts [data-cut="1"]').click();
  assert(await visible('#realCode'),'No creator input');
  await page.fill('#code','!');assert(await page.locator('#copy').isDisabled(),'Input format');
  await page.fill('#code','ßßß');assert(await page.locator('#copy').isDisabled(),'ASCII only');
  await page.fill('#code','TESTONLY');await page.locator('[data-app="yt"]').click();
  const text=await page.locator('#post').innerText();assert(text.startsWith('Ad |')&&text.includes('commission')&&text.includes('TESTONLY'),'Missing disclosure');
  await page.locator('#like').click();
  const exported=await page.evaluate(()=>selectionText());
  assert(exported.includes('15B  ')&&exported.includes('Ad ·')&&!exported.includes('TESTONLY'),'No creator code in export');
  await page.locator('#like').click();
  await page.locator('#cuts [data-cut="0"]').click();
  assert(await page.locator('#code').inputValue()===''&&!await visible('#realCode'),'Creator data not cleared');
  await page.locator('#closebtn').click();
 }
 if(await page.evaluate(()=>films.find(f=>f.id===14)?.captions?.length===10)){
  await open('[data-id="14"]');
  assert(await visible('#cc'),'Missing CC toggle');
  await page.locator('#cc').click();
  await page.locator('video').evaluate(v=>{v.currentTime=13.8});
  await page.waitForTimeout(470);
  console.log('cc',await page.evaluate(()=>{const vid=document.querySelector('video'),t=vid.textTracks[0];return [vid.currentTime,vid.seeking,vid.textTracks.length,t?.mode,t?.cues?.length,t?.activeCues?.length]}));
  await page.waitForFunction(()=>{const v=document.querySelector('video');return !v.seeking&&v.textTracks.length===1&&v.textTracks[0].activeCues?.length===1});
  const readCC=await page.evaluate(()=>Array.from(document.querySelector('video').textTracks[0].activeCues).map(c=>c.text));
  assert(readCC[0].includes('platform'),'Mismatch in subtitle display');
  await shot('subtitles');
  if(await page.locator('#cuts [data-cut="1"]').count()){
   await page.locator('#cuts [data-cut="1"]').click();
   await page.waitForFunction(()=>document.querySelector('video').textTracks.length===0);
   assert(!await visible('#cc'),'Caption on instrumental');
  }
  await page.locator('#closebtn').click();
  report.captionToggle=true;
 }
 await page.evaluate(()=>{document.documentElement.style.scrollBehavior='auto';window.scrollTo(0,0)});
 for(const [width,height] of [[1366,768],[1024,768],[768,1024],[390,844],[360,740],[320,640]]){
  await page.setViewportSize({width,height});
  await page.evaluate(()=>window.scrollTo(0,0));
  const size=await page.evaluate(()=>[document.documentElement.clientWidth,document.body.scrollWidth]);
  assert(size[1]<=size[0]+1,'Horizontal spill '+size);
  const buttons=await page.locator('.actions').evaluate(e=>e.getBoundingClientRect().toJSON());
  assert(buttons.left>0&&buttons.right<width+1,'Actions overflow '+width);
  if([1024,390,320].includes(width))await shot(width+'-front');
  await open('#hero');
  let b=await page.locator('video').boundingBox();
  let close=await page.locator('#closebtn').boundingBox();
  report.viewports.push({width,height,player:b,close});
  assert(b.x>=0&&b.y>=0&&b.width<=width&&b.height<=height,'Spill '+width);
  if([1024,390].includes(width))await shot(width+'-player');
  await page.keyboard.press('Escape');await page.waitForFunction(()=>!document.querySelector('#room').open)
 }
 if(process.argv.includes('--all')){
  const items=await page.evaluate(()=>films.map(f=>({n:f.id,title:f.title,shots:f.options.map(o=>o.file),posters:f.options.map(o=>o.poster),extra:f.srt,poster:f.poster})));
  for(const row of items){
   for(const ref of [...row.shots,...row.posters,row.extra,row.poster].filter(Boolean)){
    assert(fs.existsSync(path.resolve(root,ref)),ref)
   }
   for(const file of row.shots){
    const result=await page.evaluate(async file=>{const q=document.createElement('video');q.preload='metadata';q.src=file;q.muted=true;return new Promise(fn=>{q.onloadedmetadata=()=>{let d=q.duration;const out={size:[q.videoWidth,q.videoHeight],duration:d};q.removeAttribute('src');q.load();fn(out)};q.onerror=()=>fn('error')})},file)
    assert(result!=='error'&&result.duration>6,file)
   }
  }
  report.verified=items.length;
 }
 await page.goto(pathToFileURL(path.join(root,'release/index.html')).href);
 report.final=await page.locator('.card').count();
 assert(report.final>0,'Empty index');await page.evaluate(()=>localStorage.clear());
 await open('#hero');assert(!await visible('#street'),'Source folder outside portable release');await page.locator('#closebtn').click();
 fs.writeFileSync(p('room-visual.json'),JSON.stringify(report,null,2));console.log(report.films,report.final,errors.slice(0,3),fail.slice(0,3));
 assert(!errors.length&&!fail.length,'Check proof/room-visual.json')
 }finally{console.log('exit');await engine.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})