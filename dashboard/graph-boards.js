// A deal ends Won/Lost, other work Done (project_success.is_deal)
const dealBoard=b=>b?.projects?b.projects.some(x=>x.value!=null||x.close_date):!!b?.deal;
const isDeal=(p,b)=>(p.value!=null&&String(p.value).trim()!=='')||!!p.close_date||dealBoard(b);
const endWord=(outcome,deal)=>outcome==='lost'?t('Lost'):deal?t('Won'):t('Done');
const boardNow=()=>{const fb=graphBoards[0]&&!graphBoards[0].team&&crmF('projects').board;return (fb&&graphBoards.find(b=>String(b.id)===String(fb)))||graphBoards.find(b=>b.name===boardShown)||graphBoards[0]};
// A tile's meta line ends with whose project it is ("by Ada"), only on a board with more than one owner: never a bare name.
const tileBy=(b,p)=>{const o=p.owner_name;return o&&b.projects.some(x=>(x.owner_name||'')!==o)?t('by {}',o):''};
// A tile's name on its own board: without the board's name in front ("Listings: Acme" on Listings reads "Acme", also when
// it was cut short); its full name on hover and everywhere else.
// The same goes for a common head when the rest is its organization ("Sale: Acme" with Acme reads "Acme").
const sameOrg=(a,b)=>{const w=x=>String(x||'').toLowerCase().split(/[^\p{L}\p{N}]+/u).filter(Boolean),[x,y]=[w(a),w(b)].sort((i,j)=>i.length-j.length);
 return x.length>0&&x.every((v,i)=>v===y[i])};  /* "Solix Technologies" and "Solix Technologies, Inc." */
const tileName=(name,board,org)=>{const m=/^(.+?)\s*(?::|\s[-–—])\s+(\S.*)$/.exec(name||''),head=m?.[1].trim().toLowerCase(),bn=String(board||'').trim().toLowerCase();
 return m&&(bn&&head.length>=Math.min(bn.length,6)&&bn.startsWith(head)||sameOrg(m[2],org))?m[2]:name};
// A tile's top corner: how long since its latest message or meeting (a teammate's: its newest shared line), on every tile
// that has one.
const tileAge=p=>{const at=p.last_at||(p.team_only?p.line_at:''),s=sinceAt(at);if(!s)return '';const n=Math.max(0,Math.round((new Date(localDay(new Date())+'T12:00')-new Date(localDay(s.d)+'T12:00'))/864e5));
 return html`<span class="tile-age" title="${t('Last contact {}',sinceWhen(at))}">${n?n+'d':relativeFmt(DL).format(0,'day')}</span>`};
// The why line: when it moved, then why (the lane already says where to), three lines at most with all of it on hover.
const whyLine=(cls,when,what,by)=>when||what||by?html`<p class="tile-why${cls}"${what?html` title="${what}"`:''}>${when}${when&&what?' · ':''}${what}${(when||what)&&by?' · ':''}${by}</p>`:'';
const tileWhy=(p,by)=>{
 if(p.sort_failed)return whyLine(' failed','',p.sort_failed,by);
 if(p.sort_note)return whyLine('','',t('Not sorted: {}',p.sort_note),by);
 if(p.outcome)return whyLine(' '+p.outcome,p.at?shortDay(p.at):'',endWord(p.outcome,isDeal(p,boardNow()))+(p.reason?': '+p.reason:''),by);
 if(p.sorting)return whyLine(' sorting','',t('Sorting from its messages…'),by);const when=p.at?(p.event_id?html`<button type="button" class="link" data-quote-event="${p.event_id}" title="Read the message">${shortDay(p.at)}</button>`:shortDay(p.at)):'';
 return whyLine('',when,p.by==='owner'?t('Moved to {} by hand',p.stage):p.reason||'',by)};
const stuckDays=p=>p.stage!==boardSide()&&(p.no_reply_days||0)>=10?p.no_reply_days:0;
const boardSide=()=>(boardNow()?.stages||[]).find(s=>s.side)?.name;
// A teammate's project: what happened last, as on its owner's board. Its newest shared timeline line, else why it moved,
// else its stage and when (all of it what the Team Graph shares already).
const teamWhy=(p,by)=>{const line=p.line&&!(p.at&&String(p.at)>String(p.line_at||''))?p.line:'';  /* a move newer than its newest line says where it is now */
 const what=line||(p.by==='owner'?t('Moved to {} by hand',p.stage):p.reason||(p.at?t('Moved to {}',p.stage):'')),at=line?p.line_at:p.at;
 return whyLine('',what&&at?shortDay(at):'',what,by)};
// One tile for every board: the owner's own, and a shared board on a teammate's Machine (team_only: what the Team Graph
// shares of it, without the owner's menu, to-dos and follow-ups). Each line shows when it has something to say.
const tile=(p,b)=>{const stuck=stuckDays(p),own=!p.team_only,by=tileBy(b,p),name=tileName(p.name,b.name,p.org?.name);
 const org=p.org?.name&&!sameOrg(p.org.name,name)&&p.org.name.toLowerCase()!==p.name.toLowerCase()?html`<p class="tile-org">${p.org.node_id?orgLink({id:p.org.node_id,name:p.org.name}):p.org.name}</p>`:'';
 const menu=!own?'':html`<details class="tile-menu"><summary aria-label="More for ${p.name}" title="Edit or move">⋯</summary><div class="fact-menu-list" role="menu"><button type="button" role="menuitem" data-proj-edit="${p.id}">Edit</button>${p.outcome==='won'?'':html`<button type="button" role="menuitem" data-proj-outcome="won" data-proj-node="${p.id}">${endWord('won',isDeal(p,b))}</button>`}${p.outcome==='lost'||!isDeal(p,b)?'':html`<button type="button" role="menuitem" data-proj-outcome="lost" data-proj-node="${p.id}">Lost</button>`}<button type="button" role="menuitem" data-proj-archive="${p.id}">Archive</button><button type="button" role="menuitem" data-fu-open="${p.id}">Follow-ups…</button><hr><p>Move to</p>${b.stages.map(s=>html`<button type="button" role="menuitem" data-stage-to="${s.name}" data-stage-node="${p.id}"${s.name===p.stage?html` aria-current="true" disabled`:''}>${s.name}</button>`)}</div></details>`;
 return html`<article class="tile${own?'':html` team${p.yours?html` yours`:''}`}" data-node="${p.id}" data-stage="${p.stage}"${own?html` draggable="true"`:''} tabindex="0" aria-label="${p.name}, ${p.stage}"><div class="tile-row">${orgPic({name:p.org?.name||name,profile:{logo:p.org?.logo}})}${p.held?html`<span class="tile-held" title="${t('Stays with you: kept private, or a personal conversation is on it.')}" aria-label="${t('Stays with you')}">${LOCK}</span>`:''}<span class="tile-name" title="${p.name}">${name.split(/(?<=[a-z])(?=[A-Z])/).map((x,i)=>i?html`<wbr>${x}`:x)}</span>${todayMark({updated_at:graphToday?.projects?.ids?.includes(p.id)})}${tileAge(p)}${menu}</div>${org}${p.value!=null||p.close_date?html`<p class="tile-val">${p.value!=null?html`<span title="Value">${money(p.value)}</span>`:''}${p.value!=null&&p.close_date?' · ':''}${p.close_date?html`<span title="Expected close">closes ${closeDay(p.close_date)}</span>`:''}</p>`:''}${p.next?html`<p class="tile-next">${p.next}</p>`:''}${b.team&&!p.mine?teamWhy(p,by):tileWhy(p,by)}${fuTile(p.follow_up)}${p.todos&&!(stuck&&p.card&&p.todos===1)?html`<p class="tile-todos">${p.todos===1?'1 to-do':p.todos+' to-dos'}</p>`:''}${stuck?html`<div class="tile-chips"><span class="chip">No reply in ${stuck} days</span>${p.card?html`<a class="tile-card" href="#card=${p.card.id}" title="${p.card.title}">To-do: ${p.card.title}</a>`:''}</div>`:''}${own&&p.same?html`<p class="tile-fu quiet">${t('Looks like the same as {}.',p.same.name)}<br>${['Merge','Keep both'].map((s,i)=>html`<button class="link" data-same="${1-i}" data-a="${p.id}" data-b="${p.same.id}">${t(s)}</button>`)}</p>`:''}</article>`};
const closeDay=v=>{const d=new Date(v+'T12:00');return isNaN(d)?v:localeDate(d,DL,{day:'numeric',month:'short',...(d.getFullYear()!==new Date().getFullYear()?{year:'numeric'}:{})})};
// Project values in the owner's currency (config "currency", EUR when not set): short on tiles, in full where there is room.
var graphCurrency='EUR';
const moneyFormat=(v,o)=>{try{return new Intl.NumberFormat(undefined,{style:'currency',currency:graphCurrency,...o}).format(v)}catch{return new Intl.NumberFormat(undefined,o).format(v)}};
const money=v=>moneyFormat(v,{notation:v>=10000?'compact':'standard',maximumFractionDigits:v>=10000?1:0});
const moneyFull=v=>moneyFormat(v,{maximumFractionDigits:0});
const LANE_ROWS=()=>matchMedia('(max-width:560px)').matches?6:8;
// A shared board (the Team view) shows Mine, Needs me or All: Mine is what this Machine's owner is on (a thread, owner,
// in their own Graph or a to-do of theirs), Needs me what waits on them (an open to-do, or a thread's newest message is to
// them). It opens on Mine when the board has some of theirs. Each stage shows the same cards and "Show N more" as the
// owner's own board.
let boardTeamPick=sideStore.get('board-team-pick')||'';
const teamPickOf=items=>{const v=boardTeamPick||(items.some(p=>p.yours)?'mine':'all');return v==='needs'||v==='mine'?v:'all'};
const teamPick=b=>teamPickOf(b.projects);
const teamHit=(p,v)=>v==='all'||(v==='mine'?p.yours:p.needs_you);
// One lane for every board. On a shared board, Mine or Needs me shows those (the rest after "Show N more"); All, and the
// owner's own board, keep the owner's order (newest move first). "N with no reply in 10+ days" on both; only the owner's
// own board filters by it and offers follow-ups.
const lane=(b,s,items,on)=>{const key=b.name+'|'+s.name,open=boardOpen.has(key),wide=s.side&&!matchMedia('(max-width:560px)').matches,stuck=items.filter(stuckDays).length;
 const v=b.team?teamPick(b):'all',hit=v==='all'?items:items.filter(p=>teamHit(p,v)),list=v==='all'||open?[...hit,...items.filter(p=>!hit.includes(p))]:hit;
 const shown=open||wide?list:list.slice(0,LANE_ROWS()),more=items.length-shown.length;
 const sum=!stuck?'':b.team?html`<p class="lane-sum">${stuck} with no reply in 10+ days</p>`:html`<p class="lane-sum"><button type="button" class="link" data-crm-waiting aria-pressed="${!!crmF('projects').waiting}" title="${crmF('projects').waiting?'Show all':'Show only these'}">${stuck} with no reply in 10+ days</button>${fuNudge(b,s)}</p>`;
 return html`<section class="lane${s.side?html` side`:''}${on?html` on`:''}" data-lane="${s.name}" aria-label="${s.name}"><div class="lane-h"><h4>${s.name}</h4><span>${v==='all'?items.length:`${hit.length}/${items.length}`}</span>${items.some(p=>p.value!=null)?html`<span class="lane-total" title="Total value">${money(items.reduce((t,p)=>t+(p.value||0),0))}</span>`:''}</div><div class="lane-top">${s.hint?html`<p class="lane-hint">${s.hint}</p>`:''}${sum}</div><div class="lane-body"><div class="tiles">${shown.length?shown.map(p=>tile(p,b)):more>0?'':html`<p class="lane-empty">Nothing here yet</p>`}</div>${more>0?html`<button type="button" class="lane-more" data-lane-more="${key}">Show ${more} more</button>`:''}${b.team||s.side?'':html`<button type="button" class="lane-add" data-proj-new data-proj-stage="${s.name}" aria-label="Add a project to ${s.name}">+ Add</button>`}</div></section>`};
// A new board looks through the history once: "Looking through your history…", then what it found (machine.graph.board_reviews.backfill_view)
// "N projects could belong here": Add or Leave out one, or tick some (or Select all) and do them at once. A project that bundles several
// counterparts says so and becomes one project per counterpart. The fold stays open (and in place) until nothing is left.
const fitsBulkText=(b,picked)=>{const n=picked.size;return n?[`Add ${n}`,`Leave out ${n}`]:['Add all','Leave out all']};
function fitsReview(b){const maybes=(b.maybes||[]).filter(m=>!fitsGoing.has(m.id));if(!maybes.length)return '';b={...b,maybes};const ids=new Set(b.maybes.map(m=>m.id)),picked=new Set([...(fitsPicked.get(b.id)||[])].filter(i=>ids.has(i)));fitsPicked.set(b.id,picked);
 const [add,skip]=fitsBulkText(b,picked),all=picked.size===b.maybes.length,n=b.maybes.length;
 return html`<details class="board-fits" data-fits-board="${b.id}"${fitsOpen.has(b.id)?html` open`:''}><summary><b>${n} project${n===1?'':'s'} could belong here</b> · Review</summary>${n>1?html`<div class="fits-bulk"><label class="fit-pick"><input type="checkbox" data-fit-all="${b.id}"${all?html` checked`:''} aria-label="Select all"><span>Select all</span></label><span class="fit-acts"><button type="button" class="ghost" data-fit-bulk="add" data-fit-board="${b.id}">${add}</button><button type="button" class="ghost" data-fit-bulk="skip" data-fit-board="${b.id}">${skip}</button></span></div>`:''}<ul>${b.maybes.map(m=>html`<li>${n>1?html`<label class="fit-pick"><input type="checkbox" data-fit-pick="${m.id}" data-fit-board="${b.id}"${picked.has(m.id)?html` checked`:''} aria-label="Select ${m.name}"></label>`:''}<span class="fit-text">${m.name}${m.split?html`<small>Splits into ${m.split} projects, one per counterpart</small>`:m.why?html`<small>${m.why}</small>`:''}</span><span class="fit-acts"><button type="button" class="ghost" data-fit-add="${m.id}" data-fit-board="${b.id}"${m.split?html` aria-label="Add as ${m.split} projects"`:''}>${m.split?`Add as ${m.split}`:'Add'}</button><button type="button" class="ghost" data-fit-skip="${m.id}" data-fit-board="${b.id}">Leave out</button></span></li>`)}</ul></details>`}
function fitsBulkSync(box){const b=+box.dataset.fitsBoard,picked=fitsPicked.get(b)||new Set(),boxes=[...box.querySelectorAll('[data-fit-pick]')],all=box.querySelector('[data-fit-all]');
 if(all){all.checked=boxes.length>0&&picked.size===boxes.length;all.indeterminate=picked.size>0&&picked.size<boxes.length}
 const [add,skip]=fitsBulkText(null,picked),bs=box.querySelectorAll('[data-fit-bulk]');if(bs.length){bs[0].textContent=add;bs[1].textContent=skip}}
// a half-ticked list keeps its "some" mark through any redraw of the view (indeterminate is no attribute, so html can't carry it)
new MutationObserver(()=>{for(const all of $('#people-view').querySelectorAll('.board-fits [data-fit-all]')){const n=fitsPicked.get(+all.dataset.fitAll)?.size||0;all.indeterminate=n>0&&!all.checked}}).observe($('#people-view'),{childList:true,subtree:true});
document.addEventListener('toggle',e=>{const d=e.target;if(d?.classList?.contains('board-fits')){const b=+d.dataset.fitsBoard;d.open?fitsOpen.add(b):fitsOpen.delete(b)}},true);
document.addEventListener('change',e=>{const c=e.target.closest?.('[data-fit-pick],[data-fit-all]'),box=c?.closest('.board-fits');if(!box)return;const b=+box.dataset.fitsBoard,picked=fitsPicked.get(b)||new Set();fitsPicked.set(b,picked);
 if(c.dataset.fitAll){for(const x of box.querySelectorAll('[data-fit-pick]')){x.checked=c.checked;c.checked?picked.add(x.dataset.fitPick):picked.delete(x.dataset.fitPick)}}else c.checked?picked.add(c.dataset.fitPick):picked.delete(c.dataset.fitPick);
 fitsBulkSync(box)});
// Add and Leave out answer at once: the rows leave the fold (fitsGoing) and the save goes behind them, then the overview
// reloads quietly. A refusal brings the rows back with the error.
async function fitsDecide(pressed,board,ids,add){fitsOpen.add(board);const b=graphBoards.find(x=>x.id===board),bulk=!!pressed.dataset.fitBulk;
 const redraw=()=>{const cur=document.querySelector(`#people-view .board-fits[data-fits-board="${board}"]`);if(!cur||!b)return;const h=fitsReview(b);if(!h){cur.hidden=true;return}const [next]=htmlNodes(h).children;cur.replaceWith(next);fitsBulkSync(next)};
 const picked=fitsPicked.get(board);if(picked)for(const i of ids)picked.delete(i);
 for(const i of ids)fitsGoing.add(i);redraw();
 let r;try{r=await graphPost('board_fit',ids.length===1&&!bulk?{board_id:board,node_id:ids[0],add}:{board_id:board,node_ids:ids,add})}
 catch(err){for(const i of ids)fitsGoing.delete(i);const cur=document.querySelector(`#people-view .board-fits[data-fits-board="${board}"]`);if(cur)cur.hidden=false;redraw();throw err}
 const n=r.projects||0,done=r.decided??1;
 toastFitUndo((add?(n>1?t('Added {} projects.',n):t(n===1?'Added to the board.':'Nothing new to add.')):done>1?t('Left out {}.',done):t('Left out.'))+(r.skipped?' '+t('{} could not be decided.',r.skipped):''),r.undo,board);
 graphMineBoards=null;const y=scrollY;people('',true).then(()=>scrollTo({top:y})).catch(errCaught).finally(()=>{for(const i of ids)fitsGoing.delete(i)})}
function toastFitUndo(text,token,board){toast(text);if(token){$('#toast').append(htmlNodes(html` <button type="button" data-fit-undo="${token}" data-fit-board="${board}">Undo</button>`));toastFor(10000)}}
// Share board… and Share with… on a thread: chosen teammates of the Work Fleet get it, sealed to their Machines only.
// Personal, other companies' accounts and automated mail never go, also on a shared board (shared_graph.Scope.granted).
let sp=null;
function spDraw(){const f=$('#share-people-form'),key=p=>p.fleet+'|'+p.member,team=sp.people||graphTeammates,names=team.filter(p=>sp.on.has(key(p))).map(p=>p.name);
 setHTML(f,html`<div class="snooze-heading"><h2 id="share-people-title">${sp.title}</h2><button type="button" data-sp-close aria-label="Close">×</button></div><fieldset class="sp-people"><legend>Who gets it</legend>${team.map(p=>html`<label><input type="checkbox" value="${key(p)}"${sp.on.has(key(p))?html` checked`:''}> ${p.name}</label>`)}</fieldset><p class="sp-line" role="status">${names.length?sp.line(namesLine(names),names.length>1):sp.was?'Nobody else. It goes back to Only you.':'Choose who gets it.'}</p><p class="fleet-fine">Encrypted for their Machines only. Taking someone off removes it from their Machine.</p><p class="ed-note warn" data-sp-error role="alert" hidden></p><div class="ed-actions"><span class="grow"></span><button type="button" class="ghost" data-sp-close>Cancel</button><button class="primary"${names.length||sp.was?'':html` disabled`}>${names.length||!sp.was?'Share':'Stop sharing'}</button></div>`)}
function spOpen(o){sp={...o,on:new Set(o.chosen.map(p=>p.fleet+'|'+p.member)),was:o.chosen.length>0};spDraw();const d=$('#share-people');if(!d.open)d.showModal();d.querySelector('.sp-people input')?.focus()}
function boardShareOpen(b){if(!b)return;const n=b.projects.filter(p=>p.visibility!=='only_you').length;
 spOpen({title:'Share '+b.name,action:'graph_board_share',args:{board_id:b.id},chosen:b.visibility==='people'?b.shared_with||[]:[],
  line:(who,many)=>many?t(['{} get {} project with its full timeline, deals too. Personal and other companies never go.','{} get these {} projects with their full timelines, deals too. Personal and other companies never go.'],who,n):t(['{} gets {} project with its full timeline, deals too. Personal and other companies never go.','{} gets these {} projects with their full timelines, deals too. Personal and other companies never go.'],who,n),
  done:(who)=>who?`Shared with ${who}.`:'Back to Only you. Taken back from their Machines.'})}
function threadShareOpen(eventId,people){spOpen({title:'Share this thread',action:'graph_thread_share',args:{event_id:Number(eventId)},
 chosen:graphTeammates.filter(p=>(people||[]).includes(p.name)),line:(who,many)=>many?t('{} get this thread, also if it is sensitive. Personal never goes.',who):t('{} gets this thread, also if it is sensitive. Personal never goes.',who),
 done:(who)=>who?`Shared with ${who}.`:'Taken back from their Machines.'})}
$('#share-people-form').addEventListener('change',e=>{const i=e.target;if(!sp||i.type!=='checkbox')return;i.checked?sp.on.add(i.value):sp.on.delete(i.value);spDraw();$('#share-people-form').querySelector(`input[value="${CSS.escape(i.value)}"]`)?.focus()});
$('#share-people-form').addEventListener('click',e=>{if(e.target.closest('[data-sp-close]'))$('#share-people').close()});
$('#share-people-form').addEventListener('submit',async e=>{e.preventDefault();if(!sp)return;const btn=e.submitter||$('#share-people-form button.primary'),err=$('#share-people-form [data-sp-error]');
 const chosen=[...sp.on].map(k=>{const [fleet,member]=k.split('|');return {fleet,member}}),who=namesLine((sp.people||graphTeammates).filter(p=>sp.on.has(p.fleet+'|'+p.member)).map(p=>p.name)),after=sp.after,done=sp.done;btn.disabled=true;
 try{await graphPost(sp.action,{...sp.args,people:chosen});const msg=done(who);$('#share-people').close();toast(msg);await (after?after():people(graphNode,true))}catch(x){errCaught(x);err.textContent=x.message;err.hidden=false}finally{btn.disabled=false}});
$('#share-people').addEventListener('close',()=>{sp=null});
const backfillNote=f=>f.state==='running'?html`<span class="backfill-run">Looking through your history…</span>`:f.added?`${f.added} added from your history${f.review?` · ${f.review} to review`:''}`:f.review?`${f.review} from your history to review`:'Nothing more in your history';
// A board's stage filter: the stages it shows, kept per board on this device; none picked shows them all.
const boardStagesAll=()=>{try{return JSON.parse(sideStore.get('board-stages')||'{}')||{}}catch{return{}}};
const boardStagesOf=b=>{const p=boardStagesAll()[b.name];return Array.isArray(p)&&p.some(n=>b.stages.some(s=>s.name===n))?p:null};
function boardStagesSet(name,list){const all=boardStagesAll();if(list?.length)all[name]=list;else delete all[name];sideStore.set('board-stages',JSON.stringify(all));boardRedraw()}
function boardFilterOpen(){const b=boardNow();if(!b)return;const pick=boardStagesOf(b);crm={mode:'board-stages',board:b.name};
 setHTML($('#crm-form'),html`${crmHead('Stages to show')}<fieldset class="board-stage-pick" aria-label="Stages of ${b.name}">${b.stages.map(s=>html`<label class="ed-check"><input type="checkbox" name="stage" value="${s.name}"${!pick||pick.includes(s.name)?html` checked`:''}> ${s.side?'Stalled':s.name} <span class="muted">${b.projects.filter(p=>p.stage===s.name).length}</span></label>`)}</fieldset>${crmFoot('Show',html`<button type="button" class="ghost" data-crm-clear-all>Show all</button>`)}`);crmShow()}
document.addEventListener('click',e=>{if(e.target.closest('[data-board-filter]')){e.preventDefault();return boardFilterOpen()}if(e.target.closest('[data-board-filter-clear]')){e.preventDefault();const b=boardNow();if(!b)return;const all=boardStagesAll();delete all[b.name];sideStore.set('board-stages',JSON.stringify(all));crmSet('projects',{})}});  /* both: the filters and the stages; crmSet draws the List and the Board */
// The Board shows the List's filters (crmF('projects'), one set for both). On the Mine tab the Machine says which
// projects they keep (api/graph/list?ids=1, the List's own query), a Board filter picks the board and a Stage filter its
// column; on the Team tab they go by who shared it and its state, with Mine, Needs me or All.
let boardIds={q:null,ids:null,seq:0};
function boardKeep(b){if(b.team){const f=teamFilters.projects||{};return f.by||f.state?p=>(!f.by||viaNames(p).includes(f.by))&&(!f.state||(p.state||'active')===f.state):null}
 const q=crmQuery('projects');if(!q)return null;if(boardIds.q===q&&boardIds.ids)return p=>boardIds.ids.has(p.id);
 if(boardIds.want!==q){const seq=++boardIds.seq;boardIds.want=q;request('api/graph/list?list=projects&ids=1'+q).then(r=>{if(seq!==boardIds.seq)return;boardIds={...boardIds,q,ids:new Set(r.ids||[])};boardRedraw()},err=>{if(seq===boardIds.seq){boardIds.want=null;toast(err.message,true)}})}
 return boardIds.ids?p=>boardIds.ids.has(p.id):null}  /* the last answer until the new one is in */
const boardActive=(b,pick,stages)=>{const chips=orEmpty(html`${crmChips('projects')}${pick?html`<span class="chip">${t('Stages: {}',stages.map(s=>s.side?'Stalled':s.name).join(', '))}</span>`:''}`);
 return chips?html`<p class="graph-active board-active">${chips}<button type="button" class="link" data-board-filter-clear>Clear</button></p>`:''};
function boardView(){const b0=boardNow();if(!b0)return html`<div class="empty all-clear"><div><strong>No boards yet.</strong>Projects of one kind show here in stages, as your messages move them.</div></div>`;
 const keep=boardKeep(b0),b=keep?{...b0,projects:b0.projects.filter(keep)}:b0,fs=!b0.team&&crmF('projects').stage;
 const pick=boardStagesOf(b),picked=pick?b.stages.filter(s=>pick.includes(s.name)):b.stages,one=fs&&picked.filter(s=>s.name.toLowerCase()===String(fs).toLowerCase()),stages=one?.length?one:picked;
 const by=s=>b.projects.filter(p=>p.stage===s.name),main=stages.filter(s=>!s.side),hits=s=>b.team?by(s).filter(p=>teamHit(p,teamPick(b))).length:by(s).length,firstFull=(stages.find(hits)||stages.find(s=>by(s).length))?.name||stages[0].name;
 const on=stages.some(s=>s.name===boardStage[b.name])?boardStage[b.name]:firstFull;
 return html`<div class="board-head"><div><div class="board-name-row">${graphBoards.length>1?html`<select class="board-pick" aria-label="Board">${graphBoards.map(x=>html`<option${x.name===b.name?html` selected`:''}>${x.name}</option>`)}</select>`:''}<h3 class="board-title" title="${b.name}">${b.name}</h3>${b.team?'':html`<details class="board-menu"><summary aria-label="Board options" title="Board options">${DOTS}</summary><div class="fact-menu-list" role="menu"><button type="button" role="menuitem" data-board-edit="${b.id}">Edit board</button><button type="button" role="menuitem" data-fu-open="board:${b.id}">Follow-ups…</button>${graphTeammates.length?html`<button type="button" role="menuitem" data-board-share="${b.id}">Share board…</button>`:''}${b.default||graphBoards.length<2?'':html`<button type="button" role="menuitem" data-board-default="${b.id}">Open on this board</button>`}<button type="button" role="menuitem" data-board-new>New board</button></div></details>`}</div><p class="board-sub">${boardShare(b0)}${b0.projects.length} project${b0.projects.length===1?'':'s'}${b0.stuck?` · ${b0.stuck} waiting on a reply`:''}${b.sorting?` · sorting ${b.sorting}`:''}${b.team?'':fuBoardLine(b)}${b.team&&!b0.yours&&!b0.by?.length&&boardOwner(b)?' · '+t('Owner: {}',boardOwner(b)):''} · ${!b.team&&b.backfill?backfillNote(b.backfill):b.team?t('a check moves them as the team\'s messages come in'):t('a check moves them as your messages come in')}</p></div>${graphBoards.length>1?html`<div class="board-chips" role="group" aria-label="Boards">${graphBoards.map(x=>html`<button type="button" data-board="${x.name}" aria-pressed="${x.name===b.name}">${x.name}</button>`)}</div>`:''}<div class="board-tools">${b.team?teamPicker(b):''}${crmFilterButton('projects','board-mine board-filter')}<button type="button" class="board-mine board-filter" data-board-filter aria-haspopup="dialog" aria-pressed="${!!pick}" title="Show only some stages"><svg class="board-stages-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5v14M12 5v9M19 5v6"/></svg>Stages${pick?html` <span class="badge">${picked.length}</span>`:''}</button>${b.team?'':html`<button type="button" class="board-new" data-proj-new>+ New project</button>`}</div></div>${!b.team&&b.maybes?.length?fitsReview(b):''}${b.team?teamEmpty(b):''}${pipeline(b)}${boardActive(b,pick,picked)}${b.team?'':describeSaid('projects')}<div class="sub-tabs stage-tabs" role="tablist" aria-label="Stages">${stages.map(s=>html`<button type="button" role="tab" data-stage-tab="${s.name}" aria-selected="${s.name===on}"><span class="ell">${s.side?'Stalled':s.name}</span> <span class="badge">${hits(s)}</span></button>`)}</div><div class="pboard-wrap"><div class="pboard" style="--lanes:${Math.max(1,main.length)}">${stages.map(s=>lane(b,s,by(s),s.name===on))}</div></div>`}
const teamPicker=b=>teamSeg(b.projects);
const teamSeg=items=>{const v=teamPickOf(items),n=k=>items.filter(p=>teamHit(p,k)).length;
 return html`<div class="board-seg" role="group" aria-label="Show">${[['mine','Mine'],['needs','Needs me'],['all','All']].map(([k,label])=>html`<button type="button" data-board-team="${k}" aria-pressed="${k===v}"><span>${label}</span>${k==='all'?'':html` <span class="badge">${n(k)}</span>`}</button>`)}</div>`};
// Who sees a board, first on its line: on the owner's own, Only you, the teammates it is shared with or the team, and how
// many of its projects stay with the owner (kept private, or a personal conversation is on it: never shared, so a teammate's
// board has fewer). On a teammate's, whose board it is and whether the whole team or only chosen teammates have it.
const boardShare=b=>{if(b.team){const by=b.by?.length?namesLine(b.by):'';
  const line=b.yours?(b.seen==='people'?'':t('Your board, shared with the team')):by?(b.seen==='people'?t('{} shared this board with you',by):b.seen==='team'?t('{}\'s board, shared with the team',by):t('Shared by {}',by)):'';
  return line?html`<span class="seen-by"${b.seen==='people'?html` title="${t('Only the teammates they chose see it.')}"`:''}>${b.seen==='people'?LOCK:''}${line}</span>${' · '}`:''}
 const held=b.held?html`<span class="board-held" title="${t('Kept private, or a personal conversation is on them. New projects go within the hour.')}">${LOCK}${t(['{} stays with you','{} stay with you'],b.held)}</span>${' · '}`:'';
 if(b.visibility==='only_you'||b.visibility==='people')return html`${seenBy(b.visibility,(b.shared_with||[]).map(x=>x.name))}${' · '}${held}`;
 return graphTeammates.length?html`<span class="seen-by">${t('Shared with the team')}</span>${' · '}${held}`:''};
const boardOwner=b=>{const o=b.projects[0]?.owner_name;return o&&b.projects.length>1&&b.projects.every(p=>p.owner_name===o)?o:''};
const teamEmpty=b=>{const v=teamPick(b);return v!=='all'&&!b.projects.some(p=>teamHit(p,v))?html`<p class="graph-active board-active">${v==='mine'?'None of these are yours yet.':'Nothing here needs you now.'}</p>`:''};
// Which board shows: the Team view keeps its own, so it opens on the board with most of the owner's projects (listed first)
const boardKey=()=>graphBoards[0]?.team?'team-board-shown':'board-shown';
const projectsPane=g=>{graphBoards=g.boards||[];boardShown=sideStore.get(boardKey())||'';graphSuggest=g.board_suggestions||[];graphProjNames=g.project_names||[];if(!g.team){graphMineBoards=graphBoards;graphPeopleNames=g.person_names||graphPeopleNames;fuKeptOn()}const v=projView();
 if(!graphBoards.length){const list=graphTabs('projects');return list||graphSuggest.length?html`${suggestBox()}${graphSuggest.length?'':html`<p class="board-start"><button type="button" class="ghost" data-board-new>Start a board</button></p>`}${list}`:graphEmpty('projects',g.team)}  /* no projects yet: the pane still opens */
 return html`${suggestBox()}<div class="proj-list"${v==='list'?'':html` hidden`}>${graphTabs('projects')}</div><div class="proj-board"${v==='board'?'':html` hidden`}>${boardView()}</div>`};
function boardRedraw(){const el=$('#people-view .proj-board');if(el){const x=el.querySelector('.pboard')?.scrollLeft||0;setHTML(el,boardView());const nb=el.querySelector('.pboard');if(nb)nb.scrollLeft=x;tabsShow(el.querySelector('.stage-tabs'))}}
function projectsViewSet(v){sideStore.set('projects-view',v);const view=$('#people-view');view.querySelector('.proj-list')?.toggleAttribute('hidden',v!=='list');view.querySelector('.proj-board')?.toggleAttribute('hidden',v!=='board');pageHead();tabsShow(view.querySelector('.stage-tabs'))}
async function boardMove(node,stage){const b=boardNow(),p=b?.projects.find(x=>x.id===node);if(!p||p.stage===stage)return;const was={...p};
 Object.assign(p,{stage,by:'owner',at:new Date().toISOString(),event_id:null,days:0});boardRedraw();
 try{await graphPost('graph_stage',{node_id:node,stage});toast('Moved to '+stage+'.');if(!graphNode)await people('',true)}  /* a page opened meanwhile stays open */catch(err){errCaught(err);Object.assign(p,was);boardRedraw();toast(err.message,true)}}
$('#page-head').addEventListener('click',e=>{const b=e.target.closest('[data-proj-view]');if(b)projectsViewSet(b.dataset.projView)});
// Mine, Needs me or All: one choice for the team's List and Board
function teamPickSet(v){boardTeamPick=v;sideStore.set('board-team-pick',v);graphTabsPaint('projects');boardRedraw()}
$('#people-view').addEventListener('click',e=>{const pick=e.target.closest('.proj-list [data-board-team]');if(!pick)return;e.stopPropagation();teamPickSet(pick.dataset.boardTeam)},true);
$('#people-view').addEventListener('click',e=>{if(!e.target.closest('.proj-board'))return;
 const chip=e.target.closest('[data-board]');if(chip){e.stopPropagation();boardPick(chip.dataset.board);return}
 const pick=e.target.closest('[data-board-team]');if(pick){e.stopPropagation();teamPickSet(pick.dataset.boardTeam);return}
 const st=e.target.closest('[data-stage-tab]');if(st){e.stopPropagation();boardStage[boardNow().name]=st.dataset.stageTab;boardRedraw();return}
 const more=e.target.closest('[data-lane-more]');if(more){e.stopPropagation();boardOpen.add(more.dataset.laneMore);boardRedraw();return}
 const to=e.target.closest('[data-stage-to]');if(to){e.stopPropagation();to.closest('details').open=false;boardMove(to.dataset.stageNode,to.dataset.stageTo);return}
 if(e.target.closest('.tile-menu,.tile a[href]'))e.stopPropagation()},true);
$('#people-view').addEventListener('change',e=>{if(!e.target.matches?.('.board-pick'))return;boardPick(e.target.value)});
function boardPick(name){boardShown=name;sideStore.set(boardKey(),boardShown);const f=crmF('projects'),to=graphBoards.find(b=>b.name===name);
 if(f.board&&to&&!to.team){const next={...f,board:String(to.id)};delete next.stage;return crmSet('projects',next)}boardRedraw()}  /* a Board filter follows the board picked; its Stage was another board's */
$('#people-view').addEventListener('keydown',e=>{const t=e.target.closest?.('.tile');if(t&&e.target===t&&(e.key==='Enter'||e.key===' ')){e.preventDefault();graphOpen(t.dataset.node)}});
// Boards the owner makes. A review suggests one for a group of projects of one kind ("Start a board for Hiring?"): Save,
// Edit or Not now; nothing is a board until it's saved. The same editor makes a new board and edits one from its ⋯
// menu: the name, the stages (rename, reorder, add, remove), the Stalled row, which projects belong and the projects
// on it. After a save, reviews place its projects by their messages. Deleting a board keeps its projects.
let graphSuggest=[],graphProjNames=[],ed=null;
const suggestBox=()=>html`${graphSuggest.slice(0,3).map(s=>
 html`<article class="board-suggest" data-suggest="${s.id}"><div class="board-suggest-text"><p class="board-suggest-title">Start a board for ${s.name}?</p><p class="board-suggest-sub">${seenBy(s.visibility)} · ${s.projects.length} projects${s.reason?' · '+s.reason:''}</p><ol class="stage-flow" aria-label="Stages">${s.stages.map((x,i)=>html`${i?' ':''}<li>${x.name}</li>`)}</ol></div><div class="board-suggest-actions"><button type="button" class="primary" data-suggest-save>Save</button><button type="button" class="ghost" data-suggest-edit>Edit</button><button type="button" class="ghost" data-suggest-dismiss>Not now</button></div></article>`)}`;
const boardSavedToast=(r,name)=>{const moved=(r.moved||[]).map(m=>m.to?t('{} from {} moved to {}.',m.count,m.from,m.to):t('{} stalled left the board.',m.count)).join(' ');
 toast([t('Saved {}.',name),r.added&&t('A check sorts its projects in a few minutes.'),moved].filter(Boolean).join(' '))};
/* the stage filter on this device follows a renamed board and its renamed stages; a removed stage leaves it */
function boardStagesRename(args){const old=graphBoards.find(x=>x.id===args.board_id)?.name,all=boardStagesAll(),p=old&&all[old];if(!Array.isArray(p))return;
 delete all[old];const list=p.map(n=>n===STALLED_ROW?n:args.stages.find(x=>x.was===n)?.name).filter(Boolean);if(list.length)all[args.name]=list;sideStore.set('board-stages',JSON.stringify(all))}
async function boardSave(args){const r=await graphPost('board_save',args);if(args.board_id)boardStagesRename(args);boardShown=r.name;sideStore.set('board-shown',boardShown);sideStore.set('projects-view','board');boardSavedToast(r,r.name);await people('',true);return r}
function edOpen(from){const b=from?.board,s=from?.suggestion;
 ed=b?{id:b.id,name:b.name,stages:b.stages.filter(x=>!x.side).map(x=>({name:x.name,was:x.name,...(x.hint?{hint:x.hint}:{})})),side:b.side!==false,about:b.about||'',visibility:b.visibility||'team',on:new Set(b.visibility==='people'?(b.shared_with||[]).map(x=>x.fleet+'|'+x.member):[]),was:b.visibility==='people',projects:b.projects.map(p=>({id:p.id,name:p.name})),counts:Object.fromEntries(b.stages.map(x=>[x.name,b.projects.filter(p=>p.stage===x.name).length]))}
  :s?{suggestion:s.id,name:s.name,stages:s.stages.map(x=>({...x})),side:true,about:s.about||'',visibility:s.visibility||'team',projects:s.projects.map(p=>({...p})),counts:{}}
  :{name:'',stages:BOARD_STAGES.map(name=>({name})),side:true,about:'',visibility:'team',projects:[],counts:{}};
 edDraw();const d=$('#board-dialog');if(!d.open)d.showModal();d.querySelector('[name="name"]')?.focus()}
function edGone(){if(!ed?.id)return '';const names=ed.stages.map(x=>x.was).filter(Boolean),old=Object.keys(ed.counts).filter(n=>n!==STALLED_ROW);
 const notes=old.filter(n=>!names.includes(n)&&ed.counts[n]).map(n=>{const i=old.indexOf(n),earlier=old.slice(0,i).filter(x=>names.includes(x)),to=earlier.length?ed.stages.find(x=>x.was===earlier.at(-1)).name:ed.stages[0]?.name;return t('{} in {} go to {}.',ed.counts[n],n,to||t('the first stage'))});
 if(!ed.side&&ed.counts[STALLED_ROW])notes.push(t('{} stalled leave the board.',ed.counts[STALLED_ROW]));return notes.length?html`<p class="ed-note warn" role="status">${notes.join(' ')}</p>`:''}
const STALLED_ROW='Stalled or declined';
function edDraw(){const e=ed,f=$('#board-form'),last=e.stages.length-1,pick=graphProjNames.filter(p=>!e.projects.some(x=>x.id===p.id));
 setHTML(f,html`<div class="snooze-heading"><h2 id="board-dialog-title">${e.id?'Edit board':e.suggestion?'Start a board':'New board'}</h2><button type="button" data-ed-close aria-label="Close">×</button></div><label class="ed-field">Name<input name="name" maxlength="60" value="${e.name}" placeholder="e.g. Partner listings" autocomplete="off"></label><fieldset class="ed-stages"><legend>Stages, in order</legend><ol>${e.stages.map((x,i)=>html`<li><input data-ed-stage="${i}" maxlength="30" value="${x.name}" aria-label="Stage ${i+1}" autocomplete="off"><button type="button" class="icon" data-ed-up="${i}" aria-label="Move ${x.name||'this stage'} up"${i?'':html` disabled`}>↑</button><button type="button" class="icon" data-ed-down="${i}" aria-label="Move ${x.name||'this stage'} down"${i<last?'':html` disabled`}>↓</button><button type="button" class="icon" data-ed-del="${i}" aria-label="Remove ${x.name||'this stage'}"${last?'':html` disabled`}>×</button></li>`)}</ol>${e.stages.length<8?html`<button type="button" class="ghost" data-ed-add>Add stage</button>`:''}<label class="ed-check"><input type="checkbox" name="side"${e.side?html` checked`:''}> A “Stalled or declined” row</label></fieldset><label class="ed-field">Which projects belong<textarea name="about" rows="2" maxlength="200" placeholder="e.g. Partners we list our app with, one per partner">${e.about}</textarea></label>${edSeen(e)}<fieldset class="ed-projects"><legend>Projects<span class="count">${e.projects.length}</span></legend><ul>${orEmpty(html`${e.projects.map(p=>html`<li><span title="${p.name}">${p.name}</span><button type="button" class="icon" data-ed-drop="${p.id}" aria-label="Take ${p.name} off">×</button></li>`)}`)||html`<li class="muted">None yet. Checks add the ones that fit.</li>`}</ul><input name="add" list="board-dialog-names" placeholder="Add a project" aria-label="Add a project" autocomplete="off"><datalist id="board-dialog-names">${pick.slice(0,500).map(p=>html`<option value="${p.name}"></option>`)}</datalist></fieldset>${edGone()}<p class="ed-note">After you save, The Machine sorts its projects into stages from your messages.</p><p class="ed-note warn" data-ed-error role="alert" hidden></p><div class="ed-actions">${e.id?html`<button type="button" class="ghost danger" data-ed-delete>${e.sure?'Delete? Its projects stay':'Delete board'}</button>`:''}<span class="grow"></span><button type="button" class="ghost" data-ed-close>Cancel</button><button class="primary">Save</button></div>`)}
/* Who sees it: Only you, Chosen people (the Share board… picker, inline) or Your team. Chosen people goes through
   graph_board_share, so the editor and the share sheet always say the same */
const edKey=p=>p.fleet+'|'+p.member,edChosen=e=>graphTeammates.filter(p=>e.on?.has(edKey(p)));
function edSeen(e){const v=e.visibility||'team',r=(val,label)=>html`<label><input type="radio" name="visibility" value="${val}"${v===val?html` checked`:''}> ${label}</label>`,names=edChosen(e).map(p=>p.name);
 return html`<fieldset class="ed-seen"><legend>Who sees it</legend>${r('only_you','Only you')}${graphTeammates.length||v==='people'?r('people','Chosen people'):''}${r('team','Your team')}</fieldset>${v==='people'?html`<fieldset class="sp-people ed-people"><legend>Who gets it</legend>${graphTeammates.map(p=>html`<label><input type="checkbox" name="person" value="${edKey(p)}"${e.on?.has(edKey(p))?html` checked`:''}> ${p.name}</label>`)}</fieldset><p class="sp-line" role="status">${names.length?`Shared with ${namesLine(names)}, encrypted for their Machines only.`:'Choose who gets it.'}</p>`:''}`}
const edFocus=sel=>{const before=document.activeElement;requestAnimationFrame(()=>{if(document.activeElement===before)$('#board-form').querySelector(sel)?.focus()})};  /* don't steal focus from a field the owner chose meanwhile */
$('#board-form').addEventListener('input',e=>{const t=e.target;if(!ed)return;if(t.name==='name')ed.name=t.value;else if(t.name==='about')ed.about=t.value;else if(t.dataset.edStage)ed.stages[+t.dataset.edStage].name=t.value;
 else if(t.name==='add'){const p=graphProjNames.find(x=>x.name.toLowerCase()===t.value.trim().toLowerCase());if(p&&!ed.projects.some(x=>x.id===p.id)){ed.projects.push({id:p.id,name:p.name});edDraw();edFocus('[name="add"]')}}});
$('#board-form').addEventListener('change',e=>{const t=e.target;if(!ed)return;if(t.name==='visibility'||t.name==='person'){edSync();if(t.name==='visibility')ed.visibility=t.value;else{ed.on??=new Set();t.checked?ed.on.add(t.value):ed.on.delete(t.value)}
  edDraw();edFocus(`input[name="${t.name}"][value="${CSS.escape(t.value)}"]`);return}if(e.target.name==='side'&&ed){ed.side=e.target.checked;edDraw();edFocus('[name="side"]')}});
$('#board-form').addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.name==='add'){e.preventDefault()}});
const edSync=()=>{const f=$('#board-form');if(!ed)return;ed.name=f.elements.name?.value??ed.name;ed.about=f.elements.about?.value??ed.about;for(const i of f.querySelectorAll('[data-ed-stage]'))if(ed.stages[+i.dataset.edStage])ed.stages[+i.dataset.edStage].name=i.value};  /* what is typed counts, also when no input event came */
$('#board-form').addEventListener('click',async e=>{const b=e.target.closest('button');if(!b||!ed)return;edSync();const st=ed.stages;
 if(b.hasAttribute('data-ed-close')){$('#board-dialog').close();return}
 if(b.dataset.edUp){const i=+b.dataset.edUp;[st[i-1],st[i]]=[st[i],st[i-1]];edDraw();edFocus(`[data-ed-up="${i-1}"]:not(:disabled),[data-ed-down="${i-1}"]`);return}
 if(b.dataset.edDown){const i=+b.dataset.edDown;[st[i+1],st[i]]=[st[i],st[i+1]];edDraw();edFocus(`[data-ed-down="${i+1}"]:not(:disabled),[data-ed-up="${i+1}"]`);return}
 if(b.dataset.edDel){st.splice(+b.dataset.edDel,1);edDraw();edFocus('[data-ed-add],[data-ed-stage]');return}
 if(b.hasAttribute('data-ed-add')){st.push({name:''});edDraw();edFocus(`[data-ed-stage="${st.length-1}"]`);return}
 if(b.dataset.edDrop){ed.projects=ed.projects.filter(p=>p.id!==b.dataset.edDrop);edDraw();edFocus('[name="add"]');return}
 if(b.hasAttribute('data-ed-delete')){if(!ed.sure){ed.sure=true;edDraw();edFocus('[data-ed-delete]');return}
  try{const r=await graphPost('board_delete',{board_id:ed.id});$('#board-dialog').close();boardShown='';sideStore.set('board-shown','');toast(r.projects===1?t('Deleted {}. Its project stays.',r.deleted):t('Deleted {}. Its {} projects stay.',r.deleted,r.projects));await people('',true)}catch(err){errCaught(err);toast(err.message,true)}}});
$('#board-form').addEventListener('submit',async e=>{e.preventDefault();const d=ed;if(!d)return;edSync();const err=$('#board-form [data-ed-error]'),say=t=>{err.textContent=t;err.hidden=false};
 const stages=d.stages.map(x=>({...x,name:x.name.trim()})).filter(x=>x.name);if(!d.name.trim())return say('Give the board a name.');if(!stages.length)return say('Add a stage.');
 if(new Set(stages.map(x=>x.name.toLowerCase())).size<stages.length)return say('Each stage needs its own name.');
 const chosen=d.visibility==='people'?edChosen(d).map(p=>({fleet:p.fleet,member:p.member})):[];if(d.visibility==='people'&&!chosen.length)return say('Choose who gets it.');
 const btn=e.submitter||$('#board-form button.primary');btn.disabled=true;
 try{if(d.was&&d.visibility!=='people')await graphPost('graph_board_share',{board_id:d.id,people:[]});  /* taken back from their Machines first */
  const r=await boardSave({...(d.id?{board_id:d.id}:{}),...(d.suggestion?{suggestion_id:d.suggestion}:{}),name:d.name.trim(),stages,side:d.side,about:d.about.trim(),visibility:d.visibility==='people'?(d.was?'people':'only_you'):d.visibility,projects:d.projects.map(p=>p.id)});
  if(!d.id){d.id=r.board_id;delete d.suggestion}  /* saved: a retry after a failed share edits it, never makes a second one */
  if(chosen.length){await graphPost('graph_board_share',{board_id:r.board_id,people:chosen});await people('',true)}
  $('#board-dialog').close()}catch(x){errCaught(x);say(x.message)}finally{btn.disabled=false}});
$('#board-dialog').addEventListener('close',e=>{if(!e.currentTarget.open)ed=null});
$('#people-view').addEventListener('click',async e=>{const t=e.target.closest('[data-suggest-save],[data-suggest-edit],[data-suggest-dismiss],[data-board-new],[data-board-edit],[data-board-share]');if(!t)return;e.stopPropagation();
 t.closest('details')?.removeAttribute('open');const s=graphSuggest.find(x=>String(x.id)===t.closest('[data-suggest]')?.dataset.suggest);
 try{if(t.hasAttribute('data-board-new'))edOpen();else if(t.dataset.boardEdit)edOpen({board:graphBoards.find(b=>String(b.id)===t.dataset.boardEdit)});
  else if(t.dataset.boardShare)boardShareOpen(graphBoards.find(b=>String(b.id)===t.dataset.boardShare));
  else if(t.hasAttribute('data-suggest-edit'))edOpen({suggestion:s});
  else if(t.hasAttribute('data-suggest-save')){t.disabled=true;await boardSave({suggestion_id:s.id,name:s.name,stages:s.stages,side:true,about:s.about||'',projects:s.projects.map(p=>p.id),visibility:s.visibility||'team'})}
  else if(t.hasAttribute('data-suggest-dismiss')){t.disabled=true;await graphPost('board_dismiss',{suggestion_id:s.id});toast('Not now. It won’t be suggested again.');await people('',true)}}catch(err){errCaught(err);t.disabled=false;toast(err.message,true)}},true);
document.addEventListener('click',e=>{for(const m of document.querySelectorAll('.tile-menu[open],.board-menu[open]'))if(!m.contains(e.target))m.open=false});
// A column takes a drop over its whole height and in the gaps beside it (the lane under the pointer's x); near the edge
// of a board that scrolls sideways, a held tile scrolls it (snapping is off while a tile is held, graph-pages.css)
{let dragged='';const view=$('#people-view'),laneOf=e=>{const l=e.target.closest?.('.proj-board .lane');if(l||e.type==='dragleave')return l;
 return [...(e.target.closest?.('.proj-board .pboard')?.children||[])].find(x=>{const r=x.getBoundingClientRect();return r.width&&e.clientX>=r.left-6&&e.clientX<=r.right+6&&e.clientY>=r.top})};
 view.addEventListener('dragover',e=>{const b=dragged&&e.target.closest?.('.pboard'),r=b?.getBoundingClientRect(),d=!r||b.scrollWidth<=b.clientWidth?0:e.clientX<r.left+48?-1:e.clientX>r.right-48?1:0;if(d)b.scrollLeft+=d*16});
 view.addEventListener('dragstart',e=>{const t=e.target.closest?.('.tile');if(!t)return;dragged=t.dataset.node;e.dataTransfer.effectAllowed='move';e.dataTransfer.setData('text/plain',dragged);t.classList.add('dragging')});
 view.addEventListener('dragend',()=>{dragged='';view.querySelectorAll('.tile.dragging,.lane.drop').forEach(x=>x.classList.remove('dragging','drop'))});
 view.addEventListener('dragover',e=>{const l=laneOf(e);if(!l||!dragged)return;e.preventDefault();e.dataTransfer.dropEffect='move';view.querySelectorAll('.lane.drop').forEach(x=>x!==l&&x.classList.remove('drop'));l.classList.add('drop')});
 view.addEventListener('dragleave',e=>{const l=laneOf(e);if(l&&!l.contains(e.relatedTarget))l.classList.remove('drop')});
 view.addEventListener('drop',e=>{const l=laneOf(e);if(!l||!dragged)return;e.preventDefault();const node=dragged;dragged='';l.classList.remove('drop');boardMove(node,l.dataset.lane)})}
const projActions=c=>html`<span class="org-actions"><button class="ghost" data-proj-edit="${c.node_id}">Edit</button><details class="fact-menu"><summary aria-label="More for this project" title="More">${DOTS}</summary><div class="fact-menu-list" role="menu"><button type="button" role="menuitem" data-card-here>New to-do</button>${state.goals?.sides?.includes('work')&&!c.outcome?html`<button type="button" role="menuitem" data-take-care-project>${t('Take care of this')}</button>`:''}<button type="button" role="menuitem" data-proj-split="${c.node_id}">Split up…</button>${c.outcome?html`<button type="button" role="menuitem" data-proj-reopen="${c.node_id}">Reopen</button>`:html`<button type="button" role="menuitem" data-proj-outcome="won" data-proj-node="${c.node_id}">${endWord('won',c.deal)}</button>${c.deal?html`<button type="button" role="menuitem" data-proj-outcome="lost" data-proj-node="${c.node_id}">Lost</button>`:''}`}<button type="button" role="menuitem" data-proj-archive="${c.node_id}"${c.archived?html` data-restore`:''}>${c.archived?'Restore':'Archive'}</button><button type="button" role="menuitem" class="danger" data-proj-delete="${c.node_id}">Delete…</button></div></details></span>`;
// A project's description under its name (machine/projects/about.py): one or two sentences The Machine keeps up to date as the
// project moves. The project's Edit changes it, and then it stays until Keep it updated. None yet: nothing shows.
// A catch-all (machine/projects/spread.py): many separate contacts, most never answered. Split up proposes one project each
const spreadLine=n=>{const s=n.spread;if(!s||n.team_only)return '';return html`<p class="graph-sub proj-spread">${s.one_way?t('Mixes {} separate contacts, {} never answered.',s.groups,s.one_way):t('Mixes {} separate contacts.',s.groups)} <button type="button" class="link" data-proj-split="${n.id}">${t('Split up…')}</button> · <button type="button" class="link" data-proj-keep="${n.id}">${t('Keep as one')}</button></p>`};
const projAbout=n=>{const a=n.about,text=a?.text||'',mine=a?.by==='owner';if(!text)return '';if(n.team_only||!n.project)return html`<p class="proj-about-text" translate="no">${text}</p>`;
 return html`<section class="proj-about" data-about-node="${n.id}"><p class="proj-about-text" translate="no">${text}</p><p class="graph-sub about-meta">${mine?html`${t('Edited by you')} · <button type="button" class="link" data-about-op="auto">Keep it updated</button>`:t('Updated {}',shortDay(a.at))}</p></section>`};
document.addEventListener('click',async e=>{const op=e.target.closest('.proj-about [data-about-op]');if(!op)return;op.disabled=true;
 try{await graphPost('project_about',{node_id:op.closest('.proj-about').dataset.aboutNode,op:op.dataset.aboutOp});await people(graphNode,true)}catch(x){errCaught(x);toast(x.message,true);op.disabled=false}});
const orgLink=o=>o?.id?html`<button type="button" class="inline-node" data-node="${o.id}" title="${o.name}">${o.name}</button>`:(o?.name||'');
const projFacts=n=>{const c=n.project;if(!c)return '';const o=c.org_node||(c.org?{name:c.org}:null),bits=[c.value!=null?t('Value {}',moneyFull(c.value)):'',c.close_date?t('Expected close {}',closeDay(c.close_date)):''].filter(Boolean);
 return html`<div class="proj-facts">${c.archived?html`<p class="muted">Archived</p>`:''}${c.outcome&&!shownProven(n)?html`<p><b>${endWord(c.outcome,c.deal)}</b>${c.outcome_reason?': '+c.outcome_reason:''}</p>`:''}${o?html`<p class="proj-org">${orgPic({name:o.name,profile:{logo:o.logo}})}${orgLink(o)}</p>`:''}${bits.length?html`<p class="detail-sub">${bits.join(' · ')}</p>`:''}${c.notes?html`<p class="proj-notes">${c.notes}</p>`:''}${n.board?'':html`<p><button type="button" class="link" data-proj-edit="${c.node_id}" data-proj-board>Put it on a board</button></p>`}${graphOwners.length&&!n.team_only?ownerRow(n):''}</div>`};
async function pjData(){if(graphMineBoards)return;const g=await request('api/graph?part=pick');graphMineBoards=(g.board_list||g.boards||[]).filter(b=>!b.team);graphPeopleNames=g.person_names||[]}
async function pjOpen(o={}){try{await pjData();
 if(o.node){const n=await request('api/graph?node='+encodeURIComponent(o.node)),c=n.project;if(!c)throw new Error('Couldn’t open that project.');pj={...c,people:c.people||[],mode:o.mode||'edit',condition0:c.condition||'',proof0:c.proof||'link',about0:n.about||null,about:n.about?.text||''}}
 else{const shown=boardNow(),here=shown&&!shown.team&&graphMineBoards.some(x=>x.id===shown.id)?shown.id:graphMineBoards[0]?.id;
  pj={node_id:'',name:'',board_id:o.board??here??null,stage:o.stage||'',org_node:o.org||null,orgSet:!!o.org,value:null,close_date:'',notes:'',people:o.person?[o.person]:[],mode:'new',from:o.from||''}}
 pj.orgq='';pj.orgHits=[];pj.newBoard='';pj.newStages=[...BOARD_STAGES];pj.snap=pjSnap(pj);if(o.boardPick&&!graphMineBoards.length)pj.board_id='new';  /* no boards yet: Put it on a board starts one */
 pjDraw();const d=$('#project-dialog');if(!d.open)d.showModal();pjFocus(pj.mode==='won'||pj.mode==='lost'?'[name="reason"]':pj.mode==='delete'?'[data-pj-delete]':o.boardPick?(pj.board_id==='new'?'[name="newboard"]':'[name="board"]'):'[name="name"]')}catch(err){errCaught(err);toast(err.message,true)}}
// Edit's Save stays off until something changes, so a Save that would do nothing never looks like it did. A new board
// counts once it has a name.
const pjSnap=p=>JSON.stringify([p.name.trim(),(p.about||'').trim(),p.board_id??null,p.board_id?p.stage||'':'',p.org_node?.id||'',p.orgq,String(p.value??'').trim(),p.close_date||'',p.notes||'',p.people.map(x=>x.id),(p.condition||'').trim(),p.proof||'link']);
// What to fill in first; an organization or person typed but not picked counts too, so it is never dropped in silence
const pjMissing=p=>!p.name.trim()?t('Give the project a name.'):p.board_id==='new'&&!p.newBoard.trim()?t('Give the board a name.'):p.orgq.trim()&&!p.org_node?t('Pick an organization from the list.'):$('#project-form').elements.person?.value.trim()?t('Pick someone from the list.'):'';
const pjDirty=p=>p.board_id==='new'?!!p.newBoard.trim():pjSnap(p)!==p.snap;
const pjChk=()=>{if(!pj)return;pjSync();const b=$('#project-form button.primary'),h=$('#pj-nb-hint');if(h)h.hidden=!!pj.newBoard.trim();if(b&&pj.mode==='edit')b.disabled=!pjDirty(pj)};
const BOARD_STAGES=['Started','In progress','Done'];
// + New board's stages: the usual three, then the Machine's for that name and project once a name is typed (board_stages:
// none when its answer is generic, late or missing). Chips the owner can take off or add to; once they do, theirs stay.
const pjStagesIn=p=>html`<legend>Stages</legend><ul>${p.newStages.map((s,i)=>html`<li><span title="${s}">${s}</span>${p.newStages.length>1?html`<button type="button" class="icon" data-pj-stage-drop="${i}" aria-label="Take ${s} off">×</button>`:''}</li>`)}${p.newStages.length<8?html`<li class="pj-stage-add"><input name="newstage" maxlength="30" placeholder="+ Add" aria-label="Add a stage" autocomplete="off"></li>`:''}</ul>`;
const pjStagesDraw=()=>{const s=$('#project-form [data-pj-stages]');if(!s||!pj)return;const had=document.activeElement?.name==='newstage';setHTML(s,pjStagesIn(pj));if(had)pjFocus('[name="newstage"]')};
const pjStageAdd=i=>{const v=i.value.trim();if(!v||!pj)return;if(!pj.newStages.some(x=>x.toLowerCase()===v.toLowerCase())&&pj.newStages.length<8)pj.newStages.push(v);pj.stagesMine=true;i.value='';pjStagesDraw()};
async function pjStagesAsk(){const p=pj,name=p?.newBoard.trim();if(!p||p.board_id!=='new'||p.stagesMine||!name||name===p.stagesFor)return;p.stagesFor=name;
 let r;try{r=await sharePost('board_stages',{name,project:p.name.trim()})}catch{return}
 if(pj!==p||p.stagesMine||p.board_id!=='new'||p.newBoard.trim()!==name)return;  /* only for the name it was asked for */p.newStages=r?.stages?.length?r.stages.slice(0,8):[...BOARD_STAGES];pjStagesDraw()}
// A project's organization: one from the Graph (search as you type) or a new one, like the people on it. "From its
// people" says the Machine set it; the owner's pick stays.
const pjOrgField=p=>{const o=p.org_node,q=(p.orgq||'').trim(),exact=(p.orgHits||[]).some(x=>x.name.toLowerCase()===q.toLowerCase());
 return html`<fieldset class="ed-projects ed-org"><legend>Organization</legend>${o?html`<ul><li><span title="${o.name}">${o.name}</span>${!p.orgSet&&['auto','backfill','review'].includes(o.by)?html`<small class="muted">From its people</small>`:''}<button type="button" class="icon" data-pj-org-drop aria-label="Take ${o.name} off">×</button></li></ul>`
  :html`<input name="orgq" value="${p.orgq||''}" list="project-dialog-orgs" placeholder="Search or add one" aria-label="Organization" autocomplete="off"><datalist id="project-dialog-orgs">${(p.orgHits||[]).map(x=>html`<option value="${x.name}">${x.domain||''}</option>`)}</datalist>${q&&!exact?html`<button type="button" class="link pj-org-new" data-pj-org-new>Add “${q}” as new</button>`:''}`}</fieldset>`};
async function pjOrgFind(q){const seq=pjOrgFind.seq=(pjOrgFind.seq||0)+1;let hits=[];
 if(q.length>=2){try{const r=await request('api/graph?q='+encodeURIComponent(q));hits=(r.found||[]).filter(n=>n.kind==='org').slice(0,8).map(n=>({id:n.id,name:n.name,domain:n.domain||''}))}catch{}}
 if(seq!==pjOrgFind.seq||!pj||pj.org_node)return;pj.orgHits=hits;const f=$('#project-form'),i=f.elements.orgq;if(!i)return;
 setHTML(f.querySelector('#project-dialog-orgs'),html`${hits.map(x=>html`<option value="${x.name}">${x.domain}</option>`)}`);pjOrgNew()}
const pjOrgNew=()=>{const f=$('#project-form'),i=f.elements.orgq;if(!i||!pj)return;const q=i.value.trim(),exact=pj.orgHits.some(x=>x.name.toLowerCase()===q.toLowerCase());let b=f.querySelector('[data-pj-org-new]');
 if(!q||exact){b?.remove();return}if(!b){b=document.createElement('button');b.type='button';b.className='link pj-org-new';b.dataset.pjOrgNew='';i.closest('fieldset').append(b)}b.textContent=`Add “${q}” as new`};
const pjOrgPick=o=>{pjSync();pj.org_node=o;pj.orgSet=true;pj.orgq='';pj.orgHits=[];pjDraw()};
const pjFocus=sel=>$('#project-form').querySelector(sel)?.focus();  /* at once: a later focus would take the field the owner went on to */
const pjHead=t=>html`<div class="snooze-heading"><h2 id="project-dialog-title">${t}</h2><button type="button" data-pj-close aria-label="Close">×</button></div>`;
const pjErr=html`<p class="ed-note warn" data-pj-error role="alert" hidden></p>`;
function pjDraw(){const p=pj,f=$('#project-form'),boards=graphMineBoards||[],b=boards.find(x=>String(x.id)===String(p.board_id)),deal=isDeal(p,b);
 if(p.mode==='won'||p.mode==='lost'){const won=p.mode==='won',done=won&&!deal;
  setHTML(f,html`${pjHead(done?t('Done'):won?'Won':'Lost')}<p class="ed-note">${won?(b?t('{} moves to {}',p.name,b.stages.filter(s=>!s.side).at(-1)?.name||''):p.name):b&&!b.side?p.name:t('{} moves to Stalled or declined',p.name)}</p><label class="ed-field">${done?t('What finished it'):won?'Why it was won':'Why it was lost'}<input name="reason" maxlength="160" placeholder="${done?t('e.g. The listing went live'):won?'e.g. Signed the yearly plan':'e.g. Chose another tool'}" autocomplete="off"></label>${pjErr}<div class="ed-actions"><span class="grow"></span><button type="button" class="ghost" data-pj-close>Cancel</button><button class="primary">${done?t('Mark it done'):won?'Mark won':'Mark lost'}</button></div>`);return}
 if(p.mode==='delete'){setHTML(f,html`${pjHead('Delete project')}<p>${p.name} goes for good, with its moves. Its messages and people stay.</p>${pjErr}<div class="ed-actions"><span class="grow"></span><button type="button" class="ghost" data-pj-close>Cancel</button><button type="button" class="primary danger" data-pj-delete>Delete</button></div>`);return}
 const picked=new Set(p.people.map(x=>x.id)),pick=graphPeopleNames.filter(x=>!picked.has(x.id));
 setHTML(f,html`${pjHead(p.node_id?'Edit project':'New project')}<label class="ed-field">Name<input name="name" maxlength="60" value="${p.name}" placeholder="e.g. Acme rollout" autocomplete="off"></label>${p.node_id?html`<div class="pj-about"><label class="ed-field">Description<textarea name="about" rows="2" maxlength="300" placeholder="${t('What it is and where it stands')}">${p.about||''}</textarea></label>${p.about0?.by==='owner'?html`<small class="pj-about-note">${t('Edited by you')} · <button type="button" class="link" data-pj-about-auto>Keep it updated</button></small>`:''}</div>`:''}${p.node_id?'':html`<div class="ed-dupes" data-rec-dupes role="status" hidden></div>`}<div class="ed-row"><label class="ed-field">Board<select name="board"><option value="">No board</option>${boards.map(x=>html`<option value="${x.id}"${String(x.id)===String(p.board_id)?html` selected`:''}>${x.name}</option>`)}<option value="new"${p.board_id==='new'?html` selected`:''}>+ New board</option></select></label>${b?html`<label class="ed-field">Stage<select name="stage">${b.stages.map(s=>html`<option${s.name===p.stage?html` selected`:''}>${s.name}</option>`)}</select></label>`:p.board_id==='new'?html`<div><label class="ed-field">Board name<input name="newboard" maxlength="60" value="${p.newBoard}" placeholder="e.g. Partner listings" autocomplete="off" aria-describedby="pj-nb-hint"></label><small id="pj-nb-hint" class="pj-about-note"${p.newBoard.trim()?html` hidden`:''}>Name the board to save.</small></div>`:html`<span></span>`}</div>${p.board_id==='new'?html`<fieldset class="ed-projects pj-stages" data-pj-stages>${pjStagesIn(p)}</fieldset>`:''}${pjOrgField(p)}<div class="ed-row"><label class="ed-field">Value<input name="value" value="${p.value??''}" placeholder="e.g. 12000" autocomplete="off" inputmode="decimal"></label><label class="ed-field">Expected close<input name="close_date" type="date" value="${p.close_date||''}"></label></div><fieldset class="ed-projects"><legend>People</legend><ul>${p.people.map(x=>html`<li><span title="${x.name}">${x.name}</span><button type="button" class="icon" data-pj-drop="${x.id}" aria-label="Take ${x.name} off">×</button></li>`)}</ul><input name="person" list="project-dialog-people" placeholder="Add a person" aria-label="Add a person" autocomplete="off"><datalist id="project-dialog-people">${pick.slice(0,1500).map(x=>html`<option value="${x.name}"></option>`)}</datalist></fieldset><div class="ed-row"><label class="ed-field">Done when<input name="condition" maxlength="140" value="${p.condition||''}" placeholder="e.g. Listing is live with a link to us" autocomplete="off"></label><label class="ed-field">Proof<select name="proof"><option value="link"${p.proof==='message'?'':html` selected`}>A live page</option><option value="message"${p.proof==='message'?html` selected`:''}>Their message</option></select></label></div><label class="ed-field">Notes<textarea name="notes" rows="3" maxlength="4000">${p.notes||''}</textarea></label>${p.node_id?html`<div class="pj-end" role="group" aria-label="End it">${p.outcome?html`<button type="button" class="ghost" data-pj-reopen>Reopen</button>`:deal?html`<button type="button" class="ghost" data-pj-outcome="won">Won</button><button type="button" class="ghost" data-pj-outcome="lost">Lost</button>`:html`<button type="button" class="ghost" data-pj-outcome="won">${t('Done')}</button>`}<button type="button" class="ghost" data-pj-archive>${p.archived?'Restore':'Archive'}</button><button type="button" class="ghost danger" data-pj-ask-delete>Delete…</button></div>`:''}${p.node_id?'':html`<p class="ed-note">A move by hand stands until a newer message moves it.</p>`}${pjErr}<div class="ed-actions"><span class="grow"></span><button type="button" class="ghost" data-pj-close>Cancel</button><button class="primary"${p.mode==='edit'&&!pjDirty(p)?html` disabled`:''}>${p.node_id?'Save':'Add project'}</button></div>`)}
const pjSync=()=>{const f=$('#project-form').elements;if(!pj||!f.name)return;pj.name=f.name.value;if(f.orgq)pj.orgq=f.orgq.value;pj.value=f.value.value;pj.close_date=f.close_date.value;pj.notes=f.notes.value;if(f.about)pj.about=f.about.value;if(f.stage)pj.stage=f.stage.value;if(f.newboard)pj.newBoard=f.newboard.value;if(f.condition){pj.condition=f.condition.value;pj.proof=f.proof.value}};
async function pjDone(r,say){$('#project-dialog').close();graphMineBoards=null;toast(say);
 if(graphNode&&r?.deleted){graphNode='';history.replaceState(null,'','#graph=projects');await people('');return}
 await people(graphNode,true);if(!graphNode)boardRedraw()}
async function pjEnd(node,outcome,reason){return graphPost('project_outcome',{node_id:node,outcome,reason})}
// Saves what the form says: a new board first, then the project goes on it
async function pjKeep(p){const m=pjMissing(p);if(m)throw Error(m);if(p.board_id==='new'){
  const i=$('#project-form [name="newstage"]');if(i)pjStageAdd(i);  /* a stage typed but not added yet counts */
  const stages=p.newStages.map(name=>({name})),nb=await graphPost('board_save',{name:p.newBoard.trim(),stages,side:true,about:''});
  p.board_id=nb.board_id;p.stage='';  /* none: the project goes on the board's first stage, whatever its stages */(graphMineBoards||=[]).push({id:nb.board_id,name:nb.name,stages})}
 const r=await graphPost('project_save',{node_id:p.node_id||undefined,name:p.name.trim(),board_id:p.board_id||null,stage:p.board_id?p.stage:'',org:p.orgSet?p.org_node?.id||'':undefined,value:String(p.value??'').trim(),close_date:p.close_date||'',notes:p.notes,people:p.people.map(x=>x.id),...((p.condition||'').trim()!==(p.condition0||'')||p.condition&&(p.proof||'link')!==(p.proof0||'link'))&&{condition:(p.condition||'').trim(),proof:p.proof||'link'}});
 if(p.node_id&&p.about.trim()!==(p.about0?.text||''))await graphPost('project_about',{node_id:p.node_id,op:'edit',text:p.about.trim()});  // the owner's, until Keep it updated
 return r}
// Won, Lost, Done, Reopen and Archive in the form: what was changed there is saved first, never dropped
const pjKeepEdits=p=>pjSnap(p)!==p.snap&&pjKeep(p);
async function pjArchive(node,archived){await graphPost('project_archive',{node_id:node,archived});toast(archived?'Archived. A new message about it brings it back.':'Restored.');graphMineBoards=null;await people(graphNode,true)}
$('#project-form').addEventListener('change',e=>{if(!pj)return;const t=e.target;if(t.name==='newstage')pjStageAdd(t);
 if(t.name==='board'){pjSync();pj.board_id=t.value==='new'?'new':t.value?+t.value:null;const b=(graphMineBoards||[]).find(x=>x.id===pj.board_id);pj.stage=b?.stages[0]?.name||'';pjDraw();
  if(pj.board_id!=='new'){pjFocus('[name="board"]');return}
  // + New board: straight into its name, so the keyboard opens on a phone. Again just after, in case the native picker
  // took focus back as it closed; never off a field the owner went on to.
  const go=()=>{const i=$('#project-form [name="newboard"]'),a=document.activeElement;if(!i||a===i||(a&&a!==document.body&&a.name!=='board'))return;i.focus();i.closest('div').scrollIntoView({block:'nearest'})};go();setTimeout(go,60)}});
$('#project-form').addEventListener('input',pjChk);$('#project-form').addEventListener('change',pjChk);
$('#project-form').addEventListener('input',e=>{if(pj&&e.target.name==='orgq'){const q=e.target.value.trim(),x=pj.orgHits.find(x=>x.name.toLowerCase()===q.toLowerCase());
  if(x&&e.inputType!=='insertText'){pjOrgPick(x);pjFocus('[data-pj-org-drop]');return}pjOrgNew();clearTimeout(pjOrgFind.t);pjOrgFind.t=setTimeout(()=>pjOrgFind(q),200);return}
 if(pj&&e.target.name==='newstage')pj.stagesMine=true;  /* a stage being typed: no suggestion over it */
 if(pj&&e.target.name==='newboard'){clearTimeout(pjStagesAsk.t);pjStagesAsk.t=setTimeout(pjStagesAsk,600)}
 if(pj&&!pj.node_id&&e.target.name==='name')recDupesSoon($('#project-form'),'project');if(!pj||e.target.name!=='person')return;const v=e.target.value.trim().toLowerCase(),x=graphPeopleNames.find(x=>x.name.toLowerCase()===v);
 if(x&&!pj.people.some(y=>y.id===x.id)){pjSync();pj.people.push({id:x.id,name:x.name});pjDraw();pjFocus('[name="person"]')}});
$('#project-form').addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.name==='person')e.preventDefault();
 if(e.key==='Enter'&&e.target.name==='newstage'){e.preventDefault();pjStageAdd(e.target);pjFocus('[name="newstage"]')}
 if(e.key==='Enter'&&e.target.name==='orgq'&&pj){e.preventDefault();const q=e.target.value.trim(),x=pj.orgHits.find(x=>x.name.toLowerCase()===q.toLowerCase())||(pj.orgHits.length===1?pj.orgHits[0]:null);if(x){pjOrgPick(x);pjFocus('[data-pj-org-drop]')}}});
// p, not pj, after a wait: closing the dialog while a call is on its way sets pj to null (its close below), and the
// call still finishes
$('#project-form').addEventListener('click',async e=>{const b=e.target.closest('button'),p=pj;if(!b||!p)return;pjSync();
 const err=$('#project-form [data-pj-error]'),say=t=>{if(err){err.textContent=t;err.hidden=false}};
 try{if(b.hasAttribute('data-pj-close')){$('#project-dialog').close();return}
  if(b.dataset.pjStageDrop){pj.newStages.splice(+b.dataset.pjStageDrop,1);pj.stagesMine=true;pjStagesDraw();pjFocus('[name="newstage"]');return}
  if(b.dataset.pjDrop){pj.people=pj.people.filter(x=>x.id!==b.dataset.pjDrop);pjDraw();pjFocus('[name="person"]');return}
  if(b.hasAttribute('data-pj-org-drop')){pj.org_node=null;pj.orgSet=true;pj.orgHits=[];pjDraw();pjFocus('[name="orgq"]');return}
  if(b.hasAttribute('data-pj-org-new')){const q=(pj.orgq||'').trim(),site=/^[^\s@]+\.[a-z]{2,}$/i.test(q)?q:'';if(!q)return;b.disabled=true;
   const r=await graphPost('graph_new',{kind:'org',name:site?cap(site.replace(/^(https?:\/\/)?(www\.)?/i,'').split('.')[0]):q,website:site});graphMineBoards=null;if(pj===p){pjOrgPick({id:r.node_id,name:r.name});pjFocus('[data-pj-org-drop]')}return}
  if(b.dataset.pjOutcome){const m=pjMissing(p);if(m)return say(m);pj.mode=b.dataset.pjOutcome;pjDraw();pjFocus('[name="reason"]');return}
  if(b.hasAttribute('data-pj-ask-delete')){pj.mode='delete';pjDraw();pjFocus('[data-pj-delete]');return}
  if(b.hasAttribute('data-pj-about-auto')){b.disabled=true;const r=await graphPost('project_about',{node_id:p.node_id,op:'auto'});p.about0=r.about||null;p.about=r.about?.text||'';if(pj===p)pjDraw();people(graphNode,true);return}
  if(b.hasAttribute('data-pj-reopen')){b.disabled=true;await pjKeepEdits(p);await pjEnd(p.node_id,null,'');pjDone(null,'Reopened.');return}
  if(b.hasAttribute('data-pj-archive')){b.disabled=true;await pjKeepEdits(p);if(pj===p)$('#project-dialog').close();await pjArchive(p.node_id,!p.archived);return}
  if(b.hasAttribute('data-pj-delete')){b.disabled=true;const r=await graphPost('project_delete',{node_id:pj.node_id});pjDone(r,`Deleted ${r.deleted}.`)}}catch(x){errCaught(x);b.disabled=false;say(x.message)}});
$('#project-form').addEventListener('submit',async e=>{e.preventDefault();const p=pj;if(!p)return;const err=$('#project-form [data-pj-error]'),say=t=>{err.textContent=t;err.hidden=false};
 const btn=e.submitter||$('#project-form button.primary');btn.disabled=true;
 try{if(/won|lost/.test(p.mode)){const reason=$('#project-form').elements.reason.value.trim();await pjKeepEdits(p);const r=await pjEnd(p.node_id,p.mode,reason);pjDone(r,p.mode==='lost'?'Marked lost.':r?.deal===false?t('Project marked done.'):'Marked won.');return}
  pjSync();const r=await pjKeep(p);
  if(r.created&&p.board_id){const b=(graphMineBoards||[]).find(x=>x.id===p.board_id);if(b){boardShown=b.name;sideStore.set('board-shown',b.name)}}
  if(r.created&&p.from!=='board'){$('#project-dialog').close();graphMineBoards=null;toast(`Added ${r.name}.`);return recShow(r.node_id)}
  pjDone(r,r.created?`Added ${r.name}.`:'Saved.')}catch(x){errCaught(x);say(x.message)}finally{btn.disabled=false}});
$('#project-dialog').addEventListener('close',e=>{if(!e.currentTarget.open)pj=null});
// New person and New organization: a short form (a name; for a person their email and organization, for an
// organization its website). Ones already in the Graph that look like what is typed show as "Already in your Graph?",
// each a link that opens it; the Machine also hands back the one there for the same address or website. Saving opens
// the new page. "Same person as…" on a person's page uses the same dialog to merge two people.
let rec=null;
const REC={person:{title:'New person',add:'Add person',fields:[['name','Name','e.g. Ada Lovelace'],['email','Email','ada@example.com'],['org','Organization','e.g. Acme']]},
 org:{title:'New organization',add:'Add organization',fields:[['name','Name','e.g. Acme'],['website','Website','acme.com']]},
 same:{title:'Same person as…',add:'Merge',fields:[['name','Who else is it?','A name from your Graph']]}};
async function recOpen(kind,o={}){const d=$('#record-dialog'),f=$('#record-form'),r=REC[kind];if(!r)return;rec={kind,seq:0,...o};
 if(kind==='same'){try{await pjData()}catch{}}
 setHTML(f,html`<div class="snooze-heading"><h2 id="record-dialog-title">${r.title}</h2><button type="button" data-rec-close aria-label="Close">×</button></div>${kind==='same'?html`<p class="ed-note">${o.name||''} and the person you pick become one, with all their messages. Undo is under Joined on the page.</p>`:''}${r.fields.map(([k,label,ph],i)=>html`<label class="ed-field">${label}${i?html` <span class="muted">(optional)</span>`:''}<input name="${k}" placeholder="${ph}" autocomplete="off"${k==='email'?html` type="email" inputmode="email"`:k==='website'?html` inputmode="url"`:''}${i?'':html` maxlength="100"`}${kind==='same'?html` list="record-dialog-people"`:''}></label>`)}${kind==='same'?html`<datalist id="record-dialog-people">${graphPeopleNames.filter(x=>x.id!==o.id).slice(0,1500).map(x=>html`<option value="${x.name}"></option>`)}</datalist>`:''}<div class="ed-dupes" data-rec-dupes role="status" hidden></div><p class="ed-note warn" data-rec-error role="alert" hidden></p><div class="ed-actions"><span class="grow"></span><button type="button" class="ghost" data-rec-close>Cancel</button><button class="primary">${r.add}</button></div>`);
 if(!d.open)d.showModal();f.elements.name.focus()}
// Open a page in the Graph from anywhere (a dialog, the "+" menu on another tab)
const recShow=id=>{if($('#people').hidden)location.hash=graphHash(id);else graphOpen(id)};
const DUPE_KIND={person:'person',org:'org',project:'project'};
function recDupesSoon(f,kind){clearTimeout(recDupesSoon.t);recDupesSoon.t=setTimeout(()=>recDupes(f,kind),250)}
async function recDupes(f,kind){const box=f.querySelector('[data-rec-dupes]');if(!box||!DUPE_KIND[kind])return;const seq=recDupes.seq=(recDupes.seq||0)+1;
 const asks=[f.elements.email?.value,f.elements.website?.value,f.elements.name?.value].map(v=>String(v||'').trim()).filter(v=>v.length>=3);let hits=[];
 for(const q of asks){try{const r=await request('api/graph?q='+encodeURIComponent(q));hits.push(...(r.found||[]).filter(n=>n.kind===DUPE_KIND[kind]||kind==='person'&&n.kind==='me'&&q.includes('@')))}catch{}}
 if(seq!==recDupes.seq||!box.isConnected)return;hits=[...new Map(hits.map(n=>[n.id,n])).values()].slice(0,3);
 const sub=n=>n.kind==='person'?((n.ids||[]).find(i=>i.startsWith('email:'))||'').slice(6):n.kind==='org'?n.domain||'':n.state||'';
 setHTML(box,hits.some(n=>n.kind==='me')?html`<p>That’s your own address.</p><button type="button" class="link" data-rec-open="me">About you</button>`:hits.length?html`<p>Already in your Graph?</p>${hits.map(n=>html`<button type="button" class="link" data-rec-open="${n.id}">${n.name}${sub(n)?html`<small>${sub(n)}</small>`:''}</button>`)}`:'');box.hidden=!hits.length}
$('#record-form').addEventListener('input',e=>{const er=e.currentTarget.querySelector('[data-rec-error]');if(er)er.hidden=true;if(rec&&rec.kind!=='same'&&['name','email','website'].includes(e.target.name))recDupesSoon($('#record-form'),rec.kind)});
for(const id of ['#record-form','#project-form'])$(id).addEventListener('click',e=>{const o=e.target.closest('[data-rec-open]');if(!o)return;e.preventDefault();e.target.closest('dialog').close();recShow(o.dataset.recOpen)});
$('#record-form').addEventListener('click',e=>{if(e.target.closest('[data-rec-close]'))$('#record-dialog').close()});
$('#record-form').addEventListener('submit',async e=>{e.preventDefault();if(!rec)return;const f=e.target,err=f.querySelector('[data-rec-error]'),say=t=>{err.textContent=t;err.hidden=false},btn=f.querySelector('button.primary');
 const v=k=>String(f.elements[k]?.value||'').trim();if(!v('name'))return say(rec.kind==='same'?'Pick someone from the list.':'Give them a name.');
 btn.disabled=true;err.hidden=true;
 try{if(rec.kind==='same'){const other=graphPeopleNames.find(x=>x.name.toLowerCase()===v('name').toLowerCase()&&x.id!==rec.id);if(!other)return say('Pick someone from the list.');
   await graphPost('graph_same',{a:rec.id,b:other.id,same:true});$('#record-dialog').close();toast('Merged.');graphMineBoards=null;return people(graphNode,true)}
  const r=await graphPost('graph_new',{kind:rec.kind,...Object.fromEntries(REC[rec.kind].fields.map(([k])=>[k,v(k)]))});
  $('#record-dialog').close();graphMineBoards=null;toast(r.yours?'That’s your own address. It’s in About you.':r.existing?`${r.name} is in your Graph already.`:`Added ${r.name}.`);recShow(r.node_id)}
 catch(x){errCaught(x);say(x.message)}finally{btn.disabled=false}});
$('#record-dialog').addEventListener('close',e=>{if(!e.currentTarget.open)rec=null});  // a close event comes later: the dialog may be open again by then
// New person, organization or project from a Graph page's head; New card, Same person as… and Delete on a page
document.addEventListener('click',async e=>{const n=e.target.closest('[data-graph-new]');if(n){e.preventDefault();return n.dataset.graphNew==='project'?pjOpen({}):recOpen(n.dataset.graphNew)}
 const t=e.target.closest('[data-card-here],[data-take-care-project],[data-same-as],[data-org-delete]');if(!t||!t.closest('#people-view'))return;e.preventDefault();t.closest('details')?.removeAttribute('open');
 const name=$('#people-view .graph-detail>.name-row h3')?.textContent||'';
 if(t.hasAttribute('data-card-here'))return newTodo({about:[{id:graphNode,name}]});
 if(t.hasAttribute('data-take-care-project'))return lazyOpen('care',()=>careOpen(name,'work'));
 if(t.hasAttribute('data-same-as'))return recOpen('same',{id:graphNode,name});
 if(!confirm(`Delete ${name}? Its notes and details go too.`))return;t.disabled=true;
 try{await graphPost('graph_org_delete',{node_id:graphNode});toast(`Deleted ${name}.`);graphBack('orgs')}catch(err){errCaught(err);t.disabled=false;toast(err.message,true)}});
// Everywhere a project can be made or changed: the board, a lane's + Add, a tile's ⋯, the list, a project's page, a person or organization
document.addEventListener('click',async e=>{const t=e.target.closest('[data-proj-new],[data-proj-new-here],[data-proj-edit],[data-proj-outcome],[data-proj-archive],[data-proj-reopen],[data-proj-delete],[data-proj-keep],[data-board-default],[data-fit-add],[data-fit-skip],[data-fit-bulk]');
 if(!t||!t.closest('#people-view,#page-head'))return;e.stopPropagation();e.preventDefault();t.closest('details:not(.board-fits)')?.removeAttribute('open');  // a menu closes; the review list stays open
 try{if(t.hasAttribute('data-proj-new'))return pjOpen({stage:t.dataset.projStage||'',from:t.closest('.proj-board')?'board':''});
  if(t.hasAttribute('data-proj-new-here')){const n=graphNode||'',name=$('#people-view .person-head h3')?.textContent||'';return pjOpen(n.startsWith('org:')?{org:{id:n,name}}:{person:{id:n,name}})}
  if(t.dataset.projEdit)return pjOpen({node:t.dataset.projEdit,boardPick:t.hasAttribute('data-proj-board')});
  if(t.dataset.projOutcome)return pjOpen({node:t.dataset.projNode,mode:t.dataset.projOutcome});
  if(t.dataset.projDelete)return pjOpen({node:t.dataset.projDelete,mode:'delete'});
  if(t.dataset.projReopen){await pjEnd(t.dataset.projReopen,null,'');toast('Reopened.');return people(graphNode,true)}
  if(t.dataset.projArchive)return pjArchive(t.dataset.projArchive,!t.hasAttribute('data-restore'));
  if(t.dataset.projKeep){t.disabled=true;await graphPost('project_split',{op:'keep',node_id:t.dataset.projKeep});return people(graphNode,true)}
  if(t.dataset.boardDefault){await graphPost('board_default',{board_id:+t.dataset.boardDefault});toast('Projects opens on this board now.');return people('',true)}
  if(t.dataset.fitAdd||t.dataset.fitSkip)return await fitsDecide(t,+t.dataset.fitBoard,[t.dataset.fitAdd||t.dataset.fitSkip],!!t.dataset.fitAdd);
  if(t.dataset.fitBulk){const box=t.closest('.board-fits'),b=+t.dataset.fitBoard,picked=fitsPicked.get(b),ids=picked?.size?[...picked]:[...box.querySelectorAll('[data-fit-add]')].map(x=>x.dataset.fitAdd);if(ids.length)return await fitsDecide(t,b,ids,t.dataset.fitBulk==='add')}}
 catch(err){errCaught(err);t.disabled=false;toast(err.message,true)}},true);
// A tile from the keyboard: Enter opens it, E edits it
$('#people-view').addEventListener('keydown',e=>{const t=e.target.closest?.('.proj-board .tile:not(.team)');if(t&&e.target===t&&(e.key==='e'||e.key==='E')&&!e.metaKey&&!e.ctrlKey&&!e.altKey){e.preventDefault();pjOpen({node:t.dataset.node})}});
document.addEventListener('click',e=>{const b=e.target.closest('[data-proj-split]');if(b)lazyOpen('split',()=>splOpen(b))});
