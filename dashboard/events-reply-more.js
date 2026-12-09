// A lazy part (dashboard_parts.LAZY 'replymore'): the reply window as a chat app or a mail app has it, past its box
// (replyBox in events-reply-box.js loads it), all of it undone as the window closes (events-reply-more.css).
// - Its title is the conversation's (openReply): a chat's person or group with its channel's mark, as WhatsApp's head,
//   an email's subject, as Gmail's.
// - Draft it for me is a small ✨: beside a chat's box, in an email's toolbar. Send later sits in a menu on Send, as
//   Gmail's schedule send: the chevron beside it, or a long press (a right click) on Send.
// - An email opens on its thread, the newest open and the older ones folded, with Reply (and Reply all) under it; the
//   compose opens under the thread when one is pressed, or at once when words were kept for it.
function replyMore(d,chat,box,go){const s=sendDraft,undo=[],on=(el,ev,fn)=>{el.addEventListener(ev,fn);undo.push(()=>el.removeEventListener(ev,fn))};
 if(chat){const mark=make('span',{class:'reply-mark','aria-hidden':'true'});setHTML(mark,markIco(sourceMark(s.kind)));$('#send-title').prepend(mark)}
 const ask=$('#send-draft');if(ask){ask.className='reply-draft';ask.ariaLabel=ask.title=t('Draft it for me');
  setHTML(ask,html`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.5 13.8 9 19.5 11 13.8 13 12 18.5 10.2 13 4.5 11 10.2 9z"/><path d="M18.5 3v4M16.5 5h4"/></svg>`);
  chat?$('#send-body-label').before(ask):$('#send-rich .mail-tools').prepend(ask)}
 // Send later, in a menu on Send
 const later=$('#send-later');
 if(go&&!later.hidden){const more=make('button',{type:'button',class:'reply-later','aria-haspopup':'menu','aria-expanded':'false','aria-label':t('More send options'),title:t('More send options')}),
   menu=make('div',{class:'reply-menu',role:'menu',hidden:''}),item=make('button',{type:'button',role:'menuitem'},t('Send later'));
  const show=v=>{menu.hidden=!v;more.ariaExpanded=String(v);if(!v)return;  // under the chevron, or over it low in the window
   const r=more.getBoundingClientRect(),D=d.getBoundingClientRect(),up=r.top-D.top>D.height/2;
   menu.style.right=D.right-r.right+'px';menu.style.top=(up?r.top-menu.offsetHeight-6:r.bottom+6)-D.top+d.scrollTop+'px';item.focus()};
  menu.append(item);go.after(more);d.append(menu);undo.push(()=>{more.remove();menu.remove()});
  more.onclick=()=>show(menu.hidden);item.onclick=()=>{show(false);later.click()};
  on(go,'contextmenu',e=>{e.preventDefault();show(true)});
  on(document,'pointerdown',e=>{if(!menu.hidden&&!menu.contains(e.target)&&!more.contains(e.target))show(false)});
  on(menu,'keydown',e=>{if(e.key==='Escape'){e.preventDefault();e.stopPropagation();show(false);more.focus()}})}
 if(chat)return d.addEventListener('close',()=>{for(const f of undo)f()},{once:true});
 // an email's thread over the compose, the compose closed till Reply
 const rich=$('#send-rich-body'),list=make('div',{id:'send-thread',class:'reply-thread'}),who=o=>{const [q]=mailPeople(o.from);return q?mailName(q)||q.addr:String(o.from||'')},
  when=o=>fmtDHM(o.occurred_at,{weekday:'short',day:'numeric',month:'short'}),
  head=o=>html`<span class="reply-who"><b>${who(o)}</b><time>${when(o)}</time></span>`,said=o=>html`<div class="email-text">${mailText(String(o.body||'').trim())}</div>`;
 const write=all=>{if(all!=null){const a=$('#send-head [data-all]');if(a){a.value=all;a.dispatchEvent(new Event('change',{bubbles:true}))}}
  d.classList.remove('mail-read');rich.focus();$('#send-editor').scrollIntoView({block:'nearest'})};
 const draw=()=>{const mails=[...box.mails||[]].sort((a,b)=>Date.parse(a.occurred_at)-Date.parse(b.occurred_at)),last=mails.pop();if(!last)return;
  setHTML(list,html`${mails.map(o=>html`<details class="reply-near"><summary>${head(o)}<span class="reply-gist">${String(o.body||'').trim().slice(0,140)}</span></summary>${said(o)}</details>`)}<div class="reply-last">${head(last)}${said(last)}</div><div class="reply-acts"><button type="button" data-reply="">${t('Reply')}</button>${s.people?.cc.length?html`<button type="button" data-reply="1">${t('Reply all')}</button>`:''}</div>`);
  if(d.classList.contains('mail-read'))d.scrollTop=d.scrollHeight};
 d.classList.add('mail-read');$('#send-dialog .send-top').before(list);undo.push(()=>list.remove());draw();
 on(list,'click',e=>{const b=e.target.closest('[data-reply]');if(b)write(b.dataset.reply)});
 const seen=new MutationObserver(draw),kept=new MutationObserver(()=>{if(rich.textContent.trim())d.classList.remove('mail-read')});  // words kept for it: the compose open
 seen.observe(box,{childList:true});kept.observe(rich,{childList:true,subtree:true,characterData:true});if(rich.textContent.trim())d.classList.remove('mail-read');
 d.addEventListener('close',()=>{seen.disconnect();kept.disconnect();for(const f of undo)f();d.classList.remove('mail-read')},{once:true})}
