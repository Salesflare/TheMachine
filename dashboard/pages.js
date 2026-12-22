// Pages (page_shape.py, its own sidebar item): a page the owner shapes by saying it (the field at the bottom) or by hand.
// Its blocks say what to show; their numbers come with the page (page.blocks[].series, tiles, rows) and are never typed
// over. Every change goes through pgDo and comes back as the whole page, with Undo. Drawn with the Graph's part in
// (shell-page-head.js pagesView): its times (sinceTime) and its ⋯ menus (.fact-menu).
const pgView=$('#pages');let pagesShown=null,pagesList=null,pgAsk=0,pgBusy=false,pgSaid='',pgSay=null,pgAt=null,pgStarts=[];
const pgPost=a=>sharePost('living_page',a);
const PG_DAYS=()=>[[7,t('Last 7 days')],[30,t('Last 30 days')],[90,t('Last 90 days')],[365,t('Last 12 months')]];
const pgDays=n=>PG_DAYS().find(([d])=>d===n)?.[1]||t('Last {} days',n);
const pgNum=(v,u)=>Number(v).toLocaleString(DL,u==='%'?{minimumFractionDigits:1,maximumFractionDigits:1}:{})+u;
const pgBlock=key=>pagesShown.blocks.find(b=>b.key===key);
async function pagesDraw(){const v=pgView,id=/^#pages\/(\d+)$/.exec(location.hash)?.[1],ask=++pgAsk;pgSay=null;pgSaid='';
 try{const got=await pgPost(id?{op:'read',id:'note:'+id}:{op:'list'});if(ask!==pgAsk)return;
  if(id){pagesShown=got.page;pgStarts=got.starts;pgPaint()}else{pagesShown=null;pagesList=got;setHTML(v,pagesIndex(got))}}
 catch(e){if(ask!==pgAsk)return;errCaught(e);pagesShown=null;setHTML(v,html`<div class="empty graph-load-failed" role="alert"><div><strong>${t('Couldn’t load this page.')}</strong></div><button data-pg="again">${t('Try again')}</button></div>`)}
 pageHead();pgTitle();pgFit()}
const pgTitle=()=>{if(pagesShown)document.title='The Machine · '+(pagesShown.title||t('New page'))};
// The list, and a new page: a blank one, at once
const pagesIndex=p=>p.items.length?html`<div class="list pg-list">${p.items.map(x=>html`<a href="#pages/${x.id.slice(5)}"><span>${x.name}</span><small>${htmlT('Changed {}',sinceTime(x.changed))}</small></a>`)}</div>`
 :html`<div class="empty all-clear pg-none"><img class="sticker" src="brand/thinking.webp" alt=""><div><strong>${t('No pages yet.')}</strong>${t('Your numbers and your own words on one page. You say what it shows.')}</div><button class="primary" data-pg="new">${t('New page')}</button></div>`;
async function pagesNew(){try{const p=await pgPost({op:'new'});location.hash='pages/'+p.id.slice(5)}catch(e){errCaught(e);toast(e.message,true)}}
function pagesHead(){const n=pagesShown;
 if(!n)return html`<div><h2 class="page-title">${t('Pages')}</h2></div>${pagesList?.items.length?html`<div class="head-modes"><button class="ghost head-new" data-pg="new">+ ${t('New page')}</button></div>`:''}`;
 return html`<div class="pg-top"><a class="page-back" href="#pages">${t('Pages')}</a>
 <div class="pg-name"><textarea class="page-title" rows="1" data-pg-title maxlength="120" aria-label="${t('Page name')}" placeholder="${t('New page')}">${n.title}</textarea>
 <details class="fact-menu"><summary aria-label="${t('Page actions')}" title="${t('Actions')}">⋯</summary><div class="fact-menu-list" role="menu">
 ${n.undo?html`<button type="button" role="menuitem" data-pg="undo">${t('Undo last change')}</button>`:''}<button type="button" role="menuitem" class="danger" data-pg="drop">${t('Delete page')}</button></div></details></div>
 <div class="pg-sub">${pgSources(n)}${n.timed&&!n.services.some(s=>s.state==='reading')?pgPeriod(n.days):''}</div></div>`}
// Where the numbers come from and how fresh they are: once for the whole page, the rest on a tap
function pgSources(n){if(!n.services.length)return '';const off=n.services.find(s=>s.state==='off');
 if(off)return html`<p class="page-sub pg-off">${t('{} can’t be read since {}. These are its last numbers.',off.name,closeDay(off.since))} <a href="#connections">${t('Reconnect')}</a></p>`;
 const reads=n.services.filter(s=>s.state==='reading').map(s=>s.name);if(reads.length)return html`<p class="page-sub">${t('{} is still reading. This page fills in by itself.',reads.join(', '))}</p>`;
 const old=n.services.reduce((a,s)=>s.updated&&(!a||s.updated<a)?s.updated:a,'');
 return html`<details class="page-sub pg-src"><summary>${n.services.map(s=>s.name).join(', ')}${old?html` · ${sinceTime(old)}`:''}</summary>
 <dl>${n.services.map(s=>html`<dt>${s.name}</dt><dd>${s.first?t('Numbers from {} to {}',closeDay(s.first),closeDay(s.last)):t('No numbers yet')} · <a href="#connect=${s.id}">${t('Open connection')}</a></dd>`)}</dl></details>`}
const PG_SEND=raw('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M6 11l6-6 6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>');
function pgPaint(){const n=pagesShown,keep=!pgBusy&&document.activeElement?.closest?.('.pg-say')&&$('#pg-ask')?.value;
 setHTML(pgView,html`<div class="pg">${n.blocks.map(pgCard)}
 <textarea class="pg-write" rows="1" data-pg-write placeholder="${n.blocks.length?t('Write something'):t('Write here, or say below what this page should show')}" aria-label="${t('Write something')}"></textarea></div>
 <form class="pg-say" data-pg-say>${n.blocks.length||pgSay||!pgStarts.length?'':html`<div class="chat-picks">${pgStarts.map(s=>html`<button type="button" class="chat-say" data-pg="start">${s}</button>`)}</div>`}
 <div class="pg-note" role="status">${pgSay||''}</div>
 <div class="chat-box"><textarea id="pg-ask" rows="1" maxlength="1000" placeholder="${n.blocks.length?t('Say what to change'):t('What should this page show?')}" aria-label="${t('Say what to change')}">${keep||pgSaid}</textarea>
 <button class="chat-send" aria-label="${t('Change')}" title="${t('Change')}" disabled>${PG_SEND}</button></div></form>`);
 pgFit();pgSendable();pgView.querySelectorAll('.pg-plot').forEach(pgPlot);
 if(keep!=null&&keep!==false)$('#pg-ask').focus()}
const pgSendable=()=>{const b=pgView.querySelector('.pg-say .chat-send');if(b)b.disabled=pgBusy||!$('#pg-ask').value.trim()};
const pgFit=()=>{pgView.style.setProperty('--pg-top',Math.round(pgView.getBoundingClientRect().top+scrollY)+'px');for(const x of document.querySelectorAll('#pages textarea,.pg-name textarea')){x.style.height='0';x.style.height=x.scrollHeight+'px'}};
// One block. Its ⋯ opens its actions, and dragged it moves the block
const pgMenu=(b,i)=>html`<details class="fact-menu pg-grip"><summary aria-label="${t('Actions for: {}',b.title||b.name||b.text?.slice(0,40)||t('List'))}" title="${t('Drag to move, tap for more')}">⋯</summary><div class="fact-menu-list" role="menu">
 ${i?html`<button type="button" role="menuitem" data-pg="up">${t('Move up')}</button>`:''}${i<pagesShown.blocks.length-1?html`<button type="button" role="menuitem" data-pg="down">${t('Move down')}</button>`:''}
 ${b.type==='text'?'':html`<button type="button" role="menuitem" data-pg="name">${t('Rename')}</button>`}
 ${b.type==='chart'&&!b.wait?html`<button type="button" role="menuitem" data-pg="as">${b.as==='table'?t('Show as a line'):t('Show as a table')}</button><button type="button" role="menuitem" data-pg="own">${b.days?t('Same period as the page'):t('Its own period')}</button>`:''}
 ${b.type==='list'&&b.items.some(x=>!x.done&&!x.todo)?html`<button type="button" role="menuitem" data-pg="todos">${t('Add open ones to To-dos')}</button>`:''}
 <button type="button" role="menuitem" class="danger" data-pg="remove">${t('Remove')}</button></div></details>`;
// The page's period, once for all of it; a chart given its own shows that in its head
const pgPeriod=now=>html`<select class="pg-days" data-pg-days aria-label="${t('Period')}">${PG_DAYS().some(([d])=>d===now)?'':html`<option value="${now}" selected>${pgDays(now)}</option>`}${PG_DAYS().map(([d,s])=>html`<option value="${d}"${d===now?html` selected`:''}>${s}</option>`)}</select>`;
function pgCard(b,i){
 if(b.type==='text')return html`<section class="pg-b pg-text" data-key="${b.key}"><textarea rows="1" data-pg-text aria-label="${t('Your text')}">${b.text}</textarea>${pgMenu(b,i)}</section>`;
 const name=b.title||b.name;
 return html`<section class="pg-b pg-card pg-${b.type}${b.wait?' pg-empty':''}" data-key="${b.key}"><div class="pg-h"><h3>${b.type==='list'?b.title||t('List'):name}</h3>${b.days&&!b.wait?pgPeriod(b.days):''}${pgMenu(b,i)}</div>${b.wait?'':PG_BODY[b.type](b)}</section>`}
// How a number moved, in words: "down from 21.2% to 8.0% in 30 days"
const pgWay=(a,z)=>z>a?'up':z<a?'down':'';
const pgTone=(b,way)=>!way||!b.good?'':way===b.good?' good':' bad';
function pgMoved(b,c,both){if(!c)return '';const [a,z,days]=c,way=pgWay(a,z),from=pgNum(a,b.unit),to=pgNum(z,b.unit);  // both: a whole sentence; else short, the period stands at the top
 return html`<span class="pg-way${pgTone(b,way)}">${way?html`<i aria-hidden="true">${way==='up'?'↑':'↓'}</i>`:''}${!way?t('unchanged'):both?t(way==='up'?'Up from {} to {} in {} days':'Down from {} to {} in {} days',from,to,days):t(way==='up'?'up from {}':'down from {}',from)}</span>`}
const PG_BODY={
 numbers:b=>html`<div class="pg-tiles">${b.tiles.map(x=>html`<div><small>${x.name}</small><strong>${pgNum(x.value,x.unit)}</strong>${pgMoved(x,x.change)}${x.rank?html`<small>${t('No. {} of {} brands',x.rank[0],x.rank[1])}</small>`:''}</div>`)}</div>`,
 chart:b=>{const own=b.series[0].points,c=own.length>1?[own[0][1],own.at(-1)[1],own.length]:null;
  return html`<p class="pg-lead">${pgMoved(b,c,true)}</p>
  ${b.as==='table'?html`<div class="pg-scroll pg-tall"><table><thead><tr><th>${t('Day')}</th>${b.series.map(s=>html`<th>${s.name}</th>`)}</tr></thead><tbody>${own.map((p,i)=>html`<tr><td>${closeDay(p[0])}</td>${b.series.map(s=>html`<td>${s.points[i]?pgNum(s.points[i][1],b.unit):''}</td>`)}</tr>`).reverse()}</tbody></table></div>`:html`<div class="pg-plot" data-plot="${b.key}"></div>`}
  <div class="pg-legend">${b.as==='table'?'':html`<time class="pg-at"></time>`}${b.series.map((s,i)=>html`<span class="pg-line s${pgHue(b,s.name)}"><i></i>${s.name}${b.as==='table'?'':html` <b data-at="${i}"></b>`}${i?html`<button type="button" data-pg="without" data-brand="${s.name}" aria-label="${t('Remove {} from the chart',s.name)}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7l10 10M17 7L7 17"/></svg></button>`:''}</span>`)}
  ${b.others.length?html`<details class="fact-menu pg-with"><summary>+ ${t('Compare')}</summary><div class="fact-menu-list pg-pick" role="menu">${b.others.map(o=>{const on=b.with.includes(o),full=!on&&b.with.length>=3;
   return html`<button type="button" role="menuitemcheckbox" aria-checked="${on}"${full?html` aria-disabled="true"`:''} data-pg="${on?'without':'with'}" data-brand="${o}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg><span>${o}</span></button>`})}</div></details>`:''}</div>
  ${b.from_?html`<p class="pg-wait">${t('Its numbers start on {}.',closeDay(b.from_))}</p>`:''}`},
 table:b=>html`<div class="pg-scroll"><table><thead><tr>${b.columns.map(c=>html`<th>${c}</th>`)}</tr></thead><tbody>${b.rows.map(r=>html`<tr${r[0]===b.own?html` class="pg-own"`:''}>${r.map((c,j)=>html`<td>${Array.isArray(c)?pgMoved({unit:c[3]||'',good:c[4]},c):b.dated&&/^\d{4}-\d\d-\d\d$/.test(c)?closeDay(c):c}</td>`)}</tr>`)}</tbody></table></div>`,
 list:b=>html`<div class="pg-items">${b.items.map((x,i)=>html`<div><input type="checkbox" data-pg-done="${i}" aria-label="${x.text}"${x.done?html` checked`:''}><textarea rows="1" data-pg-item="${i}" aria-label="${t('Item')}">${x.text}</textarea>${x.todo?html`<a href="#inbox">${t('In To-dos')}</a>`:''}</div>`)}
 <div><i></i><textarea rows="1" data-pg-item="${b.items.length}" placeholder="${t('Add an item')}" aria-label="${t('Add an item')}"></textarea></div></div>`};
// A brand keeps its color whatever else is on the chart: the place it was added in while it stays
const pgHues=new Map();function pgHue(b,name){if(name===b.own)return 0;const m=pgHues.get(b.key)||new Map();pgHues.set(b.key,m);for(const k of [...m.keys()])if(!b.with.includes(k))m.delete(k);
 if(!m.has(name))m.set(name,[1,2,3].find(h=>![...m.values()].includes(h))||3);return m.get(name)}
// The chart: a scale at the left, days below, the day under the finger (or the newest) in the names below it
function pgPlot(box){const b=pgBlock(box.dataset.plot),w=box.clientWidth,h=w<500?190:240;if(!b||!w)return;
 const all=b.series.flatMap(s=>s.points.map(p=>p[1])),top=Math.max(...all),n=b.series[0].points.length,raw10=10**Math.floor(Math.log10(top/3||1)),step=[1,2,2.5,5,10].map(x=>x*raw10).find(x=>x*4>=top)||top,ticks=[];for(let v=0;ticks.length<2||v-step<top;v+=step)ticks.push(v);
 const L=36,R=8,T=10,B=24,x=i=>L+(w-L-R)*(n>1?i/(n-1):.5),y=v=>T+(h-T-B)*(1-v/ticks.at(-1)),days=b.series[0].points.map(p=>p[0]);
 const at=[0,Math.round((n-1)/2),n-1].filter((v,i,a)=>a.indexOf(v)===i);
 setHTML(box,html`<svg width="${w}" height="${h}" role="img" aria-label="${b.title||b.name}" tabindex="0">${ticks.map(v=>html`<path class="grid" d="M${L} ${y(v)}H${w-R}"/><text x="${L-8}" y="${y(v)+4}" text-anchor="end">${v.toLocaleString(DL)}${b.unit}</text>`)}
 ${at.map((i,k)=>html`<text x="${x(i)}" y="${h-4}" text-anchor="${k===0?'start':i===n-1?'end':'middle'}">${closeDay(days[i])}</text>`)}
 ${b.series.map(s=>html`<polyline class="s${pgHue(b,s.name)}" points="${s.points.map((p,i)=>x(i)+','+y(p[1])).join(' ')}"/>`).reverse()}
 <g class="mark"><path class="hair"/>${b.series.map(s=>html`<circle class="s${pgHue(b,s.name)}" r="4.5"/>`)}</g></svg>`);
 const svg=box.firstElementChild,card=box.closest('.pg-b');let now=n-1;
 const show=(i,held)=>{now=Math.max(0,Math.min(n-1,i));svg.querySelector('.hair').setAttribute('d',held?`M${x(now)} ${T}V${h-B}`:'');
  svg.querySelectorAll('circle').forEach((c,k)=>{const p=b.series[k].points[now];c.setAttribute('cx',x(now));c.setAttribute('cy',y(p[1]))});
  card.querySelector('.pg-at').textContent=closeDay(days[now]);card.querySelectorAll('[data-at]').forEach(e=>e.textContent=pgNum(b.series[e.dataset.at].points[now][1],b.unit))};
 const near=e=>show(Math.round((e.clientX-svg.getBoundingClientRect().left-L)/(w-L-R)*(n-1)),true);
 svg.onpointerdown=svg.onpointermove=near;svg.onpointerleave=e=>{if(e.pointerType==='mouse')show(n-1)};svg.onfocus=()=>show(now,true);svg.onblur=()=>show(n-1);
 svg.onkeydown=e=>{const d={ArrowLeft:-1,ArrowRight:1}[e.key];if(d){e.preventDefault();show(now+d,true)}};show(n-1)}
let pgSaving,pgWide=0;new ResizeObserver(()=>{if(pgView.clientWidth===pgWide||pgView.hidden)return;pgWide=pgView.clientWidth;pgView.querySelectorAll('.pg-plot').forEach(pgPlot);pgFit()}).observe(pgView);
// What a change did, in a few words, next to Undo
function pgDone(done,fresh){if(fresh&&done.some(d=>d[0]==='added'))return t('Page made');if(done.length>1)return t('{} changes made',done.length);
 const [what,x]=done[0];if(what==='period')return pgDays(x);const b=pgBlock(x),name=b&&(b.title||b.name||t(b.type==='list'?'List':'Text'));
 return what==='added'?t('Added: {}',name):what==='removed'?t('Removed: {}',x):what==='moved'?t('Moved: {}',name):what==='renamed'?t('Renamed'):t('Changed: {}',name)}
async function pgUndo(){try{const r=await pgPost({op:'undo',id:pagesShown.id});pagesShown=r.page;pgSay=t('Undone');pgPaint();pageHead();pgTitle();pgFit()}catch(e){errCaught(e);toast(e.message,true)}}
// The one way a page changes: ops from a tap, or the owner's sentence (say). quiet: their own typing, already on screen
async function pgDo(ask,quiet){const id=pagesShown.id;
 const r=await pgPost({op:'shape',id,...ask});if(pagesShown?.id!==id)return r;const old=pagesShown;pagesShown=r.page;
 if(quiet){pageHead();return r}
 const did=r.done.length?html`${pgDone(r.done,ask.say&&!old.blocks.length)} <button type="button" class="link" data-pg="undo">${t('Undo')}</button>`:'';
 pgSay=did&&r.cannot?html`<div>${did}</div><div>${pgCannot(r.cannot)}</div>`:did||(r.cannot?pgCannot(r.cannot):null);pgPaint();pageHead();pgTitle();pgFit();
 if(r.done.length){const el=r.done.map(d=>pgView.querySelector(`[data-key="${CSS.escape(String(d[1]))}"]`)).find(Boolean);
  if(el&&old.blocks.length){el.scrollIntoView({block:'nearest'});if(ask.say){el.classList.add('flash');setTimeout(()=>el.classList.remove('flash'),1700)}}}
 return r}
const pgTap=ops=>pgDo({ops}).catch(e=>{errCaught(e);toast(t('That change wasn’t saved. Try again.'),true)});
// Why (part of) a sentence couldn't be done, and the one thing that helps
function pgCannot(c){const s=c.service;
 return c.why==='connect'?html`${t('Connect {} to show this.',c.name)} <a href="#connect=${s}">${t('Connect {}',c.name)}</a>`
 :c.why==='brand'?html`${t('{} doesn’t follow {}. It follows {}.',c.name,c.what,c.has)}`
 :c.why==='many'?t('A chart compares up to {} at once.',c.what):c.why==='question'?t('This field changes the page. Ask questions in chat.')
 :c.why==='unclear'&&c.what?html`${c.what}`:html`${t('Nothing about that in what you connected.')} <a href="#connections">${t('Open Connections')}</a>`}
async function pgAskSend(){const f=$('#pg-ask'),say=f.value.trim();if(!say||pgBusy)return;pgBusy=true;pgSaid=say;f.readOnly=true;pgSendable();
 const note=pgView.querySelector('.pg-note');setHTML(note,html`<span class="pg-work">${pagesShown.blocks.length?t('Changing the page…'):t('Making the page…')}</span>`);f.blur();
 try{pgSaid='';await pgDo({say})}
 catch(e){errCaught(e);pgSaid=say;pgSay=html`${t('That didn’t work, so nothing changed.')} <button type="button" class="link" data-pg="resend">${t('Try again')}</button>`;pgPaint()}
 finally{pgBusy=false;pgSendable()}}
// The owner's own words: saved when they leave the field or pause, never redrawn under their hands
const pgLines=s=>s.split('\n').map(x=>/^\s*(?:[-*•]|\[ ?\])\s+(.+)/.exec(x)?.[1]);
async function pgWrote(el){const v=el.value.trim(),card=el.closest('[data-key]'),b=card&&pgBlock(card.dataset.key),d=el.dataset;
 try{
  if('pgTitle' in d){if(v&&v!==pagesShown.title){await pgDo({ops:[{op:'rename',title:v}]},true);pgTitle()}else if(!v)el.value=pagesShown.title;return}
  if('pgWrite' in d){if(!v)return;el.value='';const items=pgLines(v);await pgDo({ops:[items.every(Boolean)?{op:'add',type:'list',items}:{op:'add',type:'text',text:v}]});return}
  if('pgText' in d){if(v===b.text)return;await pgTapWait(v?[{op:'set',key:b.key,text:v}]:[{op:'remove',key:b.key}],!!v);return}
  if('pgItem' in d){const i=+d.pgItem,items=b.items.map(x=>({...x}));if(v===(items[i]?.text||''))return;
   if(!v)items.splice(i,1);else if(items[i])items[i].text=v;else items.push({text:v});
   await pgTapWait(items.length?[{op:'set',key:b.key,items}]:[{op:'remove',key:b.key}],!!v&&i<b.items.length)}}
 catch(e){errCaught(e);toast(t('That change wasn’t saved. Try again.'),true)}}
const pgTapWait=(ops,quiet)=>pgDo({ops},quiet);
function pgRename(card,b){const h=card.querySelector('h3'),x=make('textarea',{rows:'1','aria-label':t('Name'),maxlength:'100'});x.value=b.title||(b.type==='list'?'':b.name);h.replaceChildren(x);pgFit();x.focus();x.select();let off=false;
 const end=save=>{if(off)return;off=true;const v=x.value.trim();if(save&&v!==(b.title||b.name||''))pgTap([{op:'set',key:b.key,title:v}]);else pgPaint()};
 x.onblur=()=>end(true);x.onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();end(true)}if(e.key==='Escape')end(false)}}
const PG_ACT={new:()=>pagesNew(),again:()=>pagesDraw(),undo:()=>pgUndo(),resend:()=>pgAskSend(),
 start:el=>{$('#pg-ask').value=el.textContent;pgAskSend()},
 drop:async()=>{const id=pagesShown.id;await pgPost({op:'drop',id});location.hash='pages';toast(t('Page deleted'));const u=make('button',{type:'button'},t('Undo'));u.onclick=async()=>{await pgPost({op:'back',id});location.hash='pages/'+id.slice(5)};$('#toast').append(' ',u);toastFor(8000)}};
const PG_ON={up:(b,i)=>[{op:'move',key:b.key,to:i-1}],down:(b,i)=>[{op:'move',key:b.key,to:i+1}],remove:b=>[{op:'remove',key:b.key}],
 own:b=>[{op:'set',key:b.key,days:b.days?null:pagesShown.days}],
 as:b=>[{op:'set',key:b.key,as:b.as==='table'?'line':'table'}],with:(b,i,el)=>[{op:'set',key:b.key,with:[...b.with,el.dataset.brand]}],
 without:(b,i,el)=>[{op:'set',key:b.key,with:b.with.filter(x=>x!==el.dataset.brand)}]};
document.addEventListener('click',async e=>{const el=e.target.closest('[data-pg]');if(!el||pgView.hidden||el.getAttribute('aria-disabled')==='true')return;const a=el.dataset.pg;el.closest('details')?.removeAttribute('open');
 try{if(PG_ACT[a])return await PG_ACT[a](el);const card=el.closest('[data-key]'),b=pgBlock(card.dataset.key),i=pagesShown.blocks.indexOf(b);
  if(a==='name')return pgRename(card,b);
  if(a==='todos'){const r=await pgPost({op:'todos',id:pagesShown.id,key:b.key});pagesShown=r.page;pgPaint();return toast(t(r.made===1?'{} to-do added':'{} to-dos added',r.made))}
  pgTap(PG_ON[a](b,i,el))}catch(x){errCaught(x);toast(x.message,true)}});
document.addEventListener('focusout',e=>{if(e.target.matches?.('[data-pg-title],[data-pg-write],[data-pg-text],[data-pg-item]'))pgSaving=pgWrote(e.target)});
document.addEventListener('input',e=>{if(e.target.closest?.('#pages,.pg-name')){pgFit();pgSendable()}});
document.addEventListener('keydown',e=>{const x=e.target;if(e.isComposing||!x.matches?.('#pages textarea,.pg-name textarea'))return;
 if(e.key==='Enter'&&!e.shiftKey&&x.id==='pg-ask'){e.preventDefault();return pgAskSend()}
 if(e.key==='Enter'&&'pgTitle' in x.dataset){e.preventDefault();x.blur()}
 if(e.key==='Enter'&&'pgItem' in x.dataset){e.preventDefault();const key=x.closest('[data-key]').dataset.key,i=+x.dataset.pgItem+1;x.blur();pgSaving?.then(()=>pgView.querySelector(`[data-key="${key}"] [data-pg-item="${i}"]`)?.focus())}});
pgView.addEventListener('submit',e=>{e.preventDefault();pgAskSend()});
document.addEventListener('change',e=>{const x=e.target;if(pgView.hidden||!pagesShown)return;if('pgDays' in x.dataset&&!x.closest('[data-key]'))return pgTap([{op:'period',days:+x.value}]);const card=x.closest('[data-key]'),b=card&&pgBlock(card.dataset.key);if(!b)return;
 if('pgDays' in x.dataset)pgTap([{op:'set',key:b.key,days:+x.value}]);
 if(x.dataset.pgDone!=null)pgDo({ops:[{op:'set',key:b.key,items:b.items.map((it,i)=>i===+x.dataset.pgDone?{...it,done:x.checked}:it)}]},true).catch(err=>{errCaught(err);x.checked=!x.checked;toast(t('That change wasn’t saved. Try again.'),true)})});
// Dragged by its ⋯, a block moves with the finger; a tap (under 6px) opens its menu
{let d=null;
 pgView.addEventListener('pointerdown',e=>{const s=e.target.closest('.pg-grip>summary');if(!s||e.button)return;d={y:e.clientY,id:e.pointerId,s,card:s.closest('.pg-b'),on:false}});
 addEventListener('pointermove',e=>{if(!d||e.pointerId!==d.id)return;if(!d.on){if(Math.abs(e.clientY-d.y)<6)return;d.on=true;d.s.parentNode.open=false;d.card.classList.add('drag');d.from=pagesShown.blocks.indexOf(pgBlock(d.card.dataset.key));d.s.setPointerCapture(e.pointerId)}
  e.preventDefault();const all=[...pgView.querySelectorAll('.pg-b')],mid=c=>{const r=c.getBoundingClientRect();return r.top+r.height/2};
  const past=all.filter(c=>c!==d.card&&mid(c)<e.clientY).at(-1),base=d.card.offsetTop;if(past?past.nextElementSibling!==d.card:all[0]!==d.card){past?past.after(d.card):all[0].before(d.card);d.y+=d.card.offsetTop-base}
  d.card.style.transform=`translateY(${e.clientY-d.y}px)`;const edge=80;if(e.clientY<edge)scrollBy(0,-12);else if(e.clientY>innerHeight-edge)scrollBy(0,12)});
 const up=e=>{if(!d||e.pointerId!==d.id)return;const g=d;d=null;if(!g.on)return;g.card.classList.remove('drag');g.card.style.transform='';
  g.s.addEventListener('click',c=>c.preventDefault(),{once:true,capture:true});const to=[...pgView.querySelectorAll('.pg-b')].indexOf(g.card);if(to!==g.from)pgTap([{op:'move',key:g.card.dataset.key,to}])};
 addEventListener('pointerup',up);addEventListener('pointercancel',up)}
