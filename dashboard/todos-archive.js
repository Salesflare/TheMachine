// A lazy part (dashboard_parts.LAZY 'archive'): archive the email conversation when its last to-do is marked done
// (machine/store/archive_on_done.py). The Machine decides whether it may go and says so with the saved choice: `archive`
// has ask (the decision it asks about) or always. Here is only the question, in the message Mark done shows, and the
// row in Settings, General.
//
// Swiped away is a no. One whose time ran out on screen was ignored, which only counts toward asking less. One that
// another message, another to-do or Undo took off the screen says nothing. A conversation that stayed in the inbox after
// Done and archived is said once (arStays, state.archive_stays).
function arAsk(id,a){const shown=toastEl.querySelector('[data-undo]');if(!toastEl.classList.contains('show')||shown?.dataset.undo!==id)return;
 if(a.always){arDone(id);return}
 arToast(t('Done. Archive the email too?'),[[t('Archive'),()=>arYes(id,a.ask)]],id);arUnanswered(said=>sharePost('archive_answer',{decision_id:a.ask,said}).catch(errCaught))}
const arStayed=id=>toast(t('It stays in your inbox: something in it is still open.'),false,id);
async function arStays(s){if(s&&!document.hidden&&!(toastEl.classList.contains('show')&&toastEl.querySelector('[data-archive]'))&&(state.archive_stays=null,await sharePost('archive_told',{id:s.id}).catch(errCaught))?.say)arStayed(s.suggestion_id)}
const arDone=id=>toast(t('Done and archived.'),false,id);
function arToast(text,buttons,undoId=null){toast(text,false,undoId);const undo=toastEl.querySelector('[data-undo]'),row=make('span');
 row.style.display='inline-flex';row.style.flexWrap='wrap';toastEl.append(' ',row);if(undo)row.append(undo);
 for(const[label,run]of buttons){const b=make('button',{type:'button','data-archive':''},label);b.onclick=e=>{e.stopPropagation();for(const x of toastEl.querySelectorAll('button'))x.disabled=true;clearTimeout(toastTimer);run()};
  if(undo)undo.before(b,' ');else row.append(b,' ')}
 toastFor(todoUndoMs);toastLift(toastEl)}
function arUnanswered(told){const mark=toastEl.firstChild,at=Date.now(),o=new MutationObserver(all=>{if(mark.parentNode!==toastEl){o.disconnect();return}
  if(toastEl.classList.contains('show'))return;o.disconnect();
  if(all.some(m=>/\bleaving\b/.test(m.oldValue||'')))told('no');else if(!document.hidden&&Date.now()-at>todoUndoMs-500)told('ignored')});
 o.observe(toastEl,{childList:true,attributes:true,attributeFilter:['class'],attributeOldValue:true})}
async function arYes(id,decision_id){try{const r=await sharePost('archive_answer',{decision_id,said:'yes'});
  if(!r.archived)arStayed(id);
  else if(r.offer)arToast(t('Archive the email every time?'),[[t('Yes, always'),()=>arAlways(id)],[t('Keep asking'),()=>arDone(id)]]);
  else arDone(id)}
 catch(e){errCaught(e);toast(e.message,true)}}
async function arAlways(id){try{const r=await sharePost('archive_setting',{when:'always'});state.archive_on_done=r.archive_on_done;arDone(id);arSettings()}catch(e){errCaught(e);toast(e.message,true)}}
function arSettings(){const at=$('#settings-browser');let sec=$('#settings-archive');if(!at)return;if(!state.archive_on_done){if(sec)sec.hidden=true;return}
 if(!sec){sec=make('div',{id:'settings-archive'});
  setHTML(sec,html`<div class="section-head"><h2>Email</h2></div><div class="list settings-list locale-list"><div><span class="grow"><strong>Archive email when I mark it done</strong><small>In Gmail and Outlook, once nothing in the conversation is open.</small></span><select id="archive-when" aria-label="Archive email when I mark it done"><option value="ask">Ask</option><option value="always">Always</option><option value="never">Never</option></select></div></div>`);
  at.before(sec);
  sec.querySelector('select').onchange=async e=>{const s=e.target;s.disabled=true;try{state.archive_on_done=(await sharePost('archive_setting',{when:s.value})).archive_on_done;notice(t('Saved.'))}
   catch(err){errCaught(err);notice(err.message,true)}finally{s.disabled=false;arSettings()}}}
 sec.hidden=false;sec.querySelector('select').value=state.archive_on_done}
