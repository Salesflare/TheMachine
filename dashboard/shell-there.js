// A lazy part (dashboard_parts.LAZY 'there'): something they asked to see on this device (machine/app/show_there.py, flag hand_over), from another one or
// from here. While they use this page it asks the Machine now and then; what waits opens by itself, or as one line with Show when that would get in the way.
// A page they don't touch asks nothing and shows nothing: somebody else may be looking at it.
const TH_USED=12e4,thPhone=onPhone(),thKind=thPhone?'phone':'computer';
// This browser's own id for this Machine, the same in every tab: of two tabs one opens it
const thDevice=(()=>{const make=()=>[...crypto.getRandomValues(new Uint8Array(12))].map(b=>b.toString(16).padStart(2,'0')).join('');try{return localStorage.getItem('tm-device')||(localStorage.setItem('tm-device',make()),localStorage.getItem('tm-device'))}catch{return make()}})();
// thAt: when it was opened or came back to the front. thLink: when a link or a notification last brought them somewhere, which comes first
let thAt=0,thLink=0,thAway=false,thKey='',thOthers=[],thTimer=0;
const thPost=a=>sharePost('show_there',{...a,device:thDevice});
const thHere=()=>!self.COMPACT&&!document.hidden&&document.hasFocus()&&Date.now()-Math.max(lastTouch,thAt)<TH_USED;
// Opened: a moment first, as the app hands a tapped notification's place over just after it comes to the front
function thBack(){if(document.hidden||!document.hasFocus())return;thAt=Date.now();thAway=false;thKey='';thSoon(1500)}
const thSoon=(ms=thPhone?15e3:4e3)=>{clearTimeout(thTimer);thTimer=setTimeout(thLook,ms)};
async function thLook(){if(!thHere()){thAway=true;return thSoon(1e3)}
 if(placeBusy())return thSoon(800);
 try{const r=await thPost({do:'look',kind:thKind,idle:lastTouch?Math.round((Date.now()-lastTouch)/1e3):86400}),others=(r.others||[]).filter(k=>k!==thKind);
  if(others.join()!==thOthers.join()){thOthers=others;if(!$('#pages').hidden&&!document.querySelector('.pg-top details[open]'))pageHead()}
  if(r.key&&r.key!==thKey&&thHere()){thKey=r.key;thFree()?await thOpen(r.key):thLine(r.key)}
  else if(!r.key&&toastEl.dataset.about==='there')toastEl.classList.remove('show');
  thAway=false}catch(e){if(e.status===400)errCaught(e)}
 thSoon()}
// Nothing typed, no talk, no window open, no link that just brought them here, and not under the hands of someone who just came back to do something
const thFree=()=>!pageInUse()&&Date.now()-thLink>15e3&&!thAway&&!(Date.now()-thAt<1e4&&lastTouch>thAt);
function thToast(text,label,act,ms){toast(text);const b=make('button',{type:'button'},label);b.onclick=()=>{toastEl.classList.remove('show');act().catch(e=>{errCaught(e);toast(e.message,true)})};toastEl.append(' ',b);toastFor(ms)}
function thLine(key){thToast(t('Ready to show here'),t('Show'),async()=>{if(!await thOpen(key))toast(t('That isn’t waiting here anymore.'))},6e4);toastEl.dataset.about='there'}
async function thOpen(key){const r=await thPost({do:'take',key});if(!r.what)return false;
 for(const d of document.querySelectorAll('dialog[open]'))d.close();
 if(r.what==='answer')lazyRun('mainchat',()=>{mc.to=r.ref;mc.top=1;if(mcOn())mcPoll();else mcShow()});else location.hash=(r.what==='todo'?'chat=':'pages/')+r.ref;
 return true}
// A page's menu: only with a phone (or here on a phone, a computer) they used in the last day
self.thMenu=()=>thOthers.map(k=>html`<button type="button" role="menuitem" data-there="${k}">${k==='phone'?t('Show on my phone'):t('Show on my computer')}</button>`);
document.addEventListener('click',async e=>{const b=e.target.closest('[data-there]');if(!b)return;b.closest('details')?.removeAttribute('open');
 try{const r=await thPost({do:'page',on:b.dataset.there,id:pagesShown.id});thToast(r.said,t('Undo'),async()=>{await thPost({do:'undo',key:r.key});toast(t('Undone'))},8e3)}catch(x){errCaught(x);toast(x.message,true)}});
// With each status that says it is on (refresh): the first one starts it
function thStart(){if(thAt)return;thAt=pageAt;if(linkAtLoad||linkSinceLoad)thLink=Date.now();addEventListener('hashchange',()=>{thLink=Date.now()});
 document.addEventListener('visibilitychange',thBack);addEventListener('focus',thBack);thSoon(Math.max(100,1500-(Date.now()-thAt)))}
