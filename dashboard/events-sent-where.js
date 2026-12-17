// A lazy part (dashboard_parts.LAZY 'sentwhere'), loaded once something was sent from here.
// A to-do's step is sent or done: the toast that says where the to-do went (sentWhere, todos-list.js)
/* todo-sent-words:start */
const todoSent=(place,sent=true,day='')=>place==='done'?t(sent?'Sent. Moved to Done.':'Finished. Moved to Done.'):
 place==='later'&&day?t('Sent. Moved to Later until {}.',day):place==='waiting'?t('Sent. Moved to Waiting on others.'):
 sent?t(place==='checking'?'Sent. Checking if this is done…':place==='pending'?'Sent. Kept open.':'Sent.'):'';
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
 toastOpen(s==='open'?t('Sent. Kept open. {}',r.todo_reason||t('The reply didn’t finish the to-do.')):todoSent(s),r.todo_id);
 if(r.todo_id)refresh()}
// A sent reply's copy can land behind the live cursor, or replace an event already in view.
function replyCopy(box,p,r){const id=r.message?.event_id;
 if(!id||box.echoes?.get(id)===r.message)return false;
 if(p.copy&&p.copy!==id){(box.replaced||=new Set()).add(p.copy);box.echoes?.delete(p.copy)}
 (box.echoes||=new Map()).set(p.copy=id,r.message);return true
}
