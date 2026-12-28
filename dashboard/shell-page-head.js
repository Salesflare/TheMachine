// The Routines page loads when first needed (routines-page.js, dashboard_parts.LAZY): it draws once its part is in.
const routinesView=force=>lazyRun('routines',()=>routinesLoad(force));
// A to-do a routine made says "From your routine X" (todos-cards.js routineSource), X a link to #routines/<id>: the
// Routines page with that routine in view (routines-page.js rtReveal).
let rtWant='',rtWantWhen;  // rtWantWhen: with its Change when open (#routines/<id>/when)
function openRoutineLink(){const m=/^#routines\/([a-f0-9]{32})(\/when)?$/.exec(location.hash);if(!m)return false;
 history.replaceState(null,'',location.pathname+location.search+'#routines');rtWant=m[1];rtWantWhen=m[2];if($('#routines').hidden)showTab('routines');else routinesView();return true}
document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#routines/"]');if(!a||e.ctrlKey||e.metaKey||e.shiftKey||e.defaultPrevented)return;
 e.preventDefault();history.replaceState(null,'',location.pathname+location.search+a.getAttribute('href'));openRoutineLink()});
// Pages (the living_pages experiment, pages.js): the list, or the page in the address (#pages/<number>), drawn once its
// part and the Graph's (times and sources) are in. Pages tapped in the sidebar goes back to the list.
function pagesView(tapped){if(tapped)history.replaceState(null,'','#pages');
 lazyRun('pages',()=>pagesDraw())}
addEventListener('hashchange',()=>{if(!$('#pages').hidden&&/^#pages\b/.test(location.hash))pagesView()});
// The Inbox tapped loads anew; opened by Back or a link it is as it was left (inbox-fresh.js ibFreshStart).
// A tab tapped whose views are a part not in yet (Learning, Connections) asks for it now: the page's own fetching of the
// parts goes one at a time after a few quiet seconds each, and Connections waited its turn, its cards missing meanwhile.
// The part draws itself once in (learning-missed.js, connections-cards.js).
$('nav').addEventListener('click',e=>{const t=e.target.closest('button')?.dataset.tab;if(t==='routines')routinesView();if(t==='pages')pagesView(e.isTrusted);if(t==='conversations')lazyRun('inbox',()=>inboxView(e.isTrusted));if(t==='feedback')lazyRun('learning',()=>{});if(t==='health')lazyRun('connections',()=>{});
 if(t==='calendar')lazyRun('calendar',()=>{if(!calRouting&&(e.isTrusted||!/^#calendar\?/.test(location.hash))){calSetAll(calDay(0));calFrom=calDay(0);calTo=calDay(7);calMoreFailed={};calUp=false;calPush(true);scrollTo({top:0})}calendarView(true)});
 else if(t&&/^#calendar\?/.test(location.hash))history.replaceState(null,'',location.pathname+location.search)});
DESK.addEventListener?.('change',()=>{if(!$('#calendar').hidden&&lazyIn('calendar')){calPush(true);calShowNow()}});
// Meeting apps with notes and transcripts: block id, API key, name (and its link's); their blocks (calNotesShow fills).
// CAL_OURS: The Machine's own notes, with context (machine/briefings/writer.py), next to the owner's and the apps', Notes only
const CAL_APPS=[['zoom','zoom','Zoom'],['meet','google_meet','Google Meet','Google Docs'],['teams','teams','Teams'],['granola','granola','Granola'],['fireflies','fireflies','Fireflies'],['notion','notion','Notion']],CAL_OURS=['machine','machine'];
for(const f of['notes','tr'])for(const[k,,n,o=n]of f==='tr'?CAL_APPS:[...CAL_APPS,CAL_OURS]){const i='cal-v-'+f+'-'+k;$('#cal-v-'+f+'-in').querySelector('.cal-v-nact').insertAdjacentHTML('beforebegin',
 `<div id="${i}" class="cal-v-src" hidden><div class="cal-v-nh"><span class="cal-v-from">${esc(n?t('From {}',n):t('The Machine, with context'))}</span><a id="${i}-open" class="cal-v-mail" hidden>${n?esc(t('Open in {} ↗',o)):''}</a></div><div id="${i}-body" class="cal-v-nb"></div><button type="button" id="${i}-more" class="cal-v-more" hidden>${esc(t('Show all'))}</button></div>`)}
addEventListener('hashchange',()=>{if(lazyIn('calendar')&&calReturn&&!/^#chat=/.test(location.hash)&&!chatId){calReturn=false;showTab('calendar')}});
// A title over the main area on a computer: the tagline on To-dos, else the tab's name
// Help's link under its chat (help-panel.js): the help article for what's on screen (themachine.computer/help, the articles in docs/help/)
const HELP='https://themachine.computer/help/',HELP_FOR={account:'plans-and-billing',inbox:'cards',conversations:'inbox',calendar:'calendar',routines:'routines',pages:'pages',events:'dashboard',people:'graph',fleet:'fleet',feedback:'dashboard',health:'connections',general:'settings',notify:'notifications',recap:'weekly-recap',security:'security-levels',writing:'writing',skills:'skills',apps:'ai-connections',model:'model'};
const GRAPH_HELP={people:'people',orgs:'organizations',projects:'projects'};  // the Graph's Help link: the page of the list it shows
function helpLink(tab=[...document.querySelectorAll('main>section')].find(x=>!x.hidden)?.id||'inbox'){const a=$('#help-link'),slug=(tab==='people'&&GRAPH_HELP[graphShown])||HELP_FOR[tab==='settings'?settingsNow:tab==='feedback'&&learnPane==='skills'?'skills':tab]||'';if(a&&a.href!==HELP+slug){a.href=HELP+slug;a.textContent=t(slug?'Help for this page':'All help pages')}}
const PAGE_TITLES={conversations:'Inbox',calendar:'Calendar',routines:'Routines',pages:'Pages',events:'Messages',people:'Graph',fleet:'Fleet',feedback:'Learning',health:'Connections',settings:'Settings',recap:'Your week'};
// The Graph's title is the pane on screen, with Graph as a quiet crumb and the same count as its row in the sidebar
// A page's section, as its breadcrumb says: an organization opened from a project is under Organizations
const graphNodePane=id=>id==='me'?'people':/^(team:)?org:/.test(id)?'orgs':/^(team:)?project:/.test(id)?'projects':/^note:/.test(id)?'':'people';  /* team:…: a record only teammates have */
function graphHead(){if(/^promise:/.test(graphDrawn||''))return html`<div><p class="page-crumb">Graph</p><h2 class="page-title">Promise</h2></div>`;const now=graphNow(),name=GRAPH_SUBS[graphDrawn?graphNodePane(graphDrawn):now];if(!name)return html`<h2 class="page-title">Graph</h2>`;const c=graphCounts||{},n={people:c.person,orgs:c.org,projects:c.project}[now];
 const words={people:['{} person','{} people'],orgs:['{} organization','{} organizations'],projects:['{} open project','{} open projects']}[now];
 const mode=now==='projects'&&!graphDrawn&&graphBoards.length?html`<div class="view-mode" role="group" aria-label="View">${[['list','List'],['board','Board']].map(([v,t])=>html`<button type="button" data-proj-view="${v}" aria-pressed="${projView()===v}">${t}</button>`)}</div>`:'';
 const team=!graphDrawn&&['people','orgs','projects'].includes(now)&&teamOn()?html`<div class="view-mode" role="group" aria-label="Whose">${[['mine','Mine'],['team','Team']].map(([v,t])=>html`<button type="button" data-graph-team="${v}" aria-pressed="${(v==='team')===graphTeam}">${t}</button>`)}</div>`:'';
 const made={people:['person','New person'],orgs:['org','New organization'],projects:['project','New project']}[now];  /* a board has its own + New project */
 const add=made&&!graphDrawn&&!(now==='projects'&&projView()==='board')?html`<button type="button" class="ghost head-new" data-graph-new="${made[0]}">+ ${t(made[1])}</button>`:'';
 return html`<div><p class="page-crumb">Graph</p><h2 class="page-title">${name}</h2>${n&&!graphDrawn&&words?html`<p class="page-sub">${t(words,n)}</p>`:''}</div>${team||mode||add?html`<div class="head-modes">${team}${mode}${add}</div>`:''}`}
// The browser tab's title follows the page: the card in a chat, the person or pane on the Graph, else the tab's name
function docTitle(tab=[...document.querySelectorAll('main>section')].find(x=>!x.hidden)?.id||'inbox'){
 const node=tab==='people'&&graphNode?document.querySelector('#people-view .graph-crumbs [aria-current]')?.textContent:'',card=tab==='inbox'&&chatId?(state&&cardOf(chatId))?.title:'';
 const title='The Machine · '+(card||node||t(tab==='inbox'?'To-dos':tab==='people'?GRAPH_SUBS[graphNow()]||'Graph':PAGE_TITLES[tab]||'To-dos'));if(document.title!==title)document.title=title}
// The hello on a new owner's first views (Store.greeting): their first name, and who has waited longest on them, from
// their own Machine, linked to that to-do. Just the name while nothing is ready; gone after their first day or to-do.
function helloLine(g){const d=g?.line&&new Date(g.line.since);if(!d||isNaN(d))return '';const n=new Date(),p=g.line.person,
 days=Math.round((new Date(n.getFullYear(),n.getMonth(),n.getDate())-new Date(d.getFullYear(),d.getMonth(),d.getDate()))/864e5);
 return days<=0?t('{} has been waiting on your reply since earlier today.',p):days===1?t('{} has been waiting on your reply since yesterday.',p)
 :days<7?t('{} has been waiting on your reply since {}.',p,localeDate(d,DL,{weekday:'long'})):t('{} has been waiting on your reply for over a week.',p)}
function pageHead(){const h=$('#page-head'),tab=[...document.querySelectorAll('main>section')].find(x=>!x.hidden)?.id||'inbox';helpLink(tab);docTitle(tab);needsYouPlace();
 if(tab==='inbox'&&chatId){h.hidden=true;return}
 // Graph page marks hide the section head where the record's own back link takes its place.
 const busy=sideCounts.foryou>0,known=!!state.suggestions&&!(shownCached&&!busy);  // For you's own head says how many
 const g=tab==='inbox'&&state.greeting,hi=g?.name?self.holidayHi?.(g.name)||t('Hi {}',g.name):'',line=g?helloLine(g):'';
 const clear=tab==='inbox'&&!!$('#inbox:not(.mail-first) #suggestions>.all-clear');  // nothing open: the big robot below has the line, the page its name
 const head=tab==='inbox'?html`<img class="page-avatar" src="brand/avatar.png" data-blink="brand/avatar-blink.png" alt="" width="40" height="40"><div class="ph-say"><h2 class="page-title">${hi||(clear?t('To-dos'):$('#tagline').textContent)}</h2>${line?html`<p class="page-hello"><a href="#card=${g.line.card}">${line}</a></p>`:''}</div><div class="head-line" id="head-line"><div class="head-check" id="head-check"></div><p id="head-said" role="status"></p></div><div class="head-panel" id="head-panel" hidden></div>`:tab==='people'?(()=>{try{return graphHead()}catch{return html`<h2 class="page-title">Graph</h2>`}})():tab==='calendar'&&lazyIn('calendar')?calHead():tab==='pages'&&lazyIn('pages')?pagesHead():tab==='events'?html`<div><h2 class="page-title">${t('Messages')}</h2><p class="page-sub">${t('Everything I read, found by meaning or by words.')}</p></div>`:html`<h2 class="page-title">${PAGE_TITLES[tab]||''}</h2>`;
 h.classList.toggle('greet',tab==='inbox');h.classList.toggle('hello',!!(hi||line));h.classList.toggle('busy',tab==='inbox'&&busy);h.classList.toggle('clear',clear);
 // Compared as drawn: a mascot mid-blink or a counter going up is the same head, and a rebuild would cut it short
 if(h.drawn!==head.s){setHTML(h,head);h.drawn=head.s}h.hidden=false;if(tab==='inbox'){checkSlot();self.tallySync?.()}
 // The loading outline held the head's height from last time (shell-main.html) until the Machine's answer; the head that
 // answer first draws is the one kept for next time (one layout read per load; a head that grows later doesn't count)
 if(tab!=='inbox'||known)h.style.removeProperty('min-height');
 if(tab==='inbox'&&known&&!shownCached&&!headShaped){headShaped=true;try{localStorage.setItem('skeleton-head',Math.round(h.getBoundingClientRect().height)+':'+skeletonBand()+':'+(h.classList.contains('hello')?1:0))}catch{}}}
let headShaped=false;
{const o=new MutationObserver(()=>graphSubSync());document.querySelectorAll('main>section').forEach(x=>o.observe(x,{attributes:true,attributeFilter:['hidden']}));o.observe($('#tagline'),{childList:true,characterData:true,subtree:true})}
$('#suggestions').oninput=e=>{if(e.target.tagName==='TEXTAREA')e.target.classList.toggle('filled',!!e.target.value)};
// A to-do leaving the list (Mark done, Not needed, Snooze; or sent, once the Machine says so) goes smoothly: it fades
// where it was (a mint tick pops on it first when done), then the ones under it slide up into its place, in about half a
// second all told, so nothing jumps. leaveFlip(go, done): the list's places are read before go() changes it and after; what
// moved slides from where it was, and a to-do that went is drawn once more where it was (a copy just before the list:
// its redraws leave it alone, and the to-dos sliding up pass over it), as it fades.
// With reduced motion, or the page out of sight, go() just runs. listDraw: render's drawing of the list, which does
// this for a to-do whose send just landed (sentWatch, todos-list.js), and only for that one (only): a to-do that a folded
// section or a filter takes off the page isn't done, so it goes without a fade or a tick.
function leaveFlip(go,done,only){const box=$('#suggestions');if(!box||document.hidden||matchMedia('(prefers-reduced-motion: reduce)').matches)return go();
 const vh=innerHeight,before=new Map();
 for(const n of box.querySelectorAll('article[id],.section-head[id],summary[id]')){const r=n.getBoundingClientRect();if(r.height&&r.bottom>-vh&&r.top<2*vh)before.set(n.id,{n,r})}
 go();if(!before.size)return;const ease='cubic-bezier(.2,.8,.2,1)',wait=done?230:90;let ghosts=0;
 for(const[id,{n,r}]of before){const now=document.getElementById(id),shown=now&&box.contains(now)&&now.getClientRects().length;
  if(shown){const dy=r.top-now.getBoundingClientRect().top;if(Math.abs(dy)>1)slideHeld(now.animate([{transform:`translateY(${dy}px)`},{transform:'none'}],{duration:280,delay:wait,easing:ease,fill:'backwards'}));continue}
  if(n.tagName!=='ARTICLE'||only&&!only.includes(id)||ghosts++>2||r.bottom<0||r.top>vh)continue;
  const g=n.cloneNode(true);for(const x of[g,...g.querySelectorAll('[id]')])x.removeAttribute('id');g.inert=true;g.classList.add('leave-ghost');if(done)g.append(make('i',{class:'leave-tick'}));
  Object.assign(g.style,{display:'',position:'fixed',left:r.left+'px',top:r.top+'px',width:r.width+'px',height:r.height+'px',margin:'0',pointerEvents:'none'});
  box.before(g);g.animate([{opacity:1},{opacity:1,offset:done?.6:.1},{opacity:0,transform:'translateY(-6px)',scale:.97}],{duration:done?340:180,easing:'ease-out'}).finished.catch(()=>{}).then(()=>g.remove())}}
const listDraw=(box,h,again)=>{const draw=()=>{const r=drawKept(box,h,again);listWait();return r},left=[...sentWatch.keys()].filter(id=>{const s=cardOf(id);return !s||closed(s)||s.status==='snoozed'}).map(id=>'task-'+id);
 return left.length?leaveFlip(draw,true,left):draw()};
// Mark done, Not needed and Snooze answer at once: the to-do leaves the list in this frame (leaveFlip), its message (with Undo)
// shows, and the save goes behind it. A refusal puts the to-do back as it was, with the error. Undo tapped before the
// save landed waits for it, then undoes. Only while the Machine is reachable: a change that has to wait offline shows
// on the to-do instead (decideOrWait). said: the message at once, or, called with the answer, once it landed (Snooze
// says when it comes back, which a preset only knows then).
const atOnceSaving=new Map();
const todoDecisionStatus={complete:'completed',reject:'rejected',snooze:'snoozed',accept:'accepted'};
const atOnceOK=id=>!atOnceSaving.has(id)&&state.suggestions.some(s=>s.id===id&&!closed(s))&&!outbox.items.length&&navigator.onLine!==false&&!(netDown&&!csrfLive);
async function decideAtOnce(id,step,said){const s=cardOf(id),before={status:s.status,closed_at:s.closed_at,snoozed_until:s.snoozed_until};let landed=false,end,saved;
 // The card goes and the toast shows in this frame; the lists redraw just after it is painted (a long list takes a moment)
 const cards=()=>document.querySelectorAll(`#suggestions article#task-${CSS.escape(id)}`),back=()=>{Object.assign(s,before);localEdits++;for(const n of cards())n.style.display='';focusKept(render)};
 sentWatch.delete(id);  // closed by hand: no "Sent. Moved to Done." over this toast
 atOnceSaving.set(id,new Promise(r=>end=r));
 s.status=todoDecisionStatus[step.choice];if(step.choice==='snooze')s.snoozed_until=step.snoozed_until||s.snoozed_until||null;else s.closed_at=new Date().toISOString();
 if(step.choice==='complete')self.tallyMark?.(cards()[0]);
 localEdits++;leaveFlip(()=>{for(const n of cards())n.style.display='none'},step.choice==='complete');if(typeof said==='string')toast(said,false,id);
 const going=decideOrWait(id,[{...step,decision_id:crypto.randomUUID()}],step.choice);requestAnimationFrame(()=>setTimeout(()=>focusKept(render)));
 try{saved=await going;landed=!saved?.waiting;if(!landed){if(typeof said==='string')$('#toast').classList.remove('show');back();return saved}}
 catch(err){back();refresh().catch(()=>{});throw err}
 finally{atOnceSaving.delete(id);end(landed)}
 if(typeof said==='function')said(saved);
 await refresh();return saved}
// Do it on a to-do that waits for it (no note being typed for it): it shows as being prepared, with its toast, in the
// frame after the click (the to-dos only; the rest of the page follows once the Machine has it). Should the Machine not
// take it, it goes back as it was and the error shows.
// A to-do with a Do it that is open or under the pointer (now), or on screen: the Machine reads what it needs ahead
// (machine/app/prep_context.py), once in ten minutes each. Quiet: a failure only means it is read at the press.
const readied=new Map(),readyUp=(ids,opened)=>{const at=Date.now(),go=ids.filter(id=>id&&!(at-(readied.get(id+opened)||0)<6e5)).slice(0,3);if(!go.length||document.hidden)return;
 for(const id of go)readied.set(id+opened,at);sharePost('todo_ready',{ids:go,opened}).catch(()=>{})};
for(const ev of ['pointerover','focusin','touchstart'])document.addEventListener(ev,e=>{const b=e.target.closest?.('[data-choice="accept"][data-id]');if(b)readyUp([b.dataset.id],true)},{passive:true});
const readyShown=()=>readyUp([...document.querySelectorAll('#suggestions [data-choice="accept"][data-id]')].slice(0,3).map(b=>b.dataset.id),false);
// Continue and Try again (retry) likewise: queued at once.
async function acceptAtOnce(id,feedback,choice='accept'){const s=cardOf(id),{status,preparation_status}=s,again=choice==='retry';
 s.status='accepted';if(again)s.preparation_status='queued';localEdits++;focusKept(()=>render('view'));toast(again?'Trying again.':todoSaid(choice));
 let saved;try{saved=await decidePost(id,{choice,feedback,decision_id:crypto.randomUUID()})}
 catch(err){Object.assign(s,{status,preparation_status});localEdits++;focusKept(render);refresh().catch(()=>{});throw err}
 if(/^(pe|ac|pr|in|sn)/.test(saved?.status))s.status=saved.status;localEdits++;focusKept(render);refresh().catch(()=>{});
 if(saved?.already)toast({done:'Already done. See the to-do.',closed:'Nothing is waiting to try again here.'}[saved.already]||'Already carrying on with it.');else if(saved?.held)toast(holdNote(saved.held))}
async function saveDecision(id,choice,feedback='',answer=false,prefix=''){
if(choice==='undo'&&atOnceSaving.has(id)&&!await atOnceSaving.get(id))return;  // the change it undoes never landed: nothing to undo
if(['complete','reject'].includes(choice)&&atOnceOK(id)){await decideAtOnce(id,{choice,feedback},todoSaid(choice));return}
if(choice==='accept'&&!changing.has(id)&&atOnceOK(id)&&cardOf(id).status==='pending'){await acceptAtOnce(id,feedback);return}
if(choice==='retry'&&atOnceOK(id)&&cardOf(id).preparation_status==='blocked'){await acceptAtOnce(id,feedback,choice);return}
let saved;try{const args={choice,feedback,decision_id:prefix+crypto.randomUUID()};saved=OUTBOX_CHOICES.includes(choice)?await decideOrWait(id,[args],choice):await decidePost(id,args)}
catch(err){refresh().catch(()=>{});throw err}  // the card may be stale: redraw it
// Offline: it waits on the device, so the editor closes
if(choice!=='undo')self.keptBoxGone?.('ask|'+id);
if(saved?.waiting){changing.delete(id);dismissing.delete(id);focusKept(render);return}
// Its new status shows with the toast, theirs from here on (early, Store._decide); the full status follows
changing.delete(id);const s=/^(pe|ac|pr|in|sn)/.test(saved?.status)&&cardOf(id);if(s)s.status=saved.status,s.early=0;
localEdits++;focusKept(render);refresh().catch(()=>{});
// Try again on a to-do that already carried on: say so.
if(saved?.already){toast({done:'Already done. See the to-do.',closed:'Nothing is waiting to try again here.'}[saved.already]||'Already carrying on with it.');return}
// A Change stays on the card (its "You asked" note has See in chat ›); the chat never opens by itself.
if(['complete','reject'].includes(choice))toast(todoSaid(choice,saved?.status),false,id);else toast(answer?'Thanks. I’ll carry on.':saved?.held?holdNote(saved.held):choice==='retry'?'Trying again.':todoSaid(choice));
}
document.addEventListener('click',e=>{for(const m of document.querySelectorAll('.more-actions[open]'))if(!m.contains(e.target)||e.target.closest('.more-menu button:not([data-mm-open],[data-mm-back])'))m.open=false});
document.addEventListener('click',e=>{const b=e.target.closest?.('[data-change-pill]');if(!b)return;
 const save=b.closest('.change-editor,dialog').querySelector('[data-choice="other"],#send-ask-save,[data-cr="ask-save"]');
 if(save.disabled)return;const box=save.parentElement.parentElement.querySelector('textarea');box.value=b.textContent;box.dispatchEvent(new Event('input',{bubbles:true}));save.click()});
$('#suggestions').onclick=async e=>{const b=e.target.closest('button');if(!b||b.dataset.browserFocus)return;const id=b.dataset.id;
if(b.dataset.useDraft){b.disabled=true;try{await fleetPost('revise_draft',{suggestion_id:id,revision:b.dataset.useDraft,alternative:b.dataset.alternative});await refresh();toast('Saved.')}catch(e){errCaught(e);toast(e.message,true)}finally{b.disabled=false}return}
if(b.dataset.tipDone){tipDone(b.dataset.tipDone);render();return}
if(b.dataset.ldExpand){const k=b.dataset.ldExpand;lookExpanded.has(k)?lookExpanded.delete(k):lookExpanded.add(k);render();return}
if(b.dataset.ldNot){lookNotDone(b);return}
if(['change','reject'].includes(b.dataset.choice))tipDone('change');if(b.dataset.smart)tipDone('send');
if(b.dataset.unmerge){b.disabled=true;try{await sharePost('undo_merge',{suggestion_id:id,approval_id:crypto.randomUUID()});toast('Undoing the merge…');await refresh()}catch(e){errCaught(e);toast(e.message,true)}finally{b.disabled=false}return}
if(b.dataset.smart){const a=taskActions(cardOf(id)).find(a=>a.revision===b.dataset.smart);if(!a){toast('That result changed. Use its current buttons.',true);return}if(SEND_KINDS.includes(a.kind)){if(b.dataset.sendAll)openSendAll(id);else openSend(id,b.dataset.smart);return}b.disabled=true;try{await sharePost('confirm_action',{suggestion_id:id,revision:b.dataset.smart,approval_id:crypto.randomUUID()});toast('I’ll prepare that next.');await refresh()}catch(e){errCaught(e);toast(e.message,true)}finally{b.disabled=false}return}
if(b.dataset.original||b.dataset.heldRead){openEmail(id,+b.dataset.heldRead).catch(e=>toast(e.message,true));return}
if(b.dataset.evidence){openEvent(b.dataset.evidence,'');return}
if(b.dataset.cardLearning){lazyRun('learning',()=>lazyRun('learnfacts',()=>learnedShow(Number(b.dataset.cardLearning))));return}
if(b.dataset.takeCare){const c=cardOf(b.dataset.takeCare);b.closest('details')?.removeAttribute('open');lazyOpen('care',()=>careOpen(c.title,c.scope==='personal'?'personal':'work'));return}
if(b.dataset.goalShow){lazyRun('learning',()=>lazyRun('goals',()=>goalOpen(b.dataset.goalShow)));return}
// Redo for this message: Ask for changes, with the ask already written (they can add to it before it goes)
if(b.dataset.heldRedo!=null){changing.add(id);dismissing.delete(id);render();const f=$('#feedback-'+id);if(f&&!f.value.trim()){f.value=b.dataset.heldRedo?t('Redo the draft for the new message from {}.',b.dataset.heldRedo):t('Redo the draft for the new message.');f.classList.add('filled')}f?.focus();return}
if(b.dataset.result){try{if(b.dataset.result==='copy')await copyResult(id);else await openResult(id,b.dataset.file?{name:b.dataset.fileName||'',path:b.dataset.file}:undefined)}catch(e){errCaught(e);toast(e.message,true)}return}
// A Fleet item among the to-dos (Share, Not now: data-choice too) is not a to-do: its own handler (fleetOn) answers it
if(!b.dataset.choice||b.closest('.fleet-card'))return;const choice=b.dataset.choice;
if(choice==='send'){openSend(id);return}
if(/^send-/.test(choice)){lazyRun('sendlater',()=>laterAct(choice,id));return}  // a scheduled message (todos-send-later.js)
if(choice==='pick'||choice==='ask-send'){lazyRun('ask',()=>askAct(b));return}  // a to-do's named questions (todos-ask.js)
if(choice==='change'||choice==='answer'){changing.add(id);dismissing.delete(id);render();$('#feedback-'+id)?.focus();return}
if(choice==='cancel-change'){changing.delete(id);render();return}
if(choice==='reject'){dismissing.add(id);changing.delete(id);render();return}
if(choice==='cancel-dismiss'){dismissing.delete(id);render();return}
if(choice==='dismiss-pick'){const on=b.getAttribute('aria-pressed')!=='true';for(const r of b.parentElement.children)r.setAttribute('aria-pressed','false');b.setAttribute('aria-pressed',String(on));return}
if(choice==='dismiss-typed'){const card=b.closest('.dismiss-editor'),why=[card?.querySelector('.reason[aria-pressed="true"]')?.dataset.reason,($('#dismiss-'+id)?.value||'').trim()].filter(Boolean).join(': ');
 b.disabled=true;const stop=lateShow(()=>{b.setAttribute('aria-busy','true');b.textContent='Saving…'});try{await saveDecision(id,'reject',why);dismissing.delete(id);focusKept(render)}catch(e){errCaught(e);toast(e.message,true)}finally{stop();b.disabled=false;b.removeAttribute('aria-busy');b.textContent='Confirm not needed'}return}
if(choice==='snooze'){openSnooze(id);return}
const feedback=$('#feedback-'+id)?.value||'';if(choice==='other'&&!feedback.trim()){$('#feedback-'+id)?.focus();toast(b.dataset.answer?'Type your answer first.':'Tell me what to change first.');return}
b.disabled=true;try{await saveDecision(id,choice,feedback,!!b.dataset.answer)}catch(e){errCaught(e);toast(e.message,true)}finally{b.disabled=false}};
