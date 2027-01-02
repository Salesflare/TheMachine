// Recurring to-dos (machine/todos/recurring.py, docs/help/recurring.md): a to-do that comes back on a rhythm. One short line on the
// to-do ("Repeats monthly on the first Monday", and "missed 1" when dates passed while it stayed open), a tap on it to
// change, skip or stop; Repeat… in its … menu; Repeats in New to-do; "repeat every month" or "stop repeating" in the chat of one that repeats; and the
// one-time "Make this a recurring to-do?" above the list. Nothing is made or sent without the owner's tap.
const REPEAT_ICON=html`<svg class="ci" viewBox="0 0 24 24" aria-hidden="true"><path d="M17 3.5l3 3-3 3M20 6.5H8.5A4.5 4.5 0 0 0 4 11v.5M7 20.5l-3-3 3-3M4 17.5h11.5A4.5 4.5 0 0 0 20 13v-.5"/></svg>`;
// Whole lines, built here: "Monthly on the first Monday" .. "Repeats monthly on the last Sunday" (gender, case)
const RP_NTH={1:'first',2:'second',3:'third',4:'fourth','-1':'last'},RP_DAY=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
const rpNthLine=(p,nth,d)=>t(`${p} on the ${RP_NTH[nth]} ${RP_DAY[d.getDay()]}`);
// The Nth or last workday of the month (Monday to Friday, without the owner's public holidays; machine/todos/recurring.py)
const REPEAT_WORKDAY={1:'Repeats on the 1st workday of the month',2:'Repeats on the 2nd workday of the month',3:'Repeats on the 3rd workday of the month',4:'Repeats on the 4th workday of the month',5:'Repeats on the 5th workday of the month','-1':'Repeats on the last workday of the month'};
const rpDate=iso=>new Date(String(iso).slice(0,10)+'T12:00');
const rpWeekday=d=>localeDate(d,DL,{weekday:'long'});
const rpMonthDay=d=>localeDate(d,DL,{day:'numeric',month:'long'});
function repeatText(rule,anchor){if(!rule)return '';const d=rpDate(anchor),n=rule.n||1,wd=rpWeekday(d);
 if(rule.unit==='weekday')return t('Repeats on weekdays');
 if(rule.unit==='day')return n===1?t('Repeats daily'):t('Repeats every {} days',n);
 if(rule.unit==='week')return n===1?t('Repeats weekly on {}',wd):t('Repeats every {} weeks on {}',n,wd);
 if(rule.unit==='year')return t('Repeats yearly on {}',rpMonthDay(d));
 if(n>1)return t('Repeats every {} months',n);
 if(rule.workday!=null)return REPEAT_WORKDAY[rule.workday]?t(REPEAT_WORKDAY[rule.workday]):t('Repeats on workday {} of the month',rule.workday);
 return rule.nth!=null?rpNthLine('Repeats monthly',rule.nth,d):t('Repeats monthly on day {}',rule.day||d.getDate())}
// The rhythm alone ("Weekly"), for the to-do's line when its due chip already says the day
function repeatShort({unit:u,n=1}){return u==='weekday'?t('Weekdays'):n>1&&u!=='year'?t(u==='day'?'Every {} days':u==='week'?'Every {} weeks':'Every {} months',n):t(u==='day'?'Daily':u==='week'?'Weekly':u==='year'?'Yearly':'Monthly')}
// The to-do's one line: a quiet chip that opens Repeat. Beside a due chip only the rhythm ("Due Monday · ↻ Weekly"); the
// whole rule is under Details (cardFields).
const repeatChip=s=>{const r=s.repeats;if(!r||closed(s))return '';const text=(dueChip(s)?repeatShort:repeatText)(r.rule,r.anchor)+(r.missed?' · '+t('missed {}',r.missed):'');
 return html`<button type="button" class="chip scope repeat${r.missed?html` missed`:''}" data-repeat="${s.id}" title="${t('Change how it repeats')}">${raw(REPEAT_ICON)}<span>${text}</span></button>`};
async function repeatPost(action,args){return sharePost(action,args)}
document.addEventListener('click',e=>{const b=e.target.closest('[data-repeat]');if(b){e.preventDefault();lazyOpen('repeatpick',()=>repeatPick(b.dataset.repeat,b));return}
 const k=e.target.closest('[data-repeat-skip]');if(k){e.preventDefault();lazyRun('repeatpick',()=>repeatSkip(k.dataset.repeatSkip,k))}});  // todos-repeat-pick.js
// The chat of a to-do that repeats: "make it repeat monthly", "stop repeating" change it at once. On any other to-do the chat
// decides what repeating means: The Machine's work is a routine, the owner's own a repeating to-do (machine/app/routine_chat.py)
const REPEAT_SAID=/^\s*(?:please\s+)?(?:(?:make|let|have)\s+(?:this|it)\s+)?(?:repeat|recur)(?:s|ing)?\b|^\s*(?:please\s+)?(?:stop|don'?t|do not)\s+(?:repeat|recurr?)/i;
async function repeatFromChat(s,text){if(!REPEAT_SAID.test(text)||closed(s)||!s.repeats)return false;
 try{const got=await repeatPost('card_repeat',{suggestion_id:s.id,words:text});toast(got.repeats?repeatText(got.repeats.rule,got.repeats.anchor)+'.':t('Stopped repeating.'));await refresh();return true}
 catch(err){errCaught(err);toast(err.message,true);return 'kept'}}
// "Make this a recurring to-do?": asked once, above the list, for what a learned note or a rhythm in done to-dos shows
const repeatOfferLine=()=>{const o=state.recurring_offer;if(!o||chatOpen())return '';
 return html`<div class="repeat-offer" role="group" aria-label="${t('Make this a recurring to-do?')}"><p><span><b>${t('Make this a recurring to-do?')}</b> <span translate="no">${o.title}</span> · ${repeatText(o.rule,o.anchor)}</span></p><div class="actions"><button type="button" data-rp-offer="yes">${t('Make it recurring')}</button><button type="button" class="quiet" data-rp-offer="no">${t('No thanks')}</button></div></div>`};
document.addEventListener('click',async e=>{const b=e.target.closest('[data-rp-offer]');const o=state.recurring_offer;if(!b||!o)return;e.preventDefault();b.disabled=true;
 try{const got=await repeatPost('recurring_offer',{key:o.key,choice:b.dataset.rpOffer,scope:scopeFilter==='work'||scopeFilter==='personal'?scopeFilter:null});state.recurring_offer=null;
  if(got.made){toast(repeatText(o.rule,o.anchor)+'.');await refresh()}else render()}
 catch(err){errCaught(err);b.disabled=false;toast(err.message,true)}});
// "Turn on Newsletter cleanup?" (machine/routines/offers.py): once, in the same place, when a lot of newsletters came in this week
// (or a lot of mail went to spam by hand, or older mail finished coming in for What changed?) and that template is off. One with `ask`: a search that came back (machine/routines/lookups_again.py), its words made by the server. Its count, what the template does, Turn it on or No
// thanks. Only one offer at a time: a recurring one goes first.
const RT_OFFER={newsletters:['Turn on Newsletter cleanup?',['{} newsletter this week.','{} newsletters this week.']],
 spam:['Turn on Spam cleanup?',['{} mail moved to spam by hand this week.','{} mails moved to spam by hand this week.']],
 revisit:['Turn on What changed?',['{} older message is in.','{} older messages are in.']]};
const routineOfferLine=()=>{const o=state.routine_offer,w=o&&(o.ask?[]:RT_OFFER[o.key]);if(!w||state.recurring_offer||chatOpen())return '';
 return html`<div class="repeat-offer routine-offer" role="group" aria-label="${o.name}"><p><span>${o.ask?html`<b>${o.ask}</b> ${o.seen}`:html`<b>${t(o.inbox?'Turn on Inbox Cleanup?':w[0])}</b> ${t(w[1],(+o.n).toLocaleString(DL))} <span class="muted">${o.what}</span>`}</span></p><div class="actions"><button type="button" data-ro-offer="yes">${t('Turn it on')}</button><button type="button" class="quiet" data-ro-offer="no">${t('No thanks')}</button></div></div>`};
document.addEventListener('click',async e=>{const b=e.target.closest('[data-ro-offer]');const o=state.routine_offer;if(!b||!o)return;e.preventDefault();b.disabled=true;
 try{const got=await repeatPost('routine_offer',{key:o.key,id:o.id,choice:b.dataset.roOffer});state.routine_offer=null;
  if(got.added){toast(t('Routine added'));if(typeof routinesAt!=='undefined')routinesAt=0}render()}
 catch(err){errCaught(err);b.disabled=false;toast(err.message,true)}});
