// A lazy part (dashboard_parts.LAZY 'replygm', loaded with the reply window: replyReady in events-reply-chat.js): an
// email's reply window as Gmail's app has it, in the app's own fonts, colors and pills. Its look: events-reply-gmail.css.
// Reading (gmThread, from replyMail in events-reply-mail.js):
// - The subject large over the thread, whole, wrapping.
// - Each message a card. An older one folds to its sender's photo (else initials), name, day and one line of what it
//   says, and a tap opens it; the newest, the one answered and any unread one are open. A long thread shows its first,
//   "N earlier messages" and its last two.
// - An open one: its photo, name and how long ago, "to Mila, me ▾" that opens its From, To, Cc and Date, its own Reply
//   and ⋮ (Reply all, Forward), what it says (its quote behind •••), and its files as cards, a picture's with its
//   preview, each with a download.
// - Reply, Reply all and Forward in a bar at the bottom. Words kept for the reply show as a Draft card at the end.
// Writing (compose): the thread gives way to the compose, the whole screen on a phone and the pane on a computer, the
// cursor in the words. Its top: Back (the draft kept: the thread again, its Draft card at the end), the paperclip,
// Send, ⋮ (Discard draft with the rest). Its rows (gmBox, from replyBox in events-reply-box.js): From (a choice with
// several mailboxes or aliases), To with the reply mode at its start (Reply, Reply all, Forward), Cc, Bcc behind the
// chevron, chips by name (a tap shows the address), and the subject only once the chevron opens or it was changed.
// Under the words the signature Send adds, the thread quoted behind •••, and the formatting toolbar small at the
// bottom, over a phone's keyboard.
const MG_ICO={'':'M9.5 7 4.5 12l5 5M5 12h9a5.5 5.5 0 0 1 5.5 5.5V19',1:'M13 7l-5 5 5 5M8.5 12H14a5.5 5.5 0 0 1 5.5 5.5V19M8 7l-5 5 5 5',fwd:'M14.5 7l5 5-5 5M19 12h-9a5.5 5.5 0 0 0-5.5 5.5V19',d:'M12 4.5v10.5M7.5 10.5l4.5 4.5 4.5-4.5M5.5 19.5h13'};
const mgIco=k=>html`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${MG_ICO[k]}"/></svg>`;
// A small menu under button b ([[value, label]]), gone once one is picked, on a tap elsewhere or Escape; end: its right
// edge under b's
function mgMenu(b,items,pick,end){document.querySelector('.mg-menu')?.remove();const m=make('div',{class:'mg-menu',role:'menu'}),ac=new AbortController(),o={signal:ac.signal},
  shut=()=>{ac.abort();m.remove();b.ariaExpanded='false'};
 for(const [v,l] of items)m.append(make('button',{type:'button',role:'menuitem','data-v':v},l));
 b.closest('dialog').append(m);b.ariaExpanded='true';const r=b.getBoundingClientRect(),s=m.style;s.left=s.top=0;const z=m.getBoundingClientRect();
 s.left=(end?r.right-z.width:r.left)-z.left+'px';s.top=r.bottom+4-z.top+'px';m.firstChild.focus();
 m.addEventListener('click',e=>{const x=e.target.closest('[data-v]');if(x){shut();pick(x.dataset.v)}},o);
 m.addEventListener('keydown',e=>{if(e.key==='Escape'){e.preventDefault();e.stopPropagation();shut();b.focus()}},o);
 document.addEventListener('pointerdown',e=>{if(!m.contains(e.target)&&!b.contains(e.target))shut()},o)}
let gmWant;  // {id, m}: the window opening on that message writes at once, in mode m (another message's own Reply)
function gmThread(d,s,box,undo,on){const rich=$('#send-rich-body'),list=make('div',{id:'send-thread',class:'reply-thread'}),P=s.people,
  subj=String(s.subject||'').replace(/^(\s*(re|fwd?|aw|sv)\s*:\s*)+/i,''),me=new Set((s.senders||[]).map(x=>x.from.toLowerCase())),
  who=v=>{const [q]=mailPeople(v);return q?mailName(q)||q.addr:String(v||'')},node=v=>s.nodes?.[mailPeople(v)[0]?.addr.toLowerCase()],
  go=v=>{const g=node(v);return g?html`<a class="reply-person" href="${graphHash(g.node)}">${who(v)}</a>`:who(v)},
  to=o=>[...mailPeople(o.to),...mailPeople(o.cc)].map(p=>me.has(p.addr.toLowerCase())?t('me'):mailFirst(p)).join(', '),
  day=o=>{const v=new Date(o.occurred_at);return v.toDateString()===new Date().toDateString()?fmtHM(o.occurred_at):localeDate(v,DL,{day:'numeric',month:'short'})},
  ico=(k,x,label,more)=>html`<button type="button" class="mg-ico${more?' mg-dots':''}" ${more?'data-mg-more':'data-mg'}="${x}"${more?html` aria-haspopup="menu"`:''} aria-label="${label}" title="${label}">${more?'':mgIco(k)}</button>`,
  head=o=>html`${personPic({name:who(o.from),profile:{photo:node(o.from)?.pic||''}},true)}<span class="mg-id"><span class="mg-line"><b translate="no">${go(o.from)}</b><time class="mg-day">${day(o)}</time><time class="mg-ago">${ago(o.occurred_at)}</time></span><span class="reply-gist">${String(o.body||'').trim().slice(0,140)}</span>${to(o)?html`<button type="button" class="mg-to" data-mg-to aria-expanded="false" translate="no">${t('to {}',to(o))}</button>`:''}</span>${o.event_id===s.event||o.reply?[ico('',o.event_id,t('Reply')),ico('',o.event_id,t('More options'),1)]:''}`,
  meta=o=>html`<dl class="mg-meta" hidden>${[['From',o.from],['To',o.to],['Cc',o.cc]].filter(x=>x[1]).map(([k,v])=>html`<div><dt>${t(k)}</dt><dd translate="no">${mailPeople(v).map(mailFull).join(', ')||v}</dd></div>`)}<div><dt>${t('Date')}</dt><dd>${fmtDHM(o.occurred_at,{weekday:'short',day:'numeric',month:'short',year:'numeric'})}</dd></div></dl>`,
  url=(o,a)=>`api/attachment?id=&event=${encodeURIComponent(o.event_id)}&part=${encodeURIComponent(a.part)}`,
  files=o=>o.attachments?.length?html`<div class="mg-files">${o.attachments.map(a=>html`<div class="mg-file"><a href="${url(o,a)}" target="_blank" rel="noreferrer">${/^image\//.test(a.mime||'')?html`<img src="${url(o,a)}" alt="" loading="lazy">`:html`<span class="mg-doc">${CLIP}</span>`}<span class="mg-fname"><span translate="no">${a.name}</span><small>${fileSize(a.size)}</small></span></a><a class="mg-ico" href="${url(o,a)}" download="${a.name}" aria-label="${t('Download')}" title="${t('Download')}">${mgIco('d')}</a></div>`)}</div>`:'',
  said=o=>html`${meta(o)}<div class="email-text">${mailText(String(o.body||'').trim())}</div>${files(o)}`,
  near=o=>html`<details class="reply-near mg-msg"${o.event_id===s.event||o.unread?html` open`:''}><summary class="mg-top">${head(o)}</summary>${said(o)}</details>`;
 let all=0,fit;
 // keep: 1 when it opens the folded ones or comes back from the compose, where they are (not scrolled to the newest)
 const draw=keep=>{const mails=[...box.mails||[]].sort((a,b)=>Date.parse(a.occurred_at)-Date.parse(b.occurred_at)),last=mails.pop(),x=rich.textContent.trim();if(!last)return;
  const k=mails.length-3,at=mails.findIndex(o=>o.event_id===s.event),fold=!all&&k>1&&!(at>0&&at<=k)&&!mails.slice(1,k+1).some(o=>o.unread);  // never folding the answered or an unread one away
  setHTML(list,html`${subj?html`<h3 class="mg-subject" translate="no">${subj}</h3>`:''}${fold?html`${near(mails[0])}<button type="button" class="reply-fold" data-unfold><span>${t(['{} earlier message','{} earlier messages'],k)}</span></button>${mails.slice(k+1).map(near)}`:mails.map(near)}<div class="reply-last mg-msg"><div class="mg-top">${head(last)}</div>${said(last)}</div>${x?html`<button type="button" class="mg-draft" data-mg-draft><b>${t('Draft')}</b><span>${x.slice(0,140)}</span></button>`:''}<div class="reply-acts"><button type="button" data-reply="">${mgIco('')}${t('Reply')}</button>${P?.cc.length?html`<button type="button" data-reply="1">${mgIco(1)}${t('Reply all')}</button>`:''}<button type="button" data-fwd>${mgIco('fwd')}${t('Forward')}</button></div>`);
  // the newest message's top under the head, as Gmail opens a thread: again once scrolled (a phone's head is smaller
  // then: the size watch below runs after that frame's scroll), and, as long as nobody scrolled, whenever a part of the
  // window changes size after (a late font, the head): else the newest drifted a few pixels off the head
  const top=()=>d.scrollTop+=list.querySelector('.reply-last').getBoundingClientRect().top-d.querySelector('.snooze-heading').getBoundingClientRect().bottom;
  fit=keep!==1&&d.classList.contains('mail-read')&&top;fit&&fit()};
 d.classList.add('mail-read');$('#send-dialog .send-top').before(list);undo.push(()=>list.remove());draw();
 const ro=new ResizeObserver(()=>fit&&d.classList.contains('mail-read')&&fit());for(const c of d.children)ro.observe(c);undo.push(()=>ro.disconnect());
 for(const e of['wheel','keydown','pointerdown'])on(d,e,()=>fit=0);
 // the compose: Send and the toolbar at the bottom, the paperclip in the top bar beside ⋮, Back (x) back to the thread
 // (found by what they are: their classes are their own parts', events-reply-attach.js and events-reply-chat.js)
 const tools=$('#send-rich .mail-tools'),bar=make('div',{class:'mg-tools'}),[clip,cam]=['Attach a file','Take a photo'].map(k=>[...tools.children].find(b=>b.title===t(k))),x=d.querySelector('.snooze-heading>button:last-child'),was=x.ariaLabel,
  kb=d.querySelector('.snooze-heading [aria-haspopup=menu]'),menu=d.querySelector('[role=menu]'),drop=make('button',{type:'button',role:'menuitem',hidden:''},t('Discard draft'));
 // Send, named, at the start of the bottom bar (Gmail's); the paperclip (a phone's camera beside it) in the top bar before ⋮
 const send=kb?.previousElementSibling;if(send?.ariaLabel===t('Send')){send.classList.add('mg-send');send.append(make('span',{},t('Send')));bar.append(send)}
 bar.append(tools);d.append(bar);if(clip&&kb)kb.before(clip,...cam?[cam]:[]);menu?.append(drop);
 undo.push(()=>{$('#send-rich-link').before(tools);bar.remove();drop.remove();document.querySelector('.mg-menu')?.remove()});
 const compose=m=>{d.classList.remove('mail-read');if(m!=null)s.mode?.(m);fit=0;drop.hidden=false;x.ariaLabel=t('Back');d.scrollTop=0;if(m!=='fwd')rich.focus({preventScroll:true})},  // a forward's cursor in To (gmBox)
  back=()=>{d.classList.add('mail-read');drop.hidden=true;x.ariaLabel=was;draw(1);d.scrollTop=d.scrollHeight},
  reply=(id,m)=>{if(id===s.event)return compose(m);gmWant={id,m};  // another message's: its own window (in the Inbox's pane, by its address)
   if(/^#conversations\//.test(location.hash))location.hash='#conversations/'+id;else{d.addEventListener('close',()=>lazyRun('replywin',()=>openReply(id)),{once:true});d.close()}},
  stay=e=>{if(!d.classList.contains('mail-read')){e.preventDefault();e.stopPropagation();back()}},
  bare=e=>{if(!d.classList.contains('mail-read')&&e.target.closest('.snooze-heading')&&!e.target.closest('a,button'))e.stopPropagation()};  // no Conversation info from the compose's top
 on(x,'click',stay);on(d,'cancel',stay);d.addEventListener('click',bare,true);undo.push(()=>d.removeEventListener('click',bare,true));
 // Discard draft: the words and files go (nothing kept for it), the thread again
 drop.onclick=e=>{e.stopPropagation();menu.hidden=true;kb.ariaExpanded='false';for(const b of d.querySelectorAll('[data-ra-x]'))b.click();
  const none=()=>{setHTML(rich,'');rich.dispatchEvent(new Event('input'))};none();if(s.forward){s.mode('');none()}back();toast(t('Draft discarded'))};
 on(list,'click',e=>{const b=e.target.closest('button');if(!b)return;const v=b.dataset;
  if(v.unfold!=null){all=1;draw(1)}
  else if(v.mgTo!=null){e.preventDefault();const m=b.closest('.mg-msg').querySelector('.mg-meta');m.hidden=!m.hidden;b.ariaExpanded=String(!m.hidden)}
  else if(v.mg){e.preventDefault();reply(+v.mg,'')}
  else if(v.mgMore){e.preventDefault();mgMenu(b,[['1',t('Reply all')],['fwd',t('Forward')]],m=>reply(+v.mgMore,m),1)}
  else if(v.mgDraft!=null)compose()
  else if(v.reply!=null)compose(v.reply);else if(v.fwd!=null)compose('fwd')});
 // the conversation's older pages, and words kept for it (its Draft card), as they come in
 const seen=new MutationObserver(()=>draw()),kept=new MutationObserver(()=>{if(d.classList.contains('mail-read'))draw(fit?0:1)});
 seen.observe(box,{childList:true});kept.observe(rich,{childList:true,subtree:true,characterData:true});
 d.addEventListener('close',()=>{seen.disconnect();kept.disconnect();for(const f of undo)f();x.ariaLabel=was;d.classList.remove('mail-read','mg-subj')},{once:true});
 if(gmWant?.id===s.event){const m=gmWant.m;gmWant=null;compose(m)}}
// An email's rows and page in the compose (replyBox runs it): From, To with the reply mode, Cc, Bcc, the subject, the
// signature under the words and the thread quoted under it behind ••• (mailQuote). Each chip taken out with its ×, an
// address typed in added. s.mode(m) switches the mode: '' Reply, '1' Reply all, 'fwd' Forward (replyAttach's
// forwardTo; back from it, the reply's people, subject and quote again).
function gmBox(d,s,box,head,rich,put,on){const P=s.people,subject=$('#send-subject'),S=subject.value,sig=make('p',{class:'reply-sig'}),from=s.senders||[];put(sig,rich);
 const fold=make('button',{type:'button',class:'mail-more','aria-expanded':'false','aria-label':t('Show quoted text'),title:t('Show quoted text')},'•••');
 fold.onclick=()=>{fold.ariaExpanded=String(d.classList.toggle('quote-open'));$('#send-editor').dispatchEvent(new Event('scroll'))};put(fold,box,'before');
 // From: the address the message came to when it is one of the owner's (as Gmail answers from it), else the mailbox's
 const pickFrom=i=>{const x=from[i];if(x){s.from=x.from;s.account=x.account_id}sig.textContent=s.signatures?.[s.account]||t('+ your signature')},
  m0=box.mails?.find(o=>o.event_id===s.event),came=mailPeople([m0?.from,m0?.to,m0?.cc].join(',')).map(p=>p.addr.toLowerCase());
 pickFrom(came.includes(from[0]?.from.toLowerCase())?0:Math.max(0,from.findIndex(x=>x.account_id===from[0].account_id&&came.includes(x.from.toLowerCase()))));
 d.addEventListener('close',()=>d.classList.remove('mg-subj'),{once:true});
 if(!P)return;
 const p={to:[...P.to],cc:P.all?[...P.cc]:[],bcc:[]},name={to:'To',cc:'Cc',bcc:'Bcc'},mode=()=>s.forward?'fwd':P.cc.length&&P.cc.every(x=>p.cc.includes(x))?1:'';let more=false;
 // A bare address borrows the name the thread's own headers give it.
 const known=new Map(mailPeople([s.who,...(box.mails||[]).flatMap(o=>[o.from,o.to,o.cc])].join(',')).filter(mailName).map(q=>[q.addr.toLowerCase(),mailName(q)])),
  chip=(x,i)=>{const [q]=mailPeople(x),n=q&&(mailName(q)||known.get(q.addr.toLowerCase()));return html`<span class="to-chip"><button type="button" class="mg-chip" data-chip title="${q?mailFull(q):x}" translate="no"><span>${n||q?.addr||x}</span><span>${q?.addr||x}</span></button><button type="button" data-rm="${i}" aria-label="${t('Remove {}',x)}">×</button></span>`};
 const row=f=>html`<div class="reply-to" data-f="${f}"><dt>${f==='to'?html`<button type="button" class="mg-mode" data-mode aria-haspopup="menu" aria-label="${t('Reply mode')}" title="${t('Reply mode')}">${mgIco(mode())}</button>`:t(name[f])}</dt><dd>${p[f].map(chip)}<input data-add type="email" multiple autocomplete="email" aria-label="${t(name[f])}">${f==='to'?html`<button type="button" class="reply-more" data-more aria-expanded="${String(more)}" aria-label="${t('Cc and Bcc')}" title="${t('Cc and Bcc')}"></button>`:''}</dd></div>`;
 const shown=()=>d.classList.toggle('mg-subj',more||subject.value!==S);
 const draw=focus=>{setHTML(head,html`<div><dt>${t('From')}</dt><dd translate="no">${from.length>1?html`<select class="mg-from" data-from aria-label="${t('From')}">${from.map((x,i)=>html`<option value="${i}"${x.from===s.from?html` selected`:''}>${x.from}</option>`)}</select>`:s.from}</dd></div>${row('to')}${p.cc.length||more?row('cc'):''}${more?row('bcc'):''}`);
  shown();if(focus)head.querySelector(`[data-f="${focus}"] [data-add]`)?.focus({preventScroll:true})};
 const add=x=>{const f=x.closest('[data-f]').dataset.f,got=mailPeople(x.value).map(mailFull);if(!x.value.trim())return;
  x.classList.toggle('bad',!got.length);if(!got.length)return;p[f]=[...new Set([...p[f],...got])];draw(f)};
 const pick=m=>{if(m==='fwd'){s.forwardTo?.();more=false;return draw('to')}
  if(s.forward){s.unforward?.();s.people=P;p.to=[...P.to];subject.value=S;setHTML(box,mailQuote([...box.mails].reverse()))}
  p.cc=m==='1'?[...new Set([...p.cc,...P.cc])]:p.cc.filter(x=>!P.cc.includes(x));draw()};
 s.mode=pick;sendHeader=draw;draw();s.sendTo=()=>{for(const x of head.querySelectorAll('[data-add]'))add(x);return {...p,account_id:s.account}};
 on(head,'click',e=>{const b=e.target.closest('button');if(!b)return;const f=b.closest('[data-f]')?.dataset.f;
  if(b.dataset.rm!=null){p[f].splice(+b.dataset.rm,1);draw(f)}else if(b.dataset.more!=null){more=!more;draw()}
  else if(b.dataset.chip!=null)b.parentNode.classList.toggle('mg-addr');
  else if(b.dataset.mode!=null)mgMenu(b,[['',t('Reply')],...P.cc.length?[['1',t('Reply all')]]:[],['fwd',t('Forward')]],pick)});
 on(head,'change',e=>{if(e.target.dataset.from!=null)pickFrom(+e.target.value)});on(subject,'input',shown);
 on(head,'keydown',e=>{const x=e.target;if(x.dataset?.add==null)return;
  if((e.key==='Enter'||e.key===',')&&x.value.trim()){e.preventDefault();add(x)}else if(e.key==='Backspace'&&!x.value){const f=x.closest('[data-f]').dataset.f;if(p[f].length){p[f].pop();draw(f)}}});
 on(head,'focusout',e=>{if(e.target.dataset?.add!=null&&!head.contains(e.relatedTarget))add(e.target)})}
