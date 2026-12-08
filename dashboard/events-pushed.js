// A lazy part (dashboard_parts.LAZY 'pushed'): on a phone a message opened, and the reply window over its conversation,
// is a screen pushed over the list as a phone's own apps have it: in from the right, back out to the right, a back arrow
// at the top left beside the title in place of × (events-pushed.css). The phone's Back and the browser's close it as
// they close any window (shell-back.js); the list under it keeps its place, and what's typed in a reply stays
// (todos-kept.js). once: the reply window, pushed only while it's a reply (replyBox in events-reply-box.js).
const PHONE=matchMedia('(max-width:560px)');
function pushed(d,once){
 if(!d.classList.contains('push-screen')){const b=d.querySelector('.snooze-heading>button:last-child'),was=b.ariaLabel,
   arrow=make('span',{class:'pushed-back','aria-hidden':'true'}),
   label=()=>{b.ariaLabel=PHONE.matches?t('Back'):was};
  setHTML(arrow,html`<svg viewBox="0 0 16 16"><path d="M10 3 5 8l5 5"/></svg>`);d.classList.add('push-screen');b.prepend(arrow);label();PHONE.addEventListener('change',label);
  d.unpush=()=>{d.classList.remove('push-screen');arrow.remove();PHONE.removeEventListener('change',label);b.ariaLabel=was;d.unpush=null}}
 if(once)d.addEventListener('close',()=>setTimeout(()=>d.open||d.unpush?.(),300),{once:true})}  // after it slid out
pushed($('#email-dialog'));
// A chat opens on its newest message, as a chat app does: the end of its conversation at the bottom, just above Reply, also
// an Intercom conversation, opened as a whole with no one message marked. One opened from a timeline that's further
// up stays in the middle, as emailOpen puts it (events-email-frame.js).
// Scrolled up to the top, it loads the older messages, as Show earlier does (showEarlier keeps what was in view).
{const d=$('#email-dialog'),c=$('#email-content'),top=()=>d.querySelector('.snooze-heading').getBoundingClientRect().bottom;
 new MutationObserver(()=>{const main=[...c.querySelectorAll('.convo-main,.convo-from')].at(-1),thread=main?.closest('.convo')||c.querySelector('.convo');if(!thread)return;
  const bar=c.querySelector('.ed-actions');d.scrollTop+=thread.getBoundingClientRect().bottom-(bar||d).getBoundingClientRect()[bar?'top':'bottom'];
  if(main?.getBoundingClientRect().bottom<top()+40)main.scrollIntoView({block:'center'})}).observe(c,{childList:true});
 let was=0;d.addEventListener('scroll',()=>{const up=d.scrollTop<was;was=d.scrollTop;if(up&&was<60)c.querySelector('.convo [data-convo-earlier]:not(:disabled)')?.click()},{passive:true})}
