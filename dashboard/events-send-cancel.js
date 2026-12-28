// The same owner action for a conversation bubble and a to-do's draft. The token names one approval, not a retry.
async function sendCancel(key,finish,fail){try{await finish((await sharePost('cancel_send',key)).status==='cancelled')}
 catch(e){errCaught(e);fail(e.message)}}
/* todo-send-words:start */
const todoSending=(waiting=false)=>t(waiting?'Waiting to send':'Sending…');
function todoSendFailed(s){if(s?.retry_ok)return s.error;return t('Didn’t go out.')+(s?.error?' '+s.error:'')}
/* todo-send-words:end */
const sendPendingLabel=todoSending;
function sendCancelUI(line,key,finish,fail){
 const cancel=make('button',{type:'button',class:'link'},t('Cancel'));
 line.classList.add('send-pending');line.append(cancel);
 cancel.onclick=()=>{cancel.disabled=true;sendCancel(key,finish,e=>{cancel.disabled=false;fail(e)})};
}
function replyCancelled(p,box,restore){if(!box.isConnected||!$('#send-dialog').open)return;
 const restored=restore();
 const note=$('#send-error');note.textContent=t('Canceled');
 if(restored)return;
 const edit=make('button',{type:'button',class:'link'},t('Edit'));
 edit.onclick=async()=>{$('#send-dialog').close();await refresh();openSend(p.sid,p.rev)};
 note.append(' · ',edit)
}
const slackSendState=o=>html`<small class="sl-send-state" data-sl-send="${o.sid}">${o.slack_thread?t('In thread')+' · ':''}${o.echo}</small>`;
function slackCancel(box,posts,thread,poll){
 const text=$('#send-body'),note=$('#send-error');
 box.cancelPost=p=>{posts.delete(p.sid);box.rd();replyCancelled(p,box,()=>{
  if(thread()!==p.thread||text.value.trim())return false;
  text.value=p.message.body;text.dispatchEvent(new Event('input'));return true
 })};
 box.cancelState=(p,v)=>{
  if(v.owner_cancelled){box.cancelPost(p);return 'gone'}
  if(v.cancel_send?.approval_id!==p.cancel_send?.approval_id){p.cancel_send=v.cancel_send;return true}
 };
 box.cancelPosts=()=>{for(const line of box.querySelectorAll('[data-sl-send]')){
  const p=posts.get(line.dataset.slSend);if(!p?.cancel_send)continue;
  sendCancelUI(line,p.cancel_send,ok=>{
   p.cancel_send=null;if(ok)box.cancelPost(p);else{
    if(p.message.echo===sendPendingLabel(true))p.message.echo=sendPendingLabel(false);
    box.rd();note.textContent=t('Can’t cancel now');poll()
   }
  },why=>{note.textContent=why})
 }};box.cancelPosts()
}
// The ephemeral reply's status replaces its timestamp or, in email, sits below the quote.
function replySendMarks(box,retry,fail){const quotes=[...box.querySelectorAll('[data-quote]')];
 (box.shown||box.pend)?.forEach((p,i,shown)=>{if(!p.pend)return;const chat=box.querySelector(`[data-pending-at="${p.occurred_at}"]`),time=chat?.querySelector('.convo-t'),
  el=chat||quotes[shown.length-1-i],bad=p.pend==='failed',st=make('small',{class:'reply-send-state'},bad?t('Not sent'):sendPendingLabel(p.pend==='waiting'));if(!el)return;
  st.classList.toggle('failed',bad);
  if(bad){const go=make('button',{type:'button',class:'link'},t('Retry'));go.onclick=()=>retry(p);st.append(' · ',go)}
  if(p.cancel_send)sendCancelUI(st,p.cancel_send,ok=>{
   p.cancel_send=null;if(ok)p.cancelled();else{if(!bad)p.pend='sending';fail(t('Can’t cancel now'),true)}
  },fail);
  if(bad||!time){time?.remove();el.after(st)}else time.replaceWith(st)
 })
}
const todoSendControl=key=>html`<span class="send-pending" data-todo-send="${JSON.stringify(key)}"><button type="button" class="link">${t('Cancel')}</button></span>`;
const CHAT_BY={email:'Sent to {} by email',email_demo:'Sent to {} by email',slack:'Sent to {} on Slack',linkedin:'Sent to {} on LinkedIn',whatsapp:'Sent to {} on WhatsApp',telegram:'Sent to {} on Telegram',signal:'Sent to {} on Signal',x:'Sent to {} on X',intercom:'Sent to {} in Intercom',teams:'Sent to {} in Teams',doc_reply:'Sent to {} in the doc'};
function chatSendLine(d,x){const st=x.st,who=d.to.length&&!d.to.some(v=>v.includes('@'))?d.to.join(', '):x.a.to_name?.split(/\s+/)[0]||d.to.join(', ')||t('them'),cancel=st.cancel_send;
 const control=cancel?todoSendControl(cancel):'';
 if(chatGoing(st)||cancel&&!chatFailed(st))return html`<div class="chat-sendstate"><span role="status">${snoozeConfirming(st)||st.status==='uncertain'?t('Checking it went out…'):sendPendingLabel(cancel)}</span>${control}</div><div class="send-progress" aria-hidden="true"><i></i></div>`;
 if(snoozeUnconfirmed(st))return html`<p class="chat-sendstate send-warning" role="alert">${st.snooze_error}</p>`;
 if(st.status==='sent')return html`<p class="chat-sendstate ok" role="status">${d.kind==='intercom'?t('Sent as {}',x.a.as_name||t('your Intercom admin')):t(CHAT_BY[d.kind]||'Sent to {}',who)}${st.sent_at?' · '+chatHM(Date.parse(st.sent_at)):''}</p>`;
 if(chatFailed(st))return html`<div class="chat-sendstate failed"><span role="alert">${todoSendFailed(st)}</span>${control}</div>`;
 return ''}
const todoPendingSend=x=>{const {a}=x,to=a.to||[],who=to.join(', ')||a.to_name;
 return html`<div class="chat-draft current"><div class="chat-draft-head"><span>${[chatVia(a.kind),who].filter(Boolean).join(' · ')}</span></div>${chatSendLine({to,kind:a.kind},x)}</div>`};
const todoSendEdit=(s,x)=>html`<p class="chat-sendstate">${t('Not sent')} · <button type="button" class="link" data-id="${s.id}" data-smart="${x.a.revision}">${t('Edit')}</button></p>`;
$('#suggestions').addEventListener('click',e=>{const b=e.target.closest('[data-todo-send] button'),s=chatOpen();if(!b||!s)return;
 b.disabled=true;
 sendCancel(JSON.parse(b.parentNode.dataset.todoSend),async ok=>{
  if(!ok)toast(t('Can’t cancel now'),true);
  await refresh();if(chatId===s.id){if(chat)chat.cursor=null;await chatPoll()}
 },why=>{b.disabled=false;toast(why,true)})
});
