// Product choices on an ordinary prepared to-do, and the checkout tab shared with Reorders.
function shopChoices(s,a,section){
 const money=p=>new Intl.NumberFormat(DL,{style:'currency',currency:p.currency,currencyDisplay:'code'}).format(
  p.amount*p.quantity/(['JPY','KRW'].includes(p.currency)?1:100));
 return html`${cardBody(s,section)}<ul class="shop-picks">${a.items.map((p,i)=>html`<li>
  <img src="${p.image}" width="52" height="52" alt="" referrerpolicy="no-referrer">
  <div><b translate="no">${p.title}</b><small translate="no">${p.store}${p.details?' · '+p.details:''}</small>
  <span>${money(p)}${p.quantity>1?' · '+t('Quantity: {}',p.quantity):''}</span></div>
  <button type="button" class="primary" data-shop-pick="${s.id}:${a.revision}:${i+1}" aria-label="${t('Choose {}',p.title)}">${t('Choose')}</button></li>`)}</ul>`;
}
document.addEventListener('click',async e=>{
 const b=e.target.closest('[data-shop-pick],[data-reorder-checkout]');if(!b||b.disabled)return;
 const tab=window.open('','_blank');if(tab)tab.opener=null;
 b.disabled=true;b.setAttribute('aria-busy','true');
 try{const [suggestion_id,revision,number]=(b.dataset.shopPick||'').split(':');
 const action=revision?'shop_pick':'reorder_checkout',args=revision?{suggestion_id,revision,number:Number(number)}:{suggestion_id:b.dataset.reorderCheckout};
 const r=await request('api/action',{method:'POST',restartWait:false,headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},
  body:JSON.stringify({action,args})});
  const url=safeURL(r.url);if(!url)throw Error(t('Couldn’t open the store.'));
  const link=make('a',{class:'btn-link primary',href:url,rel:'noreferrer'},r.kind==='checkout'?t('Review checkout'):t('Open at the store'));
  if(tab&&!tab.closed){tab.document.body.append(link);link.click()}
  else{link.target='_blank';b.replaceWith(link)}
 }catch(err){tab?.close();errCaught(err);toast(err.message,true)}
 finally{b.disabled=false;b.removeAttribute('aria-busy')}
});
