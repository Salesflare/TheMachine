// A lazy part (dashboard_parts.LAZY 'replymore'): the reply window as a chat app or a mail app has it, past its box
// (replyBox in events-reply-box.js loads it), all of it undone as the window closes (events-reply-more.css).
// - Its title is the conversation's (openReply): a chat's head as WhatsApp's (replyChat in events-reply-chat.js), an
//   email's subject, as Gmail's.
// - A ⋮ at the top right, as a chat app's, holds Open in its app (WhatsApp, Gmail, …: the thread's own link, no longer
//   a line in the thread) and Send later; a long press (a right click) on Send opens it too.
// - An email opens on its thread, the newest open and the older ones folded, with Reply, Reply all, Forward under it; the
//   compose opens under the thread when one is pressed, or at once when words were kept for it.
function replyMore(d,chat,box,go){const s=sendDraft,undo=[],on=(el,ev,fn)=>{el.addEventListener(ev,fn);undo.push(()=>el.removeEventListener(ev,fn))};
 if(chat)replyChat(d,s);  // its head and pill (events-reply-chat.js)
 if(['whatsapp','email'].includes(s.kind))lazyRun('replyattach',()=>replyAttach(d,chat,box,go));
 // ⋮ at the top right: Open in its app (what the thread's own link opens), Send later
 const later=$('#send-later'),tmp=make('div'),items=[],sl=go&&!later.hidden,
  src=box.querySelector('.convo-source')||(setHTML(tmp,openLink([...box.mails||[]].reverse().find(o=>o.url)||{})),tmp.querySelector('a'));
 if(src)items.push(openItem(src));
 if(sl)items.push(make('button',{type:'button',role:'menuitem'},t('Send later')));
 if(items.length){const show=kebab(d,items,b=>{if(b.tagName==='BUTTON')later.click()});if(sl)on(go,'contextmenu',e=>{e.preventDefault();show(true)})}
 if(chat)return d.addEventListener('close',()=>{for(const f of undo)f()},{once:true});
 // an email's thread over the compose, the compose closed till Reply
 const rich=$('#send-rich-body'),list=make('div',{id:'send-thread',class:'reply-thread'}),who=o=>{const [q]=mailPeople(o.from);return q?mailName(q)||q.addr:String(o.from||'')},
  when=o=>fmtDHM(o.occurred_at,{weekday:'short',day:'numeric',month:'short'}),
  head=o=>html`<span class="reply-who"><b>${who(o)}</b><time>${when(o)}</time></span>`,said=o=>html`<div class="email-text">${mailText(String(o.body||'').trim())}</div>`;
 const write=all=>{if(all!=null){const a=$('#send-head [data-all]');if(a){a.value=all;a.dispatchEvent(new Event('change',{bubbles:true}))}}
  d.classList.remove('mail-read');rich.focus();$('#send-editor').scrollIntoView({block:'nearest'})};
 const draw=()=>{const mails=[...box.mails||[]].sort((a,b)=>Date.parse(a.occurred_at)-Date.parse(b.occurred_at)),last=mails.pop();if(!last)return;
  setHTML(list,html`${mails.map(o=>html`<details class="reply-near"${o.event_id===s.event?html` open`:''}><summary>${head(o)}<span class="reply-gist">${String(o.body||'').trim().slice(0,140)}</span></summary>${said(o)}</details>`)}<div class="reply-last">${head(last)}${said(last)}</div><div class="reply-acts"><button type="button" data-reply="">${t('Reply')}</button>${s.people?.cc.length?html`<button type="button" data-reply="1">${t('Reply all')}</button>`:''}<button type="button" data-fwd>${t('Forward')}</button></div>`);
  if(d.classList.contains('mail-read'))d.scrollTop=d.scrollHeight};
 d.classList.add('mail-read');$('#send-dialog .send-top').before(list);undo.push(()=>list.remove());draw();
 on(list,'click',e=>{const b=e.target.closest('[data-reply],[data-fwd]');if(!b)return;write(b.dataset.reply);if(b.dataset.fwd!=null)s.forwardTo?.()});
 const seen=new MutationObserver(draw),kept=new MutationObserver(()=>{if(rich.textContent.trim())d.classList.remove('mail-read')});  // words kept for it: the compose open
 seen.observe(box,{childList:true});kept.observe(rich,{childList:true,subtree:true,characterData:true});if(rich.textContent.trim())d.classList.remove('mail-read');
 d.addEventListener('close',()=>{seen.disconnect();kept.disconnect();for(const f of undo)f();d.classList.remove('mail-read')},{once:true})}
