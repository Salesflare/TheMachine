// A lazy part (dashboard_parts.LAZY 'replymail'): an email's reply window as a mail app's, past its box (replyMore runs
// it, events-reply-more.js), all of it undone as the window closes (events-reply-mail.css).
// - Its head as a chat's (replyChat): the person's photo (else their initials) with the mail mark on it, the subject,
//   and under it "Email · who", or "Email · 3 people" with more than one: then the subject's initials (no subject:
//   their first names, "Mila, Theo, Ann", as a group chat's: message_reply's group), never one person's photo or
//   name alone (message_reply sends no photo for a group).
// - Its thread over the compose, as Gmail's: the newest open with Reply, Reply all, Forward under it, the older ones
//   folded; a long one shows its first, "26 earlier messages" that opens the ones in between, and its last two. The
//   compose opens under the thread when one is pressed, or at once when words were kept for it. It opens with the
//   newest message's top at the top, as Gmail's.
// - A sender in the thread opens their Graph page when the Graph has their address (s.nodes: message_reply; it opens
//   as events-pushed.js has it); someone it doesn't know yet shows without a link. A tap anywhere on its head opens
//   Conversation info (events-reply-info.js).
// - Each message's body as the viewer draws it (mailBodies, events-email-frame.js): an HTML mail as its sender drew it,
//   a text one as text, and a folded one's line its words, never tags.
// Its look: events-reply-mail.css.
function replyMail(d,s,box,undo,on){const h=$('#send-title'),title=h.textContent,
  who=o=>{const [q]=mailPeople(o);return q?mailName(q)||q.addr:String(o||'')},
  g=s.group,x=g&&!s.subject?g.join(', '):title,
  go=(o,x,g=s.nodes?.[mailPeople(o)[0]?.addr.toLowerCase()])=>g?html`<a class="reply-person" href="${graphHash(g.node)}">${x}</a>`:x;
 replyHead(h,s,g?x:who(s.who),x,html`${t('Email')} · ${g?t(['{} person','{} people'],g.length):who(s.who)}`);undo.push(()=>h.textContent=title);
 const rich=$('#send-rich-body'),list=make('div',{id:'send-thread',class:'reply-thread'}),
  when=o=>fmtDHM(o.occurred_at,{weekday:'short',day:'numeric',month:'short'}),
  head=o=>html`<span class="reply-who"><b>${go(o.from,who(o.from))}</b><time>${when(o)}</time></span>`,said=o=>html`<div class="email-body" data-ev="${o.event_id}"></div>`,
  near=o=>html`<details class="reply-near"${o.event_id===s.event?html` open`:''}><summary>${head(o)}<span class="reply-gist"></span></summary>${said(o)}</details>`;
 let all=0,fit;
 const write=x=>{if(x!=null){const a=$('#send-head [data-all]');if(a){a.value=x;a.dispatchEvent(new Event('change',{bubbles:true}))}}
  d.classList.remove('mail-read');rich.focus();$('#send-editor').scrollIntoView({block:'nearest'})};
 // keep: 1 when it opens the folded ones, where they are (not scrolled to the newest)
 const draw=keep=>{const mails=[...box.mails||[]].sort((a,b)=>Date.parse(a.occurred_at)-Date.parse(b.occurred_at)),last=mails.pop();if(!last)return;
  const k=mails.length-3,at=mails.findIndex(o=>o.event_id===s.event),fold=!all&&k>1&&!(at>0&&at<=k);
  setHTML(list,html`${fold?html`${near(mails[0])}<button type="button" class="reply-fold" data-unfold><span>${t(['{} earlier message','{} earlier messages'],k)}</span></button>${mails.slice(k+1).map(near)}`:mails.map(near)}<div class="reply-last">${head(last)}${said(last)}</div><div class="reply-acts"><button type="button" data-reply="">${t('Reply')}</button>${s.people?.cc.length?html`<button type="button" data-reply="1">${t('Reply all')}</button>`:''}<button type="button" data-fwd>${t('Forward')}</button></div>`);mailBodies(list,box.mails);
  // again once scrolled (a phone's head is smaller then: the window's size watch below runs after that frame's scroll),
  // and, as long as nobody scrolled, whenever a part of the window changes size after (a late font, the head, the
  // compose under it): else the newest drifted a few pixels off the head
  const top=()=>d.scrollTop+=list.querySelector('.reply-last').getBoundingClientRect().top-d.querySelector('.snooze-heading').getBoundingClientRect().bottom;
  fit=keep!==1&&d.classList.contains('mail-read')&&top;fit&&fit()};
 d.classList.add('mail-read');$('#send-dialog .send-top').before(list);undo.push(()=>list.remove());draw();
 const ro=new ResizeObserver(()=>fit&&d.classList.contains('mail-read')&&fit());for(const c of d.children)ro.observe(c);undo.push(()=>ro.disconnect());
 for(const e of['wheel','keydown','pointerdown'])on(d,e,()=>fit=0);
 on(list,'click',e=>{if(e.target.closest('[data-unfold]')){all=1;draw(1);return}
  const b=e.target.closest('[data-reply],[data-fwd]');if(!b)return;write(b.dataset.reply);if(b.dataset.fwd!=null)s.forwardTo?.()});
 const seen=new MutationObserver(()=>draw()),kept=new MutationObserver(()=>{if(rich.textContent.trim())d.classList.remove('mail-read')});  // words kept for it: the compose open
 seen.observe(box,{childList:true});kept.observe(rich,{childList:true,subtree:true,characterData:true});if(rich.textContent.trim())d.classList.remove('mail-read');
 d.addEventListener('close',()=>{seen.disconnect();kept.disconnect();for(const f of undo)f();d.classList.remove('mail-read')},{once:true})}
