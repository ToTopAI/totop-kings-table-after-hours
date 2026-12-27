
'use strict';
const $=x=>document.getElementById(x),g=$('grid'),dlg=$('room'),v=$('player'),padded=n=>String(n).padStart(2,'0'),icon=x=>'<svg aria-hidden="true"><use href="#'+x+'"/></svg>',dur=t=>Math.floor(t/60)+':'+padded(Math.ceil(t)%60);
const total=films.length,published=films.filter(f=>f.official).length;
const edition=f=>({main:'',instrumental:'B',again:'B',creator:'B',wide:'B',vertical4k:'C',wide4k:'D'})[f.key]||'';
const codeFor=(film,item)=>padded(film.id)+edition(item);
const likes=new Set();
const storage='after.hours.cuts';
const codes=new Set(films.flatMap(f=>f.options.map(opt=>codeFor(f,opt))));
try{
 const stored=JSON.parse(localStorage.getItem(storage)||localStorage.getItem('after.hours.picks')||'[]');
 stored.forEach(id=>{const ref=typeof id==='number'?padded(id):id;if(codes.has(ref))likes.add(ref)});
}catch{}
const picked=()=>films.flatMap(f=>f.options.map((o,i)=>({ref:codeFor(f,o),key:o.key,base:f,index:i})).filter(q=>likes.has(q.ref)).map(q=>({...q.base,picked:q.index})));
let current='全部',movie,cut,stack=[],app='ig',idx=0,copyTimer;
const names=['全部','奇观','怪谈','反转','牌局','推荐'];
const labelMap={'成片':'正式版','全部':'全部','奇观':'城市奇观','怪谈':'酒馆怪谈','反转':'反转喜剧','牌局':'牌局剧情','推荐':'推荐计划','最爱':'已选'};
const valid=()=>/^[A-Za-z0-9]{6,12}$/.test($('code').value.trim());
const creator=()=>cut.key==='creator';
const selected=()=>current==='最爱'?picked():films.filter(f=>current==='全部'||(current==='成片'?f.official:f.cat===current));
const set=(x,s)=>$(x).textContent=s;
const reveal=(x,t)=>$(x).hidden=!t;
const officialNote=local&&published!==total;
function toggle(id){
 if(likes.has(id))likes.delete(id);else likes.add(id);
 try{localStorage.setItem(storage,JSON.stringify([...likes]))}catch{}
 const heart=g.querySelector('[data-pick="'+id+'"]');
 if(heart){heart.classList.toggle('liked',likes.has(id));heart.setAttribute('aria-pressed',likes.has(id))}
 set('nlikes',likes.size);heartState();
 if(!dlg.open&&current==='最爱'){grid();const first=g.querySelector('.like');if(first)first.focus({preventScroll:true})}
}
function heartState(){
 if(!movie||!cut)return;
 const ref=codeFor(movie,cut);
 const active=likes.has(ref),title=active?'从选片单移除 '+ref:'选择这个版本 '+ref;
 $('like').classList.toggle('liked',active);$('like').setAttribute('aria-pressed',active);
 $('like').setAttribute('aria-label',title);$('like').title=title;
}
function filter(x,scroll=false){
 current=x;grid();
 if(scroll)$('shelf').scrollIntoView({block:'start'});
}
function grid(){
 const list=selected();
 const tabs=names.filter(c=>c==='全部'||films.some(f=>f.cat===c));
 if(officialNote)tabs.splice(1,0,'成片');
 if($('nav').childElementCount===0)$('nav').innerHTML=tabs.map(c=>'<button data-cat="'+c+'">'+labelMap[c]+'</button>').join('');
 for(const b of $('nav').children){const on=b.dataset.cat===current;b.classList.toggle('active',on);b.setAttribute('aria-pressed',on)}
 $('saved').setAttribute('aria-pressed',current==='最爱');
 set('total',labelMap[current]+'  /  '+padded(list.length)+' 部');
 set('nlikes',likes.size);
 reveal('empty',!list.length);reveal('picks',current==='最爱'&&list.length>0);
 g.innerHTML=list.map((f,i)=>{
  const n=f.picked||0,o=f.options[n],ref=codeFor(f,o),picked=likes.has(ref),real=o.official??f.official;
  const poster=o.poster||f.poster,seconds=o.key==='again'?13.1:o.key.endsWith('4k')?49:f.dur;
  const flag=n?o.title:officialNote?(real?'正式版':'动作样片'):labelMap[f.cat];
  const title=o.key==='again'?'The Fifth King · Rematch':f.title;
  const subtitle=n&&real?o.title:title;
  return '<article class="item"><button class="card" data-id="'+f.id+'" data-ref="'+ref+'" aria-label="播放 '+ref+' '+f.cn+'"><span class="poster"><img src="'+poster+'" alt="" loading="'+(i<6?'eager':'lazy')+'"><span class="jump">'+icon('play')+'</span><b>'+flag+'</b><time>'+dur(seconds)+'</time></span><span class="cap"><small>'+ref+'</small>'+f.cn+'</span><span class="english" lang="'+(n&&real?'zh':'en')+'">'+subtitle+'</span></button><button class="like'+(picked?' liked':'')+'" data-pick="'+ref+'" aria-pressed="'+picked+'" aria-label="选择 '+ref+' '+f.cn+'">'+icon('love')+'</button></article>';
 }).join('');
}
function wording(){
 clearTimeout(copyTimer);
 const is=creator(),code=$('code').value.trim().toUpperCase(),ok=valid();
 const creatorLine='Ad · I may earn a commission if you buy the full game through my code.\n\nMy King’s Table referral code is '+(ok?code:'…')+'. Sign in and link it to unlock the Midnight Invitation deck skin for free. No purchase needed. One link per account. Eligible orders only. Payouts are reviewed. Refunds reverse commissions.\n\nKing’s Table · For adults 18+.';
 const ad=cut.key==='again'?cut:movie;
 const msg=app==='pin'?ad.pin:app==='ig'?ad.instagram:ad.ytTitle+'\n\n'+ad.ytBody;
 const out=is?(app==='pin'?'Ad · I may earn a commission if you buy the full game through my code. '+movie.pin:(app==='yt'?'Ad | Get the Midnight Invitation deck skin in King’s Table\n\n':'')+creatorLine+'\n\n'+(app==='yt'?'#Shorts ':'')+'#KingsTable #ReferralProgram'):msg;
 for(const b of $('apps').children){const on=b.dataset.app===app;b.classList.toggle('active',on);b.setAttribute('aria-pressed',on)}
 if(is)set('status',ok?'仅校验了格式。请确认是本人可用的码。切换影片或关闭窗口即清空。':'仅在本页使用，填写后可复制。请在游戏内确认推荐码有效。');
 $('copy').disabled=is&&!ok;
 $('copy').querySelector('span').textContent=app==='yt'?'复制标题和说明':app==='pin'?'复制评论':'复制文案';
 set('post',out);
}
let markers=[];
function place(hash=''){
 if(location.hash===hash)return;
 try{history.replaceState(null,'',location.href.split('#')[0]+hash)}catch{}
}
function route(){
 const id=location.hash.slice(1).toUpperCase();
 if(!id){if(dlg.open)dlg.close();return}
 if(!/^[0-9]{2}[BCD]?$/.test(id))return;
 const base=id==='00'&&trailer?[trailer]:films;
 const which=base.findIndex(q=>padded(q.id)===id.slice(0,2));
 if(which<0)return;
 const n=base[which].options.findIndex(o=>codeFor(base[which],o)===id);
 if(n<0)return;
 idx=which;stack=base;app='ig';$('auto').checked=false;
 show(n,false);
}
let ccTrack=null;
function uncaption(){
 if(ccTrack){ccTrack.track.mode='disabled';ccTrack.remove();URL.revokeObjectURL(ccTrack.src);ccTrack=null}
 reveal('cc',false);
}
function caption(){
 uncaption();
 if(!movie.captions?.length||cut.key!=='main'||!window.VTTCue)return;
 const item=document.createElement('track');
 item.kind='captions';item.label='English';item.srclang='en';
 const ts=sec=>new Date(Math.round(sec*1000)).toISOString().slice(11,23);
 const cues=movie.captions.map(([from,to,line])=>ts(from)+' --> '+ts(to)+' size:93%\n'+line).join('\n\n');
 item.src=URL.createObjectURL(new Blob(['WEBVTT\n\n'+cues+'\n\n'],{type:'text/vtt'}));
 v.appendChild(item);ccTrack=item;
 item.track.mode='hidden';
 reveal('cc',true);
 ccState();
}
function ccState(){
 if(!ccTrack)return;
 const on=ccTrack.track.mode==='showing';
 $('cc').setAttribute('aria-pressed',on);
 set('cc',on?'隐藏英文字幕':'显示英文字幕');
}
$('cc').onclick=()=>{if(ccTrack){ccTrack.track.mode=ccTrack.track.mode==='showing'?'hidden':'showing';ccState()}};
if(v.textTracks)v.textTracks.addEventListener('change',ccState);
function change(n,play=true){
 cut=movie.options[n];v.pause();
 const is=creator(),isFinal=cut.official??movie.official,poster=cut.poster||movie.poster;
 set('desc',cut.hook||movie.hook);set('filmEN',movie.title+(cut.key==='again'?'  •  Rematch':''));
 const ref=codeFor(movie,cut);
 heartState();
 place('#'+ref);
 reveal('chapters',movie.id===19);
 markers=cut.key.endsWith('4k')?[0,5.02,18.74,21.86]:[0,2.67,9.42,12.96];
 set('filmID',(movie.id===0?'总预告   /   30″':'Nº '+ref+'   /   '+labelMap[movie.cat])+'   ·   '+(isFinal?'正式版':'动作样片'));
 if(!is)$('code').value='';
 document.querySelector('.box').classList.toggle('wide',!!cut.wide);
 $('screen').querySelector('.blur').style.backgroundImage='url("'+poster+'")';
 v.poster=poster;v.src=cut.file;v.setAttribute('aria-label',movie.cn+' '+cut.title);v.load();caption();
 if(play)v.play().catch(()=>{});
 Array.from($('cuts').children).forEach((b,i)=>{b.classList.toggle('active',n===i);b.setAttribute('aria-pressed',n===i)});
 let note=[];
 if(!isFinal)note.push('360 × 640 动作样片，用于看节奏。正式发布请使用终版。');
 if(movie.id===19&&['main','wide'].includes(cut.key))note.push('24 秒剪辑版，结尾保留一整段爵士乐句。选 4K 版可听完酒馆原曲。');
 if(cut.key==='instrumental')note.push('此版移除人声，保留画面文字、配乐与音效。');
 if(cut.key.endsWith('4k'))note.push('4K 60p 连续镜头，完整保留入座后的爵士曲。若浏览器播放不流畅，可用本地播放器打开。');
 if(is)note.push('片中提示从配文获取推荐码。文案自动保留佣金披露，此处输入只更新配文。');
 if(movie.id===12)note.push('两段牌局都来自游戏第一章可实际发出的牌，画面为 3D 重现。');
 if(movie.id===0)note.push('总预告使用独立制作的 3D 宣传场景。');
 const street=local&&movie.id===19;
 reveal('street',street);
 if(street){
  $('winfolder').href='play/win64/';
  $('winbuild').href='play/export/19-The-Last-Turn-Player-Win64.zip';
 }else{
  $('street').open=false;
  $('winbuild').removeAttribute('href');
  $('winfolder').removeAttribute('href');
 }
 if(movie.id===19)note.push('使用 Godot 制作的独立宣传场景。');
 if([13,14,15].includes(movie.id))note.push('发布前请核对线上版推荐规则。');
 if(movie.id===5)note.push('片中星级和评论为虚构情节。');
 set('draftNote',note.join(' '));reveal('draftNote',note.length>0);
 for(const [id,file] of [['direct',cut.file],['coverfile',poster],['subtitle',movie.srt]]){
  const a=$(id);
  if(file){a.href=file;a.download=file.split('/').pop()}else{a.removeAttribute('href');a.removeAttribute('download')}
 }
 $('direct').querySelector('span').textContent=(isFinal?'下载影片':'下载样片')+' · '+cut.mb+' MB';
 reveal('subtitle',!!movie.srt&&cut.key==='main');reveal('coverfile',!!poster);
 reveal('realCode',is);
 wording();
}
function show(first=null,play=true){
 movie=stack[idx];$('code').value='';
 set('filmTitle',movie.cn);set('filmEN',movie.title);set('desc',movie.hook);
 reveal('like',movie.id!==0);document.querySelector('.transport').hidden=movie.id===0;
 heartState();
 $('cuts').classList.toggle('four',movie.options.length===4);
 $('cuts').innerHTML=movie.options.map((q,i)=>'<button data-cut="'+i+'">'+q.title+'</button>').join('');
 reveal('cuts',movie.options.length>1);
 if(!dlg.open)dlg.showModal();
 document.querySelector('.copy-area').scrollTop=0;dlg.scrollTop=0;
 change(first??movie.picked??0,play);
 $('nextbtn').disabled=$('prev').disabled=stack.length<2;
}
function start(id,all=false,continuous=false,ref=null){
 stack=all?films:selected();idx=stack.findIndex(m=>m.id===id&&(!ref||codeFor(m,m.options[m.picked||0])===ref));if(idx<0)idx=0;
 if(!stack.length)return;
 $('auto').checked=continuous;app='ig';show();
}
function step(d){idx=(idx+d+stack.length)%stack.length;show()}
function closeRoom(){uncaption();place();$('street').open=false;v.pause();v.removeAttribute('src');v.load();$('code').value='';set('post','');if(current==='最爱')grid()}
function selectionText(){
 const lines=['King’s Table · After Hours',''].concat(picked().map(f=>{
  const o=f.options[f.picked], edition=codeFor(f,o);
  const real=o.official??f.official;
  const body=o.key==='creator'?'Ad · I may earn a commission if you buy the full game through my code.\n请在选片页中选取创作者版，输入有效推荐码并复制完整配文。':o.key==='again'?o.instagram:f.instagram;
  return edition+'  '+f.cn+' / '+f.title+'  ·  '+o.title+'  ['+(real?'正式版':'动作样片')+']\n'+o.file+'\n\n'+body+'\n';
 }));
 return lines.join('\n');
}
function savePicks(){
 const a=document.createElement('a');
 a.href=URL.createObjectURL(new Blob(['\uFEFF'+selectionText()],{type:'text/plain;charset=utf-8'}));a.download='Kings-Table-Selections.txt';
 a.click();setTimeout(()=>URL.revokeObjectURL(a.href),3500);
}
async function copy(){
 const s=$('post').textContent;
 if($('copy').disabled||!s)return;
 let ok=false;
 try{await navigator.clipboard.writeText(s);ok=true}catch{}
 if(!ok){
  const sel=getSelection(),r=document.createRange();r.selectNodeContents($('post'));sel.removeAllRanges();sel.addRange(r);
  try{ok=document.execCommand('copy')}catch{}
  if(ok)sel.removeAllRanges();
 }
 const txt=$('copy').querySelector('span');txt.textContent=ok?'已复制':'请按 Ctrl + C 复制已选文案';
 copyTimer=setTimeout(wording,2600);
}
reveal('trailer',!!trailer);
$('trailer').onclick=()=>{if(!trailer)return;stack=[trailer];idx=0;$('auto').checked=false;app='ig';show()};
$('hero').onclick=()=>start(19,true);
$('roll').onclick=()=>start(1,true,true);
$('saved').onclick=()=>filter(current==='最爱'?'全部':'最爱',true);
$('nav').onclick=e=>{const b=e.target.closest('button');if(b)filter(b.dataset.cat)};
$('saveList').onclick=savePicks;
g.onclick=e=>{const b=e.target.closest('button');if(!b)return;b.dataset.pick?toggle(b.dataset.pick):start(+b.dataset.id,false,false,b.dataset.ref)};
$('like').onclick=()=>toggle(codeFor(movie,cut));
$('prev').onclick=()=>step(-1);$('nextbtn').onclick=()=>step(1);
$('closebtn').onclick=()=>dlg.close();
dlg.addEventListener('close',closeRoom);
dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close()});
dlg.addEventListener('keydown',e=>{if(['INPUT','VIDEO','TEXTAREA'].includes(e.target.tagName)||e.altKey||e.ctrlKey||e.metaKey)return;if(e.key==='ArrowRight')step(1);if(e.key==='ArrowLeft')step(-1)});
v.addEventListener('ended',()=>{if($('auto').checked&&idx+1<stack.length)step(1)});
$('apps').onclick=e=>{const b=e.target.closest('button');if(!b)return;app=b.dataset.app;wording()};
$('cuts').onclick=e=>{const b=e.target.closest('button');if(b)change(+b.dataset.cut)};
$('chapters').onclick=e=>{
 const b=e.target.closest('button');
 if(!b||movie.id!==19)return;
 v.currentTime=markers[Number(b.dataset.beat)];
 v.play().catch(()=>{});
};
window.addEventListener('hashchange',route);
$('code').addEventListener('input',wording);
$('copy').onclick=copy;
set('summary',officialNote?total+' 部可播放  /  '+published+' 部正式版  ·  '+(total-published)+' 部动作样片'+(total<19?'  ·  '+(19-total)+' 部制作中':''):(published===19?'十九部酒馆短片  ·  英语版':published+' 部已完成短片  ·  英语版'));
set('footer',officialNote?'动作样片仅供选片，发布请用正式版。刷新查看进度。':'宣传动画  ·  竖屏 9∶16  ·  立体声');
grid();
route();
