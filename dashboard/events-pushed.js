// A lazy part (dashboard_parts.LAZY 'pushed'): on a phone each window that shows one thing (a message, an event, a
// to-do's result, a skill, the live browser, a digest) and the reply window over its conversation is a screen pushed
// over the list as a phone's own apps have it: in from the right, back out to the right, a back arrow at the top left
// beside the title in place of × (events-pushed.css), its name Back. The phone's Back and the browser's close it as
// they close any window (shell-back.js); the list under it keeps its place, and what's typed in a reply stays
// (todos-kept.js). once: the reply window, pushed only while it's a reply (replyBox in events-reply-box.js). A window
// that draws its title row again (a digest) gets the name again on its new ×. Its look (events-pushed.css): the whole
// screen, in from the right and back out, a back arrow left of the title in place of ×, nothing at the bottom only to
// close it.
// A tap anywhere on a reply window's head (a button by its role, replyHead), its empty space too, as in WhatsApp:
// Conversation info (events-reply-info.js). Back, ⋮ and Send keep their own.
for(const k of['click','keydown'])$('#send-dialog').addEventListener(k,e=>{if(e.target.closest('.snooze-heading')?.querySelector('#send-title>[role=button]')&&!e.target.closest('a,button')&&(k<'d'||/^( |Enter)$/.test(e.key))){e.preventDefault();convInfo(sendDraft)}});
// A window slides out as it was read: what tidies up on its close event (the thread, the box, the title) waits until it's
// off the screen, or until the next press or the window opens again (shell-back.js showModal). The history part has had
// the event by then.
document.addEventListener('close',e=>{const d=e.target,a=e.isTrusted&&!d.open&&d.matches('.push-screen')&&d.getAnimations().find(a=>a.transitionProperty==='translate');if(!a)return;
 e.stopImmediatePropagation();const end=d.slid=()=>{if(d.slid===end){d.slid=null;d.dispatchEvent(new Event('close'))}};addEventListener('pointerdown',end,{once:true,capture:true});a.finished.then(end,end)},true);
const PHONE=matchMedia('(max-width:560px)');
function pushed(d,once){
 if(!d.classList.contains('push-screen')){const b=()=>d.querySelector('.snooze-heading>button:last-child')||{},
   label=()=>{const x=b();x.was??=x.ariaLabel;x.ariaLabel=PHONE.matches?t('Back'):x.was},m=new MutationObserver(label);
  d.classList.add('push-screen');label();m.observe(d,{childList:true});PHONE.addEventListener('change',label);
  d.unpush=()=>{d.classList.remove('push-screen');m.disconnect();PHONE.removeEventListener('change',label);const x=b();x.ariaLabel=x.was;d.unpush=null}}
 if(once)d.addEventListener('close',()=>d.open||d.unpush?.(),{once:true})}
for(const id of ['email-dialog','cal-view','result-dialog','skill-look','peek-dialog','skill-update'])pushed($('#'+id));
