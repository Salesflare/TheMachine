// A lazy part (dashboard_parts.LAZY 'replywin'; not in 'emailframe' or 'msgview', which are at their budgets): Reply, or
// Follow up on the owner's own message, under a message opened from anywhere (a Graph timeline, Search, Last check,
// a to-do: todoOpen); a chat's opens as its chat instead (msgRoute, events-reply-chat.js). emailOpen (events-email-frame.js) loads it with such a message. The server says which messages can be
// answered from here (Store.event_views reply, machine/reply_target.py); Reply opens the reply window right there
// (events-reply-window.js, the same part), where nothing goes out until the owner's Send.
const replyBar=o=>o.reply&&!isChat(o)?html`<div class="ed-actions"><span class="grow"></span><button type="button" class="primary" data-reply="${o.event_id}">${o.reply==='reply'?t('Reply'):t('Follow up')}</button></div>`:'';
$('#email-content').addEventListener('click',e=>{const b=e.target.closest('[data-reply]');if(b)openReply(+b.dataset.reply)});
