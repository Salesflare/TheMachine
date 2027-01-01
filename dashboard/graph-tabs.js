// A project's to-dos on its page: open ones, then the latest done (graph.project_todos). The count is the open ones; none open: no count.
const projectTodos=n=>n.kind==='project'&&n.todos?.length?html`<div class="section-head"><h2>To-dos</h2>${n.todos.some(c=>!c.done)?html`<span class="count">${n.todos.filter(c=>!c.done).length}</span>`:''}</div><article class="graph-open project-todos">${n.todos.map(c=>html`<div class="promise${c.done?html` done`:''}"><span class="grow"><a href="#card=${c.id}" translate="no">${c.title}</a>${c.done?html`<small>done</small>`:c.due?html`<small>due ${day(c.due)}</small>`:''}</span></div>`)}</article>`:'';
const promiseFirst=who=>String(who||'').split(/\s+/)[0]||who;
const PROMISE_SAID={'gmail.message':'an email','slack.message':'Slack','teams.message':'Teams','whatsapp.message':'WhatsApp','telegram.message':'Telegram','signal.message':'Signal','imessage.message':'iMessage','linkedin.message':'LinkedIn','x.message':'X','intercom.message':'Intercom','calendar.event':'a meeting'};
function promiseState(p){const late=p.due&&p.due<localDay(new Date());
 return p.state==='open'?(p.direction==='theirs'&&!p.together?['Waiting on '+promiseFirst(p.who),'var(--lavender)']:[late?'Past its date':'Open',late?'var(--orange)':'var(--mint)']):p.state==='card'?['Now a to-do','var(--amber)']
  :p.state==='kept'?['Kept','var(--muted)']:p.state==='answered'?['They wrote again','var(--muted)']:['Not needed','var(--muted)']}
function promiseLine(p,h){const via=PROMISE_SAID[h.detail]||'a message';
 return {said:p.together?t('Planned together in {}',via):p.direction==='mine'?t('Promised to {} in {}',p.who,via):t('{} promised it in {}',p.who,via),noted:'Noted by a check',due:t('Date moved to {}',day(h.detail)),
  kept:'Marked done',dropped:'Not happening',answered:'They wrote again',replied:'They wrote again',carded:'Became a to-do',together:'Both sides said it: one plan',merged:'The same as another promise',set_aside:'Set aside: no promise after a second look',reopened:'Put back',seen:'The Machine saw it done'}[h.kind]||''}
async function promisePage(id){const p=await request('api/promise?id='+encodeURIComponent(id)),[state,color]=promiseState(p),person=(p.links||[]).find(l=>l.kind==='person');
 const who=p.together?'With '+p.who:p.direction==='mine'?'Promised to '+p.who:p.who+' promised',when=p.due?'due '+day(p.due):'no date';
 const actions=p.state==='card'?html`<div class="promise-actions"><button class="ghost" data-promise="${p.id}" data-close="kept">Mark done</button><button class="ghost" data-promise="${p.id}" data-close="dropped">Not happening</button></div>`:p.state==='open'?html`<div class="promise-actions"><button class="ghost" data-promise="${p.id}" data-close="kept">Mark done</button><button class="ghost" data-promise-due>Change date</button><button class="ghost" data-promise="${p.id}" data-close="dropped">Not happening</button></div><form class="promise-due-form" data-promise-id="${p.id}" hidden><input type="date" name="due" value="${p.due||''}" aria-label="New date" required><button>Save</button></form>`:p.aside?html`<div class="promise-actions"><button class="ghost" data-promise-back="${p.id}">Put back</button></div>`:'';
 const note=p.state!=='open'&&p.note&&!/\(you\)$/.test(p.note)?html`<p class="graph-sub muted">${p.note}</p>`:'';
 const src=p.source?.[0],from=src?htmlEdit(graphEvents({recent:p.source,name:p.who,kind:'promise'},'Came from'),c=>[...c.querySelectorAll('span.count')].find(n=>n.attributes.length===1&&/^\d+$/.test(n.textContent))?.remove()):'';
 const open=src&&/^https:\/\//.test(src.source_url||'')?html`<p class="graph-sub"><a href="${safeHref(src.source_url)}" target="_blank" rel="noreferrer">Open in ${SOURCE_NAME[graphSource(src.kind)]||'its app'} ↗</a></p>`:'';
 const kinds=[['person','People'],['org','Organization'],['project','Project']].map(([k,t])=>[t,(p.links||[]).filter(l=>l.kind===k)]).filter(([,l])=>l.length);
 const about=kinds.length?html`<div class="section-head"><h2>About</h2></div><div class="promise-about">${kinds.map(([t,l])=>html`<p class="graph-sub"><span class="muted">${t}</span> ${l.map(nodeButton)}</p>`)}</div>`:'';
 const card=p.card?html`<div class="section-head"><h2>To-do</h2></div><p class="graph-sub promise-card"><a href="#card=${p.card.id}">${p.card.title}</a></p>`:'';
 const hist=p.history.map(h=>[promiseLine(p,h),h.at]).filter(([t])=>t);
 return html`${graphTrail('promise:','Promise',person&&html`<a href="${graphHash(person.id)}" data-node="${person.id}">${person.name}</a>`)}<article class="graph-detail person-page promise-page"><div class="name-row"><div class="person-head"><h3>${cap(p.what)}</h3><p class="person-job">${who} · ${when}${unverified(p)}</p></div></div><p class="graph-sub promise-state"><span class="chip" style="--c:${color}">${state}</span></p>${note}${actions}${from}${open}${about}${card}${hist.length?html`<div class="section-head"><h2>History</h2></div><ul class="promise-history">${hist.map(([t,at])=>html`<li><span>${t}</span><time datetime="${at}">${day(at)}</time></li>`)}</ul>`:''}</article>`}
document.addEventListener('click',e=>{const b=e.target.closest('[data-promise-due]');if(!b)return;const f=$('#people-view .promise-due-form');if(f){f.hidden=!f.hidden;if(!f.hidden)f.elements.due.focus()}});
document.addEventListener('submit',async e=>{const f=e.target.closest('.promise-due-form');if(!f)return;e.preventDefault();const b=f.querySelector('button');b.disabled=true;
 try{await graphPost('promise_due',{id:Number(f.dataset.promiseId),due:f.elements.due.value});f.hidden=true;toast('Date moved.');await people(graphNode,true)}catch(err){errCaught(err);b.disabled=false;toast(err.message,true)}});
// Opened from a list, the entry says which (graphFrom) and how many steps back it is (graphAt, more after a closed
// dialog: shell-back.js): a phone's ‹ People goes back to it, as its back gesture does
function graphOpen(id){const listed=!graphNode&&!$('#people').hidden;if(listed)graphScroll=scrollY;if(location.hash!==graphHash(id))history.pushState(listed?{graphFrom:graphShown,graphAt:1}:null,'',graphHash(id));people(id)}
function graphBack(pane){if(pane){graphPane=pane;localStorage.setItem('graph-pane',pane)}if(/^#graph\//.test(location.hash))history.pushState(null,'',location.pathname+location.search+'#graph='+(graphPane||'people'));people('')}
document.addEventListener('click',e=>{if(e.target.closest('[data-graph-retry]'))people(graphNode)});
// The one way back on a record's page, in place of the section's head: the tab it was opened from (graphRoute's tabFrom),
// to the place left there as Back does (the Inbox's list where it was, the conversation open), else its list (link: a
// promise's person).
const graphTrail=(id,name,link)=>{const pane=graphNodePane(id)||'people',b=history.state?.tabFrom;
 return html`<div class="graph-crumbs person-crumbs" role="navigation" aria-label="Breadcrumb">${b?html`<a href="#${b}" data-tab-back>${t(b==='inbox'?'To-dos':PAGE_TITLES[b])}</a>`:link||html`<a href="#graph=${pane}" data-crumb="${pane}">${GRAPH_SUBS[pane]}</a>`}${name?html`<span aria-current="page" hidden>${name}</span>`:''}</div>`};
document.addEventListener('click',e=>{if(e.target.closest('[data-tab-back]')&&!e.ctrlKey&&!e.metaKey&&!e.shiftKey){e.preventDefault();history.back()}});
document.addEventListener('click',e=>{const item=e.target.closest('.person-menu [role=menuitem]');if(item)item.closest('details').open=false});
function showGraphPane(id,redraw){if(id!==graphShown)pairsSettle();  /* another list: answered pairs go */graphPane=id;localStorage.setItem('graph-pane',id);graphShown=id;graphHashSync(!redraw);graphSubSync();const view=$('#people-view');if(!view.querySelector(`[data-graph-panel="${CSS.escape(id)}"]`)){if(!graphNode&&!$('#people-query').value.trim())return;$('#people-query').value='';people('');return}
 if(id==='projects'&&graphPart)people('',!!(graphListsTeam?graphTeamRest:graphRest))
 for(const b of view.querySelectorAll('[data-graph-pane]'))b.setAttribute('aria-selected',b.dataset.graphPane===id);for(const p of view.querySelectorAll('[data-graph-panel]'))p.hidden=p.dataset.graphPanel!==id;tabsShow(view.querySelector('.sub-tabs'));tabsShow(view.querySelector(`[data-graph-panel="${CSS.escape(id)}"] .sub-tabs`))}
// A record opens from what was fetched when the pointer rested on its link (80 ms) or the link got focus: kept 30 s, the
// last 8, each used once. A finger starts it on touching the link, never on a scroll; a node already on its way is not
// asked again. Any change sent to the Machine (request, not a GET) forgets them, so a page never opens older than
// what was just saved; a quiet refresh always asks the Machine.
const PEEK_MS=30000,PEEK_MAX=8;  // graphPeek: shell-network.js, which forgets it on a change
const peekFresh=node=>{const hit=graphPeek.get(node);return hit&&Date.now()-hit.at<PEEK_MS?hit:null};
function graphPeekTake(node){const hit=peekFresh(node);graphPeek.delete(node);if(hit)return hit.p;
 const p=graphRecord(node);graphPeek.set(node,{at:Date.now(),p});const off=()=>{if(graphPeek.get(node)?.p===p)graphPeek.delete(node)};p.then(off,off);return p}
function graphPeekStart(node,ctl){if(!node||/^(promise|note):/.test(node)||node===graphNode&&!$('#people').hidden||peekFresh(node))return null;
 const p=graphRecord(node,ctl?{signal:ctl.signal}:undefined),hit={at:Date.now(),p,ctl};graphPeek.set(node,hit);p.then(()=>{hit.here=1},()=>{if(graphPeek.get(node)?.p===p)graphPeek.delete(node)});
 while(graphPeek.size>PEEK_MAX)graphPeek.delete(graphPeek.keys().next().value);return hit}
{const PEEK_LINK='[data-node],a[href^="#graph/"]',peekNode=el=>{if(el.dataset.node)return el.dataset.node;try{return decodeURIComponent(el.getAttribute('href').slice(7))}catch{return ''}};let timer=0,on=null,ahead=null;
 // One at a time: a pointer that crosses a list while the Machine is slow asked for a whole page per row, all at once. The
 // link it is on when that answer comes is next.
 const peekOver=el=>{if(!el||el!==on||ahead)return;const hit=ahead=graphPeekStart(peekNode(el));if(!hit)return;const next=()=>{ahead=null;peekOver(on)};hit.p.then(next,next)};
 document.addEventListener('pointerover',e=>{if(e.pointerType==='touch')return;const el=e.target.closest?.(PEEK_LINK);if(el===on)return;clearTimeout(timer);on=el;if(el)timer=setTimeout(()=>peekOver(el),80)},{passive:true});
 document.addEventListener('pointerout',e=>{if(on&&!on.contains(e.relatedTarget)){clearTimeout(timer);on=null}},{passive:true});
 document.addEventListener('focusin',e=>{on=e.target.closest?.(PEEK_LINK);peekOver(on)});
 // A finger: the fetch starts as it touches the link, so it is about 100 ms ahead of the click. A finger that moves
 // (more than 10 px) or that the browser takes for a scroll (pointercancel) was no tap: that fetch is called off,
 // unless the click already took it.
 let press=null;const off=()=>{if(!press)return;const {node,hit}=press;press=null;if(hit&&graphPeek.get(node)===hit){graphPeek.delete(node);hit.ctl.abort()}};
 document.addEventListener('pointerdown',e=>{if(e.pointerType!=='touch')return;off();const el=e.target.closest?.(PEEK_LINK);if(!el)return;const node=peekNode(el);
  press={node,x:e.clientX,y:e.clientY,hit:graphPeekStart(node,new AbortController())}},{passive:true});
 document.addEventListener('pointermove',e=>{if(press&&e.pointerType==='touch'&&Math.hypot(e.clientX-press.x,e.clientY-press.y)>10)off()},{passive:true});
 document.addEventListener('pointercancel',off,{passive:true});document.addEventListener('touchcancel',off,{passive:true});
 document.addEventListener('pointerup',e=>{if(e.pointerType==='touch')press=null},{passive:true})}
// The Team view's address; lists: People or Organizations is on screen, so without the boards.
const teamPath=lists=>'api/graph?view=team'+(lists?'&part=lists':'');
// Its lists are fetched ahead once Mine is drawn and the page is quiet, for who has pressed Mine or Team here before: the first
// press shows them at once too.
let teamAsked=false;
const teamAhead=()=>{if(teamAsked||!teamOn()||!sideStore.get('graph-team'))return;teamAsked=true;lazyIdle().then(()=>deltaGet(teamPath(true))).catch(()=>{})};
// A project whose split is still being worked in: its head is asked again until the build is done, then the page is drawn once more.
let graphSettling=0,graphAsked=0;  // the searches this page asked, the newest last (machine/web/newest.py)
function graphSettle(node){clearTimeout(graphSettling);graphSettling=setTimeout(async()=>{if(graphNode!==node||$('#people').hidden)return;if(document.hidden)return graphSettle(node);
 try{const h=await request('api/graph?node='+encodeURIComponent(node)+'&part=head');if(graphNode!==node)return;if(!h.settling)return people(node,'poll')}catch{}graphSettle(node)},5e3)}
// quiet: a redraw of what is shown (after a change, or 'poll': one the owner didn't ask for, which also leaves a field,
// a birthday or a tag being edited alone; those editors' own Save and Cancel redraw with true)
async function people(node=graphNode,quiet=false){graphLoadedAt=Date.now();graphFleetStamp=state?.fleet?.stamp;if(!quiet)pairsSettle();  /* answered pairs keep their place only while the owner taps through */const was=graphNode;graphNode=node;if(was!==node&&!$('#people').hidden)graphSubSync();  /* the head names the page's section; + New … is for the lists, not a page */const version=++graphRequest,view=$('#people-view'),oldHtml=view.dataset.mode==='loading'?'':view.innerHTML;  /* a loading page is nothing shown yet */ let headShown=false;const draw=(body,mode='list')=>{if(version!==graphRequest||(quiet||headShown)&&([...view.querySelectorAll('form:not([hidden])')].some(f=>f.checkVisibility())||view.querySelector('.team-thread[open],.tile-menu[open],.tile.dragging,.tile:active,.lane.drop,.board-menu[open],.graph-sort[open],.tag-add input:focus')||quiet==='poll'&&view.querySelector('.field-inline,.bday-edit,.tag-add input:not(:placeholder-shown)')))return;  /* a refresh never closes what the owner is typing or reading */const loading=view.dataset.mode==='loading',back=(quiet||headShown)&&foldsKeep(view),held=(quiet||headShown)&&heldTake(view,false);setHTML(view,body);heldPut(view,held);view.dataset.mode=mode;pagerMount(view);if(back)back();if(loading||graphDrawn!==graphNode){graphDrawn=graphNode;if(!$('#people').hidden)pageHead()}};  /* the head changes with the page it names, not before it has loaded */  /* the rows a list already loaded come with it, so the page keeps its height and the reader keeps their place (placeKeep) */
 function nodeDraw(n){const head=n.head_only,again=!head&&headShown;  /* the whole page after its head: keeps the reader's place */
  if(n.owners)graphOwners=n.owners;if(n.timeline){n.timeline.shown=GRAPH_ROWS;if(quiet)graphTlKeep(n);graphTl.page=n}const group=k=>n.links.filter(l=>l.kind===k&&l.id!==n.org);
  if(n.team_only){draw(teamDetail(n));if(version!==graphRequest)return;$('#people').classList.add('graph-on-node');if(!quiet)scrollTo({top:0});return}
  if(n.kind==='me'){graphNode='me';draw(aboutYouPage(n),'node');if(version!==graphRequest)return;graphKept=null;docTitle();$('#people').classList.add('graph-on-node');if(location.hash!==graphHash('me')&&!$('#people').hidden)history.replaceState(null,'',graphHash('me'));if(!quiet)scrollTo({top:0});return}
  const sub=n.kind==='person'?html`${personSub({...n,role:null,profile:null})}${n.quiet?' · '+t('gone quiet'):''}`:n.kind==='project'?html`${projState(n)} · ${htmlT('last signal {}',sinceTime(n.last_at))}${n.probable_signals?' · '+t('{} probably part of it',n.probable_signals):''}${n.settling?' · '+t('still being worked into your Graph'):''}`:html`${[t(['{} person','{} people'],n.signals),n.last_at?htmlT('last contact {}',sinceTime(n.last_at)):''].filter(Boolean).map((x,i)=>html`${i?' · ':''}${x}`)}`;
  draw(html`${graphTrail(n.id,n.name)}${n.kind==='person'?personPage(n,group,sub):n.kind==='org'?orgPage(n,group):html`<article class="graph-detail"><div class="name-row"><h3 title="${n.name}">${n.name}</h3>${n.project?projActions(n.project):html`<button class="ghost" data-name-edit>Rename</button>`}</div><form class="name-form inline-edit" data-node-id="${n.id}" hidden><input name="newname" maxlength="60" value="${n.name}" placeholder="Project name" aria-label="Name"><button>Save</button></form><p class="graph-sub detail-sub">${sub}</p>${projAbout(n)}${n.split?lazyIn('split')?splitLine(n):(lazyRun('split',()=>people(graphNode,'poll')),''):''}${spreadLine(n)}${stageBox(n)}${projFacts(n)}${recordDocs(n)}${crmFieldsSection(n)}${detailGroups(n,group)}</article>`}${privateRow(n)}${teamAsks(n)}${projectTodos(n)}${openBetween(n)}${knownAbout(n)}${recentLog(n)}${graphEvents(n)}`);
  if(version!==graphRequest)return;if(head)headShown=true;
  view.dataset.mode='node';graphKept=null;docTitle();$('#people').classList.add('graph-on-node');if(location.hash!==graphHash(n.id)&&!$('#people').hidden)history.replaceState(history.state,'',graphHash(n.id));
  for(const p of view.querySelectorAll('.ge-preview'))p.classList.toggle('fade',p.scrollHeight>p.clientHeight+1);
  if(n.kind==='person'){contactMarks(view,n);friendMarks(view,n)}
  if(n.settling)graphSettle(n.id);
  if(!quiet&&!again)scrollTo({top:0})}
 let wait;try{
 if(node&&!quiet)graphLoading(node);
 if(node&&/^promise:\d+$/.test(node)){const body=await promisePage(node.slice(8));draw(body,'node');if(version!==graphRequest)return;graphKept=null;$('#people').classList.add('graph-on-node');pageHead();if(!quiet)scrollTo({top:0});return}
 if(node&&/^note:\d+$/.test(node)){const n=await request('api/graph?node='+encodeURIComponent(node));if(version!==graphRequest)return;draw(notePage(n),'node');if(version!==graphRequest)return;graphKept=null;docTitle();$('#people').classList.add('graph-on-node');if(location.hash!==graphHash(node)&&!$('#people').hidden)history.replaceState(null,'',graphHash(node));if(!quiet)scrollTo({top:0});return}
 if(node){let n,whole=false;const peeked=quiet||peekFresh(node)?.here,page=(quiet?inTime(signal=>graphRecord(node,{signal},graphTl.page?.id===node?graphTl.page.timeline.source:'')):graphPeekTake(node)).finally(()=>{whole=true});  /* a record's head first (part=head, no timeline), the whole page when it comes: also when a finger on its row asked for that a moment ago */if(!peeked&&!node.startsWith('team:'))request('api/graph?node='+encodeURIComponent(node)+'&part=head').then(h=>{if(!whole&&version===graphRequest&&h.head_only&&h.kind!=='me'&&!h.team_only)nodeDraw(h)}).catch(()=>{});try{n=await page}catch(e){errCaught(e);if(version!==graphRequest||quiet&&oldHtml)return;  /* a page that didn't load says so, with Try again; a quiet refresh keeps what is shown */
   draw(html`<div class="empty graph-load-failed" role="alert"><div><strong>Couldn’t load this page.</strong></div><button type="button" data-graph-retry>Try again</button></div>`,'node');$('#people').classList.add('graph-on-node');return}
  nodeDraw(n);return}
 $('#people').classList.remove('graph-on-node');
 const q=$('#people-query').value.trim();
 if(!q&&graphUnstash(view))return;const ofTeam=graphTeam||graphPane==='held';
 if(!q&&(quiet?!view.firstChild:!view.querySelector('[data-graph-panel]')||graphListsTeam!==ofTeam))wait=lateShow(()=>{if(version===graphRequest)draw(html`<p class="pager-loading" role="status">Loading…</p>`,'loading')});
 if(q){const kind={orgs:'org',projects:'project'}[graphNow()]||'person',key='gsearch:'+kind+q,load=cursor=>request('api/graph?q='+encodeURIComponent(q)+'&cursor='+encodeURIComponent(cursor)+'&kind='+kind+'&turn='+PAL_PAGE+'g.'+ ++graphAsked).then(r=>({items:r.found,next:r.next})),
  p=pager(key,cursor=>load(cursor).catch(e=>{if(e.status===409&&$('#people-query').value.trim()===q)return load(cursor);throw e}),null,  /* stopped as typed over, then typed again */
   all=>orEmpty(html`${[[GRAPH_SUBS[graphNodePane(kind+':')],n=>n.kind===kind],['Elsewhere in your Graph',n=>n.kind!==kind]].map(([title,of])=>{const l=all.filter(of);return l.length?html`<div class="section-head"><h2>${t(title)}</h2></div><div class="graph-list">${l.map(graphItem)}</div>`:''})}`));
  graphStash(view);if(!p.items.length&&p.next!=null){const stop=view.dataset.mode!=='search'||!view.querySelector('.graph-found')?lateShow(()=>{if(version===graphRequest)draw(html`<p class="pager-loading" role="status">Searching…</p>`,'search')}):null;await pagerMore(key);stop?.()}
  if(version!==graphRequest||$('#people-query').value.trim()!==q)return;  /* a late answer to an older search changes nothing */
  if(p.failed&&!p.items.length)throw new Error('Couldn’t search. Try again.');
  const ask=describeRow(q,p.items);draw(p.items.length?html`${ask}<div class="graph-found">${pagerSlot(key)}</div>`:ask?html`${ask}${describeMiss?.q===q?'':html`<p class="graph-note muted graph-found">Nothing found by that name.</p>`}`:html`<div class="empty all-clear graph-found"><img class="sticker" src="brand/thinking.webp" alt=""><div><strong>Nothing found.</strong>Try another name.</div></div>`,'search');pagerMount(view);if(describeWant===q){describeWant='';if(ask)describeRun(q)}return}
 const forTeam=graphTeam;const lists=graphPane!=='projects';let g=await cachedGet(ofTeam?teamPath(lists):lists?'api/graph?part=lists':'api/graph',graphFresh,true,!quiet);graphSharing=g.sharing||graphSharing;graphTeammates=g.teammates||graphTeammates;if(g.team&&!teamOn())g=await request('api/graph');
 if(forTeam!==graphTeam)return;  // Mine or Team changed while this loaded: the newer load draws
 if(!g.team){graphContactsIn=g.contacts_in||[];graphPart=lists;
  // People and Organizations come without the boards: Projects shows those of its last answer until its own is in
  if(g.boards)graphRest={boards:g.boards,board_suggestions:g.board_suggestions,project_names:g.project_names,person_names:g.person_names};else if(graphRest)g={...g,...graphRest};else graphBoards=g.board_list||[]}
 else{graphPart=lists;if(g.boards)graphTeamRest={boards:g.boards,projects:g.projects};else if(graphTeamRest)g={...g,...graphTeamRest};else graphBoards=[]}
 const team=!!g.team&&ofTeam;const start=team?shareNote(g.sharing):'';
 if(!team){graphOwners=g.owners||[];graphLastImport=g.last_import||null;graphFields=g.crm_fields||[];graphTags=g.tags||[];graphCountries=g.org_countries||[];graphDescribes=!!g.describe;if(g.currency)graphCurrency=g.currency;graphToday=g.updated_today||null;tagsPaint()}
 const back=graphScroll;  /* back from a person: a quiet refresh that wins the race restores it too */const lc=!team&&g.list_counts||Object.fromEntries(['people','quiet','new','orgs','warmup','projects','projects_done'].map(k=>[k,(g[k]||[]).length]));graphLocal=!team&&g.list_counts?null:g;  /* the team's lists come whole */
 const had=quiet&&new Map([...pagers].filter(([k,p])=>k.startsWith('graph:')&&p.items.length).map(([k,p])=>[k,p.items.length]));
 if(team||graphListsTeam||JSON.stringify(lc)!==JSON.stringify(graphLists)||!g.list_counts){pagerDrop('graph');graphLists=lc}graphListsTeam=team;
 const panes=team?[{id:'people',label:'People',html:html`${start}${graphTabs('people')||html`<div class="empty all-clear"><img class="sticker" src="brand/thinking.webp" alt=""><div><strong>Nothing from the team yet.</strong></div></div>`}`},
  {id:'projects',label:'Projects',html:graphPart&&!g.boards?html`<p class="pager-loading" role="status">Loading…</p>`:projectsPane(g)},
  {id:'orgs',label:'Organizations',html:graphTabs('orgs')||graphEmpty('orgs',true)},
  ...(g.held?.length||graphPane==='held'?[{id:'held',label:'Held back',html:heldPane(g.held)}]:[])].filter(p=>p.html)
 :[{id:'people',label:'People',html:waitTop(g,html`${todayLine('people')}${sameList(g.same_person)}${graphTabs('people')||graphEmpty('people',false,g.read)}${hiddenSenders(g.hidden_senders)}`)},
  {id:'projects',label:'Projects',html:graphPart&&!g.boards?html`<p class="pager-loading" role="status">Loading…</p>`:(h=>h&&waitTop(g,html`${todayLine('projects')}${h}`))(projectsPane(g))},
  {id:'orgs',label:'Organizations',html:waitTop(g,html`${todayLine('orgs')}${orgDoubles(g.org_doubles)}${graphTabs('orgs')||graphEmpty('orgs')}`)}].filter(p=>p.html);
 if(!team&&graphPart)graphMineBoards=null;
 const current=(panes.find(p=>p.id===graphPane)||panes.find(p=>p.id==='people')||panes[0])?.id;graphCountsSet(g.counts);if(version===graphRequest){graphShown=current||'';graphHashSync();graphSubSync()}
 // A refresh that starts the lists over loads as many rows as were there before it draws, so the page keeps its height
 if(had)for(const [k,n] of had){const p=pagers.get(k);if(!p||p.items.length||p.busy)continue;for(let i=0;i<10&&p.items.length<n&&p.next!=null&&!p.failed;i++){p.pending=pagerLoad(k,p,false);await p.pending}}
 if(version!==graphRequest)return;
 wait?.();draw((panes.length?html`${panes.map(p=>html`<div class="sub-pane" role="tabpanel" data-graph-panel="${p.id}"${p.id===current?'':html` hidden`}>${p.html}</div>`)}`:'')
  ||html`<div class="empty all-clear"><img class="sticker" src="brand/thinking.webp" alt=""><div><strong>Nothing mapped yet.</strong>People appear as messages and meetings come in.</div></div>`);
 if(version===graphRequest&&!team&&!graphPart&&graphBoards.length&&!graphBoards.some(b=>'follow_ups'in b))fuLoad(version);
 if(version===graphRequest){graphAt=Date.now();pagerMount(view);if(back!=null&&version===graphRequest){graphScroll=null;if(!$('#people').hidden){pageMarks();scrollTo(0,back)}}}if(!quiet)notice('');if(!team)teamAhead()}catch(e){errCaught(e);wait?.();if(version===graphRequest&&!node&&view.dataset.mode==='loading')view.replaceChildren();if(version===graphRequest&&(!quiet||!oldHtml)){notice(e.message,true);if(graphPart)view.querySelector('.pager-loading')?.replaceChildren(e.message)}}}
// The Graph's own page marks (pageMarks, shell-core.js): a board, a note's trail, and back links that replace the head.
PAGE_MARKS.push(['m-board','#people:not([hidden]) .sub-pane:not([hidden]) .proj-board:not([hidden])'],['m-note-trail','#people:not([hidden]) .note-crumbs'],
 ['m-person-trail','#people:not([hidden]) .person-crumbs>a']);pageMarksWatch();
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
const deltaHeld=new Map();  // deltaNow (shell-network.js): when each came in, for those a press may show at once (cachedGet)
const deltaCopy=out=>{const v=JSON.parse(JSON.stringify(out));delete v._token;return v};
async function deltaGet(path,opt){const held=deltaHeld.get(path);
 let out=await request(held?path+(path.includes('?')?'&':'?')+'since='+encodeURIComponent(held._token):path,opt);
 if(out._since)out=deltaJoin(held,out)||await request(path,opt);
 if(out._token){deltaHeld.set(path,out);deltaNow.set(path,Date.now())}else{deltaHeld.delete(path);deltaNow.delete(path)}
 return deltaCopy(out)}
// A link to another pane that is drawn (#graph=projects just followed, its hashchange still to come) is left for
// openTabLink: a redraw that started before it never puts the old pane back in the address. A pane the owner
// switches to (switched) always goes in, so a reload opens it
function graphHashSync(switched){if($('#people').hidden||graphNode||!graphShown)return;const h=location.hash;if(h&&!/^#(graph|people)(=[a-z]+)?$/.test(h))return;const to=/^#graph=([a-z]+)$/.exec(h)?.[1];if(!switched&&to&&to!==graphShown&&graphPaneOk(to)&&$('#people-view').querySelector(`[data-graph-panel="${to}"]`))return;const want='#graph='+graphShown;if(h!==want)history.replaceState(null,'',location.pathname+location.search+want)}
