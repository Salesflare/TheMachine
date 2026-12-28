// The limit banner's Included AI line (shell-banners.js renderLimitBanner): its own part, loaded only for that line.
// The limit banner (state.model_pause: `standin`, model_pacing.standin_offer; `included`, standing in).
// Use Included AI is the owner's choice for this limit only: the account adds it as the fallback until the limit resets,
// and their own model stays the main one. Shown only where the account offers it (GET /_machine/ai, at most once a minute).
var sti={v:null,at:0};
async function standinDraw(b,p){if(p.standin&&Date.now()-sti.at>6e4){sti.at=Date.now();try{const r=await fetch('/_machine/ai',{credentials:'same-origin',redirect:'manual'});sti.v=r.ok?await r.json():null}catch{sti.v=null}}
 const a=sti.v,n=p.name||'AI',w=pauseWhen(p.until);let s;
 if(p.included)s=[make('span',{},w?t(/^\d/.test(w)?'Using Included AI until your {} limit resets at {}.':'Using Included AI until your {} limit resets {}.',n,w):t('Using Included AI until your {} limit resets.',n))];
 else if(a?.offered&&a.source!=='included'&&!a.used_up)s=a.standin?[make('span',{},t('Setting up Included AI…'))]:[make('span',{},t('Your {} limit is reached. Continue on Included AI until it resets?',n)),
  make('button',{type:'button',class:'head-link','data-standin':p.until||''},t('Use Included AI'))];
 else{if(b.dataset.sti){b.dataset.sti=b.dataset.shown='';renderLimitBanner()}return}const k=b.dataset.shown+JSON.stringify(s.map(x=>x.outerHTML));if(b.dataset.sti!==k){b.dataset.sti=k;b.replaceChildren(...s)}}
// Included AI used up and their own AI taking over (the account's `over`, cloud included_over.py): one line, with the
// press that stops it. Settings, Model says the same (settings-ai-source.js) and turns it on again.
async function overDraw(b){if(Date.now()-sti.at>6e4){sti.at=Date.now();try{const r=await fetch('/_machine/ai',{credentials:'same-origin',redirect:'manual'});sti.v=r.ok?await r.json():null}catch{sti.v=null}}
 if(!state.included_over||state.model_pause||state.review_pause)return;const o=sti.v?.over,on=o?.state==='on',n=['ChatGPT','Claude'].includes(o?.name)&&o.name,d=pauseWhen(sti.v?.resets_at);
 const s=on?n?t('Included AI is used up until {}. Your {} is doing the work until then.',d,n):t('Included AI is used up until {}. Your own AI is doing the work until then.',d):o?.state==='back'?t('Switching to Included AI…'):'';
 b.dataset.sti='';bannerSet(b,JSON.stringify(['over',s,document.documentElement.lang]),s?[make('span',{},s),...on?[make('button',{type:'button',class:'head-link','data-over-stop':''},n?t('Stop using {}',n):t('Stop using your own AI'))]:[]]:[])}
document.addEventListener('click',async e=>{const x=e.target.closest('[data-over-stop]');if(!x)return;x.disabled=true;
 try{const r=await fetch('/_machine/ai',{method:'POST',headers:{'Content-Type':'application/json'},credentials:'same-origin',redirect:'manual',body:JSON.stringify({source:'over',on:false})});
  if(!r.ok)throw Error(t('Can’t reach your account right now. Try again.'));sti.v=await r.json();sti.at=Date.now();renderLimitBanner()}catch(err){x.disabled=false;notice(err.message,true)}});
document.addEventListener('click',async e=>{const x=e.target.closest('[data-standin]');if(!x)return;x.disabled=true;
 try{const r=await fetch('/_machine/ai',{method:'POST',headers:{'Content-Type':'application/json'},credentials:'same-origin',redirect:'manual',body:JSON.stringify({source:'standin',until:+x.dataset.standin||null})});
  if(!r.ok)throw Error(t('Can’t reach your account right now. Try again.'));sti.v=await r.json();renderLimitBanner()}catch(err){x.disabled=false;notice(err.message,true)}});
