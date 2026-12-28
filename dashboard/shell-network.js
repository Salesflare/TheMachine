// A lost connection, a cut-off or garbled answer or a server hiccup (5xx) is "offline": quiet, retried. Only a clear refusal
// (a 4xx with its reason) is said out loud.
const offline=e=>Object.assign(Error('Can’t reach your Machine right now. Try again in a moment.'),{offline:true,cause:e,restarting:restartDue()});
// Slow is not offline. A call that waited long and then broke (a timeout, a link cut mid-wait) or a gateway's 504,
// while the Machine answered something in the last 2 minutes or its host answers now, is the Machine busy, not away:
// it still waits and retries like offline (offline:true), but the screen only says so quietly (netSlow, slowPaint),
// with no "Offline", no "Can’t reach" and no Report a bug. A quick failure is not slow: offline (netOut) decides.
const NET_SLOW_TEXT='Your Machine is slow to answer.',NET_SLOW=8000,NET_HEARD=120000;
// netCut: the last call got no answer at all (the device online), not a server's error: the link to the Machine is cut
let netHeardAt=0,netSlow=false,netWaits=0,netCut=false;
const slowErr=e=>Object.assign(offline(e),{message:NET_SLOW_TEXT,slow:true});
// The host in front of the Machine answers (any answer, also a sign-in gate's redirect): the link is fine
const hostAnswers=()=>{const stop=new AbortController(),timer=setTimeout(()=>stop.abort(),4000);
 return fetch('manifest.webmanifest',{cache:'no-store',credentials:'same-origin',redirect:'manual',signal:stop.signal}).then(r=>r.type==='opaqueredirect'||r.status<500,()=>false).finally(()=>clearTimeout(timer))};
const heardLately=()=>Date.now()-netHeardAt<NET_HEARD;
// A restart this page asked for or was told of (a connect, a disconnect, a scope change answered restarting): while it
// lasts, the Machine away is the Machine restarting, also where nothing in front of it says so (a self-hosted one)
let restartUntil=0;const restartSoon=(ms=120000)=>{restartUntil=Date.now()+ms},restartDue=()=>Date.now()<restartUntil;
// A call that never settles (its connection died when the phone's network or VPN switched, and no error ever came)
// would hold back what waits for it, for good: the status refresh (refreshes) and the waiting changes (outbox.busy),
// and with them the page stays "Offline" while the Machine answers. Those calls get a deadline (inTime): past it the
// call ends as offline, quiet, and goes again (a decision carries its decision_id, so one sent twice is saved once).
// The device back online, or Try now, ends the ones already waiting NET_SLOW or more at once (callsAgain): a call just
// started (several resume events at once share one status read) goes on.
const callsWaiting=new Map();
async function inTime(call){const stop=new AbortController(),timer=setTimeout(()=>stop.abort(),45000);callsWaiting.set(stop,Date.now());
 try{return await call(stop.signal)}finally{clearTimeout(timer);callsWaiting.delete(stop)}}
// An answer whose rest never comes: WebKitGTK (the Linux app) never settles r.json() when the Machine stops halfway through
// it behind an HTTP/2 proxy (Tailscale's). It counts as cut off, for every call.
const bodyIn=r=>new Promise((ok,no)=>{setTimeout(()=>no(Error()),45000);r.json().then(ok,no)});
const callsAgain=()=>{for(const[stop,at]of callsWaiting)if(Date.now()-at>=NET_SLOW)stop.abort()};
// A page opened from the app's on-device copy (sw.js) has no CSRF token of its own: a change waits for api/session,
// which brings it (sessionCheck).
let csrfLive=csrf,csrfSet=null;const csrfReady=csrf?Promise.resolve():new Promise(r=>csrfSet=r);
const sessionGone=()=>Object.assign(Error('Signed out. Sign in again to see your Machine.'),{sessionGone:true});
const graphPeek=new Map();  // Graph records fetched ahead of a click (graphPeekStart)
// The first api/status read takes the answer the page's head asked for (dashboard.html statusEarly); a later one, or one
// that page could not start, asks anew
const statusFirst=(path,options)=>{const p=path==='api/status'&&typeof statusEarly!=='undefined'&&statusEarly;if(!p)return null;statusEarly=null;
 // The head's fetch has no signal: a deadline (inTime) still ends the wait for it
 const s=options?.signal,early=p.then(r=>r||fetch(path,options));
 return s?Promise.race([early,new Promise((_,no)=>s.addEventListener('abort',()=>no(s.reason),{once:true}))]):early};
// The Machine restarting (the host in front of it says so, or a restart this page asked for) is a wait of seconds, not
// an error: a call waits for it quietly, "Your Machine is restarting." over the page, and goes on as normal once it
// answers; only a restart longer than RESTART_WAIT says it can't reach the Machine. A change goes again only when the
// host answered for the Machine (so it never got there). api/status and api/session keep their own waits (refresh),
// and so do calls with restartWait:false: a decision (it waits on the device, decideOrWait), a read with a kept copy.
const RESTART_WAIT=45000;
const PAL_PAGE=Math.random().toString(36).slice(2,10).padEnd(8,'0');  // this page, for its searches as you type (machine/web/newest.py)
// A button pressed shows it is busy (base-controls.css) while what its press asked the Machine for is on its way, also when
// it opens a form or a page part; for an item in a menu that closed, the menu's own button. A disabled one says so already.
let pressed;
addEventListener('click',e=>{const b=e.target.closest?.('button:not([data-tab],[role=tab])');if(b)pressFor(b)},true);
const pressFor=b=>{pressed=b;setTimeout(()=>{if(pressed===b)pressed=null})};
// then: a read or a page part, whose answer may ask for the next thing right away
function pressWait(p,then){const b=pressed;if(!b||b.ariaBusy!=null)return p;let on;
 const stop=lateShow(()=>{on=b.closest('details:not([open])')?.querySelector('summary')||b;on.ariaBusy='true'}),end=()=>{stop();if(on)on.ariaBusy=null;if(then&&!pressed)pressFor(b)};p.then(end,end);return p}
function request(path,options){return pressWait(requestAgain(path,options),!options?.method||options.method==='GET')}
async function requestAgain(path,options){const end=Date.now()+RESTART_WAIT,reading=!options?.method||options.method==='GET';
 // Any answer (a decision that went through too) is the Machine reached: not offline any more, and the page catches up
 for(let waited=false;;){try{const d=await requestOnce(path,options);if(netDown){netSet(false);if(typeof refreshWhenReady==='function')refreshWhenReady()}return d}
  catch(e){if(!e.offline||e.slow||!e.restarting||!(reading||e.restartSaid)||options?.restartWait===false||/^api\/(status|session)\b/.test(path)||options?.signal?.aborted||Date.now()>=end)throw e;
   waited=true;netSet(true,true);await new Promise(ok=>setTimeout(ok,Math.min(e.retryAfter||2000,5000)))}}}
async function requestOnce(path,options){let r;if(options?.method&&options.method!=='GET'){graphPeek.clear();deltaNow.clear()}  // a change: records fetched ahead and lists held may be older now
 if(options?.headers&&'X-CSRF-Token' in options.headers&&!options.headers['X-CSRF-Token']){if(!csrfLive&&navigator.onLine===false)throw offline();
  // The Machine away: wait a little for api/session, then say offline (a change that may wait then waits, decideOrWait)
  await(netDown?Promise.race([csrfReady,new Promise((ok,no)=>setTimeout(()=>no(offline()),8000))]):csrfReady);options={...options,headers:{...options.headers,'X-CSRF-Token':csrfLive}}}
 // A timeout (a signal's, or a fetch that hung 30 s and more while the device is online) goes to the error reports (errApi)
 // A read still waiting after 8 s, with the Machine heard lately or its host answering, shows the quiet slow line
 const t0=Date.now(),reading=!options?.method||options.method==='GET';let waiting=false;
 const waitTimer=reading&&setTimeout(()=>{waiting=true;(heardLately()?Promise.resolve(true):hostAnswers()).then(ok=>{if(ok&&waiting){netWaits++;waiting='counted';slowPaint()}})},NET_SLOW);
 const waitDone=()=>{clearTimeout(waitTimer);if(waiting==='counted'){netWaits--;slowPaint()}waiting=false};
 try{r=await(statusFirst(path,options)||fetch(path,options))}catch(e){waitDone();if(e?.name==='TimeoutError'||e?.name!=='AbortError'&&navigator.onLine!==false&&Date.now()-t0>=30000)errApi(path,options,'timeout');
  const slow=e?.name!=='AbortError'&&navigator.onLine!==false&&(e?.name==='TimeoutError'||Date.now()-t0>=NET_SLOW)&&(heardLately()||await hostAnswers());
  if(e?.name!=='AbortError')netCut=navigator.onLine!==false&&!slow;slowSet(slow);throw slow?slowErr(e):offline(e)}
 waitDone();netCut=false;
 // The sign-in gate in front of a hosted Machine answers with a redirect to its sign-in page (seen with redirect:'manual')
 if(r.type==='opaqueredirect')throw sessionGone();
 // Only a JSON answer is read; an empty or HTML 502 while the service restarts, a cut-off body or any 5xx is "offline"
 const json=/json/i.test(r.headers.get('content-type')||'');let d=null;if(json||r.status<500)netHeardAt=Date.now();if(json)try{d=await bodyIn(r)}catch(e){if(r.ok||r.status>=500){slowSet(false);throw offline(e)}}
 // A 5xx the Machine answered itself (JSON) is a failed call for the error reports, and a gateway timeout (504) a timeout;
 // an HTML 502 or 503 is the Machine away or restarting, as is an answer that says so
 if(r.status>=500&&!d?.restarting&&(json||r.status===504))errApi(path,options,json?r.status:'timeout')
 // A gateway timeout (504) is the host answering for a Machine still busy: slow
 if(r.status===504&&!d?.restarting){slowSet(true);throw slowErr(d?.error)}
 if(r.status>=500||r.ok&&!json){slowSet(false);const wait=+r.headers.get('retry-after');if(d?.restarting)netSetup=!!d.setting_up||setupUnderway();throw Object.assign(offline(d?.error),{restarting:!!d?.restarting||restartDue(),restartSaid:!!d?.restarting,retryAfter:wait>0?Math.min(wait,60)*1000:0})}
 slowSet(false);
 if(!r.ok)throw Object.assign(Error(d?.error||'Request failed'),{status:r.status,retry:!!d?.retry,field:d?.field});return d}
let retryIn=0,retryTimer=null;
// On the device: the last cards, the open card's chat and the Graph's lists, so the app opens with them at once and
// then refreshes. Sensitive, so: encrypted at rest (AES-GCM, a non-extractable key that stays in this browser's
// IndexedDB), only for the owner the page was served for (CACHE_SCOPE, from the server), at most 7 days old and a few MB,
// never a token (scrubbed), and wiped on Sign out, on another owner and when the server says the session is gone.
// Not in a frame (the site's demo). docs/architecture.md, "On the device".
const localCache=(()=>{const DB='tm-cache',MAX_AGE=7*864e5,MAX_BYTES=8e6,MAX_ITEM=3e6;let framed=true;try{framed=window.top!==window}catch{}
 const on=/^[a-f0-9]{32}$/.test(CACHE_SCOPE)&&!framed&&isSecureContext&&!!window.indexedDB&&!!window.crypto?.subtle;
 const req=r=>new Promise((ok,no)=>{r.onsuccess=()=>ok(r.result);r.onerror=()=>no(r.error)});
 const store=(db,name,mode='readonly')=>db.transaction(name,mode).objectStore(name);
 const aad=name=>new TextEncoder().encode(CACHE_SCOPE+'\n'+name);  // a copy only opens under its own name and owner
 const SECRET=/^(csrf|token|secret|password|passcode|api_?key|private_?key|cookie|authorization)$|_(token|secret|password|key)$/i;
 const scrub=v=>Array.isArray(v)?v.map(scrub):v&&typeof v==='object'?Object.fromEntries(Object.entries(v).filter(([k])=>!SECRET.test(k)).map(([k,x])=>[k,scrub(x)])):v;
 let opened=null,db=null,last=0,blocked=false,badAt=0;const writes=new Map(),durable=name=>['outbox','chat-drafts','kept'].includes(name);
 const drop=()=>new Promise(ok=>{try{const r=indexedDB.deleteDatabase(DB);r.onsuccess=r.onerror=r.onblocked=()=>ok()}catch{ok()}});
 // A file this browser can't open (the Linux app went to an older WebKitGTK than the one that made it) never opens
 // again, and nothing was kept from then on: still so a minute later, it goes, and the next use starts a new one.
 const bad=async e=>{if(e?.name==='UnknownError'){badAt=badAt||Date.now();if(Date.now()-badAt>6e4){badAt=0;await drop()}}throw e};
 const open=()=>opened||(opened=(async()=>{db=await new Promise((ok,no)=>{const r=indexedDB.open(DB,1);r.onupgradeneeded=()=>{r.result.createObjectStore('meta');r.result.createObjectStore('data')};r.onsuccess=()=>ok(r.result);r.onerror=()=>no(r.error);r.onblocked=()=>no(Error('blocked'))}).catch(bad);badAt=0;
  db.onversionchange=()=>{db.close();db=null;opened=null};
  let meta=await req(store(db,'meta').get('key'));
  if(!meta||meta.scope!==CACHE_SCOPE||!(meta.key instanceof CryptoKey)){  // another owner, or nothing yet: start over
   await req(store(db,'data','readwrite').clear());meta={scope:CACHE_SCOPE,key:await crypto.subtle.generateKey({name:'AES-GCM',length:256},false,['encrypt','decrypt'])};await req(store(db,'meta','readwrite').put(meta,'key'))}
  return meta.key})().catch(e=>{opened=null;throw e}));
 async function trim(){const rows=[];await new Promise(ok=>{const c=store(db,'data').openCursor();c.onsuccess=()=>{const x=c.result;if(!x)return ok();rows.push([x.key,x.value.at,x.value.ct.byteLength]);x.continue()};c.onerror=ok});
  rows.sort((a,b)=>b[1]-a[1]);let total=0;const out=store(db,'data','readwrite');for(const [k,at,size] of rows){total+=size;if(!durable(k)&&(total>MAX_BYTES||Date.now()-at>MAX_AGE))out.delete(k)}}
 // Snapshot at the call, serialize writes per name, and acknowledge the transaction's commit, not just its request.
 function put(name,value){if(!on||blocked)return Promise.resolve(false);let text;
  try{text=JSON.stringify(scrub(value));if(text.length>MAX_ITEM)return Promise.resolve(false)}catch{return Promise.resolve(false)}
  const writing=(writes.get(name)||Promise.resolve()).then(async()=>{if(blocked)return false;const key=await open();if(blocked)return false;
   const iv=crypto.getRandomValues(new Uint8Array(12)),ct=await crypto.subtle.encrypt({name:'AES-GCM',iv,additionalData:aad(name)},key,new TextEncoder().encode(text));
   if(blocked)return false;await new Promise((ok,no)=>{const tx=db.transaction('data','readwrite');tx.oncomplete=ok;tx.onerror=tx.onabort=()=>no(tx.error);tx.objectStore('data').put({iv,ct,at:Date.now()},name)});
   if(Date.now()-last>6e4){last=Date.now();await trim()}return true}).catch(()=>false);
  writes.set(name,writing);writing.finally(()=>{if(writes.get(name)===writing)writes.delete(name)});return writing}
 async function read(name){if(!on||blocked)return null;try{await writes.get(name);if(blocked)return null;const key=await open(),row=await req(store(db,'data').get(name));if(!row)return null;
  if(!durable(name)&&(Date.now()-row.at>MAX_AGE||row.at>Date.now()+6e5)){store(db,'data','readwrite').delete(name);return null}
  return {value:JSON.parse(new TextDecoder().decode(await crypto.subtle.decrypt({name:'AES-GCM',iv:row.iv,additionalData:aad(name)},key,row.ct))),at:row.at}}catch{return null}}
 // Everything this device kept: the data, its key, the loading outline's shape (skeleton-*), the service worker's copy of the
 // page, and that the phone app registered for notifications (mobile/www/inject.js): the account drops that at a sign-out,
 // and the next sign-in registers again at once.
 async function wipe(){blocked=true;await Promise.allSettled([...writes.values()]);try{await opened}catch{}opened=null;try{db?.close()}catch{}db=null;
  try{for(const k of ['kept','skeleton-cards','skeleton-head','skeleton-setup','skeleton-fleet','skeleton-talk','machine-app-push'])localStorage.removeItem(k)}catch{}
  await Promise.all([drop(),
   (async()=>{try{for(const k of await caches.keys())if(k.startsWith('tm-'))await caches.delete(k)}catch{}})()])}
 return {on,put,read,wipe}})();
// A screen's last data: on the first look this page, what the device kept (at once) while the live answer loads, then
// `fresh` once it is in; later, live first and the kept copy only while the Machine can't be reached.
const liveSeen=new Set(),liveNext=new Map();
// delta: the path answers ?since=<its last _token> with only what changed (machine/web/status_delta.py), see deltaGet
// The Graph without its boards (?part=lists) opens from the whole answer when only that was kept: a copy from before the
// lists came apart (December 2026), or the last visit to Projects
// now (with delta): a press, so what this page holds shows at once and `fresh` follows when the live answer differs, however
// long the Machine takes; not after a change made here meanwhile (deltaNow)
async function cachedGet(path,fresh,delta,now){const get=delta?deltaGet:request,name='get:'+path,keep=v=>{localCache.put(name,v);return v},kept=async()=>await localCache.read(name)||localCache.read(name.split(/[?&]part/)[0]);
 if(liveNext.has(path)){const v=liveNext.get(path);liveNext.delete(path);return v}
 if(now&&deltaNow.has(path)){const was=deltaCopy(deltaHeld.get(path)),at=deltaNow.get(path);get(path).then(v=>{keep(v);if(JSON.stringify(v)===JSON.stringify(was))return;liveNext.set(path,v);fresh?.()},e=>{if(e.offline)staleMark(at)});return was}
 if(!localCache.on)return get(path);
 if(!liveSeen.has(path)){liveSeen.add(path);const hit=await kept();
  if(hit){get(path).then(v=>{keep(v);if(JSON.stringify(v)===JSON.stringify(hit.value))return;liveNext.set(path,v);fresh?.()},e=>{if(e.offline)staleMark(hit.at)});return hit.value}}
 try{return keep(await get(path,{restartWait:false}))}
 catch(e){if(e.offline){const hit=await kept();if(hit){staleMark(hit.at);return hit.value}if(e.restarting)return keep(await get(path))}throw e}}  // nothing kept: wait for the restart
// A GET whose answer comes as the changes since the one this page holds (its _token sent back as ?since=), put together
// again (deltaJoin): the Graph tab's overview, asked on each visit and mostly the same. The answer held stays as the
// server sent it; each caller gets its own copy, without the token. One that doesn't fit is asked again whole.
const deltaHeld=new Map(),deltaNow=new Map();  // deltaNow: when each came in, for those a press may show at once (cachedGet)
const deltaCopy=out=>{const v=JSON.parse(JSON.stringify(out));delete v._token;return v};
async function deltaGet(path,opt){const held=deltaHeld.get(path);
 let out=await request(held?path+(path.includes('?')?'&':'?')+'since='+encodeURIComponent(held._token):path,opt);
 if(out._since)out=deltaJoin(held,out)||await request(path,opt);
 if(out._token){deltaHeld.set(path,out);deltaNow.set(path,Date.now())}else{deltaHeld.delete(path);deltaNow.delete(path)}
 return deltaCopy(out)}
const hhmm=t=>fmtHM(t);
// What the screen shows is older than now: "Offline · updated 10:42", quietly at the foot of the sidebar
// (said only once it is really offline, netOut: one failed read on opening the app is not)
let staleAt=0;function staleMark(at){staleAt=at;if(netOut)staleLine(t('Offline · updated {}',hhmm(at)))}
// On a phone the sidebar's line is in the drawer, so the same words show quietly over the cards there too
// (not while a failed call is still in its grace, netOut below: the screen stays as it was)
function staleLine(text){if(netDown&&!netOut)return;$('#live').classList.add('stale');$('#updated').textContent=text;const n=$('#stale-note');n.textContent=text;n.hidden=false;if(typeof netPaint==='function')netPaint()}
// when the cards on screen were read, and whether they came from the device
let shownAt=0,shownCached=false;
// Offline or on a spotty link (a train, a plane): the owner keeps working. The banner says what is going on, the owner's
// own decisions on a to-do wait on the device and go by themselves, in order, once the Machine answers again, and a
// typed chat message is never lost. docs/architecture.md, "On the device".
// What may wait: Snooze, Not needed, Mark done, Reopen and a note or chat message to The Machine. Each carries its
// decision_id, so a change sent twice (the answer lost on the way back) is saved once. Never a send to other people:
// Send needs the Machine to answer while the owner looks, and says it is offline instead. Waiting changes are kept with
// the rest of the device's copy (encrypted, wiped with it), each shown on its to-do with Cancel until it goes.
const OUTBOX_CHOICES=['snooze','reject','complete','reopen','undo','other'];
const outbox={items:[],busy:null,timer:null,wait:0};
let netDown=false,netRestarting=false,netSetup=false;
// netDown is the last call's answer (it steers what waits); netOut is what the screen says. Opening or reopening the app,
// the first call often fails (a phone's link or VPN still waking, a slow Machine's gateway timing out) while the
// Machine is fine: the device's copy then shows quietly, a retry follows in a moment, and "Offline" only shows once
// it is really offline: the device without a network for over a second, or two failed calls or more over 4 seconds.
// A restart the Machine says is under way shows at once (it is not alarming, and it waits by itself).
const NET_GRACE=4000,NET_GRACE_DEVICE=1500,NET_PROBE=2500;let netOut=false,netFailAt=0,netFails=0,netGraceTimer=null;
function netOutCheck(){clearTimeout(netGraceTimer);if(!netDown){netOut=false;return}if(netOut)return;const since=Date.now()-netFailAt;
 netOut=netRestarting||navigator.onLine===false&&since>=NET_GRACE_DEVICE||!netSlow&&netFails>=2&&since>=NET_GRACE;
 if(netOut)return;const left=(navigator.onLine===false?NET_GRACE_DEVICE:netFails>=2?NET_GRACE:NET_PROBE)-since;
 // One failed call and no other planned (the owner typing holds the refresh back): a quiet look decides
 netGraceTimer=setTimeout(()=>{if(netDown&&netFails<2&&navigator.onLine!==false)request('api/status',{redirect:'manual'}).then(()=>{if(netDown){netSet(false);refreshWhenReady()}},e=>{if(e.offline&&netDown)netSet(true,e.restarting)});
  else{netOutCheck();if(netOut){liveLine();netPaint()}}},Math.max(0,left)+20)}
// The quiet line while the Machine is slow (a read waiting long, or the last call slow): "Your Machine is slow to
// answer" with the working dot, where "Updated" and the phone's line go. What is on screen stays as it is.
let slowShown=false;
function slowSet(on){if(netSlow===!!on)return;netSlow=!!on;slowPaint()}
function slowPaint(){const on=(netSlow||netWaits>0)&&!netOut&&!(netDown&&netRestarting)&&navigator.onLine!==false;if(!on&&!slowShown)return;slowShown=on;
 const live=$('#live'),note=$('#stale-note'),up=$('#updated');if(!live||!note||!up)return;
 if(on){live.classList.add('stale','working');up.textContent=t(NET_SLOW_TEXT);note.textContent=t(NET_SLOW_TEXT);note.hidden=false;note.classList.add('working');return}
 if(netOut)return;live.classList.remove('working','stale');note.classList.remove('working');note.hidden=true;up.replaceChildren(make('span',{class:'lbl'},'Updated '),hhmm(shownAt||Date.now()))}
// A restart during a new owner's setup (the Machine says so, setting_up, or the page sees it: an AI connecting, the
// first look waiting or running) says "Setting up…", not that the Machine is restarting or offline
const setupUnderway=()=>{const live=state?.review_live||{};return !!(live.ai_connecting||live.first_look||(live.runs||[]).some(r=>r.auto&&r.preview))};
// rev: the to-do's version this page has on screen, so the decision says which one it answered (the status gives it;
// machine/store/decision_rows.py). A change that waits on the device keeps the one from its tap (decideOrWait).
const decidePost=async(sid,args)=>{const r=await inTime(signal=>request('api/action',{method:'POST',restartWait:false,signal,headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action:'decide',args:{suggestion_id:sid,rev:cardOf(sid)?.rev,...args}})}));if(r?.noted)pressNoted.add(args.decision_id);return r};
// A press the Machine noted and carries out as soon as it can (machine/app/presses.py): should it be refused after all, the next status says so
const pressNoted=new Set(),pressSaid=()=>{for(const f of state?.press_failed||[])if(pressNoted.delete(f.id))toast(f.error||'That didn’t go through. Reload the page and try again.',true)};
const outboxLoaded=localCache.read('outbox').then(hit=>{const kept=Array.isArray(hit?.value)?hit.value.filter(x=>x&&x.id&&x.sid&&Array.isArray(x.steps)&&x.steps.length):[];
 for(const x of kept)if(!outbox.items.some(y=>y.id===x.id))outbox.items.push({...x,sending:false});if(kept.length){netPaint();outboxFlush()}}).catch(()=>{});
async function outboxSave(){const saved=await localCache.put('outbox',outbox.items.map(({sending,...x})=>x));netPaint();if(state?.suggestions)focusKept(render);return saved}
// A decision on a to-do: sent now, or, when the Machine can't be reached, kept to go later (true). Anything else
// (a clear refusal) is thrown as before. Behind changes already waiting it waits too, so the order stays the owner's.
async function decideOrWait(sid,steps,kind){await outboxLoaded;steps=steps.map(a=>({rev:cardOf(sid)?.rev,...a,decision_id:a.decision_id||crypto.randomUUID()}));
 const queue=async rest=>{outbox.items.push({id:crypto.randomUUID(),sid,kind,steps:rest,text:kind==='other'?rest.at(-1).feedback:'',at:Date.now()});const persistent=await outboxSave();if(!persistent)toast(t('Keep this page open. This device couldn’t save your waiting changes.'),true);outboxRetry();return {waiting:true,persistent}};
 if(outbox.items.length||navigator.onLine===false||netDown&&!csrfLive)return queue(steps);
 let r;for(let n=0;n<steps.length;n++){try{r=await decidePost(sid,steps[n])}catch(e){if(e.offline){netSet(true,e.restarting);return queue(steps.slice(n))}throw e}}return r}
const outboxWaits=sid=>outbox.items.filter(x=>x.sid===sid);
// Send the waiting changes, oldest first. Offline again: try later, a little later each time (2 s up to a minute, with
// some jitter so many devices don't come back at once). A change the Machine refuses (the to-do is gone) is dropped and said.
function outboxRetry(){clearTimeout(outbox.timer);if(!outbox.items.length)return;outbox.wait=Math.min(6e4,(outbox.wait||1e3)*2);outbox.timer=setTimeout(outboxFlush,outbox.wait*(.8+Math.random()*.4))}
function outboxFlush(){return outbox.busy||(outbox.busy=(async()=>{await outboxLoaded;let saved=0;clearTimeout(outbox.timer);
 try{while(outbox.items.length){const it=outbox.items[0];let accepted=true;it.sending=true;netPaint();
   try{while(it.steps.length){await decidePost(it.sid,it.steps[0]);it.steps.shift();if(it.steps.length)await outboxSave()}}
   catch(e){errCaught(e);it.sending=false;if(e.offline){netSet(true,e.restarting);outboxRetry();return}
    if(e.sessionGone||e.status===401||e.status===403){netPaint();return}
    accepted=false;if(it.kind==='other'&&it.text)chatDraftReturn(it.sid,it.text);toast(t('A waiting change couldn’t be saved: {}',e.message),true)}
   if(outbox.items[0]===it)outbox.items.shift();if(accepted)saved++;await outboxSave()}
  outbox.wait=0}
 finally{outbox.busy=null;netPaint();if(saved){toast(t('Back online. Your waiting changes are saved.'));refresh().catch(()=>{});if(chatId)chatPoll()}}})())}
function outboxCancel(id){const i=outbox.items.findIndex(x=>x.id===id);if(i<0||outbox.items[i].sending)return false;const [it]=outbox.items.splice(i,1);outboxSave();
 // A chat message that didn't go comes back into the box, so nothing typed is lost
 if(it.kind==='other'&&it.text)chatDraftReturn(it.sid,it.text);
 return true}
const OUTBOX_LINE={snooze:'Snooze saves when you’re back online.',reject:'Not needed saves when you’re back online.',complete:'Done saves when you’re back online.',
 reopen:'Reopen saves when you’re back online.',undo:'Reopen saves when you’re back online.',other:'Your note sends when you’re back online.'};
const outboxNote=x=>t(OUTBOX_LINE[x.kind]||OUTBOX_LINE.other);
// On the to-do: what waits, and Cancel while it hasn't gone yet
// (its last word and Cancel never part, so Cancel never sits alone on a phone's line)
const outboxLine=s=>outboxWaits(s.id).filter(x=>x.kind!=='other'||chatId!==s.id).map(x=>{const text=x.sending?t('Saving…'):outboxNote(x),cut=text.lastIndexOf(' ')+1;
 return html`<p class="note outbox-wait" data-outbox="${x.id}"><span>${text.slice(0,cut)}<span class="nowrap">${text.slice(cut)}${x.sending?'':html`<button type="button" class="link" data-outbox-cancel="${x.id}">${t('Cancel')}</button>`}</span></span></p>`});
// In the chat: a message that waits shows as sent by the owner, marked, with Cancel (which puts it back in the box)
const outboxChat=s=>outboxWaits(s.id).filter(x=>x.kind==='other').map(x=>html`<div class="chat-msg you outbox-msg" data-outbox="${x.id}"><div class="bubble" translate="no">${chatMarkdown(x.text)}</div><small class="chat-noted outbox-note">${x.sending?t('Sending…'):t('Sends when you’re back online')}${x.sending?'':html` · <button type="button" class="link" data-outbox-cancel="${x.id}">${t('Cancel')}</button>`}</small></div>`);
document.addEventListener('click',e=>{const b=e.target.closest?.('[data-outbox-cancel]');if(!b)return;e.preventDefault();e.stopPropagation();
 if(outboxCancel(b.dataset.outboxCancel))toast(t('Canceled.'));if(chatId)paintChat()},true);
// The banner over every view: offline (or the Machine restarting), since when the screen is from, and what waits.
function netSet(down,restarting=false){const was=netDown;netDown=!!down;netRestarting=!!down&&!!restarting;
 if(down){if(!was)netFailAt=Date.now(),netFails=0;netFails++}else netFails=0;netOutCheck();if(netOut)liveLine();if(!down&&was&&outbox.items.length){outbox.wait=0;outboxFlush()}if(!down&&was)micResume();netPaint()}
// The sidebar's line (and the phone's) says the same while offline: "Offline · updated 10:42", with the bar's dot
function liveLine(){if(netRestarting){staleLine(netSetup?t('Setting up…'):t('Restarting · retrying'));return}const at=shownAt||staleAt;staleLine(at?t('Offline · updated {}',hhmm(at)):t('Offline.'))}
const netShown=()=>netOut||outbox.items.length>0;
// The link cut to a Machine reached over Tailscale: most often Tailscale off on this device (a phone stops it in the
// background). A self-hosted Machine answers its owner over their tailnet only (owner in machine/web/handler.py), a
// hosted one (manage_url) never; before any status, its address tells. On a phone, Open Tailscale: the app itself
// (machinePhone.tailscale, the Android app), else its store page, which opens it.
const netTs=()=>netCut&&netOut&&!netRestarting&&('manage_url' in state?!state.manage_url:/\.ts\.net$|^100\.(6[4-9]|[7-9]\d|1[01]\d|12[0-7])\.|^\[fd7a:115c:a1e0:/i.test(location.hostname));
const TS_GET=/Android/.test(navigator.userAgent)?'https://play.google.com/store/apps/details?id=com.tailscale.ipn':/iPhone|iPad/.test(navigator.userAgent)?'https://apps.apple.com/app/tailscale/id1470499037':'';
function netText(){const n=outbox.items.length;
 const head=!netOut?'':netRestarting?(netSetup?t('Setting up…'):t('Your Machine is restarting.')):netTs()?t('Can’t reach your Machine. Tailscale may be off on this device.'):shownAt||staleAt?t('Offline. Showing what was here at {}.',hhmm(shownAt||staleAt)):navigator.onLine===false?t('Offline.'):t('Can’t reach your Machine right now. Try again in a moment.');
 const waits=n?t(['{} change waits to send.','{} changes wait to send.'],n):'';
 return [head,waits].filter(Boolean).join(' ')}
// A restart is a wait of seconds (it tries again by itself): no Try now, and a calm working dot, not the warning one
const netRetry=()=>!netRestarting||!netOut;
const netNodes=()=>[make('span',{class:'offline-text'},netText()),...(TS_GET&&netTs()?[make('a',{class:'head-link',href:TS_GET,target:'_blank',rel:'noopener','data-ts-open':''},t('Open Tailscale'))]:[]),
 ...(netRetry()?[make('button',{type:'button',class:'head-link','data-net-retry':''},t('Try now'))]:[])];
const netHtml=()=>new SafeHTML(netNodes().map(n=>n.outerHTML).join(''));  // the chat's first draw
// The same bar sits in an open chat too (#chat-offline, above the message box): the chat covers the page's own
function netPaint(){slowPaint();const show=netShown(),html=show?netText()+'|'+(netRetry()?t('Try now'):'')+netTs():'';for(const n of [$('#live'),$('#stale-note')])n?.classList.toggle('working',netOut&&netRestarting||slowShown);$('#stale-note')?.classList.toggle('covered',show);
 for(const bar of [$('#offline-bar'),$('#chat-offline')]){if(!bar)continue;bar.hidden=!show;bar.classList.toggle('working',show&&netOut&&netRestarting);if(show)putOnce(bar,html,netNodes)}}
document.addEventListener('click',e=>{const ts=e.target.closest?.('[data-ts-open]');
 if(ts&&window.machinePhone?.tailscale){e.preventDefault();const store=()=>location.href=ts.href;machinePhone.tailscale().then(r=>r?.state==='ok'||store(),store)}
 if(!e.target.closest?.('#offline-bar [data-net-retry],#chat-offline [data-net-retry]'))return;callsAgain();outbox.wait=0;if(outbox.items.length)outboxFlush();micResume();retryIn=0;refreshWhenReady()});
addEventListener('offline',()=>{netSlow=netCut=false;netSet(true)});
addEventListener('online',()=>{callsAgain();outbox.wait=0;outboxFlush()});
