// A lazy part (dashboard_parts.LAZY 'replybox'): the reply window's box as a messaging app or a mail app has it
// (replyContext in events-reply-context.js loads it), all of it undone as the window closes, so a to-do's send window
// looks as before (events-reply-box.css).
// - A chat's: a rounded field under its thread, "Message" in it (Slack's "Message <name>"), Send beside it, on
//   once something is typed; Enter sends where there is a keyboard (Shift+Enter: a new line), a phone's Enter is a new line.
// - An email's: Send in the head, a page with no frame, "Compose email" in it; its rows (From, To with the reply mode,
//   Cc, Bcc), signature and quoted thread are gmBox's (events-reply-inline.js).
// - What's typed stays, sealed in this browser (todos-kept.js), per conversation or message (a forward's apart: s.key),
//   never per name (two chats can share one: replyOld), till it's sent; Reply there brings it back.
function replyBox(d,chat,box){const s=sendDraft,text=$('#send-body'),said=$('#send-body-label').firstChild,was=said.nodeValue,rich=$('#send-rich-body'),head=$('#send-head'),undo=[],
  on=(el,ev,fn)=>{el.addEventListener(ev,fn);undo.push(()=>el.removeEventListener(ev,fn))},
  put=(el,where,how='after')=>{where[how](el);undo.push(()=>el.remove())},
  blank=()=>rich.classList.toggle('reply-blank',!rich.textContent.trim()&&!rich.querySelector('img,li')),watch=new MutationObserver(blank);
 said.nodeValue='';text.placeholder=s.kind==='slack'&&s.who?t('Message {}',s.who):t('Message');text.setAttribute('aria-label',t('Message'));
 rich.dataset.hint=t('Compose email');blank();watch.observe(rich,{childList:true,subtree:true,characterData:true});d.classList.add(chat?'reply-chat':'reply-mail');lazyRun('pushed',()=>pushed(d,1));
 // Send
 const go=s.button=make('button',{type:'button',class:'reply-go','aria-label':t('Send'),title:t('Send')}),send=()=>$('#send-confirm').click();
 // Slack's says where it goes (events-reply-slack.js)
 if(s.kind==='slack')slackReplyBox(d,s,box,go);
 setHTML(go,html`<svg viewBox="-.25 .25 24 24" aria-hidden="true"><path d="M3.5 11.6 20 4l-6.2 16.5-2.6-6.8z"/><path d="m11.2 13.7 8.8-9.7"/></svg>`);go.onclick=send;
 const ready=()=>{go.disabled=chat&&!text.value.trim()};
 if(chat){put(go,$('#send-body-label'));on(text,'input',ready);ready();
  if(!s.slack)on(text,'keydown',e=>{if(e.key==='Enter'&&!e.shiftKey&&!e.isComposing&&matchMedia('(pointer:fine)').matches){e.preventDefault();if(text.value.trim())send()}})}
 else{put(go,$('#send-dialog .snooze-heading button'),'before');gmBox(d,s,box,head,rich,put,on)}
 // kept till it's sent
 lazyRun('kept',()=>ktReady.then(()=>chat&&replyOld(s)).then(()=>{if(!d.open||sendDraft!==s)return;const e=ktGet(s.key);
  if(e?.v&&!box.pend.some(p=>p.body===e.v.b&&Date.parse(p.occurred_at)>=e.at)&&!(chat?text.value:rich.textContent).trim()){if(chat){text.value=e.v.b;text.dispatchEvent(new Event('input'))}else{s.putRows?.(e.v.r);mailLoad(e.v.b,false)}}
  const keep=e=>{if(e.detail!=='reply-send'&&sendDraft===s)replyKeep(s.key,chat?text.value:mailBody(mailModel(rich)),0,s.rows?.())};
  s.rowsKept=()=>rich.textContent.trim()&&keep({});
  on(text,'input',keep);on(rich,'input',keep)}));
 // its title, Draft it for me, Send later, an email's thread (events-reply-more.js)
 lazyRun('replymore',()=>{if(d.open&&sendDraft===s)replyMore(d,chat,box,go)});
 d.addEventListener('close',()=>{watch.disconnect();for(const f of undo)f();said.nodeValue=was;text.placeholder='';text.removeAttribute('aria-label');rich.classList.remove('reply-blank');
  d.classList.remove('reply-chat','reply-mail','quote-open')},{once:true})}
// An email's thread under the reply, newest first, each older one inside the one after it, as a mail app quotes them
const mailQuote=([o,...rest])=>o?html`<div class="mail-quote" data-quote data-rx-wrap><p class="mail-wrote">${t('On {}, {} wrote:',fmtDHM(o.occurred_at,{weekday:'short',day:'numeric',month:'short',year:'numeric'}),mailPeople(o.from).map(mailFull).join(', ')||sender(o.from))}</p><blockquote>${mailText(String(o.body||'').trim())}${mailQuote(rest)}</blockquote>${self.rxRender?.(o)||''}</div>`:'';
