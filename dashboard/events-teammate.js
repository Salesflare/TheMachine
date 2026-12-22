// A lazy part (dashboard_parts.LAZY 'teamline'): one quiet line over the box when a teammate was just in touch with who
// this goes to ("Ada emailed them yesterday"), in the Inbox's reply, a to-do's draft and a new email (editSend runs it).
// Which contact, and when there is none, is the Machine's to say (machine/app/teammate_line.py). It never holds anything
// up: the box is there first, the line joins it when the answer comes, and an answer that fails shows nothing. Asked again
// when who it goes to or the From changes. A press opens what the teammate shared, over the draft.
let mateAt=0;
// today, yesterday, a day before. p: which of them, with several people in To
const MATE_SAYS={
 email:[(w,d,p)=>p?t('{} emailed {} today',w,p):t('{} emailed them today',w),(w,d,p)=>p?t('{} emailed {} yesterday',w,p):t('{} emailed them yesterday',w),
  (w,d,p)=>p?t('{} emailed {} on {}',w,p,d):t('{} emailed them on {}',w,d)],
 meeting:[(w,d,p)=>p?t('{} met {} today',w,p):t('{} met them today',w),(w,d,p)=>p?t('{} met {} yesterday',w,p):t('{} met them yesterday',w),
  (w,d,p)=>p?t('{} met {} on {}',w,p,d):t('{} met them on {}',w,d)]};
function mateSays(l,many){const at=new Date(l.at),y=new Date();y.setDate(y.getDate()-1);
 const day=[new Date(),y].findIndex(d=>d.toDateString()===at.toDateString());
 return MATE_SAYS[l.how][day<0?2:day](l.who,localeDate(at,DL,{weekday:'short',day:'numeric',month:'short'}),many&&l.to)}
function mateOpen(l,says){if(l.thread)return lazyRun('graph',()=>openTeamThread(l.thread,l.title));
 $('#email-title').textContent=says;setHTML($('#email-content'),html`<p>${l.title}</p>`);if(!$('#email-dialog').open)$('#email-dialog').showModal()}
function teamLine(s){const d=$('#send-dialog'),head=$('#send-head'),mail=s.kind==='email';$('#send-mate')?.remove();if(!d.open||sendDraft!==s||!mail&&(s.group||s.slack))return;let asked;
 const ask=async()=>{if(sendDraft!==s)return;
  const to=!mail?null:s.toNow?.()||(s.people?.to)||((s.to_options||[]).length?sendRecipients():s.to)||[],
   args={...(mail?{to}:{}),...(s.event?{event:s.event}:s.compose?{account_id:s.from?.find?.(c=>c.from===sendFrom)?.account_id}:{suggestion_id:sendTask,revision:sendRevision})},key=JSON.stringify(args);
  if(key===asked)return;asked=key;const n=++mateAt;$('#send-mate')?.remove();if(mail&&!to.length)return;
  let l;try{l=(await sharePost('teammate_line',args)).line}catch(e){errCaught(e);return}
  if(!l||n!==mateAt||!d.open||sendDraft!==s)return;
  const says=mateSays(l,to?.length>1),b=make('button',{type:'button',id:'send-mate',class:'send-mate'},says);b.onclick=()=>mateOpen(l,says);
  if(s.event&&!mail)$('#send-editor').before(b);else d.querySelector('.send-top').append(b)};
 const watch=new MutationObserver(ask);watch.observe(head,{childList:true,subtree:true});ask();
 d.addEventListener('close',()=>{watch.disconnect();mateAt++;$('#send-mate')?.remove()},{once:true})}
