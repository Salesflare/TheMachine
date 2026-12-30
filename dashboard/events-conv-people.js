// Person controls shared by chat, email, and Conversation info. The popover loads only on the first unknown person click.
const convPerson=(name,p={},body=name,extra='')=>p.mine||!name?body:p.node?
 html`<a class="cp-person ${extra}" href="${graphHash(p.node)}" aria-label="${name}">${body}</a>`:
 html`<button type="button" class="cp-person ${extra}" data-cp="${name}" data-cp-addr="${p.addr||''}" data-cp-key="${p.key||''}" data-cp-event="${p.event||''}" aria-label="${name}" aria-haspopup="dialog" aria-expanded="false">${body}</button>`;

const convMail=(o,p,label,fallback,extra)=>{const key=p.addr.toLowerCase(),person=o.people?.[key],node=person?.node||fallback?.[key]?.node;
 return convPerson(mailName(p)||p.addr,{addr:p.addr,key,event:o.event_id,node,mine:person?.mine},label,node&&extra)};

function convMailList(o,people,label=mailFirst,fallback){return people.map((p,i)=>html`${i?', ':''}${convMail(o,p,label(p),fallback)}`)}
const convSender=(o,who,me)=>{const body=html`${!me?personPic({name:who,profile:{photo:o.pic}},0,' convo-av'):''}<b translate="no">${who}</b>`;
 return o.role==='bot'?html`${body} <span class="msg-bot">${t('Bot')}</span>`:o.person||o.event_id?convPerson(who,{event:o.event_id,...o.person},body):body};
const convInfoPerson=(p,event)=>{const sub=[p.role,p.org?.name].filter(w=>w&&w!==p.name).join(' · ')||p.addr!==p.name&&p.addr;
 return convPerson(p.name,{node:p.id,addr:p.addr,key:p.key||(p.addr?.includes('@')?p.addr:''),event},
  html`${personPic({name:p.name,profile:{photo:p.photo||p.pic}},true)}<span><b>${p.name}</b>${sub?html`<small>${sub}</small>`:''}</span>`,'ci-row')};

// Back reopens the same dialog through its own route. Restore after its content, not while the empty dialog is opening.
let conversationBack;
function convRemember(d,tab){
 const chat=d.ctx?.isConnected&&d.ctx.querySelector('.convo')?d.ctx.scrollTop:null;
 history.replaceState({...d.ibJump&&{ibJump:d.id},conv:{tab,dock:!!d.ibHome,id:d.convId,todo:d.todo?.id,top:d.scrollTop,chat,mail:d.convMailState?.()}},'');
}
function convRestore(d,id,pause){
 d.convId=id;
 const v=conversationBack;if(!v||v.id!==id)return;
 conversationBack=null;
 pause?.();
 if(v.mail)d.convMailState?.(v.mail);
 d.scrollTop=v.top;if(v.chat!=null&&d.ctx)d.ctx.scrollTop=v.chat;return true;
}
// Remember which messages and address details the reader unfolded.
function convMailState(d,list,message,toggle){
 d.convMailState=was=>[...list.querySelectorAll(message)].map((e,i)=>{
  const b=e.querySelector(toggle);if(!was)return [e.open,b?.ariaExpanded==='true'];
  if(e.tagName==='DETAILS')e.open=!!was[i]?.[0];if(was[i]?.[1])b?.click()
 });return ()=>delete d.convMailState;
}
// A phone window pushes its own layer as it opens. The return position is on the popstate that opened it, and is used
// once: left on that step, a later Back over it (out of a to-do's chat) brought the Inbox and its message back.
addEventListener('popstate',e=>{const v=conversationBack=e.state?.conv;if(v)history.replaceState({...history.state,conv:null},'');if(!v||v.dock||e.state.ibJump)return;
 if($('#'+v.tab).hidden)showTab(v.tab);
 if(v.todo)lazyRun('msgtodo',()=>todoOpen(v.todo));
 else if(v.id)openEvent(String(v.id));
});
document.addEventListener('keydown',e=>{if(e.key===' '&&e.target.matches?.('a.cp-person')){e.preventDefault();if(!e.repeat)e.target.click()}});
addEventListener('keydown',e=>{if(e.key==='Escape'&&!self.cpOpen?.()&&self.ciEscape?.())e.stopImmediatePropagation()},true);

document.addEventListener('click',e=>{const b=e.target.closest('[data-cp]');if(!b||e.defaultPrevented)return;
 // The wide Inbox places the info aside immediately after its conversation.
 const dock=b.closest('.ci-body')?.closest('aside'),d=dock?.previousElementSibling||b.closest('dialog');
 lazyRun('replychat',()=>lazyRun('cpop',()=>{if(b.isConnected&&d?.open)personPopover(b,d,e.detail===0,dock)}))});

addEventListener('click',e=>{const a=e.target.closest('[href^="#graph/"],[href^="#card="]'),w=$('#send-dialog').open,info=a?.closest('.ci-body');
 if(!a||!info&&!(a.closest('dialog[open]')&&(w||a.matches('.cp-person')))||e.defaultPrevented||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;e.preventDefault();
 const d=$(w?'#send-dialog':'#email-dialog'),tab=$('main>section:not([hidden])').id;
 if(a.matches('.cp-person')&&!info)convRemember(d,tab);
 else if(w&&!/^#conversations\//.test(location.hash))history.replaceState({reopen:sendDraft.event,tab,ci:history.state?.ci},'');
 for(const d of document.querySelectorAll('dialog[open]'))d.close();location.hash=a.hash});

// An email: the sender by name with the address quiet, "to Dana, Mira", the date, and the subject only when the
// dialog's title isn't it already. A name that already says the address ("Sam via sales@…") has none after it.
// Details only with rows the header lacks: To/Cc when a name hides an address, Bcc, Reply-To, Sent via (details_only).
function mailHead(o,shown){const [f]=mailPeople(o.from),name=f?.name||sender(o.from),addr=f&&f.name&&!sameText(f.name,f.addr)&&!f.name.toLowerCase().includes(f.addr.toLowerCase())?f.addr:'';
 const titled=f&&o.conversation_person?.line===f.addr&&sameText(name,shown);
 const to=mailPeople(o.to),cc=mailPeople(o.cc),line=(k,p)=>p.length?htmlT(k,html`${convMailList(o,p)}`):'';
 const adds=ps=>ps.some(p=>mailFull(p)!==mailFirst(p)),full=ps=>ps.length?convMailList(o,ps,mailFull):'';
 const rows=[[t('To'),adds(to)&&full(to)],[t('Cc'),adds(cc)&&full(cc)],[t('Bcc'),full(mailPeople(o.bcc))],[t('Reply to'),full(mailPeople(o.reply_to))],[t('Sent via'),o.sent_via||'']]
  .filter(([,v])=>v).map(([k,v])=>html`<div><span>${k}</span><div>${v}</div></div>`);
 const meta=[...rows,o.details?html`<pre class="email-tech">${o.details}</pre>`:''].filter(Boolean);
 return html`<div class="email-meta"><div class="email-from"><span class="email-who">${titled?'':html`<strong translate="no">${f?convMail(o,f,name):name||kindLabel(o.kind)}</strong>`}${addr?html` <span class="email-addr" translate="no">${addr}</span>`:''}</span>${msgWhen(o)}</div>${to.length||cc.length?html`<div class="email-to" translate="no">${line('to {}',to)}${to.length&&cc.length?' · ':''}${line('cc {}',cc)}</div>`:''}${o.title&&!sameText(o.title,shown)?html`<div class="email-subject" translate="no">${o.title}</div>`:''}${meta.length?html`<details class="email-headers"><summary>${t('Details')}</summary>${meta}</details>`:''}</div>`}

// Keep the bubbles already on screen (including images still loading) in the DOM when a batch arrives.
function appendChat(thread,items){
 const next=htmlNodes(chatThreadHTML(items,{head:false})).firstElementChild,source=thread.querySelector('.convo-source');
 next.querySelector('.convo-source')?.remove();
 // its first line is its day's: gone when the last day line shown (its class alone; not a reaction's,
 // whose words are in a span of their own) says the same
 const f=next.firstElementChild;
 if(f&&f.textContent===[...thread.children].findLast(e=>e.className===f.className&&!e.querySelector('[translate]'))?.textContent)f.remove();
 for(const node of [...next.children])thread.insertBefore(node,source);
}

document.head.append(make('style', {}, `
.cp-person:not(#_):is(a,button){display:inline;min-height:0;margin:0;padding:0;border:0;border-radius:4px;background:transparent;box-shadow:none;color:inherit;font:inherit;letter-spacing:inherit;text-align:inherit;text-decoration:none;cursor:pointer;touch-action:manipulation;-webkit-tap-highlight-color:transparent}
.cp-person:focus-visible{outline:2px solid var(--mint);outline-offset:2px}
@media(hover:hover){.cp-person:not(#_):hover,.cp-person:hover b{text-decoration:underline}}
.cp-person:not(#_):active{background:var(--c-hover)}
.convo-say .cp-person{font-weight:600}
.cp-person.ci-row:not(#_){display:flex;width:100%;min-height:56px;padding:6px 18px}
.cp-person.ci-row:not(#_):is(:hover,:active){background:transparent;text-decoration:none}
.cp-person.ci-row:not(#_):active :is(b,.person-pic){background:var(--c-hover)}
`));
