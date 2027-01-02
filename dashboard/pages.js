// Pages (machine/knowledge/living_pages.py, its own sidebar item): a page the owner shapes by saying it (the field at the bottom) or by hand
// (both pages-change.js). Its blocks (pages-blocks.js) say what to show; their numbers come with the page and are never typed
// over. Every change goes through pgDo and comes back as the whole page, with Undo. Those two parts load with this one.
// Drawn with the Graph's part in (lazyPeer): its times (sinceTime, closeDay) and its ⋯ menus (.fact-menu).
const pgView=$('#pages');let pagesShown=null,pagesList=null,pgAsk=0,pgBusy=0,pgSaid='',pgSay=null,pgOffer=false,pgStarts=[],pgLate=false,pgTimer=0,pgRead=0,pgPlace=0;
const pgParts=()=>Promise.all([lazyPart('pageblocks'),lazyPart('pagechange')]);
addEventListener('hashchange',()=>{if(!$('#pages').hidden&&/^#pages\b/.test(location.hash))pagesView()});
const pgPost=a=>sharePost('living_page',a);
const PG_DAYS=()=>[[7,t('Last 7 days')],[30,t('Last 30 days')],[90,t('Last 90 days')],[365,t('Last 12 months')]];
const pgDays=n=>PG_DAYS().find(([d])=>d===n)?.[1]||t('Last {} days',n);
const pgNum=(v,u)=>Number(v).toLocaleString(DL,u==='%'?{minimumFractionDigits:1,maximumFractionDigits:1}:{maximumFractionDigits:1})+u;
const pgBlock=key=>pagesShown.blocks.find(b=>b.key===key);
const pgOops=e=>{errCaught(e);toast(e.message,true)};
// Opened, a page is there at once with its numbers as they were last drawn (`first`), and they are read right after: they change in place. Until then, or when
// that doesn't work out, it stays as it is, and pgBehind says so in one line
let pgOld='',pgFails=0;
async function pagesDraw(again){const v=pgView,id=/^#pages\/(\d+)$/.exec(location.hash)?.[1],ask=++pgAsk,mine=()=>ask===pgAsk;clearTimeout(pgTimer);
 if(!again){pgSay=null;pgSaid='';pgOffer=false;pgOld='';pgFails=0}
 const there=()=>id&&pagesShown?.id==='note:'+id&&(again||pagesShown.first),slow=setTimeout(()=>{if(mine()&&there()&&pagesShown.first){pgOld='slow';pgTell()}},6000);
 try{
  if(id&&!again){const [now]=await Promise.all([pgPost({op:'read',id:'note:'+id,first:1}),pgParts()]);if(!mine())return;
   pgTake(now);pgFit();scrollTo(0,0);if(!now.page.first)return}
  const [got]=await Promise.all([pgPost(id?{op:'read',id:'note:'+id}:{op:'list'}),pgParts()]);if(!mine())return;
  if(id)await pgFree(mine);if(!mine())return;
  pgOld='';pgFails=0;if(id)pgTake(got);else{pagesShown=null;pagesList=got;setHTML(v,pagesIndex(got))}
  if(!again&&!id){scrollTo(0,pgPlace);pgPlace=0}}  // a page opens at its top, the list where it was left
 catch(e){if(!mine())return;if(there()){if(++pgFails>1||pagesShown.first){pgOld='failed';pgTell()}pgTimer=setTimeout(pgAgain,Math.min(60000,5000*pgFails));return}  // The Machine restarts, say: it asks again
  errCaught(e);pagesShown=null;setHTML(v,html`<div class="empty graph-load-failed" role="alert"><div><strong>${t('Couldn’t load this page.')}</strong></div><button data-pg="again">${t('Try again')}</button></div>`)}
 finally{clearTimeout(slow)}
 pageHead();pgFit()}
// What was read waits while they have a menu open or type on the page as it opened: nothing is drawn anew under their hands
const pgHeld=()=>pgBusy||pgEditing()||document.querySelector('#pages details[open],.pg-top details[open]');
const pgFree=async mine=>{while(mine()&&pagesShown?.first&&pgHeld())await new Promise(r=>setTimeout(r,500))};
// A page as the Machine gave it, on screen. One that waits for a service, or is being made, looks again by itself; drawn anew only
// when something on it changed, so an open menu and what they scrolled stay
const pgMaking=n=>!!n?.work&&!n.work.quiet&&['waiting','running'].includes(n.work.state),pgSame=n=>JSON.stringify({...n,first:0,work:n?.work&&{...n.work,doing:0}});
function pgTake(got){const was=pagesShown;pagesShown=got.page;pgStarts=got.starts||[];if(!pagesShown.first){pgRead=Date.now();pgOld=''}const w=pagesShown.wants,making=pgMaking(pagesShown);if(w?.why==='data'&&!pgSay)pgSaid=w.say;
 if(was?.id===pagesShown.id&&pgMaking(was)&&!pagesShown.work&&!pgSay)pgSay=html`${t('The page is ready')}${was.work.fast&&was.blocks.length&&!was.look&&pagesShown.undo?html` <button type="button" class="link" data-pg="undo">${t('Undo')}</button>`:''}`;
 if(was!==pagesShown&&was?.id===pagesShown.id&&pgSame(was)===pgSame(pagesShown)&&pgView.querySelector('.pg-say'))pgTell();else{pgPaint();pageHead()}
 clearTimeout(pgTimer);if(pagesShown.first)return;if(pagesShown.work||['connect','reading','working'].includes(w?.why)||pagesShown.services.some(s=>s.state==='reading'))pgTimer=setTimeout(pgAgain,making?pagesShown.work?.fast?1200:3000:15000)}
const pgAgain=()=>{if(pgView.hidden||!pagesShown)return;if(pgHeld()||document.hidden){clearTimeout(pgTimer);pgTimer=setTimeout(pgAgain,3000);return}pagesDraw(true)};
addEventListener('visibilitychange',()=>{if(!document.hidden&&Date.now()-pgRead>60000)pgAgain()});
const pgEditing=()=>document.activeElement?.matches('#pages textarea,.pg-name textarea')&&(document.activeElement.id!=='pg-ask'||document.activeElement.value);
// The list, and a new page: a blank one, at once
const pagesIndex=p=>p.items.length?html`<div class="list pg-list">${p.items.map(x=>html`<a href="#pages/${x.id.slice(5)}"><span>${x.name||t('New page')}</span><small>${x.making?html`<span class="pg-work">${t('Being made')}</span>`:htmlT('Changed {}',sinceTime(x.changed))}</small></a>`)}</div>`
 :html`<div class="empty all-clear pg-none"><img class="sticker" src="brand/thinking.webp" alt=""><div><strong>${t('No pages yet.')}</strong>${t('Your numbers and your own words on one page. You say what it shows.')}</div><button class="primary" data-pg="new">${t('New page')}</button></div>`;
function pagesHead(){const n=pagesShown;
 if(!n)return html`<div><h2 class="page-title">${t('Pages')}</h2></div>${pagesList?.items.length?html`<div class="head-modes"><button class="ghost head-new" data-pg="new">+ ${t('New page')}</button></div>`:''}`;
 document.title='The Machine · '+(n.title||t('New page'));
 return html`<div class="pg-top"><a class="page-back" href="#pages">${t('Pages')}</a>
 <div class="pg-name"><textarea class="page-title" rows="1" data-pg-title maxlength="120" aria-label="${t('Page name')}" placeholder="${t('New page')}">${n.title}</textarea>
 <details class="fact-menu"><summary aria-label="${t('Page actions')}" title="${t('Actions')}">⋯</summary><div class="fact-menu-list" role="menu">
 ${self.thMenu?.()||''}${n.again?html`<button type="button" role="menuitem" data-pg="remake">${t('Make it again')}</button>`:''}${n.undo?html`<button type="button" role="menuitem" data-pg="undo">${t('Undo last change')}</button>`:''}<button type="button" role="menuitem" class="danger" data-pg="drop">${t('Delete page')}</button></div></details></div>
 <div class="pg-sub">${pgBoard(n)}${pgSources(n)}${n.timed?pgPeriod(n.days):''}</div></div>`}
// Never redrawn under the owner's hands: while they type in it, the page waits until they leave the field (pgLate)
function pgPaint(){const n=pagesShown,on=document.activeElement,keep=on?.id==='pg-ask'&&!pgBusy;
 if(pgView.contains(on)&&on.matches('textarea:not(#pg-ask)')){pgLate=true;return pgTell()}pgLate=false;
 setHTML(pgView,html`${pgBody(n)}${pgSayForm(n,keep?on.value:pgSaid)}`);
 pgTell();pgFit();pgView.querySelectorAll('.pg-plot').forEach(pgPlot);if(keep)$('#pg-ask').focus()}
const pgFit=()=>{pgView.style.setProperty('--pg-top',Math.round(pgView.getBoundingClientRect().top+scrollY)+'px');for(const x of document.querySelectorAll('#pages textarea,.pg-name textarea')){x.style.height='0';x.style.height=x.scrollHeight+'px'}
 const b=pgView.querySelector('.chat-send');if(b)b.disabled=!!pgBusy||!$('#pg-ask').value.trim()};
const pagesNew=self.pagesNew=()=>pgPost({op:'new'}).then(p=>{location.hash='pages/'+p.id.slice(5)},pgOops);  // the phone's + menu too (new-todo.js)
const PG_ACT={new:pagesNew,again:()=>pagesDraw(),resend:()=>pgAskSend(),
 go:el=>{location.hash=el.dataset.to},source:el=>{const m=pagesShown.messages.find(m=>m.id===+el.dataset.id);msgOpen({id:m.id,kind:m.kind,title:m.title})},
 remake:async()=>{pgSay=null;pgOffer=false;pgTake(await pgPost({op:'again',id:pagesShown.id}))},
 undo:async()=>{const r=await pgPost({op:'undo',id:pagesShown.id});pgSay=t('Undone');pgTake(r);pgFit()},
 stop:async()=>{pgSay=null;pgTake(await pgPost({op:'stop',id:pagesShown.id}))},go_on:async()=>{pgSay=null;pgTake(await pgPost({op:'go',id:pagesShown.id}))},
 start:el=>{$('#pg-ask').value=el.textContent;pgAskSend()},
 drop:async()=>{const id=pagesShown.id;await pgPost({op:'drop',id});location.hash='pages';toast(t('Page deleted'));const u=make('button',{type:'button'},t('Undo'));u.onclick=()=>pgPost({op:'back',id}).then(()=>{location.hash='pages/'+id.slice(5)},pgOops);$('#toast').append(' ',u);toastFor(8000)}};
document.addEventListener('click',async e=>{if(e.target.closest('.pg-list a'))pgPlace=scrollY;const el=e.target.closest('[data-pg]');if(!el||pgView.hidden)return;const a=el.dataset.pg;el.closest('.fact-menu')?.removeAttribute('open');
 try{PG_ACT[a]?await PG_ACT[a](el):await pgTapped(a,el)}catch(x){pgOops(x)}});
document.addEventListener('input',e=>{if(e.target.closest?.('#pages,.pg-name'))pgFit()});
document.addEventListener('keydown',e=>{if(e.target.id==='pg-ask'&&e.key==='Enter'&&!e.shiftKey&&!e.isComposing){e.preventDefault();pgAskSend()}});
pgView.addEventListener('submit',e=>{e.preventDefault();pgAskSend()});
let pgWide=0;new ResizeObserver(()=>{if(pgView.clientWidth===pgWide||pgView.hidden||!pagesShown)return;pgWide=pgView.clientWidth;pgView.querySelectorAll('.pg-plot').forEach(pgPlot);pgFit()}).observe(pgView);
// The messages a table's rows rest on, as counted by the Machine (none: the ones it looked in, when it found nothing): how many, and from which month to which
const pgRests=(b,none)=>{const r=b.read;if(!r)return '';const now=''+new Date().getFullYear(),old=[r.first,r.last].some(m=>m.slice(0,4)!==now),
 month=m=>localeDate(new Date(m+'-15T12:00'),DL,{month:'long',...(old?{year:'numeric'}:{})}),when=r.first===r.last?month(r.first):t('{} to {}',month(r.first),month(r.last));
 return html`<p class="pg-wait">${none?r.other?t(['Looked in {} message, note or meeting, {}.','Looked in {} messages, notes and meetings, {}.'],r.n,when):t(['Looked in {} message, {}.','Looked in {} messages, {}.'],r.n,when)
  :r.other?t(['From {} message, note or meeting, {}.','From {} messages, notes and meetings, {}.'],r.n,when):t(['From {} message, {}.','From {} messages, {}.'],r.n,when)}</p>`};
const pgUnder=b=>html`${b.more?html`<p class="pg-lead">${b.whole?t('And {} more',b.more):b.made?t('And {} more',b.more):html`${t('{} of {} shown',b.rows.length,b.total)} <button type="button" class="link" data-pg="whole">${t('Show all')}</button>`}</p>`:''}${pgNote(b)}${b.missing?html`<p class="pg-wait">${t('Not found: {}',b.missing)}</p>`:''}${b.beside?html`<p class="pg-wait">${t('{} more messages may belong here.',b.beside)}</p>`:b.unsure&&!b.missing?html`<p class="pg-wait">${t('There may be more than this.')}</p>`:''}${pgRests(b)}`;
