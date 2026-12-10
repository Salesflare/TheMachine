// A lazy part (dashboard_parts.LAZY 'replyinfo', loaded with the reply window: replyReady): Conversation info, as a chat
// app's contact info. A tap anywhere on the window's head (replyHead, events-reply-chat.js, a button by its role) opens
// it, and so does Conversation info in its ⋮ (replyMore) and in the message viewer's (viewMore, v: that viewer, over
// which it opens as a window of its own): a pane on the right on a computer, a screen pushed over the window on a
// phone (pushed). Its look: events-reply-info.css.
// - What it shows (who it is with, its buttons, to-dos, media, links and files, people and organizations, as the Graph
//   and the messages have them: message_info, machine/app/message_reply.py) is events-reply-info-view.js, a part
//   of its own (ciview) that loads with the answer.
// - In the Inbox side by side (ci-side) the pane sits beside the conversation, which narrows to make room, as a chat
//   app's contact info: not a modal, so the chat stays usable; Esc or × closes it, and so does the conversation
//   closing. Where list, conversation and pane don't all fit, the pane takes the list's place.
// - Each link opens its page, Back to the conversation (events-pushed.js).
// Back from a page a link in the window opened (events-pushed.js): the window again, over the page it was on
addEventListener('popstate',e=>{const s=e.state;if(s?.reopen){history.replaceState(null,'');showTab(s.tab);lazyRun('replywin',()=>openReply(s.reopen))}});
async function convInfo(s,v){let d=$('#conv-info');
 if(!d){d=make('dialog',{id:'conv-info','aria-label':t('Conversation info')});document.body.append(d);pushed(d);
  // See all and Show done: the rest of their part
  d.addEventListener('click',e=>{if(e.target===d||e.target.closest('[data-ci-close]'))d.close();const b=e.target.closest('[data-ci-more]');if(b){for(const r of b.parentNode.querySelectorAll('[hidden]'))r.hidden=false;b.hidden=true}});
  d.addEventListener('close',()=>d.open||$('#conversations')?.classList.remove('ci-side'));$('#send-dialog').addEventListener('close',()=>d.close());
  // Escape closes the side pane (ci-pane: shown, not modal) before the window under it; not asked with the modal
  // pseudo-class, an older browser rejects that (tests/test_dashboard_compat.py)
  addEventListener('keydown',e=>{if(e.key==='Escape'&&d.open&&d.matches('.ci-pane')){e.stopImmediatePropagation();d.close()}},true)}
 const c=(v||$('#send-dialog')).closest('#conversations'),side=c&&!PHONE.matches;
 setHTML(d,html`<div class="snooze-heading"><h2>${t('Conversation info')}</h2><button type="button" data-ci-close aria-label="${t('Close')}">×</button></div><div class="ci-body" aria-busy="true"></div>`);
 if(d.open)d.close();d.classList.toggle('ci-pane',side);c?.classList.toggle('ci-side',side);side?d.show():d.showModal();
 // The body never stays busy: a load or draw that throws says so in the pane, not a blank that waits forever.
 const body=d.querySelector('.ci-body');
 try{const [x]=await Promise.all([sharePost('message_info',{event:s.event}),lazyPart('ciview')]);ciFill(body,s,x,v)}
 catch(e){errCaught(e);setHTML(body,html`<p class="ci-row muted">${t('Couldn’t load this page.')}</p>`)}finally{body.ariaBusy=false}}
