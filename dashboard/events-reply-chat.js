// A lazy part (dashboard_parts.LAZY 'replychat'): a chat opens as a chat app's screen, the same from everywhere, and
// shows as it is at once.
// - A message opened by itself (openOriginal: a timeline, a Graph page, Search, an Inbox row): a chat that can be
//   answered opens as its chat (openReply), never first in the message viewer; anything else in the viewer. What it is
//   comes with its messages (api/originals); on a slow line the viewer shows after a moment instead of nothing.
// - The reply window opens once all of it is here (replyReady: its parts and the conversation), so its first frame is
//   the one it keeps.
// - A chat's head as WhatsApp's: the person's photo (else their initials) with the channel's mark on it, the name, and
//   the channel under it. Its box a pill: Draft it for me (✨) inside it on the left, where a chat app has its emoji,
//   Send round outside it on the right.
async function msgRoute(ev,title,raw,local,run){const key='event='+ev,o={ids:(''+ev).split(',').map(Number),title,raw,local,run};let shown=0;
 const view=()=>{if(shown++)return;mailDialog(title);lazyPart('emailframe').then(()=>emailOpen(key,{ev:o}),e=>{errCaught(e);setHTML($('#email-content'),html`<p class="muted">${e.message}</p>`)})};
 if(raw)return view();
 const slow=setTimeout(view,400);let first;
 try{await lazyPart('msgview');await lazyPart('emailframe');[first]=await eventsFor(key,o)}catch{}clearTimeout(slow);
 if(!isChat(first)||!first.reply)return view();
 if(shown)$('#email-dialog').close();lazyRun('replywin',()=>openReply(first.event_id))}
const replyReady=id=>Promise.all(['compose','kept','replyctx','replybox','replymore','pushed','msgview','rx'].map(lazyPart).concat(lazyPart('emailframe').then(()=>originals.get('event='+id)||eventsFor('event='+id,{ids:[id]}))));
// Draft it for me, a small ✨: beside a chat's box (replyChat puts it in the pill), in an email's toolbar
function replyAsk(d,id,mail){const b=make('button',{type:'button',class:'reply-draft',id:'send-draft','aria-label':t('Draft it for me'),title:t('Draft it for me')});
 setHTML(b,html`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.5 13.8 9 19.5 11 13.8 13 12 18.5 10.2 13 4.5 11 10.2 9z"/><path d="M18.5 3v4M16.5 5h4"/></svg>`);
 mail?$('#send-rich .mail-tools').prepend(b):$('#send-body-label').before(b);d.addEventListener('close',()=>b.remove(),{once:true});
 b.onclick=async()=>{b.disabled=b.ariaBusy=true;$('#send-error').textContent='';
  try{const x=await sharePost('message_reply',{event:id,draft:true});sendDraft.body=x.body;if(mail)mailLoad(x.body);else{$('#send-body').value=x.body;$('#send-body').dispatchEvent(new Event('input'))}}
  catch(e){errCaught(e);$('#send-error').textContent=e.message}b.disabled=b.ariaBusy=false}}
// A chat's head and pill (replyMore calls it), undone as the window closes
function replyChat(d,s){const h=$('#send-title'),name=h.textContent,label=$('#send-body-label'),pill=make('div',{class:'reply-pill'}),
  av=make('span',{class:'reply-av'}),badge=make('span',{class:'reply-badge','aria-hidden':'true'});
 setHTML(av,personPic({name,profile:{photo:s.pic||''}},true));setHTML(badge,markIco(sourceMark(s.kind)));av.append(badge);
 setHTML(h,html`<span class="reply-names"><span class="reply-name" translate="no">${name}</span><small class="reply-sub">${SOURCE_KINDS.sends[s.kind]?.name||''}</small></span>`);h.prepend(av);
 const had=document.activeElement===$('#send-body');label.before(pill);pill.append(...[$('#send-draft'),label].filter(Boolean));if(had)$('#send-body').focus();  // moved, it lost focus
 d.addEventListener('close',()=>{h.textContent=name;pill.replaceWith(label)},{once:true})}
