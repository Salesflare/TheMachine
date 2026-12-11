// A lazy part (dashboard_parts.LAZY 'replysent', asked for as the reply window opens: openReply): Send in the reply window
// as a chat app or a mail app has it (WhatsApp, Slack, Gmail). The window stays open, the box empty and focused for the
// next one, and what was sent shows at once at the bottom of the conversation as the owner's own, "Sending…" under it,
// then its time once it went (machine/store/sent_echo.py keeps it as the conversation's own message right then, so it
// is there on reopen, after a reload and on other devices). One that didn't go says Not sent · Retry and keeps the
// words. The Inbox row reads "You: …" and the time at once.
// - Kept as a draft first (message_reply_send): what that refuses (no subject, no one to send to) or a Machine that
//   doesn't answer puts the words back in the box with why, as before.
// - Its state comes from the send's own job (message_reply_status): every second for a minute, then every 5 s, for at
//   most about 11 minutes. Retry confirms the same reply again.
// - Send later and a forward still close the window, as before; a forward goes to someone new, not this conversation.
async function replySent(args,b,later){const s=sendDraft;
 if(later||s.forward){const r=await sharePost('message_reply_send',args);self.keptGone?.();
  try{await sendConfirmed(r.suggestion_id,r.revision,s.kind,{later,...(r.from_options?.length>1?{sender:s.from}:{})})}
  catch(e){errCaught(e);$('#send-dialog').close();toastOpen(t('Not sent. The reply waits in a to-do.'),r.suggestion_id);await refresh();return}
  return sendDone(later,t('Sending your reply…'))}
 const c=$('#send-dialog').ctx,box=c?.isConnected?c:null,mail=s.kind==='email',text=$('#send-body'),rich=$('#send-rich-body'),was=[...rich.childNodes],f=box?.mails?.[0]||{},
  p={event_id:null,kind:f.kind,chat:f.chat,from:'You',body:args.body,media:args.files?.length?'file':'',occurred_at:new Date().toISOString(),pend:'sending'},
  put=v=>{if(mail){rich.replaceChildren(...v||[]);rich.dispatchEvent(new Event('input'))}else{text.value=v??'';text.dispatchEvent(new Event('input'))}};
 if(box)(box.pend||=[]).push(p);put();replyDraw(box,s);
 let r;try{r=await sharePost('message_reply_send',args)}
 catch(e){if(box){box.pend=box.pend.filter(x=>x!==p);replyDraw(box,s)}put(mail?was:args.body);throw e}
 self.keptGone?.();self.ktWrite?.(s.key,()=>null);s.sent?.();b.disabled=false;(mail?rich:text).focus({preventScroll:true});
 // its row in the Inbox: the owner's words and the time, as the list shows them once it's in
 {const c=document.querySelector(`#conversations [data-ib-event="${s.event}"]`)?.children;  // its who, words, time
  if(c?.[3]){c[2].textContent=t('You: {}',chatEmoji(args.body));c[3].textContent=fmtHM(new Date())}}
 Object.assign(p,{sid:r.suggestion_id,rev:r.revision,as:r.from_options?.length>1?s.from:''});replyGo(p,s,box)}
async function replyGo(p,s,box){p.pend='sending';replyDraw(box,s);
 try{await sendConfirmed(p.sid,p.rev,s.kind,p.as?{sender:p.as}:{})}catch(e){errCaught(e);p.pend='failed'}
 for(let n=0;n<180&&p.pend==='sending';n++){await new Promise(r=>setTimeout(r,n<60?1000:5000));
  const r=await sharePost('message_reply_status',{suggestion_id:p.sid}).catch(()=>({}));
  if(r.state==='sent'){p.pend='';self.tickSent?.(p,r,s,box);self.ibFresh?.()}else if(r.state==='not_sent')p.pend='failed'}
 replyDraw(box,s)}
function replyDraw(box,s){if(box?.isConnected&&sendDraft===s){box.rd();box.scrollTop=box.scrollHeight}}  // the newest in view
// What's on its way marked, each time replyContext draws (a chat's bubble by its own time, an email's quote by its
// place, newest first): faded with Sending… where the time goes, or Not sent · Retry. A chat bubble's time is the only
// <time> in a <span> (a mail's sits in its header's div), so the bubble is found without naming the viewer's classes.
function replySentMark(box){const s=sendDraft,quotes=[...box.querySelectorAll('[data-quote]')];
 box.pend?.forEach((p,i)=>{if(!p.pend)return;const time=box.querySelector(`span>time[datetime="${p.occurred_at}"]`)?.parentNode,el=time?.parentNode||quotes[box.pend.length-1-i],bad=p.pend==='failed',st=make('small',{},t(bad?'Not sent':'Sending…'));if(!el)return;
  // on its way: in the bubble where its time goes; not sent: under it, no time, as a chat app has it
  st.style.cssText=bad?'font-size:11px;color:var(--c-orange);margin:3px 2px 0;text-align:right':'font-size:11px;color:var(--muted);margin-left:auto;white-space:nowrap';
  if(bad){const go=make('button',{type:'button'},t('Retry'));go.style.cssText='padding:0;border:0;background:none;font:inherit;color:inherit;text-decoration:underline;cursor:pointer';
   go.onclick=()=>replyGo(p,s,box);st.append(' · ',go)}else el.style.opacity=.6;
  if(bad||!time){time?.remove();el.after(st)}else time.replaceWith(st)})}
