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
async function replySent(args,later,active){const s=sendDraft,k=s.key,{kept,gone}=replyKept(k),rows=s.rows?.();
 if(later||s.forward){const r=await sharePost('message_reply_send',args);gone();
  try{await sendConfirmed(r.suggestion_id,r.revision,s.kind,{later,...(r.from_options?.length>1?{sender:s.from}:{})},true)}
  catch(e){errCaught(e);if(active())$('#send-dialog').close();toastOpen(t('Not sent. The reply waits in a to-do.'),r.suggestion_id);return refresh()}
  return sendDone(later,t('Sending your reply…'),active())}
 const c=$('#send-dialog').ctx,box=c?.isConnected&&c,mail=s.kind==='email',text=$('#send-body'),rich=$('#send-rich-body'),ed=mail?rich:text,has=()=>(mail?rich.textContent:text.value).trim(),was=mail?[...rich.childNodes]:text.value,f=box?.mails?.[0]||{},
  p=replyBubble(s,args.body,{kind:f.kind,chat:f.chat,media:args.files?.length?'file':''}),
  put=(v,detail)=>{if(mail)rich.replaceChildren(...v||[]);else text.value=v??'';ed.dispatchEvent(new CustomEvent('input',{detail}))};
 p.cancelled=()=>{if(p.pend==='cancelled')return;p.pend='cancelled';replyDrop(p);if(box)
  replyCancelled(p,box,()=>{if(s.forward||args.files?.length||s.hasFiles?.()||has())return false;
   put(was);return true});p.unpreview?.()};
 $('#send-error').textContent='';
 box?.pend.push(p);put(null,'reply-send');replyDraw(box,s);
 const r=await sharePost('message_reply_send',args).catch(e=>{replyDrop(p);if(active()&&s.key===k&&!has())put(was);
  if(k&&!kept)lazyRun('kept',()=>ktReady.then(()=>replyKeep(k,mail?args.body:was,true,rows)));throw e});
 gone();if(active()&&s.key===k){s.sent?.();ed.focus({preventScroll:true})}
 p.unpreview=self.ibSent?.(s.event,args.body);
 Object.assign(p,{sid:r.suggestion_id,rev:r.revision,as:r.from_options?.length>1&&s.from});replyGo(p,s,box)}
async function replyGo(p,s,box,resume){if(resume)sentWatch.set(p.sid,{reply:true,at:Date.now()});else{
 p.pend='waiting';p.cancel_send=null;box?.rd();
 await sendConfirmed(p.sid,p.rev,s.kind,p.as?{sender:p.as}:{},true).catch(e=>{errCaught(e);p.pend='failed'})}
 await lazyPart('sentwhere').catch(()=>{});  // replyCopy, replyNotice
 for(let n=0;n<180&&p.pend!=='failed';n++){
  if(n)await new Promise(r=>setTimeout(r,p.pend&&n<60?750:5000));
  if(p.pend==='cancelled')return;
  const r=await sharePost('message_reply_status',{suggestion_id:p.sid,event:p.anchor||s.event}).catch(()=>({}));
  box=replyCurrent(p);
  if(p.pend==='cancelled'||r.state==='cancelled')return p.cancelled();
  if(r.state==='sent'){
   const first=p.pend;p.pend='';p.refs=[r.job_ref,r.send_ref].filter(Boolean);p.delivery=r.delivery;p.occurred_at=r.at||p.occurred_at;
   if(r.message)p.result=r;
   if(box&&(self.replyCopy?.(box,p,r)||first))box.rd();if(first)self.ibFresh?.();
   if(r.synced)replyQueue.delete(p);
  }else if(r.state){
   const was=p.pend+p.cancel_send?.approval_id;p.cancel_send=r.cancel_send;p.pend=r.state==='not_sent'?'failed':r.cancel_send?'waiting':'sending';
   if(was!==p.pend+p.cancel_send?.approval_id)box?.rd()
  }
  self.replyNotice?.(p.sid,r);if(r.synced&&r.todo_state!=='checking')return}
 replyCurrent(p)?.rd()}
function replyDraw(box,s){if(box?.isConnected&&sendDraft===s){box.rd();s.show?s.show('[data-pending-at]'):box.scrollTop=box.scrollHeight}}  // the newest in view
async function slackApproved(r,active,p){p.sid=r.suggestion_id;p.rev=r.revision;try{await sendConfirmed(p.sid,p.rev,'slack',{},true);return true}
 catch(e){errCaught(e);const why=t('Not sent. The reply waits in a to-do.');active()?$('#send-error').textContent=why:toastOpen(why,r.suggestion_id)}}
