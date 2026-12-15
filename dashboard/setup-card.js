// The setup to-do at the top of To-dos, "Get more out of The Machine", once mail and a calendar are in or put away
// (before that, the one first step for them: setupFirst): one small card with a row per step, in this order:
// the calendar (once mail is connected, if it ever comes back with Show hidden), importing what another AI knows (memoryImportOpen), the phone app, the desktop
// app (deskGet), notifications, WhatsApp, the dashboard
// installed from the browser (only on a computer with no desktop app, like a Chromebook), another mail account, more connections, then what
// setup left out once it is relevant (state.setup_hints). At most SETUP_MAX rows; each has one button that does the step
// itself, leaves the card once done (only what is left shows, under "3 steps left"), and closes for good with its × (setup_dismiss, kept on the Machine so every device
// agrees, with Undo in the toast); the card's own × closes all of it. Closed rows come back with "Show 1 hidden" at the
// card's foot, and everything (the card too) with Settings, General, Setup to-do (setup_restore). A row shows only where it applies: no phone app inside it, no
// notifications where this browser can't have them, no installing on a phone or in Firefox, WhatsApp and another
// account only on a hosted Machine (their sign-in runs there). From the first visit, once the first look is done; never
// in a frame, except the site's demo (setup_card.demo: fixed rows, buttons that do nothing).
// After the first day with to-dos (setup_card.since), it folds into one quiet line above Ready, "2 steps left · Continue",
// which opens the card on a tap (and its chevron folds it again), so a daily owner sees their to-dos first. In the first
// two weeks, on a day with few to-dos, one suggestion with its reason (setup_card.nudge) leads the card and is the line.
// Loaded before settings-device.js, whose deviceRender() draws it (setupRender).
const SETUP_MAX=5;
const SETUP_DAY=864e5;
// the folded line opened with a tap, until the next load
let setupOpen=false;
// Past the first day with to-dos: one line (the Machine always says since when; without it, the full card)
const setupQuiet=s=>{const at=Date.parse(s?.since||'');return at>0&&at<=Date.now()-SETUP_DAY};
const SETUP_ICON={
 calendar:'<rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
 phone:'<rect x="7" y="2.5" width="10" height="19" rx="2.2"/><path d="M11 18.5h2"/>',
 push:'<path d="M6.5 16.5V11a5.5 5.5 0 0 1 11 0v5.5l1.5 2h-14z"/><path d="M10.2 20.5a2 2 0 0 0 3.6 0"/>',
 whatsapp:'<path d="M4.5 19.5l1.2-3.6a7.8 7.8 0 1 1 2.6 2.5z"/><path d="M9.5 9.2c.2 2.4 2.6 4.9 5.2 5.3l1-1.2-1.6-.9-.8.7c-1-.4-1.9-1.3-2.3-2.3l.7-.8-.9-1.6z"/>',
 install:'<rect x="3" y="4" width="18" height="12.5" rx="2"/><path d="M8.5 20h7M12 16.5V20"/>',
 account:'<rect x="3" y="5.5" width="18" height="13" rx="2"/><path d="m3.5 7.5 8.5 6 8.5-6"/>',
 connect:'<path d="M9 3v4.5M15 3v4.5M7 7.5h10V11a5 5 0 0 1-10 0z"/><path d="M12 16v5"/>',
 memory:'<path d="M4 13.5V18a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-4.5"/><path d="M12 3.5v11M7.5 10l4.5 4.5 4.5-4.5"/>',
 scope:'<rect x="3.5" y="7.5" width="17" height="12" rx="2"/><path d="M9 7.5v-2a1.5 1.5 0 0 1 1.5-1.5h3A1.5 1.5 0 0 1 15 5.5v2M3.5 12.5h17"/>',
 hint:'<path d="M12 3.5v3M12 17.5v3M3.5 12h3M17.5 12h3M6 6l2 2M16 16l2 2M6 18l2-2M16 8l2-2"/>'};
SETUP_ICON.desktop=SETUP_ICON.install;
// The desktop app for this computer (state.desktop_app.get, desk.app in machine/delivery/desk.py: its download, or
// Linux's help), outside the desktop app and the phone app; none on a phone or a computer without it, like a Chromebook
const deskGet=()=>!(onPhone()||DEV.phoneApp||desktopApp)&&state?.desktop_app?.get;
const setupSvg=k=>raw(`<svg class="setup-ic" viewBox="0 0 24 24" aria-hidden="true">${SETUP_ICON[k]||SETUP_ICON.hint}</svg>`);
// Store marks (simple-icons, CC0)
const STORE_APPLE='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12.152 6.896c-.948 0-2.415-1.078-3.96-1.04-2.04.027-3.91 1.183-4.961 3.014-2.117 3.675-.546 9.103 1.519 12.09 1.013 1.454 2.208 3.09 3.792 3.039 1.52-.065 2.09-.987 3.935-.987 1.831 0 2.35.987 3.96.948 1.637-.026 2.676-1.48 3.676-2.948 1.156-1.688 1.636-3.325 1.662-3.415-.039-.013-3.182-1.221-3.22-4.857-.026-3.04 2.48-4.494 2.597-4.559-1.429-2.09-3.623-2.324-4.39-2.376-2-.156-3.675 1.09-4.61 1.09zM15.53 3.83c.843-1.012 1.4-2.427 1.245-3.83-1.207.052-2.662.805-3.532 1.818-.78.896-1.454 2.338-1.273 3.714 1.338.104 2.715-.688 3.559-1.701"/></svg>';
const STORE_PLAY='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M22.018 13.298l-3.919 2.218-3.515-3.493 3.543-3.521 3.891 2.202a1.49 1.49 0 0 1 0 2.594zM1.337.924a1.486 1.486 0 0 0-.112.568v21.017c0 .217.045.419.124.6l11.155-11.087L1.337.924zm12.207 10.065l3.258-3.238L3.45.195a1.466 1.466 0 0 0-.946-.179l11.04 10.973zm0 2.067l-11 10.933c.298.036.612-.016.906-.183l13.324-7.54-3.23-3.21z"/></svg>';
// the phone row's QR code, open on a computer (on a phone of no known store: its two store links)
let setupQR=false;
// The phone's own store on a phone's browser; null where there is none (a phone that is neither iPhone nor Android)
const setupStore=()=>{const p=state?.phone_app_store||{},u=DEV.ios?p.ios:DEV.android?p.android:'';return /^https:\/\//.test(u||'')?u:null};
// [{id, done, hint?}] in order, the rows that apply here and aren't closed (all: closed ones too, before the cut to SETUP_MAX)
// The suggestion with its reason (s.nudge, setup_nudge.py) leads, in the place of the row it is about (n.replaces: left
// out like a closed one, also from what Show hidden counts).
function setupRows(all){const s=state?.setup_card;if(!s)return [];const n=s.nudge,closed=new Set([...all?[]:s.dismissed||[],n?.replaces]),rows=[];
 const add=(id,applies,done,hint)=>{if(applies&&!closed.has(id))rows.push({id,done:!!done,...(hint?{hint}:{})})};
 add('hint-'+n?.id,n,0,n);
 if(s.demo){for(const r of s.rows||[])add(r?.id,SETUP_ICON[r?.id],r.done);return all?rows:rows.slice(0,SETUP_MAX)}
 const hosted=!!state.manage_url,p=state.phone_app_store;
 add('calendar',s.mail_accounts>0,s.calendar);
 add('memory',1,s.memory);
 add('phone',!!p&&!DEV.phoneApp&&(DEV.mobile?!!setupStore():!!(p.ios||p.android)),s.phones>0);
 const desk=deskGet();add('desktop',desk,s.desktop);
 add('push',!DEV.phoneApp&&(pushOn()||pushOK&&devicePush.checked&&devicePush.perm!=='denied'&&devStore.get('push-off')!=='1'),pushOn());
 add('whatsapp',hosted,s.whatsapp);
 add('install',!desk&&!onPhone()&&!DEV.phoneApp&&nudgeable&&(appInstalled()||!!installEvt),appInstalled());
 add('account',hosted,s.mail_accounts>=2);
 add('connect',1,s.more);
 for(const h of state.setup_hints||[])add('hint-'+h?.id,h?.id&&/^[a-z0-9-]{1,40}$/.test(h.id),0,h);
 if(all)return rows;
 // Open steps first: a done row only fills a slot no open step needs, so the tool hints after the base rows show
 const open=rows.filter(r=>!r.done).slice(0,SETUP_MAX),keep=new Set([...open,...rows.filter(r=>r.done).slice(0,SETUP_MAX-open.length)]);
 return rows.filter(r=>keep.has(r))}
// The closed rows that would still apply here and aren't done: what Show hidden brings back
function setupHidden(){const closed=new Set(state?.setup_card?.dismissed||[]);return setupRows(true).filter(r=>closed.has(r.id)&&!r.done).length}
const setupLabel=r=>r.hint?r.hint.title:
 {calendar:t('Connect your calendar'),phone:'Get the phone app',desktop:'Get the desktop app',push:'Turn on notifications',whatsapp:'Connect WhatsApp',install:'Install on this computer',account:'Add another email account',connect:'Add more connections',memory:t('Import what another AI knows')}[r.id];
const setupButton=r=>r.hint?r.hint.button||'Open':{calendar:t('Connect'),phone:'Get it',desktop:'Get it',push:'Turn on',whatsapp:'Connect',install:'Install',account:'Add',connect:'Browse',memory:t('Import')}[r.id];
// On a computer: a QR code that opens the right store on the phone (one, or one per store before the redirect is live).
// On a phone whose store isn't known (onPhone, not DEV.mobile): the two store links, no code to scan.
function setupQRHTML(){const p=state?.phone_app_store||{},rows=v=>Array.isArray(v)?v.filter(r=>/^[01]+$/.test(r)):[];
 const badge=(u,mark,name)=>/^https:\/\//.test(u||'')?html`<a class="store-badge" href="${safeHref(u)}" target="_blank" rel="noopener">${raw(mark)}<span>${name}</span></a>`:'';
 const ios=badge(p.ios,STORE_APPLE,'App Store'),android=badge(p.android,STORE_PLAY,'Google Play');
 const each=[[p.qr_ios,ios],[p.qr_android,android]].filter(([q,b])=>rows(q).length&&b);
 const codes=onPhone()?'':rows(p.qr).length?html`<div class="setup-codes">${qrSvg(rows(p.qr))}<div class="setup-badges">${ios}${android}</div></div>`:
  each.length?html`<div class="setup-codes">${each.map(([q,b])=>html`<div class="setup-code">${qrSvg(rows(q))}${b}</div>`)}</div>`:'';
 // no code at all (a Machine from before): the two store links alone
 return html`<div class="setup-qr">${codes||html`<div class="setup-codes">${ios}${android}</div>`}${codes?html`<small>Scan with your phone’s camera.</small>`:''}</div>`}
// What the Machine is missing to make its to-dos leads the card, before anything else (setupFirst): no mail and no
// calendar, "Connect your mail and calendar to get your first to-dos."; no mail, "Connect your mail to get your first
// to-dos."; both with Gmail, Outlook and Other email, each straight to its own sign-in in Connections (connectOpen: Sign
// in with Google or Microsoft, or pairing first on a self-hosted Machine that isn't paired). Mail but no calendar
// (setup_card.calendar), "Connect your calendar", with Connect to the calendar of the mail they have. It shows also when
// only chats bring messages in (SETUP_CHATS), and on Machines from before, until it is done or put away for good with
// its × (setup_dismiss 'mail' and 'calendar', kept on the Machine like a row's, so every device agrees; Connections keeps
// the way to connect). Not in the site's demo or a frame, and not while a hosted Machine's Needs you line already says
// what to do (setupStep: its setup page). With no mail and no chat the empty state under it (the robot, its line and
// Check now) hides: there is nothing to check, and the card says what to do.
const SETUP_MAIL=['gmail','outlook','imap'],SETUP_CHATS=['slack','whatsapp','telegram','signal','teams'];
// 'both', 'mail', 'calendar' or '' (nothing missing, put away, or not here)
const setupFirst=()=>{const s=state?.setup_card;if(!s||s.demo||DEV.framed||!state.suggestions)return '';
 const closed=new Set(s.dismissed||[]),mail=(state.connectors||[]).some(c=>SETUP_MAIL.includes(c.service));
 if(!mail)return closed.has('mail')||setupStep()?.action==='Connect mail'?'':s.calendar||closed.has('calendar')?'mail':'both';
 return s.calendar||closed.has('calendar')||setupStep()?'':'calendar'};
const SETUP_FIRST_STEPS={both:'mail,calendar',mail:'mail',calendar:'calendar'};
// Its ×: put away for good, mail and calendar together when it asks for both, with Undo for all of it (setupRestore)
async function setupFirstDismiss(step){const s=state.setup_card,steps=step.split(',');s.dismissed=[...new Set([...(s.dismissed||[]),...steps])];setupRender();setupUndoToast(step);
 try{for(const one of steps){const r=await setupPost('setup_dismiss',one);if(r?.setup_card)state.setup_card=r.setup_card}}catch(e){errCaught(e);toast(e.message,true)}setupRender()}
const SETUP_X='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7l10 10M17 7L7 17"/></svg>';
const setupFirstHTML=k=>{const x=html`<button type="button" class="setup-x setup-main" data-setup-dismiss="${SETUP_FIRST_STEPS[k]}" aria-label="${t('Dismiss')}" title="${t('Dismiss')}">${raw(SETUP_X)}</button>`;
 // the calendar: one line, like the setup to-do's rows (its Connect is the calendar row's, setupClick)
 if(k==='calendar')return html`<ul class="setup-rows"><li class="setup-row" data-step="calendar">${setupSvg('calendar')}<span class="setup-label">${t('Connect your calendar')}</span><button type="button" class="setup-go" data-setup-go="calendar">${t('Connect')}</button>${x}</li></ul>`;
 return html`<div class="setup-head"><strong>${k==='both'?t('Connect your mail and calendar to get your first to-dos.'):t('Connect your mail to get your first to-dos.')}</strong>${x}</div><div class="setup-mail actions"><button type="button" class="primary" data-connect-open="gmail">${t('Gmail')}</button><button type="button" data-connect-open="outlook">${t('Outlook')}</button><button type="button" data-connect-open="imap">${t('Other email')}</button></div>`};
const SETUP_CHEVRON='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m7 14 5-5 5 5"/></svg>';
// On a phone with a known store (setupStore), Get it is a plain link to that store: straight there, no code, no popup.
// The desktop app's Get it, the same: this system's download, or Linux's help (deskGet).
function setupHTML(rows,quiet){const desk=!DEV.mobile,demo=state.setup_card?.demo,hidden=setupHidden(),go={phone:DEV.mobile&&!demo?setupStore():null,desktop:!demo&&deskGet()};
 const row=r=>html`<li class="setup-row" data-step="${r.id}">${setupSvg(r.hint?(r.hint.scope?'scope':r.hint.icon):r.id)}<span class="setup-label">${setupLabel(r)}</span>${html`${go[r.id]?html`<a class="setup-go btn-link" href="${safeHref(go[r.id])}" target="_blank" rel="noopener" data-setup-go="${r.id}">${setupButton(r)}</a>`:html`<button type="button" class="setup-go" data-setup-go="${r.id}"${r.id==='phone'&&desk?html` aria-expanded="${setupQR}"`:''}>${setupButton(r)}</button>`}<button type="button" class="setup-x" data-setup-dismiss="${r.id}" aria-label="Dismiss" title="Dismiss"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7l10 10M17 7L7 17"/></svg></button>`}${
   r.id==='phone'&&desk&&setupQR?setupQRHTML():''}</li>`;
 // folded: the suggestion as its row (its button and ×; once it is closed, the line that opens
 // the rest comes back), else how many steps are left
 if(quiet&&!setupOpen)return rows[0].hint?.nudge?html`<ul class="setup-rows">${row(rows[0])}</ul>`:html`<button type="button" class="setup-line" data-setup-open aria-expanded="false">${setupSvg('hint')}<span>${t(['{} step left','{} steps left'],rows.length)}</span><span class="setup-sep" aria-hidden="true">·</span><span class="setup-continue">${t('Continue')}</span></button>`;
 return html`<div class="setup-head"><strong>Get more out of The Machine</strong><span class="setup-count">${t(['{} step left','{} steps left'],rows.length)}</span>${quiet?html`<button type="button" class="setup-x setup-fold" data-setup-fold aria-expanded="true" aria-label="Show less" title="Show less">${raw(SETUP_CHEVRON)}</button>`:''}<button type="button" class="setup-x setup-main" data-setup-close aria-label="Close" title="Close"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7l10 10M17 7L7 17"/></svg></button></div><ul class="setup-rows">${rows.map(row)}</ul>${hidden?html`<button type="button" class="setup-more" data-setup-restore="all">${t(['Show {} hidden','Show {} hidden'],hidden)}</button>`:''}`}
// The card is in the page from the start (shell-main.html), at the top of To-dos, so its place can be kept while loading
let setupWired=false;
function setupBox(){const el=$('#setup-card');if(!setupWired){setupWired=true;el.addEventListener('click',setupClick)}return el}
// What the loading outline keeps for the card next time (shell-main.html): quiet line or card, its height, the kind of
// screen. Read from the Machine's own answers (not the device's copy), and only when it changed: one layout read then.
let setupShaped=null;
function setupShape(el){if(!state?.suggestions||shownCached||setupOpen||pushOK&&!devicePush.checked||document.body.classList.contains('chat-open')||$('#inbox').hidden)return;
 const key=el.hidden?'':el.dataset.html+el.className+skeletonBand();if(key===setupShaped)return;setupShaped=key;
 try{localStorage.setItem('skeleton-setup',el.hidden?'':(el.classList.contains('quiet')?'q':'c')+':'+el.offsetHeight+':'+skeletonBand())}catch{}}
function setupRender(){const s=state?.setup_card,el=setupBox(),first=setupFirst();
 // the outline's place until the first answer, and this browser's notifications are known (a row of their own)
 if(el.classList.contains('sk-setup')){if(!state?.suggestions||pushOK&&!devicePush.checked&&performance.now()<8000)return;el.classList.remove('sk-setup');el.style.removeProperty('height')}
 el.setAttribute('aria-label',first==='calendar'?t('Connect your calendar'):first?t('Connect mail'):'Get more out of The Machine');
 // with nothing bringing messages in (no mail, no chat), its empty state hides (setup-card.css)
 const bare=!!first&&first!=='calendar'&&!(state.connectors||[]).some(c=>SETUP_CHATS.includes(c.service));
 el.classList.toggle('mail-first',!!first&&first!=='calendar');el.classList.toggle('setup-one',first==='calendar');for(const x of ['#inbox','#page-head'])$(x)?.classList.toggle('mail-first',bare);
 if(first){const h=String(setupFirstHTML(first));if(el.dataset.html!==h){setHTML(el,raw(h));el.dataset.html=h}el.hidden=false;el.classList.remove('quiet');setupSet(false);setupShape(el);return}
 const off=!s||settingUp()||(DEV.framed&&!s.demo);
 // Only what is left: a done step leaves the card (its label says what to do, so a ticked "Connect WhatsApp" read as not done)
 const closed=new Set(off?[]:s.dismissed||[]),rows=off||s.closed?[]:setupRows(true).filter(r=>!r.done&&!closed.has(r.id)).slice(0,SETUP_MAX),quiet=!off&&setupQuiet(s);
 const show=rows.length>0,h=show?String(setupHTML(rows,quiet)):'';
 if(el.dataset.html!==h){setHTML(el,show?raw(h):html``);el.dataset.html=h}el.hidden=!show;el.classList.toggle('quiet',quiet&&!setupOpen);
 setupSet(!off&&(s.closed||!show)&&(s.closed||setupHidden()>0));setupShape(el)}
// Settings, General, Setup to-do (setupSettings, settings-general.js): whether it shows, kept for when Settings loads
let setupOn=false;
const setupSet=on=>{setupOn=on;self.setupSettings?.(on)};
const setupPost=(action,step)=>connectPost(action,{step});
// After a ×: Undo in the toast for a while (the same as other dismissals), and where to find it again once the card is closed
function setupUndoToast(step){if(step==='card')toastSettings('Hidden. {} can show it again.','settings-setup');else toast('Hidden.');
 $('#toast').append(htmlNodes(html` <button type="button" data-setup-undo="${step}">Undo</button>`));toastFor(10000)}
async function setupDismiss(step){const s=state.setup_card;if(step==='card')s.closed=true;else s.dismissed=[...new Set([...(s.dismissed||[]),step])];setupRender();setupUndoToast(step);
 if(s.demo)return;
 try{const r=await setupPost('setup_dismiss',step);if(r?.setup_card)state.setup_card=r.setup_card}catch(e){errCaught(e);toast(e.message,true)}setupRender()}
// Undo (one row, or the card), Show hidden and Settings' Show again (all): back on the card, on every device
async function setupRestore(step){const s=state?.setup_card;if(!s)return;const steps=step.split(',');
 if(step==='all'){s.closed=false;s.dismissed=[]}else if(step==='card')s.closed=false;else s.dismissed=(s.dismissed||[]).filter(x=>!steps.includes(x));setupRender();
 if(s.demo)return;
 try{for(const one of steps){const r=await setupPost('setup_restore',one);if(r?.setup_card)state.setup_card=r.setup_card}}catch(e){errCaught(e);toast(e.message,true)}setupRender()}
$('#toast').addEventListener('click',e=>{const b=e.target.closest('[data-setup-undo]');if(!b)return;e.stopPropagation();$('#toast').classList.remove('show');setupRestore(b.dataset.setupUndo)},true);
async function setupClick(e){const b=e.target.closest('button');if(!b)return;const s=state?.setup_card;if(!s)return;
 if(b.matches('[data-setup-open],[data-setup-fold]')){setupOpen=b.matches('[data-setup-open]');setupRender();$('#setup-card [data-setup-open],#setup-card [data-setup-fold]')?.focus();return}
 if(b.matches('[data-setup-close]'))return setupDismiss('card');
 if(b.matches('[data-setup-restore]')){if(b.closest('#settings-setup'))toast('Back at the top of To-dos.');return setupRestore(b.dataset.setupRestore)}
 if(b.matches('[data-setup-dismiss]'))return b.matches('.setup-main')?setupFirstDismiss(b.dataset.setupDismiss):setupDismiss(b.dataset.setupDismiss);
 const step=b.dataset.setupGo;if(!step)return;
 // the QR code opens right in the row
 if(step==='phone'&&!DEV.mobile){setupQR=!setupQR;setupRender();return}
 // the site's demo: nothing happens
 if(s.demo)return;
 const row=setupRows().find(r=>r.id===step),hint=row?.hint;
 // Work or Personal, when its mail says the other (scope_check.py): Change sets it, and the row closes for good
 if(hint?.scope){b.disabled=true;try{const r=await connectPost('connect_scope',{account:String(hint.scope.account),boundary:String(hint.scope.boundary)});
  s.dismissed=[...new Set([...(s.dismissed||[]),step])];setupRender();await setupPost('setup_dismiss',step).catch(errCaught);
  if(r.restarting)restartSoon();toast(r.restarting?'Saved. Restarting…':r.live?'Saved.':'Saved. Restart the service to use it.');setTimeout(refresh,r.restarting?8000:500)}
  catch(err){errCaught(err);toast(err.message,true);b.disabled=false}return}
 if(hint){const u=String(hint.href||'');if(/^https:\/\//.test(u))window.open(u,'_blank','noopener');else if(/^#connect(?:=[a-z_]+|ions=add)$/.test(u))location.hash=u;return}
 if(step==='phone'){const u=setupStore();if(u)window.open(u,'_blank','noopener');return}
 if(step==='whatsapp'){location.hash='#connect=whatsapp';return}
 // the picker, with Google and Microsoft
 if(step==='account'||step==='connect'){location.hash='#connections=add';return}
 if(step==='memory'){memoryImportOpen();return}
 // the calendar of the mail they have
 if(step==='calendar'){connectOpen(s.add==='microsoft'?'outlook_calendar':'calendar');return}
 b.disabled=true;
 try{if(step==='push')await pushEnable();else if(step==='install')await appInstall()}
 finally{b.disabled=false;setupRender()}}
// Import from another AI (learning-import.js, a lazy part): from the setup row, the first look's quiet button and
// Learning, each a [data-memory-import] button. Not in a frame or the site's demo.
function memoryImportOpen(){if(DEV.framed||state?.setup_card?.demo)return;lazyRun('memimport',()=>memoryImportShow())}
document.addEventListener('click',e=>{const b=e.target.closest?.('[data-memory-import]');if(!b)return;e.preventDefault();memoryImportOpen()});
