// The page's own script came (dashboard.html shows "The page didn’t load" otherwise), also when it came late
self.appStarted=true;document.getElementById('load-failed')?.setAttribute('hidden','');
// machine/kinds.py as the page carries it (dashboard_parts.kinds_json): every kind of event and of message, with what the
// code knows of each. Lists ask it instead of spelling kinds out (tests/test_kinds.py counts the ones that still do).
const SOURCE_KINDS=(()=>{try{return JSON.parse(document.getElementById('source-kinds').textContent)}catch{return {kinds:{},sends:{}}}})();
// The kinds of message a to-do can send (kinds.SEND), those without a subject (TEXT_ONLY) and those that reach a person
// (TO_PERSON): sets to ask with includes, in no particular order
const SENDS=Object.keys(SOURCE_KINDS.sends),TEXT_SENDS=SENDS.filter(k=>SOURCE_KINDS.sends[k].text_only),
  PERSON_SENDS=SENDS.filter(k=>SOURCE_KINDS.sends[k].to_person);
// The to-do status groups of machine/todo_states.py (TODO.CLOSED, TODO.PREPARING, ...): lists ask them instead of spelling
// statuses out (tests/test_todo_moves.py checks). A group the page didn't get is empty.
const TODO=new Proxy(SOURCE_KINDS.todo||{},{get:(groups,name)=>groups[name]||[]});
// machine/services.py as the page carries it: each service's short name on status and error lines (SERVICE_NAMES:
// gmail is Email here), its name in Sharing, what its card counts, its + Add group. Maps ask it instead of listing services.
const SERVICE_ROWS=SOURCE_KINDS.services||{},serviceField=f=>Object.fromEntries(Object.entries(SERVICE_ROWS).filter(([,r])=>r[f]).map(([k,r])=>[k,r[f]])),
  SERVICE_NAMES=serviceField('short'),CALENDAR_SERVICES=Object.keys(SERVICE_ROWS).filter(k=>SERVICE_ROWS[k].group==='calendar');
// Dates and times follow Settings, General (machine/locale_prefs.py): DL is the date locale (Sat, Oct 24 or Sat 24 Oct), H12 the
// clock (2:05 PM or 14:05). A Machine without a region keeps US dates and 24-hour times.
let DL='en-US',H12=false;
// localeIn(): resolves once they are known (the first status, or the device's copy of it); what draws before waits for it
let localeSet=false,localeWaits=[];
const localeIn=()=>localeSet?Promise.resolve():new Promise(r=>localeWaits.push(r));
const applyLocale=l=>{if(!l)return;DL=l.date_locale||'en-US';H12=!!l.hour12;if(typeof i18nApply==='function')i18nApply(l);localeSet=true;for(const r of localeWaits.splice(0))r()};
// toLocaleDateString and toLocaleTimeString make a new formatter on every call (a fraction of a millisecond each, and a
// list stamps hundreds of times): localeDate and localeTime give the same text from one kept formatter per locale and
// options, with the same defaults (a date with no date part shows year, month and day; a time hour, minute and second).
const LOCALE_FMT=new Map(),LOCALE_DATE=['weekday','year','month','day'],LOCALE_TIME=['dayPeriod','hour','minute','second','fractionalSecondDigits'];
function localeFmt(v,loc,o,time){const d=v instanceof Date?v:new Date(v);if(isNaN(d))return String(d);  /* the browser's own words for a date that isn't one */o=o||{};
 if(!o.dateStyle&&!o.timeStyle&&!(time?LOCALE_TIME:LOCALE_DATE).some(k=>o[k]!==undefined))o={...o,...(time?{hour:'numeric',minute:'numeric',second:'numeric'}:{year:'numeric',month:'numeric',day:'numeric'})};
 const key=(loc||'')+'|'+JSON.stringify(o);let f=LOCALE_FMT.get(key);if(!f){if(LOCALE_FMT.size>500)LOCALE_FMT.clear();f=new Intl.DateTimeFormat(loc,o);LOCALE_FMT.set(key,f)}return f.format(d)}
const localeDate=(v,loc,o)=>localeFmt(v,loc,o,false),localeTime=(v,loc,o)=>localeFmt(v,loc,o,true);
const fmtHM=(v,o)=>localeTime(v,H12?'en-US':'en-GB',{...(H12?{hour:'numeric',minute:'2-digit',hour12:true}:{hour:'2-digit',minute:'2-digit',hourCycle:'h23'}),...o});
// Sat, Oct 24, 14:05
const fmtDHM=(v,d,o)=>localeDate(v,DL,{...d,...o})+', '+fmtHM(v,o);
let lastOk=0,refreshFailed=false;
// csrf, UI_VERSION and CACHE_SCOPE: the page's own script before this one (dashboard.html)
let state={};
// Selectors an older browser rejects with a SyntaxError (:modal, :focus-visible): asked here, with a fallback.
const modalOpen=()=>{try{return!!document.querySelector('dialog[open]:modal')}catch{return!!document.querySelector('dialog[open]')}};
const focusVisible=el=>{try{return el.matches(':focus-visible')}catch{return el.matches(':focus')}};
// Error reports (machine/error_feed.py): an error in this page's own code goes to the service as its type, message and place
// (function and line); the service normalizes it again and keeps only a signature. Never what the page shows. A repeat
// within a minute only counts once, at most 20 a page, and nothing when the owner turned reports off in Settings.
// Three ways in: what reaches window.onerror or goes unhandled; a bug in this page's code that a try caught and showed
// as a toast or notice (errCaught: most of the page runs inside one, so without it a render bug was never reported);
// and from the service worker (sw.js), its own errors and a failed shell update. And a failed API call as a signature
// of its own (errApi): the endpoint (and the action's name), a 5xx the Machine answered or a timeout, never the query
// or what was sent. Not reported: the Machine being away, restarting or signed out, and a 4xx (a refusal, not a bug).
const errSeen=new Map();let errQueue=[],errTimer=0,errCount=0;
function errPlace(stack){for(const l of String(stack||'').split('\n')){const m=l.match(/^\s*(?:at\s+(?:(.*?)\s+\()?|(.*?)@)(\S+?):(\d+):\d+\)?\s*$/);
 if(!m||!m[3].startsWith(location.origin))continue;return{file:/\/sw\.js(?:[?#]|$)/.test(m[3])?'sw.js':'dashboard.html',function:String(m[1]||m[2]||'<anonymous>').split(/[\s.]/).pop().slice(0,60)||'<anonymous>',line:+m[4]}}return null}
function errPush(item,key){if(errCount>=20||state.team_learnings?.errors===false)return;const now=Date.now();
 if(now-(errSeen.get(key)||0)<60000)return;errSeen.set(key,now);errCount++;errQueue.push(item);
 clearTimeout(errTimer);errTimer=setTimeout(()=>{const errors=errQueue.splice(0,10);if(errors.length)request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action:'client_error',args:{errors}})}).catch(()=>{})},2000)}
function errReport(e,kind){try{if(!(e instanceof Error)||e.offline||e.sessionGone||e.status||e.name==='AbortError')return;const at=errPlace(e.stack);if(!at)return;
 const item={kind:String(kind||e.name||'Error').slice(0,60),message:String(e.message||'').slice(0,500),...at};errPush(item,item.kind+'|'+item.function+'|'+item.line+'|'+item.message)}catch{}}
// A caught error is a bug only as one of these (a selector the page built wrong is a DOMException named SyntaxError);
// a thrown Error is the page's own message to the owner, and a fetch that failed is the network.
const ERR_BUGS=/^(?:Type|Reference|Range|Syntax|URI|Eval|Internal)Error$/;
function errCaught(e){try{if(e instanceof Error&&ERR_BUGS.test(e.name)&&!/^(Failed to fetch|NetworkError|Load failed)/.test(e.message))errReport(e)}catch{}}
function errApi(path,options,status){try{const p=String(path||'').split(/[?#]/)[0].replace(/^\.?\//,'');if(!p.startsWith('api/'))return;let action='';
 if(p==='api/action')try{action=String(JSON.parse(options?.body||'{}').action||'').slice(0,60)}catch{}
 if(action==='client_error')return;errPush({api:p.slice(4,124),action,status},'api|'+p+'|'+action+'|'+status)}catch{}}
function errSw(x){try{if(x&&typeof x==='object')errPush({kind:String(x.kind||'Error').slice(0,60),message:String(x.message||'').slice(0,500),file:'sw.js',function:String(x.function||'<anonymous>').slice(0,60),line:+x.line||0},
 'sw|'+x.kind+'|'+x.function+'|'+x.message)}catch{}}
addEventListener('error',e=>errReport(e.error));
addEventListener('unhandledrejection',e=>errReport(e.reason,e.reason instanceof Error?e.reason.name:''));
navigator.serviceWorker?.addEventListener('message',e=>errSw(e.data?.swError));
const $=s=>document.querySelector(s);
// An element built from parts, never parsed from markup: text children become text nodes, attributes are set one by
// one (`class`, or `style` as an object). Empty, null and false children are left out; an array's items are children.
const make=(tag,attrs={},...kids)=>{const e=document.createElement(tag);for(const [k,v] of Object.entries(attrs))k==='class'?e.className=v:k==='style'?Object.assign(e.style,v):e.setAttribute(k,v);
 for(const k of kids.flat())if(k!==''&&k!=null&&k!==false)e.appendChild(k instanceof Node?k:document.createTextNode(String(k)));return e};
// Puts nodes in el only when `key` (what they say) changed since the last time, so a redraw keeps focus and open state
const putOnce=(el,key,nodes)=>{if(el.dataset.shown!==key){el.replaceChildren(...nodes());el.dataset.shown=key}};
// Puts nodes in el only when they differ from what it shows, so a poll that brings the same thing changes nothing
const putIfChanged=(el,nodes)=>{const w=make('div',{},nodes);if(el.innerHTML!==w.innerHTML)el.replaceChildren(...w.childNodes)};
// A loading line or busy label shows only for an answer that takes a moment: lateShow(fn) runs fn after 120 ms, and
// the returned function, called when the answer is in, cancels it (what was on screen stays meanwhile).
const LOADING_MS=120,lateShow=fn=>{const t=setTimeout(fn,LOADING_MS);return ()=>clearTimeout(t)};
const htmlNodes=h=>{const t=document.createElement('template');setHTML(t,h);return t.content};  // for append, before, replaceWith
// setHTML for a list that redraws on every poll: a node whose markup is the same as last time stays, keyed by its id
// (else by its place), so focus, a text selection, an open menu, a button's in-flight state and the scroll all stay.
// Only what changed is swapped. A <details> list is kept and its rows go the same way. A time that only says
// "2 minutes ago" now is updated in place. A node under a pointer or key that's still down isn't swapped or removed
// until it's let go, so the click lands; then `again` draws once more.
const drawnHTML=new WeakMap(),agoFree=s=>s.replace(/(<(?:time|span class="elapsed")\b[^>]*>)[^<]*/g,'$1');
let pressedNode=null,pressedAgain=null;
// What slides into its place (leaveFlip) waits while something is pressed too: a button that slid away under the
// pointer between press and release got no click. A pause alone starts with the next frame, and where that comes late
// the slide has jumped on by then: its time is set too, which holds it where it is on screen
const slides=new Set(),slideStop=a=>{a.pause();a.currentTime=a.currentTime},slideHeld=a=>{slides.add(a);if(pressedNode)slideStop(a);a.finished.catch(()=>{}).then(()=>slides.delete(a))};
addEventListener('pointerdown',e=>{pressedNode=e.target;slides.forEach(slideStop)},true);
addEventListener('keydown',e=>{if((e.key===' '||e.key==='Enter')&&e.target.closest?.('button,summary,a,[role=button]'))pressedNode=e.target},true);
const pressLetGo=()=>{pressedNode=null;const again=pressedAgain;pressedAgain=null;if(again)setTimeout(again);if(slides.size)setTimeout(()=>pressedNode||slides.forEach(a=>a.play()))};  // after the click it makes
for(const type of ['pointerup','pointercancel','keyup','dragend','contextmenu'])addEventListener(type,pressLetGo,true);
addEventListener('blur',e=>{if(e.target===window)pressLetGo()});
const pressedIn=(node,again)=>{if(!pressedNode||!node.contains?.(pressedNode))return false;pressedAgain=again;return true};
function drawKept(box,h,again){if(h==='')h=html``;keptKids(box,htmlNodes(h),again)}
// Kept while what's in it changes, so its arrow turns as it folds: a <details> list, or a section's own head (For you)
const foldKept=n=>n.matches('details,.section-head[data-fold]');
// One of those drawn new: its rows are marked as drawn too, so the next redraw keeps the ones that stayed the same
function drawnMark(n,src){drawnHTML.set(n,src);if(foldKept(n))for(const c of n.children)drawnMark(c,c.outerHTML)}
// What someone has open or in hand in a node a redraw swaps goes over to the new one: its open menus, where they opened,
// and the focused control. Each is found again in the new node as the same thing (its kind, its label or its words, the
// how-many-th of those), so a chip or line that came or went next to it doesn't matter. Focus in a menu stays on its item.
const MENUS='details.fact-menu,details.more-actions,details.tile-menu,details.board-menu,details.graph-sort';
const MENUS_OPEN=MENUS.split(',').map(m=>m+'[open]').join(',');
const keptSig=x=>x.tagName+'.'+x.className+'|'+(x.matches('details')?x.querySelector(':scope>summary')?.getAttribute('aria-label'):x.textContent.trim());
const keptAll=(n,x)=>{const sig=keptSig(x),all=[...n.querySelectorAll(x.tagName)];if(n.tagName===x.tagName)all.unshift(n);return all.filter(y=>keptSig(y)===sig)};  // its kind in n, in order
// withMenus=false: only the focus, and not on an item in a menu (a page drawn again after a menu's action: that menu is done)
function heldTake(o,withMenus=true){if(o?.nodeType!==1)return null;const f=document.activeElement,menus=withMenus?[...o.querySelectorAll(MENUS_OPEN)]:[];if(withMenus&&o.matches(MENUS_OPEN))menus.unshift(o);
 const focus=f&&f!==o&&o.contains(f)&&(withMenus||f.matches('summary')||!f.closest(MENUS))?f:null;if(!menus.length&&!focus)return null;
 return {menus:menus.map(d=>({d,nth:keptAll(o,d).indexOf(d),style:d.querySelector(':scope>:not(summary)')?.getAttribute('style')})),focus,fnth:focus&&keptAll(o,focus).indexOf(focus)}}
// A menu opened again here keeps the side it opened on: menuKept tells the toggle handler (graph-shared.js) not to place
// it anew from the page as it is now, which flipped it above its ⋯ when the page had moved since it opened.
const menuKept=new WeakSet();
function heldPut(n,h){if(!h||n?.nodeType!==1)return;
 for(const m of h.menus){const d=keptAll(n,m.d)[m.nth];if(!d)continue;const l=d.querySelector(':scope>:not(summary)');if(l&&m.style)l.setAttribute('style',m.style);if(!d.open){menuKept.add(d);d.open=true}}
 const x=h.focus&&keptAll(n,h.focus)[h.fnth];if(x)x.focus({preventScroll:true})}
function keptKids(box,from,again){const kids=[...from.childNodes],ids=new Set(kids.map(n=>n.id).filter(Boolean)),byId=new Map(),used=new Set();
 for(const o of box.children)if(o.id&&!byId.has(o.id))byId.set(o.id,o);
 const stays=o=>!o.id||ids.has(o.id)&&byId.get(o.id)===o&&!used.has(o);  // a node with an id the new markup doesn't have goes: never moved around
 let at=box.firstChild;
 for(const n of kids){const el=n.nodeType===1,src=el?n.outerHTML:null;while(at&&!stays(at))at=at.nextSibling;
  let o=el&&n.id?byId.get(n.id):null;if(o&&(used.has(o)||o.tagName!==n.tagName))o=null;
  if(!o&&at&&!(at.nodeType===1&&at.id)&&!(el&&n.id)&&at.nodeType===n.nodeType&&(el?drawnHTML.get(at)===src:at.nodeValue===n.nodeValue))o=at;  // no id: the same thing in the same place
  let put=n;
  if(o){const was=drawnHTML.get(o);
   if(!el||was===src)put=o;
   else if(was!=null&&agoFree(was)===agoFree(src)){const fresh=n.querySelectorAll('time,.elapsed');o.querySelectorAll('time,.elapsed').forEach((x,i)=>{const y=fresh[i];if(y&&x.textContent!==y.textContent&&(x.getAttribute('datetime')||x.dataset.since)===(y.getAttribute('datetime')||y.dataset.since))x.textContent=y.textContent});drawnHTML.set(o,src);put=o}
   else if(foldKept(n)){for(const a of [...o.attributes])if(!n.hasAttribute(a.name))o.removeAttribute(a.name);for(const a of n.attributes)if(o.getAttribute(a.name)!==a.value)o.setAttribute(a.name,a.value);
    drawnHTML.set(o,src);keptKids(o,n,again);put=o}
   else if(typedKept(o,n,src))put=o
   else if(pressedIn(o,again))put=o}  // swapped once it's let go
  if(put===n&&el)drawnMark(n,src);
  if(o&&put===n){const h=heldTake(o);o.replaceWith(n);heldPut(n,h);if(at===o)at=n}  // swapped where it stood, so nothing after it moves
  // Lines without an id before it that go or changed are passed over (removed below), so it isn't moved: a node moved
  // under the pointer gets no click, and loses its focus
  if(put===o)for(let k=at;k&&!k.id||k===o;k=k.nextSibling)if(k===o){at=k;break}
  used.add(put);if(put===at)at=at.nextSibling;else box.insertBefore(put,at)}
 for(const o of [...box.childNodes])if(!used.has(o)&&!pressedIn(o,again))o.remove()}
// The field someone is typing in is never swapped for a copy, even when what's around it changed (a status line, a
// note): on a phone a new field starts a new keyboard session, and spell check and suggestions drop out for a moment.
// Everything around it is redrawn from the new markup; the field itself (text, caret, keyboard state) stays. Only when
// the new markup has the same field (same id and tag) on the same path; otherwise the node is swapped as before.
function typedKept(o,n,src){const f=document.activeElement;if(!f?.id||f===o||!o.contains(f)||!f.matches(TYPED))return false;
 const g=n.querySelector('#'+CSS.escape(f.id));if(!g||g.tagName!==f.tagName)return false;
 const up=(x,top)=>{const p=[];for(;x!==top;x=x.parentNode)p.push(x);return p},fs=up(f,o),gs=up(g,n);
 if(fs.length!==gs.length||fs.some((x,i)=>x.tagName!==gs[i].tagName))return false;
 const attrs=(x,y)=>{for(const a of [...x.attributes])if(!y.hasAttribute(a.name))x.removeAttribute(a.name);for(const a of y.attributes)if(x.getAttribute(a.name)!==a.value)x.setAttribute(a.name,a.value)};
 attrs(o,n);for(let i=fs.length-1;i>=0;i--){const x=fs[i],y=gs[i],xp=fs[i+1]||o,yp=gs[i+1]||n;
  for(const c of [...xp.childNodes])if(c!==x)c.remove();const ys=[...yp.childNodes],at=ys.indexOf(y);x.before(...ys.slice(0,at));x.after(...ys.slice(at+1));
  if(x!==f)attrs(x,y)}
 drawnHTML.set(o,src);return true}
// A change to built markup goes through the DOM: the parsed copy, changed with DOM calls, written back by the browser.
const htmlEdit=(h,f)=>{const t=document.createElement('template');setHTML(t,h);f(t.content);return new SafeHTML(t.innerHTML)};
// Nodes already on the page or parsed from html``, written out again by the browser (an element whole, a text node escaped)
const nodeHTML=(...ns)=>new SafeHTML(ns.map(n=>!n?'':n.nodeType===1?n.outerHTML:n.nodeType===3?esc(n.data):'').join(''));
// '' stays falsy
const orEmpty=h=>String(h)?h:'';
// A setting this Machine can't save (it runs without a settings file): plain words first, the file and its key under
// Show more for whoever wants them
const CANT_SAVE='This can’t be changed on this Machine.';
const cantSaveMore=key=>html`<details class="tech cant-save"><summary>Show more</summary><p>${t('Set in config.json ({}) on this computer.',key)}</p></details>`;
const htmlT=(key,...a)=>{const tok=i=>`\u0000${i}\u0000`;let s=esc(t(key,...a.map((v,i)=>v instanceof SafeHTML?tok(i):v)));a.forEach((v,i)=>{if(v instanceof SafeHTML)s=s.split(tok(i)).join(v.s)});return new SafeHTML(s)};
// A link from data: web, mail and phone links and this page's own (relative or same origin) stay; anything else
// (javascript:, data:, a broken address) becomes '#'. safeURL in todos-cards.js is stricter: http(s) only, '' otherwise.
const safeHref=(u,base=location.href)=>{const v=String(u??'').trim();if(!v)return '#';try{const x=new URL(v,base);return ['http:','https:','mailto:','tel:'].includes(x.protocol)?v:'#'}catch{return '#'}};
const linkedinPath=u=>/^https:\/\/(?:[a-z]{2,3}\.)?linkedin\.com\/([^?#]*)/i.exec(u||'')?.[1];
const linkedinHandle=u=>{try{const slug=decodeURIComponent(/^in\/([^/]+)\/?$/i.exec(linkedinPath(u)||'')?.[1]||'');return /^[\p{L}\p{N}_-]+$/u.test(slug)&&!/^ac[ow]aa/i.test(slug)?slug:''}catch{return''}};
const linkedinLabel=u=>linkedinHandle(u)||t('LinkedIn profile');
const linkedinLink=(u,label=linkedinLabel(u),suffix='')=>html`<a href="${safeHref(u)}" target="_blank" rel="noreferrer">${label}${suffix}</a>`;
// Cut text with "…" after it, without the space or punctuation the cut ended on ("the rollout…", never "rollout.…")
const ellipsis=cut=>cut.replace(/[\s.,;:!?…]+$/,'')+'…';
const date=v=>v?fmtDHM(v,{month:'short',day:'numeric',year:'numeric'}):t('Not yet');
// Parts that load when first needed (dashboard_parts.py LAZY), named in LAZY_FILES. The page is drawn without them;
// once drawn whole and idle after the load event, lazySoon() fetches them one at a time, each once the browser is idle
// again and the owner has left the page alone for LAZY_QUIET ms (none in the first LAZY_QUIET ms either), so they never
// slow the start (all at once, they took the connections the page's data waited for; right after the load, running
// them kept a phone's first taps waiting for seconds, each part's styles restyling the whole page). A tab
// opened before its part is in asks for it at once (lazyPart). A page with every part inline (tests, the demo) has none
// to load. lazyPart(group): its file, loaded once (a failed load is tried again on the next call). lazyIn(group): it's
// there (or has no file). lazyRun(group,fn): fn now when it's there, else once it is, and once only: each to-do that
// needs a part asks for a redraw on every draw, which queued 60 to 80 whole redraws on a first load.
const lazyLoads={},lazyDone={},lazyWait={};let lazyAllRun=null,lazySoonRun=false;
// The message renderer needs its media helpers, reactions need their picker, and Pages needs the Graph's times and
// sources. Load each pair in parallel.
const lazyPeer={calendar:'invite',caledit:'invite',palette:'palacts',pages:'graph',msgview:'msgmedia',rx:'reactpick',mailtext:'quote',inboxclean:'routinetodos',ibactions:'ibviews',talk:'talkstep',compose:'mailhtml',settings:'support',help:'support',graph:'facts',learning:'facts',newtodo:'repeatpick'};
function lazyPart(group){const peer=lazyPeer[group],script=lazyScript(group);return peer&&!lazyIn(peer)?Promise.all([script,lazyPart(peer)]):script}
function lazyScript(group){const file=self.LAZY_FILES?.[group];if(!file||lazyDone[group])return Promise.resolve();
 // a load that fails while the Machine restarts (seconds: unreachable or a 502-504) is tried again for a while before it says Offline
 return lazyLoads[group]??=new Promise((ok,fail)=>{const until=Date.now()+45000,no=()=>{delete lazyLoads[group];fail(new Error(t('Offline.')))},
  again=()=>navigator.onLine!==false&&Date.now()<until?setTimeout(load,3000):no(),
  load=()=>{const s=document.createElement('script');s.src=file;s.onload=()=>{lazyDone[group]=true;ok()};
  s.onerror=()=>{s.remove();fetch(file,{cache:'no-store'}).then(r=>r.status>=502&&r.status<=504?again():no(),again)};document.head.append(s);
  // a file that stopped halfway says nothing in WebKitGTK (bodyIn): given up, so the next call loads it
  setTimeout(()=>{if(!lazyDone[group]&&s.isConnected)s.onerror()},45000)};
 if(group==='inbox'||group==='msgticks')Promise.all([lazyPart('receiptart'),group==='inbox'&&lazyPart('msgmedia')]).then(load,no);else load()})}
const lazyIdle=()=>new Promise(r=>self.requestIdleCallback?requestIdleCallback(r,{timeout:3000}):setTimeout(r,200));
const LAZY_QUIET=3000;let lazyTouched=performance.now();
for(const type of ['pointerdown','keydown','wheel','touchstart'])addEventListener(type,()=>{lazyTouched=performance.now()},{capture:true,passive:true});
const lazyQuiet=()=>new Promise(r=>{const wait=()=>{const left=LAZY_QUIET-(performance.now()-lazyTouched);if(left>0)setTimeout(wait,left);else lazyIdle().then(()=>performance.now()-lazyTouched<LAZY_QUIET?wait():r())};wait()});
// What opens from something already opened (dashboard_parts.LAZY 'press') comes at the first touch, not in its turn
addEventListener('pointerdown',()=>{lazyPart('press').catch(()=>{})},{capture:true,once:true,passive:true});
// The person popover loads only when someone opens it.
const lazyAll=()=>lazyAllRun??=(async()=>{for(const group of Object.keys(self.LAZY_FILES))if(group!=='cpop'){await lazyQuiet();await lazyPart(group).catch(()=>{})}})();
function lazySoon(){if(lazySoonRun||!self.LAZY_FILES)return;lazySoonRun=true;
 const go=()=>lazyAllRun||(lazyTouched=performance.now(),lazyAll());
 if(document.readyState==='complete')go();else{addEventListener('load',go,{once:true});setTimeout(go,5000)}}
// An earlier look picked with ?look=… (base-looks.js): at once, not after the page is quiet
try{(/look=/.test(location.search)||localStorage.look)&&lazyPart('looks')}catch{}
// The holidays (base-holiday.js): from Dec 14 until Jan 4, 2:00 on this device's clock ([month from 0, day, hour]: the
// one place to change it), or any day with ?look=holiday; never by date in a browser a test drives
const HOLIDAYS={from:[11,14],until:[0,4,2]},holidaySeason=(d=new Date())=>!navigator.webdriver&&(d>=new Date(d.getFullYear(),...HOLIDAYS.from)||d<new Date(d.getFullYear(),...HOLIDAYS.until));
try{(holidaySeason()||/look=holiday/.test(location.search)||localStorage.look==='holiday')&&lazyPart('holiday')}catch{}
addEventListener('popstate',e=>backPop(e));  // shell-back.js
const lazyIn=group=>(!self.LAZY_FILES?.[group]||!!lazyDone[group])&&(!lazyPeer[group]||lazyIn(lazyPeer[group]));
// The browser pane's and the sign-in's frames wait in the markup as <template data-frame="<id>">, in their place, until
// first used: each empty frame made a document and a script context of its own on every load (~50 ms of a phone's start
// each). frameOn(id): the frame, put in its place first when it isn't there yet. Before that, $('#<id>') finds none.
function frameOn(id){const f=document.getElementById(id);if(f)return f;const tpl=document.querySelector(`template[data-frame="${id}"]`),n=tpl.content.firstElementChild;tpl.replaceWith(n);return n}
// Learning, Connections and Settings are drawn when they're opened, not while they're hidden (a first load drew them
// all, some 0.9 s on a slow phone). tabDraw(section,key,draw): draw now when the section shows, else the latest draw
// for that key waits and runs the moment it shows, before that frame paints (the observer; a tab switch asks at once).
const tabDue=new Map();
function tabDraw(id,key,draw){const due=tabDue.get(id)||tabDue.set(id,new Map()).get(id);if(document.getElementById(id)?.hidden){due.set(key,draw);return}due.delete(key);draw()}
function tabsDue(){for(const[id,due]of tabDue){if(!due.size||document.getElementById(id)?.hidden)continue;const draws=[...due.values()];due.clear();for(const draw of draws)try{draw()}catch(e){errCaught(e);console.error(e)}}}
{const o=new MutationObserver(tabsDue);for(const s of document.querySelectorAll('main>section'))o.observe(s,{attributes:true,attributeFilter:['hidden']})}
// What the whole page's layout follows (a chat open on To-dos, the calendar, the browser pane, Talk, a Graph trail...) is a
// class on <html> and <body>, m-…, each on exactly while its selector here finds something. The CSS asks the class, not
// body:has(…): one of those made every change anywhere in the page check the whole page's style again (about a second
// of a phone's main thread when the Graph opens). pageMarks() runs where these states change and, for the rest, from the
// watcher before the next paint (tests/test_page_marks_dashboard.mjs).
const PAGE_MARKS=[['m-chat','.chat-open #inbox:not([hidden])'],['m-limit','#limit-banner:not([hidden])'],['m-browser','#browser-pane:not([hidden])'],
 ['m-cal','#calendar:not([hidden])'],['m-week','#calendar.week:not([hidden])'],['m-talk','#talk-view:not([hidden])'],['m-dock','#talk-dock'],
 ['m-signin-full','#signin-dialog.signin-full[open]'],['m-modal','dialog[open]:modal:not(#palette):not(#new-card)']];  // + the Graph's and Connections' own, from their parts
function pageMarks(){const b=document.body;for(const[c,q]of PAGE_MARKS){let on=false;try{on=!!document.querySelector(q)}catch{}if(b.classList.contains(c)!==on)for(const e of[document.documentElement,b])e.classList.toggle(c,on)}}
const PAGE_MARK_ATTRS=['hidden','class','open'],pageMarksSeen=new MutationObserver(pageMarks);
// (a part that adds marks adds the attributes they read, and calls this again)
function pageMarksWatch(){pageMarksSeen.observe(document.documentElement,{subtree:true,childList:true,attributes:true,attributeFilter:PAGE_MARK_ATTRS});pageMarks()}pageMarksWatch();
function lazyRun(group,fn){if(lazyIn(group))return fn();const w=lazyWait[group]??=new Set;if(w.has(fn))return;w.add(fn);return pressWait(lazyPart(group),1).then(fn,e=>toast(e.message,true)).finally(()=>w.delete(fn))}
// lazyOpen(group,fn): lazyRun for what opens a dialog. Until that dialog shows (its part or its data on the way), what is
// typed is kept for its field, and no key reaches the page: letters typed right after Ctrl+K ran as shortcuts, and
// snoozed a to-do.
let keysFor,keysText='';
function lazyOpen(group,fn){const now=lazyIn(group),r=lazyRun(group,fn);if(!r?.finally)return r;const me=keysFor={},open=r.finally(()=>{if(keysFor===me)keysGive()});if(now)return open}
function keysGive(){const text=keysText;keysFor=keysText='';if(text&&document.activeElement.closest('dialog[open]'))document.execCommand('insertText',false,text)}
addEventListener('keydown',e=>{const k=e.key;if(!keysFor||e.ctrlKey||e.metaKey||e.altKey||!/^(.|Enter|Tab|Escape|Backspace|Arrow.+)$/.test(k))return;if(modalOpen()){keysGive();return}
 e.preventDefault();e.stopImmediatePropagation();if(k==='Backspace')keysText=keysText.slice(0,-1);else if(!k[1]&&!e.repeat)keysText+=k},true);
