// Routines (machine/routines/core.py): work The Machine does on its own, on a rhythm; it only reads. Not a recurring to-do.
// Suggested: old OpenClaw jobs that fit, or patterns in what the owner does (machine/routines/patterns.py, with
// why: what was seen, on the rhythm line), each with the result of one real run; Add or No thanks, Run again, Edit.
// A new one shows a test run first (routine_try, dry: nothing sent or kept): Add, Change or Cancel. Edit's Try it, too.
// Advanced (the card's ...): script steps. Get data's output goes to the run; Check gets the result.
// One that runs when something happens ("Whenever ...", machine/routines/triggers.py): Run now is Test against history, its result on the card.
let routinesData=null,routinesAt=0,rtForm=null,rtTimer=0,rtStale=false,rtMissed=0,rtFrame='',rtShown=new Map(),rtSetup='';
// rtFrame, rtShown: the page around the cards and each card's markup as last drawn (Show more redraws its entry)
// Opened Earlier and ⋯ menus, by routine ("<id> <class>"): a refresh, or a rebuilt card, opens them again
const rtDetails=new Set();
const RT_STATE={ready:'Ready',nothing:'Nothing new',failed:'Didn’t work',waits:'Waiting',running:'Running…'};
const rtTime=at=>localeTime(new Date('2000-01-01T'+at),DL,{hour:'numeric',minute:'2-digit'});
const rtDay=v=>localeDate(v,DL,{weekday:'short',day:'numeric',month:'short'});
function rtRhythm(r){const u=r.rule.unit,d=rpDate(r.anchor),wd=rpWeekday(d);if(u==='hour')return (r.rule.n||1)>1?t(['Every {} hour','Every {} hours'],r.rule.n):t('Every hour');if((r.rule.n||1)>1)return repeatText(r.rule,r.anchor);
 return u==='day'?t('Daily'):u==='weekday'?t('Weekdays'):u==='week'?t('Weekly on {}',wd):u==='year'?t('Yearly on {}',rpMonthDay(d)):r.rule.workday!=null?(REPEAT_WORKDAY_OPTION[r.rule.workday]?t(REPEAT_WORKDAY_OPTION[r.rule.workday]):t('Monthly on workday {}',r.rule.workday)):r.rule.nth!=null?rpNthLine('Monthly',r.rule.nth,d):t('Monthly on day {}',r.rule.day||d.getDate())}
// an hourly one (Spam cleanup; Second-hand finds every 3 hours): no time of day or next date, only Every hour
// one that runs when something happens (machine/routines/triggers.py): what happens and its condition, no rhythm or next date
const rtNext=v=>rtDay(rpDate(v)).replace(/ /g,'\u00a0');  // a date stays on one line
const rtWhen=r=>r.trigger?[t('When {}',r.trigger.when),r.trigger.if,r.state==='paused'?t('Paused'):''].filter(Boolean).join(' · '):r.rule.unit==='hour'?[rtRhythm(r),r.state==='paused'?t('Paused'):''].filter(Boolean).join(' · '):[rtRhythm(r),rtTime(r.at),r.state==='paused'?t('Paused'):r.next_due?t('Next {}',rtNext(r.next_due)):'',r.until?t('Until {}',rtNext(r.until)):''].filter(Boolean).join(' · ');
// A test run wears its own chip and says nothing was sent or saved; a result is Markdown, as in the chat (lists, bold, headings), its ISO dates as the owner reads dates; Used: the owner's skills it followed
const rtDates=v=>String(v||'').replace(/\b(\d{4})-(\d{2})-(\d{2})\b/g,(m,y,mo,d)=>localeDate(new Date(+y,mo-1,+d),DL,{day:'numeric',month:'short'}));
const rtRun=(x,test)=>html`<div class="rt-run"><p class="rt-run-head">${test?html`<span class="rt-state rt-test">${t('Test run')}</span><small>${x.on?t('On “{}”',x.on.title)+' · ':''}${x.state==='running'?t('Running…'):t('Nothing sent or saved')}${x.got?html` · <span class="rt-nowrap">${t('Got data')}</span>`:''}</small>`:html`<span class="rt-state rt-${x.state}">${t(RT_STATE[x.state]||'')}</span><small>${rtDay(new Date(x.started_at))}</small>`}</p>${
 x.state==='ready'?html`<div class="rt-result">${chatMarkdown(rtDates(x.result))}</div>`:x.why?html`<p class="rt-why">${x.state==='failed'?t(x.why):x.why}</p>${x.detail?html`<pre class="rt-detail">${x.detail}</pre>`:''}`:''}${x.used?.length?html`<p class="rt-used">${t('Used: {}',x.used.join(', '))}</p>`:''}</div>`;
const rtStepLine=r=>['get','check'].map(k=>r.steps?.[k]?html`<p class="rt-step"><span>${t(k==='get'?'Get data':'Check')}</span> <code>${r.steps[k].command}</code></p>`:'');
// Long ones fold like a to-do's text (todos-cards.js): a short preview, Show more for the rest
const rtRows=s=>String(s||'').split('\n').reduce((n,l)=>n+(l.trim()?Math.ceil(l.length/56):1),0);
function rtBody(r,inner,rows,always){const key='rt-'+r.id,fold=always||rows>3,open=expandedBodies.has(key);
 return html`<div class="rt-body${fold&&!open?html` clamp`:''}"${always?'':html` data-clamp="${key}"`}>${inner}</div>${fold?html`<button type="button" class="more" data-more="${key}" aria-expanded="${open}">${t(open?'Show less':'Show more')}</button>`:''}`}
// The skill it follows (Run when on a skill, learning-skill-when.js), and Try it on a past message its test found (routines-more.js)
const rtSkillOff=r=>r.skill?.name&&!r.skill.on&&r.state==='trying';
const rtSkill=r=>rtSkillOff(r)?html`<p class="rt-used">${t('This skill is off.')}</p>`:r.skill&&!(r.skill.on&&(r.instructions||'').includes(r.skill.name))?html`<p class="rt-used">${r.skill.on?t('Skill: {}',r.skill.name):t('Its skill is off or gone')}</p>`:'';
const rtMore=r=>r.trigger&&r.test?.next?lazyIn('rtmore')?rtTryOn(r):(lazyRun('rtmore',routinesRender),''):'';
const rtFix=r=>r.needs?lazyIn('parts')?acButton(r.needs,'primary'):(lazyRun('parts',routinesRender),''):r.search?'':r.skill?
 html`<a class="link" href="#learning=skills">${t('Skills')}</a>`:
 html`<button type="button" class="link" data-rt-do="steps">${t('Advanced: script steps')}</button>`;
// Asked for in a to-do's chat (machine/app/routine_chat.py): a link back to it
const rtFrom=r=>r.todo?html`<p class="rt-what rt-from">${htmlT('From the to-do {}',html`<a href="#chat=${r.todo.id}" translate="no">${r.todo.title}</a>`)}</p>`:'';
function rtCard(r){const [last,...older]=r.runs,paused=r.state==='paused',what=r.instructions!==r.name&&r.instructions;
 return html`<article class="rt${paused?html` paused`:''}" data-rt="${r.id}"><h3>${r.name}</h3><p class="rt-when">${rtWhen(r)}</p>${r.trigger?lazyIn('rtmore')?rtCap(r):(lazyRun('rtmore',routinesRender),''):''}${what?html`<p class="rt-what rt-short">${what}</p>`:''}${rtFrom(r)}${r.switches||r.move_over?lazyIn('inboxclean')?r.switches?icSwitches(r):icMove(r):(lazyRun('inboxclean',routinesRender),''):''}${r.why?.kind==='default'?html`<p class="rt-what rt-from">${t('The Machine turned this on for you.')}</p>`:''}${rtSkill(r)}${r.interests?lazyIn('digest')?digestInterests(r):(lazyRun('digest',routinesRender),''):''}${r.touch?rtTouch(r.touch):''}${r.search?rtSearch(r):''}${r.moved?.length?lazyIn('rtmore')?rtMoved(r):(lazyRun('rtmore',routinesRender),''):''}${rtStepLine(r)}${rtBody(r,html`${r.trigger&&r.test?rtRun(r.test,1):''}${last?rtRun(last):r.trigger&&r.test?'':html`<p class="rt-why">${t('No result yet.')}</p>`}${older.length?html`<details class="rt-earlier"><summary>${t('Earlier')}</summary>${older.map(x=>rtRun(x))}</details>`:''}`,last?1+rtRows(last.result||last.why):1,paused&&rtRows(last?.result||last?.why)>1)}
  ${r.old_job?html`<div class="rt-old"><p>${t('Turn off the old OpenClaw job?')}</p><button type="button" class="ghost" data-rt-old="off">${t('Turn it off')}</button><button type="button" class="quiet" data-rt-old="keep">${t('Keep it')}</button></div>`:''}
  <div class="actions">${r.waiting?rtFix(r):''}${paused?html`<button type="button" class="ghost" data-rt-do="resume">${t('Resume')}</button>`:r.trigger&&last?.state==='failed'?html`<button type="button" class="ghost" data-rt-do="again">${t('Run again')}</button>`:r.trigger?html`<button type="button" class="ghost" data-rt-do="now"${r.test?.state==='running'?html` disabled`:''}>${t('Test against history')}</button>${rtMore(r)}`:r.needs?'':html`<button type="button" class="ghost" data-rt-do="now"${last?.state==='running'?html` disabled`:''}>${t('Run now')}</button>`}<details class="more-actions"><summary aria-label="${t('More actions')}" title="${t('More actions')}">${DOTS}</summary><div class="more-menu" role="group" aria-label="${t('More actions')}"><button type="button" data-rt-do="edit">${t('Edit')}</button><button type="button" data-rt-do="when">${t('Change when')}</button>${paused?'':html`<button type="button" data-rt-do="pause">${t('Pause')}</button>`}<button type="button" data-rt-do="steps">${t('Advanced: script steps')}</button><button type="button" class="danger" data-rt-do="stop">${t('Stop')}</button></div></details></div></article>`}
// Stay in touch (machine/routines/stay_in_touch.py): who is in it, each with its remove, a few of the owner's close people to add, one
// tap each, and Someone else: the Graph's own search (pickerFind, as a new to-do's Person) in the card, rtFind while open
function rtTouch(x){const ppl=x.people||[],sg=x.suggested||[];
 return html`<div class="rt-touch">${ppl.length?html`<p class="rt-touch-line"><span>${t('People')}</span>${ppl.map(p=>html`<span class="rt-chip" translate="no">${p.name}<button type="button" data-touch-drop="${p.id}" aria-label="${t('Remove {}',p.name)}">×</button></span>`)}</p>`:''}${
  html`<p class="rt-touch-line"><span>${t(ppl.length?'Add':'Pick who to stay in touch with')}</span>${sg.map(p=>html`<button type="button" class="rt-chip rt-chip-add" data-touch-add="${p.id}" aria-label="${t('Add {}',p.name)}" translate="no"><span aria-hidden="true">+</span>${p.name}</button>`)}<button type="button" class="rt-chip rt-chip-add" data-touch-find aria-expanded="${!!rtFind}" aria-controls="rt-touch-find"><span aria-hidden="true">+</span>${t('Someone else')}</button></p>`}${
  rtFind?html`<div class="rt-touch-find" id="rt-touch-find" data-rt-own="touch"><input name="who" type="search" autocomplete="off" autocapitalize="words" spellcheck="false" enterkeyhint="go" placeholder="${t('A name or an address')}" aria-label="${t('Find someone')}"><ul class="nc-hits" id="rt-touch-hits" aria-live="polite"></ul></div>`:''}</div>`}
async function rtTouchSet(args,b){const r=(routinesData?.routines||[]).find(x=>x.template==='touch');b.disabled=true;
 try{const res=await rtPost('touch_people',args);if(args.add)rtFind=null;if(r){r.touch=res.touch;routinesRender()}return true}catch(e){errCaught(e);toast(e.message,true);b.disabled=false;return false}}
// rtFind: {q, hits, seq, wait (a look still coming), enter, timer}, while Someone else is open (routines-more.js)
let rtFind=null;
// What a suggestion from the owner's activity saw (machine/routines/patterns.py), at the end of its rhythm line
const RT_SEEN={ask:['Asked {} times in a row'],sent:['Sent {} times in a row'],mail:['{} senders every week'],slack:['About {} messages a week'],
 forward:['Forwarded {} mails to {} in {} weeks','n','to','weeks'],reply:['Answered the same request from {} {} times in a row','to','n']};
const rtSeen=w=>{const [k,...a]=w&&RT_SEEN[w.kind]||[];return k?html` · <span class="rt-seen">${t(k,...(a[0]?a:['n']).map(x=>w[x]))}</span>`:''};
// Before Add it edits like a routine (Edit, Change when in its ⋯ menu) and Run again runs its words now: a test run
// (machine/routines/core.py run_now), one per press, shown in place of the preview; the button waits while it runs
function rtSuggestedPreview(r,x,fold){return html`<h3>${r.name}</h3><p class="rt-when">${rtWhen(r)}${rtSeen(r.why)}</p>${r.seen?html`<p class="rt-what">${r.seen}</p>`:''}${r.instructions?html`<p class="rt-what${fold?' rt-short':''}">${r.instructions}</p>`:''}${rtFrom(r)}${rtStepLine(r)}${x?(fold?rtBody(r,rtRun(x),0,x.state!=='running'):rtRun(x)):''}`}
function rtSuggested(r){const x=r.test||r.runs[0],busy=x?.state==='running';
 return html`<article class="rt rt-s" data-rt="${r.id}">${rtSuggestedPreview(r,x,true)}
 <div class="actions"><button type="button" class="primary" data-rt-do="accept">${t('Add')}</button><button type="button" class="ghost" data-rt-do="now"${busy?html` disabled`:''}>${t('Run again')}</button><button type="button" class="quiet" data-rt-do="no">${t('No thanks')}</button><details class="more-actions"><summary aria-label="${t('More actions')}" title="${t('More actions')}">${DOTS}</summary><div class="more-menu" role="group" aria-label="${t('More actions')}"><button type="button" data-rt-do="edit">${t('Edit')}</button><button type="button" data-rt-do="when">${t('Change when')}</button></div></details></div></article>`}
const rtTrying=r=>html`<article class="rt rt-s rt-try" data-rt="${r.id}"><h3>${r.name}</h3><p class="rt-when">${rtWhen(r)}</p>${r.instructions?html`<p class="rt-what">${r.instructions}</p>`:''}${rtSkill(r)}${rtStepLine(r)}${r.test?rtBody(r,rtRun(r.test,1),1+rtRows(r.test.result||r.test.why)):''}${r.trigger&&r.test?.state==='nothing'?html`<p class="rt-what">${t('Add it anyway, or change the words.')}</p>`:''}
 <div class="actions"><button type="button" class="primary" data-rt-do="accept">${t(rtSkillOff(r)?'Turn it on and add':'Add')}</button>${rtMore(r)}<button type="button" class="quiet" data-rt-do="change">${t('Change')}</button><button type="button" class="quiet" data-rt-do="no">${t('Cancel')}</button></div></article>`;
// Templates (machine/routines/templates.py): ready-made routines, one tap to add; an added one leaves the list. Every one has an
// action: one this Machine can't run yet (Spam cleanup with no mail account) says why, and Connect mail opens Connections
// One added many times, each with its own setup (setup: Second-hand finds), opens its fields in the card on Add
// (rtSetup: its key) and adds it with them.
const rtTemplate=x=>x.setup&&rtSetup===x.key?rtSearchSetup(x):html`<article class="rt rt-tpl"><div><h3>${x.name}</h3><p class="rt-what">${x.what}</p>${x.needs?html`<p class="rt-needs">${t('Needs a connected mail account.')}</p>`:''}</div>${x.needs?html`<button type="button" class="ghost" data-connect-open="mail">${t('Connect mail')}</button>`:html`<button type="button" class="ghost" ${x.setup?html`data-rt-setup`:html`data-rt-tpl`}="${x.key}">${t('Add')}</button>`}</article>`;
// Examples of routines that run when something happens (machine/routines/examples.py), above the templates: their words, as
// the owner could type them. Add tries them like typed ones: the test against history, at the top of the page.
const rtExample=x=>html`<article class="rt rt-tpl"><div><h3>${x.name}</h3><p class="rt-what">${x.words}</p></div><button type="button" class="ghost" data-rt-example="${x.key}">${t('Add')}</button></article>`;
// Second-hand finds (machine/app/secondhand.py): its setup (one search page, optional filters; each Add one more routine) and,
// on each of its routines, the search with Change search (rtChanging: those open). The fields are [data-rt-own]: what
// was typed stays when the page is drawn again (rtOwnKeep).
const rtChanging=new Set();
const rtSearchFields=(url,filters)=>html`<label class="rt-field"><span>${t('Search page')}</span><input name="url" type="url" inputmode="url" autocomplete="off" spellcheck="false" maxlength="2000" required placeholder="https://" value="${url||''}"></label>
 <label class="rt-field"><span>${t('Filters (optional)')}</span><input class="rt-plain" name="filters" autocomplete="off" spellcheck="true" maxlength="200" placeholder="${t('Under 300, within 30 km, no “for parts”')}" value="${filters||''}"></label>`;
const rtSearchSetup=x=>html`<article class="rt rt-tpl rt-setup"><form data-rt-own="setup-${x.key}" data-rt-search-add="${x.key}"><h3>${x.name}</h3><p class="rt-what">${t('Search on the site, then paste the address of its results here. Each search is its own routine.')}</p>
 ${rtSearchFields('','')}<p class="rt-setup-fine">${t('Up to 40 listings checked a day. It never contacts a seller, bids or buys.')}</p>
 <p class="rt-form-acts"><button class="primary">${t('Add')}</button><button type="button" class="quiet" data-rt-search-cancel>${t('Cancel')}</button></p></form></article>`;
function rtSearch(r){const s=r.search,href=safeURL(s.url);
 if(rtChanging.has(r.id))return html`<form class="rt-search rt-search-change" data-rt-own="search-${r.id}" data-rt-search="${r.id}">${rtSearchFields(s.url,s.filters)}<p class="rt-form-acts"><button class="primary">${t('Save')}</button><button type="button" class="quiet" data-rt-search-cancel="${r.id}">${t('Cancel')}</button></p></form>`;
 return html`<div class="rt-search"><p class="rt-search-line"><span>${t('Search')}</span>${href?html`<a href="${href}" target="_blank" rel="noreferrer" translate="no">${s.site||s.name} ↗</a>`:html`<span translate="no">${s.site||s.name}</span>`}</p>
  ${s.filters?html`<p class="rt-search-line"><span>${t('Filters')}</span><span translate="no">${s.filters}</span></p>`:''}<p class="rt-search-line"><button type="button" class="link" data-rt-search-edit="${r.id}">${t('Change search')}</button></p></div>`}
const rtSection=(name,label,cards,fine)=>html`<section class="rt-sec rt-${name}" aria-label="${label}"><h2>${label}</h2>${fine?html`<p class="fine">${fine}</p>`:''}${cards}</section>`;
// A refresh while Edit, Change or Change when is open only patches that card's test run (rtPatch), and redraws other cards
// that changed: the page is rebuilt when the form closes. A rebuild keeps what is on screen in place (rtKeep), and redraws only the cards that changed (rtFull):
// a routine running next to one with Earlier open, Show more or a form leaves that one as it is.
function routinesRender(){const box=$('#routines-view'),list=routinesData?.routines;if(!box||!list)return;
 const form=rtForm&&rtPatch(box)&&rtForm.id;rtKeep(box,()=>rtFull(box,list,form));
 // Someone else's results, in a card drawn again
 if(rtFind&&lazyIn('rtmore')&&!$('#rt-touch-hits')?.childElementCount)rtFindPaint();
 rtReveal(box);rtLook(4000)}
// A routine's link opened (rtWant, openRoutineLink in shell-page-head.js): that routine in view, marked for a moment. One
// gone since says so.
function rtReveal(box){if(!rtWant)return;const a=box.querySelector(`article[data-rt="${CSS.escape(rtWant)}"]`);rtWant='';if(!a){toast(t('That routine is gone'),true);return}
 a.tabIndex=-1;a.scrollIntoView({block:'center'});a.focus({preventScroll:true});a.classList.add('rt-found');setTimeout(()=>a.classList.remove('rt-found'),2400);if(rtWantWhen){rtWantWhen=false;rtOpen(a,'when')}}
// A run in progress: look again in a few seconds (slower after a failed look), so its result shows in the card when ready
function rtLook(ms){const d=routinesData;clearTimeout(rtTimer);if([...d.routines,...d.suggested||[],...d.trying||[]].some(r=>r.runs[0]?.state==='running'||r.test?.state==='running'))rtTimer=setTimeout(()=>$('#routines-view')?.offsetParent?routinesView(true):routinesAt=0,ms)}
// A part's own fields ([data-rt-own], e.g. a search's setup) keep what was typed, and their focus, when drawn again
function rtFull(box,list,form){const own=rtOwnKeep(box);try{rtDraw(box,list,form)}finally{own()}}
function rtOwnKeep(box){const key=i=>i.closest('[data-rt-own]').dataset.rtOwn+' '+i.name,fo=document.activeElement,
  vals=new Map([...box.querySelectorAll('[data-rt-own] [name]')].map(i=>[key(i),i.value])),at=fo?.closest?.('[data-rt-own]')&&fo.name?[key(fo),fo.selectionStart,fo.selectionEnd]:null;
 return ()=>{for(const i of box.querySelectorAll('[data-rt-own] [name]')){const k=key(i);if(vals.has(k)&&i.value!==vals.get(k))i.value=vals.get(k);if(at&&at[0]===k&&document.activeElement!==i){i.focus({preventScroll:true});try{i.setSelectionRange(at[1],at[2])}catch{}}}}}
function rtDraw(box,list,form){const typed=$('#rt-words')?.value||'',sv=$('#routines-view .rt-form')?.dataset.rtSave,sugg=routinesData.suggested||[],trying=routinesData.trying||[],on=list.filter(r=>r.state!=='paused'),off=list.filter(r=>r.state==='paused'),tpl=(routinesData.templates||[]).filter(x=>!x.added),ex=routinesData.examples||[],
  fo=document.activeElement,typing=fo?.id==='rt-words'&&[fo.selectionStart,fo.selectionEnd],cards=new Map(),slot=f=>r=>{cards.set(r.id,[f(r),()=>f(r).s]);return html`<article data-rt-slot="${r.id}"></article>`};
 const frame=html`<form class="rt-new"><textarea id="rt-words" class="rt-grow" rows="1" spellcheck="true" autocapitalize="sentences" placeholder="${t('Every Monday, sum up my deals')}" aria-label="${t('New routine')}"></textarea><button class="primary">${t('Add')}</button></form>
  <p class="fine">${t(list.some(r=>r.moved)?list.some(r=>r.moved&&r.switches)?'Routines only read, but Inbox Cleanup moves obvious spam. Any other change waits for your OK on a to-do.':'Routines only read, but Spam cleanup moves obvious spam. Any other change waits for your OK on a to-do.':'Routines only read. Any change waits for your OK on a to-do.')}</p>${trying.map(slot(rtTrying))}${sugg.length?rtSection('sugg',t('Suggested'),sugg.map(slot(rtSuggested)),sugg.some(r=>!r.runs.length)?'':t(sugg.every(r=>r.from_openclaw)?'From your OpenClaw jobs. Each one ran once to show you.':'Each one ran once to show you.')):''}${
  on.length||!off.length?rtSection('mine',t('Your routines'),on.length?on.map(slot(rtCard)):html`<p class="rt-empty">${t('No routines yet')}</p>`):''}${off.length?rtSection('paused',t('Paused'),off.map(slot(rtCard))):''}${ex.length||tpl.length?rtSection('templates',t('Templates'),[...ex.map(rtExample),...tpl.map(rtTemplate)]):''}`;
 // The same page around the cards, the same cards on it: only a card whose own markup changed is drawn again. With a form
 // open (form: its card, patched by rtPatch) only the cards under it, so the form never moves: the rest wait for it to close.
 const was=rtShown,olds=new Map([...box.querySelectorAll('article[data-rt]')].map(a=>[a.dataset.rt,a])),held=new Map([...olds].map(([id,a])=>[id,heldTake(a)]).filter(([,h])=>h)),same=frame.s===rtFrame&&olds.size===cards.size&&[...cards.keys()].every(id=>olds.has(id)),drawn=[];
 if(form&&!same)return;if(!form)rtStale=false;
 const at=form&&olds.get(form),later=id=>!at||!!(at.compareDocumentPosition(olds.get(id))&Node.DOCUMENT_POSITION_FOLLOWING);
 rtFrame=frame.s;rtShown=new Map([...cards].map(([id,[h,redo]])=>[id,later(id)?{s:h.s,redo}:was.get(id)]));
 if(same){for(const [id,[h]] of cards)if(later(id)&&was.get(id)?.s!==h.s){const n=htmlNodes(h),a=n.querySelector('article');olds.get(id).replaceWith(n);drawn.push(a)}}
 else{setHTML(box,frame);for(const s of box.querySelectorAll('[data-rt-slot]'))s.replaceWith(htmlNodes(cards.get(s.dataset.rtSlot)[0]));drawn.push(box);
  const w=Object.assign($('#rt-words'),{value:typed});rtGrow(w);if(typing){w.focus({preventScroll:true});w.setSelectionRange(...typing)}}
 for(const el of drawn)for(const d of el.querySelectorAll('details'))if(rtDetails.has(rtDetailKey(d)))d.open=true;
 for(const [id,h] of held)heldPut(box.querySelector(`article[data-rt="${id}"]`),h);  // a card drawn again keeps its focused button and menu
 const card=rtForm&&box.querySelector(`[data-rt="${rtForm.id}"]`);if(!card)rtForm=null;else if(!card.querySelector('.rt-form')){rtOpen(card,rtForm.kind,rtForm.words,box.contains(fo)&&!!fo.closest('.rt-form')&&(fo.dataset.step||true));if(sv)card.querySelector('.rt-form').dataset.rtSave=sv}}
const rtDetailKey=d=>d.closest('[data-rt]')?.dataset.rt+' '+d.className;
// The open form's card, in place: its test run and Try it; false when the cards themselves changed (a rebuild then)
function rtPatch(box){const all=[...routinesData.routines,...routinesData.suggested||[],...routinesData.trying||[]],r=all.find(x=>x.id===rtForm.id),
  card=box.querySelector(`[data-rt="${rtForm.id}"]`),f=card?.querySelector('.rt-form');
 if(!r||!f||[...box.querySelectorAll('article[data-rt]')].map(a=>a.dataset.rt).sort().join()!==all.map(x=>x.id).sort().join())return false;
 if(r.state==='trying'){const b=card.querySelector('.rt-body');if(b&&r.test)setHTML(b,rtRun(r.test,1))}
 else if(rtForm.kind==='edit'&&rtForm.tried&&r.test){const old=f.querySelector('.rt-run'),h=document.createElement('template');setHTML(h,rtRun(r.test,1));if(old)old.replaceWith(h.content);else f.querySelector('.rt-form-acts').before(h.content)}
 for(const b of f.querySelectorAll('[data-rt-try]'+(rtForm.kind==='change'?',.primary':'')))b.disabled=r.test?.state==='running';
 rtStale=true;return true}
// The card being edited (else the first one on screen) stays where it was on screen; the page never shrinks meanwhile
function rtKeep(box,rebuild){const cards=[...box.querySelectorAll('article[data-rt]')],at=(rtForm&&cards.find(a=>a.dataset.rt===rtForm.id&&a.getBoundingClientRect().bottom>0))||cards.find(a=>a.getBoundingClientRect().bottom>0),
  id=at?.dataset.rt,top=at?.getBoundingClientRect().top;
 box.style.minHeight=box.offsetHeight+'px';try{rebuild()}finally{box.style.minHeight=''}
 const now=id&&box.querySelector(`[data-rt="${id}"]`),d=now?now.getBoundingClientRect().top-top:0;if(d)(rtScroller(box)||window).scrollBy(0,d)}
function rtScroller(box){for(let e=box.parentElement;e&&e!==document.body;e=e.parentElement){const o=getComputedStyle(e).overflowY;if((o==='auto'||o==='scroll')&&e.scrollHeight>e.clientHeight)return e}return null}
// Grows with its words, up to six lines (routines-page.css). It scrolls only once it is at its tallest: a height a fraction
// of a pixel short of its text (150% display scaling) showed a classic scrollbar (Windows) in an empty field.
function rtGrow(x){const p=x.parentElement;p.style.minHeight=p.offsetHeight+'px';x.style.height='';x.style.overflowY='';const want=x.scrollHeight+x.offsetHeight-x.clientHeight;
 x.style.height=want+'px';if(want>parseFloat(getComputedStyle(x).maxHeight)+1)x.style.overflowY='auto';p.style.minHeight=''}
async function routinesLoad(force){if(!force&&Date.now()-routinesAt<20000&&routinesData){routinesRender();return}
 try{routinesData=await request('api/routines');routinesAt=Date.now();rtMissed=0;routinesRender()}
 catch(e){errCaught(e);if(force&&routinesData)rtLook(Math.min(3e4,4e3*2**++rtMissed));else toast(e.message,true)}}
const rtPost=(action,args)=>request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action,args})});
// A search's setup (Add: one more Second-hand finds routine) or its Change search, saved
async function rtSearchSave(f){const b=f.querySelector('.primary'),url=f.elements.url.value.trim(),filters=f.elements.filters.value.trim();if(!url){f.elements.url.focus();return}
 if(f.dataset.rtSearchAdd){if(await rtDo('routine_template',{key:f.dataset.rtSearchAdd,url,filters},b,t('Routine added'))){rtSetup='';routinesRender()}return}
 const id=f.dataset.rtSearch;if(await rtDo('secondhand_search',{id,url,filters},b,t('Search changed'))){rtChanging.delete(id);routinesRender()}}
async function rtDo(action,args,b,done){if(b)b.disabled=true;try{routinesData={...routinesData,...await rtPost(action,args)};routinesAt=Date.now();routinesRender();if(done)toast(done);return true}catch(e){errCaught(e);toast(e.message,true);if(b)b.disabled=false;return false}}
// Edit and Change when: one at a time, under the card's text, with Save and Cancel (Esc, or a click outside on a computer).
// Edit's Try it shows a test run of the new words in the form; Change on a new one tries its new words.
// Script steps: shown when set or opened from Advanced (rtForm.open), no placeholders; typed text stays (rtForm.steps)
const rtStepsFlat=s=>({get:s?.get?.command||'',cwd:s?.get?.cwd||'',timeout:s?.get?.timeout?String(s.get.timeout):'',check:s?.check?.command||''});
const rtField=(k,label,v,more='')=>html`<label class="rt-field${more}">${label}<input data-step="${k}" value="${v}" autocomplete="off" autocapitalize="off" spellcheck="false"${k==='timeout'?html` inputmode="numeric"`:''}></label>`;
// The Machine's own recipe (machine/routines/recipe.py), read-only
const rtRecipe=l=>l?.length?html`<p class="rt-note">${t('Your Machine wrote these reads itself. It runs them before each run; they only read.')}</p><ul class="rt-recipe">${l.map(x=>html`<li><code>${x}</code>`)}</ul>`:'';
const rtStepsForm=(s,recipe)=>html`<fieldset class="rt-steps"><legend>${t('Advanced: script steps')}</legend><p class="rt-note">${t('Runs on this Machine. Get data feeds the routine; Check tests the result.')}</p>
 ${rtField('get',t('Get data'),s.get)}<div class="rt-step-row">${rtField('cwd',t('Folder'),s.cwd)}${rtField('timeout',t('Seconds'),s.timeout,' rt-secs')}</div>${rtField('check',t('Check'),s.check)}${rtRecipe(recipe)}</fieldset>`;
function rtStepsOf(f){const d=f.querySelector('.rt-steps');if(!d)return;const v=k=>d.querySelector(`[data-step="${k}"]`).value.trim(),s={};
 if(v('get'))s.get={command:v('get'),cwd:v('cwd'),...(v('timeout')?{timeout:v('timeout')}:{})};if(v('check'))s.check={command:v('check')};return s}
// Edit's name (rtForm.name) sits in the title's place (routines-page.css), Change's too on a new one; the words are the form's own field.
// A template's routine (machine/routines/templates.py) edits like any; once its words changed, Back to the template puts them back
const rtWordsIn=f=>[...f.elements].find(x=>x.matches('textarea,input:not(.rt-name):not([data-step])'));
function rtOpen(card,kind,words,focus=true){const adv=kind==='steps';if(adv){kind='edit';focus='get'}const id=card.dataset.rt;if((rtForm?.id!==id||rtForm.kind!==kind)&&!leaveOK(rtForm))return;const r=[...routinesData.routines,...routinesData.suggested||[],...routinesData.trying||[]].find(x=>x.id===id),same=rtForm?.id===id&&rtForm.kind===kind,tried=rtForm?.id===id&&rtForm.tried,busy=r?.test?.state==='running';
 const steps=same&&rtForm.steps||rtStepsFlat(r?.steps),open=adv||(same?rtForm.open:!!(steps.get||steps.check));
 $('#routines-view .rt-form')?.remove();card.querySelector('.more-actions')?.removeAttribute('open');rtForm={id,kind,typed:same&&rtForm.typed,words:words??(kind==='when'?'':r?.instructions||''),name:same&&rtForm.name!=null?rtForm.name:r?.name||'',tried,steps,open};
 card.querySelector('.actions').insertAdjacentHTML('beforebegin',html`<form class="rt-form" data-rt-form="${kind}">${kind==='when'?html`<input autocomplete="off" placeholder="${t(r?.trigger?'Whenever an invoice comes in':'Every weekday at 8')}" aria-label="${t('Change when')}">${r?.trigger&&lazyIn('rtmore')?rtCapPick(r.trigger):''}`:html`${kind!=='when'?html`<input class="rt-name" maxlength="80" autocomplete="off" spellcheck="true" autocapitalize="sentences" aria-label="${t('Name')}">`:''}<textarea class="rt-grow" rows="1" spellcheck="true" autocapitalize="sentences" aria-label="${t('Edit')}"></textarea>${open?rtStepsForm(steps,r?.recipe):''}`}${kind==='edit'&&tried&&r.test?rtRun(r.test,1):''}<p class="rt-form-acts">${kind==='change'?html`<button class="primary"${busy?html` disabled`:''}>${t('Try it')}</button>`:html`<button class="primary">${t('Save')}</button>${kind==='edit'&&r?.state!=='suggested'?html`<button type="button" class="ghost" data-rt-try${busy?html` disabled`:''}>${t('Try it')}</button>`:''}`}<button type="button" class="quiet" data-rt-cancel>${t('Cancel')}</button>${kind==='edit'&&r?.edited?html`<button type="button" class="quiet rt-back" data-rt-back>${t('Back to the template')}</button>`:''}</p></form>`.s);
 const fm=card.querySelector('.rt-form'),x=rtWordsIn(fm),nm=fm.querySelector('.rt-name');x.value=rtForm.words;if(nm)nm.value=rtForm.name;if(kind!=='when')rtGrow(x);if(focus){const y=card.querySelector(focus==='cap'?'.rt-form select[name="cap"]':`.rt-form [data-step="${focus}"]`)||x;y.focus({preventScroll:true});y.setSelectionRange?.(y.value.length,y.value.length)}}
function rtShut(back){const f=$('#routines-view .rt-form');rtForm=null;if(!f)return;const id=f.closest('[data-rt]')?.dataset.rt;f.remove();if(rtStale)routinesRender();
 if(back)$(`#routines-view [data-rt="${id}"] .more-actions>summary`)?.focus({preventScroll:true})}
// Not while it saves: it went from under the pointer and the click missed. Nor with something typed in it: that stays until Save or Cancel
document.addEventListener('pointerdown',e=>{const f=$('#routines-view .rt-form');if(f&&!f.dataset.rtSave&&!rtForm?.typed&&!f.contains(e.target)&&matchMedia('(pointer:fine)').matches&&!e.target.closest?.('[data-rt-do="edit"],[data-rt-do="when"],[data-rt-do="cap"],[data-rt-do="change"],[data-rt-do="steps"]'))rtShut()});
$('#routines-view').addEventListener('submit',e=>{e.preventDefault();if(e.target.closest('[data-rt-own]')){rtSearchSave(e.target);return}const f=e.target,input=rtWordsIn(f),words=input.value.trim(),b=f.querySelector('.primary'),steps=rtStepsOf(f),capIn=f.elements.cap,cap=capIn&&+capIn.value,capNew=!!capIn&&cap!==+capIn.querySelector('[selected]')?.value;
 if(!words&&!steps?.get&&!capNew)return;
 if(input.id==='rt-words'){rtDo('routine_try',{words},b).then(ok=>{if(ok)rtGrow(Object.assign($('#rt-words'),{value:''}))});return}
 const id=f.closest('[data-rt]').dataset.rt,kind=f.dataset.rtForm,nm=f.querySelector('.rt-name'),name=nm?.value.trim(),was=[...routinesData.routines,...routinesData.suggested||[],...routinesData.trying||[]].find(r=>r.id===id)?.name;
 const n=f.dataset.rtSave=++rtSaves+'';
 rtDo(kind==='change'?'routine_try':kind==='edit'?'routine_edit':'routine_when',{id,words,...(steps?{steps}:{}),...(nm&&name!==was?{name}:{}),...(capNew?{cap}:{})},b).then(ok=>{const g=$('#routines-view .rt-form');if(g?.dataset.rtSave!==n)return;delete g.dataset.rtSave;if(ok)rtShut()})});  // not one opened since
let rtSaves=0;
// As the chat box: Enter adds or saves, Shift+Enter or a phone's Enter is a new line
$('#routines-view').addEventListener('toggle',e=>{const d=e.target;if(d.tagName!=='DETAILS'||!d.closest('[data-rt]'))return;const k=rtDetailKey(d);d.open?rtDetails.add(k):rtDetails.delete(k)},true);
$('#routines-view').addEventListener('input',e=>{if(e.target.matches('.rt-grow'))rtGrow(e.target);if(rtForm&&e.target.closest('.rt-form')){rtForm.typed=1;const k=e.target.dataset.step;if(k)rtForm.steps[k]=e.target.value;else if(e.target.matches('.rt-name'))rtForm.name=e.target.value;else rtForm.words=e.target.value}});
$('#routines-view').addEventListener('keydown',e=>{const x=e.target,f=x.form;if(!f)return;if(e.key==='Escape'&&f.matches('.rt-form')){e.preventDefault();e.stopPropagation();rtShut(true);return}
 if(x.tagName!=='TEXTAREA'||e.key!=='Enter'||e.isComposing||e.keyCode===229||e.altKey)return;
 if(!(e.ctrlKey||e.metaKey)&&(e.shiftKey||matchMedia('(pointer: coarse)').matches))return;e.preventDefault();e.stopPropagation();f.requestSubmit()});
$('#routines-view').addEventListener('click',e=>{if(e.target.closest('[data-rt-cancel]')){rtShut(true);return}
 const bk=e.target.closest('[data-rt-back]');if(bk){rtDo('routine_edit',{id:rtForm.id,back:true},bk).then(ok=>{if(ok)rtShut()});return}
 const tr=e.target.closest('[data-rt-try]');if(tr){const words=rtWordsIn(tr.form).value.trim(),steps=rtStepsOf(tr.form);if(words||steps?.get){rtForm.tried=true;rtDo('routine_try',{id:rtForm.id,words,steps},tr)}return}
 const m=e.target.closest('[data-more]');if(m){const key=m.dataset.more,open=!expandedBodies.has(key);open?expandedBodies.add(key):expandedBodies.delete(key);m.previousElementSibling.classList.toggle('clamp',!open);m.setAttribute('aria-expanded',open);m.textContent=t(open?'Show less':'Show more');const c=rtShown.get(m.closest('[data-rt]')?.dataset.rt);if(c)c.s=c.redo();return}
 const tc=e.target.closest('[data-touch-add],[data-touch-drop]');if(tc){rtTouchSet(tc.dataset.touchAdd?{add:tc.dataset.touchAdd}:{remove:tc.dataset.touchDrop},tc);return}
 if(e.target.closest('[data-touch-find]')){const open=!rtFind;lazyRun('rtmore',()=>rtFindOpen(open));return}
 const th=lazyIn('rtmore')&&e.target.closest('#rt-touch-hits [data-hit]');if(th){rtFindPick(+th.dataset.hit);return}
 const su=e.target.closest('[data-rt-setup]');if(su){rtSetup=su.dataset.rtSetup;routinesRender();$('#routines-view [data-rt-own] [name]')?.focus();return}
 const sc=e.target.closest('[data-rt-search-cancel]');if(sc){if(sc.dataset.rtSearchCancel)rtChanging.delete(sc.dataset.rtSearchCancel);else rtSetup='';routinesRender();return}
 const se=e.target.closest('[data-rt-search-edit]');if(se){const id=se.dataset.rtSearchEdit;rtChanging.add(id);routinesRender();$(`#routines-view [data-rt-search="${CSS.escape(id)}"] [name]`)?.focus();return}
 const tp=e.target.closest('[data-rt-tpl]');if(tp){rtDo('routine_template',{key:tp.dataset.rtTpl},tp,t('Routine added'));return}
 const ex=e.target.closest('[data-rt-example]');if(ex){const x=(routinesData.examples||[]).find(x=>x.key===ex.dataset.rtExample);if(x)rtDo('routine_try',{words:x.words},ex).then(ok=>{const a=ok&&$('#routines-view .rt-try');if(a){a.tabIndex=-1;a.scrollIntoView({block:'center'});a.focus({preventScroll:true})}});return}
 const old=e.target.closest('[data-rt-old]');if(old){const choice=old.dataset.rtOld;rtDo('routine_old_job',{id:old.closest('[data-rt]').dataset.rt,choice},old,choice==='off'?t('Old job turned off'):'');return}
 const b=e.target.closest('[data-rt-do]');if(!b)return;const card=b.closest('[data-rt]'),id=card.dataset.rt,what=b.dataset.rtDo;
 if(what==='accept')rtDo('routine_accept',{id,...(routinesData.trying||[]).some(r=>r.id===id&&rtSkillOff(r))?{skill_on:true}:{}},b,t('Routine added'));
 else if(what==='no')rtDo('routine_state',{id,to:'stop'},b);
 else if(what==='again')rtDo('routine_run_again',{id},b,t('Running it now'));
 else if(what==='now')rtDo('routine_run_now',{id},b,b.textContent===t('Test against history')?'':t('Running it now'));
 else if(what==='edit'||what==='when'||what==='change'||what==='steps')rtOpen(card,what);
 else if(what==='cap')rtOpen(card,'when',undefined,'cap');
 else if(what==='stop'&&!b.dataset.sure){e.stopPropagation();b.dataset.sure='1';b.textContent=t('Stop for good?');setTimeout(()=>{if(b.isConnected){delete b.dataset.sure;b.textContent=t('Stop')}},4000)}
 else rtDo('routine_state',{id,to:what},b,what==='stop'?t('Routine stopped'):'')});
// The Nth workday as a rhythm, as todos-repeat.js says it on a to-do
const REPEAT_WORKDAY_OPTION={1:'Monthly on the 1st workday',2:'Monthly on the 2nd workday',3:'Monthly on the 3rd workday',4:'Monthly on the 4th workday',5:'Monthly on the 5th workday','-1':'Monthly on the last workday'};
