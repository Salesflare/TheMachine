// Links to a tab or a sub-tab: #todos, #messages (also #events), #graph, #graph=orgs, #learning=changes (also
// #feedback), #connections, #connections=chat (and the tabs' own ids).
const TAB_LINKS={inbox:'inbox',todos:'inbox',suggestions:'inbox',conversations:'conversations',calendar:'calendar',routines:'routines',admin:'admin',pages:'pages',events:'events',messages:'events',graph:'people',people:'people',learning:'feedback',feedback:'feedback',connections:'health',health:'health'};
// A Graph sub-page (People, Organizations, Projects) shows at once: its pane is drawn already, or the page
// says it's loading; the Graph's quiet refresh comes after. The switch never waits for the Machine's answer.
// A Connections kind (a link, Details, the palette) leaves a setup left open there, as the side list does; + Add keeps it.
function showTab(tab,pane){if(tab==='people'&&pane){graphPane=pane;localStorage.setItem('graph-pane',pane);const view=$('#people-view'),was=graphNode;graphNode='';$('#people-query').value='';
  if(view.querySelector(`[data-graph-panel="${CSS.escape(pane)}"]`)&&view.dataset.mode==='list'&&!was){lazyRun('graph',()=>showGraphPane(pane));graphSkip=!$('#people').hidden&&Date.now()-graphAt<60000}  /* the lists on screen are a minute old at most: no reload */
  else if(was&&!graphKept){view.dataset.mode='loading';lateShow(()=>{if(view.dataset.mode!=='loading')return;view.innerHTML='<p class="pager-loading" role="status">Loading…</p>';$('#people').classList.remove('graph-on-node')})}}  /* the page stays up for a fast answer */
 if(tab==='health'&&pane){healthPane=pane==='phone'?'other':pane;healthPicked=true}if(tab==='feedback'&&pane==='team')pane='shared';if(tab==='feedback'&&LEARN_PANES.some(([id])=>id===pane)){learnPane=pane;try{localStorage.setItem('learn-pane',pane)}catch{}}
 document.querySelector(`nav [data-tab="${tab}"]`)?.click();if(tab==='health')lazyRun('connections',()=>{if(pane&&pane!=='add')connLeave();renderHealthTabs()});if(tab==='feedback')lazyRun('learning',()=>learnTabs())}
function openTabLink(){state.main_chat&&lazyPart('mainchat').catch(()=>{});if(openRoutineLink())return;const hash=location.hash;if(/^#recap$/.test(hash))return lazyRun('recap',()=>recapOpen());if(hash.startsWith('#ai='))return lazyRun('settings',()=>aiOpenConnection(hash.slice(4)));const st=/^#settings(?:[/=]([a-z]+))?$/.exec(hash);if(st){if($('#settings').hidden||st[1]&&st[1]!==settingsNow)showSettings(st[1]);return}const m=/^#([a-z]+)(?:=([a-z]+)|\/\d+|(?<=^#admin)\/[a-z]+)?$/.exec(hash);if(!m||!TAB_LINKS[m[1]])return;
 const tab=TAB_LINKS[m[1]];if(tab==='pages'&&!state?.living_pages||tab==='admin'&&!state?.admin_page)return;if(tab==='people'&&graphPaneOk(m[2])){if(!$('#people').hidden&&!graphNode&&graphShown===m[2])return;showTab(tab,m[2]);return}
 // a tab's own link stays in the address, so a reload lands there again; a refresh with the tab on screen leaves it be.
 // A link that does something there (#connections=add) goes once handled, so the same link works again.
 if(!m[2]){if($('#'+tab).hidden)showTab(tab);return}history.replaceState(null,'',location.pathname+location.search);showTab(tab,m[2])}
// Another tab tapped (or opened by the app): a link to some other tab leaves the address
$('nav').addEventListener('click',e=>{const t=e.target.closest('button')?.dataset.tab,m=/^#([a-z]+)(?:[=/][\w-]+)?$/.exec(location.hash),was=m&&(m[1]==='fleet'?'fleet':TAB_LINKS[m[1]]);
 if(t&&was&&was!==t)history.replaceState(null,'',location.pathname+location.search)});
// A tapped phone notification opens #chat=<its tag> (mobile/www/inject.js, and every app out there): a to-do's id is
// its chat; the other tags (assistant.py push_send, app_wake) and a bare kind (several at once) open their own view.
function pushRoute(tag){let m;if((m=/^(?:ai-send-)?([a-f0-9]{16})$/.exec(tag)))return '#chat='+m[1];
 if(tag==='digest'||tag==='evening')return '#digest='+(tag==='digest'?'morning':'evening');  // that digest, to read (openDigestLink)
 if(/^fleet-brief(-fl_[0-9a-f]{16})?$/.test(tag))return '#todos';
 if((m=/^go-([a-z]+)(__|--)([a-z0-9]+)$/.exec(tag))&&TAB_LINKS[m[1]])return '#'+m[1]+(m[2]==='__'?'/':'=')+m[3];  // a page, a routine: the place itself (app_tag, machine/delivery/push.py)
 if(/^ai-(passkey|certificate)$/.test(tag))return '#settings/apps';
 if((m=/^fleet-(?:task-page|review)-([a-f0-9]{16})$/.exec(tag)))return '#card='+m[1];
 if((m=/^fleet-((?:q|fn)_[a-f0-9]{16})$/.exec(tag)))return '#fleet='+m[1];
 if(tag.startsWith('ai-signin'))return '#signin-ai='+(tag.slice(10)||'claude');
 if((m=/^source-([a-f0-9]{12})$/.exec(tag)))return '#reconnect='+m[1];
 if(tag.startsWith('recap-'))return '#recap';
 if(tag==='fleet'||tag.startsWith('fleet-'))return '#fleet';
 return '#todos'}  // a test, new to-dos, results and reminders together
// The weekly recap's links say which kind of line they are (#recap:<kind>:<where>, machine/app/recap_week.py): counted on
// this Machine only, then on to where it goes
const recapTap=kind=>request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action:'recap_tap',args:{kind}})}).catch(()=>{});
function openRecapLine(e){const m=/^#recap:([a-z]{2,10}):([\w=/-]+)$/.exec(location.hash);if(!m)return;recapTap(m[1]);const to=location.pathname+location.search+'#'+m[2];
 if(e)location.replace(to);else history.replaceState(null,'',to)}  // as the page loads its own route functions read it
addEventListener('hashchange',openRecapLine);openRecapLine();
function openPushLink(changed){const m=/^#chat=([A-Za-z0-9_-]{1,64})$/.exec(location.hash);if(!m||/^[a-f0-9]{16}$/.test(m[1]))return false;
 history.replaceState(null,'',location.pathname+location.search+pushRoute(m[1]));if(!changed&&location.hash.startsWith('#calendar?'))lazyRun('calendar',()=>calRoute());return true}  // a hash change reaches calRoute itself
// A pressed notice's place opens under a window or the phone's side menu: those close, as by Esc (a form with something typed asks).
// One with a step for Back (backOpen) closes by the changed address itself: only when that stays the same (all) here
function noticeClear(all){drawerHide();for(const d of modals.filter(d=>d.open&&(all||!backLayers.some(l=>l.el===d))).reverse()){if(!d.dispatchEvent(new Event('cancel',{cancelable:true}))&&d.open)return;if(d.open)d.close()}}
window.addEventListener('hashchange',()=>{if(/^#chat=(?![a-f0-9]{16}$)|^#card=.*&/.test(location.hash))noticeClear();openPushLink(true);openDigestLink();openChatLink();openSnoozeLink();openQuickLink();openResultLink();openCardLink();openFleetLink();openSharedLink();openTabLink();openConnectLink()});
let refreshes=0;
// A redraw keeps the field someone is in: focus and caret back on the same field (by id) when the redraw replaced it
function focusKept(draw){const a=document.activeElement,id=a&&a!==document.body&&a.id,sel=id&&a.matches?.(TYPED)?[a.selectionStart,a.selectionEnd]:null;draw();
 if(!id||document.activeElement?.id===id)return;const b=document.getElementById(id);if(!b||b.offsetParent===null)return;b.focus({preventScroll:true});if(sel)try{b.setSelectionRange(...sel)}catch{}}
// The same for a button, link or fold without an id in a list drawn whole (Connections, Calendar): the one with the same
// data takes the focus back. Call it before the list is drawn, and what it returns after
function focusIn(box){const a=document.activeElement;if(!a||a===box||!box.contains(a))return()=>{};
 const same=a.localName+[...a.attributes].filter(x=>/^(id|name|href|data-.*)$/.test(x.name)).map(x=>`[${x.name}="${CSS.escape(x.value)}"]`).join(''),n=[...box.querySelectorAll(same)].indexOf(a);
 return()=>{if(!a.isConnected)box.querySelectorAll(same)[n]?.focus({preventScroll:true})}}
// A release reaches pages that stayed open, but never under someone using the page: the new version waits until the
// page is hidden, or nothing was touched for a few minutes with nothing typed and no dialog open. Until then a small
// "Update ready" pill loads it at a press. A restart of the Machine alone serves the same page: it just reconnects.
const UPDATE_IDLE=3*60e3,UPDATE_AWAY=45e3,pageAt=Date.now();let lastInput=0,lastTouch=0,updateWaiting=false;
// Coming back to the page counts too: the update never lands right as someone returns to it.
for(const ev of ['pointerdown','pointermove','keydown','wheel','touchstart','input','scroll','focus'])addEventListener(ev,()=>{lastInput=Date.now();if(atRest())restCheck()},{capture:true,passive:true});
// At rest: hidden, another window has the focus, or nobody touched it for two minutes. What moves without end stands
// still then (--endless in CSS, the 'rest' event for scripts): each pulse or flake has the whole window drawn again.
const REST=12e4,atRest=()=>document.documentElement.hasAttribute('data-rest');let restT=0;
function restCheck(){clearTimeout(restT);const left=REST-Date.now()+Math.max(lastInput,pageAt),on=document.hidden||!document.hasFocus()||left<=0;
 if(on!==atRest()){document.documentElement.toggleAttribute('data-rest',on);dispatchEvent(new Event('rest'))}if(!on)restT=setTimeout(restCheck,left+50)}
addEventListener('blur',()=>setTimeout(restCheck));document.addEventListener('visibilitychange',()=>{if(!document.hidden)lastInput=Date.now();restCheck()});restCheck();
// Doing something on the page (a click, a key, a scroll by hand), unlike a window that opens under the pointer, gets
// the focus, or has the pointer pass over it
for(const ev of ['pointerdown','keydown','wheel','touchstart','input'])addEventListener(ev,()=>{lastTouch=Date.now()},{capture:true,passive:true});
// Typed and not saved yet: a text field (also in a folded card or another tab) that differs from what the page drew
// there. A closed panel never counts: what it still holds (a sent email's subject and body, a draft the page filled in)
// is not typing, and an open panel holds the update back by itself.
const TYPED='textarea,input:not([type]),input[type=text],input[type=search],input[type=email],input[type=url],input[type=tel],input[type=number]';
const inClosedPanel=el=>!!el.closest('dialog:not([open])');
const typedSomewhere=()=>[...document.querySelectorAll(TYPED)].some(t=>t.value&&t.value!==t.defaultValue&&!inClosedPanel(t))||[...document.querySelectorAll('[contenteditable=""],[contenteditable=true]')].some(t=>t.textContent.trim()&&!inClosedPanel(t));
// Talk (built to go on with the phone locked), a recording, files waiting on a message and a message on its way are in
// use too, whatever is typed or touched
const pageInUse=()=>!!(talk||mic||chatPending.length||[...chatHeld.values()].some(f=>f.length)||chatSaves.size)||typedSomewhere()||!localCache.on&&outbox.items.length>0||!!document.querySelector('dialog[open]')||placeBusy();
// Safe to load the new version now: nothing typed or open, and the page is hidden, idle for a few minutes, only just
// opened (an older copy the app started with, before anything was done on it), or a window in the background (another
// window has the focus, as a desktop app's window often does for days) that nobody did anything in for a bit
function updateSafe(){if(pageInUse())return false;if(document.hidden)return true;if(!lastTouch&&Date.now()-pageAt<20e3)return true;
 if(!document.hasFocus()&&Date.now()-Math.max(lastTouch,pageAt)>=UPDATE_AWAY)return true;return Date.now()-Math.max(lastInput,pageAt)>=UPDATE_IDLE}
function updateNow(){try{sessionStorage.setItem('tm-update-view',JSON.stringify({at:Date.now(),tab:document.querySelector('nav button[data-tab].active')?.dataset.tab||'',y:Math.round(scrollY)}))}catch{}
 // the place comes back through updateViewBack, never the browser's own: that one lands late, over a link's to-do
 try{history.scrollRestoration='manual'}catch{}if(talk)talkEnd();shellDrop().finally(()=>location.reload())}
// Never in a loop: when the page that came back is still not the server's (a copy kept somewhere on the way), only the pill
function updateMaybe(){if(!updateWaiting||!updateSafe())return false;let last=0;try{last=+sessionStorage.getItem('tm-update-at')||0}catch{}if(Date.now()-last<6e4)return false;
 try{sessionStorage.setItem('tm-update-at',String(Date.now()))}catch{}updateWaiting=false;updateNow();return true}
function uiVersionCheck(){if(!state.ui_version||UI_VERSION.startsWith('__')||state.ui_version===UI_VERSION)return false;
 if(!updateWaiting){updateWaiting=true;for(const b of document.querySelectorAll('[data-update-ready]'))b.hidden=false}return updateMaybe()}
// After a quiet update: back on the tab and at the place the page was, unless it opened with a link (that link's view
// stays, also one that left the address once handled: neither the tab nor the old place on the page come back over it).
// So does a link that comes in after the page opened, while it still loads its to-dos (the app handing one in).
const linkAtLoad=!!location.hash;let linkSinceLoad=false;addEventListener('hashchange',()=>{linkSinceLoad=true},true);
// the browser's own place back again from the first thing done on the page (it would still land late before that)
if(history.scrollRestoration==='manual')for(const ev of ['pointerdown','keydown','wheel','touchstart'])addEventListener(ev,()=>{try{history.scrollRestoration='auto'}catch{}},{once:true,capture:true,passive:true});
function updateViewBack(){let v=null;try{v=JSON.parse(sessionStorage.getItem('tm-update-view')||'null');sessionStorage.removeItem('tm-update-view')}catch{}if(!v||!(Date.now()-v.at<6e4))return;
 if(location.hash||linkAtLoad||linkSinceLoad)return;if(v.tab)document.querySelector(`nav button[data-tab="${CSS.escape(v.tab)}"]`)?.click();requestAnimationFrame(()=>{if(!linkSinceLoad)scrollTo(0,+v.y||0)})}
// A new release: the app's copy of the page goes, so the reload gets the new one from the Machine
async function shellDrop(){try{for(const k of await caches.keys())if(k.startsWith('tm-shell'))await caches.delete(k)}catch{}}
// A snooze whose time has passed is back, even before the service's next wake-up reaches this page: never show a past
// "Snoozed until", and refresh again right when the next one ends
let wakeTimer=null;
// The quiet Browser pill beside Settings: the Machine's browser view in a new tab, only when this Machine has one
function browserPill(st){const u=String(st?.browser_link||''),ok=/^https?:\/\//i.test(u),p=$('#settings-browser');for(const a of [$('#open-browser'),p?.querySelector('a')]){if(!a)continue;if(ok)a.href=u;else a.removeAttribute('href')}$('#open-browser').hidden=!ok;if(p)p.hidden=!ok}
function wakeSnoozed(st){const now=Date.now(),next=wakeDue(st?.suggestions);
 clearTimeout(wakeTimer);if(next<Infinity&&next-now<864e5)wakeTimer=setTimeout(()=>refresh(true),next-now+3000);return st}
// What the owner just pressed is done within seconds: read again every 2 s until it is, for a calendar or document change as for a message.
// A merge (it runs tests) and a finish (an agent works) take longer and wait for the ordinary poll.
// Follow-ups going out spaced (30-45 s apart) are watched every 5 s: their progress to-do moves on without a 2 s poll for minutes.
const sendWatch=()=>{clearTimeout(sendWatch.t);const batch=state.follow_up_progress?.some(p=>p.going),
 wait=state.suggestions?.some(s=>!(batch&&s.follow_up)&&chatSends(s,a=>!/merge|finish/.test(a.kind)).some(x=>/queued|sending/.test(x.st.status)))?2e3:fr?.changing.size?3e3:batch&&5e3;  // fr.changing: the review's Change, every 3 s until each rewrite is back
 if(wait)sendWatch.t=setTimeout(()=>{refreshWhenReady();if(chatId)chatPoll()},wait)};
// A status read that started before an edit shown at once (a rename) is older than the screen: read again instead of
// putting the old value back for a moment.
let localEdits=0;
// A question answered or a hint closed here is gone at the press, also from a status that comes in while that is saved, and back with
// the reason when saving fails. gone(a status) takes it out of one and gives back what puts it in again (goneFrom); save() posts it.
const goneSaving=new Map(),goneFrom=(o,key,left=null)=>{if(!o||!(key in o))return()=>{};const was=o[key];o[key]=left;return()=>{o[key]=was}};
async function goneNow(gone,save,draw=()=>focusKept(render)){const id={},end=()=>{goneSaving.delete(id);localEdits++};
 goneSaving.set(id,{gone,back:gone(state)});localEdits++;draw();
 try{const r=await save();end();draw();return r??true}catch(e){const {back}=goneSaving.get(id);end();back();for(const g of goneSaving.values())g.back=g.gone(state);draw();errCaught(e);toast(e.message,true)}}
// The session is gone (signed out elsewhere, run out) or another owner: nothing of the old one stays on this device.
// Reload once so the sign-in gate takes over, never in a loop.
async function cacheGone(reload){await localCache.wipe();if(reload==='owner')return location.reload();if(!reload)return;let last=0;try{last=+sessionStorage.getItem('cache-gone-reload')||0;sessionStorage.setItem('cache-gone-reload',String(Date.now()))}catch{}if(Date.now()-last>6e4)location.reload()}
// the kept copy: on any change in the cards, else at most every 15 s
let statusSaved=0,statusSig='';
// Who this page is for, asked once: the CSRF token a page copy lacks, and whether this device keeps data for this owner
let sessionAsked=false;
async function sessionCheck(){if(sessionAsked||!localCache.on&&csrfLive)return;sessionAsked=true;
 try{const s=await inTime(signal=>request('api/session',{redirect:'manual',signal}));if(s.csrf&&!csrfLive){csrfLive=s.csrf;csrfSet?.()}
  if(localCache.on&&s.cache_scope&&s.cache_scope!==CACHE_SCOPE)await cacheGone('owner')}
 catch(e){sessionAsked=false;if(e.sessionGone||e.status===401||e.status===403)await cacheGone(!!e.sessionGone)}}
// api/status as the changes since the answer this page holds (machine/web/status_delta.py): a part left out is the
// same, a row {"=":id} is that row as before. statusRaw stays as the server sent it; the page works on a copy.
let statusRaw=null;
// A deep copy of JSON values, the same as JSON.parse(JSON.stringify(v)) gives (a key whose value is undefined left out,
// undefined in a list as null, a "__proto__" key a key like any other) in a fifth of the time: the status is a few
// hundred KB and was copied that way on every load, before the first drawing (tests/test_status_copy_dashboard.mjs)
function jsonCopy(v){if(v===null||typeof v!=='object')return typeof v==='function'?undefined:v;
 if(Array.isArray(v)){const n=v.length,o=new Array(n);for(let i=0;i<n;i++){const x=jsonCopy(v[i]);o[i]=x===undefined?null:x}return o}
 const o={};for(const k of Object.keys(v)){const x=jsonCopy(v[k]);if(x===undefined)continue;
  if(k==='__proto__')Object.defineProperty(o,k,{value:x,enumerable:true,writable:true,configurable:true});else o[k]=x}return o}
function statusMerge(r){if(!r._since){statusRaw=r;return jsonCopy(r)}const out=deltaJoin(statusRaw,r);if(!out)return null;
 statusRaw=out;return jsonCopy(out)}
// What only Settings shows: not in the status, Settings fetches them (loadSettingsViews)
const SETTINGS_ONLY=['agents_settings','signatures','lookups','own_addresses'];
// Each read has a deadline (inTime): one that never answers would hold every later refresh back (refreshes)
const statusRead=path=>inTime(signal=>request(path,{redirect:'manual',signal}));
async function statusGet(){const since=statusRaw?._token,got=statusMerge(await statusRead('api/status'+(since?'?since='+encodeURIComponent(since):'')));
 if(got)return got;statusRaw=null;return statusMerge(await statusRead('api/status'))}
// What's new (state.whats_new, machine/store/whats_new.py): one small notice, tried once per opening of the dashboard, a
// moment after a live status. Never over a dialog, an open to-do, Talk or the hello, or while typing: then it waits for
// the next opening. The dialog is a lazy part (shell-whats-new.js), loaded only when there is something to tell.
// quietNow: the same calm moment for any notice that comes by itself (also the phone app's pushAskMaybe).
let wnTried=false;
const quietNow=()=>!document.hidden&&!!state&&!document.querySelector('dialog[open]')&&!chatId&&!talk&&!talkViewOn()&&!state.greeting&&!document.activeElement?.closest?.('input,textarea,select,[contenteditable]');
const wnQuiet=()=>!!state?.whats_new&&quietNow();
function whatsNewMaybe(){if(wnTried||document.hidden||!state?.whats_new?.entries?.length)return;wnTried=true;setTimeout(()=>{if(wnQuiet())lazyRun('whatsnew',()=>{if(wnQuiet())whatsNewOpen(state.whats_new)})},600)}
// The device's copy of the status (localCache.put): copying and sealing it is a pass over the whole status, so until the
// page's first drawing is whole it waits for just after the next paint, like the rest of that drawing (render, first)
// (a newer status saved meanwhile stays: a waiting one is dropped)
let statusSaves=0;
function statusSave(s){const n=++statusSaves;if(drawnWhole){localCache.put('status',s);return}let saved=false;
 const save=()=>{if(!saved&&n===statusSaves){saved=true;localCache.put('status',s)}};requestAnimationFrame(()=>setTimeout(save));setTimeout(save,300)}
async function refresh(poll=false){refreshes++;try{const edits=localEdits,asked=Date.now(),next=wakeSnoozed(await statusGet());if(edits!==localEdits)return await refresh(poll);
 // A to-do just closed or snoozed here whose save is still on its way stays so: this status is from before it
 for(const id of atOnceSaving.keys()){const a=cardOf(id),b=next.suggestions?.find(s=>s.id===id);if(a&&b)Object.assign(b,{status:a.status,closed_at:a.closed_at,snoozed_until:a.snoozed_until})}
 for(const g of goneSaving.values())g.back=g.gone(next);
 // Settings' own (api/settings) stay until it fetches them again
 for(const k of SETTINGS_ONLY)if(!(k in next)&&k in state)next[k]=state[k];
 // _kept: the status the Machine built a moment ago (a page's first read, dashboard.html statusEarly), shown as a copy
 // like the device's own (shownCached) while the current one is asked for right after; it comes in as a change list
 sessionCheck();const kept=next._kept;shownCached=kept!=null;shownAt=Date.now()-(kept||0)*1e3;if(localCache.on&&!shownCached){const sig=(next.suggestions||[]).map(x=>x.id+x.status).join();if(sig!==statusSig||Date.now()-statusSaved>15000){statusSaved=Date.now();statusSig=sig;statusSave(next)}}
 // The Graph draws when its read is in (a poll waits while a menu there is open). Never waited for here: a read that
 // never answers would hold every later refresh back (refreshes)
 state=next;self.mateCheck?.();self.factsKeep?.();if(state.show_there)lazyPart('there').then(()=>thStart()).catch(()=>{});pressSaid();netSet(false);cardsMerge();browserPill(state);if(state.source_url)$('#source-code').href=state.source_url;if(uiVersionCheck())return;
 // A list that comes in while the pointer is down on it is drawn once it's let go: a to-do that moved in between got no click
 if(kbInput!=='pointer'||!pressedIn($('#suggestions'),render))focusKept(render);
 if(!shownCached)readyShown();if(fr)frRefresh();deviceRender();sendWatch();sentWhere();openPushLink();openDigestLink();openChatLink(true);openSnoozeLink();openQuickLink();openResultLink();openSendLink();cardLandAgain(asked);openCardLink();openFleetLink();openSharedLink();openTabLink();openConnectLink();whatsNewMaybe();if(lazyIn('graph')&&!$('#people').hidden&&(!poll||(Date.now()-graphLoadedAt>=GRAPH_POLL_MS||graphWaiting()&&state.fleet?.stamp!==graphFleetStamp)&&!$('#people-view').querySelector(MENUS_OPEN)))people(graphNode,'poll');if(lazyIn('calendar'))try{if(!$('#calendar').hidden)calendarView();else calCount()}catch(e){errCaught(e);console.error(e)}if(refreshFailed){notice('');refreshFailed=false}retryIn=0;clearTimeout(retryTimer);if(outbox.items.length)outboxFlush();if(kept!=null)requestAnimationFrame(()=>setTimeout(()=>refresh()));return true}catch(e){errCaught(e);refreshFailed=true;if(e.sessionGone||e.status===401||e.status===403)await cacheGone(!!e.sessionGone);if(e.offline){notice('');clearTimeout(retryTimer);retryIn=e.retryAfter||Math.min(30000,(retryIn||2500)*2);retryTimer=setTimeout(refreshWhenReady,e.retryAfter?retryIn:retryIn*(.8+Math.random()*.4));netSet(true,e.restarting)}else notice(e.message,true);staleLine(e.restarting?(netSetup?t('Setting up…'):t('Restarting · retrying')):shownAt?t('Offline · updated {}',hhmm(shownAt)):'Unavailable');if(!state?.suggestions)$('#suggestions').innerHTML=e.restarting?'<div class="empty all-clear first-look-empty restarting"><img class="sticker" src="brand/wave.webp" alt=""><div><strong class="backfill-run">'+(netSetup?t('Setting up your Machine…'):t('Your Machine is restarting.'))+'</strong><small>'+t('Back in a moment.')+'</small></div></div>':e.slow?'<div class="empty all-clear"><img class="sticker" src="brand/wave.webp" alt=""><div><strong>'+t(NET_SLOW_TEXT)+'</strong><small>'+t('Back in a moment.')+'</small></div></div>':'<div class="empty all-clear"><img class="sticker" src="brand/sad.webp" alt=""><div><strong>I can’t reach the assistant.</strong>I’ll keep trying every 30 seconds.</div></div>',notice('');return false}finally{refreshes--}}
$('nav').onclick=e=>{const t=e.target.closest('button');if(!t?.dataset.tab)return;for(const b of document.querySelectorAll('nav button[data-tab]')){b.classList.toggle('active',b===t);b.setAttribute('aria-current',b===t?'page':'false')}for(const s of document.querySelectorAll('main>section'))s.hidden=s.id!==t.dataset.tab;pageMarks();tabsDue();if(t.dataset.tab==='people'&&!graphSkip){const again=!!$('#people-view').innerHTML&&$('#people-view').dataset.mode!=='loading';lazyRun('graph',()=>{pairsSettle();people(graphNode,again)})}graphSkip=false;if(t.dataset.tab==='health')savedLogins();if(t.dataset.tab==='events'&&!$('#results').innerHTML){$('#results').innerHTML='<p class="muted">Loading…</p>';searchMessages()}if(t.dataset.tab==='fleet')fleetShown=fleetView(true);requestAnimationFrame(()=>{document.querySelectorAll('.fleet-tabs,.sub-tabs').forEach(tabsShow);kbLand()})};
// The desktop sidebar (from 1024px): the cards as a quiet list under the tabs, by section, each section folds (Done
// starts folded) and the fold is remembered; a filter on the titles; the whole sidebar folds to icons.
const sideStore={get:k=>{try{return localStorage.getItem(k)}catch{return null}},set:(k,v)=>{try{localStorage.setItem(k,v)}catch{}}};
const sideFolded=(()=>{try{const v=JSON.parse(sideStore.get('side-folded'));if(Array.isArray(v))return new Set(v)}catch{}return new Set(['done'])})();
// Waiting on others and Older start folded like Done, also where folds were saved before they existed: their saved state is that they're open
const SIDE_SHUT=/^(waiting|older)$/,sideOpen=k=>SIDE_SHUT.test(k)?sideFolded.has(k+':open'):!sideFolded.has(k);
const CHEVRON='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>';
let sideGroups=[],sideCounts={},sideHTML='';
// The sidebar's groups show the first few (Done 10, an active group 8) and a quiet Show more adds 20 per tap; folding a
// group starts it over. Done counts every done card and loads the next ones from the Machine as it goes. A search shows
// every match, done cards too, also those not loaded yet. Done is newest first, the to-dos that look done among the
// closed ones by when they started to (doneAt).
const SIDE_STEP=20,sideShown={},sideFirst=k=>k==='done'?10:8;
const titleHas=(x,q)=>(String(x.title||'')+' '+cardWho(x)).toLowerCase().includes(q);  // its title or who it went to
function sideAll(items,key,q=''){let all=q?items.filter(x=>titleHas(x,q)):items;if(key!=='done')return all;
 const extra=[...pagers.get(doneKey())?.items||[],...q&&doneFound.q===q?doneFound.items:[]],seen=new Set(all.map(x=>x.id));
 return [...all,...extra.filter(x=>!seen.has(x.id)&&(!q||titleHas(x,q)))].sort((a,b)=>doneAt(b).localeCompare(doneAt(a)))}
function sideList(items,key){const each=sideAll(items,key),all=key==='done'?doneFold(each):each,n=sideShown[key]||sideFirst(key),total=key==='done'?Math.max(each.length,(state?.done_counts?.[scopeFilter]??0)+each.filter(looksDone).length):each.length;
 return {list:all.slice(0,n),more:all.length>n||total>each.length&&pagers.get(doneKey())?.next!=null,count:total}}
const sideMoreRow=key=>html`<button type="button" class="side-more" data-side-more="${key}">Show more</button>`;
async function sideMore(key){sideShown[key]=(sideShown[key]||sideFirst(key))+SIDE_STEP;
 if(key==='done'){const items=sideGroups.find(g=>g[2]==='done')?.[0]||[],p=donePager();for(let i=0;i<10&&doneFold(sideAll(items,'done')).length<sideShown.done&&p.next!=null&&!p.failed;i++)await pagerMore(doneKey())}
 sideCards();if(chatOpen())render()}
document.addEventListener('click',e=>{const b=e.target.closest('[data-side-more]');if(!b)return;e.preventDefault();sideMore(b.dataset.sideMore)});
// A search also asks the Machine for done cards beyond the ones loaded
const doneFound={q:'',items:[]};let doneAsk=0;
function doneSearch(q){if(!q||doneFound.q===q||(state?.done_counts?.[scopeFilter]??0)<=sideAll(sideGroups.find(g=>g[2]==='done')?.[0]||[],'done').length)return;const n=++doneAsk;
 clearTimeout(doneSearch.t);doneSearch.t=setTimeout(async()=>{try{const r=await request(`api/cards/done?limit=50&q=${encodeURIComponent(q)}${scopeFilter==='all'?'':'&scope='+scopeFilter}`);if(n!==doneAsk)return;
  for(const c of r.cards)doneExtra.set(c.id,c);cardsMerge();doneFound.q=q;doneFound.items=r.cards;sideCards()}catch{}},250)}
function sideCards(groups){if(groups)sideGroups=groups;const q=$('#side-find').value.trim().toLowerCase(),box=$('#side-cards');doneSearch(q);
 const parts=sideGroups.map(([items,title,key])=>{const open=!!q||sideOpen(key),cut=q?{list:sideAll(items,key,q),more:false}:sideList(items,key),count=q?cut.list.length:cut.count;if(!count)return'';
  return html`<div class="side-group${['done','later','waiting','older'].includes(key)?' quiet':''}"><button type="button" class="side-head" data-side-fold="${key}" aria-expanded="${open}">${raw(CHEVRON)}<span>${title}</span><span class="count">${count}</span></button>${open?[cut.list.map(x=>sideRow(x,chatId)),cut.more?sideMoreRow(key):'']:''}</div>`}).filter(Boolean);
 const side=html`${scopeGroup('side-label',t('To-dos'))}${parts.length?parts:!q&&firstLookInfo(state.review_live||{})?'':html`<p class="side-empty">${q?'No to-dos match.':'No to-dos yet.'}</p>`}`;
 if(String(side)!==sideHTML){sideHTML=String(side);const back=sideKeep(box),focus=sideFocus(box);setHTML(box,side);back();focus();requestAnimationFrame(chatFades)}}
// A redraw (a reply from the Machine, whenever it lands) keeps the keyboard on the row or heading it was on.
function sideFocus(box){const f=document.activeElement,key=n=>n.getAttribute('href')||n.dataset.sideFold||n.dataset.sideMore||n.dataset.doneFold||n.dataset.scope;
 const k=f&&f!==box&&box.contains(f)&&key(f);if(!k)return()=>{};
 return()=>{const a=document.activeElement;if(a&&a!==document.body&&!box.contains(a))return;[...box.querySelectorAll('a[href],button')].find(n=>key(n)===k)?.focus({preventScroll:true})}}
// The card list scrolls in its own box (the computer's sidebar, the phone's drawer): a new card above keeps the rows in view where they were.
// Until the sidebar has scrolled (or taken focus, which can scroll it) it is at its top and there is nothing to keep: reading
// scrollTop while the page is still drawing forced a layout of the whole page before the first to-do was painted.
var sideMoved=false;for(const t of ['scroll','focusin'])document.addEventListener(t,e=>{if(!sideMoved&&e.target.closest?.('.app-side'))sideMoved=true},{capture:true,passive:true});
function sideKeep(box){const sc=sideMoved&&[box,box.parentElement,box.closest('.app-side')].find(x=>x&&x.scrollTop>0);if(!sc)return()=>{};const edge=sc.getBoundingClientRect().top,key=n=>n.getAttribute('href')||n.dataset.sideFold||n.dataset.sideMore||n.dataset.doneFold;
 const row=[...box.querySelectorAll('a[href],[data-side-fold],[data-side-more],[data-done-fold]')].find(n=>n.getBoundingClientRect().bottom>edge);if(!row)return()=>{};const k=key(row),top=row.getBoundingClientRect().top;
 return()=>{const n=[...box.querySelectorAll('a[href],[data-side-fold],[data-side-more],[data-done-fold]')].find(x=>key(x)===k);if(n){const d=n.getBoundingClientRect().top-top;if(Math.abs(d)>=1)sc.scrollTop+=d}}}
$('#side-find').addEventListener('input',()=>sideCards());
$('#side-find').addEventListener('keydown',e=>{if(e.key==='Escape'){e.target.value='';sideCards()}if(e.key==='Enter'){const a=$('#side-cards a');if(a)a.click()}});
$('#side-cards').addEventListener('click',e=>{const f=e.target.closest('[data-side-fold]');
 if(f){const k=f.dataset.sideFold+(SIDE_SHUT.test(f.dataset.sideFold)?':open':'');sideFolded.has(k)?sideFolded.delete(k):sideFolded.add(k);delete sideShown[k];sideStore.set('side-folded',JSON.stringify([...sideFolded]));sideCards();return}
 const sc=e.target.closest('[data-scope]');if(sc){scopeSet(sc.dataset.scope);return}
 const a=e.target.closest('a[href^="#chat="]');if(!a||e.ctrlKey||e.metaKey||e.shiftKey)return;e.preventDefault();const id=a.getAttribute('href').slice(6);
 if(id===chatId){showTab('inbox');return}chatGo(id)});
// Suggestions in the sidebar while a chat is open goes back to the overview
$('nav').addEventListener('click',e=>{if(!e.isTrusted||!chatId||$('#inbox').hidden||!e.target.closest('[data-tab="inbox"]'))return;history.replaceState(null,'',location.pathname+location.search);chatPushed=false;openChatLink();scrollTo(0,0)});
function sideSet(folded,save=true){document.documentElement.dataset.side=folded?'collapsed':'open';if(save)sideStore.set('side',folded?'collapsed':'open');
 const b=$('#side-toggle'),label=folded?'Expand sidebar':'Collapse sidebar';b.setAttribute('aria-expanded',String(!folded));b.setAttribute('aria-label',label);b.setAttribute('aria-keyshortcuts',SIDE_KEY_ARIA);b.title=label+' ('+SIDE_KEY+')';sideTipHide();requestAnimationFrame(chatFades)}
// Folded to icons, every row says what it is: a tooltip to its right (after a moment on hover, at once on keyboard focus),
// with its count in words, and the same words as its accessible name. Ctrl/⌘+B folds and unfolds.
const SIDE_MAC=/Mac|iPhone|iPad/.test(navigator.platform||navigator.userAgent),SIDE_KEY=SIDE_MAC?'⌘B':'Ctrl+B',SIDE_KEY_ARIA=SIDE_MAC?'Meta+B':'Control+B';
const sideTip=document.createElement('div');sideTip.id='side-tip';sideTip.setAttribute('role','tooltip');sideTip.hidden=true;document.body.append(sideTip);
let sideTipTimer=0,sideTipFor=null;
function sideTipText(el){if(el.id==='side-toggle')return el.getAttribute('aria-label')+' · '+SIDE_KEY;if(el.id==='side-search')return 'Search';if(el.id==='live')return $('#updated').textContent.trim()||'Refresh';
 if(el.matches('.app-side .head-side>.settings-link'))return (el.querySelector('.lbl')?.textContent.trim()||el.getAttribute('aria-label')||'')+(el.dataset.keys?' · '+el.dataset.keys:'');
 return (el.getAttribute('aria-label')||'')+(el.dataset.keys?' · '+el.dataset.keys:'')}
function sideLabels(){for(const b of document.querySelectorAll('.app-side nav [data-tab]')){const name=b.querySelector('.nl')?.textContent.trim()||'',n=+(b.querySelector('.badge')?.textContent||0),t=b.dataset.tab,c=sideCounts||{};
  const tr=window.t,more=t==='inbox'?(c.foryou?tr('{} for you',c.foryou):'')||(n?tr('{} waiting',n):''):!n?'':t==='health'?tr(['{} needs a look','{} need a look'],n):t==='people'?tr('{} waiting',n):t==='calendar'?tr('{} today',n):String(n);
  const label=more?name+' · '+more:name;if(b.getAttribute('aria-label')!==label)b.setAttribute('aria-label',label)}
 const live=$('#live'),u=$('#updated').textContent.trim();if(u&&live.getAttribute('aria-label')!==u)live.setAttribute('aria-label',u)}
function sideTipHide(){clearTimeout(sideTipTimer);if(sideTipFor){if(sideTipFor.dataset.tipTitle!==undefined){sideTipFor.title=sideTipFor.dataset.tipTitle;delete sideTipFor.dataset.tipTitle}sideTipFor=null}sideTip.hidden=true}
function sideTipShow(el){if(document.documentElement.dataset.side!=='collapsed'||!matchMedia('(min-width:1024px)').matches)return;sideLabels();const text=sideTipText(el);if(!text)return;
 if(el.title){el.dataset.tipTitle=el.title;el.title=''}  /* no second, native tooltip */
 sideTipFor=el;sideTip.textContent=text;const r=el.getBoundingClientRect(),side=$('#app-side').getBoundingClientRect();sideTip.style.left=Math.round(side.right+8)+'px';sideTip.style.top=Math.round(r.top+r.height/2)+'px';sideTip.hidden=false}
const SIDE_TIP_ON='.app-side nav [data-tab],.side-sub a,#side-toggle,#side-search,.app-side .head-side>.settings-link,#live';
$('#app-side').addEventListener('pointerover',e=>{const el=e.target.closest(SIDE_TIP_ON);if(!el||el===sideTipFor||e.pointerType==='touch')return;sideTipHide();sideTipTimer=setTimeout(()=>sideTipShow(el),300)});
$('#app-side').addEventListener('pointerout',e=>{const el=e.target.closest(SIDE_TIP_ON);if(el&&!el.contains(e.relatedTarget))sideTipHide()});
$('#app-side').addEventListener('focusin',e=>{const el=e.target.closest(SIDE_TIP_ON);sideTipHide();if(el&&focusVisible(el))sideTipShow(el)});
$('#app-side').addEventListener('focusout',sideTipHide);$('#app-side').addEventListener('click',sideTipHide);addEventListener('scroll',sideTipHide,{passive:true});
addEventListener('keydown',e=>{if(e.key==='Escape')sideTipHide();if(!(e.ctrlKey||e.metaKey)||e.altKey||e.shiftKey||e.key.toLowerCase()!=='b'||!matchMedia('(min-width:1024px)').matches||e.target.closest?.('textarea,input,select,[contenteditable]'))return;
 e.preventDefault();sideSet(document.documentElement.dataset.side!=='collapsed')});
{const o=new MutationObserver(()=>sideLabels());o.observe($('.app-side nav'),{subtree:true,childList:true,characterData:true});o.observe($('#updated'),{subtree:true,childList:true,characterData:true})}
sideSet(document.documentElement.dataset.side==='collapsed',false);
$('#side-toggle').onclick=()=>sideSet(document.documentElement.dataset.side!=='collapsed');
// Search, folded to its icon: opens the palette as the box does (shell-keys.js), the sidebar stays folded
$('#side-search').addEventListener('click',e=>{if(document.documentElement.dataset.side==='collapsed'&&matchMedia('(min-width:1024px)').matches){e.preventDefault();palOpen({todos:true})}});
// Below 1024px the sidebar is a drawer: the menu button, a swipe from the left edge or All to-dos in a chat opens it; ✕,
// the shade, Esc, a swipe to the left and the back button close it, and so does picking a row in it. While it is open
// the rest of the page is inert, so focus stays in it.
const DESK=matchMedia('(min-width:1024px)'),drawerIs=()=>document.documentElement.dataset.drawer==='open';
let drawerInert=[],drawerPopping=false,drawerStep=false,drawerFrom=null;
function drawerShow(on){const root=document.documentElement;if(on)root.dataset.drawer='open';else delete root.dataset.drawer;$('#drawer-open').setAttribute('aria-expanded',String(on));
 for(const el of drawerInert)el.inert=false;drawerInert=[];
 if(on)for(const el of document.body.children)if(!['app-side','drawer-scrim','side-tip'].includes(el.id)&&el.tagName!=='DIALOG'&&el.tagName!=='SCRIPT'&&!el.inert){el.inert=true;drawerInert.push(el)}}
function drawerOpen(){if(DESK.matches||drawerIs())return;drawerFrom=document.activeElement;sideTipHide();drawerShow(true);if(!history.state?.drawer)history.pushState({drawer:1},'',location.href);
 requestAnimationFrame(()=>$('#side-toggle').focus({preventScroll:true}))}
// visual only: a row that navigates takes the drawer's place on the history itself
function drawerHide(){if(!drawerIs())return;const back=document.activeElement&&$('#app-side').contains(document.activeElement);drawerShow(false);if(back&&!chatId)(drawerFrom?.isConnected&&drawerFrom.offsetParent?drawerFrom:$('#drawer-open')).focus({preventScroll:true})}
function drawerClose(){if(!drawerIs())return;drawerHide();if(history.state?.drawer){drawerPopping=true;history.back()}}
// back closes it; back onto the entry it pushed (it closed some other way meanwhile) steps over that entry; back from
// #graph=… to the plain page leaves the Graph for Suggestions
// (a step that only opened or closed the drawer is no navigation: drawerStep tells the other back handlers to sit it out)
addEventListener('popstate',()=>{const step=()=>{drawerStep=true;setTimeout(()=>{drawerStep=false})};if(drawerPopping){drawerPopping=false;step();return}if(drawerIs()&&!history.state?.drawer){drawerHide();step();return}
 if(history.state?.drawer&&!drawerIs()){drawerPopping=true;step();history.back();return}
 if(!location.hash&&!$('#people').hidden&&!graphNode)showTab('inbox')});
$('#drawer-open').onclick=drawerOpen;$('#topbar-title').onclick=e=>{e.preventDefault();scrollTo({top:0,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'})};$('#drawer-scrim').onclick=drawerClose;
// Search on a phone: the top bar's search icon opens the palette (defined with the action registry below)
$('#find-open').onclick=()=>palOpen();
$('#side-toggle').addEventListener('click',e=>{if(DESK.matches)return;e.stopImmediatePropagation();drawerClose()},true);
addEventListener('keydown',e=>{if(e.key==='Escape'&&drawerIs()&&!document.querySelector('dialog[open]')){e.preventDefault();drawerClose()}});
DESK.addEventListener('change',()=>{if(DESK.matches&&drawerIs()){drawerShow(false);if(history.state?.drawer)history.replaceState(null,'',location.href)}});
// picking a tab, a card, a Graph row, Settings or Browser closes it
$('#app-side').addEventListener('click',e=>{if(!drawerIs()||!e.isTrusted)return;const t=e.target.closest('nav button[data-tab],.side-cards a,.side-sub a,#open-settings,#open-browser');if(!t||e.ctrlKey||e.metaKey||e.shiftKey)return;
 drawerHide();setTimeout(()=>{if(history.state?.drawer){drawerPopping=true;history.back()}})},true);
// swipe: from the left edge to open, to the left on the drawer to close
{let sw=null;
 addEventListener('touchstart',e=>{if(DESK.matches||e.touches.length!==1)return;const t=e.touches[0],open=drawerIs();
  if(!open&&t.clientX>24||document.querySelector('dialog[open]'))return;if(open&&!$('#app-side').contains(e.target)&&e.target.id!=='drawer-scrim')return;sw={x:t.clientX,y:t.clientY,open,dx:0,lock:null}},{passive:true});
 addEventListener('touchmove',e=>{if(!sw)return;const t=e.touches[0],dx=t.clientX-sw.x,dy=t.clientY-sw.y;
  if(sw.lock===null&&Math.hypot(dx,dy)>8)sw.lock=Math.abs(dx)>Math.abs(dy)*1.3?'x':'y';if(sw.lock!=='x'){if(sw.lock==='y')sw=null;return}
  sw.dx=dx;const side=$('#app-side'),w=side.offsetWidth;side.classList.add('dragging');
  if(sw.open)side.style.transform=`translateX(${Math.min(0,dx)}px)`;else{if(!drawerIs()){document.documentElement.dataset.drawer='open';side.style.transform=`translateX(-${w}px)`}side.style.transform=`translateX(${Math.min(0,dx-w)}px)`}},{passive:true});
 addEventListener('touchend',()=>{if(!sw)return;const {open,dx,lock}=sw,side=$('#app-side');sw=null;side.classList.remove('dragging');side.style.transform='';if(lock!=='x')return;
  if(open){if(dx<-60)drawerClose()}else{delete document.documentElement.dataset.drawer;if(dx>60)drawerOpen()}});
 addEventListener('touchcancel',()=>{if(!sw)return;const side=$('#app-side');side.classList.remove('dragging');side.style.transform='';if(!sw.open&&!drawerInert.length)delete document.documentElement.dataset.drawer;sw=null})}
// The menu button wears a dot when a connection needs a look
new MutationObserver(()=>{$('#drawer-dot').hidden=!$('#badge-health').textContent.trim()}).observe($('#badge-health'),{childList:true,characterData:true,subtree:true});
