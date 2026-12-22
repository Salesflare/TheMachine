// Pages (living_pages.py, its own sidebar item): a page the owner shapes by saying it (the field at the bottom) or by hand
// (both pages-change.js). Its blocks (pages-blocks.js) say what to show; their numbers come with the page and are never typed
// over. Every change goes through pgDo and comes back as the whole page, with Undo. Those two parts load with this one.
// Drawn with the Graph's part in (lazyPeer): its times (sinceTime, closeDay) and its ⋯ menus (.fact-menu).
const pgView=$('#pages');let pagesShown=null,pagesList=null,pgAsk=0,pgBusy=0,pgSaid='',pgSay=null,pgStarts=[],pgLate=false,pgTimer=0,pgRead=0;
const pgParts=Promise.all([lazyPart('pageblocks'),lazyPart('pagechange')]);
const pgPost=a=>sharePost('living_page',a);
const PG_DAYS=()=>[[7,t('Last 7 days')],[30,t('Last 30 days')],[90,t('Last 90 days')],[365,t('Last 12 months')]];
const pgDays=n=>PG_DAYS().find(([d])=>d===n)?.[1]||t('Last {} days',n);
const pgNum=(v,u)=>Number(v).toLocaleString(DL,u==='%'?{minimumFractionDigits:1,maximumFractionDigits:1}:{maximumFractionDigits:1})+u;
const pgBlock=key=>pagesShown.blocks.find(b=>b.key===key);
const pgOops=e=>{errCaught(e);toast(e.message,true)};
async function pagesDraw(again){const v=pgView,id=/^#pages\/(\d+)$/.exec(location.hash)?.[1],ask=++pgAsk;if(!again){pgSay=null;pgSaid=''}
 try{const [got]=await Promise.all([pgPost(id?{op:'read',id:'note:'+id}:{op:'list'}),pgParts]);if(ask!==pgAsk)return;
  if(id)pgTake(got);else{pagesShown=null;pagesList=got;setHTML(v,pagesIndex(got))}}
 catch(e){if(ask!==pgAsk||again)return;errCaught(e);pagesShown=null;setHTML(v,html`<div class="empty graph-load-failed" role="alert"><div><strong>${t('Couldn’t load this page.')}</strong></div><button data-pg="again">${t('Try again')}</button></div>`)}
 pageHead();pgFit()}
// A page as the Machine gave it, on screen. One that waits for a service looks again by itself
function pgTake(got){pagesShown=got.page;pgStarts=got.starts||[];pgRead=Date.now();const w=pagesShown.wants;if(w?.why==='data'&&!pgSay)pgSaid=w.say;pgPaint();pageHead();
 document.title='The Machine · '+(pagesShown.title||t('New page'));clearTimeout(pgTimer);if(w&&w.why!=='data'||pagesShown.services.some(s=>s.state==='reading'))pgTimer=setTimeout(pgAgain,15000)}
const pgAgain=()=>{if(!pgView.hidden&&pagesShown&&!pgBusy&&!pgEditing())pagesDraw(true)};
addEventListener('visibilitychange',()=>{if(!document.hidden&&Date.now()-pgRead>60000)pgAgain()});
const pgEditing=()=>document.activeElement?.matches('#pages textarea,.pg-name textarea')&&(document.activeElement.id!=='pg-ask'||document.activeElement.value);
// The list, and a new page: a blank one, at once
const pagesIndex=p=>p.items.length?html`<div class="list pg-list">${p.items.map(x=>html`<a href="#pages/${x.id.slice(5)}"><span>${x.name||t('New page')}</span><small>${htmlT('Changed {}',sinceTime(x.changed))}</small></a>`)}</div>`
 :html`<div class="empty all-clear pg-none"><img class="sticker" src="brand/thinking.webp" alt=""><div><strong>${t('No pages yet.')}</strong>${t('Your numbers and your own words on one page. You say what it shows.')}</div><button class="primary" data-pg="new">${t('New page')}</button></div>`;
function pagesHead(){const n=pagesShown;
 if(!n)return html`<div><h2 class="page-title">${t('Pages')}</h2></div>${pagesList?.items.length?html`<div class="head-modes"><button class="ghost head-new" data-pg="new">+ ${t('New page')}</button></div>`:''}`;
 return html`<div class="pg-top"><a class="page-back" href="#pages">${t('Pages')}</a>
 <div class="pg-name"><textarea class="page-title" rows="1" data-pg-title maxlength="120" aria-label="${t('Page name')}" placeholder="${t('New page')}">${n.title}</textarea>
 <details class="fact-menu"><summary aria-label="${t('Page actions')}" title="${t('Actions')}">⋯</summary><div class="fact-menu-list" role="menu">
 ${n.undo?html`<button type="button" role="menuitem" data-pg="undo">${t('Undo last change')}</button>`:''}<button type="button" role="menuitem" class="danger" data-pg="drop">${t('Delete page')}</button></div></details></div>
 <div class="pg-sub">${pgSources(n)}${n.timed?pgPeriod(n.days):''}</div></div>`}
const PG_SEND=raw('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M6 11l6-6 6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>');
// Never redrawn under the owner's hands: while they type in it, the page waits until they leave the field (pgLate)
function pgPaint(){const n=pagesShown,on=document.activeElement,keep=on?.id==='pg-ask'&&!pgBusy;
 if(pgView.contains(on)&&on.matches('textarea:not(#pg-ask)')){pgLate=true;return pgTell()}pgLate=false;
 setHTML(pgView,html`<div class="pg">${n.wants?pgWants(n.wants):''}${n.blocks.map(pgCard)}
 <textarea class="pg-write" rows="1" data-pg-write placeholder="${n.blocks.length||n.wants?t('Write something'):t('Write here, or say below what this page should show')}" aria-label="${t('Write something')}"></textarea></div>
 <form class="pg-say" data-pg-say>${n.blocks.length||n.wants||pgBusy||pgSay||!pgStarts.length?'':html`<div class="chat-picks">${pgStarts.map(s=>html`<button type="button" class="chat-say" data-pg="start">${s}</button>`)}</div>`}
 <div class="pg-note" role="status"></div>
 <div class="chat-box"><textarea id="pg-ask" rows="1" maxlength="1000" placeholder="${n.blocks.length?t('Say what to change'):t('What should this page show?')}" aria-label="${t('Say what to change')}"${pgBusy?html` readonly`:''}>${keep?on.value:pgSaid}</textarea>
 <button class="chat-send" aria-label="${t('Change')}" title="${t('Change')}">${PG_SEND}</button></div></form>`);
 pgTell();pgFit();pgView.querySelectorAll('.pg-plot').forEach(pgPlot);if(keep)$('#pg-ask').focus()}
const pgFit=()=>{pgView.style.setProperty('--pg-top',Math.round(pgView.getBoundingClientRect().top+scrollY)+'px');for(const x of document.querySelectorAll('#pages textarea,.pg-name textarea')){x.style.height='0';x.style.height=x.scrollHeight+'px'}
 const b=pgView.querySelector('.chat-send');if(b)b.disabled=!!pgBusy||!$('#pg-ask').value.trim()};
const PG_ACT={new:async()=>{const p=await pgPost({op:'new'});location.hash='pages/'+p.id.slice(5)},again:()=>pagesDraw(),resend:()=>pgAskSend(),
 go:el=>{location.hash=el.dataset.to},source:el=>{const m=pagesShown.messages.find(m=>m.id===+el.dataset.id);msgOpen({id:m.id,kind:m.kind,title:m.title})},
 undo:async()=>{const r=await pgPost({op:'undo',id:pagesShown.id});pgSay=t('Undone');pgTake(r);pgFit()},
 start:el=>{$('#pg-ask').value=el.textContent;pgAskSend()},
 drop:async()=>{const id=pagesShown.id;await pgPost({op:'drop',id});location.hash='pages';toast(t('Page deleted'));const u=make('button',{type:'button'},t('Undo'));u.onclick=()=>pgPost({op:'back',id}).then(()=>{location.hash='pages/'+id.slice(5)},pgOops);$('#toast').append(' ',u);toastFor(8000)}};
document.addEventListener('click',async e=>{const el=e.target.closest('[data-pg]');if(!el||pgView.hidden)return;const a=el.dataset.pg;el.closest('.fact-menu')?.removeAttribute('open');
 try{PG_ACT[a]?await PG_ACT[a](el):await pgTapped(a,el)}catch(x){pgOops(x)}});
document.addEventListener('input',e=>{if(e.target.closest?.('#pages,.pg-name'))pgFit()});
document.addEventListener('keydown',e=>{if(e.target.id==='pg-ask'&&e.key==='Enter'&&!e.shiftKey&&!e.isComposing){e.preventDefault();pgAskSend()}});
pgView.addEventListener('submit',e=>{e.preventDefault();pgAskSend()});
let pgWide=0;new ResizeObserver(()=>{if(pgView.clientWidth===pgWide||pgView.hidden||!pagesShown)return;pgWide=pgView.clientWidth;pgView.querySelectorAll('.pg-plot').forEach(pgPlot);pgFit()}).observe(pgView);
