// Slack's box: it says where the reply goes and the server sends exactly there (machine/app/message_reply.py). An answer
// to a thread reply goes in that thread, and so does one from a to-do or a page to a channel's message (no one asked to
// post to everyone there); × goes back to the conversation, Reply in thread on a message to that message's thread. What's
// typed comes along, unless that place has a draft of its own: each keeps its own. s.threadEvent: the message answered in
// its thread, s.threadTs: that thread. A channel or group DM (s.slack) also has its own Send, since the server checks
// mentions and who may post there.
const slackTo=s=>({event:s.event,inbox:true,thread_event:s.threadEvent||0});
// What was just sent in view: under its thread's message, or at the end
function slackShow(s,box,sent){const e=s.threadTs&&[...box.querySelectorAll(sent)].at(-1);e?.scrollIntoView({block:'nearest'});if(!e||box.scrollHeight-box.scrollTop-box.clientHeight<48)box.scrollTop=box.scrollHeight}
function slackReplyBox(dialog,s,box,go){
 const editor=$('#send-editor'),text=$('#send-body'),r=s.slack,draw=()=>box.rd();
 if(r){
  s.slackButton=go;const later=s.go;s.go=(n,at,active)=>at?later(n,at,active):slackReplySend(s,active);$('#send-later').hidden=s.inbox;
  if(r.why){
   const why=make('p',{class:'sl-why'},r.why);editor.before(why);editor.hidden=true;
   dialog.addEventListener('close',()=>why.remove(),{once:true});return
  }
 }
 const line=make('div',{class:'sl-thread',hidden:''}),said=make('span',{translate:'no'}),
  clear=make('button',{type:'button','aria-label':t('Back to {}',s.who)},'×'),base=s.key,drafts=new Map();
 line.append(said,clear);editor.before(line);
 const key=()=>s.threadTs||'',point=o=>{
  s.threadEvent=o?.event_id;s.threadTs=o&&(o.slack_thread||o.slack_ts);s.key=o?base+'|'+s.threadTs:base;
  for(const b of box.querySelectorAll('.sl-reply'))b.classList.toggle('sl-on',+b.dataset.slThread===s.threadEvent);
  line.hidden=!o;said.textContent=o?t('Replying in thread to {}',o.from==='You'?t('yourself'):sender(o.from)||t('Unknown sender')):'';
  text.placeholder=o?t('Reply in thread'):t('Message {}',s.who)};
 const switchTo=o=>{
  if(text.readOnly)return;
  const was=key(),old=s.key,typed=text.value;point(o);
  if(key()!==was){const own=drafts.get(key())||ktGet(s.key)?.v?.b;
   drafts.set(was,own?typed:'');if(!own)replyKeep(old,'');text.value=own||typed;text.dispatchEvent(new Event('input'))}
  text.focus();
 };
 clear.onclick=()=>switchTo();
 let menu;
 const closeMenu=()=>{menu?.remove();menu=null};
 const actions=b=>{closeMenu();menu=make('div',{class:'sl-menu',role:'menu'},make('button',{
  type:'button',role:'menuitem','data-sl-thread':b.dataset.slThread},t('Reply in thread')));
  b.after(menu);menu.firstChild.focus()};
 const coarse=()=>matchMedia('(pointer:coarse)').matches;
 const choose=e=>{let b=e.target.closest('[data-sl-thread]');if(!b&&coarse()&&!e.target.closest('a,button'))b=[...box.querySelectorAll('.sl-reply')].find(x=>x.parentNode.contains(e.target));
  const o=b&&box.mails.find(m=>m.event_id===+b.dataset.slThread);
  if(!o){closeMenu();return}
  if(b.classList.contains('sl-reply')&&coarse()){actions(b);return}
  closeMenu();switchTo(o)};
 box.addEventListener('click',choose);
 box.addEventListener('keydown',e=>{if(e.key==='Escape'&&menu?.contains(e.target)){e.preventDefault();e.stopPropagation();menu.previousSibling.focus();closeMenu()}});
 const extra=o=>o.echo?slackSendState(o):o.event_id!=null?
   html`<button type="button" class="sl-reply${o.event_id===s.threadEvent?' sl-on':''}" data-sl-thread="${o.event_id}" title="${t('Reply in thread')}"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 4h12v9H9l-4 3v-3H4zM7 7h6M7 10h4"/></svg></button>`:'';
 dialog.addEventListener('close',()=>line.remove(),{once:true});
 const about=box.mails.find(o=>o.event_id===s.event);if(about&&(about.slack_thread||r&&!s.inbox))point(about);
 if(!r){box.mix=all=>all.map(o=>o.event_id==null||o.pend?o:{...o,extra:extra(o)});draw();return}
 const warning=make('p',{class:'sl-warning',hidden:'',role:'status'},
   s.who.startsWith('#')?t('This notifies everyone in {}',s.who):t('This notifies everyone in this conversation')),mention=new RegExp(r.broadcast),posts=new Map(),
  warn=()=>{warning.hidden=!mention.test(text.value)};
 editor.before(warning);text.addEventListener('input',warn);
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
    const failed=['failed','blocked','cancelled'].includes(v.status),label=failed?t('Not sent'):v.status==='sent'?t('Sent'):v.status==='uncertain'?t('Send not confirmed'):sendPendingLabel(p.cancel_send);
    if(v.synced||v.message&&v.message.event_id!==p.message.event_id){p.done=v.synced;p.message=v.message&&{...v.message,slack_thread:p.message.slack_thread};changed=true}
    else if(label&&p.message.echo!==label){p.message.echo=label;changed=true}
    if(failed){p.done=true;$('#send-error').textContent=v.error||label}
   }
   if(changed)draw()
  }catch(e){errCaught(e)}finally{busy=false;if(!closed)timer=setTimeout(poll,3000)}
 };
 s.slackSent=(id,rev,body)=>{
  const now=Date.now(),at=Math.max(now,...box.mails.map(o=>Date.parse(o.occurred_at)+1).filter(Number.isFinite));
  posts.set(id,{sid:id,rev,thread:key(),until:now+3600_000,message:{sid:id,kind:'slack',body,from:'You',chat:s.who,occurred_at:new Date(at).toISOString(),echo:sendPendingLabel(true),slack_thread:s.threadTs}});
  if(posts.size>20)posts.delete(posts.keys().next().value);
  text.value='';text.dispatchEvent(new Event('input'));draw();slackShow(s,box,`[data-sl-send="${id}"]`);poll();
 };
 slackCancel(box,posts,key,poll);
 dialog.addEventListener('close',()=>{closed=true;clearTimeout(timer);text.readOnly=false;text.removeEventListener('input',warn);warning.remove()},{once:true});draw()
}
async function slackReplySend(s,active){
 const text=$('#send-body'),body=text.value.trim(),go=s.slackButton;
 if(!body)return;
 const p=slackPending(s,body),{gone}=replyKept(s.key);
 text.readOnly=true;go.disabled=true;$('#send-error').textContent='';
 try{
  const r=await sharePost('message_reply_send',{...slackTo(s),body,reply_todo:$('#send-dialog').todo?.id});
  await lazyPart('replysent');if(await slackApproved(r,active,p)){gone();slackPendingDone(p,s,r,active())}else replyDrop(p);
 }catch(e){replyDrop(p);throw e;
 }finally{if(active()){text.readOnly=false;go.disabled=!text.value.trim()}}
}
