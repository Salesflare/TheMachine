// A lazy part (dashboard_parts.LAZY 'replyin', loaded with the reply window: replyReady in events-reply-chat.js): an
// email's compose as Gmail's, where it is written and its rows. Its look: events-reply-inline.css.
// Where (gmCompose, from gmThread in events-reply-gmail.js):
// - A computer's: a card under the last message, in Reply, Reply all and Forward's place, the thread still in view,
//   the owner's photo left of it as each message's. Its bottom row: Send, the toolbar, the paperclip, the trash.
// - A phone's, or one popped out: the whole pane. Its top: Back (the draft kept: the thread again, its Draft card at
//   the end), the paperclip, Send, ⋮ (Discard draft with the rest). The toolbar small at the bottom.
// - Ctrl+Enter (⌘+Enter) sends. Esc closes the card or the pane, the draft kept. The trash (and Discard draft) takes
//   the words and files away, with Undo on its toast. A window that narrows or widens moves it, focus kept.
// Its rows (gmBox, from replyBox in events-reply-box.js):
// - The pane's: From (a choice with several mailboxes or aliases), To with the reply mode at its start (Reply, Reply
//   all, Forward), Cc, Bcc behind the chevron, chips by name (a tap shows the address), and the subject only once the
//   chevron opens or it was changed. Under them the subject and a line of the message answered (gmThread's mg-re).
// - The card's: From only with several, the reply mode and who it goes to as a line ("Ann Lee (ann@x.example)"), its
//   chips with Cc and Bcc once that line is clicked. The mode's menu adds Edit subject and Pop out; the subject shows
//   only after Edit subject or on a forward.
// - Under the words the signature Send adds, and the thread quoted behind •••.
// gmCompose(d, s, list, redraw, stopFit, read, undo, on): read(b) shows the thread alone (b true) or not; returns
// {go(m): open in mode m, reading(): nothing being written}.
function gmCompose(d,s,list,redraw,stopFit,read,undo,on){const rich=$('#send-rich-body'),tools=$('#send-rich .mail-tools'),bar=make('div',{class:'mg-tools'}),
  pin=s.fileButtons||[],x=d.querySelector('.snooze-heading>button:last-child'),was=x.ariaLabel,
  kb=d.querySelector('.snooze-heading [aria-haspopup=menu]'),menu=d.querySelector('[role=menu]'),drop=replyMenuButton(t('Discard draft'),mgIco('x')),
  trash=mgIcoBtn('x',t('Discard draft')),
  card=make('div',{class:'mg-card',role:'region','aria-label':t('Reply')}),me=make('span',{class:'mg-me'}),inner=make('div',{class:'mg-cbox'}),wide=matchMedia('(min-width:561px)');
 // Send, named, at the start of the bottom bar (Gmail's), pressed without taking the focus: an address still being typed
 // became a chip on the way down, its row wrapped and Send moved from under the finger; the paperclip (a phone's camera beside it) in the top bar before ⋮
 const send=d.querySelector('.snooze-heading .reply-go');if(send){send.onmousedown=e=>e.preventDefault();send.classList.add('mg-send');send.append(make('span',{},t('Send')));bar.append(send)}
 trash.classList.add('mg-trash');bar.append(tools,trash);d.append(bar);drop.hidden=true;menu?.append(drop);card.append(me,inner);list.after(card);
 const parts=[$('#send-dialog .send-top'),$('#send-editor'),$('#send-files'),bar],marks=parts.map(n=>{const c=new Comment();n.before(c);return c});
 undo.push(()=>{for(const [i,c] of marks.entries())i<3?c.replaceWith(parts[i]):c.remove();$('#send-rich-link').before(tools);bar.remove();card.remove();drop.remove();
  mgMenuOff();x.ariaLabel=was;d.classList.remove('mg-in')});
 let open=0,popped=0,opener;
 const inl=()=>open&&wide.matches&&!popped,
  // where it is written now, the focus where it was
  place=()=>{const a=document.activeElement,i=inl();d.classList.toggle('mg-in',i);read(!open||i);
   if(i){inner.append(...parts);trash.before(...pin)}else{for(const [k,n] of parts.entries())marks[k].after(n);if(kb)kb.before(...pin)}
   // its label after the pushed screen's own (events-pushed.js), which redoes it as the window's children move
   drop.hidden=!open;queueMicrotask(()=>x.ariaLabel=open&&!inl()?t('Back'):was);s.redraw?.();if(a&&d.contains(a)&&a!==document.activeElement)a.focus({preventScroll:true})},
  // a forward's cursor in To (gmBox)
  go=m=>{opener=document.activeElement;open=1;stopFit();setHTML(me,mePic(s));place();if(m!=null)s.mode?.(String(m));
   if(inl())card.scrollIntoView({block:'nearest'});else d.scrollTop=0;if(m!=='fwd')rich.focus({preventScroll:true})},
  shut=()=>{const i=inl(),k=[...list.querySelectorAll('button')].indexOf(opener);open=popped=0;place();s.boxReset?.();redraw(1);
   if(!i)return d.scrollTop=d.scrollHeight;(list.querySelector('[data-mg-draft]')||list.querySelectorAll('button')[k]||list.querySelector('[data-reply]'))?.focus()},
  // Esc closes what is written in (the card stays a draft); a card's ✕ closes the window
  stay=e=>{if(!open||e.type==='click'&&inl())return;e.preventDefault();e.stopPropagation();shut()},
  // no Conversation info from the compose's top
  bare=e=>{if(open&&!inl()&&e.target.closest('.snooze-heading')&&!e.target.closest('a,button'))e.stopPropagation()};
 // why it didn't send, below the card: never past the window's edge, where Send looked dead
 const why=$('#send-error'),told=new MutationObserver(()=>open&&why.textContent&&why.scrollIntoView({block:'nearest'}));told.observe(why,{childList:true});undo.push(()=>told.disconnect());
 on(x,'click',stay);on(d,'cancel',stay);d.addEventListener('click',bare,true);undo.push(()=>d.removeEventListener('click',bare,true));
 on(wide,'change',()=>open&&place());
 s.openCompose=()=>open||go();
 // Esc in the Inbox's pane too (a window shown there is no modal: no cancel); Ctrl+Enter (⌘+Enter) sends
 on(d,'keydown',e=>{if(!open||e.isComposing)return;if(e.key==='Escape'&&!e.defaultPrevented)stay(e);
  else if(send&&e.key==='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();send.click()}});
 // in the Inbox's pane inbox-split.js takes Esc first (to the list): the card closes all the same, its focus on the Draft row
 const ib=e=>e.key==='Escape'&&e.defaultPrevented&&open&&d.contains(e.target)&&shut();
 addEventListener('keydown',ib,true);undo.push(()=>removeEventListener('keydown',ib,true));
 s.popOut=()=>{popped=1;place();d.scrollTop=0;(s.forward&&!s.sendTo().to.length&&$('#send-head [data-f=to] [data-add]')||rich).focus({preventScroll:true})};
 // Discard draft: the words and files go (nothing kept for it), the thread again; Undo brings the words and mode back
 const discard=()=>{if(menu&&kb){menu.hidden=true;kb.ariaExpanded='false'}const keep=[...rich.childNodes].map(n=>n.cloneNode(true)),m=s.forward?'fwd':s.modeNow?.(),rows=s.rows?.();
  for(const b of d.querySelectorAll('[data-ra-x]'))b.click();
  const none=()=>{setHTML(rich,'');rich.dispatchEvent(new Event('input'))};none();if(s.forward){s.mode('');none()}s.rowsBack?.();shut();
  toast(t('Draft discarded'));const u=make('button',{type:'button'},t('Undo')),T=$('#toast');
  u.onclick=()=>{T.classList.remove('show');if(!d.open)return;go(m);s.putRows?.(rows);rich.replaceChildren(...keep);rich.dispatchEvent(new Event('input'))};
  T.append(' ',u);toastFor(15000)};
 drop.onclick=e=>{e.stopPropagation();discard()};trash.onclick=discard;
 return {go,reading:()=>!open}}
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
 const p={to:[...P.to],cc:P.all?[...P.cc]:[],bcc:[]},name={to:'To',cc:'Cc',bcc:'Bcc'},mode=()=>s.forward?'fwd':P.cc.length&&P.cc.every(x=>p.cc.includes(x))?1:'',inl=()=>d.classList.contains('mg-in');
 // edit: the card's line of who it goes to opened into chips; subj: Edit subject picked
 let more=false,edit=0,subj=0;
 // A bare address borrows the name the thread's own headers give it.
 const known=new Map(mailPeople([s.who,...(box.mails||[]).flatMap(o=>[o.from,o.to,o.cc])].join(',')).filter(mailName).map(q=>[q.addr.toLowerCase(),mailName(q)])),
  named=x=>{const [q]=mailPeople(x);return [q&&(mailName(q)||known.get(q.addr.toLowerCase())),q?.addr||x]},
  line=()=>[...p.to,...p.cc,...p.bcc].map(x=>{const [n,a]=named(x);return n?`${n} (${a})`:a}).join(', '),
  chip=(x,i)=>{const [q]=mailPeople(x),[n,a]=named(x);return html`<span class="to-chip"><button type="button" class="mg-chip" data-chip title="${q?mailFull(q):x}" translate="no"><span>${n||a}</span><span>${a}</span></button><button type="button" data-rm="${i}" aria-label="${t('Remove {}',x)}">×</button></span>`};
 const row=(f,n=p.to.length+p.cc.length+p.bcc.length)=>html`<div class="reply-to" data-f="${f}"><dt>${f==='to'?html`<button type="button" class="mg-mode" data-mode aria-haspopup="menu" aria-label="${t('Reply mode')}" title="${t('Reply mode')}">${mgIco(mode())}</button>`:t(name[f])}</dt><dd>${f==='to'&&inl()&&!edit?html`<button type="button" class="mg-who" data-edit aria-label="${t('Edit recipients')}, ${line()}" title="${t('Edit recipients')}" translate="no"><span>${line()}</span>${n>3?html`<small>${t(['{} person','{} people'],n)}</small>`:''}</button>`:html`${p[f].map(chip)}<input data-add type="email" multiple autocomplete="email" aria-label="${t(name[f])}">${f==='to'&&!inl()?html`<button type="button" class="reply-more" data-more aria-expanded="${String(more)}" aria-label="${t('Cc and Bcc')}" title="${t('Cc and Bcc')}"></button>`:''}`}</dd></div>`;
 const shown=()=>d.classList.toggle('mg-subj',!!(subj||(inl()?s.forward:more)||subject.value!==S));
 const typed=()=>[...head.querySelectorAll('[data-add]')].filter(x=>x.value.trim()),draw=focus=>{const i=inl(),was=typed().map(x=>[x.closest('[data-f]').dataset.f,x.value]);if(i&&!p.to.length)edit=1;const all=i?edit:more,gone=leftNote(s,p.to.map(x=>mailPeople(x)[0]?.addr));  // left since this message (machine/people/departures.py)
  setHTML(head,html`${i&&from.length<2?'':html`<div><dt>${t('From')}</dt><dd translate="no">${from.length>1?html`<select class="mg-from" data-from aria-label="${t('From')}">${from.map((x,i)=>html`<option value="${i}"${x.from===s.from?html` selected`:''}>${x.from}</option>`)}</select>`:s.from}</dd></div>`}${row('to')}${all||!i&&p.cc.length?row('cc'):''}${all?row('bcc'):''}${gone?html`<div class="reply-left"><dt></dt><dd>${gone}</dd></div>`:''}`);
  for(const [f,v] of was){const x=head.querySelector(`[data-f="${f}"] [data-add]`);if(x)x.value=v}  // still being typed
  shown();if(focus)head.querySelector(`[data-f="${focus}"] [data-add]`)?.focus({preventScroll:true})};
 const add=x=>{const f=x.closest('[data-f]').dataset.f,got=mailPeople(x.value).map(mailFull);if(!x.value.trim())return;
  x.classList.toggle('bad',!got.length);if(!got.length)return;p[f]=[...new Set([...p[f],...got])];x.value='';draw(f);s.rowsKept?.()};
 const pick=m=>{if(m==='fwd'){s.forwardTo?.();more=false;edit=1;return draw('to')}
  if(s.forward){s.unforward?.();s.people=P;p.to=[...P.to];subject.value=S;setHTML(box,mailQuote([...box.mails].reverse()));p.cc=P.all?[...P.cc]:[];p.bcc=[];s.rowsAre()}
  p.cc=m==='1'?[...new Set([...p.cc,...P.cc])]:p.cc.filter(x=>!P.cc.includes(x));draw();s.rowsKept?.()};
 // what was changed in these rows, kept with the words (replyKeep) and back with them; rowsAre: how they start
 const now=()=>({to:[...p.to],cc:[...p.cc],bcc:[...p.bcc],s:subject.value,f:s.from});let start;
 s.rowsAre=()=>start=JSON.stringify(now());s.rows=()=>JSON.stringify(now())===start?null:now();
 s.putRows=r=>{if(!r)return;for(const f of ['to','cc','bcc'])p[f]=[...r[f]];subject.value=r.s;const i=from.findIndex(x=>x.from===r.f);if(i>=0)pickFrom(i);if(p.bcc.length)more=true;draw()};
 s.rowsBack=()=>s.putRows(JSON.parse(start));
 s.mode=pick;s.modeNow=mode;s.redraw=()=>draw();s.boxReset=()=>{more=false;edit=subj=0;draw()};
 s.toNow=()=>p.to;sendHeader=draw;draw();s.rowsAre();
 // send: a name typed without its address stops Send, else it went out to the others only
 s.sendTo=send=>{for(const x of typed())add(head.querySelector(`[data-f="${x.closest('[data-f]')?.dataset.f}"] [data-add]`)||x);const [bad]=typed();
  if(send&&bad){bad.classList.add('bad');bad.focus();throw Error(t('That isn’t an email address.'))}return {...p,account_id:s.account}};
 on(head,'click',e=>{const b=e.target.closest('button');if(!b)return;const f=b.closest('[data-f]')?.dataset.f,v=b.dataset;
  if(v.rm!=null){p[f].splice(+v.rm,1);draw(f);s.rowsKept?.()}else if(v.more!=null){more=!more;draw()}else if(v.edit!=null){edit=1;draw('to')}
  else if(v.chip!=null)b.parentNode.classList.toggle('mg-addr');
  else if(v.mode!=null)mgMenu(b,[['',t('Reply')],...P.cc.length?[['1',t('Reply all')]]:[],['fwd',t('Forward')],...inl()?[['subj',t('Edit subject')],['pop',t('Pop out')]]:[]],
   m=>m==='subj'?(subj=1,shown(),subject.focus()):m==='pop'?s.popOut?.():pick(m))});
 on(head,'change',e=>{if(e.target.dataset.from!=null){pickFrom(+e.target.value);s.rowsKept?.()}});on(subject,'input',()=>{shown();s.rowsKept?.()});
 on(head,'keydown',e=>{const x=e.target;if(x.dataset?.add==null)return;
  if((e.key==='Enter'||e.key===',')&&x.value.trim()){e.preventDefault();add(x)}else if(e.key==='Backspace'&&!x.value){const f=x.closest('[data-f]').dataset.f;if(p[f].length){p[f].pop();draw(f);s.rowsKept?.()}}});
 on(head,'focusout',e=>{if(e.target.dataset?.add!=null&&!head.contains(e.relatedTarget))add(e.target)})}
function replyPending(box,s){
 box.pend=[...replyQueue].filter(p=>p.thread===s.thread);
 replyRestore(box,s);
 for(const p of box.pend)if(p.result)self.replyCopy?.(box,p,p.result)
}
function replyDrop(p){replyQueue.delete(p);const b=replyCurrent(p);if(b){b.pend=b.pend.filter(x=>x!==p);b.rd()}}
