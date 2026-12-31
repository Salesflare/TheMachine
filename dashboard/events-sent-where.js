// A lazy part (dashboard_parts.LAZY 'sentwhere'), loaded once something was sent from here.
// A to-do's step is sent or done: the toast that says where the to-do went (sentWhere, todos-list.js)
/* todo-sent-words:start */
const todoSent=(place,sent=true,day='')=>place==='done'?t(sent?'Sent. Moved to Done.':'Finished. Moved to Done.'):
 place==='later'&&day?t('Sent. Moved to Later until {}.',day):place==='waiting'?t('Sent. Moved to Waiting on others.'):
 sent?t(place==='pending'?'Sent. Kept open.':'Sent.'):'';
/* todo-sent-words:end */
const sentDay=v=>{const d=new Date(v),days=(d-Date.now())/864e5;return days<6?localeDate(d,DL,{weekday:'short'}):localeDate(d,DL,{weekday:'short',day:'numeric',month:'short'})};
function sentToast(s,sent){
 const text=todoSent(closed(s)||looksDone(s)?'done':s.status==='snoozed'?'later':waitsOnOthers(s)?'waiting':s.status,sent,s.snoozed_until&&sentDay(s.snoozed_until));
 if(text){toastOpen(text,s.status==='prepared'&&!waitsOnOthers(s)?'':s.id);$('#toast').dataset.about=s.id}}
// A reply sent from a to-do's draft: where its to-do went, one question at a time (sentWhere, todos-list.js)
function replyPoll(id,w){if(w.poll)return;w.poll=true;
 sharePost('message_reply_status',{suggestion_id:id}).then(r=>replyNotice(id,r)).catch(errCaught).finally(()=>w.poll=false)}
function replyNotice(id,r){
 if(r.state==='not_sent'||r.state==='cancelled')return sentWatch.delete(id);
 const s=r.todo_state,w=sentWatch.get(id);if(r.state!=='sent'||!w||(s||'sent')===w.place)return;
 w.place=s||'sent';if(s!=='checking')sentWatch.delete(id);
 toastOpen(s==='checking'?t('Sent. Checking if this is done…'):s==='open'?t('Sent. Kept open. {}',r.todo_reason||t('The reply didn’t finish the to-do.')):todoSent(s),r.todo_id);
 if(r.todo_id)refresh()}
// A sent reply's copy can land behind the live cursor, or replace an event already in view.
function replyCopy(box,p,r){const id=r.message?.event_id;
 if(!id||box.echoes?.get(id)===r.message)return false;
 if(p.copy&&p.copy!==id){(box.replaced||=new Set()).add(p.copy);box.echoes?.delete(p.copy)}
 (box.echoes||=new Map()).set(p.copy=id,r.message);return true
}
// A calendar, Linear or Drive step approved from the list (sendConfirmed, todos-list.js): once it went through, its to-do stays
// where it stood for WENT_MS with what happened and a link, then leaves. wentIn gives render the list with that row in it
const WENT_MS=8000,wentOn=new Map();
function wentWatch(id,revision,card){wentOn.set(id,{revision,card,at:Date.now()});render()}
function wentIn(list){for(const[id,w]of wentOn){if(w.text)continue;
  const s=list.find(x=>x.id===id),a=s&&taskActions(s).find(x=>x.revision===w.revision),st=a?.state||s?.action_status;
  if(s&&!closed(s)&&Date.now()-w.at<6e5&&!['failed','blocked','uncertain'].includes(st?.status)){w.card=s;continue}
  // closed another way, or the list isn't in view: nothing to say here
  if(!a||!closed(s)||st?.status!=='sent'||chatOpen()||!$('#suggestions').getClientRects().length){wentOn.delete(id);continue}
  const cal=a.kind==='calendar',one=cal&&!calMany(s);
  w.text=one&&a.op==='create'?t('Added to your calendar, {}',a.when):one?t(CAL_DID_DOT[a.op],a.calendar_name):cal?t(['Made {} calendar change.','Made {} calendar changes.'],calSteps(s).length):actionNote(st,a.kind,a);
  w.href=cal&&a.op!=='delete'&&a.start?'#calendar?view=week&date='+a.start.slice(0,10)+'&at='+encodeURIComponent(a.start):'#card='+id;
  setTimeout(()=>{wentOn.delete(id);leaveFlip(()=>focusKept(render),true,['task-'+id])},WENT_MS)}
 return wentOn.size?list.map(s=>{const w=wentOn.get(s.id);return w?.text?{...w.card,went:w}:s}):list}
function wentHas(id){return !!wentOn.get(id)?.text}  // not in Done yet as well (doneRows)
const wentRow=s=>html`<article id="task-${s.id}" class="card todo t-mint"><h3><a class="title-link" href="#chat=${s.id}"><span translate="no">${codeText(s.title)}</span></a></h3><p class="note sent-ok" role="status">${s.went.text} <a class="link" href="${s.went.href}">${t('Open')}</a></p></article>`;
