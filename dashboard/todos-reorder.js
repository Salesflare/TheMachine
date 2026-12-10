// A lazy part (dashboard_parts.LAZY 'reorder'): a Reorders to-do (reorder.py, reorder_app.py), through lazyIn('reorder')
// in todos-cards.js: the item, its store, the last price, when it was last bought and how often, and a link that opens
// it at the store. Do it asks for a verified checkout, then opens it for the owner to review and pay.
const roEvery=n=>n>=14?t('Every {} weeks',Math.round(n/7)):t('Every {} days',n);
function reorderBox(s){const r=s.reorder,url=r.way?.kind==='open'?safeURL(r.way.url):'',fact=(k,v)=>html`<div><dt>${k}</dt><dd>${v}</dd></div>`;
 return html`<p class="ro-item"><b translate="no">${r.title}</b>${r.variant?html`<span class="ro-sub" translate="no">${r.variant}</span>`:''}</p>
 <dl class="ro-facts">${fact(t('Store'),html`<span translate="no">${r.store_name||r.store}</span>`)}${fact(t('Last price'),r.price_text)}${fact(t('Last bought'),r.last_text)}${fact(t('Usually'),roEvery(r.usual))}</dl>
 ${url&&!closed(s)?html`<div class="actions ro-open"><button type="button" class="primary" data-reorder-checkout="${s.id}">${t('Do it')}</button><a class="open" href="${url}" target="_blank" rel="noreferrer">${t('Open at the store')} ↗</a></div>`:''}`}
document.addEventListener('click',async e=>{
 const b=e.target.closest('[data-reorder-checkout]');if(!b||b.disabled)return;
 const tab=window.open('','_blank');if(tab)tab.opener=null;
 b.disabled=true;b.setAttribute('aria-busy','true');
 try{const r=await request('api/action',{method:'POST',restartWait:false,headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},
  body:JSON.stringify({action:'reorder_checkout',args:{suggestion_id:b.dataset.reorderCheckout}})});
  const url=safeURL(r.url);if(!url)throw Error(t('Couldn’t open the store.'));
  const link=make('a',{class:'btn-link primary',href:url,rel:'noreferrer'},r.kind==='checkout'?t('Review checkout'):t('Open at the store'));
  if(tab&&!tab.closed){tab.document.body.append(link);link.click()}
  else{link.target='_blank';b.replaceWith(link)}
 }catch(err){tab?.close();errCaught(err);toast(err.message,true)}
 finally{b.disabled=false;b.removeAttribute('aria-busy')}
});
