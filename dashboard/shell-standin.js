// The limit banner's Included AI line (shell-banners.js renderLimitBanner): its own part, loaded only for that line.
// The limit banner (state.model_pause: `standin`, model_pacing.standin_offer; `included`, standing in).
// Use Included AI is the owner's choice for this limit only: the account adds it as the fallback until the limit resets,
// and their own model stays the main one. Shown only where the account offers it (GET /_machine/ai, at most once a minute).
var sti={v:null,at:0};
async function standinDraw(b,p){if(p.standin&&Date.now()-sti.at>6e4){sti.at=Date.now();try{const r=await fetch('/_machine/ai',{credentials:'same-origin',redirect:'manual'});sti.v=r.ok?await r.json():null}catch{sti.v=null}}
 const a=sti.v,n=p.name||'AI',w=pauseWhen(p.until);let s;
 if(p.included)s=[make('span',{},w?t('Using Included AI until your {} limit resets {}.',n,/^\d/.test(w)?t('at {}',w):w):t('Using Included AI until your {} limit resets.',n))];
 else if(a?.offered&&a.source!=='included'&&!(a.cap&&a.used>=a.cap))s=a.standin?[make('span',{},t('Setting up Included AI…'))]:[make('span',{},t('Your {} limit is reached. Continue on Included AI until it resets?',n)),
  make('button',{type:'button',class:'head-link','data-standin':p.until||''},t('Use Included AI'))];
 else{if(b.dataset.sti){b.dataset.sti=b.dataset.shown='';renderLimitBanner()}return}const k=b.dataset.shown+JSON.stringify(s.map(x=>x.outerHTML));if(b.dataset.sti!==k){b.dataset.sti=k;b.replaceChildren(...s)}}
document.addEventListener('click',async e=>{const x=e.target.closest('[data-standin]');if(!x)return;x.disabled=true;
 try{const r=await fetch('/_machine/ai',{method:'POST',headers:{'Content-Type':'application/json'},credentials:'same-origin',redirect:'manual',body:JSON.stringify({source:'standin',until:+x.dataset.standin||null})});
  if(!r.ok)throw Error(t('Can’t reach your account right now. Try again.'));sti.v=await r.json();renderLimitBanner()}catch(err){x.disabled=false;notice(err.message,true)}});
