// A lazy part (dashboard_parts.LAZY 'pushed'): on a phone each window that shows one thing (a message, an event, a
// to-do's result, a skill, the live browser, a digest) and the reply window over its conversation is a screen pushed
// over the list as a phone's own apps have it: in from the right, back out to the right, a back arrow at the top left
// beside the title in place of × (events-pushed.css), its name Back. The phone's Back and the browser's close it as
// they close any window (shell-back.js); the list under it keeps its place, and what's typed in a reply stays
// (todos-kept.js). once: the reply window, pushed only while it's a reply (replyBox in events-reply-box.js). A window
// that draws its title row again (a digest) gets the name again on its new ×.
const PHONE=matchMedia('(max-width:560px)');
function pushed(d,once){
 if(!d.classList.contains('push-screen')){const b=()=>d.querySelector('.snooze-heading>button:last-child')||{},
   label=()=>{const x=b();x.was??=x.ariaLabel;x.ariaLabel=PHONE.matches?t('Back'):x.was},m=new MutationObserver(label);
  d.classList.add('push-screen');label();m.observe(d,{childList:true});PHONE.addEventListener('change',label);
  d.unpush=()=>{d.classList.remove('push-screen');m.disconnect();PHONE.removeEventListener('change',label);const x=b();x.ariaLabel=x.was;d.unpush=null}}
 if(once)d.addEventListener('close',()=>setTimeout(()=>d.open||d.unpush?.(),300),{once:true})}  // after it slid out
for(const id of ['email-dialog','cal-view','result-dialog','skill-look','skill-read','peek-dialog'])pushed($('#'+id));
