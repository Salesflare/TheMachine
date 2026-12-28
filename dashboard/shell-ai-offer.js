// The first-step card (setup-first.js) shows the same offer, drawn from what is read here.
// Needs you's line for a hosted Machine without a working AI (shell-needs-you.js: its link to the account's AI step), where
// the account offers Included AI (GET /_machine/ai, at most once a minute) and its month isn't used up: Use Included AI in
// one press (POST {source: 'included'}, as Settings, Model's switch), then the line says it is being set up. When the account says
// which sign-in ran out (`lapsed`: ChatGPT's code expired, Claude's sign-in timed out), the line says so, with Sign in
// again. One such line: the others that link there go.
// Two at once (its part's lazyRun and a redraw) share one read: the second waits for it, never draws from what isn't in yet
var aiOffered={v:null,at:0};
async function aiOffer(){const o=aiOffered;if(Date.now()-o.at>6e4){o.at=Date.now();o.p=(async()=>{try{const r=await fetch('/_machine/ai',{credentials:'same-origin',redirect:'manual'});o.v=r.ok?await r.json():null}catch{o.v=null}})()}
 await o.p;if(setupStepOn())setupRender();const a=o.v,[l,...more]=document.querySelectorAll('#needs-you a[href$="model"]');
 if(!l||l.nextSibling||!a?.offered||a.source==='included'||a.used_up)return;more.forEach(x=>x.parentNode.remove());
 if(a.want==='included'){l.previousSibling.textContent=t('Setting up Included AI…');return l.remove()}
 if(a.lapsed){l.previousSibling.textContent=t('Your {} sign-in didn’t finish.',a.lapsed);l.textContent=t('Sign in again');l.dataset.aiSheet=a.lapsed.toLowerCase()}
 l.after(make('button',{type:'button',class:'head-link','data-ai-offer':''},t('Use Included AI')))}
document.addEventListener('click',async e=>{const b=e.target.closest('[data-ai-offer]');if(!b)return;b.disabled=true;
 try{const r=await fetch('/_machine/ai',{method:'POST',headers:{'Content-Type':'application/json'},credentials:'same-origin',redirect:'manual',body:JSON.stringify({source:'included'})});
  if(!r.ok)throw Error(t('Can’t reach your account right now. Try again.'));aiOffered.v=await r.json();renderNeedsYou()}catch(err){b.disabled=false;notice(err.message,true)}});
