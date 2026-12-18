// Recurring to-dos (recurring.py, docs/help/recurring.md): a to-do that comes back on a rhythm. One short line on the
// to-do ("Repeats monthly on the first Monday", and "missed 1" when dates passed while it stayed open), a tap on it to
// change, skip or stop; Repeat… in its … menu; Repeats in New to-do; "repeat this every month" or "stop repeating" in its chat; and the
// one-time "Make this a recurring to-do?" above the list. Nothing is made or sent without the owner's tap.
const REPEAT_ICON=html`<svg class="ci" viewBox="0 0 24 24" aria-hidden="true"><path d="M17 3.5l3 3-3 3M20 6.5H8.5A4.5 4.5 0 0 0 4 11v.5M7 20.5l-3-3 3-3M4 17.5h11.5A4.5 4.5 0 0 0 20 13v-.5"/></svg>`;
// Whole lines, built here: "Monthly on the first Monday" .. "Repeats monthly on the last Sunday" (gender, case)
const RP_NTH={1:'first',2:'second',3:'third',4:'fourth','-1':'last'},RP_DAY=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
const rpNthLine=(p,nth,d)=>t(`${p} on the ${RP_NTH[nth]} ${RP_DAY[d.getDay()]}`);
// The Nth or last workday of the month (Monday to Friday, without the owner's public holidays; recurring.py)
const REPEAT_WORKDAY={1:'Repeats on the 1st workday of the month',2:'Repeats on the 2nd workday of the month',3:'Repeats on the 3rd workday of the month',4:'Repeats on the 4th workday of the month',5:'Repeats on the 5th workday of the month','-1':'Repeats on the last workday of the month'};
const REPEAT_WORKDAY_OPTION={1:'Monthly on the 1st workday',2:'Monthly on the 2nd workday',3:'Monthly on the 3rd workday',4:'Monthly on the 4th workday',5:'Monthly on the 5th workday','-1':'Monthly on the last workday'};
const rpDate=iso=>new Date(String(iso).slice(0,10)+'T12:00');
const rpWeekday=d=>localeDate(d,DL,{weekday:'long'});
const rpMonthDay=d=>localeDate(d,DL,{day:'numeric',month:'long'});
// Which weekday of its month a day is: 1 to 4, or -1 for a fifth one (always the last)
const rpNth=d=>d.getDate()>28?-1:Math.floor((d.getDate()-1)/7)+1;
function repeatText(rule,anchor){if(!rule)return '';const d=rpDate(anchor),n=rule.n||1,wd=rpWeekday(d);
 if(rule.unit==='weekday')return t('Repeats on weekdays');
 if(rule.unit==='day')return n===1?t('Repeats daily'):t('Repeats every {} days',n);
 if(rule.unit==='week')return n===1?t('Repeats weekly on {}',wd):t('Repeats every {} weeks on {}',n,wd);
 if(rule.unit==='year')return t('Repeats yearly on {}',rpMonthDay(d));
 if(n>1)return t('Repeats every {} months',n);
 if(rule.workday!=null)return REPEAT_WORKDAY[rule.workday]?t(REPEAT_WORKDAY[rule.workday]):t('Repeats on workday {} of the month',rule.workday);
 return rule.nth!=null?rpNthLine('Repeats monthly',rule.nth,d):t('Repeats monthly on day {}',d.getDate())}
// The choices, from the date the to-do is for (its due date, else today): the weekday, day and date come from it
function repeatOptions(base){const d=rpDate(base),wd=rpWeekday(d),nth=rpNth(d);
 return [[{unit:'day',n:1},t('Daily')],[{unit:'weekday',n:1},t('Weekdays')],[{unit:'week',n:1},t('Weekly on {}',wd)],
  [{unit:'month',n:1},t('Monthly on day {}',d.getDate())],[{unit:'month',n:1,nth},rpNthLine('Monthly',nth,d)],[{unit:'year',n:1},t('Yearly on {}',rpMonthDay(d))]]}
const rpSame=(a,b)=>!!a&&!!b&&a.unit===b.unit&&(a.n||1)===(b.n||1)&&(a.nth??null)===(b.nth??null)&&(a.workday??null)===(b.workday??null);
// The rhythm alone ("Weekly"), for the to-do's line when its due chip already says the day
function repeatShort(rule){if(!rule)return '';const n=rule.n||1;
 if(rule.unit==='weekday')return t('Weekdays');
 if(rule.unit==='day')return n===1?t('Daily'):t('Every {} days',n);
 if(rule.unit==='week')return n===1?t('Weekly'):t('Every {} weeks',n);
 if(rule.unit==='year')return t('Yearly');
 return n>1?t('Every {} months',n):t('Monthly')}
// The to-do's one line: a quiet chip that opens Repeat. Beside a due chip only the rhythm ("Due Monday · ↻ Weekly"); the
// whole rule is its accessible name and under Details (cardFields).
const repeatChip=s=>{const r=s.repeats;if(!r||closed(s))return '';const full=repeatText(r.rule,r.anchor),short=dueChip(s)?repeatShort(r.rule):'',missed=r.missed?' · '+t('missed {}',r.missed):'';
 return html`<button type="button" class="chip scope repeat${r.missed?html` missed`:''}" data-repeat="${s.id}" title="${t('Change how it repeats')}"${short?html` aria-label="${full+missed}"`:''}>${raw(REPEAT_ICON)}<span>${(short||full)+missed}</span></button>`};
async function repeatPost(action,args){return sharePost(action,args)}
// Custom…: a rhythm in words ("every 2 weeks", "every last Friday"), read by the Machine; Enter or the line sets it
function repeatCustom(box,set){const wrap=box.querySelector('.rp-custom'),input=wrap.querySelector('input'),read=wrap.querySelector('.nc-read');let timer,got=null;
 wrap.hidden=false;input.focus();
 const look=async()=>{const q=input.value.trim();got=null;if(q.length<3){read.textContent='';return}
  try{const r=await repeatPost('repeat_read',{text:q});if(input.value.trim()!==q)return;
   if(r.rule){got=r;const b=document.createElement('button'),k=document.createElement('small');b.type='button';b.className='link';b.dataset.rpSet='';b.textContent=repeatText(r.rule,r.anchor);k.textContent=t('Enter sets it');read.replaceChildren(b,' ',k)}
   else read.textContent=t('I can’t read that yet. Try every 2 weeks or every last Friday.')}catch(e){errCaught(e)}};
 input.addEventListener('input',()=>{clearTimeout(timer);timer=setTimeout(look,250)});
 input.addEventListener('keydown',async e=>{if(e.key!=='Enter'||e.isComposing)return;e.preventDefault();clearTimeout(timer);if(!got)await look();if(got)set(got.rule,got.anchor)});
 read.addEventListener('click',e=>{if(e.target.closest('[data-rp-set]')&&got)set(got.rule,got.anchor)})}
const rpListHTML=(base,cur)=>html`<div class="rp-list" role="group" aria-label="${t('How often')}">${repeatOptions(base).map(([r,label],i)=>html`<button type="button" data-rp="${i}" aria-pressed="${rpSame(r,cur)}">${label}</button>`)}<button type="button" data-rp="custom">${t('Custom…')}</button></div><div class="rp-custom" hidden><input type="text" autocomplete="off" aria-label="${t('How often?')}" placeholder="${t('Every 2 weeks, every last Friday')}"><p class="nc-read" aria-live="polite"></p></div>`;
// Repeat… in a to-do's … menu, or a tap on its repeat chip: a small box in the to-do, like its project's picker. While it
// repeats, Skip this one and Stop repeating are in the box too.
function repeatPick(id,anchor){const s=(state.suggestions||[]).find(x=>x.id===id);if(!s||closed(s))return;document.querySelector('.repeat-picker')?.remove();
 const r=s.repeats,base=r?.due||s.due||localDay(new Date());
 const box=document.createElement('div');box.className='project-picker repeat-picker';box.setAttribute('role','dialog');box.setAttribute('aria-label',t('Repeat'));
 setHTML(box,html`<p class="rp-head">${REPEAT_ICON}<span>${r?repeatText(r.rule,r.anchor):t('Repeat this to-do')}</span></p>${rpListHTML(base,r?.rule)}<div class="actions">${r?html`<button type="button" class="ghost" data-repeat-skip="${s.id}">${t('Skip this one')}</button><button type="button" class="ghost" data-rp-act="stop">${t('Stop repeating')}</button>`:''}<button type="button" class="quiet" data-rp-act="cancel">${t('Cancel')}</button></div>`);
 anchor.closest('details.more-actions,details.chat-menu')?.removeAttribute('open');(anchor.closest('.card')||anchor.closest('.chat-main')||document.body).appendChild(box);box.querySelector('button[aria-pressed="true"],button')?.focus();
 const set=async(rule,repeat=rule)=>{box.querySelectorAll('button').forEach(b=>b.disabled=true);
  try{const got=await repeatPost('card_repeat',{suggestion_id:id,repeat});const x=(state.suggestions||[]).find(y=>y.id===id);if(x)x.repeats=got.repeats||undefined;box.remove();
   toast(got.repeats?repeatText(got.repeats.rule,got.repeats.anchor)+'.':t('Stopped repeating.'));if(typeof render==='function')render();refresh()}
  catch(err){errCaught(err);box.querySelectorAll('button').forEach(b=>b.disabled=false);toast(err.message,true)}};
 box.addEventListener('keydown',e=>{if(e.key==='Escape'){e.preventDefault();box.remove()}});
 box.onclick=e=>{const b=e.target.closest('[data-rp],[data-rp-act]');if(!b)return;
  if(b.dataset.rpAct==='cancel'){box.remove();return}if(b.dataset.rpAct==='stop'){set(null,'none');return}
  if(b.dataset.rp==='custom'){repeatCustom(box,rule=>set(rule));return}set(repeatOptions(base)[+b.dataset.rp][0])}}
async function repeatSkip(id,b){if(b)b.disabled=true;b?.closest('details')?.removeAttribute('open');b?.closest('.repeat-picker')?.remove();
 try{const got=await repeatPost('card_repeat_skip',{suggestion_id:id});toast(got.next?t('Skipped. The next one comes {}.',localeDate(rpDate(got.next),DL,{weekday:'short',day:'numeric',month:'short'})):t('Skipped.'));await refresh()}
 catch(err){errCaught(err);if(b)b.disabled=false;toast(err.message,true)}}
document.addEventListener('click',e=>{const b=e.target.closest('[data-repeat]');if(b){e.preventDefault();repeatPick(b.dataset.repeat,b);return}
 const k=e.target.closest('[data-repeat-skip]');if(k){e.preventDefault();repeatSkip(k.dataset.repeatSkip,k)}});
// The to-do's chat: "repeat this every first Monday", "make it repeat monthly", "stop repeating" set it at once
const REPEAT_SAID=/^\s*(?:please\s+)?(?:(?:make|let|have)\s+(?:this|it)\s+)?(?:repeat|recur)(?:s|ing)?\b|^\s*(?:please\s+)?(?:stop|don'?t|do not)\s+(?:repeat|recurr?)/i;
async function repeatFromChat(s,text){if(!REPEAT_SAID.test(text)||closed(s))return false;
 try{const got=await repeatPost('card_repeat',{suggestion_id:s.id,words:text});toast(got.repeats?repeatText(got.repeats.rule,got.repeats.anchor)+'.':t('Stopped repeating.'));await refresh();return true}
 catch(err){errCaught(err);toast(err.message,true);return 'kept'}}
// "Make this a recurring to-do?": asked once, above the list, for what a learned note or a rhythm in done to-dos shows
const repeatOfferLine=()=>{const o=state.recurring_offer;if(!o||chatOpen())return '';
 return html`<div class="repeat-offer" role="group" aria-label="${t('Make this a recurring to-do?')}"><p><span><b>${t('Make this a recurring to-do?')}</b> <span translate="no">${o.title}</span> · ${repeatText(o.rule,o.anchor)}</span></p><div class="actions"><button type="button" data-rp-offer="yes">${t('Make it recurring')}</button><button type="button" class="quiet" data-rp-offer="no">${t('No thanks')}</button></div></div>`};
document.addEventListener('click',async e=>{const b=e.target.closest('[data-rp-offer]');const o=state.recurring_offer;if(!b||!o)return;e.preventDefault();b.disabled=true;
 try{const got=await repeatPost('recurring_offer',{key:o.key,choice:b.dataset.rpOffer,scope:scopeFilter==='work'||scopeFilter==='personal'?scopeFilter:null});state.recurring_offer=null;
  if(got.made){toast(repeatText(o.rule,o.anchor)+'.');await refresh()}else render()}
 catch(err){errCaught(err);b.disabled=false;toast(err.message,true)}});
// "Turn on Newsletter cleanup?" (routine_offers.py): once, in the same place, when a lot of newsletters came in this week
// (or a lot of mail went to spam by hand) and that template is off. Its count, what the template does, Turn it on or No
// thanks. Only one offer at a time: a recurring one goes first.
const RT_OFFER={newsletters:['Turn on Newsletter cleanup?',['{} newsletter this week.','{} newsletters this week.']],
 spam:['Turn on Spam cleanup?',['{} mail moved to spam by hand this week.','{} mails moved to spam by hand this week.']]};
const routineOfferLine=()=>{const o=state.routine_offer,w=o&&RT_OFFER[o.key];if(!w||state.recurring_offer||chatOpen())return '';
 return html`<div class="repeat-offer routine-offer" role="group" aria-label="${t(w[0])}"><p><span><b>${t(w[0])}</b> ${t(w[1],o.n)} <span class="muted">${o.what}</span></span></p><div class="actions"><button type="button" data-ro-offer="yes">${t('Turn it on')}</button><button type="button" class="quiet" data-ro-offer="no">${t('No thanks')}</button></div></div>`};
document.addEventListener('click',async e=>{const b=e.target.closest('[data-ro-offer]');const o=state.routine_offer;if(!b||!o)return;e.preventDefault();b.disabled=true;
 try{const got=await repeatPost('routine_offer',{key:o.key,choice:b.dataset.roOffer});state.routine_offer=null;
  if(got.added){toast(t('Routine added'));if(typeof routinesAt!=='undefined')routinesAt=0}render()}
 catch(err){errCaught(err);b.disabled=false;toast(err.message,true)}});
