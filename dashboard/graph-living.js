// Private pages are note nodes. Only native controls and text from a validated block reach the document.
function livingIndex(p){
 return html`<section class="lp-index"><div class="section-head"><h2>${t('Living pages')}</h2>
 <button data-lp-new>${t('New page')}</button></div>
 ${p.items.map(x=>html`<a href="${graphHash(x.id)}">${x.name}</a>`)}
 ${p.offer?html`<button class="link" data-lp-new="${p.offer}">${t('Track decisions and next steps for {} on one page?',p.offer)}</button>`:''}
 <form hidden data-lp-create><textarea name="request" required maxlength="500" placeholder="${t('What should this page track?')}" aria-label="${t('What should this page track?')}"></textarea><button>${t('Create page')}</button></form></section>`}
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
 <div class="lp-scale">${b.rows.map(([k,v])=>html`<span>${k} <b>${v}</b></span>`)}</div>`}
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
let livingShown;
function livingPage(n){
 livingShown=n;
 return html`<div class="graph-crumbs note-crumbs"><a href="#graph=projects">${t('Projects')}</a></div>
 <section class="lp"><h2>${n.name}</h2><p class="graph-sub">${htmlT('Last refreshed {}',sinceTime(n.updated_at))}</p>
 ${n.blocks.map((b,i)=>html`<article data-lp-block="${i}" class="lp-block lp-${b.type}">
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
 await sharePost('living_page',{op:'edit',id:livingShown.id,key:b.key,updated:b.updated,title:b.title,columns:b.columns||[],rows:b.rows,checked:b.checked||[],...changes});
 await people(graphNode)}
$('#people-view').addEventListener('click',async e=>{
 const el=e.target.closest('button,input');if(!el)return;
 if(el.hasAttribute('data-lp-new')){const f=$('[data-lp-create]');f.hidden=!f.hidden;if(!f.hidden){if(el.dataset.lpNew)f.elements.request.value=t('Track decisions and next steps for {}',el.dataset.lpNew);f.elements.request.focus()}return}
 const card=el.closest('[data-lp-block]');if(!card)return;
 const b=livingShown.blocks[card.dataset.lpBlock];
 if(el.hasAttribute('data-lp-edit')){setHTML(card.querySelector('.lp-body'),lpEditor(b));el.hidden=true;return}
 if(el.hasAttribute('data-lp-cancel')){setHTML(card.querySelector('.lp-body'),lpBody(livingShown,b));card.querySelector('[data-lp-edit]').hidden=false;return}
 try{
  if(el.dataset.lpCheck!=null){el.disabled=true;await lpSave(b,{checked:[...card.querySelectorAll('input:checked')].map(x=>Number(x.dataset.lpCheck))})}
  if(el.dataset.lpTodo!=null){el.disabled=true;
   const made=await sharePost('card_new',{text:b.rows[el.dataset.lpTodo][0],repeat:false,attach:b.sources});
   location.hash='card='+made.id}
 }catch(err){errCaught(err);el.disabled=false;if(el.type==='checkbox')el.checked=!el.checked;toast(err.message,true)}});
$('#people-view').addEventListener('submit',async e=>{
 const f=e.target.closest('[data-lp-save],[data-lp-create]');if(!f)return;e.preventDefault();
 const btn=f.querySelector('button');btn.disabled=true;
 try{if(f.hasAttribute('data-lp-create')){btn.textContent=t('Building your page…');
   const r=await sharePost('living_page',{op:'create',request:f.elements.request.value});location.hash=graphHash(r.id);return}
  const b=livingShown.blocks[f.closest('[data-lp-block]').dataset.lpBlock],data=new FormData(f),cells=data.getAll('cell');
  await lpSave(b,{title:data.get('title'),columns:data.getAll('columns'),rows:b.rows.map(r=>cells.splice(0,r.length))})
 }catch(err){errCaught(err);btn.disabled=false;if(f.hasAttribute('data-lp-create'))btn.textContent=t('Create page');toast(err.message,true)}});
