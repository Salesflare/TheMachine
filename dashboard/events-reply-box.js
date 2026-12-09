// A lazy part (dashboard_parts.LAZY 'replybox'): the reply window's box as a messaging app or a mail app has it
// (replyContext in events-reply-context.js loads it), all of it undone as the window closes, so a to-do's send window
// looks as before (events-reply-box.css).
// - A chat's: a rounded field under its thread, "Message" in it (Slack's "Message <name>"), Send beside it, on
//   once something is typed; Enter sends where there is a keyboard (Shift+Enter: a new line), a phone's Enter is a new line.
// - An email's: From, To as chips with Reply or Reply all, a chevron for Cc and Bcc (open when the reply starts with a
//   Cc), each chip taken out with its ×, an address typed in added; then a page with no frame, "Compose email" in it,
//   the signature under it, and the thread quoted under that behind ••• (mailQuote); Send in the head.
// - What's typed stays, sealed in this browser as every unsent message is (todos-kept.js), a chat's per chat, an
//   email's per message, till it's sent; it comes back when Reply opens there again.
function replyBox(d,chat,key,box){const s=sendDraft,text=$('#send-body'),said=$('#send-body-label').firstChild,was=said.nodeValue,rich=$('#send-rich-body'),head=$('#send-head'),undo=[],
  on=(el,ev,fn)=>{el.addEventListener(ev,fn);undo.push(()=>el.removeEventListener(ev,fn))},
  put=(el,where,how='after')=>{where[how](el);undo.push(()=>el.remove())},
  blank=()=>rich.classList.toggle('reply-blank',!rich.textContent.trim()&&!rich.querySelector('img,li')),watch=new MutationObserver(blank);
 said.nodeValue='';text.placeholder=s.kind==='slack'&&s.who?t('Message {}',s.who):t('Message');text.setAttribute('aria-label',t('Message'));
 rich.dataset.hint=t('Compose email');blank();watch.observe(rich,{childList:true,subtree:true,characterData:true});d.classList.add(chat?'reply-chat':'reply-mail');lazyRun('pushed',()=>pushed(d,1));
 // Send
 const go=make('button',{type:'button',class:'reply-go','aria-label':t('Send'),title:t('Send')}),send=()=>$('#send-confirm').click();
 setHTML(go,html`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3.5 11.6 20 4l-6.2 16.5-2.6-6.8z"/><path d="m11.2 13.7 8.8-9.7"/></svg>`);go.onclick=send;
 const ready=()=>{go.disabled=chat&&!text.value.trim()};
 if(chat){put(go,$('#send-body-label'));on(text,'input',ready);ready();
  on(text,'keydown',e=>{if(e.key==='Enter'&&!e.shiftKey&&!e.isComposing&&matchMedia('(pointer:fine)').matches){e.preventDefault();if(text.value.trim())send()}})}
 else{put(go,$('#send-dialog .snooze-heading button'),'before');
  put(make('p',{class:'reply-sig'},t('+ your signature')),rich);
  // the thread quoted under it, behind •••
  const fold=make('button',{type:'button',class:'mail-more','aria-expanded':'false','aria-label':t('Show quoted text'),title:t('Show quoted text')},'•••');
  fold.onclick=()=>{fold.ariaExpanded=String(d.classList.toggle('quote-open'));$('#send-editor').dispatchEvent(new Event('scroll'))};put(fold,box,'before')}
 // To, Cc and Bcc as chips
 const p={to:[...s.people?.to||[]],cc:s.people?.all?[...s.people.cc]:[],bcc:[]},name={to:'To',cc:'Cc',bcc:'Bcc'};let more=p.cc.length>0;
 const chip=(x,i)=>{const [q]=mailPeople(x);return html`<span class="to-chip" title="${q?mailFull(q):x}">${q?mailName(q)||q.addr:x}<button type="button" data-rm="${i}" aria-label="${t('Remove {}',x)}">×</button></span>`};
 const row=f=>html`<div class="reply-to" data-f="${f}"><dt>${t(name[f])}</dt><dd>${f==='to'&&s.people.cc.length?html`<select data-all aria-label="${t('Reply all')}"><option value="">${t('Reply')}</option><option value="1">${t('Reply all')}</option></select>`:''}${p[f].map(chip)}<input data-add type="email" multiple autocomplete="email" aria-label="${t(name[f])}">${f==='to'?html`<button type="button" class="reply-more" data-more aria-expanded="${String(more)}" aria-label="${t('Cc and Bcc')}" title="${t('Cc and Bcc')}"></button>`:''}</dd></div>`;
 const draw=focus=>{setHTML(head,html`<div><dt>${t('From')}</dt><dd>${s.from}</dd></div>${row('to')}${more?[row('cc'),row('bcc')]:''}`);
  const all=head.querySelector('[data-all]');if(all)all.value=s.people.cc.every(x=>p.cc.includes(x))?'1':'';if(focus)head.querySelector(`[data-f="${focus}"] [data-add]`)?.focus()};
 const add=x=>{const f=x.closest('[data-f]').dataset.f,got=mailPeople(x.value).map(mailFull);if(!x.value.trim())return;
  x.classList.toggle('bad',!got.length);if(!got.length)return;p[f]=[...new Set([...p[f],...got])];draw(f)};
 if(!chat&&s.people){sendHeader=draw;draw();s.sendTo=()=>{for(const x of head.querySelectorAll('[data-add]'))add(x);return p};
  on(head,'click',e=>{const b=e.target.closest('button');if(!b)return;const f=b.closest('[data-f]')?.dataset.f;
   if(b.dataset.rm!=null){p[f].splice(+b.dataset.rm,1);draw(f)}else if(b.dataset.more!=null){more=!more;draw()}});
  on(head,'change',e=>{if(e.target.dataset.all==null)return;const all=s.people.cc;p.cc=e.target.value?[...new Set([...p.cc,...all])]:p.cc.filter(x=>!all.includes(x));more||=p.cc.length>0;draw()});
  on(head,'keydown',e=>{const x=e.target;if(x.dataset?.add==null)return;
   if((e.key==='Enter'||e.key===',')&&x.value.trim()){e.preventDefault();add(x)}else if(e.key==='Backspace'&&!x.value){const f=x.closest('[data-f]').dataset.f;if(p[f].length){p[f].pop();draw(f)}}});
  on(head,'focusout',e=>{if(e.target.dataset?.add!=null&&!head.contains(e.relatedTarget))add(e.target)})}
 // kept till it's sent
 const go0=s.go;s.go=async(...a)=>{await go0(...a);if(!d.open)self.ktWrite?.(key,()=>null)};
 lazyRun('kept',()=>ktReady.then(()=>{if(!d.open||sendDraft!==s)return;const e=ktGet(key);
  if(e?.v&&!(chat?text.value:rich.textContent).trim()){if(chat){text.value=e.v.b;text.dispatchEvent(new Event('input'))}else mailLoad(e.v.b,false)}
  const keep=()=>{if(sendDraft!==s)return;const b=chat?text.value:mailBody(mailModel(rich));ktWrite(key,()=>b.trim()?{k:key,id:'reply',rev:'',at:Date.now(),by:ktTab,open:false,v:{b},o:[]}:null)};
  on(text,'input',keep);on(rich,'input',keep)}));
 lazyRun('replymore',()=>{if(d.open&&sendDraft===s)replyMore(d,chat,box,go)});  // its title, Draft it for me, Send later, an email's thread (events-reply-more.js)
 d.addEventListener('close',()=>{watch.disconnect();for(const f of undo)f();said.nodeValue=was;text.placeholder='';text.removeAttribute('aria-label');rich.classList.remove('reply-blank');
  d.classList.remove('reply-chat','reply-mail','quote-open')},{once:true})}
// An email's thread under the reply, newest first, each older one inside the one after it, as a mail app quotes them
const mailQuote=([o,...rest])=>o?html`<div class="mail-quote"><p class="mail-wrote">${t('On {}, {} wrote:',fmtDHM(o.occurred_at,{weekday:'short',day:'numeric',month:'short',year:'numeric'}),mailPeople(o.from).map(mailFull).join(', ')||sender(o.from))}</p><blockquote>${mailText(String(o.body||'').trim())}${mailQuote(rest)}</blockquote></div>`:'';
