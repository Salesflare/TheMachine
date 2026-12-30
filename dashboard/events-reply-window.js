// Reply on a message (machine/app/message_reply.py, docs/help/people.md): a window right where the message is, in the
// send dialog every draft uses (todos-send.js, part 'compose'): to whoever the message came from (or went to, on the
// owner's own: Follow up), in its email thread or chat, with the conversation over an empty box to write in (part
// 'replyctx', events-reply-context.js). Draft it for me fills the box
// with a draft to change (one small turn). Nothing goes out until Send: that keeps exactly what the window shows as a
// draft (message_reply_send) and sends that revision (sendConfirmed, Store.confirm_action), so it goes out, shows in
// Activity and settles like any sent draft. The window stays open after Send, what went at its bottom
// (events-reply-sent.js); Send later and a forward close it, and when their confirm doesn't go through the reply waits
// in a to-do of its own. A lazy part (dashboard_parts.LAZY 'replywin', with events-reply.js): the viewer's Reply
// and the Inbox's open it.
// All of it is here first: it shows as it stays (events-reply-chat.js). Only the latest open shows (tapped again while
// the Machine was slow, each would open over the last); fail: where why goes instead (the Inbox's right, inbox-wait.js).
// A window closed just before waits for its close event first (closing, todos-send.js), so what that opening tidies
// away on it never takes this one's. inbox: opened from the Inbox, where a Slack channel's box writes to the channel (events-reply-slack.js).
let replyAt=0;
async function openReply(id,fail,inbox=fail,todo){const n=++replyAt,h='#conversations/'+id,jump=history.state?.ibJump==='send-dialog'&&location.hash===h,
 active=()=>n===replyAt&&(!jump||location.hash===h);let r;try{[r]=await Promise.all([sharePost('message_reply',{event:id,inbox:true}),lazyPart('replychat').then(()=>replyReady(id)),lazyPart('convpeople'),lazyPart('replytransfer'),lazyPart('sendcancel')]);if(r.kind==='slack')await lazyPart('replyslack')}
 catch(e){errCaught(e);if(active())fail?fail(e.message):lazyRun('replyctx',()=>replyFail(e.message,id,inbox,todo));return}
 const mail=r.kind==='email',d=$('#send-dialog'),c=$('#send-confirm');if(!active())return;if(d.open)d.close();d.slid?.();await d.closing;if(!active())return;
 sendBatch=sendTask=sendRevision=null;sendDraft={kind:r.kind,compose:true,go:replySend,event:id,from:r.from,subject:r.subject||'',body:'',people:r.people,who:r.to,pic:r.pic,node:r.node,nodes:r.nodes,left:r.left,group:r.group,senders:r.senders,me:r.me,signatures:r.signatures,person:r.person,thread:r.reply_thread||id,recent:r.recent,mention:r.mention};
 for(const x of ['send-step','send-recipients','send-bounce','send-files','send-ask','send-ask-open','send-edit','send-mailapp'])$('#'+x).hidden=true;
 $('#send-subject-label').hidden=!mail;$('#send-title').textContent=mail&&String(r.subject||'').replace(/^(?:re|fwd?):\s*/i,'')||sender(r.to)||t('Reply');$('#send-act').hidden=false;
 c.hidden=c.disabled=false;c.textContent=t('Send now');$('#send-later').hidden=!SOURCE_KINDS.sends[r.kind]?.send_later;
 $('#send-cancel').textContent=t('Cancel');$('#send-error').textContent='';sendFine('');sendFileFirst(false);
 // a chat's is in its title
 sendHeader=()=>sendRows(mail?[['From',r.from],['To',r.to||t('Unknown sender')]]:[]);
 // Draft it for me, only while this window is open; then the conversation over the box, the box focused only where
 // there's a keyboard: a phone's opens when they tap it, as a chat app's
 // where it goes: Slack's box says which thread (events-reply-slack.js)
 const s=sendDraft;s.to=()=>r.kind==='slack'?{event:id,inbox:true,thread_event:s.threadEvent||0}:{event:id};
 s.inbox=!!inbox;if(r.slack_channel)sendDraft.slack=r;if(!r.slack_channel||!inbox&&!r.why)replyAsk(d,id,mail);
 d.ibJump=jump;d.todo=todo;
 d.showModal();if(inbox)self.ibHeader?.(d,id);editSend(matchMedia('(pointer:fine)').matches);lazyRun('replyctx',()=>replyContext(id))}
// Send: what the window shows, kept as the reply's draft, then that exact revision confirmed
async function replySend(_,later,active){const d=sendDraft,mail=d.kind==='email',subject=mail?$('#send-subject').value.trim():'',body=mail?mailOut(d.body):$('#send-body').value.trim();
 if(body==null)return;
 if(mail&&!subject)throw Error(t('Add a subject first.'));
 if(!body.trim()&&!d.carries?.())throw Error(t('Write the message first.'));
 // kept and confirmed there (events-reply-sent.js): the window stays open, what went at the bottom of it
 await lazyPart('replysent');
 if(active())await replySent({...d.to(),subject,body,reply_todo:$('#send-dialog').todo?.id,...d.sendTo?.(1),...d.attach?.()},later,active)}
