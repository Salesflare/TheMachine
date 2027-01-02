// Reviews while they happen (Connections, above the finished ones; the first look also on Suggestions): what each running
// review is doing, from its own steps, and the next one. Polled every few seconds while one runs; a finished one moves to
// the lists below.
const REVIEW_ACTIVE=['starting','running','recovering'];
const FIRST_LOOK_WAIT={model:'It starts once your main model can run: sign in for it or add a key.',model_check:'It starts once your AI answers a short test.',sources:'It starts once a source has brought in its first messages.',settling:'It starts in a few minutes, once the first import settles.',mail:'It starts when your mail is in.',quiet:'Nothing came in from the past week yet.',retry:'The last try did not finish; it tries again shortly.',due:'Starting now.'};
// A first look whose tries keep failing (first_look.failing / first_dig.failing: tries in a row that failed, from the
// third on, as FIRST_LOOK_TRIES) says so in one line instead of "tries again shortly" or "Reading on"
const FL_KEEPS_FAILING=3,flFailing=f=>(+f?.failing|0)>=FL_KEEPS_FAILING;
const flWait=fl=>fl?.why==='retry'&&flFailing(fl)?t('The last tries did not finish. Still trying.'):aiFailed(fl)&&!setupStep()?aiFailedText(fl):t(FIRST_LOOK_WAIT[fl?.state==='due'||fl?.why==='model'&&fl.starting?'due':fl?.why]||'');
const AI_FAILED='Your AI didn’t answer a short test. Sign in again or use another AI.',aiFailed=fl=>fl?.why=='model_check'&&'error'in fl;
// With a line about the plan (model_check.plan_note); in the phone app only what Claude needs
const AI_PLAN={chatgpt:['','This ChatGPT account is on the free plan. The Machine works best with a paid plan.'],claude:['This needs a paid Claude plan.','This Claude account is on the free plan. This needs a paid Claude plan.']};
// A usage limit or no credits left (model_check.limit_note): no sign-in helps, so say that and that it goes on by itself
const AI_LIMIT={limit:'Your AI reached its usage limit. Your first look starts by itself once it resets.',quota:'Your AI account is out of credits. Add credits with your provider, and your first look starts by itself.'};
// The owner's own API key refused (model_check.key_refused): only a new key or another AI helps, and the first look waits for it
const AI_KEY_REFUSED='Your API key stopped working. Check its credits, add a new key or use another AI.';
// A key that works, but not for this model (model_check.NO_MODEL): its project or account has to allow it
const aiNoModel=fl=>t(fl.provider==='openai'?'Your OpenAI key can’t use {}. Allow it in your OpenAI project, or use another AI.':'Your API key can’t use {}. Allow it with your provider, or use another AI.',fl.no_model);
// A check that never reached the AI (model_check.unreached: no answer in time, the Gateway still starting): retried by itself
const AI_UNREACHED='Your AI didn’t answer yet. It tries again in a few minutes.';
const aiFailedText=fl=>fl.unreached?t(AI_UNREACHED):fl.no_model?aiNoModel(fl):fl.free_tier?aiFreeText():fl.key_refused?t(AI_KEY_REFUSED):AI_LIMIT[fl.limit]?t(fl.limit==='quota'&&self.NO_BUY?'Your AI account is out of credits. Your first look starts by itself once it has credits again.':AI_LIMIT[fl.limit]):[AI_FAILED,fl.plan==='chatgpt'&&self.NO_BUY?'':AI_PLAN[fl.plan]?.[fl.plan_free?1:0]].filter(Boolean).map(x=>t(x)).join(' ');
const flDetail=i=>i.detail?make('details',{class:'fl-detail'},make('summary',{},t('Details')),make('p',{translate:'no'},i.detail)):'';
const firstLookDays=(fl,run)=>{const hours=run?run.window_hours:fl?.quick&&fl.hours;return hours?Math.max(1,Math.round(hours/24)):fl?.days||7};
function reviewLiveRows(live){const rows=[];const name=id=>{const c=(state.connectors||[]).find(c=>c.id===id);return c?(c.display_name||c.email||id):id};
for(const r of live.runs||[]){const total=r.planned||r.claimed_count||0,done=Math.min(r.done_count||0,total||Infinity);const steps=r.steps||[],[latest,...earlier]=steps;
const what=r.preview||r.promising||r.window_hours?t(r.preview&&!r.auto?'Preview: your last {} days':'First look: your last {} days',live.first_dig?.days||firstLookDays(live.first_look,r)):'Checking new messages';
rows.push(make('div',{class:'review-live','data-run':r.run_id},chipNode(r.status==='recovering'?'Paused':'Checking','amber'),
 make('span',{class:'grow'},what,total?[' · ',make('b',{},`${done} of ${total}`),' signals']:'',(r.account_ids||[]).length?' · '+[...new Set(r.account_ids.map(name))].join(', '):''),timeNode(r.started_at),'\n',
 latest?make('ul',{class:'steps','aria-live':'polite'},make('li',{},latest.title)):make('p',{class:'muted'},'Starting…'),
 earlier.length?make('details',{class:'earlier-steps'},make('summary',{},'Earlier steps'),make('ul',{class:'steps'},earlier.map(x=>make('li',{},x.title)))):'',
 r.preview?make('small',{},'A preview: to-dos show under To-dos, and nothing is sent or done.'):''))}
if(!(live.runs||[]).length&&startsByItself()){if(!setupStep())rows.push(make('div',{class:'review-live queued'},chipNode(aiConnecting()?'Connecting':'Starting','lavender'),make('span',{class:'grow'},setupLine())));return rows}
if(!(live.runs||[]).length&&state.reviews_on===false){const on=turnOn(),fl=live.first_look;
 rows.push(make('div',{class:'review-live queued'},chipNode('Off','orange'),make('span',{class:'grow'},t('Checks are off.'),fl?.state==='waiting'?` ${t('A first look at your last {} days comes first.',firstLookDays(fl))} ${flWait(fl)}`:''),
  on.said?make('small',{},on.said):on.url?make('a',{class:'head-link',href:on.url,...on.here&&{'data-here':on.here}},on.action):make('code',{},'./install.sh --activate')));return rows}
if(!(live.runs||[]).length&&live.queue){const q=live.queue,n=()=>q.waiting.toLocaleString(DL);
 rows.push(make('div',{class:'review-live queued'},chipNode(q.why==='night'?'Paused':q.first?'First':'Next','lavender'),
  make('span',{class:'grow'},q.why==='mail'?(q.first?t('First check starts when your mail is in'):t('Next check starts when your new mail is in')):q.first?t(['{} message waiting for its first check','{} messages waiting for their first check'],n()):t(['{} message waiting for the next check','{} messages waiting for the next check'],n())),
  make('small',{},q.why==='night'?fmtHM(new Date(q.starts_at)):q.why==='mail'?(q.waiting?t(['{} message so far','{} messages so far'],n()):'Importing your mail'):q.why==='mail_in'?'Your mail is in. Starting now':`Starts ${ago(q.starts_at)}`)))}
if(!(live.runs||[]).length&&!live.queue&&live.first_look?.state==='waiting')rows.push(make('div',{class:'review-live queued'},chipNode('First look','lavender'),make('span',{class:'grow'},`A first check of your last ${live.first_look.days} days`),make('small',{},flWait(live.first_look))));
return rows}
// The first look (a review of the last days, right after setup): while there are no cards yet it is the empty
// state itself; once cards come in, a slim progress strip under the counters.
// Also with reviews off (where the first look happens): waiting for it is not "All clear".
// A batch saves what it read at its end. In between only the bar moves, at the pace the earlier batches took
// (first_dig.pace), one signal short of the batch until it saved, and never back. The number in the line is what its
// batches saved, never a guess: a count ticking up a signal every few seconds said "Reading 11 of 132" while nothing
// had been read yet, and its sliver of a bar looked stuck (2026-11-09).
const flSeen=new Map();let flPeak=0,flTotal=0,flRead=0,flPct=0,flUnit;
const flInt=v=>Math.max(0,+v|0),flLeft=run=>run?Math.max(0,(run.planned||run.claimed_count||0)-(run.done_count||0)):0;
// Once this device saw the first look start, a screen drawn from an older copy (a reload while the Machine restarts as
// reviews turn on) never goes back to "Connecting ChatGPT…": it says the first look is on, without a count
const FL_SEEN_KEY='first-look-seen',flSeenAt=()=>{try{return +localStorage.getItem(FL_SEEN_KEY)||0}catch{return 0}};
const flBack=()=>Date.now()-flSeenAt()<36e5&&!state.first_look_done&&(!!aiConnecting()||shownCached||netDown);
function flMark(){if(Date.now()-flSeenAt()<6e4)return;try{localStorage.setItem(FL_SEEN_KEY,String(Date.now()))}catch{}}
function flRunDone(run,pace){const total=run.planned||run.claimed_count||0,real=Math.min(run.done_count||0,total);if(!total)return 0;
 const start=Math.min(flSeen.get(run.run_id)??Infinity,Date.now()-1000*(+run.duration_seconds||0));flSeen.set(run.run_id,start);
 return Math.max(real,Math.min(total-1,Math.floor((Date.now()-start)/1000/Math.max(1,+pace||2))))}
const firstLookEnding=live=>live?.first_look_end&&live.first_look_end!==state.first_look_done?.at;
// While it digs (live.first_dig): one bar over the whole week, also between its batches, until it has its to-dos or read the week
function firstLookInfo(live){const run=(live.runs||[]).find(r=>r.preview||r.window_hours||r.promising),fl=live.first_look,dig=live.first_dig;flUnit=dig?.unit||fl?.unit||flUnit;
// read already counts what a running batch saved (its done_count), so only the batch's estimate beyond that is added;
// the total only grows (new mail), so the count never looks like it went back
if(dig&&(dig.total||!run)){const total=flTotal=Math.max(flTotal,0,+dig.total|0),todos=+dig.todos|0,ahead=run?Math.max(0,flRunDone(run,dig.pace)-(run.done_count||0)):0,read=flRead=Math.min(total,Math.max(flRead,flInt(dig.read))),done=Math.min(total,Math.max(flPeak,read+ahead));flPeak=done;flMark();
 return{title:t('Taking a first look at your last {} days',dig.days||7),bar:true,on:!!run,done,read,batch:Math.min(flLeft(run),total-read),total,unit:dig.unit,
  // the week is read and held little: it reads the month before it now, with no count until it chose from that
  ...(!run&&dig.month==='ahead'?{total:0,title:t('Looking through your past month')}:{}),
  wait:!run&&dig.failing?(flFailing(dig)?t('The last tries did not finish. Still trying.'):t(FIRST_LOOK_WAIT.retry)):todos?t(['Found {} to-do. Reading on.','Found {} to-dos. Reading on.'],todos):flEta(!dig.read&&!run?.done_count||!run&&dig.month==='ahead'?'':t('Nothing for you yet. Reading on.'))}}
// A batch still ending after the first look stopped digging (first_look_done) is not a new count: its own "9 of 40" after
// "30 of 132" looked like it went back (2026-11-09); the ending's line says what it read
if(state.first_look_done&&!(run?.started_at>state.first_look_done.at)&&!firstLookEnding(live))return null;
if(run){const total=run.planned||run.claimed_count||0;flMark();return{title:t('Taking a first look at your last {} days',firstLookDays(fl,run)),done:flRunDone(run,2),read:Math.min(total,flInt(run.done_count)),batch:flLeft(run),total}}
const flPlan=f=>{const total=flTotal=Math.max(flTotal,flInt(f?.total??f?.waiting)),read=Math.min(total,flRead),done=Math.min(total,Math.max(flPeak,read));return{bar:true,done,read,total,on:false,unit:flUnit}};
if(firstLookEnding(live))return{title:t('Taking a first look at your last {} days',firstLookDays(fl)),...flPlan(fl)};
// the mailbox was read and the week had nothing: that, not a first look that "starts soon"
if(fl?.state==='waiting'&&fl.why==='quiet')return{title:flWait(fl),wait:false};
// not "All clear" before the first read ends; a usage limit says itself below, never "first to-dos in a few minutes"
if(startsByItself()&&fl?.state!=='due'&&!(aiFailed(fl)&&fl.limit==='limit'))return setupStep()?{title:t('Your first to-dos show up here'),wait:false}:flBack()?{title:t('Taking a first look at your last {} days',firstLookDays(fl)),...flPlan(fl)}:{title:setupLine(),working:!!aiConnecting(),...flPlan(fl)};
if((fl?.state==='waiting'&&(fl.why!=='model'||fl.starting))||fl?.state==='due'){const bar=!aiFailed(fl),w=flWait(fl),days=firstLookDays(fl);return{title:t('A first look at your last {} days starts soon',days),...(bar?flPlan(fl):{}),wait:bar&&fl.why!=='retry'?flEta(w):w,detail:fl.error}}return null}
// the counts are whole numbers before they reach the page, whatever the status says
// While it looks there is the count and one short line, no more ("too much text during initial passes", 2026-12-31): how
// far it read (messages when not every source is mail), as its batches saved it (i.read; a bar drawn without one reads
// its done): "Reading 132 emails…", then "Reading 20 of 132 emails…"
const FL_COUNT={email:['Reading {} of {} emails…',['Reading {} email…','Reading {} emails…']],message:['Reading {} of {} messages…',['Reading {} message…','Reading {} messages…']]};
const flReadOf=i=>Math.min(flInt(i.done),flInt(i.read??i.done));
const flEta=w=>firstEta()?t('First to-dos in about {} min.',firstEta()):w;
const flWidth=i=>{const pct=i.total?Math.round(100*i.done/i.total):0;return (i.bar?flPct=Math.max(flPct,pct):pct)+'%'};
const flOn=i=>!!(i.batch&&i.on!==false);
function flCount(i){const total=flInt(i.total),read=flReadOf(i);if(!total||i.on===false&&!read)return '';
 const w=FL_COUNT[i.unit==='email'?'email':'message'],n=v=>v.toLocaleString(DL);
 return read?t(w[0],n(read),n(total)):t(w[1],total===1?1:n(total))}
// The count is the headline; before there is one, or while the AI connects, what it is about to do
const flHead=i=>{const n=i.working?'':flCount(i);return make('strong',n?{class:'fl-count'}:i.working?{class:'backfill-run'}:{},n||i.title)};
// The bar is where it is by now (i.done: what was read plus the time the batch in hand has taken), its value what was read
function firstLookBar(i){if(!i.total&&!i.bar)return [];
 return [make('span',{class:'fl-bar'+(flOn(i)?' fl-on':''),role:'progressbar','aria-label':'Signals checked',...(i.total?{'aria-valuemin':'0','aria-valuemax':i.total,'aria-valuenow':flReadOf(i)}:{})},
  make('i',{style:{width:flWidth(i)}}))]}
// "a, b and c" in the owner's language ("a, b or c" with type disjunction, todos-cards.js)
const andList=(l,type='conjunction')=>{try{return new Intl.ListFormat(I18N.lang||'en',{type}).format(l)}catch{return l.join(', ')}};
const firstLookInner=i=>[make('img',{class:'sticker',src:'brand/wave.webp','data-blink':'brand/wave-blink.webp','data-look':'brand/wave-look.webp','data-hand':'brand/wave-hand.webp',alt:''}),make('div',{},flHead(i),firstLookBar(i),i.wait===false?'':make('small',{},i.wait||flEta(t('To-dos show up here as they come.'))),flDetail(i))];
// The list's empty state while the first look runs: a place the list fills with firstLookFill once it is on the page
const firstLookEmpty=i=>i?html`<div class="empty all-clear first-look-empty"></div>`:'';
function firstLookFill(){const box=$('#suggestions .first-look-empty'),i=box&&firstLookInfo(state.review_live||{});if(i)flPut(box,firstLookInner(i))}
// Each poll draws the first look again: only what changed is replaced, so a line whose text is the same (the
// status line, "Nothing for you yet. Reading on.") stays the same node and doesn't fade in again. The sticker is left alone (its blinks change it), and an opened Details stays open.
function flMorph(old,fresh){if(old.isEqualNode(fresh)||old.tagName==='IMG'&&old.getAttribute('data-blink')===fresh.getAttribute('data-blink'))return;
 for(const a of fresh.attributes)if(old.getAttribute(a.name)!==a.value)old.setAttribute(a.name,a.value);
 for(const a of [...old.attributes])if(a.name!=='open'&&!fresh.hasAttribute(a.name))old.removeAttribute(a.name);
 const a=[...old.childNodes],b=[...fresh.childNodes];
 if(a.length!==b.length||a.some((n,k)=>n.nodeName!==b[k].nodeName)){old.replaceChildren(...b);return}
 a.forEach((n,k)=>n.nodeType===1?flMorph(n,b[k]):n.nodeValue!==b[k].nodeValue&&(n.nodeValue=b[k].nodeValue))}
function flPut(box,nodes){const fresh=box.cloneNode(false);fresh.append(...nodes.filter(n=>n!==''&&n!=null));flMorph(box,fresh)}
// The first look's ending (state.first_look_done): what it read, in counts, so an empty list says what the Machine did,
// with one or two next steps that fit this setup: after none or one to-do (FIRST_LOOK_FEW), once the list is empty.
// With to-dos, one line above them. Counts only, never a message, and never more than the line ("too much text
// during initial passes", 2026-12-31).
const FL_KINDS=[['email',['{} email','{} emails']],['meeting',['{} meeting','{} meetings']],['message',['{} message','{} messages']],['other',['{} other signal','{} other signals']]];
const flList=(counts,words)=>andList(words.filter(([k])=>(+counts?.[k]|0)>0).map(([k,w])=>t(w,+counts[k]|0).replace(/^(\d+) /,'$1\u00a0')));
// First what someone from the mail just read wrote (d.ask, machine/app/first_ask.py): something to get, not one more thing to
// connect. Then a concrete offer: a source that mails the owner often (d.connect, "Connect Slack"), the setup steps that
// fit. Without such a person the offers lead, then one general question (Search's ask), else Talk or a to-do of their own.
const FL_NEXT={calendar:'Connect your calendar',inbox:'Add another inbox',ask:'Ask what changed this week',talk:'Talk to me',todo:'Give me a to-do'};
const flAskOf=d=>{const p=d.ask?.[scopeFilter];return p&&typeof palAskable==='function'&&palAskable()?p:null};
function flNext(d){const p=flAskOf(d),who=p?[{key:'person',label:p.week==='this'?t('Ask what {} said this week',p.name):t('Ask what {} said last week',p.name)}]:[];
 const steps=[...who,...(d.connect||[]).map(c=>({key:'connect',service:c.service,label:t('Connect {}',c.label)})),
  ...(d.next||[]).filter(k=>k==='calendar'||k==='inbox').map(k=>({key:k,label:t(FL_NEXT[k])}))];
 const last=typeof palAskable==='function'&&palAskable()?'ask':typeof talkOk==='function'&&talkOk()?'talk':'todo';
 return [...steps,{key:last,label:t(FL_NEXT[last])}].slice(0,2)}
// Whether What I've learned holds anything (learnedList draws these, learning-missed.js)
const learnedAny=()=>['profile','voices','facts','rules_waiting','facts_ended','moved','bring_in'].some(k=>state[k]?.length)||!!state.goals||state.facts_count>0;
// Goals (machine/routines/goals.py): null while off, so nothing at all; else learning-goals.js draws them, loaded the first time they show
const goalsBox=()=>state.goals?lazyIn('goals')?goalsSection():(lazyRun('goals',()=>lazyRun('learning',()=>learnEdit==null&&setHTML($('#facts'),learnedList()))),''):'';
const FL_FOUND=['Read {} and found {} to-do.','Read {} and found {} to-dos.'];
function firstLookEnd(){const d=state.first_look_done;if(!d||d.todos>1)return '';
 if(d.failed)return html`<div class="empty all-clear first-look-end"><img class="sticker" src="brand/sad.webp" alt=""><div><span class="fl-read">${t('The first look did not finish.')}</span></div>${state.reviews_on?checkButton():''}</div>`;
 const kinds=flList(d.kinds,FL_KINDS);
 const line=!kinds?t('Nothing came in from the past week yet.'):d.todos?t(FL_FOUND,kinds,d.todos):t('Read {}. Nothing needs you so far.',kinds);
 return html`<div class="empty all-clear first-look-end"><img class="sticker" src="brand/wave.webp" alt=""><div><span class="fl-read">${line}</span></div><div class="fl-next">${flNext(d).map((x,i)=>x.service?html`<button type="button" class="${i?'quiet':''}" data-connect-open="${x.service}">${x.label}</button>`:html`<button type="button" class="${i?'quiet':''}" data-fl-next="${x.key}">${x.label}</button>`)}</div></div>`}
function firstLookNote(shown){const d=state.first_look_done;if(!d||!d.todos||d.acted||!shown||scopeFilter!=='all')return '';const kinds=flList(d.kinds,FL_KINDS);if(!kinds)return '';
 return html`<p class="first-look-note">${t(FL_FOUND,kinds,d.todos)}</p>`}
$('#suggestions').addEventListener('click',e=>{const b=e.target.closest('[data-fl-next]');if(!b)return;const k=b.dataset.flNext;
 if(k==='talk'){talkMain();return}if(k==='todo'){newTodo();return}
 if(k==='person'){const p=flAskOf(state.first_look_done||{});if(!p)return;const q=p.week==='this'?t('what did {} say this week?',p.name):t('what did {} say last week?',p.name);
  lazyRun('palette',()=>{palShow();pal.hint={q,plan:{person:p.id,from:p.from,to:p.to,said_by:'person'}};palTry()});return}
 if(k==='ask'){lazyRun('palette',()=>{palShow();pal.hint={q:t('what changed this week?')};palTry()});return}showTab('health','add');connectAdd(true)});
function renderFirstLook(live){const i=mailUnknown()?null:firstLookInfo(live),el=$('#first-look'),empty=$('#suggestions .all-clear');
if(empty){el.hidden=true;if(i){empty.classList.add('first-look-empty');flPut(empty,firstLookInner(i))}else if(empty.classList.contains('first-look-empty'))refresh();return}
if(i){flPut(el,[flHead(i),...firstLookBar(i),i.wait?make('small',{},i.wait):'',flDetail(i)]);el.hidden=false}else el.hidden=true}
// The bar moves between polls: only the bar and the count change, a second at a time
function firstLookTick(){if(document.hidden||!state)return;const i=firstLookInfo(state.review_live||{});if(!i?.total)return;
 for(const box of document.querySelectorAll('#first-look,#suggestions .first-look-empty')){const bar=box.querySelector('.fl-bar');if(!bar)continue;
  const head=box.querySelector('strong');if(head)flMorph(head,flHead(i));
  bar.classList.toggle('fl-on',flOn(i));bar.setAttribute('aria-valuenow',flReadOf(i));bar.setAttribute('aria-valuemax',i.total);bar.firstChild.style.width=flWidth(i)}}
setInterval(firstLookTick,1000);
function renderReviewLive(){const live=state.review_live||{},rows=reviewLiveRows(live);$('#review-live').replaceChildren(...rows);const none=$('#analyses .no-reviews');if(none)none.hidden=!!rows.length;renderFirstLook(live)}
let reviewWasLive=false,cardWaiting=false;
// While a review runs, or the first look is about to start, look every 5 s; a card a running review just saved shows at once
// A hosted Machine waiting for its AI is looked at too: the sign-in on its setup page ends any moment, and the page
// moves on by itself (a full refresh once the model can run, so reviews turning on shows as well)
const waitingForAI=()=>!!state?.manage_url&&state.reviews_on===false&&/^model/.test(state.review_live?.first_look?.why);
const firstLookPending=()=>{const l=state?.review_live,f=l?.first_look;return !!(l?.first_dig||firstLookEnding(l)||f?.state==='due'||f?.state==='waiting'&&(f.why!=='model'||f.starting)||waitingForAI())};
setInterval(async()=>{if(document.hidden||!state||!((state.review_live?.runs||[]).length||reviewWasLive||cardWaiting||firstLookPending()))return;try{const live=await request('api/reviews/live');const running=(live.runs||[]).length;
if(firstLookEnding(live)){refreshWhenReady();return}
const before=state.review_live?.cards,fresh=live.cards&&before&&(live.cards.newest!==before.newest||live.cards.count!==before.count);
// typing: on the next look, also once the review ended
if(fresh&&!canRefresh()){reviewWasLive=!!running;cardWaiting=true;state.review_live={...live,cards:before};renderReviewLive();return}
const aiReady=waitingForAI()&&!/^model/.test(live.first_look?.why),aiChanged=(live.ai_connecting?.name||null)!==(state.review_live?.ai_connecting?.name||null);
if((!running&&reviewWasLive)||fresh||aiReady){reviewWasLive=!!running;cardWaiting=false;state.review_live=live;refresh();return}cardWaiting=false;reviewWasLive=!!running;state.review_live=live;renderReviewLive();if(aiChanged)renderNeedsYou()}catch(e){}},5000);
