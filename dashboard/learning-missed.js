// Missed to-dos (Learning, How it's going): the weekly check of messages that got no to-do (machine/learning/missed_work.py). One
// number (the share that likely needed one, with its range; Few when only a couple are left), the misses it found to check (each opens the message and
// takes the owner's Real miss or Not a miss, kept on this Machine).
const MW_CHANNEL={email:'Email',message:'Message',meeting:'Meeting'};
const mwPct=v=>v==null?null:Math.round(100*v);
function missedNodes(m){if(!m)return [];const est=m.adjusted||m.raw;if(!est||est.rate==null)return [];
 const day=localeDate(new Date(m.at),DL,{day:'numeric',month:'short'});
 // each row opens its message in the dashboard's own viewer (openEvent: the email, the chat, the meeting) from Open or its
 // summary, when it is still kept; nothing when it isn't. A Real miss links to its to-do.
 const row=x=>{const id=Number(x.event_id),open=x.open?{type:'button','data-mw-open':id,'data-mw-title':x.title||''}:null;
  return make('div',{class:'mw-row'},make('span',{class:'grow'},make('small',{},t(MW_CHANNEL[x.channel]||'Message')+' · '+(x.area==='Personal'?t('Personal'):x.area??'')),
    open?make('button',{...open,class:'mw-what'},x.reason||t('Open')):x.reason||''),
  make('span',{class:'mw-acts'},open?make('button',{...open,class:'mw-link'},t('Open')):'',
   x.card?make('a',{href:'#card='+encodeURIComponent(x.card)},t('Open to-do')):'',
   make('button',{type:'button','data-mw-label':'real','data-mw-id':id,'aria-pressed':x.label==='real'},t('Real miss')),
   make('button',{type:'button','data-mw-label':'not','data-mw-id':id,'aria-pressed':x.label==='not'},t('Not a miss'))))};

 return [make('h3',{class:'q-h'},t('Missed to-dos')),make('p',{class:'learn-intro'},t('Each week I check a sample of messages that got no to-do. Last check {}.',day)),
  // under FEW misses left (m.few, after Not a miss): no percentage, the count it rests on
  make('div',{class:'q-tiles mw-tiles'},m.few?qTile(t('Few'),'Likely missed',t('{} of {} checked messages',m.left,m.sampled)):qTile(mwPct(est.rate),'Likely missed',t(['Of {} message with no to-do','Of {} messages with no to-do'],Number(m.population||0).toLocaleString(DL)),make('small',{class:'q-was'},t('Between {}% and {}%',mwPct(est.low),mwPct(est.high))))),
  ...m.misses?.length?[make('div',{class:'list mw-list'},m.misses.map(row))]:[]]}
// How it's going before enough decided to-dos (q.enough, QUALITY_ENOUGH in profile.py), when a share says nothing: one
// line on what it will show and how far along it is, the mascot as on other empty states, and the Change notes by kind.
function qualityWait(decided,enough,notes){const done=Math.min(decided,enough),line=t('{} of {} to-dos decided',done,enough);
 return [make('div',{class:'empty all-clear q-wait'},make('img',{class:'sticker',src:'brand/thinking.webp',alt:''}),make('div',{},make('strong',{},t('Too early for numbers.')),
  make('span',{},t('After {} decided to-dos, this shows how many were worth it, done, right the first try and sent as is.',enough)),
  make('span',{class:'fl-bar',role:'progressbar','aria-label':line,'aria-valuemin':'0','aria-valuemax':String(enough),'aria-valuenow':String(done)},make('i',{style:{width:Math.round(100*done/enough)+'%'}})),
  make('small',{class:'q-count'},line))),noteSplit(notes)].filter(x=>x!=='')}
// How it's going and Missed to-dos, drawn again from state
function noteSplit(n){if(!n)return'';const parts=[['style','style'],['fact','missing facts'],['continue','keep going'],['new_ask','new asks'],['unsorted','not sorted']].filter(([k])=>n[k]);
return parts.length?make('div',{class:'notes-split'},make('span',{},'What your Change notes asked for'),make('div',{},parts.map(([k,t])=>make('span',{class:`chip t-${{style:'lavender',fact:'amber',continue:'orange',new_ask:'mint',unsorted:'muted'}[k]}`},`${n[k]} ${t}`)))):''}
// How it's going (Learning): the last 30 days in four numbers, each saying what it counts (assistant.py quality():
// Worth it = acted on (Do it, Send or Done) of those decided, dismissed ones being the rest; Done = of the to-dos started
// with Do it that closed, the ones done (open ones named, counted once they close); First try = of those done, no
// correction; Sent as is = drafts sent without an edit, a Change or Try again first). Higher is better for all four. Then Worth it week by week (8 weeks, each bar its own %), the Change notes by kind, and Worth it per source.
const qPct=(a,b)=>b?Math.round(100*a/b):null;
function qWas(v,prev){if(v==null||prev==null)return'';return make('small',{class:'q-was'},v>prev?t('Up from {}% the 30 days before',prev):v<prev?t('Down from {}% the 30 days before',prev):t('Same as the 30 days before'))}
function qTile(value,name,means,was='',more=''){return make('div',{class:'q-tile'},make('span',{class:'q-name'},t(name)),make('b',{},value==null?'–':typeof value=='string'?value:value+'%'),make('small',{class:'q-means'},means),was,more)}
// Before enough decided to-dos (q.enough, QUALITY_ENOUGH in profile.py): qualityWait
function qualityNodes(q){const decided=q?(q.worth_it||0)+(q.dismissed||0):0,enough=q?.enough||3;if(decided<enough)return qualityWait(decided,enough,q?.notes);
 const sent=(q.sent_as_written||0)+(q.sent_edited||0),few=t('Not enough to-dos yet'),still=(q.outcomes?.open||0)+(q.outcomes?.reopened||0);
 const tiles=[qTile(q.hit_rate,'Worth it',decided?t(['Of {} to-do you decided: acted on, not dismissed','Of {} to-dos you decided: acted on, not dismissed'],decided):few,qWas(q.hit_rate,q.previous?.hit_rate)),
  qTile(q.done_rate,'Done',q.done_rate!=null?t(['Of {} to-do closed after Do it: done','Of {} to-dos closed after Do it: done'],q.settled):few,qWas(q.done_rate,q.previous?.done_rate),still?make('small',{class:'q-was'},t('{} still open',still)):''),
  qTile(q.first_time_rate,'First try',q.first_time_rate!=null?t(['Of {} to-do done after Do it: no correction needed','Of {} to-dos done after Do it: no correction needed'],q.done):few,qWas(q.first_time_rate,q.previous?.first_time_rate)),
  qTile(qPct(q.sent_as_written||0,sent),'Sent as is',sent?t(['Of {} draft sent: no edit or Change first','Of {} drafts sent: no edit or Change first'],sent):t('No drafts sent yet'))];
 const src=Object.entries(q.by_source||{}).sort((a,b)=>(b[1].worth_it+b[1].dismissed)-(a[1].worth_it+a[1].dismissed));
 const srcRow=([k,n])=>{const d=n.worth_it+n.dismissed;return make('div',SOURCE_TIPS[k]?{title:SOURCE_TIPS[k]}:{},make('span',{class:'grow'},k,SOURCE_TIPS[k]?make('small',{},SOURCE_TIPS[k]):''),make('span',{class:'q-n'},d?[t('{} of {}',n.worth_it,d)+' ',make('b',{},qPct(n.worth_it,d)+'%')]:t('None decided yet')))};
 return [make('p',{class:'learn-intro'},t('Last 30 days. Higher is better.')),make('div',{class:'q-tiles'},tiles),trendChart(q.trend),noteSplit(q.notes),
  ...src.some(([,n])=>n.worth_it+n.dismissed)?[make('h3',{class:'q-h'},t('Worth it per source')),make('p',{class:'learn-intro'},t('Where to-dos came from, and how many you acted on of those you decided.')),make('div',{class:'list quality-sources'},make('div',{class:'q-head'},make('span',{class:'grow'},t('Source')),make('span',{},t('Acted on'))),src.map(srcRow))]:[]].filter(x=>x!=='')}
// Worth it over time, from the first decided to-do on, never empty periods before it: under 14 days one bar per day,
// then one per week from the first week, at most the last 8. Each bar's height and the number above it are that period's %,
// the day or week under it; how many were decided is under it on a computer, and always in the hover and aria label.
// An empty period inside the range is a thin baseline. Fewer than two periods with decisions: one plain line instead.
function trendChart(trend){const first=trend?.first,today=trend?.daily?.at(-1)?.start;if(!first||!today)return '';
 const at=s=>new Date(s+'T12:00'),ymdOf=d=>`${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`,age=Math.round((at(today)-at(first))/864e5)+1,byDay=age<14;
 const monday=ymdOf((d=>{d.setDate(d.getDate()-(d.getDay()+6)%7);return d})(at(first)));
 const all=byDay?trend.daily:trend.weekly,rows=all.filter(r=>r.start>=(byDay?first:monday)),dated=n=>rows.filter(r=>r.worth_it+r.dismissed).length>=n;
 if(!dated(2))return make('p',{class:'trend-wait'},t('The chart starts after a few more days.'));
 const full=r=>localeDate(at(r.start),DL,byDay?{weekday:'short',day:'numeric',month:'short'}:{day:'numeric',month:'short'});
 // The label under a bar stays on one line: a weekday and date ("Mon 26", stacked on a phone), or a week's date with its
 // month only where it starts or changes ("Sep 7", "14", "21", "Oct 5")
 // A first week that starts mid-week shows its first day, as "Since" says ("20 Sept", not "14 Sept")
 const from=(r,i)=>at(!byDay&&!i&&r.start<first?first:r.start);
 const label=(r,i)=>{const d=from(r,i);if(byDay)return [make('span',{},localeDate(d,DL,{weekday:'short'})),' ',make('span',{},localeDate(d,DL,{day:'numeric'}))];
  return i&&from(rows[i-1],i-1).getMonth()===d.getMonth()?localeDate(d,DL,{day:'numeric'}):localeDate(d,DL,{day:'numeric',month:'short'})};
 const col=(r,i)=>{const n=r.worth_it+r.dismissed,name=byDay?full(r):t('Week of {}',full({start:ymdOf(from(r,i))})),tip=n?t('{}: {}% worth it, {} decided',name,r.hit_rate,n):t('{}: nothing decided',name);
  return make('div',{role:'listitem','aria-label':tip,title:tip},make('small',{class:'v'},n?r.hit_rate+'%':''),make('span',{class:'bar'},make('em',n?{style:{height:Math.max(2,r.hit_rate)+'%'}}:{class:'none'})),make('span',{class:'w'},label(r,i)),make('span',{class:'n'},n?t('{} decided',n):''))};
 const since=rows[0].start<=first,sub=byDay?t('Since {}. Each bar is that day’s Worth it.',full({start:first})):since?t('Since {}. Each bar is that week’s Worth it.',localeDate(at(first),DL,{day:'numeric',month:'short'})):t('Last 8 weeks. Each bar is that week’s Worth it.');
 return make('figure',{class:'trend'},make('figcaption',{},make('strong',{},t(byDay?'Worth it, day by day':'Worth it, week by week')),make('small',{},sub)),make('div',{class:'bars'+(byDay?' days':''),role:'list'},rows.map(col)))}
const renderQuality=()=>$('#quality').replaceChildren(...qualityNodes(state.quality),...missedNodes(state.missed_work));
// Real miss also adds the to-do (machine/app/missed_work.py), with Undo on its toast: the label goes and so does that to-do
const mwPost=(id,label)=>sharePost('missed_work_label',{event_id:id,label});
function mwDone(r){state.missed_work=r.missed_work;renderQuality();if(r.removed||r.kept){toast(r.kept?t('Kept the to-do: it changed since.'):t('Undone.'));refresh();return true}return false}
$('#quality').addEventListener('click',async e=>{const o=e.target.closest('[data-mw-open]');if(o){openEvent(o.dataset.mwOpen,o.dataset.mwTitle);return}
 const b=e.target.closest('[data-mw-label]');if(!b)return;const on=b.getAttribute('aria-pressed')==='true',id=Number(b.dataset.mwId);b.disabled=true;
 try{const r=await mwPost(id,on?'':b.dataset.mwLabel);if(mwDone(r))return;
  if(r.card&&!r.card.existing){toast(t('Added to your to-dos.'));const tt=$('#toast'),u=make('button',{type:'button'},t('Undo'));
   u.onclick=async()=>{u.disabled=true;tt.classList.remove('show');try{mwDone(await mwPost(id,''))}catch(err){errCaught(err);toast(err.message,true)}};
   tt.append(' ',u);toastFor(15000);refresh()}}catch(err){errCaught(err);b.disabled=false;toast(err.message,true)}});
// Long history lists show the latest few; Show more adds ten at a time and survives the refresh.
const notesN=n=>t(['{} note','{} notes'],n);
let learnLit=null;  // the row lit by learnedShow (learning-facts.js)
const learnDay=d=>localeDate(d,DL,{weekday:'short',day:'numeric',month:'short',...(d.getFullYear()!==new Date().getFullYear()?{year:'numeric'}:{})});  // Tue, Oct 20, as elsewhere
const VOICE_ICON={linkedin:'linkedin',whatsapp:'whatsapp',telegram:'telegram',signal:'signal',imessage:'imessage',slack:'slack',email:'mail',gmail:'gmail',outlook:'outlook',teams:'teams',intercom:'intercom',x:'x','x dm':'x',twitter:'x',github:'github'};
// The learning loop's changes (machine/learning/loop.py): what changed, why, and Undo; an undone one stays, marked.
const LEARN_WHAT={voice:c=>`${c.channel==='All'?'Everywhere':c.channel}: how you write`,source:()=>'Fixed at the source',draft:c=>c.before?'Rule changed':'Rule added',fact:c=>c.before?'Fact changed':'Fact added',learned:()=>'Marked not right',about:()=>'Facts linked',contact:c=>t('Added to {}',c.name),forgot:()=>'Forgotten in chat',aside:()=>'Facts moved',joined:()=>'Facts joined',pass:()=>'Notes added',outdated:c=>c.gone?'Fact changed':'Changed'};
function learnChange(c){const what=(LEARN_WHAT[c.kind]||(()=>'Changed'))(c),text=String((Array.isArray(c.line)?t(...c.line):c.text)||'').split('\n').map(l=>l.trim()).filter(Boolean).join(' · ');
 // what a newer message set aside: what holds now, the message it is from, and what it replaces (loop.together)
 const was=c.gone?html`<small>${t('Before: {}',c.gone[0])}${c.gone.length>1?' '+t('And {} more like it.',c.gone.length-1):''}${c.event_id?html` <button type="button" class="link" data-learn-event="${c.event_id}">${t('Read the message')}</button>`:''}</small>`:'';
 return html`<div class="change-row${c.undone?html` undone`:''}"><span class="grow"><strong>${what}</strong><span class="change-text">${text}</span>${was}${c.why?html`<small>${c.why}</small>`:''}<small class="change-when">${learnDay(new Date(c.at))}${c.undone?' · Undone':''}</small></span>${c.undone?'':html`<span class="learn-acts"><button type="button" class="quiet" data-learn-undo="${c.id}" aria-label="Undo: ${what}">Undo</button></span>`}</div>`}
const learnTeamWaiting=()=>{const tl=state?.team_learnings;return (tl?.ask?1:0)+(tl?.vote_mode==='ask'?(tl.votes_waiting||[]).length:0)};
function learnHas(id){const s=state||{};
 return id==='going'||id==='learned'||id==='skills'&&!!s.skills||id==='changes'&&!!(s.learning_changes||[]).length
  ||id==='decisions'&&!!(s.decisions||[]).length||id==='shared'&&learnTeamWaiting()>0}
const learnShown=()=>{const ids=LEARN_PANES.map(([id])=>id).filter(learnHas);return ids.includes(learnPane)?learnPane:ids[0]};
// one pane only shows no pill row (What I've learned is always there: its Import from another AI)
function learnTabs(){const box=$('#learn-tabs');if(!box)return;const cur=learnShown(),n=learnTeamWaiting();
 const tabs=html`${LEARN_PANES.filter(([id])=>learnHas(id)).map(([id,label])=>html`<button type="button" role="tab" id="learn-tab-${id}" aria-controls="learn-pane-${id}" data-learn-tab="${id}" aria-selected="${id===cur}"><span class="ell">${t(label)}</span>${id==='shared'&&n?html` <span class="badge">${n}</span>`:''}</button>`)}`;
 if(box.innerHTML!==String(tabs))setHTML(box,tabs);box.hidden=box.childElementCount<2;for(const p of document.querySelectorAll('#feedback [data-learn-pane]'))p.hidden=p.dataset.learnPane!==cur;
 // Skills is its own part, loaded as its tab first shows: it draws itself once in, render() from then on (learning-skills.js)
 if(cur==='skills')lazyRun('skills',Boolean)}
function showLearnPane(id){learnPane=id;try{localStorage.setItem('learn-pane',id)}catch{}learnTabs();tabsShow($('#learn-tabs'));needsYouPlace();helpLink('feedback')}
$('#learn-tabs').addEventListener('click',e=>{const b=e.target.closest('[data-learn-tab]');if(b)showLearnPane(b.dataset.learnTab)});
// Changes: the learning loop's recent changes, newest first, each with Undo; the first few, then Show more
const learnChanges=()=>clipHTML('learn-changes',(state.learning_changes||[]).map(learnChange),'',8);
// What was learned (learning-facts.js); a status that carries it whole, as is
const learnFacts=()=>state.facts||(lazyIn('learnfacts')?factsNow():(lazyRun('learnfacts',()=>factsDraw()),[]));
function learnedList(){
 const facts=learnFacts(),at=x=>x.updated_at||x.created_at||'',newest=(a,b)=>at(b).localeCompare(at(a));
 const mergedUndo=(n,attr,label)=>n?html`<small>${t(['Merged from {} note','Merged from {} notes'],n)} · <button type="button" class="learn-link" ${attr} aria-label="Undo merge: ${label}">Undo merge</button></small>`:'';
 // Facts about a person, organization or project live on its Graph page: one quiet line under Facts says how many,
 // and opens to the records, each a link with its count
 const onPages=new Map();for(const f of facts)if(f.kind!=='draft')for(const a of f.about||[]){const r=onPages.get(a.id)||{...a,n:0};r.n++;onPages.set(a.id,r)}
 const paged=facts.filter(f=>f.kind!=='draft'&&f.about?.length).length,pages=[...onPages.values()].sort((a,b)=>b.n-a.n||String(a.name).localeCompare(String(b.name)));
 const pagesLine=paged?html`<details class="learn-pages"><summary>${t(['{} fact lives on a Graph page','{} facts live on Graph pages'],paged)}</summary><p>${pages.map(r=>html`<a href="${graphHash(r.id)}">${r.name}<span class="count">${r.n}</span></a>`)}</p></details>`:'';
 const fact=f=>learnEdit===f.id?html`<div class="fact-row" id="learned-${f.id}"><form class="fact-edit" data-fact-edit="${f.id}"><textarea name="text" maxlength="240" aria-label="Edit what I learned">${learnEditText??f.text}</textarea><span class="learn-acts"><button type="button" class="quiet learn-remove" data-forget="${f.id}" aria-label="Remove: ${f.text}">Remove</button><button type="button" class="quiet" data-edit-cancel>Cancel</button><button type="submit" class="primary">Save</button></span></form></div>`:
  html`<div class="fact-row${learnLit?.id===f.id&&Date.now()-learnLit.at<2200?html` flash`:''}" id="learned-${f.id}"><span class="grow">${f.label?html`<strong>${f.label}</strong> `:''}${f.text}${factMeta(f)}${mergedUndo(f.merged,html`data-unmerge-fact="${f.id}"`,f.text)}</span><span class="learn-acts"><button type="button" class="quiet" data-edit-fact="${f.id}" aria-label="Edit: ${f.text}">Edit</button><button type="button" class="quiet" data-forget="${f.id}" aria-label="Remove: ${f.text}">Remove</button></span></div>`;
 const voice=v=>{const name=v.channel==='All'?'Everywhere':v.channel,lines=String(v.text||'').split('\n').map(l=>l.trim()).filter(Boolean),open=voiceOpen.has(v.channel),extra=lines.length-2;
  return html`<div class="voice-row" data-channel="${v.channel}"><span class="icon">${markIco(VOICE_ICON[String(v.channel).toLowerCase()]||'chat')}</span><span class="grow"><strong>${name}</strong><ul class="voice-lines">${lines.map((l,i)=>html`<li${i>1&&!open?html` hidden`:''}>${l}</li>`)}</ul>${extra>0?html`<button type="button" class="voice-more" data-voice-more="${v.channel}" aria-expanded="${open}">${open?'Less':extra+' more'}</button>`:''}${mergedUndo(v.merged,html`data-unmerge-voice="${v.channel}"`,v.channel)}</span><span class="learn-acts"><button type="button" class="quiet" data-voice-edit="${v.channel}" aria-label="Edit how you write: ${name}">Edit</button></span></div>`};
 const groups=[['profile','Your profile','From your messages.',(state.profile||[]).map((p,i)=>fact({...p,id:~i,label:t(p.label)}))],['voices','How you write','Per channel, from your messages and notes.',[...(state.voices||[])].sort(newest).map(voice)],
  ['facts','Facts','About you and how you work.',facts.filter(f=>f.kind!=='draft'&&!f.about?.length).sort(newest).map(fact),pagesLine],
  ['rules','How to do things','Rules for a kind of task.',[...(state.rules_waiting||[]).map(w=>html`<div class="fact-row"><span class="grow">${w.text}<small>${t('From {}',w.by)} · ${t('Waiting for your OK')}</small></span><span class="learn-acts"><button type="button" class="quiet" data-ai-decide="ai_dismiss" data-id="${w.id}">${t('Dismiss')}</button><button type="button" class="primary" data-ai-decide="ai_apply" data-id="${w.id}">${t('Approve')}</button></span></div>`),...facts.filter(f=>f.kind==='draft').sort(newest).map(fact)]],
  ['ended','Ended','Past their end date. Bring one back if it still holds.',(state.facts_ended||[]).map(f=>html`<div class="fact-row"><span class="grow">${f.text}${factMeta(f)}</span><span class="learn-acts"><button type="button" class="quiet" data-fact-back="${f.id}" aria-label="${t('Bring back: {}',f.text)}">${t('Bring back')}</button></span></div>`)],
  ['skills','Moved into skills','Notes that now live in a skill.',(state.moved||[]).map(m=>html`<div><span class="grow"><strong>${m.name}</strong> ${notesN(m.notes)}</span><span class="learn-acts"><button type="button" class="quiet" data-unmerge-skill="${m.skill_id}" aria-label="Put back the notes in ${m.name}">Put back</button></span></div>`)]].filter(g=>g[3].length||g[4]);
 // bringSection: lines of their OpenClaw notes to tick (learning-bring.js); nothing when there are none
 // Import from another AI (learning-import.js): one quiet row on top, always there
 const imp=html`<div class="learn-import"><span class="grow"><strong>${t('Import from another AI')}</strong><small>${t('ChatGPT, Claude or Gemini. You pick what stays.')}</small></span><button type="button" data-memory-import>${t('Import')}</button></div>`;
 if(!learnedAny())return html`${imp}<div class="muted">Nothing yet. When a note on a to-do holds beyond it, I keep it here.</div>`;
 const c=state.condensed;
 return html`${imp}${state.facts_count&&!facts.length?html`<p class="muted">${t('Loading…')}</p>`:''}${goalsBox()}${bringSection()}${c&&c.notes?html`<div class="muted learn-note">${t(['Condensed {} note on {}.','Condensed {} notes on {}.'],c.notes,learnDay(new Date(c.at)))}</div>`:''}${
  groups.map(([k,title,blurb,rows,foot])=>{const all=learnAll.has(k)||rows.length<=6;
   return html`<section class="learn-group" data-group="${k}" aria-labelledby="learn-${k}"><div class="learn-head"><h3 id="learn-${k}">${title} <span class="count">${rows.length}</span></h3><p>${blurb}</p></div>${rows.length?html`<div class="list">${all?rows:rows.slice(0,5)}${rows.length>6?html`<button type="button" class="quiet learn-all" data-learn-all="${k}" aria-expanded="${all}">${all?'Show fewer':'Show all '+rows.length}</button>`:''}</div>`:''}${foot||''}</section>`})}`;
}
// A row's id: a fact's number, or ~n (below 0) for line n of Your profile (USER.md's, profile_lines: found by its exact line)
const factPost=(id,text)=>{const p=state.profile?.[~id];
 return sharePost((p?['profile_line_remove','profile_line_edit']:['forget_fact','edit_fact'])[+(text!=null)],p?{line:p.line,text}:{id,text})};$('#facts').addEventListener('click',async e=>{const vm=e.target.closest('[data-voice-more]');if(vm){const ch=vm.dataset.voiceMore,open=!voiceOpen.has(ch);open?voiceOpen.add(ch):voiceOpen.delete(ch);setHTML($('#facts'),learnedList());$(`#facts [data-voice-more="${CSS.escape(ch)}"]`)?.focus();return}
 const la=e.target.closest('[data-learn-all]');if(la){const k=la.dataset.learnAll;learnAll.has(k)?learnAll.delete(k):learnAll.add(k);setHTML($('#facts'),learnedList());$(`#facts [data-learn-all="${k}"]`)?.focus();return}
 const ad=e.target.closest('[data-ai-decide]');if(ad){ad.disabled=true;try{await sharePost(ad.dataset.aiDecide,{id:+ad.dataset.id});refresh()}catch(err){errCaught(err);ad.disabled=false;toast(err.message,true)}return}
 const fb=e.target.closest('[data-fact-back]');if(fb){fb.disabled=true;try{await sharePost('unmerge_fact',{expired:Number(fb.dataset.factBack)});toast(t('Brought back.'));refresh()}catch(err){errCaught(err);fb.disabled=false;toast(err.message,true)}return}
 const u=e.target.closest('[data-unmerge-fact],[data-unmerge-voice],[data-unmerge-skill]');if(u){u.disabled=true;try{await sharePost('unmerge_fact',u.dataset.unmergeSkill?{skill:u.dataset.unmergeSkill}:u.dataset.unmergeVoice?{channel:u.dataset.unmergeVoice}:{id:Number(u.dataset.unmergeFact)});toast('Notes restored.');refresh()}catch(err){errCaught(err);u.disabled=false;toast(err.message,true)}return}
 const ed=e.target.closest('[data-edit-fact]');if(ed){if(!leaveOK({typed:learnEditText!=null}))return;learnEdit=Number(ed.dataset.editFact);learnEditText=null;setHTML($('#facts'),learnedList());const t=$(`#learned-${learnEdit} textarea`);t?.focus();t?.setSelectionRange(t.value.length,t.value.length);return}
 if(e.target.closest('[data-edit-cancel]')){const id=learnEdit;learnEdit=learnEditText=null;setHTML($('#facts'),learnedList());$(`#facts [data-edit-fact="${id}"]`)?.focus();return}
 const b=e.target.closest('[data-forget]');if(!b)return;b.disabled=true;try{await factPost(Number(b.dataset.forget));if(learnEdit===Number(b.dataset.forget)){learnEdit=learnEditText=null;setHTML($('#facts'),learnedList())}toast('Removed.');refresh()}catch(err){errCaught(err);b.disabled=false;toast(err.message,true)}});
$('#learn-changes').addEventListener('click',async e=>{const le=e.target.closest('[data-learn-event]');if(le){openEvent(le.dataset.learnEvent,'');return}const lu=e.target.closest('[data-learn-undo]');if(!lu)return;lu.disabled=true;
 try{await sharePost('learning_undo',{id:Number(lu.dataset.learnUndo)});toast('Undone.');refresh()}catch(err){errCaught(err);lu.disabled=false;toast(err.message,true)}});
$('#facts').addEventListener('input',e=>{if(e.target.closest('[data-fact-edit]'))learnEditText=e.target.value});
$('#facts').addEventListener('keydown',e=>{if(e.key==='Escape'&&e.target.closest('[data-fact-edit]'))e.target.closest('form').querySelector('[data-edit-cancel]').click()});
$('#facts').addEventListener('submit',async e=>{const form=e.target.closest('[data-fact-edit]');if(!form)return;e.preventDefault();const id=Number(form.dataset.factEdit),text=form.text.value.trim(),save=form.querySelector('[type=submit]');save.disabled=true;
 try{await factPost(id,text);const f=learnFacts().find(x=>x.id===id);if(f)f.text=text;learnEdit=learnEditText=null;setHTML($('#facts'),learnedList());toast('Saved.');refresh()}catch(err){errCaught(err);save.disabled=false;toast(err.message,true)}});
// Served as a part that loads when first needed (dashboard_parts.LAZY): a page drawn before it came draws Learning's
// own parts (render skipped them) when Learning shows (tabDraw). An open editor keeps what was typed until Save or Cancel.
// Skills: another skill, or a form that takes its place, asks first while one is typed and not saved
let skillTyped;$('#skill-editor').oninput=()=>{skillTyped=1};
$('#learn-skills').addEventListener('click',e=>{if(!e.target.closest('#skill-new,#skill-example,#skill-import-open,[data-skill-edit],[data-skill-share]'))return;
 if(skillTyped&&!$('#skill-editor').hidden&&!confirm(t('Close without saving your changes?')))e.stopImmediatePropagation();else skillTyped=0},true);
// A goal's open form too, and an answer typed under its question (learning-goals.js)
const learnHeld=()=>learnEdit!=null||!!$('#facts .fact-edit:not([data-fact-edit]) textarea')||!!$('#facts [data-goal-success] input')?.value;
function learnDraw(){renderQuality();if(!learnHeld())setHTML($('#facts'),learnedList());setHTML($('#learn-changes'),learnChanges());renderShare();renderVotes();learnTabs()}
if(drawnWhole)try{tabDraw('feedback','learn',learnDraw)}catch(e){errCaught(e);console.error(e)}
