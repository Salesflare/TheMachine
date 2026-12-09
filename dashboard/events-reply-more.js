// A lazy part (dashboard_parts.LAZY 'replymore'): the reply window as a chat app or a mail app has it, past its box
// (replyBox in events-reply-box.js loads it), all of it undone as the window closes (events-reply-more.css).
// - Its title is the conversation's (openReply): a chat's head as WhatsApp's (replyChat in events-reply-chat.js), an
//   email's subject, as Gmail's.
// - A ⋮ at the top right, as a chat app's, holds Open in its app (WhatsApp, Gmail, …: the thread's own link, no longer
//   a line in the thread) and Send later; a long press (a right click) on Send opens it too.
// - An email's head and thread over the compose: replyMail (events-reply-mail.js).
function replyMore(d,chat,box,go){const s=sendDraft,undo=[],on=(el,ev,fn)=>{el.addEventListener(ev,fn);undo.push(()=>el.removeEventListener(ev,fn))};
 if(chat)replyChat(d,s);  // its head and pill (events-reply-chat.js)
 if(['whatsapp','email'].includes(s.kind))lazyRun('replyattach',()=>replyAttach(d,chat,box,go));
 // ⋮ at the top right: Open in its app (what the thread's own link opens), Send later
 const later=$('#send-later'),tmp=make('div'),items=[],sl=go&&!later.hidden,
  src=box.querySelector('.convo-source')||(setHTML(tmp,openLink([...box.mails||[]].reverse().find(o=>o.url)||{})),tmp.querySelector('a'));
 if(src)items.push(openItem(src));
 // Send later only with something to send (a chat's Send is off till then; an email's words or files), Send there and on
 if(sl)items.push(Object.assign(make('button',{type:'button',role:'menuitem'},t('Send later')),{showIf:()=>go.checkVisibility()&&!go.disabled&&(chat||!!(s.carries?.()||$('#send-rich-body').textContent.trim()))}));
 if(items.length){const show=kebab(d,items,b=>{if(b.tagName==='BUTTON')later.click()});if(sl)on(go,'contextmenu',e=>{e.preventDefault();show(true)})}
 if(chat)return d.addEventListener('close',()=>{for(const f of undo)f()},{once:true});
 lazyRun('replymail',()=>{if(d.open&&sendDraft===s)replyMail(d,s,box,undo,on)})}  // an email's head and thread (events-reply-mail.js)
