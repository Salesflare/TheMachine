// A lazy part (dashboard_parts.LAZY 'sentwhere'), loaded once something was sent from here.
// A to-do's step is sent or done: the toast that says where the to-do went (sentWhere, todos-list.js)
const sentDay=v=>{const d=new Date(v),days=(d-Date.now())/864e5;return days<6?localeDate(d,DL,{weekday:'short'}):localeDate(d,DL,{weekday:'short',day:'numeric',month:'short'})};
function sentToast(s,sent){
 const text=closed(s)||looksDone(s)?t(sent?'Sent. Moved to Done.':'Finished. Moved to Done.'):s.status==='snoozed'&&s.snoozed_until?t('Sent. Moved to Later until {}.',sentDay(s.snoozed_until)):waitsOnOthers(s)?t('Sent. Moved to Waiting on others.'):sent&&s.status==='pending'?t('Sent. Kept open.'):sent?t('Sent.'):'';
 if(text){toastOpen(text,s.status==='prepared'&&!waitsOnOthers(s)?'':s.id);$('#toast').dataset.about=s.id}}
// A reply sent from a to-do's draft: where its to-do went, one question at a time (sentWhere, todos-list.js)
function replyPoll(id,w){if(w.poll)return;w.poll=true;
 sharePost('message_reply_status',{suggestion_id:id}).then(r=>replyNotice(id,r)).catch(errCaught).finally(()=>w.poll=false)}
function replyNotice(id,r){
 if(r.state==='not_sent'||r.state==='cancelled')return sentWatch.delete(id);
 const s=r.todo_state;if(r.state!=='sent'||s==='checking'||!sentWatch.delete(id))return;
 toastOpen(t(s==='waiting'?'Sent. Moved to Waiting on others.':s==='done'?'Sent. Moved to Done.':r.todo_id?'Sent. Kept open.':'Sent.'),r.todo_id)}
// A sent reply's copy can land behind the live cursor, or replace an event already in view.
function replyCopy(box,p,r){const id=r.message?.event_id;
 if(!id||!r.synced&&p.copy===id)return false;
 if(p.copy&&p.copy!==id){(box.replaced||=new Set()).add(p.copy);box.echoes.delete(p.copy)}
 (box.echoes||=new Map()).set(p.copy=id,r.message);return true
}
