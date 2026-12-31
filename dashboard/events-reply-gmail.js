// A lazy part (dashboard_parts.LAZY 'replygm', loaded with the reply window: replyReady in events-reply-chat.js): an
// email's reply window as Gmail's app has it, in the app's own fonts, colors and pills. Its look: events-reply-gmail.css.
// Reading (gmThread, from replyMail in events-reply-mail.js):
// - The subject large over the thread, whole, wrapping.
// - Each message a card. An older one folds to its sender's photo (else initials), name, one line of what it says and
//   its date (one line on a computer, two on a phone), and a tap opens it; the newest, the one answered and any unread
//   one are open. A long thread shows its first, "N more messages" and its last two. A computer's thread keeps a
//   readable width.
// - An open one: its photo, name (a computer's: the address muted by it, the date and how long ago at the right; a
//   phone's: how long ago by the name), "to Mila, me ▾" that opens its From, To, Cc and Date, its own Reply and ⋮
//   (Reply all, Forward), what it says (its quote behind •••), and its files as cards, a picture's with its preview,
//   each with a download.
// - Reply, Reply all and Forward in a bar at the bottom. Words kept for the reply show as a Draft card at the end.
// Writing: gmCompose and gmBox (events-reply-inline.js), a card under the thread on a computer, the whole screen on a
// phone.
const MG_ICO={'':'M9.5 7 4.5 12l5 5M5 12h9a5.5 5.5 0 0 1 5.5 5.5V19',1:'M13 7l-5 5 5 5M8.5 12H14a5.5 5.5 0 0 1 5.5 5.5V19M8 7l-5 5 5 5',fwd:'M14.5 7l5 5-5 5M19 12h-9a5.5 5.5 0 0 0-5.5 5.5V19',d:'M12 4.5v10.5M7.5 10.5l4.5 4.5 4.5-4.5M5.5 19.5h13',x:'M4.5 7h15M9.5 7V4.5h5V7M6.5 7l1 12.5h9l1-12.5M10 10.5v6M14 10.5v6'};
const mgIco=k=>html`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${MG_ICO[k]}"/></svg>`;
// a round icon button named l (the card's trash, events-reply-inline.js)
const mgIcoBtn=(k,l)=>{const b=make('button',{type:'button',class:'mg-ico','aria-label':l,title:l});setHTML(b,mgIco(k));return b};
// A small menu under button b ([[value, label]]), gone once one is picked, on a tap elsewhere or Escape; end: its right
// edge under b's
const mgMenuOff=()=>document.querySelector('.mg-menu')?.remove();
function mgMenu(b,items,pick,end){mgMenuOff();const m=make('div',{class:'mg-menu',role:'menu'}),ac=new AbortController(),o={signal:ac.signal},
  shut=()=>{ac.abort();m.remove();b.ariaExpanded='false'};
 for(const [v,l] of items)m.append(make('button',{type:'button',role:'menuitem','data-v':v},l));
 b.closest('dialog').append(m);b.ariaExpanded='true';const r=b.getBoundingClientRect(),s=m.style;s.left=s.top=0;const z=m.getBoundingClientRect();
 s.left=(end?r.right-z.width:r.left)-z.left+'px';s.top=r.bottom+4-z.top+'px';m.firstChild.focus();
 m.addEventListener('click',e=>{const x=e.target.closest('[data-v]');if(x){shut();pick(x.dataset.v)}},o);
 m.addEventListener('keydown',e=>{if(e.key==='Escape'){e.preventDefault();e.stopPropagation();shut();b.focus()}},o);
 document.addEventListener('pointerdown',e=>{if(!m.contains(e.target)&&!b.contains(e.target))shut()},o)}
// {id, m}: the window opening on that message writes at once, in mode m (another message's own Reply)
let gmWant;
function gmThread(d,s,box,undo,on){const rich=$('#send-rich-body'),list=make('div',{id:'send-thread',class:'reply-thread'}),P=s.people,
  subj=String(s.subject||'').replace(/^(\s*(re|fwd?|aw|sv)\s*:\s*)+/i,''),me=new Set((s.senders||[]).map(x=>x.from.toLowerCase())),
  to=o=>mailPeople([o.to,o.cc].join()).map(p=>me.has(p.addr.toLowerCase())?t('me'):mailFirst(p)).join(', '),
  ico=(k,x,label,more)=>html`<button type="button" class="mg-ico${more?' mg-dots':''}" ${more?'data-mg-more':'data-mg'}="${x}"${more?html` aria-haspopup="menu"`:''} aria-label="${label}" title="${label}">${more?'':mgIco(k)}</button>`,
  // a computer's: the address muted by the name, the date and how long ago at the right; a phone's: how long ago by the name
  head=o=>{const [p]=mailPeople(o.from),key=p?.addr.toLowerCase(),n=p&&mailName(p),who=n||p?.addr||String(o.from||''),own=!p&&who==='You',name=own?t('You'):who,recipients=to(o);return html`${own?mePic(s):personPic({name:who,profile:{photo:(o.people?.[key]||s.nodes?.[key])?.pic}},true)}<span class="mg-id"><span class="mg-line"><b title="${name}" translate="no">${p?convMail(o,p,who,s.nodes,'reply-person'):name}</b><span class="mg-mail" translate="no">${n?p.addr:''}</span><time class="mg-ago">${ago(o.occurred_at)}</time></span><span class="reply-gist" data-gist></span>${recipients?html`<button type="button" class="mg-to" data-mg-to aria-expanded="false" translate="no">${t('to {}',recipients)}</button>`:''}</span><time class="mg-when">${fmtDHM(o.occurred_at,{weekday:'short',day:'numeric',month:'short'})}<span> (${ago(o.occurred_at)})</span></time>${o.event_id===s.event||o.reply?[ico('',o.event_id,t('Reply')),ico('',o.event_id,t('More options'),1)]:''}`},
  meta=o=>html`<dl class="mg-meta" hidden>${[['From',o.from],['To',o.to],['Cc',o.cc]].filter(x=>x[1]).map(([k,v])=>{const p=mailPeople(v);return html`<div><dt>${t(k)}</dt><dd translate="no">${p.length?convMailList(o,p,mailFull,s.nodes):v}</dd></div>`})}<div><dt>${t('Date')}</dt><dd>${fmtDHM(o.occurred_at,{weekday:'short',day:'numeric',month:'short',year:'numeric'})}</dd></div></dl>`,
  url=(o,a)=>`api/attachment?id=&event=${encodeURIComponent(o.event_id)}&part=${encodeURIComponent(a.part)}`,
  files=o=>o.attachments?.length?html`<div class="mg-files">${o.attachments.map(a=>html`<div class="mg-file"><a href="${url(o,a)}" target="_blank" rel="noreferrer">${/^image\//.test(a.mime||'')?html`<img src="${url(o,a)}" alt="" loading="lazy">`:html`<span class="mg-doc">${CLIP}</span>`}<span class="mg-fname"><span translate="no">${a.name}</span><small>${fileSize(a.size)}</small></span></a><a class="mg-ico" href="${url(o,a)}" download="${a.name}" aria-label="${t('Download')}" title="${t('Download')}">${mgIco('d')}</a></div>`)}</div>`:'',
  // the files of an email the thread wasn't opened on come with its HTML (App.email_view)
  got=(o,v)=>{if(!o.attachments?.length&&v.attachments?.length){o.attachments=v.attachments;const x=make('div');setHTML(x,files(o));list.querySelector(`[data-ev="${o.event_id}"]`).parentElement.append(x.firstChild)}},
  said=o=>(o.got=v=>got(o,v),html`${meta(o)}<div class="email-body" data-ev="${o.event_id}"></div>${self.rxRender?.(o)||''}${files(o)}`),
  near=o=>html`<details class="reply-near mg-msg" data-rx-wrap${o.event_id===s.event||o.unread?html` open`:''}><summary class="mg-top">${head(o)}</summary>${said(o)}</details>`;
 let all=0,fit,kept;
 // keep: 1 when it opens the folded ones or comes back from the compose, where they are (not scrolled to the newest)
 const draw=keep=>{const mails=[...box.mails||[]].sort((a,b)=>Date.parse(a.occurred_at)-Date.parse(b.occurred_at)),last=mails.pop(),x=rich.textContent.trim();if(!last)return;
  // words kept on another message of the thread (a newer one came in since): their Draft card opens them there, to who they were for
  const other=x?0:[last,...[...mails].reverse()].find(o=>o.event_id!==s.event&&kept?.('event='+o.event_id)?.v),words=x||other&&kept('event='+other.event_id).v.b.trim();
  // never folding the answered or an unread one away
  const k=mails.length-3,at=mails.findIndex(o=>o.event_id===s.event),fold=!all&&k>1&&!(at>0&&at<=k)&&!mails.slice(1,k+1).some(o=>o.unread);
  setHTML(list,html`${subj?html`<h3 class="mg-subject" translate="no">${subj}</h3>`:''}${fold?html`${near(mails[0])}<button type="button" class="reply-fold" data-unfold><span>${t(['{} more message','{} more messages'],k)}</span></button>${mails.slice(k+1).map(near)}`:mails.map(near)}<div class="reply-last mg-msg" data-rx-wrap><div class="mg-top">${head(last)}</div>${said(last)}</div>${words?html`<button type="button" class="mg-draft" data-mg-draft="${other?other.event_id:''}"><b>${t('Draft')}</b><span>${words.slice(0,140)}</span></button>`:''}<div class="reply-acts"><button type="button" data-reply="">${mgIco('')}${t('Reply')}</button>${P?.cc.length?html`<button type="button" data-reply="1">${mgIco(1)}${t('Reply all')}</button>`:''}<button type="button" data-fwd>${mgIco('fwd')}${t('Forward')}</button></div>`);mailBodies(list,box.mails);
  // the newest message's top under the head, as Gmail opens a thread: again once scrolled (a phone's head is smaller
  // then: the size watch below runs after that frame's scroll), and, as long as nobody scrolled, whenever a part of the
  // window changes size after (a late font, the head): else the newest drifted a few pixels off the head
  // (+1: its rule under the head's). Opened from a link to one mail (Admin's bill, a search): that mail's, not the newest's
  const top=()=>{const msg=(d.ibJump||!d.todo&&!d.ibHome)&&list.querySelector(`[data-ev="${s.event}"]`)?.parentElement||list.querySelector('.reply-last');
   for(const _ of'12')d.scrollTop+=msg.getBoundingClientRect().top-d.querySelector('.snooze-heading').getBoundingClientRect().bottom+1};  // twice: the head itself moves up with the first
  fit=keep!==1&&d.classList.contains('mail-read')&&top;fit&&fit()};
 d.classList.add('mail-read');$('#send-dialog .send-top').before(list);d.classList.add('gm-on');undo.push(()=>{list.remove();d.classList.remove('gm-on')});draw();
 const ro=new ResizeObserver(()=>fit&&d.classList.contains('mail-read')&&fit());for(const c of d.children)ro.observe(c);undo.push(()=>ro.disconnect());
 for(const e of['wheel','keydown','pointerdown'])on(d,e,()=>fit=0);
 // over the words where the thread isn't in view (a phone's, a popped out one): the subject and a line of the message
 // it answers, which a tap opens, as a folded message in the thread
 const answered=(box.mails||[]).find(o=>o.event_id===s.event);
 if(answered){const re=make('details',{class:'mg-re'});setHTML(re,html`<summary>${subj?html`<b translate="no">${subj}</b>`:''}<span class="reply-gist" data-gist></span></summary><div class="email-body" data-ev="${answered.event_id}"></div>`);
  $('#send-dialog .send-top').append(re);mailBodies(re,[answered]);undo.push(()=>re.remove())}
 // the compose (gmCompose, events-reply-inline.js): a card under the thread on a computer, the whole pane on a phone
 const c=gmCompose(d,s,list,draw,()=>fit=0,b=>d.classList.toggle('mail-read',b),undo,on),compose=c.go,
  // another message's: its own window (in the Inbox's pane, by its address)
  reply=(id,m)=>{if(id===s.event)return compose(m);gmWant={id,m};
   if(/^#conversations\//.test(location.hash))location.hash='#conversations/'+id;else{const todo=d.todo;d.addEventListener('close',()=>lazyRun('replywin',()=>openReply(id,0,0,todo)),{once:true});d.close()}};
 on(list,'click',e=>{const b=e.target.closest('button');if(!b)return;const v=b.dataset;
  if(v.unfold!=null){all=1;draw(1)}
  else if(v.mgTo!=null){e.preventDefault();const m=b.closest('.mg-msg').querySelector('.mg-meta');m.hidden=!m.hidden;b.ariaExpanded=String(!m.hidden)}
  else if(v.mg){e.preventDefault();reply(+v.mg,'')}
  else if(v.mgMore){e.preventDefault();mgMenu(b,[['1',t('Reply all')],['fwd',t('Forward')]],m=>reply(+v.mgMore,m),1)}
  else if(v.mgDraft!=null)v.mgDraft?reply(+v.mgDraft):compose()
  else if(v.reply!=null)compose(v.reply);else if(v.fwd!=null)compose('fwd')});
 undo.push(convMailState(d,list,'.mg-msg','.mg-to'));
 // the conversation's older pages, and words kept for it (its Draft card), as they come in
 const seen=new MutationObserver(()=>draw()),typed=new MutationObserver(()=>{if(c.reading())draw(fit?0:1)});
 seen.observe(box,{childList:true});typed.observe(rich,{childList:true,subtree:true,characterData:true});
 d.addEventListener('close',()=>{seen.disconnect();typed.disconnect();for(const f of undo)f();d.classList.remove('mail-read')},{once:true});
 lazyRun('kept',()=>ktReady.then(()=>{kept=ktGet;if(list.isConnected&&c.reading()&&ktList.length)draw(fit?0:1)}));
 convRestore(d,s.event,()=>fit=0);if(gmWant?.id===s.event){const m=gmWant.m;gmWant=null;compose(m)}}
