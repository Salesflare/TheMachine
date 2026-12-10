// A lazy part (dashboard_parts.LAZY 'replychat'): a chat opens as a chat app's screen, the same from everywhere, and
// shows as it is at once. Its look (events-reply-chat.css): the head, a chat's box one pill, Draft it for me (✨).
// - A message opened by itself (openOriginal: a timeline, a Graph page, Search, an Inbox row): a chat that can be
//   answered opens as its chat (openReply), never first in the message viewer; anything else in the viewer. What it is
//   comes with its messages (api/originals); on a slow line the viewer shows after a moment instead of nothing.
// - The reply window opens once all of it is here (replyReady: its parts and the conversation), so its first frame is
//   the one it keeps.
// - A chat's head as WhatsApp's: the person's photo (else their initials) with the channel's mark on it, the name, and
//   the channel under it; a tap anywhere on it opens Conversation info. A group or channel shows its own name (as its
//   Inbox row) and initials ("#" for a channel), "Slack channel" or "WhatsApp group" under it (ciKind, as its info's
//   top), never a member's name or photo (message_reply sends neither for a group). Its box a pill:
//   Draft it for me (✨) inside it on the left, where a chat app has its emoji, Send round outside it on the right.
// - ⋮ at the top right of the reply window and the viewer: Conversation info, Open in its app (the thread's own link, no
//   longer a line in it), and the reply window's Send later.
async function msgRoute(ev,title,raw,local,run){const key='event='+ev,o={ids:(''+ev).split(',').map(Number),title,raw,local,run};let shown=0;
 const view=()=>{if(shown++)return;mailDialog(title);const d=$('#email-dialog');if(d.contains(document.activeElement)){d.tabIndex=-1;d.classList.add('reply-viewed');d.focus({preventScroll:true})}/* no ring on its Back */lazyPart('emailframe').then(()=>emailOpen(key,{ev:o})).then(()=>viewMore(o.ids[0]),e=>{errCaught(e);setHTML($('#email-content'),html`<p class="muted">${e.message}</p>`)})};
 if(raw)return view();
 const slow=setTimeout(view,400);let first;
 try{await lazyPart('msgview');await lazyPart('emailframe');[first]=await eventsFor(key,o)}catch{}clearTimeout(slow);
 // not one to answer here: the viewer (an email that can be answered: its thread, Reply under it)
 if(!first?.reply)return view();
 if(shown)$('#email-dialog').close();lazyRun('replywin',()=>openReply(first.event_id))}
const replyReady=id=>Promise.all(['compose','kept','replyctx','replybox','replymore','replymail','replygm','replyin','replyattach','replyinfo','pushed','msgview','mailtext','rx','msgcall','threadend'].map(lazyPart).concat(lazyPart('emailframe').then(()=>originals.get('event='+id)||eventsFor('event='+id,{ids:[id]}))));
// Draft it for me, a small ✨: beside a chat's box (replyChat puts it in the pill), in an email's toolbar
function replyAsk(d,id,mail){const b=make('button',{type:'button',class:'reply-draft',id:'send-draft','aria-label':t('Draft it for me'),title:t('Draft it for me')});
 setHTML(b,html`<svg viewBox=".5 -1.25 24 24" aria-hidden="true"><path d="M12 3.5 13.8 9 19.5 11 13.8 13 12 18.5 10.2 13 4.5 11 10.2 9z"/><path d="M18.5 3v4M16.5 5h4"/></svg>`);
 mail?$('#send-rich .mail-tools').prepend(b):$('#send-body-label').before(b);d.addEventListener('close',()=>b.remove(),{once:true});
 b.onclick=async()=>{b.disabled=b.ariaBusy=true;$('#send-error').textContent='';
  try{const x=await sharePost('message_reply',{event:id,draft:true});sendDraft.body=x.body;if(mail)mailLoad(x.body);else{$('#send-body').value=x.body;$('#send-body').dispatchEvent(new Event('input'))}}
  catch(e){errCaught(e);$('#send-error').textContent=e.message}b.disabled=b.ariaBusy=false}}
// A window's head as a chat app's (a chat's, an email's: replyMail): who's photo (else their initials) with the channel's
// mark on it, the title, a line under it. All of it one button, as WhatsApp's: a tap anywhere on the head opens
// Conversation info (events-pushed.js), where their page is.
function replyHead(h,s,who,title,sub){const av=make('span',{class:'reply-av'}),badge=make('span',{class:'reply-badge','aria-hidden':'true'});
 setHTML(av,personPic({name:who,profile:{photo:s.pic||''}},true));setHTML(badge,markIco(sourceMark(s.kind)));av.append(badge);
 setHTML(h,html`<span class="reply-head" role="button" tabindex="0"><span class="reply-names"><span class="reply-name" translate="no">${title}</span><small class="reply-sub">${sub}</small></span></span>`);h.firstChild.prepend(av)}
// A chat's head and pill (replyMore calls it), undone as the window closes. The box moved into the pill lost its focus,
// so it gets it back.
function replyChat(d,s){const h=$('#send-title'),name=h.textContent,label=$('#send-body-label'),pill=make('div',{class:'reply-pill'});
 replyHead(h,s,name,name,ciKind(s));
 const had=document.activeElement===$('#send-body');label.before(pill);pill.append(...[$('#send-draft'),label].filter(Boolean));if(had)$('#send-body').focus();
 d.addEventListener('close',()=>{h.textContent=name;pill.replaceWith(label)},{once:true})}
// ⋮ at a window's top right with its items, and Back to the to-do in one opened from a to-do (todoBack,
// events-todo-open.js); pick: the item chosen. Gone as the window closes. Returns show(open).
function kebab(d,items,pick){const more=make('button',{type:'button',class:'reply-kebab','aria-haspopup':'menu','aria-expanded':'false','aria-label':t('More options'),title:t('More options')}),
  menu=make('div',{class:'reply-menu',role:'menu',hidden:''}),ac=new AbortController(),o={signal:ac.signal};
 // an item with a showIf() shows while that holds, ⋮ while one shows
 const upd=()=>{for(const i of items)if(i.showIf)i.hidden=!i.showIf();more.hidden=items.every(i=>i.hidden)};
 // under ⋮, right edges in line: measured from where it lands at 0 0, so whatever box it's placed in
 const show=v=>{upd();menu.hidden=!v||more.hidden;more.ariaExpanded=String(!menu.hidden);if(menu.hidden)return;
  const r=more.getBoundingClientRect(),m=menu.style;m.right=m.top=0;const z=menu.getBoundingClientRect();m.right=z.right-r.right+'px';m.top=r.bottom+6-z.top+'px';menu.querySelector('[role=menuitem]:not([hidden])').focus()};
 // one ⋮ a window: a ⋮ still there (its close event not come yet) goes first
 const off=()=>{ac.abort();more.remove();menu.remove()};d.kebabOff?.();d.kebabOff=off;
 d.addEventListener('input',upd,o);menu.append(...items,...self.todoBack?.(d)||[]);d.querySelector('.snooze-heading>button:last-child').before(more);d.append(menu);more.onclick=()=>show(menu.hidden);
 menu.addEventListener('click',e=>{const b=e.target.closest('[role=menuitem]');if(b){show(false);pick?.(b)}},o);
 document.addEventListener('pointerdown',e=>{if(!menu.hidden&&!menu.contains(e.target)&&!more.contains(e.target))show(false)},o);
 menu.addEventListener('keydown',e=>{if(e.key==='Escape'){e.preventDefault();e.stopPropagation();show(false);more.focus()}},o);
 // a close whose event lands after it opened again keeps it
 d.addEventListener('close',()=>{if(!d.open)off()},o);upd();return show}
// Open in: the link's words with its app's mark (its via- class), as the link itself shows it
const openItem=a=>{if(!a)return;const i=make('a',{role:'menuitem',href:a.href,target:'_blank',rel:'noreferrer'},make('span',{class:'via-ico'}),a.textContent.trim()),v=[...a.classList].find(c=>c.startsWith('via-'));if(v)i.firstChild.classList.add(v);else i.firstChild.remove();return i}
// the viewer's ⋮: Conversation info (of message ev, events-reply-info.js), Open in, the newest link in it (another
// message opened in it: its own)
function viewMore(ev){const d=$('#email-dialog'),a=[...$('#email-content').querySelectorAll('.email-open a,a.convo-source')].at(-1),m=d.querySelector('.reply-menu'),
  i=[make('button',{type:'button',role:'menuitem','data-ci':ev},t('Conversation info')),openItem(a)].filter(Boolean);
 if(!d.open)return;if(m)m.replaceChildren(...i);else kebab(d,i,b=>b.dataset.ci&&Promise.all(['pushed','replyinfo'].map(lazyPart)).then(()=>convInfo({event:b.dataset.ci},d)))}
