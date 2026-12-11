// The same owner action for a conversation bubble and a to-do's draft. The token names one approval, not a retry.
async function sendCancel(key,finish,fail){try{await finish((await sharePost('cancel_send',key)).status==='cancelled')}
 catch(e){errCaught(e);fail(e.message)}}
const SEND_MORE=html`<svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="4" cy="8" r="1"/><circle cx="8" cy="8" r="1"/><circle cx="12" cy="8" r="1"/></svg>`;
function sendCancelUI(line,bubble,key,finish,fail){
 const cancel=make('button',{type:'button',class:'link'},t('Cancel')),
  menu=make('details',{class:'send-cancel-menu'}),more=make('summary',{'aria-label':t('More options'),title:t('More options')}),
  item=make('button',{type:'button',class:'ghost'},t('Cancel send'));
 setHTML(more,SEND_MORE);
 line.classList.add('send-pending');menu.append(more,item);line.append(cancel,menu);
 const run=()=>{cancel.disabled=item.disabled=true;menu.open=false;sendCancel(key,finish,e=>{cancel.disabled=item.disabled=false;fail(e)})};
 cancel.onclick=item.onclick=run;
 const open=()=>{menu.open=true;item.focus({preventScroll:true})};
 bubble.oncontextmenu=e=>{if(!e.target.closest('a,button,summary')){e.preventDefault();open()}};
 let hold,x,y;
 const stop=()=>clearTimeout(hold);
 bubble.onpointerdown=e=>{if(e.pointerType!=='touch'||e.target.closest('a,button,summary'))return;
  x=e.clientX;y=e.clientY;hold=setTimeout(open,500)};
 bubble.onpointermove=e=>{if(Math.abs(e.clientX-x)>8||Math.abs(e.clientY-y)>8)stop()};
 bubble.onpointerup=bubble.onpointercancel=stop;
 menu.onfocusout=e=>{if(!menu.contains(e.relatedTarget))menu.open=false};
 menu.onkeydown=e=>{if(e.key==='Escape'&&menu.open){e.preventDefault();e.stopPropagation();menu.open=false;more.focus()}};
}
function replyCancelled(p,box,restore){if(!box.isConnected||!$('#send-dialog').open)return;
 const note=$('#send-error');note.textContent=t('Canceled');
 if(restore())return;
 const edit=make('button',{type:'button',class:'link'},t('Edit'));
 edit.onclick=async()=>{$('#send-dialog').close();await refresh();openSend(p.sid,p.rev)};
 note.append(' · ',edit)
}
const slackSendState=o=>html`<small class="sl-send-state" data-sl-send="${o.sid}">${o.thread?t('In thread')+' · ':''}${o.echo}</small>`;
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
  sendCancelUI(line,line.parentElement,p.cancel_send,ok=>{
   p.cancel_send=null;if(ok)box.cancelPost(p);else{box.rd();note.textContent=t('Can’t cancel now');poll()}
  },why=>{note.textContent=why})
 }};box.cancelPosts()
}
// The ephemeral reply's status replaces its timestamp or, in email, sits below the quote.
function replySentMark(box){const s=sendDraft,quotes=[...box.querySelectorAll('[data-quote]')];
 box.pend?.forEach((p,i)=>{if(!p.pend)return;const chat=box.querySelector(`[data-pending-at="${p.occurred_at}"]`),time=chat?.querySelector('.convo-t'),
  el=chat||quotes[box.pend.length-1-i],bad=p.pend==='failed',st=make('small',{},t(bad?'Not sent':'Sending…'));if(!el)return;
  st.style.cssText=bad?'font-size:11px;color:var(--c-orange);margin:3px 2px 0;text-align:right':`font-size:11px;${p.cancel_send?'':'color:var(--muted);'}margin-left:auto;white-space:nowrap`;
  if(bad){const go=make('button',{type:'button',class:'link'},t('Retry'));go.onclick=()=>replyGo(p,s,box);st.append(' · ',go)}
  if(p.cancel_send)sendCancelUI(st,el,p.cancel_send,ok=>{
   p.cancel_send=null;if(ok)p.cancelled();else if(box.isConnected&&sendDraft===s){$('#send-error').textContent=t('Can’t cancel now');replyDraw(box,s)}
  },why=>{if(box.isConnected&&sendDraft===s)$('#send-error').textContent=why});
  if(bad||!time){time?.remove();el.after(st)}else time.replaceWith(st)
 })
}
const todoSendControl=key=>html`<span class="send-pending" data-todo-send="${JSON.stringify(key)}"><button type="button" class="link">${t('Cancel')}</button><details class="send-cancel-menu"><summary aria-label="${t('More options')}">${SEND_MORE}</summary><button type="button" class="ghost">${t('Cancel send')}</button></details></span>`;
const todoPendingSend=x=>{const {a}=x,to=a.to||[],who=to.join(', ')||a.to_name;
 return html`<div class="chat-draft current"><div class="chat-draft-head"><span>${[chatVia(a.kind),who].filter(Boolean).join(' · ')}</span></div>${chatSendLine({to,kind:a.kind},x)}</div>`};
const todoSendEdit=(s,x)=>html`<p class="chat-sendstate">${t('Not sent')} · <button type="button" class="link" data-id="${s.id}" data-smart="${x.a.revision}">${t('Edit')}</button></p>`;
$('#suggestions').addEventListener('click',e=>{const b=e.target.closest('[data-todo-send] button'),s=chatOpen();if(!b||!s)return;
 b.disabled=true;b.closest('details')?.removeAttribute('open');
 sendCancel(JSON.parse(b.closest('[data-todo-send]').dataset.todoSend),async ok=>{
  if(!ok)toast(t('Can’t cancel now'),true);
  await refresh();if(chatId===s.id){if(chat)chat.cursor=null;await chatPoll()}
 },why=>{b.disabled=false;toast(why,true)})
});
$('#suggestions').addEventListener('contextmenu',e=>{const menu=e.target.closest('.chat-draft')?.querySelector('.send-cancel-menu');
 if(menu&&!e.target.closest('a,button,summary')){e.preventDefault();menu.open=true;menu.querySelector('button').focus({preventScroll:true})}});
