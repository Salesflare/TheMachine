// Product choices on an ordinary prepared to-do, and the checkout tab shared with Reorders. A pick's checkout stays on
// its row (shopPicked, this page only) so the owner can go back to it. The status line says what to do (its needs), so
// no body under it, and no Read result (todos-shop.css): the result is only that line.
const shopPicked={};
function buyBox(s,a){
 const money=p=>new Intl.NumberFormat(DL,{style:'currency',currency:p.currency}).format(
  p.amount*p.quantity/(['JPY','KRW'].includes(p.currency)?1:100)),got=shopPicked[s.id+a.revision];
 return html`<ul class="shop-picks">${a.items.map((p,i)=>html`<li>
  <img src="${p.image}" width="52" height="52" alt="" referrerpolicy="no-referrer">
  <div><b translate="no">${p.title}</b><small translate="no">${p.store}${p.details?' · '+p.details:''}</small>
  <span>${money(p)}${p.quantity>1?' · '+t('Quantity: {}',p.quantity):''}</span></div>
  ${got?.[0]===i+1?html`<a class="btn-link" href="${got[1]}" target="_blank" rel="noreferrer">${t('Checkout')} ↗</a>`
  :html`<button type="button" data-shop-pick="${s.id}:${a.revision}:${i+1}" aria-label="${t('Choose {}',p.title)}">${t('Choose')}</button>`}</li>`)}</ul>`;
}
// Reorders: its one lead in the to-do's buttons (todos-cards.js cardActions). Check out opens only a checkout Shop made
// (reorder_checkout.checkout_ok); without one the lead turns into a link that says it is the store's page (roPage)
const roPage={};
function roGo(s){const u=roPage[s.id];return k=>u?html`<a class="${k('primary btn-link','a')}" href="${u}" target="_blank" rel="noreferrer">${t('Open at the store')} ↗</a>`
 :html`<button type="button" class="${k('primary','button')}" data-reorder-checkout="${s.id}">${t('Check out at the store')} ↗</button>`}
document.addEventListener('click',async e=>{
 const b=e.target.closest('[data-shop-pick],[data-reorder-checkout]');if(!b||b.disabled)return;
 const tab=window.open('','_blank');if(tab)tab.opener=null;
 b.disabled=true;b.setAttribute('aria-busy','true');
 try{const [suggestion_id,revision,number]=(b.dataset.shopPick||'').split(':');
 const action=revision?'shop_pick':'reorder_checkout',args=revision?{suggestion_id,revision,number:Number(number)}:{suggestion_id:b.dataset.reorderCheckout};
 const r=await request('api/action',{method:'POST',restartWait:false,headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},
  body:JSON.stringify({action,args})});
  const url=safeURL(r.url);if(!url)throw Error(t('Couldn’t open the store.'));
  if(r.kind!=='checkout'){tab?.close();roPage[args.suggestion_id]=url;render();return}
  const link=make('a',{class:'btn-link primary',href:url,rel:'noreferrer'},t('Review checkout'));
  if(revision){shopPicked[suggestion_id+revision]=[+number,url];render()}
  if(tab&&!tab.closed){tab.document.body.append(link);link.click()}
  else if(!revision){link.target='_blank';b.replaceWith(link)}
 }catch(err){tab?.close();errCaught(err);toast(err.message,true)}
 finally{b.disabled=false;b.removeAttribute('aria-busy')}
});
