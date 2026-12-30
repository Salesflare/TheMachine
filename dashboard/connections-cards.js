// Disconnected lately (connections_left.rows): rows like the connected ones, each under its own kind only. One whose data is still
// here has Delete data
function renderDisconnected(){const list=(state.disconnected||[]).filter(r=>r.group===connShown);setHTML($('#disconnected'),list.length?html`<div class="section-head"><h2>Disconnected lately</h2></div><div class="conn-list disconnected-list">${list.map(r=>{const wait=r.state==='pending'&&t('Pending: {} hasn’t confirmed. Retrying',r.provider_name)||r.state==='deleting'&&(r.total?t('Deleting its data: {}%',Math.min(99,Math.floor(100*r.done/r.total))):t('Deleting its data'));
 return html`<article><div class="conn-row">${connLogo({service:r.mark})}<span class="conn-row-text"><span class="conn-name">${r.card_title}</span><small>${r.card_subtitle?html`<span class="conn-sub">${r.card_subtitle}</span> · `:''}${wait?html`<span class="connection-status"><span class="state-dot t-orange" aria-hidden="true"></span>${wait}</span>`:r.at?htmlT('Removed {}',time(r.at,true)):t('Disconnected')}</small></span>${r.account&&!wait?html`<button type="button" class="ghost" data-delete-data="${r.account}" data-name="${r.card_title}" data-mark="${r.mark}">Delete data</button>`:''}</div></article>`})}</div>`:html``)}
// The last syncs as bars; none when every one brought nothing and none failed (a row of empty bars says nothing), and
// none for a lone sync (one bar is no trend; the lines around it say how it went) and none before a first good one (the
// alert above already says it failed)
function spark(c){const a=[...(c.sync_activity||[])].reverse();if(a.length<2||!c.last_success||!a.some(x=>x.signals||x.status!=='success'))return '';const max=Math.max(1,...a.map(x=>x.signals||0));return html`<div class="spark" role="img" aria-label="${t('Last {} syncs: {} failed',a.length,a.filter(x=>x.status!=='success').length)}">${a.map(x=>x.status!=='success'?html`<i class="fail" style="height:100%" title="${date(x.at)} · ${syncError(x.error)}"></i>`:html`<i class="${x.signals?'':'zero'}" style="height:${x.signals?Math.max(18,Math.round(x.signals/max*100)):10}%" title="${date(x.at)} · ${t(['{} signal','{} signals'],x.signals??0)}"></i>`)}</div>`}
// Connections: its categories, the groups of + Add (onboarding.GROUPS, as CONNECT_GROUPS lists them), each with its
// connected accounts first (a row each, which opens its full card) and then the sources to add another from; below a
// line, Checks and Sign-ins. On a computer the list sits beside the category it opened; on a phone the list is a page of
// its own and a category opens over it, with a way back. A card's category is its source's group (the status gives it:
// views.source_group), so a new source can't land in the wrong one. A category with a source that needs the owner's help
// (orange) shows how many and opens first unless one was picked; like every tab row, a number means something needs you
// (a saved sign-in never does). #connections=add opens the list on a phone and Email on a computer; a setup under way
// (a sign-in, a form, a run) shows in its source's category.
const CONN_PHONE=matchMedia('(max-width:719px)'),connCat=id=>CONNECT_GROUPS.some(([k])=>k===id),healthGroup=c=>connCat(c.group)?c.group:'other';
// none: no redraw
let connShown='mail',connTiles=new Map(),connCatsSig='',connDrawing=false,connExtra=[],connExtraSig='[]';
const connOpened=new Set(),connClosed=new Set();
const connSrcCat=name=>{const x=connectList?.sources?.find(v=>v.name===name);return name==='codex'?'code':name==='gbrain'?'other':x?(connCat(x.group)?x.group:'other'):''};
// The category of the setup on screen, if one is (else none): its source's, else the one it started from
function connFlowCat(){const v=$('#connect-add').dataset.view;if(!v||v==='grid')return '';
 return connSrcCat(connectForm||connectSignin?.source||connectRun?.source||connectRun?.name||(connectGbrain?'gbrain':''))||[connectRun?.group,connShown].find(connCat)||'mail'}
function renderHealthTabs(){if(connDrawing)return;connDrawing=true;try{connDraw()}finally{connDrawing=false}if(state.tool_sign_ins||$('#tool-signins'))lazyRun('toolsignin',()=>toolSigninDraw())}
function connDraw(){const cs=state.connectors||[],of=g=>cs.filter(c=>healthGroup(c)===g),bad=g=>of(g).filter(c=>connectorTone(c)==='orange').length,phone=CONN_PHONE.matches;
 // a kind asked for (a link) stays, also while its sources are still on the way
 const cats=CONNECT_GROUPS.filter(([g])=>of(g).length||connTiles.get(g)?.length||healthPicked&&g===healthPane);if(!cats.length)cats.push(CONNECT_GROUPS[0]);
 const extra=[...savedLoginCount||state.tool_sign_ins||healthPicked&&healthPane==='signins'?[['signins','Sign-ins']]:[],['reviews','Checks']],ids=[...cats,...extra].map(p=>p[0]);
 const flow=connFlowCat(),first=cats.find(([g])=>bad(g))?.[0];let current,open;
 if(flow){current=flow;open=true}
 else if(healthPane==='add'){current=phone&&connCat(connShown)?connShown:cats.some(([g])=>g==='mail')?'mail':cats[0][0];open=!phone}
 else if(healthPicked&&ids.includes(healthPane)){current=healthPane;open=true}
 else{current=first||(ids.includes(healthPane)?healthPane:cats.find(([g])=>of(g).length)?.[0]||ids[0]);open=!phone}
 if(healthPane!=='add')healthPane=current;connShown=current;renderDisconnected();const index=phone&&!open,isCat=connCat(current);
 const item=([id,label],cat)=>{const mine=cat?[...of(id),...connExtra.filter(e=>e.g===id).map(e=>e.c)]:[],n=cat?bad(id):0,on=id===current&&!index;
  const sub=!cat?'':n?t('Needs your help'):mine.length===1?connTitle(mine[0]):mine.length?t('{} connected',mine.length):t('Not connected');
  // one mark per source (two Gmail accounts: one Gmail), else the kind's own plain icon: never a blank spot
  const marks=[...new Map(mine.map(c=>[connMark(c),c])).values()].slice(0,3).map(connLogo);
  return html`<button type="button" role="tab" class="conn-cat" data-health-pane="${id}" aria-selected="${on}"><span class="conn-logos">${marks[0]||html`<span class="icon" aria-hidden="true"><i class="via-ico ${CAT_ICO[id]||'via-source'}"></i></span>`}</span><span class="conn-cat-text"><span class="ell">${t(label)}</span>${sub?html`<small>${sub}</small>`:''}</span><span class="conn-logos">${marks.slice(1)}</span>${n?html` <span class="badge warn">${n}</span>`:''}<span class="cs-go" aria-hidden="true">›</span></button>`};
 const h=$('#health');h.classList.add('conn-split');h.classList.toggle('conn-index',index);pageMarks();
 setHTML($('#health-tabs'),html`<div class="conn-cats" role="tablist" aria-label="${t('Connections')}" aria-orientation="vertical"><div class="conn-cats-part">${cats.map(c=>item(c,true))}</div><hr class="conn-cats-line"><div class="conn-cats-part">${extra.map(c=>item(c,false))}</div></div>`);
 for(const el of h.querySelectorAll('[data-health-for]')){const f=el.dataset.healthFor.split(' ');el.hidden=!(f.includes(current)||f.includes('cat')&&isCat)}
 // the row under the list: a kind's own quick ways in only, by the group of the source each opens (Connect Google opens
 // Gmail: Email), and none of it while a setup shows, where Back and its form are the way out
 $('#connect-more').hidden||=!!flow;for(const a of h.querySelectorAll('[data-of]'))a.hidden=SERVICE_ROWS[a.dataset.of]?.group!==current;
 const have=of(current).length;$('#connectors').hidden=!!flow||!isCat;for(const a of document.querySelectorAll('#connectors>article'))a.hidden=a.dataset.group!==current;
 h.querySelector('.conn-counts').hidden=!!flow||!isCat||!have||of(current).every(c=>c.signals===false);
 // the pane's head: a way back (a phone) and the open kind's name, drawn here so the first load doesn't carry it
 if(!$('#conn-title'))h.querySelector('.conn-pane').prepend(make('button',{type:'button',class:'conn-back','data-conn-back':'',hidden:''},make('span',{'aria-hidden':'true'},'‹'),' ',make('span',{},t('Connections'))),make('h2',{class:'conn-title',id:'conn-title'}));
 const title=$('#conn-title');title.textContent=t([...cats,...extra].find(p=>p[0]===current)?.[1]||'');
 h.querySelector('[data-conn-back]').hidden=!(phone&&open);$('#conn-suggested').hidden=!!flow||phone&&open||!phone&&!isCat;
 // the list of sources: only once Connections shows. Not with a setup about to show: drawn from in here, its own move from
 // the list to its step would be dropped, and on a phone the step stayed behind the list
 if(isCat||index){if(connectList&&!flow&&!connectNow()&&!connectGbrain)renderConnectAdd();if(!h.hidden)connectAdd()}
 if(!connectResumed&&!healthPicked&&!h.hidden){connectResumed=true;connectResume().then(found=>{if(found&&!healthPicked){healthPane='add';healthPicked=true;renderHealthTabs();renderConnectRun()}})}}
CONN_PHONE.addEventListener('change',()=>{if(!$('#health').hidden)renderHealthTabs()});
// The list's own Connections link (the nav, tapped) on a phone: back to the list, not the category last open
$('nav').addEventListener('click',e=>{if(e.isTrusted&&e.target.closest('[data-tab="health"]')&&CONN_PHONE.matches&&!connFlowCat()){healthPicked=false;if(healthPane!=='add')healthPane=connShown}});
// A row opens its card, or closes it; one that needs the owner's help opens by itself until closed
$('#connectors').addEventListener('click',e=>{if(e.target.closest('.conn-extra')){const c=e.target.closest('[data-connect-card]');if(c)cardShow(c.dataset.connectCard,true);else if(e.target.dataset.docsRead)docsRead(e.target);else{gbrainClick(e);connectClick(e)}return}
 const b=e.target.closest('[data-conn-open]');if(!b)return;const id=b.dataset.connOpen,body=b.nextElementSibling,open=body.hidden;
 body.hidden=!open;b.setAttribute('aria-expanded',String(open));if(open){connOpened.add(id);connClosed.delete(id)}else{connOpened.delete(id);connClosed.add(id)}});
// Leaving a setup (‹ Connections, or another kind in the side list): it stops being shown, as its own Back does
function connLeave(){const stop=$('#connect-add [data-connect-stop]');if(stop)stop.click();
 else if(connFlowCat()){connectRun=null;connectSignin=null;connectForm=null;connectGbrain=null;clearTimeout(signinTimer);$('#connect-add').dataset.sig='';$('#connect-add').dataset.view='grid'}}
$('#health').addEventListener('click',e=>{if(!e.target.closest('[data-conn-back]'))return;connLeave();
 healthPicked=false;healthPane=connShown;renderHealthTabs();scrollTo(0,0)});
// Set aside under Checks (review_last_look.py): what each message the checks put off twice is waiting for; each opens the message
function renderSetAside(rh){const sa=rh.set_aside_list||[],day=s=>localeDate(new Date(s),DL,{day:'numeric',month:'short'});
 if(!$('#set-aside')){const list=make('div',{id:'set-aside-list',class:'list sa-list'});$('#review-summary').after(make('details',{id:'set-aside',class:'sa-box'},make('summary',{},t('Set aside')),list));
  list.addEventListener('click',e=>{const b=e.target.closest('[data-sa-open]');if(b)openEvent(b.dataset.saOpen,b.textContent)})}
 $('#set-aside').hidden=!sa.length;
 const why=x=>x.state==='closed'?t('Closed after one more look'):x.state==='left'?t('Left as is: no sign it needs you'):new Date(x.look_at)>new Date()?t('One more look on {}',day(x.look_at)):t('One more look with the next check');
 $('#set-aside-list').replaceChildren(...sa.map(x=>make('div',{class:'sa-row'},make('button',{type:'button',class:'sa-open','data-sa-open':x.id,translate:'no'},x.title||t('(no subject)')),make('small',{},why(x)))))}
const BROKER_LINK={gmail:'#google',calendar:'#google',outlook:'#microsoft',outlook_calendar:'#microsoft',zoom:'#source-zoom',stripe:'#source-stripe',slack:'#source-slack',salesforce:'#source-salesforce'};
// Only the latest load draws: opening + Add starts one and connectOpen another, and the earlier answering last would
// draw the grid again over the source connectOpen just picked
let connectAddSeq=0,connectAddLast=Promise.resolve();
// A setup under way (connect_running) resumes at its step, on any device
let connectResumed=false,connectPicking=0,connectCut=0,connectStopping=false,connectResuming=null;
// One ask at a time; an answer that comes after Cancel or Back (connectCut), or while a Cancel is on its way, never brings that setup back
const connectBusy=()=>connectPicking||connectStopping||connectRun||connectSignin||connectForm||connectGbrain;
const connectResume=async()=>connectBusy()?false:connectResuming||=connectResumeNow().finally(()=>{connectResuming=null});
async function connectResumeNow(){const cut=connectCut;try{const r=await connectPost('connect_running');if(!r?.session||connectBusy()||cut!==connectCut)return false;
 connectRun=r;$('#connect-add').dataset.sig='';connectPoll();return true}catch{return false}}
async function connectPick(){connectPicking++;connectCut++;if(connectRun?.signin)$('#signin-dialog')?.close();
 connectRun=connectSignin=connectForm=connectGbrain=null;clearTimeout(connectTimer);clearTimeout(signinTimer);
 try{showTab('health','add');await connectAddNow(true);await connectAddSettled()}finally{connectPicking--}}
// During a setup only while the list was never read (a reload): the menu beside it still needs every kind
async function connectAddNow(force){if(connectRun&&connTiles.size)return;if(!force&&connectList&&Date.now()-connectListAt<60000)return;connectListAt=Date.now();
 // before the wait: a later call (a forced one from a sign-in's way back) wins over this one
 const n=++connectAddSeq;
 // a restart's few seconds: not an empty box
 const box=$('#connect-add');if(!box.childElementCount)setHTML(box,html`<p class="muted">Loading…</p>`);
 if(await connectResume()){renderConnectRun();if(connTiles.size)return}
 if(n!==connectAddSeq)return;
 const load=connectPost('connect_sources');connectAddLast=load.catch(()=>{});
 try{const list=await load;if(n!==connectAddSeq)return;connectList=list}catch(e){if(n!==connectAddSeq)return;errCaught(e);if(!connectRun)setHTML(box,html`<p class="error">${e.message}</p>`);return}renderConnectAdd()}
// once the latest load has drawn (connectOpen)
async function connectAddSettled(){for(let n=-1;n!==connectAddSeq;){n=connectAddSeq;await connectAddLast}}
// Read my Google Docs: the account's own sign-in here already covers it, so one press connects it (gog_docs.connect)
async function docsRead(b){b.disabled=true;try{const r=await connectPost('connect_docs_read',{account:b.dataset.docsRead});
 if(r.restarting)restartSoon();toast(t('Connected'));await refresh(true);await connectAdd(true);cardShow(r.account,true)}
 catch(err){errCaught(err);toast(err.message,true);b.disabled=false}}
// + Add shows one view at a time in its box: the grid of sources, or one source's sign-in, form, run or GBrain panel.
// Another view than before starts at its top, under the top bar, with focus on it (its first field, else its heading):
// from far down the grid the page would otherwise stay down there, the short view above it out of sight.
// Back to the grid returns to where it was, on the tile it left from (connectGrid, noted on the tap). A setup that
// replaces another of the same view (a second Reconnect) still moves to its own source's category.
let connectGrid=null;
// The connected AI's ask link being followed, {id, source, drawn} (connections-ask.js): that source's start carries its id,
// until it started. drawn: what each new view here does to the line above it.
let askLink=null;const connectNow=()=>connectForm||connectSignin?.source||connectRun?.source||connectRun?.name||'';
const askArg=n=>askLink?.id&&askLink.source===n?{ask:askLink.id}:{},askGone=()=>lazyRun('asklink',()=>askOver());
function connectDraw(box,kind,h,focus){askLink?.drawn($('#conn-asked'));const was=box.dataset.view;setHTML(box,h);box.dataset.view=kind;if(was===kind){if(kind!=='grid'&&connFlowCat()!==connShown)renderHealthTabs();return}if((was||'grid')==='grid'!==(kind==='grid'))renderHealthTabs();
 if(kind==='grid'){const g=connectGrid;connectGrid=null;if(!g||!was)return;const tile=[...box.querySelectorAll('.connect-source')].find(n=>placeSig(n)===g.sig);
  scrollTo(scrollX,g.y);tile?.focus({preventScroll:true});placeNote();return}
 viewTop(box,focus&&box.querySelector(focus))}
// A tile under Suggested for you opens its setup in its own category
for(const el of [$('#connect-add'),$('#conn-suggested')])el.addEventListener('click',e=>{const tile=e.target.closest('.connect-sources>button.connect-source');if(!tile)return;connectGrid={y:scrollY,sig:placeSig(tile)};
 const cat=connSrcCat(tile.dataset.connect||tile.dataset.connectSignin||(tile.matches('[data-codex-signin]')?'codex':tile.matches('[data-gbrain]')?'gbrain':''));if(cat)connShown=cat},true);
// The list: Suggested for you first, at most 3 (connect_suggested: only tiles with a signal, never a connected one), each
// with its why; then every source under its group (onboarding.GROUPS), A to Z within it, a suggested one there too, tagged
// Suggested, with what it brings in. Both rows open the same connect. A group with nothing to show is left out.
const CONNECT_GROUPS=[['mail','Email'],['calendar','Calendar'],['chat','Chat'],['meetings','Meetings'],['docs','Docs and files'],['customers','Customers'],['work','Projects and tasks'],['code','Code'],['analytics','Analytics'],['other','Other']];
const connectWhy=(s,x)=>s.why==='unfinished'?t('Setup didn’t finish'):s.why==='mail'?t(['{} email from {} in 30 days','{} emails from {} in 30 days'],s.count,x.label)
 :s.why==='meetings'?t(['{} {} meeting on your calendar','{} {} meetings on your calendar'],s.count,x.label):s.why==='links'?t(['{} message links to {}','{} messages link to {}'],s.count,x.label)
 :s.why==='team'?t(['Used by {} person on your team','Used by {} people on your team'],s.count):'';
// A row: the source's logo (dashboard/logos/, else a line icon below), its name (and a Suggested tag), why it is
// suggested or what it brings in, never cut off, and › (↗: opens elsewhere). Connected: a check on the icon, still tappable for a second
// account. `note`: a status line of its own (Codex, GBrain).
Object.entries({outlook:ICONS.gmail,outlook_calendar:ICONS.calendar,teams:'<path d="M4 5h11v8H8l-4 3z"/><path d="M15 9h5v8l-3-2h-5v-2"/>',
 zoom:'<rect x="3" y="6" width="12" height="12" rx="2"/><path d="m15 10 6-3v10l-6-3"/>',docs:'<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
 intercom:'<path d="M4 5h16v11H9l-5 4z"/><path d="M8.5 9v3M12 8v5M15.5 9v3"/>',rss:'<path d="M5 19h.01M5 12a7 7 0 0 1 7 7M5 5a14 14 0 0 1 14 14"/>',web_page:'<rect x="3" y="4.5" width="18" height="15" rx="2.5"/><path d="M3 8.5h18M7 14.2s1.9-2.7 5-2.7 5 2.7 5 2.7-1.9 2.7-5 2.7-5-2.7-5-2.7z"/>',
 shortcut:'<path d="M6 21V4h12l-3 4 3 4H6"/>',salesforce:'<path d="M7 18a4 4 0 0 1-.6-7.95A5 5 0 0 1 16 8.5a4.5 4.5 0 0 1 1.5 8.75L17 18z"/>',trello:'<rect x="3" y="3" width="18" height="18" rx="2"/><rect x="6.5" y="6.5" width="4" height="10" rx="1"/><rect x="13.5" y="6.5" width="4" height="6" rx="1"/>',
 codex:'<path d="m8 8-4 4 4 4M16 8l4 4-4 4M13.5 6l-3 12"/>',gbrain:'<circle cx="12" cy="12" r="8"/><path d="M12 4v16M8.5 8.5c2 1 2 2.5 0 3.5s-2 2.5 0 3.5M15.5 8.5c-2 1-2 2.5 0 3.5s2 2.5 0 3.5"/>'})
 .forEach(([k,v])=>{if(!ICONS[k])ICONS[k]=v});
const CONNECT_ICON={google_meet:'zoom',google_docs:'docs',crm:'salesflare'};
// The service's own logo (dashboard/logos, its NOTICE.md), loaded when shown; Machine health is our robot; the phone's
// calls its one-color phone mark (logos/mono). Else a line icon.
const LOGOS=/^(android|calendar|codex|crm|docs|exchange|fireflies|github|gmail|google_docs|google_meet|google_tasks|granola|icloud_calendar|intercom|leaddelta|linear|linkedin|ms_todo|notion|outlook|outlook_calendar|proton_calendar|rankshift|rss|salesforce|search_console|shortcut|signal|slack|stripe|teams|telegram|ticktick|todoist|trakkr|trello|whatsapp|x|zoom)$/,
 connectLogo=(x,n=x.name)=>x.browser_ext||n==='shop'?connLogo({service:n}):n==='gateway'||n==='android_calls'||LOGOS.test(n)?html`<span class="icon brand${/^(x|github|intercom|codex|notion|linear|shortcut|granola|android_calls)$/.test(n)?' mono':''}" aria-hidden="true"><img src="brand/${n==='gateway'?'avatar.png':n==='android_calls'?'logos/mono/phone.svg':'logos/'+n+(n==='zoom'?'.png':'.svg')}" alt="" loading="lazy" width="20" height="20"></span>`:icon(CONNECT_ICON[n]||x.service||n);
// Already connected: which account, on the row ("Connected: kris@…"), and on the source's add view a line that this adds
// another connection beside it, with a way to its card. Adding one more stays possible. Its own accounts only (not one a
// teammate shares), matched by service as connect_sources counts them, or the sign-ins it rests on (`via`: Google Docs
// on a Google sign-in). Named as its card is (connTitle), never "Zoom".
const connectHave=x=>x?.connected?(state.connectors||[]).filter(c=>x.via?x.via.includes(c.id):!c.shared_by&&!connectLabel(c)&&c.service===x.service):[];
// the phone's calls: the phones that send them now (connect_sources phones), not every phone on the card
// Its row goes by the card as it is now (its phones' calls, phone_app.phones), as its page and the notifications row
// do, not by the list from before the phone's first upload said so
const callsNow=x=>{if(x.name!=='android_calls')return x;const a=appPhones(),on=(a?.phones||[]).filter(p=>p.calls).map(p=>p.label);
 return {...x,connected:on.length,via:on[0]&&[a.id],phones:on}};
function connectHaveLine(x){const have=x.connected&&x.phones||connectHave(x).map(connTitle);return !have.length?x.away?t('Phone disconnected'):'':have.length===1?t('Connected: {}',have[0]):t('Connected: {} and {} more',have[0],have.length-1)}
function connectHaveNote(x){const have=connectHave(x);if(!have.length)return '';
 return html`<p class="fine connect-note connect-have"><span>${connectHaveLine(x)}</span> <button type="button" class="browser-link" data-connect-card="${have[0].id}">${t('Open its card')}</button><br><span>${have.some(c=>c.switch_signin)||x.form?.sign_in?t('Use the same account to keep its history.'):t('This adds a new connection. Existing ones stay.')}</span></p>`}
function connectInner(x,why,ext,note=connectHaveLine(x),tag=false){const on=x.connected?html`<span class="cs-on" title="${t('{} connected',x.connected)}" aria-label="${t('{} connected',x.connected)}">✓</span>`:'';
 const line=why?html`<small class="why">${why}</small>`:x.what?html`<small class="what">${x.what}</small>`:'';
 return html`<span class="cs-icon">${connectLogo(x)}${on}</span><span class="cs-text"><span class="cs-head"><b>${x.label}</b>${tag?html`<span class="cs-tag">${t('Suggested')}</span>`:''}</span>${line}${note?html`<small class="count">${note}</small>`:''}</span><span class="cs-go" aria-hidden="true">${ext?'↗':'›'}</span>`}
function connectTile(x,why,tag){const inner=ext=>connectInner(x,why,ext,undefined,tag);
 // opens the card it rests on; the phone's calls their own page first (on the phone, what the phone says now)
 const signin=()=>html`<button type="button" class="connect-source" data-connect-signin="${x.name}">${inner()}</button>`;
 if(x.phone_app||x.browser_ext)return signin();
 if(x.via)return html`<button type="button" class="connect-source" data-connect-card="${x.via[0]}">${inner()}</button>`;
 if(x.hosted_signin&&connectList.manage_url)return signin();
 if(x.account_page&&connectList.manage_url)return html`<a class="connect-source" href="${safeHref(connectList.manage_url+'#'+x.account_page)}" target="_blank" rel="noopener">${inner(true)}</a>`;
 if(x.signin&&!connectList.manage_url)return signin();
 return x.broker?(connectList.manage_url?html`<a class="connect-source" href="${safeHref(connectList.manage_url+(BROKER_LINK[x.service]||'#sources'))}" target="_blank" rel="noopener">${inner(true)}</a>`:''):html`<button type="button" class="connect-source" data-connect="${x.name}">${inner()}</button>`}
// a setup ended before the list came: leave it
function renderConnectAdd(){const box=$('#connect-add'),all=connectList?.sources;if(all&&!((connectRun||connectSignin||connectForm||connectGbrain)&&connTiles.size))connKinds();
 if(connectRun)return renderConnectRun();if(connectSignin)return renderConnectSignin();if(connectForm)return renderConnectForm();if(connectGbrain)return renderGbrain();if(!all)return connectDraw(box,'grid',html``);
 const tiles=connTiles.get(connShown)||[],have=(state.connectors||[]).some(c=>healthGroup(c)===connShown)||connExtra.some(e=>e.g===connShown);
 connectDraw(box,'grid',html`${connectList.saveable||connectList.manage_url?'':html`<p class="sub-note">Pick a source to connect.${html` This service can’t save its settings: use <code>assistant connect</code> in a terminal.`}</p>`}${tiles.length?connGroup(have?t('Add another'):'',tiles):''}`)}
// Every kind's sources to add, for the list, the menu beside it and Suggested for you
const connGroup=(h,tiles,cls='')=>html`<section class="connect-group${cls}">${h?html`<h4>${h}</h4>`:''}<div class="connect-sources">${tiles}</div></section>`;
function connKinds(){const src=connectList.sources.map(callsNow),by=new Map(src.map(x=>[x.name,x])),why=new Map();
 // only one it can show
 for(const s of connectList.suggested||[]){const x=by.get(s.name),w=x&&!x.connected&&why.size<3&&connectWhy(s,x);if(w&&connectTile(x,w))why.set(s.name,w)}
 // A to Z in each group; a catch-all (last, groups.CATCH_ALL: Other email) after the rest
 const groups=new Map(CONNECT_GROUPS.map(([k])=>[k,[]])),on=[],add=(g,label,tile,last,x)=>{if(!tile)return;g=connCat(g)?g:'other';groups.get(g).push([label,tile,!!last]);if(x?.connected)on.push([g,x])};
 // Teams: one Microsoft sign-in, two tiles. Its chats under Chat, its meeting notes under Meetings as Teams meetings; either
 // one connects both, and both show it connected. Its card on Connections keeps the whole line (connectors/teams.py).
 for(const x of src){const teams=x.service==='teams'&&x.group==='chat';
  add(x.group,x.label,connectTile(teams?{...x,what:t('Chats and meeting chats from Teams. Replies only after you press Send.')}:x,'',why.has(x.name)),x.last,x);
  // meeting notes and transcripts need the admin's step, which only a hosted Machine's account page adds: on a self-hosted
  // one its Teams sign-in reads the meeting chats
  if(teams)add('meetings',t('Teams meetings'),connectTile({...x,label:t('Teams meetings'),
   what:connectList.manage_url?t('Meeting notes and transcripts from Teams. Read-only.'):t('Meeting chats from Teams. Read-only.')}),0,{...x,label:t('Teams meetings')})}
 add('code','Codex',codexTile(),0,codexSource());add('other','GBrain',gbrainTile(),0,{name:'gbrain',service:'gbrain',label:'GBrain',connected:connectList.gbrain?.on});
 // Connected with no card of its own in its kind (Codex, GBrain, Google Docs on a Google sign-in, Teams meetings): a row
 // there too, with the others, which opens its setup or the card it rests on
 const extra=on.filter(([g,x])=>!(state.connectors||[]).some(c=>healthGroup(c)===g&&c.service===x.service)).flatMap(([g,x])=>(x.via?connectHave(x).filter(c=>healthGroup(c)!==g):[connectHave(x)[0]]).map(have=>(
  {g,k:/^(codex|gbrain)$/.test(x.name)?x.name:have?.id,c:{service:x.service,card_title:have?connTitle(have):x.label,card_subtitle:have?x.label:''},offer:x.offers?.includes(have?.id),on:x.name==='gbrain'?t('On'):t('Connected')}))).filter(e=>e.k);
 const picks=[...why].map(([n,w])=>connectTile(by.get(n),w));
 const order=new Intl.Collator(I18N.lang||'en',{sensitivity:'base'}).compare;
 connTiles=new Map(CONNECT_GROUPS.map(([k])=>[k,groups.get(k).sort((a,b)=>a[2]-b[2]||order(a[0],b[0])).map(([,tile])=>tile)]));
 // Suggested for you: on top of Connections (the list, on a phone), each tile also in its own category, tagged Suggested
 const sug=$('#conn-suggested'),sugH=picks.length?connGroup(t('Suggested for you'),picks,' suggested'):html``;if(sug.dataset.sig!==sugH.s){sug.dataset.sig=sugH.s;setHTML(sug,sugH)}
 // a category that only now has sources to add (the list came) joins the list
 // with the tiles in place (the list of kinds counts them), then the extra rows
 const sig=CONNECT_GROUPS.filter(([k])=>connTiles.get(k).length).map(([k])=>k).join(),sx=JSON.stringify(extra),newCats=sig!==connCatsSig,newExtra=sx!==connExtraSig;
 connCatsSig=sig;if(newExtra){connExtraSig=sx;connExtra=extra;drawConnectors()}if(newCats||newExtra)renderHealthTabs()}
// Codex (machine/agents/codex_signin.py): its own tile. It signs in with Codex's own device code, in the
// sheet every AI sign-in has (shell-ai-signin.js).
const codexSource=()=>({name:'codex',service:'codex',label:'Codex',broker:true,connected:connectList?.codex?.status==='connected'?1:0,...(connectList?.manage_url?{hosted_signin:'codex'}:{signin:'codex'})});
const codexTile=()=>{const c=connectList?.codex;if(!c)return '';
 return html`<button type="button" class="connect-source" data-codex-signin>${connectInner({name:'codex',service:'codex',label:'Codex',what:'Coding to-dos on your ChatGPT plan',connected:c.status==='connected'?1:0},'',false,c.status==='connected'?'Connected':c.status==='signed_out'?'Signed out':'')}</button>`};
// GBrain: an optional add-on, only on a Machine that runs on its owner's computer. Off until the owner agrees to what
// goes in; the panel shows how to install it, that consent step, or how the sync goes (and turns it off again).
const gbrainTile=()=>connectList?.gbrain?html`<button type="button" class="connect-source" data-gbrain>${connectInner({name:'gbrain',service:'gbrain',label:'GBrain',what:'A memory app for AI tools, on this computer',connected:connectList.gbrain.on?1:0},'',false,connectList.gbrain.on?'On':'')}</button>`:'';
async function gbrainOpen(){connectGbrain={loading:true};$('#connect-add').dataset.sig='';renderGbrain();
 try{connectGbrain=await connectPost('gbrain_status')}catch(e){errCaught(e);connectGbrain={error:e.message}}renderGbrain()}
function renderGbrain(){const g=connectGbrain,box=$('#connect-add'),back=html`<button type="button" data-connect-back>Back</button>`;let body;
 if(g.loading)body=html`<p class="muted">Checking for GBrain…</p>`;
 else if(g.error&&!('on' in g))body=html`<p class="alert">${g.error}</p><div class="actions"><button type="button" data-gbrain-check>Check again</button>${back}</div>`;
 else if(g.on){const pages=g.kept?t('{} pages, {} kept as you edited them',g.pages,g.kept):t(['{} page','{} pages'],g.pages);
  body=html`<p class="sent-ok">Connected</p><dl class="gbrain-facts"><dt>Brain</dt><dd><code>${g.brain||''}</code></dd>${g.version?html`<dt>Version</dt><dd>${g.version}</dd>`:''}<dt>Pages</dt><dd>${pages}</dd><dt>Last sync</dt><dd>${ago(g.last_sync)}</dd>${g.last_error?html`<dt>Problem</dt><dd class="error">${g.last_error}</dd>`:''}</dl>
  <label class="gbrain-check"><input type="checkbox" data-gbrain-work${g.work?' checked':''}${g.saveable?'':' disabled'}><span>Include Work people and companies</span></label>
  <p class="fine muted">Turning off keeps your brain and its pages.</p><div class="actions"><button type="button" data-gbrain-off${g.saveable?'':' disabled'}>Turn off</button>${back}</div>`}
 else if(!g.installed)body=html`<p>GBrain isn’t on this computer yet. Install it in a terminal, then check again.</p><pre class="signin-command">bun install -g github:garrytan/gbrain</pre><p class="gbrain-links"><button type="button" class="browser-link" data-copy-command="bun install -g github:garrytan/gbrain">Copy command</button><a class="browser-link" href="https://github.com/garrytan/gbrain" target="_blank" rel="noopener">About GBrain ↗</a></p><div class="actions"><button type="button" data-gbrain-check>Check again</button>${back}</div>`;
 else body=html`${g.version?html`<p class="muted">${t('Found {} at {}',g.version,g.brain||'')}</p>`:''}<p>What goes into GBrain:</p><ul class="gbrain-list"><li>People and projects from your Graph, with a link back</li><li>What The Machine learned about how you work</li></ul><p>Message text never goes in.</p><p><b>GBrain may send this to its own AI providers.</b></p>
  <label class="gbrain-check"><input type="checkbox" data-gbrain-work-pick><span>Include Work people and companies</span></label><label class="gbrain-check"><input type="checkbox" data-gbrain-consent><span>I agree</span></label>
  ${g.saveable?'':html`<p class="fine muted">${CANT_SAVE}</p>${cantSaveMore('gbrain')}`}<p class="error" role="status">${g.error||''}</p><div class="actions"><button type="button" class="primary" data-gbrain-on disabled>Connect GBrain</button>${back}</div>`;
 const panel=html`<div class="connect-run gbrain-panel"><h3>GBrain</h3>${g.loading||g.on?'':html`<p class="muted">Optional, for developers. Keep your own AI memory app in sync with The Machine.</p><p class="muted">Checks can read your brain to write better to-dos.</p>`}${body}</div>`,sig=JSON.stringify(['gbrain',g]);if(box.dataset.sig===sig)return;box.dataset.sig=sig;connectDraw(box,'gbrain',panel)}
async function gbrainDo(action,args,b){if(b)b.disabled=true;try{connectGbrain=await connectPost(action,args);if(connectList?.gbrain)connectList.gbrain.on=!!connectGbrain.on}catch(e){errCaught(e);if(action==='gbrain_on'){connectGbrain={...connectGbrain,error:e.message}}else toast(e.message,true)}renderGbrain()}
const gbrainClick=e=>{const t=e.target;if(t.closest('[data-gbrain]')){gbrainOpen();return}
 if(t.closest('[data-gbrain-check]')){gbrainOpen();return}
 const on=t.closest('[data-gbrain-on]');if(on){gbrainDo('gbrain_on',{consent:$('[data-gbrain-consent]').checked,work:$('[data-gbrain-work-pick]').checked},on);return}
 const off=t.closest('[data-gbrain-off]');if(off){gbrainDo('gbrain_off',{},off);return}
};
$('#connect-add').addEventListener('change',e=>{if(e.target.matches('[data-gbrain-consent]')){const b=$('[data-gbrain-on]');if(b)b.disabled=!e.target.checked||!connectGbrain?.saveable;return}
 if(e.target.matches('[data-gbrain-work]'))gbrainDo('gbrain_work',{on:e.target.checked})});
// `name`, not `source`: the dashboard's requests carry their own `source`. With an account: that one signs in again.
async function connectStart(name,account,form){try{const r=await connectPost('connect_start',{name,...(account?{account}:{}),...form,...askArg(name),...(location.protocol==='https:'?{origin:location.origin}:{})});if(r.gone)return askGone();if(askLink)askLink.id='';connectRun=r;connectForm=null;$('#connect-add').dataset.sig='';renderConnectRun();connectPoll();return true}catch(err){errCaught(err);toast(err.message,true);return false}}
// Work with its company, or Personal: the company filled in when the Machine knows one. In a Work Fleet, what Work means
// for the team stands where the hint for someone on their own is
const scopeFields=(f,name)=>html`<fieldset class="connect-scope"><legend>Work or personal?</legend><label><input type="radio" name="${name}" value="work"${f.personal?'':html` checked`}> Work</label><label><input type="radio" name="${name}" value="personal"${f.personal?html` checked`:''}> Personal</label></fieldset><label class="connect-company"${f.personal?html` hidden`:''}>Company<input name="company" maxlength="60" value="${f.company||''}"${f.company?html` data-typed="1"`:''} placeholder="Acme" autocomplete="organization"${f.personal?'':html` required`}><small class="fine muted">${f.team?t('In a Work Fleet, your team sees the client work you share.'):t('Working for yourself? Use your business name.')}</small></label>`;
// + Add, one source: everything it asks at once, as the account's setup page does. Its questions and how to get a key
// come from the Machine (onboarding.web_form); Work or Personal is two choices, the company prefilled. Connect runs the
// same steps as before, with these answers; anything they leave open is still asked here, one at a time.
function renderConnectForm(){const x=connectList?.sources?.find(v=>v.name===connectForm),box=$('#connect-add');if(!x){connectForm=null;return renderConnectAdd()}
 const f=x.form||{},sig=JSON.stringify(['form',x.name]);if(box.dataset.sig===sig)return;box.dataset.sig=sig;
 // f.sign_in: signs in on its own page next; its key is the other way, behind a text link (connectWay)
 const way=f.sign_in?html` data-by-key hidden`:'';
 const asks=(f.ask||[]).map(([k,q])=>html`<label>${q}<input name="ask" data-key="${k}" type="text" required spellcheck="false" autocomplete="off"></label>`);
 const secret=f.secret?html`<label${way}>${f.secret}<input name="secret" type="password" required autocomplete="off" spellcheck="false"></label>`:'';
 // Folded-away settings (an IMAP mailbox's servers): left empty, the Machine fills them in for the address
 const advanced=f.advanced?.length?html`<details class="connect-alt connect-advanced"><summary>Server settings</summary><p class="fine muted">Filled in for most providers. Change them only if yours says so.</p><div class="connect-advanced-grid">${f.advanced.map(([k,q,o])=>o?html`<label>${q}<select name="ask" data-key="${k}"><option value="">Automatic</option>${o.map(v=>html`<option value="${v}">${v}</option>`)}</select></label>`:html`<label class="${/^(username|caldav_url|calendar_name|ews_url)$/.test(k)?'wide':''}">${q}<input name="ask" data-key="${k}" type="text"${/port$/.test(k)?html` inputmode="numeric" maxlength="5"`:''} spellcheck="false" autocomplete="off"></label>`)}</div></details>`:'';
 const scope=f.scope&&!f.auto?scopeFields(f,'scope'):'';
 const ms=MS_INSTEAD.includes(x.service)?html`<p class="connect-ms" role="status" hidden></p>`:'';
 connectDraw(box,'form',html`<div class="connect-run"><h3>${x.label}</h3>${x.what||f.learn?html`<p class="muted">${x.what||''}${f.learn?html` <a class="learn" href="${safeHref('https://themachine.computer/help/'+encodeURIComponent(f.learn))}" target="_blank" rel="noopener">${t('Learn more')}</a>`:''}</p>`:''}${f.note&&!f.sign_in?html`<p class="fine connect-note">${linkify(f.note)}</p>`:''}${connectHaveNote(x)}<form class="connect-form connect-setup" data-connect-setup="${x.name}" novalidate>${f.note&&f.sign_in?html`<p class="fine connect-note"${way}>${linkify(f.note)}</p>`:''}${f.token_url?html`<p class="connect-token"${way}><a class="btn-link" href="${safeHref(f.token_url)}" target="_blank" rel="noopener"><span>${t(f.token_label)}</span> ↗</a></p>`:''}${asks}${ms}${secret}${advanced}${scope}<p class="error" role="status"></p><div class="actions"><button class="primary">${f.sign_in?t('Sign in with {}',x.label):t(f.button||'Connect')}</button>${ms?html`<button type="button" class="primary" data-connect-ms>${t('Sign in with {}','Microsoft')}</button>`:''}<button type="button" data-connect-back>Back</button></div>${f.sign_in?html`<p class="fine"><button type="button" class="browser-link" data-connect-way>${t('Use an API key instead')}</button></p>`:''}</form></div>`,'input:not([type="radio"]):not([hidden])')}
function connectWay(b){const form=b.closest('form'),key=!form.querySelector('[data-by-key]').hidden,name=connectList?.sources?.find(v=>v.name===form.dataset.connectSetup)?.label||'';
 for(const x of form.querySelectorAll('[data-by-key]'))x.hidden=key;form.querySelector('input[name="secret"]').value='';form.querySelector('.error').textContent='';
 form.querySelector('button.primary').textContent=key?t('Sign in with {}',name):t('Connect');b.textContent=key?t('Use an API key instead'):t('Sign in with {} instead',name);if(!key)form.querySelector('input[name="secret"]').focus()}
// Other email and Exchange Server: an address on Microsoft 365 (or Outlook.com) signs in with Microsoft, so the form
// offers that sign-in in place of the password and goes to its tile (connect_address_signin). The Machine looks it up
// from the domain's mail servers, a few seconds at most; nothing found or no answer leaves the password form as it is.
const MS_INSTEAD=['imap','exchange'];let msLook=0,msTimer=0;
function connectMsShow(form,to,email){form.dataset.msTo=to||'';form.classList.toggle('ms',!!to);
 const p=form.querySelector('.connect-ms');if(p){p.hidden=!to;p.textContent=to?t('{} is on Microsoft 365, so no password is needed.',email):''}}
async function connectMsCheck(form){const name=form.dataset.connectSetup,email=form.querySelector('[data-key="email"]')?.value.trim().toLowerCase()||'',n=++msLook;
 if(form.dataset.looked===email)return;let to=null;
 if(/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)){try{to=(await connectPost('connect_address_signin',{name,email}))?.signin||null}catch{}}
 if(n!==msLook||!form.isConnected)return;form.dataset.looked=email;connectMsShow(form,to,email)}
function connectMsGo(to){clearTimeout(msTimer);msLook++;connectForm=null;$('#connect-add').dataset.sig='';connectOpenNow(to)}
function connectMsSoon(form){clearTimeout(msTimer);const email=form.querySelector('[data-key="email"]')?.value.trim().toLowerCase()||'';if(email===form.dataset.looked)return;
 msLook++;form.dataset.looked='';connectMsShow(form,null);msTimer=setTimeout(()=>connectMsCheck(form),700)}
async function connectSetup(form){const name=form.dataset.connectSetup,err=form.querySelector('.error'),go=form.querySelector('button.primary');if(form.dataset.msTo){connectMsGo(form.dataset.msTo);return}
 const missing=[...form.querySelectorAll('input[required]')].find(i=>!i.closest('[hidden]')&&!i.value.trim());if(missing){{const what=(missing.closest('label')?.firstChild?.textContent||'').trim();err.textContent=what?t('Fill in {}.',what):t('Fill this in.')}missing.focus();return}
 const answers={};for(const i of form.querySelectorAll('[name="ask"]'))answers[i.dataset.key]=i.value.trim();
 const scope=form.querySelector('input[name="scope"]:checked')?.value,payload={form:true,answers,secret:form.querySelector('input[name="secret"]')?.value||'',...(scope?{scope,company:scope==='work'&&form.querySelector('input[name="company"]')?.value.trim()||''}:{})};
 err.textContent='';go.disabled=true;if(!await connectStart(name,null,payload))go.disabled=false}
// Sign in with <provider> on a self-hosted Machine: the Machine asks the control plane for a one-time start link,
// signed with its own key, and it opens in a new tab. The token comes back sealed for this Machine, which checks it.
// off: what it says when the control plane has no app for this sign-in (connect_sources signin_off), above the other way
// many: a second sign-in adds another account (another), not a reconnect of the first
// later: one line under `about` on what to expect while it reads (Slack: its read limit, new messages first)
const SIGNIN_COPY={intercom:{many:1,label:'Intercom',about:'Reads your conversations. Replies only after you approve them, as yourself. Never assigns or closes.'},
 salesforce:{label:'Salesforce',about:'Deals, tasks and activity. Changes contact details only if you turn that on.'},
 trello:{many:1,label:'Trello',about:'Reads cards, comments and activity on one board you pick next. Never changes anything in Trello.'},
 shortcut:{many:1,label:'Shortcut',about:'Reads stories that change state, with their owners and deadlines. Never changes anything in Shortcut.',other:'Or paste an API token',how:'A personal API token from Shortcut’s settings.',go:'Paste a token',off:'Sign in with {} isn’t available yet. Paste an API token instead.'},
 notion:{many:1,label:'Notion',about:'Your pages, comments, mentions and tasks. Replies, new pages and edits wait for your OK.',other:'Or paste an integration token',how:'An internal integration token from Notion, with your pages shared with it.',go:'Paste a token',off:'Sign in with {} isn’t available yet. Paste an integration token instead.'},
 todoist:{many:1,label:'Todoist',about:'Tasks and to-dos sync both ways, Done included.',other:'Or paste an API token',how:'Your API token from Todoist’s Developer settings.',go:'Paste a token',off:'Sign in with {} isn’t available yet. Paste an API token instead.'},
 ticktick:{many:1,label:'TickTick',about:'Tasks and to-dos sync both ways, Done included.',other:'Or paste an API token',how:'In TickTick, open Settings, then Account, then API Token.',go:'Paste a token'},
 linear:{many:1,label:'Linear',about:'Issues, mentions, reviews and due dates. Changes wait for your OK.',other:'Or paste an API key',how:'A personal API key from Linear’s security settings.',go:'Paste a key',off:'Sign in with {} isn’t available yet. Paste an API key instead.'},
 google:{label:'Google',about:'Gmail and Google Calendar. Sends only emails you approved.',other:'Use your own app',how:'Your own Google Cloud app, step by step.',go:'Set it up',off:'Sign in with {} isn’t available yet. Use your own app instead.'},
 microsoft:{label:'Microsoft',about:'Outlook mail and calendar. Sends only emails you approved.',other:'Use your own app',how:'Your own Microsoft app registration, step by step.',go:'Set it up',off:'Sign in with {} isn’t available yet. Use your own app instead.'},
 github:{label:'GitHub',about:'Review requests, mentions, assignments and failed CI runs. Files issues only when you confirm.'},
 zoom:{label:'Zoom',about:'Your meeting summaries and transcripts. Reads only.'},
 microsoft_docs:{label:'Microsoft',title:'Microsoft OneDrive',about:'Word, OneDrive and SharePoint. Outlook isn’t needed. Edits wait for your OK.'},
 microsoft_docs_write:{label:'Microsoft',title:'Microsoft OneDrive',about:'Lets The Machine create and edit your Word documents. Each change waits for your OK.'},
 google_meet:{label:'Google',title:'Google Meet',about:'Transcripts and Gemini notes of your meetings. Reads only.'},
 // selfAbout: a self-hosted Machine's sign-in reads chats only (no channels or meeting notes step there yet)
 microsoft_teams:{label:'Microsoft',title:'Microsoft Teams',about:'Your chats and meeting chats. Channels and meeting notes need your admin’s OK. Replies only after you press Send.',
  selfAbout:'Your chats and meeting chats. Replies only after you press Send.'},
 google_tasks:{many:1,label:'Google',title:'Google Tasks',about:'Tasks and to-dos sync both ways, Done included.'},
 search_console:{many:1,label:'Google',title:'Google Search Console',about:'Clicks, searches and pages of your sites in Google Search. Reads only.'},
 microsoft_todo:{many:1,label:'Microsoft',title:'Microsoft To Do',about:'Bring in your open tasks, and sync to-dos both ways, Done included.'},
 google_docs:{label:'Google',title:'Google Docs',about:'Reads and edits the docs you point it to, and makes new ones. Edits wait for your OK.'},
 google_docs_files:{label:'Google',title:'Google Docs',about:'Reads the Sheets and Slides your to-dos link to. Never changes them.'},
 google_docs_files_write:{label:'Google',title:'Google Docs',about:'Reads and edits the Sheets and Slides your to-dos link to. Edits wait for your OK.'},
 whatsapp:{label:'WhatsApp',about:'Your WhatsApp chats, as a linked device. Replies only when you press Send on a to-do.'},
 codex:{},android:{about:'The notifications on your Android phone, through the OpenClaw app.'},
 stripe:{label:'Stripe',about:'Failed payments, disputes, cancellations and new subscriptions. Reads only, never changes anything in Stripe.',other:'Or paste a restricted key',how:'A restricted key with Read on Events, Customers and Account.',go:'Paste a key',off:'Sign in with {} isn’t available yet. Paste a restricted key instead.'},
 slack:{label:'Slack',about:'Your DMs and the channels you’re in. Sends only messages you approved, as yourself.',later:'New messages come in first, older ones gradually.'}};
// A work organization that lets only approved apps in: the short link its Microsoft 365 admin approves The Machine with.
// It opens Microsoft's approval page with a fresh signed state on each visit (the control plane's site), so it never expires.
// Teams: its own link, which also approves channels, transcripts and Copilot's meeting notes for the organization
// a reconnect for a personal Microsoft account (Outlook.com) has no admin to ask: no link then
const msAdmin=s=>{const path={microsoft:'',microsoft_teams:'/teams',microsoft_todo:'/todo'}[s.provider];if(path==null||s.personal)return '';const link='https://themachine.computer/m365-admin-consent'+path;return html`<div class="connect-admin"><p>Need your admin’s approval? Send them this link.</p><div class="connect-admin-link"><a href="${link}" target="_blank" rel="noopener" translate="no">${link.slice(8)}</a><button type="button" data-copy-link="${link}">Copy link</button></div></div>`};
const signinOf=(x,state,command)=>{if(x.browser_ext&&!command)return {source:x.name,provider:'browser',label:x.label,browserExt:1,state};if(x.phone_app&&state==='intro')return {source:x.name,provider:'android',label:x.label,phoneApp:true,state};const hosted=!!(connectList?.manage_url&&x.hosted_signin),p=hosted?x.hosted_signin:x.signin===true?x.service:x.signin;
 return {source:x.name,provider:p,label:SIGNIN_COPY[p]?.label||x.label,own:!x.broker,hosted,another:!!x.connected,state,...(x.both?{both:1}:{}),...(command?{command}:{}),...(!hosted&&x.signin_off?{off:true}:{})}};
// A hosted Machine: Work or Personal here, then Sign in goes to the provider in this tab and comes back to this form.
// Pasting a key or token stays on the account page's tile: #source-<provider>, or one of these.
const HOSTED_TILE={google:'#google',microsoft:'#microsoft'};
// GitHub, WhatsApp and the phone have no provider page to come back from: the Machine gets a code, shown right here
// (GitHub's to type at GitHub, WhatsApp's QR code or pairing code, the OpenClaw app's setup code)
const GITHUB_DEVICE=/^https:\/\/github\.com\/login\/device[\w/.-]*$/;
const STARTING={github:'Getting a sign-in code from GitHub…',whatsapp:'Getting a code from WhatsApp…',android:'Making a setup code…'};
const qrImg=s=>html`<img class="connect-qr" src="${safeHref('/_machine/connect-qr?s='+encodeURIComponent(s.provider)+'&c='+encodeURIComponent(s.command)+'&v='+encodeURIComponent(String(s.until||'')))}" alt="QR code">`;
// The phone's steps and its rows on the Android card: a part of their own (connections-phone.js), drawn once it is in;
// The Machine app's own pages (notifications, calls) the same in theirs (connections-phone-app.js, 'phoneapp')
const phoneWait=(part='phone')=>(lazyRun(part,()=>{$('#connect-add').dataset.sig='';if(connectSignin)renderConnectSignin();renderHealthTabs();connCardsDraw()}),'');
function hostedSigninBody(s,copy,back){const form=connectList?.sources?.find(x=>x.name===s.source)?.form;
 // Its sign-in doesn't say whose it is (ask_company, machine/services.py): Work goes with its company from here, as on a
 // self-hosted Machine. Work without one was read as Personal without a word (2026-12). Signed in again, it keeps its side
 // picked: what a try before this one said. Google and the others with an address aren't asked: it says which side, below
 const scope=form?.ask_company&&!s.account?html`<div class="connect-form connect-setup">${scopeFields({...form,...s.picked},'signin-scope')}<p class="error" role="status"></p></div>`:'';
 if(s.state==='checking')return html`<p class="muted">Working…</p>`;
 if(s.state==='starting')return html`<p class="muted">${STARTING[s.provider]||'Working…'}</p>`;
 if(s.state==='code'&&GITHUB_DEVICE.test(s.url||''))return connectCodeHTML({code:s.code,url:s.url});
 if(s.state==='qr')return html`<p class="connect-q">On your phone, open WhatsApp, then Settings, Linked devices, Link a device, and scan this code:</p>${qrImg(s)}<p class="muted">WhatsApp changes the code every few seconds. This follows it.</p>`;
 if(s.state==='pair'&&s.code)return connectCodeHTML({kind:'pair',code:s.code});
 if(s.state==='phone')return lazyIn('phone')?phoneBody(s,back):phoneWait();
 // the sign-in dialog's spinner
 if(s.state==='connecting'&&s.provider==='whatsapp')return html`<p class="signin-status" role="status"><i class="spin" aria-hidden="true"></i><span>${whatsappLinked(s)}</span></p>`;
 if(s.state==='stalled')return html`<p class="alert">${s.provider==='whatsapp'&&s.phase&&s.phase!=='code'?'Connecting WhatsApp is taking too long. Try again to pick up where it stopped.':'This is taking longer than it should. Try again.'}</p><div class="actions"><button type="button" class="primary" data-signin-go>Try again</button>${back}</div>`;
 if(s.state==='done'&&s.provider==='whatsapp'){const c=connectCard({account:s.made});return html`<p class="note sent-ok"><span>Connected.</span> <span>${c?'Its card shows your chat history coming in.':'Restarting to start reading it…'}</span></p><div class="actions">${c?html`<button type="button" class="primary" data-connect-card="${c.id}">Open its card</button>`:''}${back}</div>`}
 if(s.state==='connecting'||s.state==='code')return html`<p class="muted">Signed in. Connecting it now.</p>`;
 if(s.state==='done'){const c=connectCard({account:s.made});return html`<p class="note sent-ok"><span>Connected.</span> <span>Restarting to start reading it…</span></p>${c?.boundary_by==='guess'?guessLine(c.boundary,c):''}<div class="actions">${back}</div>`}
 if(s.state==='failed'||s.state==='stopped')return html`<p class="alert">${s.state==='stopped'?'That sign-in didn’t finish.':s.error||'Not connected.'}</p><div class="actions"><button type="button" class="primary" data-signin-go>Try again</button>${back}</div>${msAdmin(s)}`;
 if(s.provider==='whatsapp')return html`<p class="muted">${copy.about||''}</p>${scope}<div class="actions"><button type="button" class="primary" data-signin-go>Show the QR code</button>${back}</div><details class="connect-alt"><summary>On your phone? Link with a code instead</summary><label>Your WhatsApp number<br><input type="tel" name="signin-phone" maxlength="24" placeholder="+32 470 12 34 56" autocomplete="off"></label><div class="actions"><button type="button" data-signin-go data-way="code">Get a code</button></div></details>`;
 if(s.provider==='android')return lazyIn('phone')?phoneIntro(copy,back):phoneWait();
 const other=s.provider==='ticktick'?html`<p class="fine"><button type="button" class="browser-link" data-connect="${s.source}" data-connect-account="${s.account||''}">${copy.go}</button></p>`:copy.other&&s.own&&connectList?.manage_url?html`<p class="fine"><a href="${safeHref(connectList.manage_url+(HOSTED_TILE[s.provider]||'#source-'+s.provider))}" target="_blank" rel="noopener"><span>${copy.other}</span> ↗</a></p>`:'';
 return html`<p class="muted">${copy.about||''}</p>${signinLater(copy)}${scope}<div class="actions"><button type="button" class="primary" data-signin-go>Sign in with ${s.label}</button>${back}</div>${msAdmin(s)}${other}`}
const signinLater=copy=>copy.later?html`<p class="muted">${copy.later}</p>`:'';
// An ask link is only checked and noted first, not used up: canceled at the provider, it works again until it expires
async function hostedSigninGo(s,way,b){const at=$('#connect-add'),work=!!at.querySelector('input[name="signin-scope"][value="work"]:checked'),co=at.querySelector('input[name="company"]');
 if(work&&co&&!co.value.trim()){at.querySelector('.error').textContent=t('Fill in {}.',co.parentNode.firstChild.textContent.trim());co.focus();return}
 const {ask}=askArg(s.source);if(ask){b.disabled=true;try{if((await connectPost('ai_ask_press',{id:ask})).gone)return askGone()}catch(e){toast(e.message,true);return}finally{b.disabled=false}}
 const form=document.createElement('form'),box=$('#connect-add'),add=(name,value)=>{const i=document.createElement('input');i.type='hidden';i.name=name;i.value=value;form.append(i)};
 form.method='post';form.action='/_machine/connect';form.hidden=true;add('source',s.provider);
 if(co){add('scope',work?'work':'personal');add('boundary',work?co.value.trim():'')}
 // Back here failed or stopped (openConnectLink), Try again is for the same account, with the same side
 sessionStorage.signinFor=JSON.stringify({via:s.provider,account:s.account,email:s.email,...(co?{picked:{personal:!work,company:co.value.trim()}}:{})});
 if(SIGNIN_COPY[s.provider]?.many&&s.another)add('another','1');
 // Reconnect on its card: that address
 if(s.email)add('email',s.email);
 if(s.provider==='whatsapp'&&way==='code'){add('way','code');add('phone',box.querySelector('input[name="signin-phone"]')?.value||'')}
 // Link again: the one that is not linked any more
 if(s.provider==='whatsapp'&&s.account)add('account_id',s.account);
 document.body.append(form);form.submit()}
// WhatsApp, linked (the control plane's phase, from the agent's cmd_whatsapp): the Machine connects it right away, after
// other setup work when some runs; the history comes in afterwards and its card counts it. Never a bare "connecting"
// for minutes (2026-11-06: a new owner saw "Signed in. Connecting it now." for almost 6 minutes).
function whatsappLinked(s){
 return s.phase==='queued'?t('Linked. Your Machine finishes another setup step first, then connects WhatsApp.'):t('Linked. Connecting WhatsApp to your Machine.')}
const HOSTED_GOING=['checking','starting','code','qr','pair','phone','connecting'];
// A sign-in that stops moving ends in a message with Try again, never an endless line: no answer from the control plane
// for HOSTED_SILENT_MS, or nothing new (state, step, code) for HOSTED_STILL_MS while connecting; a linked WhatsApp
// connects in about a minute, so HOSTED_LINKED_MS, unless it waits on other setup work. The control plane ends a stalled
// one itself too (cloud worker.expire_whatsapp) and tells ops; this is reported to the error feed as well.
const HOSTED_SILENT_MS=3*60000,HOSTED_STILL_MS=15*60000,HOSTED_LINKED_MS=5*60000;
function hostedStalled(s,now){const going=s.state==='connecting'||s.state==='starting'||s.state==='checking',still=now-(s.moved||s.began||now);
 if(now-(s.answered||s.began||now)>HOSTED_SILENT_MS)return true;
 if(s.provider==='whatsapp'&&s.state==='connecting')return s.phase!=='queued'&&still>HOSTED_LINKED_MS;
 return going&&still>HOSTED_STILL_MS}
function hostedPoll(){clearTimeout(signinTimer);const s=connectSignin;if(!s?.hosted||!HOSTED_GOING.includes(s.state)||!s.command)return;
 if(!s.began)s.began=Date.now();
 signinTimer=setTimeout(async()=>{let r=null;try{r=await request('/_machine/connect-state?s='+encodeURIComponent(s.provider)+'&c='+encodeURIComponent(s.command))}catch{}
  if(connectSignin!==s)return;const now=Date.now();
  if(r){const mark=JSON.stringify([r.state,r.phase,r.code,r.until,r.pending,r.phone]);
   connectSignin={...s,state:r.state,error:r.error,code:r.code,url:r.url,until:r.until,pending:r.pending,phone:r.phone,phase:r.phase,made:r.account,
    answered:now,mark,moved:mark===s.mark?s.moved||s.began:now}}
  if(HOSTED_GOING.includes(connectSignin.state)&&hostedStalled(connectSignin,now)){const at=connectSignin;connectSignin={...at,state:'stalled'};
   try{throw Object.assign(new Error(`${at.provider}: ${at.phase||at.state}`),{name:'ConnectStalled'})}catch(e){errReport(e,'ConnectStalled')}}
  $('#connect-add').dataset.sig='';renderConnectSignin();if(connectSignin.state==='done'&&s.state!=='done')connectionsSettle(()=>{$('#connect-add').dataset.sig='';if(connectSignin?.state==='done'){renderConnectSignin();picksDue(connectSignin.source)}});hostedPoll()},s.state==='checking'?0:2500)}
const ON_DASHBOARD=['github','whatsapp','android','codex'];
function renderConnectSignin(){const s=connectSignin,box=$('#connect-add'),paired=connectList?.paired;
 const back=html`<button type="button" data-connect-back>Back</button>`;let body;
 const base=SIGNIN_COPY[s.provider]||{},copy=!s.hosted&&base.selfAbout?{...base,about:base.selfAbout}:base;
 // A hosted Machine: its own form, never the pairing one
 if(s.phoneApp)body=lazyIn('phoneapp')?phoneAppBody(back,s):phoneWait('phoneapp');
 // A page set up from an app (browser, obsidian, imessage): its part <source>pair, then <source>Body from it
 else if(s.browserExt){const p=s.source+'pair';body=lazyIn(p)?self[s.source+'Body'](back):phoneWait(p)}
 else if(s.hosted)body=hostedSigninBody(s,copy,back);
 else if(s.state==='started')body=html`<p>Sign in at ${s.label} in the tab that opened. This updates by itself.</p><div class="actions"><button type="button" data-signin-go>Start again</button>${back}</div>`;
 else if(s.state==='connecting')body=html`<p class="muted">Connecting…</p>`;
 else if(s.state==='done')body=html`<p class="note sent-ok">✓ ${[s.name?t('Connected to {}.',s.name):t('Connected.'),s.replies&&t('Replies go as you, after you approve each one.'),t('Restarting to start reading it…')].filter(Boolean).join(' ')}</p><div class="actions">${back}</div>`;
 else if(s.state==='failed'||s.state==='stopped')body=html`<p class="alert">${s.state==='stopped'?'That sign-in didn’t finish.':s.error||'Not connected.'}</p><div class="actions"><button type="button" class="primary" data-signin-go>Try again</button>${back}</div>${msAdmin(s)}`;
 // the control plane has no app for it (or refused to start it): no Sign in button, the other way open at once
 else if(s.off&&paired)body=html`<p class="muted">${copy.about||''}</p><p class="note signin-off">${t(s.own&&copy.other&&copy.off||'Sign in with {} isn’t available yet.',s.label)}</p>`;
 else body=html`<p class="muted">${copy.about||''}</p>${signinLater(copy)}${paired?html`<div class="actions"><button type="button" class="primary" data-signin-go>Sign in with ${s.label}</button>${back}</div>${msAdmin(s)}`
  :html`<p>${t(s.own&&copy.other?'Sign in with {} goes through your account on themachine.computer. Pair this Machine with it once, or use your own app below.':'Sign in with {} goes through your account on themachine.computer. Pair this Machine with it once.',s.label)}</p><div class="actions"><button type="button" class="primary" data-connect-pair>Pair this Machine</button>${back}</div>`}`;
 // the other way is the way: open, its button first, Back after it
 const off=!s.hosted&&s.off&&paired&&s.state==='intro';
 // Not paired yet: pairing needs an account, so the other way shows open beside it, never folded away as the only way on
 const unpaired=!s.hosted&&!paired&&s.state==='intro';
 const paste=s.hosted||s.state==='done'||s.state==='connecting'||!s.own||!copy.other?'':html`<details class="connect-other"${off||unpaired?html` open`:''}><summary>${copy.other||''}</summary><p>${copy.how||''}</p><div class="actions"><button type="button"${off?html` class="primary"`:''} data-connect="${s.source}" data-connect-account="${s.account||''}">${copy.go||''}</button>${off?back:''}</div></details>`;
 // adding one more next to an account already here, not signing one in again (a reconnect carries its email or account)
 const have=s.another&&s.state==='intro'&&!s.email&&!s.account?connectHaveNote(connectList?.sources.find(v=>v.name===s.source)):s.state==='intro'&&s.email?html`<p class="muted">${s.email}</p>`:'';  // which account is signed in again
 const panel=html`<div class="connect-run connect-signin"><h3>${copy.title||s.label}</h3>${have}${body}${paste}${off&&!paste?html`<div class="actions">${back}</div>`:''}</div>`;
 const sig=JSON.stringify(['signin',s.state,s.source,s.name,s.error,s.replies,paired,s.hosted,s.code,s.until,s.pending,s.phone,s.off,s.phase,!!connectCard({account:s.made})]);if(box.dataset.sig===sig)return;box.dataset.sig=sig;connectDraw(box,'signin',panel)}
function signinPoll(){clearTimeout(signinTimer);if(!connectSignin||!['started','connecting'].includes(connectSignin.state))return;
 signinTimer=setTimeout(async()=>{try{const r=await connectPost('connect_signin_state',{name:connectSignin.start||connectSignin.source});if(!connectSignin)return;
  if(r.state!=='none')connectSignin={...connectSignin,...r};renderConnectSignin();if(r.state==='done')connectionsSettle(()=>connectSignin?.state==='done'&&picksDue(connectSignin.source))}catch{}signinPoll()},2500)}
async function signinGo(way,b){const s=connectSignin;if(!s)return;
 // Try again: Work or Personal first
 if(s.hosted){if(s.state==='intro')return hostedSigninGo(s,way,b);connectSignin={...s,state:'intro',error:''};$('#connect-add').dataset.sig='';return renderConnectSignin()}
 // The tab opens only once there is a start link: one the control plane refuses opens no tab, and the other way shows.
 // Still within the click's few seconds of user activation; a browser that blocks it goes there in this tab instead.
 const ask=askArg(s.source);if(ask.ask)b.disabled=true;
 try{const r=await connectPost('connect_signin',{name:s.start||s.source,...s.provider==='ticktick'&&s.another&&{another:true},...ask});if(r.gone)return askGone();
  if(r.state==='unavailable'){const x=connectList?.sources?.find(v=>v.name===s.source);if(x)x.signin_off=true;connectSignin={...s,state:'intro',error:'',off:true}}
  // the phone app: in this page, where the app takes it into the phone's sign-in sheet and comes back here when done
  else{const tab=DEV.phoneApp?null:window.open('about:blank','_blank');if(tab){tab.opener=null;tab.location.href=r.url}else location.assign(r.url);
   connectSignin={...s,state:'started'};if(askLink)askLink.id=''}}catch(err){errCaught(err);connectSignin={...s,state:'failed',error:err.message}}
 $('#connect-add').dataset.sig='';renderConnectSignin();signinPoll()}
// Reconnect on a hosted Machine's card or in Needs you: that provider's sign-in form under + Add, which comes back to it
document.addEventListener('click',async e=>{const b=e.target.closest('[data-hosted-reconnect]');if(!b||!state.manage_url)return;
 await connectPick();const p=b.dataset.hostedReconnect,x=hostedSource(p);
 connectSignin={...(x?signinOf(x,'intro'):{source:p,provider:p,label:SIGNIN_COPY[p]?.label||p,own:false,hosted:true,state:'intro'}),...(b.dataset.email?{email:b.dataset.email}:{}),...(p==='whatsapp'&&b.dataset.account?{account:b.dataset.account}:{}),...(b.dataset.personal?{personal:true}:{})};
 $('#connect-add').dataset.sig='';renderConnectSignin();viewTop($('#connect-add'))});
function hostedSource(p){const src=/^(\w+_docs)_/.exec(p)?.[1],docs=src&&connectList?.sources?.find(v=>v.hosted_signin===src);
 return p==='codex'?connectList?.codex&&codexSource():docs?{...docs,hosted_signin:p}:connectList?.sources?.find(v=>v.hosted_signin===p)}
const hostedReconnect=(c,label,cls)=>html`<button type="button" class="${cls}" data-hosted-reconnect="${c.hosted_signin}"${c.email?html` data-email="${c.email}"`:''}${c.service==='whatsapp'?html` data-account="${c.id}"`:''}>${label}</button>`;
// Reconnect on a card or in Needs you: the same steps as + Add, for that account, shown in the + Add pane.
document.addEventListener('click',async e=>{const b=e.target.closest('[data-reconnect]');if(!b)return;
 // a sign-in through the control plane (Docs from Microsoft on a self-hosted Machine): its Sign in step, in the + Add pane.
 // data-signin-source, not data-signin: that one opens the Machine browser's sign-in dialog (connections-signin.js).
 // start: the sign-in it asks for, which may not be the source's own (Allow edits: microsoft_docs_write, not microsoft_docs)
 // The step is set after the pane is shown: set before, that draw put it on screen from inside itself, where the move to
 // the source's own category is dropped (renderHealthTabs draws once at a time), and the Connections list stayed.
 if(b.dataset.signinSource){const p=b.dataset.signinSource;showHealthPane('add');$('nav button[data-tab="health"]')?.click();
  connectRun=null;connectSignin={source:b.dataset.reconnect,provider:p,start:p,label:SIGNIN_COPY[p]?.label||p,state:'intro',...(b.dataset.personal?{personal:true}:{})};$('#connect-add').dataset.sig='';await connectAdd(true);
  if(connectSignin?.source===b.dataset.reconnect&&connectList?.sources.find(v=>v.name===b.dataset.reconnect)?.signin_off){connectSignin={...connectSignin,off:true};renderConnectSignin()}
  viewTop($('#connect-add'));return}
 if(connectRun&&connectRun.state==='running'){showHealthPane('add');$('nav button[data-tab="health"]')?.click();return}
 // TickTick's relay reconnects the only account; a pasted token can target any exact account.
 if(b.dataset.reconnect==='ticktick'&&(state.connectors||[]).filter(c=>c.service==='ticktick').length===1){await lazyPart('connlink');if(await ticktickAgain(b.dataset.account))return}
 b.disabled=true;connectRun=null;if(await connectStart(b.dataset.reconnect,b.dataset.account)){showHealthPane('add');$('nav button[data-tab="health"]')?.click();viewTop($('#connect-add'))}b.disabled=false});
// Their questions are a lazy part (connections-data.js)
document.addEventListener('click',e=>{const b=e.target.closest('[data-disconnect]'),d=e.target.closest('[data-delete-data]');
 if(b||d)lazyOpen('conndata',()=>b?connDisconnect(b):connDeleteData(d.dataset.deleteData,d.dataset.name,null,d.dataset.mark))});
// A sign-in the control plane brokers: it ends it and has this Machine remove the account, a minute or two later (the
// card says Disconnecting… meanwhile, then goes; after 5 minutes it offers Disconnect again)
const disconnecting=new Map();
async function hostedDisconnect(b){const id=b.dataset.disconnect;
 try{await request('/_machine/disconnect',{method:'POST',body:new URLSearchParams({account:id})});disconnecting.set(id,Date.now()+5*60000);
  toast('Disconnecting. This takes a minute or two.');connectList=null;b.textContent=t('Disconnecting…');for(const wait of [20000,60000,120000])setTimeout(refresh,wait);return true}
 catch(err){errCaught(err);toast(err.message==='unknown'?'Your account doesn’t know this connection yet. Try again in a few minutes.':err.message,true);b.disabled=false}}
const connectPartIn=()=>{$('#connect-add').dataset.sig='';renderConnectRun()};
function renderConnectRun(){const r=connectRun,box=$('#connect-add'),q=r?.question;if(!r||q?.kind==='many'&&lazyIn('picks')&&picksFill(q))return;
 const head=html`<div class="connect-run"><h3>${r.state==='done'?'✓ ':''}${r.label||''}</h3><ul class="connect-lines">${(r.lines||[]).map(l=>html`<li>${linkify(l)}</li>`)}</ul>`;
 let body='';
 const code=r.state==='running'&&r.code?connectCodeHTML(r.code):'';
 if(r.state==='running'&&r.signin&&!q){const n=SIGNIN_SITES[r.signin]?.name||r.signin;body=html`<p class="connect-q">Sign in to ${n} on your Machine. This goes on by itself once you’re in.</p><div class="actions"><button type="button" class="primary" data-connect-site="${r.signin}">Sign in to ${n}</button></div>`;
  if(connectSiteShown!==r.session){connectSiteShown=r.session;setTimeout(()=>{if(connectRun?.session===r.session)connectSiteSignin(r.signin)},0)}}
 else if(code)body=code;
 else if(r.state==='running'&&q){const lead=q.kind==='choose'&&Number.isInteger(q.phone_first)&&(matchMedia('(max-width:560px)').matches||matchMedia('(pointer:coarse)').matches)?q.phone_first:-1,order=q.kind==='choose'?q.options.map((o,i)=>i).sort((a,b)=>(b===lead)-(a===lead)):[];
  const g=q.google&&(q.google.name?/^https:\/\//:/^https:\/\/accounts\.google\.com\//).test(q.google.url||'')?q.google:null;
  // Google's page, or another service's own (g.name; connections-google.js), and a list with ticks (connections-picks.js): parts of their own
  const part=g?'googlestep':q.kind==='many'?'picks':'';if(part&&!lazyIn(part))lazyRun(part,connectPartIn);
  const field=g&&lazyIn('googlestep')?googleStep(r):part==='picks'&&lazyIn('picks')?picksList(q):part?html`<p class="muted">Working…</p>`
   :q.kind==='choose'?html`<div class="connect-choices">${order.map(i=>html`<button type="button"${i===lead?html` class="primary"`:''} data-connect-pick="${i}">${q.options[i]}</button>`)}</div>`:q.kind==='yes'?html`<div class="actions"><button type="button" class="primary" data-connect-pick="yes">Yes</button><button type="button" data-connect-pick="no">No</button></div>`:html`<form class="connect-form" data-connect-form><label for="connect-answer">${q.prompt}</label><input id="connect-answer" ${q.kind==='secret'?html`type="password" autocomplete="off"`:html`type="text"`} value="${q.kind==='secret'?'':q.default||''}" spellcheck="false"${q.resend?html` inputmode="numeric" autocomplete="one-time-code"`:''}><div class="actions"><button class="primary">Continue</button>${q.resend?html`<button type="button" data-connect-resend>${t('Send the code again')}</button>`:''}</div></form>`;
  body=html`${q.kind==='choose'||q.kind==='yes'?html`<p class="connect-q">${q.prompt}</p>`:''}${field}`}
 else if(r.state==='running')body=html`<p class="muted">Working…</p>`;
 else if(r.state==='done'){const c=connectCard(r),line=r.live?(c?'Reading it now. Its card shows how far it is.':'Starting to read it…'):!r.restarting?'Restart the service to start reading it.':c?'Running again. Its card shows how far it is.':r.follow==='slow'?'Taking longer than usual. Its card shows up here once it runs again.':'Restarting to start reading it…';
  const guess=r.guessed?guessLine(r.guessed,c):'';
  body=html`<p class="note sent-ok"><span>${r.who?t('Connected as {} in {}.',r.who.name,r.who.workspace):r.change?'Saved.':r.reconnect?'Signed in again.':'Connected.'}</span> <span>${line}</span></p>${guess}<div class="actions">${c?html`<button type="button" class="primary" data-connect-card="${c.id}">Open its card</button>`:''}<button type="button" data-connect-back>${r.reconnect?'Back':'Add another'}</button></div>`}
 else{const cmd=!state.manage_url&&/(?:^|: )((?:assistant|wacli|gog|gh|openclaw)\b[^;]*)/.exec(r.fix||'');body=html`<p class="alert">${r.error||'Stopped'}${r.fix?'. '+r.fix[0].toUpperCase()+r.fix.slice(1)+'.':''}${r.learn?html` <a class="learn" href="${safeHref('https://themachine.computer/help/'+r.learn)}" target="_blank" rel="noopener">${t('Learn more')}</a>`:''}${r.open?html` <a class="browser-link" href="${safeHref(r.open.url)}" target="_blank" rel="noopener">${t('Open {} ↗',r.open.name)}</a>`:''}</p>${cmd?html`<pre class="signin-command">${cmd[1].trim()}</pre><button type="button" class="browser-link" data-copy-command="${cmd[1].trim()}">Copy command</button> `:''}<div class="actions"><button type="button" data-connect="${r.source}"${r.reconnect?html` data-connect-account="${r.reconnect}"${r.change?html` data-connect-change`:''}`:''}>Try again</button><button type="button" data-connect-back>Back</button></div>`}
 const panel=html`${head}${body}${r.state==='running'?html`<div class="actions"><button type="button" data-connect-stop>Back</button></div>`:''}</div>`;
 // A question being answered keeps what was typed: only redraw when something changed.
 const sig=JSON.stringify([r.state,r.lines,q&&q.id,r.error,r.follow,!!connectCard(r),r.signin,r.code]);if(box.dataset.sig===sig)return;box.dataset.sig=sig;connectDraw(box,'run',panel);if(!q?.google)box.querySelector('#connect-answer')?.focus()}
// After a source is added the running service reads it at once (live), or restarts to: wait until it answers with the new account,
// then move to that account's card, which shows how its first sync goes (the + Add pane says so until then).
// Slack goes by its workspace, Stripe by its account's name
const guessLine=(side,c)=>html`<p class="fine connect-guess">${t(c&&(!c.email||c.service==='slack')?'Set to {}.':'Set to {} from its address.',scopeLabel(side))}${c?html` <button type="button" class="link" data-connect-scope="${c.id}">${t('Change')}</button>`:''}</p>`;
const connectCard=r=>r?.account&&(state.connectors||[]).find(c=>c.id===r.account)||null;
// the setup gives way to its card
function cardShow(id,flash){const c=(state.connectors||[]).find(x=>x.id===id);if(!c)return;connOpened.add(id);connClosed.delete(id);if(connFlowCat()&&connectRun?.state!=='running'){connectRun=null;connectSignin=null;connectForm=null;connectGbrain=null;const box=$('#connect-add');box.dataset.sig='';box.dataset.view='grid';setHTML(box,html``)}showHealthPane(healthGroup(c));
 const el=[...document.querySelectorAll('#connectors>article')].find(a=>a.dataset.conn===id);if(!el)return;
 el.querySelector('.conn-body').hidden=false;el.querySelector('[data-conn-open]').setAttribute('aria-expanded','true');el.scrollIntoView({block:'center',behavior:'smooth'});
 // also once redrawn
 if(flash){el.classList.add('conn-new');setTimeout(()=>document.querySelectorAll('#connectors .conn-new').forEach(a=>a.dataset.conn===id&&a.classList.remove('conn-new')),4000)}}
// Change on a guessed Work or Personal: its card, with Details open on the choice
function scopeOpen(id){cardShow(id,false);const d=document.getElementById('sync-details-'+id);if(d)d.open=true;setTimeout(()=>$(`select[data-scope="${CSS.escape(id)}"]`)?.focus(),300)}
async function connectFollow(run){const start=Date.now();await new Promise(r=>setTimeout(r,run.live?800:6000));
 while(connectRun===run&&Date.now()-start<180000){connectList=null;const ready=await refresh().catch(()=>false);if(connectRun!==run)return;if(ready!==false&&connectCard(run)){renderConnectRun();
   if(!$('#health').hidden&&$('#connect-add').dataset.view==='run'){cardShow(run.account,true);if(run.guessed)scopeOpen(run.account)}return}
  if(Date.now()-start>60000&&run.follow!=='slow'){run.follow='slow';renderConnectRun()}await new Promise(r=>setTimeout(r,2500))}}
// Done, however it got there (a poll, or the last answer finishing it at once): follow the restart once
function connectPoll(){clearTimeout(connectTimer);if(connectRun?.state==='done'&&(connectRun.restarting||connectRun.live)&&!connectRun.followed){connectRun.followed=true;if(connectRun.restarting)restartSoon();connectFollow(connectRun);return}
 const run=connectRun;if(run?.state!=='running')return;connectTimer=setTimeout(async()=>{if(connectRun!==run)return;
 try{const step=await connectPost('connect_poll',{session:run.session});if(connectRun!==run)return;connectRun={...run,...step}}
 catch(e){if(connectRun!==run)return;errCaught(e);if(!e.offline)connectRun={...run,state:'failed',error:e.message}}  // offline (a phone back from Google's page): the setup is still there
 renderConnectRun();connectPoll()},run.question?3000:1000)}
function connectCodeHTML(c){if(c.kind==='qr'&&Array.isArray(c.matrix))return html`<p class="connect-q">${c.app==='signal'?t('In Signal on your phone: Settings, Linked devices, Link new device. Then scan this code:'):t('In Telegram on your phone: Settings, Devices, Link Desktop Device. Then scan this code:')}</p>${qrSvg(c.matrix.filter(r=>/^[01]+$/.test(r)))}<p class="muted">${t('The code refreshes by itself.')}</p>`;
 const site=c.app||(c.kind==='openai'?'OpenAI':'GitHub');
 const how=c.kind==='pair'?'In WhatsApp on your phone: Settings, Linked devices, Link a device, then Link with phone number instead. Enter this code:':t('Enter this code at {} to sign in:',site);
 return html`<p class="connect-q">${how}</p><p class="connect-code" translate="no">${c.code}</p><div class="actions code-actions"><button type="button" data-copy-command="${c.code}">Copy code</button>${c.url?html`<a class="btn-link primary" href="${safeHref(c.url)}" target="_blank" rel="noopener">${t('Open {}',site)} ↗</a>`:''}</div><p class="muted">This goes on by itself once you’re in.</p>`}
// LinkedIn or X, while its connect waits for the sign-in: that site's sign-in page opens in the Machine's browser and
// the sign-in dialog fills it from here; once in, the connect goes on by itself within seconds.
async function connectSiteSignin(site){const session=connectRun?.session;if(!session)return;try{await connectPost('connect_site_signin',{site})}catch(err){errCaught(err);toast(err.message,true);return}
 const after=()=>connectPoll();after.says='Signed in. Connecting it now.';
 lazyRun('signin',()=>{if(connectRun?.session===session)signinOpen(null,true,null,null,site,after)})}
async function connectAnswer(value,tries=0){const q=connectRun?.question;if(!q)return;try{connectRun={...connectRun,...await connectPost('connect_answer',{session:connectRun.session,question:q.id,value})}}catch(e){errCaught(e);
  if(e.offline&&q.google&&tries<5){await new Promise(ok=>setTimeout(ok,1500));if(connectRun?.question?.id===q.id)return connectAnswer(value,tries+1)}  // Google's code comes once
  else toast(e.message,true)}renderConnectRun();connectPoll()}
const connectClick=async e=>{const t=e.target;
 const way=t.closest('[data-connect-way]');if(way){connectWay(way);return}
 const ms=t.closest('[data-connect-ms]');if(ms){const to=ms.closest('form')?.dataset.msTo;if(to)connectMsGo(to);return}
 const codex=t.closest('[data-codex-signin]');if(codex){lazyOpen('aisheet',()=>aiSheet('codex',{have:connectList?.codex?.status==='connected',from:codex}));return}
 // a tile still on screen while the list reloads (connectList null: a phone's yes, a Remove): read again first
 const signin=t.closest('[data-connect-signin]');if(signin){const n=signin.dataset.connectSignin;if(!connectList){await connectAdd(true);await connectAddSettled()}const x=connectList?.sources.find(v=>v.name===n);if(!x)return;connectSignin=signinOf(x,'intro');$('#connect-add').dataset.sig='';renderConnectSignin();return}
 const go=t.closest('[data-signin-go]');if(go){signinGo(go.dataset.way,go);return}
 // one-click pairing (settings-ai.js, machine/fleet/pairing.py)
 if(t.closest('[data-connect-pair]')){aiPairGo(()=>{if(connectList)connectList.paired=true;$('#connect-add').dataset.sig='';if(connectSignin)renderConnectSignin()});return}
 // connections-phone.js, connections-phone-app.js
 if(t.closest('[data-phone-approve],[data-phone-openclaw],[data-phone-access]'))return;
 const start=t.closest('[data-connect]');if(start){connectSignin=null;clearTimeout(signinTimer);
  if(!start.dataset.connectAccount&&connectList?.sources.some(v=>v.name===start.dataset.connect&&v.form)){connectRun=null;connectForm=start.dataset.connect;$('#connect-add').dataset.sig='';renderConnectForm();return}
  start.disabled=true;if(!await connectStart(start.dataset.connect,start.dataset.connectAccount,'connectChange' in start.dataset&&{change:true}))start.disabled=false;return}
 const site=t.closest('[data-connect-site]');if(site){connectSiteSignin(site.dataset.connectSite);return}
 if(t.closest('[data-connect-resend]')){connectAnswer('again');return}
 const pick=t.closest('[data-connect-pick]');if(pick){const v=pick.dataset.connectPick;connectAnswer(v==='yes'?true:v==='no'?false:+v);return}
 if(t.closest('[data-connect-stop]')&&connectRun){const s=connectRun.session,src=connectRun.source||connectRun.name;connectRun=null;connectCut++;connectStopping=true;clearTimeout(connectTimer);$('#connect-add').dataset.sig='';if(connectList)renderConnectAdd();else connectDraw($('#connect-add'),'grid',html``);
  try{await connectPost('connect_cancel',{session:s})}catch{}connectStopping=false;
  // back in the source's own kind, also on a phone
  await connectAdd(true);const cat=connSrcCat(src);if(cat&&healthPane==='add')showHealthPane(cat);return}
 const card=t.closest('[data-connect-card]');if(card){cardShow(card.dataset.connectCard,true);return}
 const guess=t.closest('[data-connect-scope]');if(guess){scopeOpen(guess.dataset.connectScope);return}
 if(t.closest('[data-connect-back]')){connectRun=null;connectCut++;connectSignin=null;connectForm=null;connectGbrain=null;clearTimeout(signinTimer);$('#connect-add').dataset.sig='';connectAdd(true)}};
for(const el of [$('#connect-add'),$('#conn-suggested')]){el.addEventListener('click',gbrainClick);el.addEventListener('click',connectClick)}
$('#connect-add').addEventListener('submit',e=>{const setup=e.target.closest('[data-connect-setup]');if(setup){e.preventDefault();connectSetup(setup);return}
 if(!e.target.closest('[data-connect-form]'))return;e.preventDefault();connectAnswer($('#connect-answer').value)});
// An empty Company follows the address's domain (onboarding.company_of)
const WEBMAIL=/^(gmail|googlemail|outlook|hotmail|live|msn|yahoo|icloud|me|mac|aol|proton|protonmail|gmx|yandex|zoho|example)$/;
function companyOf(email){const p=String(email||'').split('@')[1]?.toLowerCase().split('.').slice(0,-1)||[];if(p.length>1&&/^(co|com|org|net|ac|gov)$/.test(p[p.length-1]))p.pop();
 const n=p[p.length-1]||'';return !n||WEBMAIL.test(n)?'':n[0].toUpperCase()+n.slice(1)}
$('#connect-add').addEventListener('input',e=>{const i=e.target;if(i.name==='company'){i.dataset.typed=i.value?'1':'';return}
 if(i.dataset.key!=='email')return;const f=i.closest('form');if(f&&MS_INSTEAD.includes(f.dataset.connectSetup))connectMsSoon(f);const co=f?.querySelector('input[name="company"]');if(co&&!co.dataset.typed)co.value=companyOf(i.value)});
$('#connect-add').addEventListener('change',e=>{if(!['scope','signin-scope'].includes(e.target.name))return;const form=e.target.closest('form,.connect-setup'),co=form.querySelector('.connect-company'),personal=e.target.value==='personal';
 if(!co)return;co.hidden=personal;co.querySelector('input').required=!personal});
// "Connect your own Intercom" on a to-do (also its "not synced" line and the first look's ending): Connections, + Add, at that source. A source that signs in here opens its
// sign-in intro (nothing starts before Continue); one set up on the account page or by questions is shown and focused.
async function connectOpenNow(name){await connectPick();return connectShowSource(name)}
function connectShowSource(name){const box=$('#connect-add'),cat=connSrcCat(name);
 if(cat){showHealthPane(cat);renderConnectAdd()}
 const item=box.querySelector(`[data-connect-signin="${CSS.escape(name)}"]`);if(item){item.click();viewTop(box);return true}
 const x=connectList?.sources?.find(v=>v.name===name),el=x&&[...box.querySelectorAll('.connect-source')].find(n=>n.dataset.connect===name||n.querySelector('b')?.textContent.replace(' ↗','')===x.label);
 viewTop(box);if(el){el.classList.add('picked');el.focus();return true}}
$('#health-tabs').onclick=e=>{const b=e.target.closest('[data-health-pane]');if(b){connLeave();showHealthPane(b.dataset.healthPane)}};
// The first Slack import reads the most active conversations first: the last day, then the week, quiet ones last.
function slackProgress(c){const f=c.first_import,later=f&&f.quiet;
if(!f)return t('{} of {} conversations collected',c.conversations_collected||0,c.conversations||0);
if(f.step==='triage')return t('Finding your most active conversations: {} of {} checked',f.done,f.total);
if(f.step==='recent')return t(later?'Collecting the last 24 hours first: {} of {} active conversations; quiet ones later':'Collecting the last 24 hours first: {} of {} active conversations',f.done,f.total);
if(f.step==='deepen')return t(later?'Now the rest of the week: {} of {} active conversations; quiet ones later':'Now the rest of the week: {} of {} active conversations',f.done,f.total);
return t('Quiet conversations last: {} of {}',f.done,f.total)}
// Signing in again and disconnecting: a hosted machine's account page for Google and Microsoft, else here.
// Docs (connectors/docs.py): its own consent, pressed on the account page (or Add again on a self-hosted Machine)
// What a Docs connection may write (machine/sending/doc_writes.py: a new doc by itself, an edit after the owner's OK) and the linked Sheets and Slides it reads; or the buttons that ask
const docsWrites=c=>{const line=docsWritesLine(c);return line?html`<p class="muted conn-what conn-writes">${line}</p>`:''};
const docsWritesLine=c=>{if(c.actions===false)return '';const w=c.docs_writes||[],go=c.docs_write_signin&&!c.shared_by?(state.manage_url?hostedReconnect({...c,hosted_signin:c.docs_write_signin},'Allow edits','browser-link'):html`<button type="button" class="browser-link" data-reconnect="docs" data-account="${c.id}" data-signin-source="${c.docs_write_signin}">Allow edits</button>`):'';
 const read=c.docs_files?.[1]?w.includes('sheets')?SIGNIN_COPY.google_docs_files_write.about:'Reads linked Sheets and Slides.':'',ask=c.docs_files_signin?hostedReconnect({...c,hosted_signin:c.docs_files_signin},'Allow Sheets and Slides','browser-link'):'';
 const line=w.includes('edit')?'Creates private docs. Edits docs only after you OK each change.':w.includes('create')?'Creates private docs only you can see until you share them.':go?'Can’t create or edit docs yet.':'';
 return line||read||ask?html`${line&&t(line)} ${go} ${read&&t(read)} ${ask}`:''};
const reconnectLabel=c=>connectLabel(c)||(/:not_set_up$/.test(c.error)?'Connect':!/docs_not_connected/.test(c.error)?'Reconnect':c.docs_provider==='microsoft'?'Connect Microsoft documents':'Connect Google Docs');
function reconnectButton(c,label=reconnectLabel(c),cls='browser-link'){return c.code_note?'':c.hosted_signin&&state.manage_url?hostedReconnect(c,label,cls):c.account_page?html`<a class="head-link" href="${safeHref(c.account_page)}" target="_blank" rel="noopener">${label} ↗</a>`:c.connect_name?html`<button type="button" class="${cls}" data-reconnect="${c.connect_name}" data-account="${c.reconnect_account||c.id}"${c.signin?html` data-signin-source="${c.signin}"`:''}>${label}</button>`:''}
// Work (with its company) or Personal: the owner marks each sign-in. Leaving a Work Fleet removes that company's work
// accounts from this Machine (machine/work_removal.py); personal ones stay.
// A company by how the Machine names it (work_or_personal.work_labels): plain Work when its name was only made from a domain; any personal boundary is Personal
const scopeLabel=b=>{b=String(b||'');const named=/^work:./.test(b)&&Object.prototype.hasOwnProperty.call(state.work_labels||{},b)?String(state.work_labels[b]):'';
 return named?named.replace(/^Work(?= · |$)/,t('Work')):/^work:./.test(b)?t('Work')+' · '+b.slice(5):b==='work'?t('Work'):/^personal\b/.test(b)?t('Personal'):''};
// The options come from the Machine (names.scope_choices): each company, Personal, and a person's own boundary only on its own card
function scopeRow(c){if(c.both)return html`<p class="conn-scope">Each task goes to Work or Personal by what it’s about.</p>`;if(!c.scope_options?.length)return '';const cur=c.scope_current,opts=c.scope_options.concat([['','Work, another company…']]);
 return html`<p class="conn-scope"><label>Work or personal<select data-scope="${c.id}" data-was="${cur}">${opts.map(([v,l])=>html`<option value="${v}"${v===cur?html` selected`:''}>${l}</option>`)}</select></label>${c.boundary_by==='guess'?html` <small class="muted">Guessed. Pick one to be sure.</small>`:''}</p>`}
document.addEventListener('change',async e=>{const s=e.target.closest('select[data-scope]');if(!s)return;let b=s.value;
 if(!b){const name=(prompt('Company name')||'').trim();if(!name){s.value=s.dataset.was;return}b='work:'+name}
 s.disabled=true;try{const r=await connectPost('connect_scope',{account:s.dataset.scope,boundary:b});if(r.restarting)restartSoon();toast(r.restarting?'Saved. Restarting…':r.live?'Saved.':'Saved. Restart the service to use it.');setTimeout(refresh,r.restarting?8000:500)}catch(err){errCaught(err);toast(err.message,true);s.disabled=false;s.value=s.dataset.was}});
function connActions(c){
 // machine/fleet/shared_connectors.py: no token, no Disconnect here
 if(c.shared_by)return html`<p class="note">${t('Shared by {}. Its admins manage it.',c.shared_by)}</p>`;
 // Disconnect: the control plane's when it holds the grant (disconnect_here), or the account page for a shared
 // sign-in, by the word its button there has (remove_there)
 const leaving=disconnecting.get(c.id)>Date.now(),disconnect=html`<button type="button" class="ghost danger" data-disconnect="${c.id}" data-name="${connTitle(c)}"${c.disconnect_here?html` data-hosted`:''}${leaving?html` disabled`:''}>${leaving?'Disconnecting…':'Disconnect'}</button>`;
 if(c.hosted_signin&&state.manage_url)return html`<div class="actions conn-actions">${c.switch_signin?'':hostedReconnect(c,reconnectLabel(c),'ghost')}${c.account_page&&!c.disconnect_here?html`<a class="btn-link" href="${safeHref(c.account_page)}" target="_blank" rel="noopener">${c.remove_there?t('Remove ↗'):t('Disconnect ↗')}</a>`:disconnect}</div>`;
 if(c.account_page)return html`<div class="actions conn-actions"><a class="btn-link" href="${safeHref(c.account_page)}" target="_blank" rel="noopener">Reconnect or disconnect ↗</a></div>`;
 return html`${c.shared_with?html`<p class="note">Shared with ${c.shared_with}.</p>`:''}${c.connect_name?html`<div class="actions conn-actions">${c.switch_signin?'':reconnectButton(c,'Reconnect','ghost')}${disconnect}${c.transport==='extension'&&lazyIn('browser')?browserForget():''}</div>`:''}`}
// Salesflare (assistant.py salesflare_progress): what it reads, the round of accounts it is on, Stop or Start, Restart
// for a round that is stuck, and where its API keys are.
// No access to any account (no_access_all) says so with the way out (another key).
// Salesflare refusing the feed for the whole team (feed_off) says who can switch it on, instead of counting accounts.
function salesflareBox(c){const v=c.salesflare||{},r=v.round,id=c.id,n=x=>Number(x||0).toLocaleString(DL);
 const line=v.stopped?'Nothing new comes in until you start it.':r?[t('Checked {} of {} accounts so far.',n(r.done),n(r.accounts)),r.stuck?t('Started {}, may be stuck.',ago(r.started)):''].filter(Boolean).join(' '):c.last_success?'':'Finding the accounts with recent emails and meetings…';
 const aside=[v.slow_accounts?t('{} skipped as too slow',n(v.slow_accounts)):'',v.no_access&&!v.no_access_all&&!v.feed_off?t('{} without access',n(v.no_access)):''].filter(Boolean).join(' · ');
 const locked=v.stopped?'':v.feed_off?html`<p class="alert sf-feed-off">${t('Salesflare hasn’t switched on feed access for API keys for your team, so no emails or meetings come in. Salesflare support can switch it on.')}</p>`
  :v.no_access_all?html`<p class="alert sf-locked">${t('Salesflare doesn’t let this API key open these accounts. Use the key of a user who can see them.')}</p>`:'';
 const btn=(act,label)=>html`<button type="button" class="head-link" data-sf-sync="${act}" data-account="${id}">${label}</button>`;
 return html`${locked}${line?html`<p class="note sf-line${r?.stuck&&!v.stopped?' sf-stuck':''}">${line}</p>`:''}${aside?html`<p class="muted sf-aside">${aside}</p>`:''}${
  c.shared_by?'':html`<div class="sf-actions">${v.stopped?btn('start',t('Start (a button)')):btn('stop','Stop')}${btn('restart','Restart sync')}${v.keys_url?html`<a class="head-link" href="${safeHref(v.keys_url)}" target="_blank" rel="noopener">API keys ↗</a>`:''}</div>`}`}
document.addEventListener('click',async e=>{const b=e.target.closest('[data-catch-up-on]');if(!b)return;b.disabled=true;try{await connectPost('linkedin_catch_up_on',{account:b.dataset.catchUpOn});toast(t('It’s read again from tomorrow.'));refresh()}catch(err){errCaught(err);toast(err.message,true);b.disabled=false}});
document.addEventListener('click',async e=>{const b=e.target.closest('[data-sf-sync]');if(!b)return;const act=b.dataset.sfSync;
 if(act==='restart'&&!confirm('Restart the Salesflare sync? It drops the round it is on and reads the last week again. Nothing it brought in is lost.'))return;
 b.disabled=true;try{await connectPost('connector_sync',{account:b.dataset.account,do:act});if(act==='now')setTimeout(refresh,6e3);toast(act==='now'?'Trying now.':act==='stop'?'Stopped. Nothing new comes in until you start it.':act==='start'?'Started. It reads again in a moment.':'Restarted. It reads the last week again now.');await refresh()}catch(err){errCaught(err);toast(err.message,true)}finally{b.disabled=false}});
// An extra section of a card beside what the connection is (LinkedIn sequences, Update contact details): folded with
// Recent syncs and Details, its row saying how it stands. It opens by itself while something in it needs the owner
// (needs: what), else as it was left on this device; closed on that same need, it stays closed.
function connFold(id,title,meta,needs,body){id='fold-'+id;let was=localStorage.getItem(id);if(!needs&&was?.length>1)localStorage.setItem(id,was='x');
 return html`<details id="${id}" class="conn-fold" data-needs="${needs}"${was==='1'||needs&&was!=='x'+needs?html` open`:''}><summary><span>${title}${meta.length?html` <small>·</small>`:''}${meta.map((m,i)=>html` <small>${m}${meta[i+1]?' ·':''}</small>`)}</span></summary><div>${body}</div></details>`}
$('#connectors').addEventListener('click',e=>{const d=e.target.closest('.conn-fold>summary')?.parentElement;if(d)localStorage.setItem(d.id,d.open?'x'+d.dataset.needs:'1')});
// Details: where a source's sync is, in words (its saved checkpoint, assistant.py commit_page), never the raw state.
function syncPlain(c){let st={};try{st=JSON.parse(c.state||'{}')||{}}catch{}const out=[];
 if(!c.last_success&&!c.state)return ['Waiting for the first sync. It starts within a few minutes.'];
 if(st.resync_reason||st.mode==='resync')out.push('Reading the last days again to fill a gap.');
 else if(st.mode==='bootstrap')out.push('First read: catching up on the last days.');
 else if(c.last_success&&!c.error&&!c.salesflare?.round&&!c.salesflare?.no_access_all&&!c.salesflare?.feed_off&&!syncFlaky(c))out.push(c.poll_seconds>=7200?t('Caught up. Checks for new items every {} hours.',Math.round(c.poll_seconds/3600)):'Caught up. Checks for new items every few minutes.');
 const until=c.salesflare?.synced_until||(/^\d{4}-\d\d-\d\dT/.test(st.watermark||'')?st.watermark:'');if(until)out.push(t('Read up to {}',date(until)));
 if(c.service==='slack'&&c.conversations)out.push(t('{} of {} conversations read at least once',c.conversations_collected||0,c.conversations));
 return out}
// Why a chat stopped, the way back: said once on its card, in place of the general error. An organization's rules: no
// Reconnect, which can't help; the help says what its admin does
const BRANDS_AT={rankshift_no_brand:'https://dashboard.rankshift.ai/',trakkr_no_brand:'https://trakkr.ai/'};  // where the owner picks the brand to follow
const picksDue=p=>{const c=(state.connectors||[]).find(c=>c.service===p&&c.picks&&!c.picks.n);if(c)lazyRun('picks',()=>picksFirst(c))};  // signed in, its sites still to choose (connections-picks.js)
const chatStop=c=>BRANDS_AT[c.error]?t('{} no longer follows a brand of yours. Choose one there, or connect again.',service(c.service)):({telegram_app_blocked:t('Telegram stopped accepting this Machine’s app ID. Nothing is read or sent. Reconnect with your own app ID from my.telegram.org.'),
 telegram_logged_out:t('Telegram logged this Machine out. Reconnect to keep reading.'),signal_unlinked:t('Signal unlinked this Machine. Link it again to keep reading.'),
 whatsapp_unlinked:t('WhatsApp unlinked this Machine. Link it again to keep reading.'),
 signal_outdated:t('Signal no longer accepts this Machine’s Signal client. Update The Machine.'),
 microsoft_signin_blocked:t('Your organization’s Microsoft rules don’t let The Machine in. Ask your admin to allow The Machine. It starts again by itself.'),
 search_console_site_required:t('Choose which sites to follow. Nothing comes in until then.')}[c.error]||c.code_note);
function chatNote(c){const stop=chatStop(c);return c.error==='search_console_site_required'?lazyIn('picks')?picksNote(c):phoneWait('picks'):stop?html`<p class="alert">${stop} ${c.error==='microsoft_signin_blocked'?html`<a class="learn" href="${HELP}microsoft#if-your-organization-blocks-it" target="_blank" rel="noopener">${t('Learn more')}</a>`:html`${BRANDS_AT[c.error]?html`<a class="browser-link" href="${BRANDS_AT[c.error]}" target="_blank" rel="noopener">${t('Open {} ↗',service(c.service))}</a> `:''}${reconnectButton(c)}`}</p>`:c.service==='search_console'&&lazyIn('picks')?picksEmpty(c):c.service==='signal'?html`<p class="note">${t('Signal gives a new linked device no older messages, so this reads from when you linked it.')}</p>`:''}
// Under Connected, on every card: what it brings in (c.what, the line + Add shows for it) and what it can do, each only
// after the owner's OK (c.acts, assistant.py connector_says). Docs says its own, with Allow edits; who Intercom replies
// as is under Details. One or two short lines, so the cards line up.
const CONN_ACTS={send:'Sends email only after you press Send.',reply:'Replies only after you press Send.',calendar:'Changes events only after you OK them.'};
// With one ability off (machine/abilities.py) it says only what the other does: an action-only one nothing it brings in.
// Teams: what it can't read yet, and why, in one short line (connectors/teams.py missing_by_scope and meeting_events)
function teamsMissing(m){const meet=m.transcripts==='admin'||m.notes==='admin',lines=[];
 if(m.channels==='admin'||meet)lines.push(m.channels==='admin'&&meet?'Channels and meeting notes need your admin’s OK.':meet?'Meeting notes need your admin’s OK.':'Channels need your admin’s OK.');
 if(m.notes==='license')lines.push('Copilot notes need a Copilot license.');
 if(m.transcripts==='blocked')lines.push('Your organization turned off transcripts.');
 return lines}
function connWhat(c){const span=s=>s?html`<span>${t(s)}</span>`:'',signals=c.signals!==false,acts=c.actions!==false;
 if(c.service==='docs'){const narrow=c.docs_linked_only,line=c.docs_text_only?'Only their text, so I know what’s in them. They never become to-dos.':!signals?'Finds and reads docs for your to-dos.':!acts?(narrow?'Opens only docs linked in your mail and the docs it makes.':'Reads comments, mentions, suggestions and shares.'):null;
  if(!signals){const w=docsWritesLine(c);return html`<p class="muted conn-what">${span(line)}${w?html` <span>${w}</span>`:''}</p>`}
  return html`<p class="muted conn-what">${line?span(line):c.docs_provider==='microsoft'?html`${span(c.what)} ${span('Replies stay drafts for you to post in Word.')}`:span(narrow?'Opens only docs linked in your mail and the docs it makes.':'Google Docs. Reads comments, mentions, suggestions and shares. Posts a reply only when you OK it.')}</p>${docsWrites(c)}`}
 if(c.service==='teams')return html`<p class="muted conn-what">${span(c.what)}${teamsMissing(c.teams_missing||{}).map(l=>html` ${span(l)}`)}</p>`
 const what=signals?span(c.what):'',act=span(CONN_ACTS[c.acts]);
 return what||act?html`<p class="muted conn-what">${what}${what&&act?' ':''}${act}</p>`:''}
// Brings in signals and Can do things, a switch each under Details, on a connection that has both (assistant.py
// connect_abilities), each in its kind's own words (c.ability_labels, abilities.labels: "Read mail"). A chat's replies
// answer what it brings in, so there only Can do things has one.
// The one left on can't be turned off here: with both off it would do nothing, which is Disconnect.
function connAbilities(c){const keys=c.ability_switches||[];if(!keys.length||c.shared_by)return '';
 return html`<div class="conn-abilities">${keys.map(k=>{const on=c[k]!==false,last=on&&c[k==='signals'?'actions':'signals']===false;
  return html`<label class="conn-ability"><span${c.ability_note?raw(' class="has-note"'):''}>${t(c.ability_labels[k])}${c.ability_note&&html`<br><small>${c.ability_note}</small>`}</span><button type="button" class="lookup-switch" role="switch" aria-checked="${on}" data-ability="${k}" data-account="${c.id}"${last?html` disabled title="${t('Keep one on. To stop it, disconnect it.')}"`:''}></button></label>`})}</div>`}
document.addEventListener('click',async e=>{const b=e.target.closest('button[data-ability]');if(!b||b.disabled)return;
 const c=(state.connectors||[]).find(x=>x.id===b.dataset.account);if(!c)return;
 const on=b.getAttribute('aria-checked')!=='true',next={signals:c.signals!==false,actions:c.actions!==false,[b.dataset.ability]:on};
 if(!next.signals&&!next.actions)return toast(t('Keep one on. To stop it, disconnect it.'),true);
 b.disabled=true;b.setAttribute('aria-checked',String(on));
 try{const r=await connectPost('connect_abilities',{account:c.id,...next});Object.assign(c,next);if(r.restarting)restartSoon();toast(r.restarting?'Saved. Restarting…':r.live?'Saved.':'Saved. Restart the service to use it.');setTimeout(refresh,r.restarting?8000:500)}
 catch(err){errCaught(err);toast(err.message,true);b.setAttribute('aria-checked',String(!on))}
 finally{b.disabled=false}});
// The card's three tiles. A calendar counts events: how many it keeps, how many come up in the next 7 days and how many
// were new or changed in the last 24h (as the note above the cards says; its review runs in the background, so no
// "not checked" there)
// A CRM counts the accounts it read this week and the emails and meetings it brought in. A source without messages
// (LeadDelta) gives its own figures.
const connFigures=(c,unit)=>c.figures||(CALENDAR_SERVICES.includes(c.service)?[[c.total,'events'],[c.upcoming_7d,'next 7 days'],[c.signals_24h,'last 24h']]
 :c.service==='salesflare'?[[c.salesflare?.accounts_read,'accounts read'],[c.total,'emails and meetings'],[c.signals_24h,'last 24h']]
 // The Machine app's phone with its calls on (phone_calls.received): its calls apart from its notifications
 :c.calls?[[c.total-c.calls,unit],[c.calls,'calls'],[c.signals_24h,'last 24h'],[c.pending,'not checked']]
 :[[c.total,unit],[c.signals_24h,'last 24h'],[c.pending,'not checked']]);
// Recent syncs, newest first, in the dashboard's own time style (Today 08:18, the year only when it isn't this one).
// A failed sync that a later one made up for reads calm, without its old Retry time; only a failure that is still
// the latest one shows as an error with when it retries.
const syncRows=list=>{list=list||[];const fixed=list.findIndex(a=>a.status==='success');
 return list.map((a,i)=>{const at=html`<time datetime="${a.at||''}" class="muted">${humanTime(a.at)}</time>`;
  if(a.status==='success')return html`<p>${at} · <span>${a.signals==null?t('Synced'):t('Synced, {} new or changed',a.signals)}</span></p>`;
  if(fixed>=0&&fixed<i)return html`<p>${at} · <span class="muted">${syncError(a.error)}</span></p>`;
  return html`<p>${at} · <span class="error">${syncError(a.error)}</span>${a.retry_at?html` · <span>${t('Retry {}',humanTime(a.retry_at))}</span>`:''}</p>`})};
// How far back its history reaches (older messages kept to search and read, never as to-dos: docs/help/history.md).
// One history line on a card: while WhatsApp's first chat history still counts in (c.history), only that one.
const connBackfill=c=>{const b=c.backfill;if(!b?.back_to||c.service==='whatsapp'&&c.history)return '';const [y,m]=b.back_to.split('-').map(Number),when=localeDate(new Date(y,m-1,1),DL,{month:'long',year:'numeric'});
 return html`<p class="note">${b.done?t('History: back to {}.',when):t('History coming in: back to {} so far.',when)}</p>`};
// How far back its history goes (machine/store/history.py card): the owner's choice, else the settings file's
const HIST_DEPTH={0:'Off',365:'1 year',730:'2 years',all:'All'};
function historyRow(c){const h=c.history_depth;if(!h)return '';const cur=h.choice??(h.days>=h.all?'all':String(h.days));
 return html`<p class="conn-scope"><label>${t('History')}<select data-history-depth="${c.id}" data-was="${cur}">${HIST_DEPTH[cur]?'':html`<option selected>${t('{} days',h.days)}</option>`}${h.choices.map(v=>html`<option value="${v}"${v===cur?html` selected`:''}>${t(HIST_DEPTH[v])}</option>`)}</select></label></p>`}
document.addEventListener('change',async e=>{const s=e.target.closest('select[data-history-depth]');if(!s)return;
 s.disabled=true;try{await connectPost('history_depth',{account:s.dataset.historyDepth,choice:s.value});toast(t('Saved'));setTimeout(refresh,300)}catch(err){errCaught(err);toast(err.message,true);s.value=s.dataset.was}finally{s.disabled=false}});
// machine/names.py account_card
const connTitle=c=>c.card_title||c.display_name||c.email||c.id;
// A connected source's row shows its source's one-color mark, as the rest of the page's rows (todos-logos.js): Google Docs
// is docs signed in with Google, a catch-all (Other email) the plain envelope. Without a mark: its line icon.
const CAT_ICO={mail:'via-mail',calendar:'via-cal',chat:'via-chat',meetings:'conn-ico-meet',docs:'via-file',customers:'conn-ico-people',
 work:'conn-ico-tasks',code:'conn-ico-code',analytics:'conn-ico-chart',other:'via-source',signins:'conn-ico-key',reviews:'conn-ico-check'},
 connMark=c=>c.service==='docs'&&c.docs_provider==='google'?'google_docs':c.service,
 connLogo=c=>{const k=connMark(c);return monoKey(k)?html`<span class="icon" aria-hidden="true">${markIco(k)}</span>`:connectLogo({service:c.service},k)};
function connectorCard(c,open){
const unit=SERVICE_ROWS[c.service]?.unit||'messages',{tone,text,resting}=connectorHealth(c),phone=c.service==='android'?JSON.parse(c.state||'{}'):{},synced=c.signals!==false;
// Open a row by itself when it needs help or shares its owner's own Intercom sign-in.
const opened=connOpened.has(c.id)||(tone==='orange'||!!c.share_warning)&&!connClosed.has(c.id),recent=!synced||c.phone_waiting||c.figures?'':CALENDAR_SERVICES.includes(c.service)?t('{} next 7 days',(c.upcoming_7d||0).toLocaleString(DL)):t('{} last 24h',(c.signals_24h||0).toLocaleString(DL));
// Its row: Work or Personal first (never the part cut off), then how it is and what it brought in lately; it opens the card
return html`<article data-group="${healthGroup(c)}" data-conn="${c.id}"><button type="button" class="conn-row" data-conn-open="${c.id}" aria-expanded="${opened}">${connLogo(c)}<span class="conn-row-text"><span class="conn-name">${connTitle(c)}</span><small>${c.card_subtitle?html`<span class="conn-sub">${c.card_subtitle}</span>&nbsp;· `:''}<span class="connection-status"><span class="state-dot t-${tone}" aria-hidden="true"></span>${text}</span>${c.li_paused?html`&nbsp;· <b class="conn-needs nobr">${t(['{} sequence paused','{} sequences paused'],c.li_paused)}</b>`:recent?html`&nbsp;· <span class="nobr">${recent}</span>`:''}</small></span><span class="cs-go" aria-hidden="true">›</span></button><div class="conn-body"${opened?'':html` hidden`}>
${connWhat(c)}${c.share_note?html`<p class="note">${c.share_note}</p>`:''}${c.switch_signin?html`<p class="note">${reconnectButton(c,c.switch_signin)}</p>`:c.reconnect&&html`<p class="note">${c.reconnect} ${reconnectButton(c)}</p>`}${c.reads_off&&html`<p class="note">${c.reads_off}</p>`}${c.catch_up_off&&html`<p class="note">${c.catch_up_off} <button type="button" class="head-link" data-catch-up-on="${c.id}">${t('Turn back on')}</button></p>`}
${c.share_warning&&pageNotice(...c.share_warning)}
${c.ability_note?connAbilities(c):''}
${synced?html`${c.phone_waiting?'':html`<div class="figures">${connFigures(c,unit).map(([n,label])=>html`<div><b>${(n||0).toLocaleString(DL)}</b><span>${t(label)}</span></div>`)}</div>`}
${spark(c)}<div class="conn-foot">${c.silent_since||c.phone_waiting?'':html`<small>${c.last_success?htmlT('Last sync {}',time(c.last_success,true)):t('Not synced yet')}</small>`}${c.last_sync_signals==null?'':html`<small title="${t('New or changed messages and events, without duplicates. Last 24h counts when they came in here, not when they were sent.')}">${t('{} in last sync',c.last_sync_signals)}</small>`}</div>`:''}
${c.service==='salesflare'?salesflareBox(c):''}${c.ticktick_reconnect?html`<p class="note">${t(c.ticktick_reconnect)} ${reconnectButton(c)}</p>`:''}${c.signed_out?html`<p class="alert">${t('Signed out of {}.',service(c.service))} ${c.sign_in_url?html`<a class="head-link" href="${safeHref(c.sign_in_url)}" target="_blank" rel="noopener">Sign in again</a>`:c.sign_in_hint?c.sign_in_hint[0].toUpperCase()+c.sign_in_hint.slice(1)+'.':'Sign in again in the browser it reads with.'} <button type="button" class="browser-link" data-signin="${c.id}">Sign in here</button></p>`:c.sign_in_command?html`<p class="alert">${syncError(c.error)}. ${reconnectButton(c)||'Run the command below in a terminal on this computer.'}</p><details class="signin-fallback"${reconnectButton(c)?'':html` open`}><summary>Or use a terminal</summary><pre class="signin-command">${c.sign_in_command}</pre><button type="button" class="browser-link" data-copy-command="${c.sign_in_command}">Copy command</button> <small>It syncs again within a minute after.</small></details>`:c.error&&!resting&&!chatStop(c)?html`<p class="alert">${c.error==='android_offline'?'':/^slack(:HTTP_429|_ratelimited)$/.test(c.error)?'Slack is taking a short pause. ':syncError(c.error)+'. '}${c.silent_since?t('Nothing new since {}.',date(c.silent_since))+' ':''}${c.error==='android_offline'?c.transport==='app-feed'?'Open The Machine app on the phone.':'Open the OpenClaw app on the phone.':tone==='orange'?(c.switch_signin?'':reconnectButton(c)||'Please reconnect this account.'):c.retry_at?html`${t('Next try {}.',ago(c.retry_at))}${Date.parse(c.retry_at)-Date.now()<6e4||c.shared_by||/429|rate_?limit/.test(c.error)?'':html` <button type="button" class="browser-link" data-sf-sync="now" data-account="${c.id}">${t('Try now')}</button>`}`:'Retrying automatically.'}</p>`:''}
${c.service==='slack'?html`<p class="note">${slackProgress(c)}${c.conversation_errors?` · ${t('{} unavailable',c.conversation_errors)}`:''}${c.deferred_threads?` · ${t(['{} thread read waiting for retry','{} thread reads waiting for retry'],c.deferred_threads)}`:''}</p><p class="note">Slack’s limits mean a full round of conversations can take hours.</p>`:''}
${c.transport==='app-feed'?lazyIn('phone')?phoneRows(c):phoneWait():c.transport==='extension'?lazyIn('browser')?browserRows(c):phoneWait('browser'):c.service==='android'?html`<p class="note">${phone.transport==='direct_fallback'?'Using direct checks while the notification bridge is unavailable.':'Uses OpenClaw’s notification feed, plus a catch-up check of your phone.'} Checks run at most every 10 minutes, so notifications cleared in between may be missed.${phone.reconciliation_error&&phone.reconciliation_error!==c.error?html`<br><span class="error">Last phone check: ${syncError(phone.reconciliation_error)}</span>`:''}</p>`:''}
${c.service==='whatsapp'&&c.history?html`<p class="note">${t('Bringing in your chat history: {} messages so far.',Number(c.history).toLocaleString(DL))}</p>`:''}
${connBackfill(c)}
${chatNote(c)}
<div class="conn-more">${c.service==='salesforce'?lazyIn('crmsync')?crmSyncBox(c):phoneWait('crmsync'):''}${c.li_welcome?lazyIn('liwelcome')?liwBox():phoneWait('liwelcome'):''}${synced?html`<details id="sync-recent-${c.id}" ${open.has('sync-recent-'+c.id)?html`open`:''}><summary>Recent syncs</summary>${syncRows(c.sync_activity)}${(c.sync_activity||[]).length?'':html`<p>No recent syncs recorded yet.</p>`}</details>`:''}<details id="sync-details-${c.id}" ${open.has('sync-details-'+c.id)?html`open`:''}><summary>Details</summary>${!synced?'':c.failures_24h?html`<p>${t(['{} failed sync in the last 24 hours.','{} failed syncs in the last 24 hours.'],c.failures_24h)}${c.error?'':' '+t('The last sync worked.')}</p>`:html`<p>No failed syncs in the last 24 hours.</p>`}${synced&&c.last_failure?html`<p>${t('Last failure: {}, {}',syncError(c.last_failure.error),humanTime(c.last_failure.at))}</p>`:''}${synced&&c.error&&c.failures?html`<p>${t(['{} failed attempt in a row','{} failed attempts in a row'],c.failures)}</p>`:''}${synced?syncPlain(c).map(l=>html`<p class="conn-plain">${l}</p>`):''}${c.service==='intercom'&&c.replies_as&&c.replies_as!=='you'?html`<p class="conn-plain conn-replies-as">${t('Replies as {}, only after you press Send.',c.replies_as)}</p>`:''}${c.ability_note?'':connAbilities(c)}${c.picks?lazyIn('picks')?picksRow(c):phoneWait('picks'):''}${photosRow(c)}${scopeRow(c)}${historyRow(c)}${connActions(c)}</details></div></div></article>`;
}
// A refresh redraws the cards only while Connections is on screen. Elsewhere they wait and are drawn the moment it
// shows (before it paints, tabDraw), so the cards seen are never older than the last refresh.
function connCardsDraw(){tabDraw('health','cards',drawConnectors)}
// The connection cards (a refresh keeps the opened ones open) and the disconnected ones: A to Z by their name on each tab,
// a catch-all (Other email, Other calendar, a calendar link) after the rest, Machine health last
function drawConnectors(){const expandedSync=new Set([...document.querySelectorAll('#connectors details[open]')].map(d=>d.id)),fresh=new Set([...document.querySelectorAll('#connectors .conn-new')].map(a=>a.dataset.conn)),folds=[...document.querySelectorAll('#connectors details:not([id])')].filter(d=>d.open).map(d=>d.closest('article')?.dataset.conn+' '+d.className),order=new Intl.Collator(I18N.lang||'en',{sensitivity:'base'});
 const focus=focusIn($('#connectors'));setHTML($('#connectors'),html`${[...state.connectors].sort((a,b)=>(a.service==='gateway')-(b.service==='gateway')||!!a.last-!!b.last||order.compare(a.display_name||a.email||'',b.display_name||b.email||'')).map(c=>connectorCard(c,expandedSync))}${connExtra.map(e=>html`<article data-group="${e.g}" class="conn-extra"><button type="button" class="conn-row"${e.k==='codex'?html` data-codex-signin`:e.k==='gbrain'?html` data-gbrain`:html` data-connect-card="${e.k}"`}>${connLogo(e.c)}<span class="conn-row-text"><span class="conn-name">${e.c.card_title}</span><small>${e.c.card_subtitle?html`<span class="conn-sub">${e.c.card_subtitle}</span> · `:''}<span class="connection-status"><span class="state-dot t-${e.offer?'muted':'mint'}" aria-hidden="true"></span>${e.offer?t('Not read yet'):e.on}</span></small></span><span class="cs-go" aria-hidden="true">›</span></button>${e.offer?html`<div class="conn-body"><p class="muted conn-what">${t('Only their text, so I know what’s in them. They never become to-dos.')}</p><p class="note"><button type="button" data-docs-read="${e.k}">${t('Read my Google Docs')}</button></p></div>`:''}</article>`)}`);
 // what was open stays open
 for(const a of $('#connectors').children){a.hidden=a.dataset.group!==connShown;if(fresh.has(a.dataset.conn))a.classList.add('conn-new');for(const d of a.querySelectorAll('details:not([id])'))if(folds.includes(a.dataset.conn+' '+d.className))d.open=true}focus();renderDisconnected()}
// Connections' own page mark (pageMarks, shell-core.js): a category open beside the list, not the index
PAGE_MARKS.push(['m-conn-split','#health.conn-split:not(.conn-index):not([hidden])']);pageMarks();
// Connections keeps itself current, never needing a manual refresh: when a sign-in ends, and when the page is in front
// again (back from another app, the phone app's sign-in sheet or another tab) while Connections shows or a sign-in is
// going, it asks the Machine at once and a few times more while a new connection settles (it restarts to read it).
// Here, in Connections' own part: before it is in, nothing of it shows and no sign-in is going.
let settleTimers=[],connWokeAt=0;
// The Machine app's phones (an app-feed card with any): its pages under + Add (connections-phone-app.js)
const appPhones=()=>(state.connectors||[]).find(c=>c.transport==='app-feed'&&c.phones?.length);
// long: a phone's first upload (The Machine app), which Android may hold back past 20 s: on until two minutes
function connectionsSettle(after,long){for(const x of settleTimers)clearTimeout(x);connectList=null;
 settleTimers=[0,3e3,8e3,20e3,...long?[40e3,70e3,120e3]:[]].map(ms=>setTimeout(()=>{if(document.hidden||refreshes)return;refresh(true).then(()=>after?.(),()=>{})},ms))}
function connectionsWake(){if(document.hidden||Date.now()-connWokeAt<2000)return;
 const going=['started','connecting','checking','starting'].includes(connectSignin?.state);
 if(!going&&$('#health').hidden)return;connWokeAt=Date.now();
 connectionsSettle(()=>{if(connectSignin){$('#connect-add').dataset.sig='';renderConnectSignin()}})}
document.addEventListener('visibilitychange',connectionsWake);addEventListener('focus',connectionsWake);addEventListener('pageshow',e=>{if(e.persisted)connectionsWake()});
// Served as a part that loads when first needed (dashboard_parts.LAZY): a page drawn before it came draws Connections
// when it shows (tabDraw; render skipped it, and it can't call render, which counts the part in only once this file has
// run). Inline (the tests, the demo) this part runs before shell-render.js, which draws it itself.
if(self.LAZY_FILES?.connections&&drawnWhole)try{connCardsDraw();tabDraw('health','tabs',renderHealthTabs)}catch(e){errCaught(e);console.error(e)}
