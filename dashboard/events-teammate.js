// A lazy part (dashboard_parts.LAZY 'teamline'): one quiet line over the box when a teammate was just in touch with who
// this goes to ("Ada emailed them yesterday"), in the Inbox's reply, a to-do's draft and a new email (editSend runs it).
// Which contact, and when there is none, is the Machine's to say (machine/app/teammate_line.py). It never holds anything
// up: the box is there first, the line joins it when the answer comes, and an answer that fails shows nothing. Asked again
// when who it goes to or the From changes, and when a refresh brings a change in the Fleet (mateCheck, run by refresh():
// sharing off, someone left). A press opens what the teammate shared, over the draft.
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
function teamLine(s){const d=$('#send-dialog'),head=$('#send-head'),mail=s.kind==='email',gone=()=>$('#send-mate')?.remove();gone();if(!d.open||sendDraft!==s||!mail&&(s.group||s.slack))return;let asked,seen=state.fleet?.stamp;
 const ask=async again=>{if(sendDraft!==s)return;
  const to=!mail?null:s.toNow?.()||(s.people?.to)||((s.to_options||[]).length?sendRecipients():s.to)||[],
   args={...(mail?{to}:{}),...(s.event?{event:s.event,...(mail?{account_id:s.account}:{})}:s.compose?{account_id:s.from?.find?.(c=>c.from===sendFrom)?.account_id}:{suggestion_id:sendTask,revision:sendRevision})},key=JSON.stringify(args);
  if(key===asked&&!again)return;if(key!==asked)gone();asked=key;const n=++mateAt;
  let l;if(state.fleet?.on&&(!mail||to.length))try{l=(await sharePost('teammate_line',args)).line}catch(e){errCaught(e)}
  if(n!==mateAt||!d.open||sendDraft!==s)return;
  const says=l&&mateSays(l,to?.length>1);if(says&&$('#send-mate')?.textContent===says){$('#send-mate').onclick=()=>mateOpen(l,says);return}
  gone();if(!l)return;const b=make('button',{type:'button',id:'send-mate',class:'send-mate'},says);b.onclick=()=>mateOpen(l,says);
  if(s.event&&!mail)$('#send-editor').before(b);else d.querySelector('.send-top').append(b)},
  // on the dialog: a reply's From is set by its own listener on the head first
  now=()=>ask(),watch=new MutationObserver(now);watch.observe(head,{childList:true,subtree:true});d.addEventListener('change',now);ask();
 self.mateCheck=()=>{const at=state.fleet?.on?state.fleet.stamp:0;if(at!=null&&at===seen)return;seen=at;ask(1)};
 d.addEventListener('close',()=>{watch.disconnect();d.removeEventListener('change',now);self.mateCheck=null;mateAt++;gone()},{once:true})}
