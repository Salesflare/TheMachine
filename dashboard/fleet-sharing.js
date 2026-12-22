const sharedWhen=at=>{if(!at)return 'soon';const d=new Date(at);return isNaN(d)||d<=new Date()?'soon':'from '+localeDate(d,DL,{weekday:'short'})+' '+fmtHM(d)};
// What the sharing review sorted the Work threads into (shared_graph), each with where it goes; the title says what it is
const SHARED_TILES=[['client','Client','goes to the team','Threads with clients and partners'],['sensitive','Sensitive','not shared','Deals, HR, legal, health, money or security'],
 ['unsure','Not sure','you choose','Could be client work. Stays with you until you choose.'],['personal','Personal','not shared','Personal mail'],
 ['internal','Internal','not shared','Threads with only your colleagues on them'],['other','Not client','not shared','Receipts, alerts, newsletters and other mail']];
function sharedStatus(g,d){
 if(!g)return 'Sharing starts once your Machine is confirmed in this Fleet.';
 if(g.paused?.default)return 'Off. Nothing from your Graph is shared with the team. It\'s experimental, so it starts off until an admin turns it on.';
 if(g.paused)return t('Off for everyone, turned off by {}. Nothing new goes.',g.paused.by)+(g.paused.removed?' '+t('What went was removed from the team\'s Machines.'):d?.sent?' '+t(['The team still has {} thread from before.','The team still has {} threads from before.'],d.sent):'');
 if(!g.confirmed)return teamWaitLine(g)+' '+t('Nothing goes until then.');
 if(g.off==='off')return 'Your Work isn\'t shared now. What went before stays with the team.';
 if(g.teammates===0)return 'Nothing goes until a teammate\'s Machine is confirmed.';
 if(!g.started)return 'Starts within the hour. Keep anything private first.';
 return 'On. Client threads go about an hour after they\'re sorted.'}
const sharedTitle=x=>x.event_id?html`<button type="button" class="shared-read ell" data-shared-read="${x.event_id}" title="${x.title}">${x.title||'(no subject)'}</button>`:html`<span class="ell" title="${x.title}">${x.title||'(no subject)'}</span>`;
const sharedRow=(x,act)=>html`<li class="shared-row"><span class="grow">${sharedTitle(x)}<small class="muted">${[x.why,x.at&&shortDay(x.at)].filter(Boolean).join(' · ')}</small></span>${act}</li>`;
const CONN_LABEL=serviceField('sharing');  // a connection's name in Your connections, else its short name (machine/services.py)
// d: the overview, or null while it comes (drawn first: its tiles at their size, its lists one Loading… box). With sharing
// off nothing goes (machine/shared_graph/core.py _graph_fleet), so nothing here counts, lists or asks about what would
function sharedHTML(work,g,d){const n=x=>d?Number(x||0).toLocaleString(DL):'\u00a0',fleet=work.id;
 const h=[html`<div class="fleet-box shared-status"><h3>${t('What\'s shared with {}',work.name)}</h3><p class="sub">${t(sharedStatus(g,d))}</p>`];
 const on=!g?.paused;
 if(g)h.push(html`<div class="shared-switch"><span class="grow"><strong>Share the Graph in this Fleet</strong><span class="exp-tag">Experimental</span><small>${[t(on?'On for everyone.':'Off for everyone.'),t('New and still changing.'),g.admin?'':t('Only an admin can change this.')].filter(Boolean).join(' ')}</small></span><button type="button" class="lookup-switch" role="switch" aria-checked="${on}" aria-label="Share the Graph in this Fleet" data-graph-switch="${fleet}"${g.admin?'':html` disabled`}></button></div>${g.admin&&on?html`<div class="shared-off-ask"${sharedAsking[work.id]?'':html` hidden`}><p><strong>Turn off sharing for everyone?</strong></p><p class="fleet-fine muted">Nothing new goes. What went stays on teammates' Machines, unless you remove it. Someone may have read it already.</p><div class="actions"><button type="button" class="primary" data-graph-pause="${fleet}" data-on="1">Turn off</button><button type="button" class="ghost" data-graph-pause="${fleet}" data-on="1" data-remove="1">Turn off and remove shared data</button><button type="button" class="ghost" data-off-cancel>Cancel</button></div></div>`:''}`);
 const req=g?.require||[],REQ={mail:'Work email',calendar:'Work calendar'};
 if(g?.admin)h.push(html`<div class="shared-require"><strong>Required by the Fleet</strong><small>Members can't turn these off. Threads they keep private stay private.</small>${Object.entries(REQ).map(([k,l])=>html`<label><input type="checkbox" data-graph-require="${k}" data-fleet="${fleet}"${req.includes(k)?html` checked`:''}> ${l}</label>`)}</div>`);
 else if(req.length)h.push(html`<p class="fleet-fine">${t(req.length>1?'{} requires your Work email and Work calendar.':req[0]==='mail'?'{} requires your Work email.':'{} requires your Work calendar.',work.name)} ${t('They belong to the company. Threads you keep private stay private.')}</p>`);
 h.push(html`${on?html`<div class="shared-tiles"${d?'':html` aria-busy="true"`}>${SHARED_TILES.map(([k,label,hint,about])=>html`<div class="shared-tile" title="${t(about)}"><b>${n(d?.sorted[k])}</b><span>${t(label)}</span><small>${t(hint)}</small></div>`)}<div class="shared-tile"><b>${n(d?.unsorted)}</b><span>Not sorted yet</span><small>stays with you</small></div><div class="shared-tile sent"><b>${n(d?.sent)}</b><span>Sent</span><small>threads the team has</small></div></div>`:''}</div>`);
 const wk=on&&g?.week||{};
 if(wk.no_files)h.push(html`<p class="fleet-fine">${t('{} threads went without their attachments: your mailbox didn’t give them.',wk.no_files)}</p>`);
 if(wk.too_large)h.push(html`<p class="fleet-fine">${t('{} threads are too large to share.',wk.too_large)}</p>`);
 const conns=g?.connections||[];
 if(conns.length)h.push(html`<div class="fleet-box shared-conns"><h3>Your connections</h3><p class="sub">${on?t('What feeds {}\'s Graph. {}\'s Work starts on. Other companies\' start off. Personal never goes.',work.name,work.name):t('What would feed {}\'s Graph once sharing is on. Personal never goes.',work.name)}</p><ul class="list shared-list">${conns.map(c=>html`<li class="shared-row"><span class="grow"><span class="ell">${CONN_LABEL[c.service]||(c.service?service(c.service):'Connection')}${c.name||c.email?' · '+(c.name||c.email):''}</span><small class="muted">${c.personal?t('Personal, never shared'):c.required?t('Required by {}',work.name):t(c.company?'Work':c.on&&on?'Other company, shared':'Other company, not shared')}</small></span>${c.personal?'':html`<button type="button" class="lookup-switch" role="switch" aria-checked="${!!c.on}" aria-label="${t('Share {}',c.email||c.service)}" data-graph-conn="${c.id}" data-fleet="${fleet}"${c.required?html` disabled`:''}></button>`}</li>`)}</ul></div>`);
 const pv=d?.preview;
 if(!d&&g&&on&&!g.started)h.push(html`<div class="fleet-box shared-first" aria-busy="true"><h3>Before the first share</h3><p class="muted">Loading…</p></div>`);
 if(pv&&g&&on&&!g.started)h.push(html`<div class="fleet-box shared-first"><h3>Before the first share</h3><p class="sub">${pv.threads?t(['{} client thread with these organizations goes to the team. Keep any private first.','{} client threads with these organizations go to the team. Keep any private first.'],pv.threads):t('No client threads to share yet.')}</p>${pv.orgs.length?html`<ul class="list shared-list">${pv.orgs.map(o=>sharedRow({title:o.name,why:t(['{} thread','{} threads'],o.threads)},html`<button type="button" class="ghost" data-shared-rule="${o.key}" data-name="${o.name}" data-choice="private">Keep private</button>`))}</ul>${pv.more?html`<p class="fleet-fine muted">${t('And {} more.',pv.more)}</p>`:''}`:''}<div class="actions"><button type="button" class="ghost" data-graph-start="${fleet}">Share now</button></div><p class="fleet-fine muted">It goes by itself within the hour. Nothing to confirm.</p></div>`);
 h.push(html`<details class="fleet-box shared-how"${g?.started?'':html` open`}><summary><h3>How sharing works</h3></summary><dl class="shared-facts">${[
  ['Goes','Work records and client threads, with attachments.'],
  ['Sensitive','Deals, HR and hiring, legal, health, money, security. Nothing of it goes.'],
  ['Never','Personal mail, receipts, alerts and newsletters, internal threads with only colleagues, and what you keep private.'],
  ['Not sure','Stays with you until you choose.'],
  ['Shared boards','The people you pick get each project\'s full timeline: email, meetings, Intercom, chats, to-dos and moves.'],
  ['Who sees it',t('Confirmed Machines in {}. The Network can\'t read it.',work.name)],
  ['Someone leaves','They get nothing new. What they had stays.']].map(([k,v])=>html`<div><dt>${t(k)}</dt><dd>${t(v)}</dd></div>`)}</dl><p class="fleet-fine"><a class="learn" href="${HELP}team-graph" target="_blank" rel="noopener">Learn more</a></p></details>`);
 if(!d)return html`${h}${html`<div class="fleet-box shared-out" aria-busy="true"><p class="muted">Loading…</p></div>`}`;
 if(on&&d.unsure.length)h.push(sharedAskHTML(d));
 const shown=sharedShown[work.id]||20,list=d.threads;
 if(on)h.push(html`<div class="fleet-box shared-out"><h3>${g?.started?'Shared':'Goes within the hour'} <span class="count">${n(d.shared+d.waiting)}</span></h3>${list.length?html`<ul class="list shared-list">${list.slice(0,shown).map(x=>sharedRow(x,html`<button type="button" class="ghost" data-shared-set="${x.event_id}" data-share="only_you"${g?.started?'':html` data-before="1"`}>${g?.started?'Unshare':'Keep private'}</button>`))}</ul>${list.length>shown||d.more?html`<button type="button" class="quiet" data-shared-more="${fleet}">Show more</button>`:''}`:html`<p class="muted">Nothing yet.</p>`}</div>`);
 const rules=d.rules.map(r=>html`<li class="shared-row"><span class="grow"><span class="ell">${r.name||r.key}</span><small class="muted">${r.choice==='private'?'Always only you':'Always share client threads'} · ${r.key}</small></span><button type="button" class="ghost" data-shared-rule="${r.key}" data-choice="none">Remove</button></li>`);
 const recs=d.records.map(r=>html`<li class="shared-row"><span class="grow"><span class="ell">${r.name}</span><small class="muted">${({org:'Organization',person:'Person',project:'Project'})[r.kind]||'Record'} and its threads</small></span><button type="button" class="ghost" data-shared-record="${r.node_id}">Share again</button></li>`);
 const hand=d.by_hand.map(x=>sharedRow(x.shared_with?.length?{...x,why:t('Only you and {}',namesLine(x.shared_with))}:x,html`<button type="button" class="ghost" data-shared-set="${x.event_id}" data-share="team">Share</button>`));
 h.push(html`<div class="fleet-box shared-kept"><h3>Kept private</h3>${rules.length||recs.length||hand.length?html`<ul class="list shared-list">${rules}${recs}${hand}</ul>`:html`<p class="muted">Nothing yet. Tap Team or Only you on any thread in the Graph.</p>`}</div>`);
 const ST={sharing:on?'Sharing':'Shared before',not_started:'Not shared yet',off:'Stopped, with an admin\'s OK',removed:'Taken out'};
 if(g?.admin)h.push(html`<div class="fleet-box shared-people"><h3>Teammates</h3><p class="sub">Who shares with ${work.name}. Only an admin sees this.</p>${(g.people||[]).length?html`<ul class="list shared-list">${g.people.map(p=>html`<li class="shared-row"><span class="grow"><span class="ell">${p.name}</span><small class="muted">${ST[p.state]||''}</small></span>${p.state==='removed'?html`<button type="button" class="ghost" data-graph-remove="${p.member}" data-back="1">Share again</button>`:html`<button type="button" class="ghost" data-graph-remove="${p.member}">Take out</button>`}</li>`)}</ul>`:''}</div>`);
 return html`${h}`}
// Share these?: what the review was unsure of, in groups of the same kind (shared_graph.unsure_groups), each with the
// choice the review suggests first. One tap decides a group; open it to leave threads out and choose for them later.
// Share with team goes to everyone in the Fleet; Share with… only to the teammates picked (sensitive ones too).
const SHARE_PICK={team:'Share with team',people:'Share with…',private:'Keep private'},sharedGroupOpen=new Set();  // groups the owner opened stay open through a reload
document.addEventListener('toggle',e=>{const d=e.target;if(d?.classList?.contains('shared-group-list')){const k=d.closest('.shared-group')?.dataset.sharedGroup??'';d.open?sharedGroupOpen.add(k):sharedGroupOpen.delete(k)}},true);
function sharedAskHTML(d){const who=(d.teammates||[]).length,groups=d.groups?.length?d.groups:[{name:'',suggest:null,count:d.unsure.length}];
 // One primary per box: the first group's suggestion
 const lead=groups.find(g=>g.suggest&&d.unsure.some(x=>(x.group||'')===g.name));
 return html`<div class="fleet-box shared-ask"><h3>Share these?</h3><p class="sub">Not sure these are client work. They stay with you until you choose.</p><p class="fleet-fine muted">Share with team goes to everyone in the Fleet. Share with… goes only to the teammates you pick.</p>${groups.map(g=>{
  const rows=d.unsure.filter(x=>(x.group||'')===g.name);if(!rows.length)return '';
  const order=[...(g.suggest?[g.suggest]:[]),...['team','people','private'].filter(k=>k!==g.suggest)].filter(k=>k!=='people'||who);
  return html`<section class="shared-group" data-shared-group="${g.name}"><div class="shared-group-head"><strong class="ell">${g.name||t('Other threads')}</strong><span class="count">${Number(g.count).toLocaleString(DL)}</span></div>${g.suggest?html`<small class="muted shared-suggest">${t('Suggested: {}',t(SHARE_PICK[g.suggest]))}</small>`:''}<div class="actions">${order.map(k=>html`<button type="button" class="${k===g.suggest&&g===lead?'primary':'ghost'}" data-shared-many="${k}">${t(SHARE_PICK[k])}</button>`)}</div><details class="shared-group-list"${sharedGroupOpen.has(g.name)?html` open`:''}><summary>${t(['Show {} thread','Show {} threads'],rows.length)}</summary><ul class="list shared-list">${rows.map(x=>html`<li class="shared-row shared-pick"><input type="checkbox" checked value="${x.event_id}" data-shared-pick aria-label="${x.title||'(no subject)'}"><span class="grow">${sharedTitle(x)}<small class="muted">${[x.company||x.with,shortDay(x.at)].filter(Boolean).join(' · ')}</small></span></li>`)}</ul></details></section>`})}</div>`}
async function sharedFill(fleet,quiet){const el=$('#fleet-view').querySelector(`[data-shared-fleet="${CSS.escape(fleet)}"]`);if(!el)return;
 const work=(fleetData?.fleets||[]).find(x=>x.id===fleet),g=(fleetData?.shared?.graph||[]).find(s=>s.fleet===fleet);
 const paint=()=>{setHTML(el,sharedHTML(work,g,sharedData[fleet]))};
 if(quiet||!sharedData[fleet])paint();  // the kept overview, or what doesn't wait on it, at once
 try{sharedData[fleet]=await request('api/graph?view=shared&fleet='+encodeURIComponent(fleet));paint()}catch(err){errCaught(err);setHTML(el,html`<p class="error">${err.message}</p>`)}}
fleetOn('change',async e=>{const t=e.target;if(!t.matches?.('[data-graph-require]'))return;const box=t.closest('.shared-require'),fleet=t.dataset.fleet;
 if(t.checked){const what=t.dataset.graphRequire==='mail'?'Work email':'Work calendar',name=sharedFleetName(fleet);
  if(!await shareConsent(`Require everyone's ${what}?`,[`Members can't turn off their ${name} ${what} for the team's Graph. They see that ${name} requires it.`,
   'Personal, sensitive and automated mail still never goes, and anyone can keep a thread private.',
   ...((fleetData?.shared?.graph||[]).find(x=>x.fleet===fleet)?.paused?.default?[`This turns on sharing in ${name}.`]:[])],
   `Only accounts on ${name}'s own domains. As an admin, you confirm ${name} has told its people.`,'Require it')){t.checked=false;return}}
 const require=[...box.querySelectorAll('[data-graph-require]:checked')].map(i=>i.dataset.graphRequire);
 try{await graphPost('graph_policy',{fleet,require});toast(require.length?'Required for everyone in the Fleet.':'Nothing required.');await sharedLoad(fleet,true)}catch(err){errCaught(err);t.checked=!t.checked;toast(err.message,true)}});
fleetOn('change',e=>{const t=e.target,box=t.closest?.('.shared-group');if(!box||!t.matches('[data-shared-pick]'))return;
 const any=!!box.querySelector('[data-shared-pick]:checked');for(const x of box.querySelectorAll('[data-shared-many]'))x.disabled=!any});
