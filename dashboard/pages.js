// Pages (living_pages, its own sidebar item): private note pages of typed blocks the Machine keeps up to date. Only
// native controls and text from a validated block reach the document. Drawn with the Graph's part in (shell-page-head.js
// pagesView): its times (sinceTime) and sources (noteSource).
const lpView=$('#pages');let pagesShown=null,pagesList=null,pagesAsk=0,pagesWant=false,pagesTimer=0;
async function pagesDraw(){const v=lpView,id=/^#pages\/(\d+)$/.exec(location.hash)?.[1],ask=++pagesAsk;
 try{const got=id?await request('api/graph?node=note:'+id):await sharePost('living_page',{op:'list'});if(ask!==pagesAsk)return;
  if(id){pagesShown=got;setHTML(v,pageBlocks(got))}else{pagesShown=null;pagesList=got;setHTML(v,pagesIndex(got));if(pagesWant){pagesWant=false;pagesNew()}}}
 catch(e){if(ask!==pagesAsk)return;errCaught(e);pagesShown=null;setHTML(v,html`<div class="empty graph-load-failed" role="alert"><div><strong>${t('Couldn’t load this page.')}</strong></div></div>`)}
 pageHead();if(pagesShown)document.title='The Machine · '+pagesShown.name;
 // one that waits for its source fills in by itself
 clearTimeout(pagesTimer);if(pagesShown?.wait)pagesTimer=setTimeout(()=>{if(!v.hidden&&pagesShown)pagesDraw()},15000)}
// The head: Pages with New page above the list; a page's own name, with Pages to go back, above its blocks
function pagesHead(){const n=pagesShown;
 if(n)return html`<div><a class="page-back" href="#pages">${t('Pages')}</a><h2 class="page-title">${n.name}</h2>${n.wait?'':html`<p class="page-sub">${htmlT('Last refreshed {}',sinceTime(n.updated_at))}</p>`}</div>`;
 return html`<div><h2 class="page-title">${t('Pages')}</h2><p class="page-sub">${t('Kept up to date from your messages and connected services. Only you see them.')}</p></div>
 ${pagesList?.items.length?html`<div class="head-modes"><button class="ghost head-new" data-lp-new>+ ${t('New page')}</button></div>`:''}`}
function pagesIndex(p){
 const offer=p.offer?html`<p class="lp-offer"><button class="link" data-lp-new="${p.offer}">${t('Track decisions and next steps for {} on one page?',p.offer)}</button></p>`:'';
 if(!p.items.length)return html`<div data-lp-form></div><div class="empty all-clear lp-empty"><img class="sticker" src="brand/thinking.webp" alt=""><div><strong>${t('No pages yet.')}</strong>${t('Ask for one in your own words. The Machine keeps it up to date.')}</div>
 <button class="primary" data-lp-new>${t('New page')}</button></div>${offer}`;
 return html`<div data-lp-form></div>${offer}<div class="list lp-list">${p.items.map(x=>html`<a href="#pages/${x.id.slice(5)}"><span>${x.name}</span><small>${htmlT('Updated {}',sinceTime(x.updated_at))}</small></a>`)}</div>`}
function lpLink(n,id,label){
 if(!id)return label;
 if(id.startsWith('event:')){const s=n.sources[id.slice(6)];return s?html`<span class="note-src"><button class="link" data-note-src="${s.id}" data-kind="${s.kind}" data-title="${s.title}">${label}</button></span>`:label}
 if(!id.startsWith('todo:'))return html`<a href="${graphHash(id)}">${label}</a>`;
 const sid=id.slice(5),status=n.statuses[sid];
 return status?html`<a href="#chat=${encodeURIComponent(sid)}">${label} · ${status}</a>`:label}
function lpChart(b){
 // a long series has a dot and a label at its ends only
 const long=b.type==='line'&&b.rows.length>8,ends=(x,i)=>!long||!i||i===b.rows.length-1;
 const vs=b.rows.map(r=>Number(r[1])),low=Math.min(0,...vs),high=Math.max(0,...vs),step=320/vs.length;
 const y=v=>104-92*(v-low)/(high-low||1),x=i=>(i+.5)*step;
 return html`<svg viewBox="0 0 320 116" class="lp-chart" aria-hidden="true">
 <path d="M0 ${y(0)}H320" stroke="currentColor" opacity=".4"/>
 ${b.type==='bar'?vs.map((v,i)=>html`<rect x="${x(i)-step*.31}" y="${y(Math.max(0,v))}" width="${step*.62}" height="${Math.abs(y(v)-y(0))}" rx="3"/>`):
 html`<polyline points="${vs.map((v,i)=>[x(i),y(v)].join(',')).join(' ')}" fill="none" stroke="currentColor" stroke-width="2.5"/>
 ${vs.map((v,i)=>ends(v,i)?html`<circle cx="${x(i)}" cy="${y(v)}" r="4"/>`:'')}`}</svg>
 <div class="lp-scale${long?' lp-ends':''}">${b.rows.filter(ends).map(([k,v])=>html`<span><b>${lpValue(b,v)}</b>${/^\d{4}-\d\d-\d\d$/.test(k)?shortDay(k):k}</span>`)}</div>`}
// A value with the unit its title names last, "Share of answers (%)": 32%, "Spend (EUR)": 32 EUR
function lpValue(b,v){const u=/\(([^()]{1,8})\)\s*$/.exec(b.title)?.[1].trim();return u?v+(u=='%'?'':' ')+u:v}
function lpBody(n,b){
 const link=(i,label)=>lpLink(n,b.refs?.[i],label);
 if(b.columns?.length)return html`<div class="lp-scroll"><table><thead><tr>${b.columns.map(c=>html`<th>${c}</th>`)}</tr></thead>
 <tbody>${b.rows.map((r,i)=>html`<tr>${r.map((c,j)=>html`<td>${j?c:link(i,c)}</td>`)}</tr>`)}</tbody></table></div>`;
 if(['bar','line'].includes(b.type))return lpChart(b);
 if(b.type==='metrics')return html`<div class="lp-metrics">${b.rows.map(([k,v],i)=>html`<div>${link(i,k)}<strong>${v}</strong></div>`)}</div>`;
 return html`${b.rows.map(([a,c],i)=>{
  if(b.type==='timeline')return html`<div class="lp-step"><strong>${a}</strong><span>${link(i,c)}</span></div>`;
  if(b.type==='heading')return html`<h3>${link(i,a)}</h3>`;
  if(b.type==='checklist')return html`<div class="lp-check"><input type="checkbox" aria-label="${a}" data-lp-check="${i}"${b.checked?.includes(i)?html` checked`:''}><span>${link(i,a)}</span>
  ${b.refs?.[i]?.startsWith('todo:')?'':html`<button class="ghost" data-lp-todo="${i}">${t('Add to-do')}</button>`}</div>`;
  return html`<p>${link(i,a)}</p>`})}`}
// No content yet: what it waits for in one line, and the one thing to do
function lpWaiting({state,service,name}){
 const say={connect:()=>t('Connect {} to see this.',name),reading:()=>t('{} is still reading. This page fills in when it’s done.',name),
  stuck:()=>t('{} can’t be read right now. This page fills in when it’s back.',name),nothing:()=>t('Nothing about this yet. This page fills in when something comes in.')};
 const go=state==='connect'?[t('Connect {}',name),'connect='+service]:state==='reading'?null:[t('Open Connections'),'connections'];
 return html`<div class="empty all-clear lp-empty"><img class="sticker" src="brand/thinking.webp" alt=""><div>${say[state]()}</div>
 ${go?html`<button${state==='connect'?html` class="primary"`:''} data-lp-go="${go[1]}">${go[0]}</button>`:''}</div>`}
function pageBlocks(n){
 if(n.wait)return lpWaiting(n.wait);
 return html`<section class="lp-page">${n.blocks.map((b,i)=>html`<article data-lp-block="${i}" class="lp-block lp-${b.type}">
 <div class="lp-head"><h3>${b.title}</h3><button class="link" data-lp-edit>${t('Edit')}</button></div>
 <div class="lp-body">${lpBody(n,b)}</div>
 <footer>${b.pinned?html`<strong>${t('Pinned')}</strong>`:''}<span>${htmlT('Updated {}',sinceTime(b.updated))}</span>
 ${b.sources.length?b.sources.map(id=>noteSource({source:n.sources[id]||{gone:true}})):t('From your request')}</footer></article>`)}</section>`}
async function lpSave(b,changes){
 await sharePost('living_page',{op:'edit',id:pagesShown.id,key:b.key,updated:b.updated,title:b.title,columns:b.columns||[],rows:b.rows,checked:b.checked||[],...changes});
 await pagesDraw()}
// New page: from the head, the empty list or a suggested project (its words filled in), the form above the list
function pagesNew(open=true,project=''){const box=$('[data-lp-form]'),empty=$('.lp-empty');if(!box){pagesWant=open;location.hash='pages';return}
 if(!open){setHTML(box,'');if(empty)empty.hidden=false;return}
 lazyRun('pagesedit',()=>{setHTML(box,lpForm(project));if(empty)empty.hidden=true;box.querySelector('textarea').focus()})}
document.addEventListener('click',e=>{const el=e.target.closest('[data-lp-new],[data-lp-close]');if(!el||$('#pages').hidden)return;
 pagesNew('lpNew' in el.dataset,el.dataset.lpNew)});
lpView.addEventListener('click',async e=>{const src=e.target.closest('[data-note-src]');
 if(src){e.preventDefault();const d=src.dataset;msgOpen({id:Number(d.noteSrc),kind:d.kind,title:d.title});return}
 const el=e.target.closest('button,input');if(!el)return;if(el.dataset.lpGo){location.hash=el.dataset.lpGo;return}
 const card=el.closest('[data-lp-block]');if(!card)return;
 const b=pagesShown.blocks[card.dataset.lpBlock];
 if('lpEdit' in el.dataset){lazyRun('pagesedit',()=>{setHTML(card.querySelector('.lp-body'),lpEditor(b));el.hidden=true});return}
 if('lpCancel' in el.dataset){setHTML(card.querySelector('.lp-body'),lpBody(pagesShown,b));card.querySelector('[data-lp-edit]').hidden=false;return}
 try{
  if(el.dataset.lpCheck!=null){el.disabled=true;await lpSave(b,{checked:[...card.querySelectorAll('input:checked')].map(x=>Number(x.dataset.lpCheck))})}
  if(el.dataset.lpTodo!=null){el.disabled=true;
   const made=await sharePost('card_new',{text:b.rows[el.dataset.lpTodo][0],repeat:false,attach:b.sources});
   location.hash='card='+made.id}
 }catch(err){errCaught(err);el.disabled=false;if(el.type==='checkbox')el.checked=!el.checked;toast(err.message,true)}});
