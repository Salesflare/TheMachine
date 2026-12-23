// A lazy part (dashboard_parts.LAZY 'msgtodo'): a to-do's messages (its source line, openEmail in events-email.js) open
// in the window the Inbox opens that conversation in: the reply window where it can be answered from here (openReply,
// events-reply-window.js), else the message viewer (emailOpen, events-email-frame.js), as msgRoute decides for a message
// opened anywhere else. The to-do adds to it: its own messages marked "This to-do" and in view as it opens (a chat's:
// replyContext and chatThreadHTML; an email thread's: todoMail, events-todo-mail.js), and ⋮'s Back to the to-do
// (todoBack). Its main message, the one it is read around (api/originals' around), is the one the window answers. The
// window holds its to-do ({id, ids}) as .todo while open. On a slow line the viewer shows Loading after a moment, as
// msgRoute's does, and gives way to the reply window.
async function todoOpen(id,ev){const s=cardOf(id),title=s?.title;
 if(ev){await lazyPart('replywin');return openReply(ev,()=>openEvent(ev,title),0,{id,ids:[ev]})}
 const d=$('#email-dialog'),slow=setTimeout(()=>mailDialog(title),400);let l;
 try{const kept=originals.get(id);
 // A reopened to-do may link new evidence. Compare what it asked for, since some linked events won't be shown.
 if(kept&&kept.ids!==eventIds(s||{}).join()){await kept.catch(()=>{});if(originals.get(id)===kept)originals.delete(id)}
 [l]=await Promise.all([originalsFor(id),...['emailframe','replychat','msgview'].map(lazyPart)])}
 catch(e){clearTimeout(slow);errCaught(e);mailDialog(title);setHTML($('#email-content'),html`<p class="muted">${e.message}</p>`);return}
 clearTimeout(slow);
 const m=l.find(o=>o.event_id===around.get(id)?.event_id)||l[0],todo={id,ids:l.map(o=>o.event_id)};
 if(m?.reply){d.close();const mail=!isChat(m)&&lazyPart('mailtodo');await lazyPart('replywin');await openReply(m.event_id,0,0,todo);
  const w=$('#send-dialog');if(mail&&w.todo===todo){await mail;todoMail(w,m.event_id)}return}
 mailDialog(title);d.todo=todo;d.addEventListener('close',()=>{if(d.todo===todo)d.todo=null},{once:true});
 await emailOpen(id,{ev:{ids:todo.ids,title,todo}});if(m)viewMore(m.event_id)}
// The "This to-do" line over a to-do's email in the reply window (todoMail), as a chat's (its look: events-message.css)
const todoLine=()=>make('p',{class:'convo-this','data-todo':'','aria-hidden':'true'},t('This to-do'));
// ⋮'s Back to the to-do (kebab, events-reply-chat.js) in a window opened from a to-do: the window closes and the to-do is
// in view, focus back on what opened it; a to-do not on the page opens on its own page (#chat=).
function todoBack(d){const id=d.todo?.id,a=make('a',{role:'menuitem',href:'#chat='+id});if(!id)return [];
 setHTML(a,html`${BACK}${t('Back to the to-do')}`);
 a.onclick=e=>{listAll();d.close();const w=$('#task-'+id);if(w?.offsetParent){e.preventDefault();w.scrollIntoView({block:'center'})}};return [a]}
