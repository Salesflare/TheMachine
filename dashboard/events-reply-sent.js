// A lazy part (dashboard_parts.LAZY 'replysent', asked for as the reply window opens: openReply): Send in the reply window
// as a chat app or a mail app has it (WhatsApp, Slack, Gmail). The window stays open, the box empty and focused for the
// next one, and the reply shows at once at the bottom of the conversation with its current send status,
// then its time once it went (machine/store/sent_echo.py keeps it as the conversation's own message right then, so it
// is there on reopen, after a reload and on other devices). One that didn't go says Not sent · Retry and keeps the
// words. The Inbox row reads "You: …" and the time at once.
// - Kept as a draft first (message_reply_send): what that refuses (no subject, no one to send to) or a Machine that
//   doesn't answer puts the words back in the box with why, as before.
// - Its state comes from the send's own job (message_reply_status). Once sent, check for its synced copy even if
//   it arrived behind the thread cursor or updated a row already shown. Retry confirms the same reply again.
// - Send later and a forward still close the window, as before; a forward goes to someone new, not this conversation.
async function replySent(args,later,active){const s=sendDraft,k=s.key,kept=typeof ktGet==='function'&&ktGet(k),
 gone=()=>{if(kept)ktWrite(k,x=>x?.at===kept.at&&x.by===kept.by?null:x)};
 if(later||s.forward){const r=await sharePost('message_reply_send',args);gone();
  try{await sendConfirmed(r.suggestion_id,r.revision,s.kind,{later,...(r.from_options?.length>1?{sender:s.from}:{})},true)}
  catch(e){errCaught(e);if(active())$('#send-dialog').close();toastOpen(t('Not sent. The reply waits in a to-do.'),r.suggestion_id);await refresh();return}
  return sendDone(later,t('Sending your reply…'),active())}
 const c=$('#send-dialog').ctx,box=c?.isConnected?c:null,mail=s.kind==='email',text=$('#send-body'),rich=$('#send-rich-body'),was=mail?[...rich.childNodes]:text.value,f=box?.mails?.[0]||{},
  p={event_id:null,kind:f.kind,chat:f.chat,from:'You',body:args.body,media:args.files?.length?'file':'',occurred_at:new Date().toISOString(),pend:'waiting'},
  put=(v,detail)=>{if(mail)rich.replaceChildren(...v||[]);else text.value=v??'';(mail?rich:text).dispatchEvent(new CustomEvent('input',{detail}))};
 p.cancelled=()=>{if(p.pend==='cancelled')return;p.pend='cancelled';if(box){box.pend=box.pend.filter(x=>x!==p);replyDraw(box,s);
  replyCancelled(p,box,()=>{if(s.forward||args.files?.length||s.hasFiles?.()||(mail?rich.textContent:text.value).trim())return false;
   put(was);return true})}p.unpreview?.()};
 $('#send-error').textContent='';if(box)(box.pend||=[]).push(p);put(null,'reply-send');replyDraw(box,s);
 let r;try{r=await sharePost('message_reply_send',args)}
 catch(e){if(box){box.pend=box.pend.filter(x=>x!==p);replyDraw(box,s)}if(active()&&s.key===k&&!(mail?rich.textContent:text.value))put(was);
  if(k&&!kept)lazyRun('kept',()=>ktReady.then(()=>replyKeep(k,mail?args.body:was,true)));throw e}
 gone();if(active()&&s.key===k){s.sent?.();(mail?rich:text).focus({preventScroll:true})}
 p.unpreview=self.ibSent?.(s.event,args.body);
 Object.assign(p,{sid:r.suggestion_id,rev:r.revision,as:r.from_options?.length>1?s.from:''});replyGo(p,s,box)}
async function replyGo(p,s,box){p.pend='waiting';p.cancel_send=null;replyDraw(box,s);
 try{await sendConfirmed(p.sid,p.rev,s.kind,p.as?{sender:p.as}:{},true)}catch(e){errCaught(e);p.pend='failed'}
 for(let n=0;n<180&&p.pend!=='failed';n++){
  if(n)await new Promise(r=>setTimeout(r,p.pend&&n<60?750:5000));
  if(p.pend==='cancelled'||!box?.isConnected||sendDraft!==s)return;
  const r=await sharePost('message_reply_status',{suggestion_id:p.sid,event:s.event}).catch(()=>({}));
  if(p.pend==='cancelled'||r.state==='cancelled')return p.cancelled();
  if(r.state==='sent'){
   const first=!!p.pend;p.pend='';p.refs=[r.job_ref,r.send_ref].filter(Boolean);p.delivery=r.delivery;p.occurred_at=r.at||p.occurred_at;
   if(replyCopy(box,p,r)||first)box.rd();if(first)self.ibFresh?.();
   if(r.synced&&!sentWatch.has(p.sid))return
  }else if(r.state){
   const before=p.cancel_send,was=p.pend;p.cancel_send=r.cancel_send;
   p.pend=r.state==='not_sent'?'failed':p.cancel_send?'waiting':'sending';
   if(p.pend!=='failed'&&(was!==p.pend||before?.approval_id!==p.cancel_send?.approval_id))replyDraw(box,s)
  }
  lazyRun('sentwhere',()=>replyNotice(p.sid,r))}
 if(p.pend==='failed')replyDraw(box,s)}
// A sent reply's copy can land behind the live cursor, or replace an event already in view.
function replyCopy(box,p,r){const id=r.message?.event_id;
 if(!id||!r.synced&&p.copy===id)return false;
 if(p.copy&&p.copy!==id){(box.replaced||=new Set()).add(p.copy);box.echoes.delete(p.copy)}
 (box.echoes||=new Map()).set(p.copy=id,r.message);return true
}
function replyDraw(box,s){if(box?.isConnected&&sendDraft===s){box.rd();box.scrollTop=box.scrollHeight}}  // the newest in view
function replySentMark(box){const s=sendDraft;
 replySendMarks(box,p=>replyGo(p,s,box),(why,redraw)=>{
  if(box.isConnected&&sendDraft===s){$('#send-error').textContent=why;if(redraw)replyDraw(box,s)}
 })}
