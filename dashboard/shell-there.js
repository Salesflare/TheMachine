// A lazy part (dashboard_parts.LAZY 'there'): something they asked to see on this device (machine/app/show_there.py, flag hand_over), from another one or
// from here. While they use this page one request is held by the Machine until there is something (HOLD there); what waits opens by itself, or as one line with Show when that would get in the way.
// A page they don't touch asks nothing and shows nothing: somebody else may be looking at it.
const TH_USED=12e4,thPhone=onPhone(),thKind=thPhone?'phone':'computer';
// This browser's own id for this Machine, the same in every tab: of two tabs one opens it
const thDevice=(()=>{const make=()=>[...crypto.getRandomValues(new Uint8Array(12))].map(b=>b.toString(16).padStart(2,'0')).join('');try{return localStorage.getItem('tm-device')||(localStorage.setItem('tm-device',make()),localStorage.getItem('tm-device'))}catch{return make()}})();
// thAt: when it was opened or came back to the front. thLink: when a link or a notification last brought them somewhere, which comes first
let thAt=0,thLink=0,thAway=false,thKey='',thOthers=[],thTimer=0,thN=0,thHold=25,thCut=0,thAlone=false;
const thPost=a=>sharePost('show_there',{...a,device:thDevice});
// The look isn't a request() of theirs: one that is cut off says nothing of the connection, and shows nothing
async function thAsk(a){await csrfReady;const r=await fetch('api/action',{method:'POST',redirect:'manual',headers:{'Content-Type':'application/json','X-CSRF-Token':csrfLive},body:JSON.stringify({action:'show_there',args:{...a,device:thDevice}})});
 if(!r.ok)throw Error(r.status);return r.json()}
const thHere=()=>!self.COMPACT&&!document.hidden&&document.hasFocus()&&Date.now()-Math.max(lastTouch,thAt)<TH_USED;
// Opened: a moment first, as the app hands a tapped notification's place over just after it comes to the front
function thBack(){if(document.hidden||!document.hasFocus())return;thAt=Date.now();thAway=false;thKey='';thN++;thSoon(1500)}
const thSoon=ms=>{clearTimeout(thTimer);thTimer=setTimeout(thLook,ms)};
// One at a time: what an older one still brings is left to the newer. One without an answer (the computer slept) is asked again. A proxy of theirs that
// cuts a held one off twice: shorter ones from then on, and in the end none is held.
async function thLook(){const n=++thN,at=Date.now();let again=15;if(!thHere()){thAway=true;return thSoon(1e3)}
 if(placeBusy())return thSoon(800);
 thSoon(thHold*1e3+1e4);
 try{const r=await thAsk({do:'look',kind:thKind,idle:lastTouch?Math.round((Date.now()-lastTouch)/1e3):86400,hold:thHold,key:thKey});if(n!==thN)return;const others=(r.others||[]).filter(k=>k!==thKind);
  if(others.join()!==thOthers.join()){thOthers=others;if(!$('#pages').hidden&&!document.querySelector('.pg-top details[open]'))pageHead()}
  thCut=0;again=r.again;thAlone=again>60;
  if(!r.key)thKey='';
  if(r.key&&r.key!==thKey&&thHere()){thKey=r.key;thFree()?await thOpen(r.key):thLine(r.key)}
  else if(!r.key&&toastEl.dataset.about==='there')toastEl.classList.remove('show');
  thAway=false}catch(e){if(n!==thN)return;if(e.message==='400')errCaught(e);
  else if(thHold&&Date.now()-at>4e3){again=1;if(++thCut>1){thCut=0;thHold=thHold>5?Math.max(5,Math.floor((Date.now()-at)/2e3)):0}}}
 if(n===thN)thSoon(Math.max(200,again*1e3))}
// Nothing typed, no talk, no window open, no link that just brought them here, and not under the hands of someone who just came back to do something
const thFree=()=>!pageInUse()&&Date.now()-thLink>15e3&&!thAway&&!(Date.now()-thAt<1e4&&lastTouch>thAt);
function thToast(text,label,act,ms){toast(text);const b=make('button',{type:'button'},label);b.onclick=()=>{toastEl.classList.remove('show');act().catch(e=>{errCaught(e);toast(e.message,true)})};toastEl.append(' ',b);toastFor(ms)}
function thLine(key){thToast(t('Ready to show here'),t('Show'),async()=>{if(!await thOpen(key))toast(t('That isn’t waiting here anymore.'))},6e4);toastEl.dataset.about='there'}
async function thOpen(key){const r=await thPost({do:'take',key});if(!r.what)return false;
 for(const d of document.querySelectorAll('dialog[open]'))d.close();
 if(r.what==='answer')lazyRun('mainchat',()=>{mc.to=r.ref;mc.top=1;if(mcOn())mcPoll();else mcShow()});else self.rvNot=r.ref,location.hash=(r.what==='todo'?'chat=':'pages/')+r.ref;
 return true}
// A page's menu: only with a phone (or here on a phone, a computer) they used in the last day
self.thMenu=()=>thOthers.map(k=>html`<button type="button" role="menuitem" data-there="${k}">${k==='phone'?t('Show on my phone'):t('Show on my computer')}</button>`);
document.addEventListener('click',async e=>{const b=e.target.closest('[data-there]');if(!b)return;b.closest('details')?.removeAttribute('open');
 try{const r=await thPost({do:'page',on:b.dataset.there,id:pagesShown.id});thToast(r.said,t('Undo'),async()=>{await thPost({do:'undo',key:r.key});toast(t('Undone'))},8e3)}catch(x){errCaught(x);toast(x.message,true)}});
// With each status that says it is on (refresh): the first one starts it
// #there=<key>: the robot's Show, in the app's own window (desktop/src/there.rs)
function thFrom(){const m=/^#there=(\w+)$/.exec(location.hash);if(m){history.replaceState(null,'','#');thOpen(m[1]).catch(errCaught)}return m}
function thStart(){if(thAt){if(thAlone&&state.show_there>1){thAlone=false;thSoon(100)}return}thAt=pageAt;if(linkAtLoad||linkSinceLoad)thLink=Date.now();thFrom();addEventListener('hashchange',()=>{thLink=Date.now();thFrom()});
 document.addEventListener('visibilitychange',thBack);addEventListener('focus',thBack);thSoon(Math.max(100,1500-(Date.now()-thAt)))}
