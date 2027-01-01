// The Repeat box (LAZY 'repeatpick', loaded on the first tap of a repeat chip, Repeat… or Skip this one, and with New
// to-do, whose Repeats has the same rhythms and Custom…).
// Repeat… in a to-do's … menu, or a tap on its repeat chip: a small box in the to-do, like its project's picker. While it
// repeats, Skip this one and Stop repeating are in the box too.
function repeatPick(id,anchor){const s=(state.suggestions||[]).find(x=>x.id===id);if(!s||closed(s))return;document.querySelector('.repeat-picker')?.remove();
 const r=s.repeats,base=r?.due||s.due||localDay(new Date());
 const box=document.createElement('div');box.className='project-picker repeat-picker';box.setAttribute('role','dialog');box.setAttribute('aria-label',t('Repeat'));
 setHTML(box,html`<p class="rp-head">${REPEAT_ICON}<span>${r?repeatText(r.rule,r.anchor):t('Repeat this to-do')}</span></p>${rpListHTML(base,r?.rule)}<div class="actions">${r?html`<button type="button" class="ghost" data-repeat-skip="${s.id}">${t('Skip this one')}</button><button type="button" class="ghost" data-rp-act="stop">${t('Stop repeating')}</button>`:''}<button type="button" class="quiet" data-rp-act="cancel">${t('Cancel')}</button></div>`);
 anchor.closest('details.more-actions,details.chat-menu')?.removeAttribute('open');(anchor.closest('.card')||anchor.closest('.chat-main')||document.body).appendChild(box);box.querySelector('button[aria-pressed="true"],button')?.focus();
 const set=async(repeat,anchor)=>{box.querySelectorAll('button').forEach(b=>b.disabled=true);
  try{const got=await repeatPost('card_repeat',{suggestion_id:id,repeat,...(anchor?{anchor}:{})});const x=(state.suggestions||[]).find(y=>y.id===id);if(x)x.repeats=got.repeats||undefined;box.remove();
   toast(got.repeats?repeatText(got.repeats.rule,got.repeats.anchor)+'.':t('Stopped repeating.'));if(typeof render==='function')render();refresh()}
  catch(err){errCaught(err);box.querySelectorAll('button').forEach(b=>b.disabled=false);toast(err.message,true)}};
 box.addEventListener('keydown',e=>{if(e.key==='Escape'){e.preventDefault();box.remove()}});
 box.onclick=e=>{const b=e.target.closest('[data-rp],[data-rp-act]');if(!b)return;
  if(b.dataset.rpAct==='cancel'){box.remove();return}if(b.dataset.rpAct==='stop'){set('none');return}
  if(b.dataset.rp==='custom'){repeatCustom(box,set,base);return}set(repeatOptions(base)[+b.dataset.rp][0])}}
async function repeatSkip(id,b){if(b)b.disabled=true;b?.closest('details')?.removeAttribute('open');b?.closest('.repeat-picker')?.remove();
 try{const got=await repeatPost('card_repeat_skip',{suggestion_id:id});toast(got.next?t('Skipped. The next one comes {}.',localeDate(rpDate(got.next),DL,{weekday:'short',day:'numeric',month:'short'})):t('Skipped.'));await refresh()}
 catch(err){errCaught(err);if(b)b.disabled=false;toast(err.message,true)}}
// Which weekday of its month a day is: 1 to 4, or -1 for a fifth one (always the last)
const rpNth=d=>d.getDate()>28?-1:Math.floor((d.getDate()-1)/7)+1;
// The choices, from the date the to-do is for (its due date, else today): the weekday, day and date come from it
function repeatOptions(base){const d=rpDate(base),wd=rpWeekday(d),nth=rpNth(d);
 return [[{unit:'day',n:1},t('Daily')],[{unit:'weekday',n:1},t('Weekdays')],[{unit:'week',n:1},t('Weekly on {}',wd)],
  [{unit:'month',n:1},t('Monthly on day {}',d.getDate())],[{unit:'month',n:1,nth},rpNthLine('Monthly',nth,d)],[{unit:'year',n:1},t('Yearly on {}',rpMonthDay(d))]]}
const rpSame=(a,b)=>!!a&&!!b&&a.unit===b.unit&&(a.n||1)===(b.n||1)&&(a.nth??null)===(b.nth??null)&&(a.workday??null)===(b.workday??null)&&(a.day??null)===(b.day??null);
// Custom…: a rhythm in words ("every 2 weeks", "every last Friday"), read by the Machine from the to-do's date (from); Enter or
// the line sets it: its rule, and a date on the day when the words named one
function repeatCustom(box,set,from){const wrap=box.querySelector('.rp-custom'),input=wrap.querySelector('input'),read=wrap.querySelector('.nc-read');let timer,got=null;
 wrap.hidden=false;input.focus();
 const look=async()=>{const q=input.value.trim();got=null;if(q.length<3){read.textContent='';return}
  try{const r=await repeatPost('repeat_read',{text:q,from});if(input.value.trim()!==q)return;
   if(r.rule){got=r;const b=document.createElement('button'),k=document.createElement('small');b.type='button';b.className='link';b.dataset.rpSet='';b.textContent=repeatText(r.rule,r.anchor);k.textContent=t('Enter sets it');read.replaceChildren(b,' ',k)}
   else read.textContent=t('I can’t read that yet. Try every 2 weeks or every last Friday.')}catch(e){errCaught(e)}};
 input.addEventListener('input',()=>{clearTimeout(timer);timer=setTimeout(look,250)});
 input.addEventListener('keydown',async e=>{if(e.key!=='Enter'||e.isComposing)return;e.preventDefault();clearTimeout(timer);if(!got)await look();if(got)set(got.rule,got.day&&got.anchor)});
 read.addEventListener('click',e=>{if(e.target.closest('[data-rp-set]')&&got)set(got.rule,got.day&&got.anchor)})}
const rpListHTML=(base,cur)=>html`<div class="rp-list" role="group" aria-label="${t('How often')}">${repeatOptions(base).map(([r,label],i)=>html`<button type="button" data-rp="${i}" aria-pressed="${rpSame(r,cur)}">${label}</button>`)}<button type="button" data-rp="custom">${t('Custom…')}</button></div><div class="rp-custom" hidden><input type="text" autocomplete="off" aria-label="${t('How often?')}" placeholder="${t('Every 2 weeks, every last Friday')}"><p class="nc-read" aria-live="polite"></p></div>`;
