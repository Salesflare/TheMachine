// A lazy part (dashboard_parts.LAZY 'reply'; not in 'emailframe' or 'msgview', which are at their budgets): Reply, or
// Follow up on the owner's own message, under a message opened from anywhere but its to-do (a Graph timeline, Search,
// Last check). emailOpen (events-email-frame.js) loads it with such a message. The server says which messages a to-do
// can answer (Store.event_views reply) and makes that to-do, or names the one that already has the message
// (new_cards.reply_card). The draft, its Send and what allowed it are the to-do's, as for every other draft.
const replyBar=o=>o.reply?html`<div class="ed-actions"><span class="grow"></span><button type="button" class="primary" data-reply="${o.event_id}">${o.reply==='reply'?t('Reply'):t('Follow up')}</button></div>`:'';
$('#email-content').addEventListener('click',async e=>{const b=e.target.closest('[data-reply]');if(!b||b.disabled)return;b.disabled=true;
 try{const r=await sharePost('card_reply',{event:+b.dataset.reply});$('#email-dialog').close();toastOpen(t(r.existing?'Already a to-do.':'Added to your to-dos.'),r.id);refresh()}
 catch(err){errCaught(err);toast(err.message,true);b.disabled=false}});
