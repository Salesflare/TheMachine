// Pages (living_pages, its own sidebar item): private note pages of typed blocks the Machine keeps up to date. Only
// native controls and text from a validated block reach the document. Drawn with the Graph's part in (shell-page-head.js
// pagesView): its times (sinceTime) and sources (noteSource).
let pagesShown=null,pagesList=null,pagesAsk=0,pagesWant=false;
async function pagesDraw(){const v=$('#pages-view'),id=/^#pages\/(\d+)$/.exec(location.hash)?.[1],ask=++pagesAsk;
 try{const got=id?await request('api/graph?node=note:'+id):await sharePost('living_page',{op:'list'});if(ask!==pagesAsk)return;
  if(id){pagesShown=got;setHTML(v,pageBlocks(got))}else{pagesShown=null;pagesList=got;setHTML(v,pagesIndex(got));if(pagesWant){pagesWant=false;pagesNew()}}}
 catch(e){if(ask!==pagesAsk)return;errCaught(e);pagesShown=null;setHTML(v,html`<div class="empty graph-load-failed" role="alert"><div><strong>${t('Couldn’t load this page.')}</strong></div></div>`)}
 pageHead();if(pagesShown)document.title='The Machine · '+pagesShown.name}
// The head: Pages with New page above the list; a page's own name, with Pages to go back, above its blocks
function pagesHead(){const n=pagesShown;
 if(n)return html`<div><a class="page-back" href="#pages">${t('Pages')}</a><h2 class="page-title">${n.name}</h2><p class="page-sub">${htmlT('Last refreshed {}',sinceTime(n.updated_at))}</p></div>`;
 return html`<div><h2 class="page-title">${t('Pages')}</h2><p class="page-sub">${t('Kept up to date from your messages. Only you see them.')}</p></div>
 ${pagesList?.items.length?html`<div class="head-modes"><button type="button" class="ghost head-new" data-lp-new>+ ${t('New page')}</button></div>`:''}`}
function pagesIndex(p){
 const offer=p.offer?html`<p class="lp-offer"><button type="button" class="link" data-lp-new="${p.offer}">${t('Track decisions and next steps for {} on one page?',p.offer)}</button></p>`:'';
 const form=html`<form class="lp-new" hidden data-lp-create><label for="lp-request">${t('What should this page track?')}</label>
 <textarea id="lp-request" name="request" required maxlength="500" rows="3" placeholder="${t('For example: compare the quotes from the landscape architects')}"></textarea>
 <div class="actions"><button class="primary">${t('Create page')}</button><button type="button" class="ghost" data-lp-close>${t('Cancel')}</button></div></form>`;
 if(!p.items.length)return html`${form}<div class="empty all-clear lp-empty"><img class="sticker" src="brand/thinking.webp" alt=""><div><strong>${t('No pages yet.')}</strong>${t('Ask for one in your own words. The Machine keeps it up to date.')}</div>
 <button type="button" class="primary" data-lp-new>${t('New page')}</button></div>${offer}`;
 return html`${form}${offer}<div class="list lp-list">${p.items.map(x=>html`<a href="#pages/${x.id.slice(5)}"><span>${x.name}</span><small>${htmlT('Updated {}',sinceTime(x.updated_at))}</small></a>`)}</div>`}
function lpLink(n,id,label){
 if(!id)return label;
 if(id.startsWith('event:')){const s=n.sources[id.slice(6)];return s?html`<button class="link" data-note-src="${s.id}" data-kind="${s.kind}" data-title="${s.title}">${label}</button>`:label}
 if(!id.startsWith('todo:'))return html`<a href="${graphHash(id)}">${label}</a>`;
 const sid=id.slice(5),status=n.statuses[sid];
 return status?html`<a href="#chat=${encodeURIComponent(sid)}">${label} · ${status}</a>`:label}
function lpChart(b){
 const vs=b.rows.map(r=>Number(r[1])),low=Math.min(0,...vs),high=Math.max(0,...vs),step=320/vs.length;
 const y=v=>104-92*(v-low)/(high-low||1),x=i=>(i+.5)*step;
 return html`<svg viewBox="0 0 320 116" class="lp-chart" aria-hidden="true">
 <line x1="0" x2="320" y1="${y(0)}" y2="${y(0)}" stroke="currentColor" opacity=".4"/>
 ${b.type==='bar'?vs.map((v,i)=>html`<rect x="${x(i)-step*.31}" y="${y(Math.max(0,v))}" width="${step*.62}" height="${Math.abs(y(v)-y(0))}" rx="3"/>`):
 html`<polyline points="${vs.map((v,i)=>[x(i),y(v)].join(',')).join(' ')}" fill="none" stroke="currentColor" stroke-width="2.5"/>
 ${vs.map((v,i)=>html`<circle cx="${x(i)}" cy="${y(v)}" r="4"/>`)}`}</svg>
 <div class="lp-scale">${b.rows.map(([k,v])=>html`<span><b>${lpValue(b,v)}</b>${k}</span>`)}</div>`}
// A value with the unit its title names last, "Share of answers (%)": 32%, "Spend (EUR)": 32 EUR
function lpValue(b,v){const u=/\(([^()]{1,8})\)\s*$/.exec(b.title)?.[1].trim();return !u?v:u==='%'?v+'%':v+' '+u}
function lpBody(n,b){
 const link=(i,label)=>lpLink(n,b.refs?.[i],label);
 if(b.columns?.length)return html`<div class="lp-scroll"><table><thead><tr>${b.columns.map(c=>html`<th>${c}</th>`)}</tr></thead>
 <tbody>${b.rows.map((r,i)=>html`<tr>${r.map((c,j)=>html`<td>${j?c:link(i,c)}</td>`)}</tr>`)}</tbody></table></div>`;
 if(['bar','line'].includes(b.type))return lpChart(b);
 if(b.type==='metrics')return html`<div class="lp-metrics">${b.rows.map(([k,v],i)=>html`<div>${link(i,k)}<strong>${v}</strong></div>`)}</div>`;
 return b.rows.map(([a,c],i)=>{
  if(b.type==='timeline')return html`<div class="lp-step"><strong>${a}</strong><span>${link(i,c)}</span></div>`;
  if(b.type==='heading')return html`<h3>${link(i,a)}</h3>`;
  if(b.type==='checklist')return html`<div class="lp-check"><input type="checkbox" aria-label="${a}" data-lp-check="${i}"${b.checked?.includes(i)?html` checked`:''}><span>${link(i,a)}</span>
  ${b.refs?.[i]?.startsWith('todo:')?'':html`<button class="ghost" data-lp-todo="${i}">${t('Add to-do')}</button>`}</div>`;
  return html`<p>${link(i,a)}</p>`})}
function pageBlocks(n){
 return html`<section class="lp-page">${n.blocks.map((b,i)=>html`<article data-lp-block="${i}" class="lp-block lp-${b.type}">
 <div class="lp-head"><h3>${b.title}</h3><button class="link" data-lp-edit>${t('Edit')}</button></div>
 <div class="lp-body">${lpBody(n,b)}</div>
 <footer>${b.pinned?html`<strong>${t('Pinned')}</strong>`:''}<span>${htmlT('Updated {}',sinceTime(b.updated))}</span>
 ${b.sources.length?b.sources.map(id=>noteSource({source:n.sources[id]||{gone:true}})):t('From your request')}</footer></article>`)}</section>`}
function lpEditor(b){
 const field=(s,k)=>html`<textarea rows="1" name="${k}" aria-label="${s}" required>${s}</textarea>`;
 return html`<form data-lp-save>${field(b.title,'title')}${(b.columns||[]).map(v=>field(v,'columns'))}
 ${b.rows.map(r=>html`<div>${r.map(v=>field(v,'cell'))}</div>`)}
 <button>${t('Save and pin')}</button> <button type="button" class="ghost" data-lp-cancel>${t('Cancel')}</button></form>`}
async function lpSave(b,changes){
 await sharePost('living_page',{op:'edit',id:pagesShown.id,key:b.key,updated:b.updated,title:b.title,columns:b.columns||[],rows:b.rows,checked:b.checked||[],...changes});
 await pagesDraw()}
// New page: from the head, the empty list or a suggested project (its words filled in), the form above the list
function pagesNew(open=true,project=''){const f=$('[data-lp-create]'),empty=$('.lp-empty');if(!f){pagesWant=open;location.hash='pages';return}f.hidden=!open;if(empty)empty.hidden=open;
 if(open){if(project)f.elements.request.value=t('Track decisions and next steps for {}',project);f.elements.request.focus()}}
document.addEventListener('click',e=>{const el=e.target.closest('[data-lp-new],[data-lp-close]');if(!el||$('#pages').hidden)return;
 pagesNew(el.hasAttribute('data-lp-new'),el.dataset.lpNew)});
$('#pages-view').addEventListener('click',async e=>{const src=e.target.closest('[data-note-src]');
 if(src){e.preventDefault();const d=src.dataset;msgOpen({id:Number(d.noteSrc),kind:d.kind,title:d.title});return}
 const el=e.target.closest('button,input');if(!el)return;
 const card=el.closest('[data-lp-block]');if(!card)return;
 const b=pagesShown.blocks[card.dataset.lpBlock];
 if(el.hasAttribute('data-lp-edit')){setHTML(card.querySelector('.lp-body'),lpEditor(b));el.hidden=true;return}
 if(el.hasAttribute('data-lp-cancel')){setHTML(card.querySelector('.lp-body'),lpBody(pagesShown,b));card.querySelector('[data-lp-edit]').hidden=false;return}
 try{
  if(el.dataset.lpCheck!=null){el.disabled=true;await lpSave(b,{checked:[...card.querySelectorAll('input:checked')].map(x=>Number(x.dataset.lpCheck))})}
  if(el.dataset.lpTodo!=null){el.disabled=true;
   const made=await sharePost('card_new',{text:b.rows[el.dataset.lpTodo][0],repeat:false,attach:b.sources});
   location.hash='card='+made.id}
 }catch(err){errCaught(err);el.disabled=false;if(el.type==='checkbox')el.checked=!el.checked;toast(err.message,true)}});
$('#pages-view').addEventListener('submit',async e=>{
 const f=e.target.closest('[data-lp-save],[data-lp-create]');if(!f)return;e.preventDefault();
 const btn=f.querySelector('button');btn.disabled=true;
 try{if(f.hasAttribute('data-lp-create')){btn.textContent=t('Building your page…');
   const r=await sharePost('living_page',{op:'create',request:f.elements.request.value});location.hash='pages/'+r.id.slice(5);return}
  const b=pagesShown.blocks[f.closest('[data-lp-block]').dataset.lpBlock],data=new FormData(f),cells=data.getAll('cell');
  await lpSave(b,{title:data.get('title'),columns:data.getAll('columns'),rows:b.rows.map(r=>cells.splice(0,r.length))})
 }catch(err){errCaught(err);btn.disabled=false;if(f.hasAttribute('data-lp-create'))btn.textContent=t('Create page');toast(err.message,true)}});
