// A lazy part (dashboard_parts.LAZY 'pushed'): on a phone each window that shows one thing (a message, an event, a
// to-do's result, a skill, the live browser, a digest) and the reply window over its conversation is a screen pushed
// over the list as a phone's own apps have it: in from the right, back out to the right, a back arrow at the top left
// beside the title in place of × (events-pushed.css), its name Back. The phone's Back and the browser's close it as
// they close any window (shell-back.js); the list under it keeps its place, and what's typed in a reply stays
// (todos-kept.js). once: the reply window, pushed only while it's a reply (replyBox in events-reply-box.js). A window
// that draws its title row again (a digest) gets the name again on its new ×. Its look (events-pushed.css): the whole
// screen, in from the right and back out, a back arrow left of the title in place of ×, nothing at the bottom only to
// close it.
// - A person, organization, project or to-do linked in the reply window (its head, an email's senders: replyChat,
//   replyMail) or in its Conversation info (events-reply-info.js) opens its page, as the Graph's own links and a
//   to-do's do, a screen of its own, at any width. The windows close; Back opens the reply again over the page it was
//   on (the Inbox side by side, #conversations/<message>, does that itself by its address), and its Conversation info
//   again when the link was there (ci, events-reply-info.js).
// From the message viewer's Conversation info (no reply window open; its body is the part with aria-busy) the page
// opens the same; Back is the page under it.
addEventListener('click',e=>{const a=e.target.closest('[href^="#graph/"],[href^="#card="]'),w=$('#send-dialog').open;if(!a||!a.closest('.ci-body')&&!(w&&a.closest('dialog[open]'))||e.ctrlKey||e.metaKey)return;e.preventDefault();
 w&&!/^#conversations\//.test(location.hash)&&history.replaceState({reopen:sendDraft.event,tab:$('main>section:not([hidden])').id,ci:history.state?.ci},'');
 for(const d of document.querySelectorAll('dialog[open]'))d.close();location.hash=a.hash});
// A tap anywhere on a reply window's head (a button by its role, replyHead), its empty space too, as in WhatsApp:
// Conversation info (events-reply-info.js). Back, ⋮ and Send keep their own.
for(const k of['click','keydown'])$('#send-dialog').addEventListener(k,e=>{if(e.target.closest('.snooze-heading')?.querySelector('#send-title>[role=button]')&&!e.target.closest('a,button')&&(k<'d'||/^( |Enter)$/.test(e.key))){e.preventDefault();convInfo(sendDraft)}});
const PHONE=matchMedia('(max-width:560px)');
function pushed(d,once){
 if(!d.classList.contains('push-screen')){const b=()=>d.querySelector('.snooze-heading>button:last-child')||{},
   label=()=>{const x=b();x.was??=x.ariaLabel;x.ariaLabel=PHONE.matches?t('Back'):x.was},m=new MutationObserver(label);
  d.classList.add('push-screen');label();m.observe(d,{childList:true});PHONE.addEventListener('change',label);
  d.unpush=()=>{d.classList.remove('push-screen');m.disconnect();PHONE.removeEventListener('change',label);const x=b();x.ariaLabel=x.was;d.unpush=null}}
 if(once)d.addEventListener('close',()=>setTimeout(()=>d.open||d.unpush?.(),300),{once:true})}  // after it slid out
for(const id of ['email-dialog','cal-view','result-dialog','skill-look','skill-read','peek-dialog'])pushed($('#'+id));
