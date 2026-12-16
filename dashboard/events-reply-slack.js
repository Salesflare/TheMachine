// Inbox Slack composer: its destination and mention pattern come from the server. A sent bubble keeps the approved
// words until the outbox receipt points to its synced copy; an uncertain send is labeled, never retried here.
// replyBox (events-reply-box.js) starts it with its Send button, in replyContext's drawn conversation (box.rd draws it
// again; box.mix adds what's here to what it draws).
function slackReplyBox(dialog,s,box,go){
 const editor=$('#send-editor'),text=$('#send-body'),r=s.slack,draw=()=>box.rd();
 // its own Send, no Send later and no Draft it for me (events-reply-window.js leaves those to other replies)
 s.go=b=>slackReplySend(s,b,go);$('#send-later').hidden=true;
 if(r.why){
  const why=make('p',{class:'sl-why'},r.why);editor.before(why);editor.hidden=true;
  dialog.addEventListener('close',()=>why.remove(),{once:true});return
 }
 const line=make('div',{class:'sl-thread',hidden:''}),said=make('span',{'translate':'no'}),
  clear=make('button',{type:'button','aria-label':t('Back to channel')},'×'),
  warning=make('p',{class:'sl-warning',hidden:'',role:'status'},
   s.who.startsWith('#')?t('This notifies everyone in {}',s.who):t('This notifies everyone in this conversation')),
  mention=new RegExp(r.broadcast),base=s.key,drafts=new Map(),posts=new Map();
 line.append(said,clear);editor.before(line,warning);
 const key=()=>s.threadEvent||0;
 const switchTo=(id,name)=>{
  if(text.readOnly)return;
  drafts.set(key(),text.value);s.threadEvent=id;for(const b of box.querySelectorAll('.sl-reply'))b.classList.toggle('sl-on',+b.dataset.slThread===id);
  s.key=id?base+'|'+id:base;line.hidden=!id;said.textContent=id?t('Replying in thread to {}',name):'';
  text.placeholder=id?t('Reply'):t('Message {}',s.who);
  text.value=drafts.get(key())??self.ktGet?.(s.key)?.v?.b??'';text.dispatchEvent(new Event('input'));text.focus();
 };
 clear.onclick=()=>switchTo();
 const warn=()=>{warning.hidden=!mention.test(text.value)};
 text.addEventListener('input',warn);
 let menu;
 const closeMenu=()=>{menu?.remove();menu=null};
 const actions=b=>{closeMenu();menu=make('div',{class:'sl-menu',role:'menu'},make('button',{
  type:'button',role:'menuitem','data-sl-thread':b.dataset.slThread},t('Reply in thread')));
  b.after(menu);menu.firstChild.focus()};
 // a phone has no hover: a tap on the message opens its menu
 const coarse=()=>matchMedia('(pointer:coarse)').matches;
 const choose=e=>{let b=e.target.closest('[data-sl-thread]');if(!b&&coarse()&&!e.target.closest('a,button'))b=[...box.querySelectorAll('.sl-reply')].find(x=>x.parentNode.contains(e.target));
  const o=b&&box.mails.find(m=>m.event_id===+b.dataset.slThread);
  if(!o){closeMenu();return}
  if(b.classList.contains('sl-reply')&&coarse()){actions(b);return}
  closeMenu();switchTo(o.event_id,o.from==='You'?t('yourself'):sender(o.from)||t('Unknown sender'))};
 box.addEventListener('click',choose);
 box.addEventListener('keydown',e=>{if(e.key==='Escape'&&menu?.contains(e.target)){e.preventDefault();e.stopPropagation();menu.previousSibling.focus();closeMenu()}});
 const extra=o=>o.echo?slackSendState(o):o.event_id!=null?
   html`<button type="button" class="sl-reply${o.event_id===s.threadEvent?' sl-on':''}" data-sl-thread="${o.event_id}" title="${t('Reply in thread')}"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 4h12v9H9l-4 3v-3H4zM7 7h6M7 10h4"/></svg></button>`:'';
 // each under its bubble (rxBadge, events-reactions.js), on copies: the viewer's cached messages never get it
 box.mix=all=>{const ids=new Set(all.map(o=>o.event_id));return [...all,...[...posts.values()].map(p=>p.message).filter(o=>o&&!ids.has(o.event_id))].map(o=>({...o,extra:extra(o)}))};
 let timer,busy=false,closed=false;
 const poll=async()=>{
  clearTimeout(timer);if(busy||closed)return;
  const active=[...posts].filter(([,p])=>!p.done&&p.until>Date.now()).map(([id])=>id);if(!active.length)return;
  busy=true;
  try{
   const r=await sharePost('message_reply',{event:s.event,inbox:true,echo:active});if(closed)return;
   let changed=false;
   for(const [id,v] of Object.entries(r.echo||{})){
    const p=posts.get(id);if(!p)continue;
    const cancel=box.cancelState?.(p,v);if(cancel==='gone')continue;if(cancel)changed=true;
    const failed=['failed','blocked','cancelled'].includes(v.status);
    const label=failed?t('Not sent'):v.status==='sent'?t('Sent'):v.status==='uncertain'?t('Send not confirmed'):sendPendingLabel(p.cancel_send);
    if(v.synced||v.message&&v.message.event_id!==p.message.event_id){p.done=v.synced;p.message=v.message&&{...v.message,...(p.message.thread?{thread:true}:{})};changed=true}
    else if(label&&p.message.echo!==label){p.message.echo=label;changed=true}
    if(failed){p.done=true;$('#send-error').textContent=v.error||label}
   }
   if(changed)draw()
  }catch(e){errCaught(e)}finally{busy=false;if(!closed)timer=setTimeout(poll,3000)}
 };
 s.slackSent=(id,rev,body)=>{
  drafts.delete(key());
  const now=Date.now(),at=Math.max(now,...box.mails.map(o=>Date.parse(o.occurred_at)+1).filter(Number.isFinite));
  posts.set(id,{sid:id,rev,thread:key(),until:now+3600_000,message:{sid:id,kind:'slack',body,from:'You',chat:s.who,occurred_at:new Date(at).toISOString(),echo:sendPendingLabel(true),thread:!!s.threadEvent}});
  if(posts.size>20)posts.delete(posts.keys().next().value);
  text.value='';text.dispatchEvent(new Event('input'));draw();box.scrollTop=box.scrollHeight;poll();
 };
 slackCancel(box,posts,key,poll);
 dialog.addEventListener('close',()=>{closed=true;clearTimeout(timer);text.removeEventListener('input',warn);line.remove();warning.remove()},{once:true});draw()
}
async function slackReplySend(s,b,go){
 const text=$('#send-body'),body=text.value.trim();
 if(!body||text.readOnly){b.disabled=false;return}
 text.readOnly=true;go.disabled=true;$('#send-error').textContent='';
 try{
  const r=await sharePost('message_reply_send',{event:s.event,inbox:true,thread_event:s.threadEvent,body,reply_todo:$('#send-dialog').todo?.id});
  try{await sendConfirmed(r.suggestion_id,r.revision,'slack',{},true)}
  catch(e){if(sendDraft===s)$('#send-error').textContent=t('Not sent. The reply waits in a to-do.');errCaught(e);return}
  if(sendDraft===s)s.slackSent(r.suggestion_id,r.revision,body);
 }catch(e){errCaught(e);if(sendDraft===s)$('#send-error').textContent=e.message}
 finally{if(sendDraft===s){text.readOnly=false;go.disabled=!text.value.trim();b.disabled=false}}
}
