// Follow size changes only until the reader leaves the end. Keep native scroll anchoring while reading older messages.
function stickToBottom(sc,content){
 const pill=make('button',{type:'button',class:'thread-new',hidden:''},make('span',{'aria-hidden':'true'},'↓'),t('New messages'));
 let pinned=true,pending=false,top;
 const set=on=>{pinned=on;sc.classList.toggle('thread-pinned',on);if(on)pending=false;pill.hidden=!pending};
 const end=()=>{if(pinned){sc.scrollTop=sc.scrollHeight;top=sc.scrollTop}};
 const scrolled=()=>{if(sc.scrollTop===top)return;top=sc.scrollTop;set(sc.scrollHeight-sc.clientHeight-top<=24)};
 pill.onclick=()=>{set(true);end();sc.focus({preventScroll:true})};
 content.after(pill);set(true);end();sc.addEventListener('scroll',scrolled,{passive:true});
 const ro=new ResizeObserver(()=>{pill.style.bottom=Math.max(12,parseFloat(getComputedStyle(sc).scrollPaddingBottom)||0)+'px';end()});ro.observe(content);ro.observe(sc);
 return {changed(draw,added){scrolled();const y=sc.scrollTop;draw();if(pinned)end();else{if(added){pending=true;pill.hidden=false}top=sc.scrollTop=y}},
  pause:()=>set(false),stop(){ro.disconnect();sc.removeEventListener('scroll',scrolled);pill.remove();set(false)}}
}

// Use the dashboard's refresh rhythm. Each open view has one request in flight, paging from the last event it drew.
const threadReaders=new Map();
self.threadRefresh=()=>{if(!document.hidden)for(const read of threadReaders.values())read()};
function followThread(d,sc,content,anchor,last,draw,key='event='+anchor){
 threadReaders.get(d)?.stop();
 const stick=stickToBottom(sc,content);let busy=false,opened=false;
 const read=async()=>{if(!anchor||busy||!d.open||!content.isConnected)return;busy=true;
  try{const current=()=>d.open&&threadReaders.get(d)===read,c=around.get(key),r=await readTicks(anchor,last,content,current,!opened&&!!c?.phone);
   if(!current())return;opened=true;
   const {after,changed,added}=phoneArrivals(c,r);
   if(after.length||changed){stick.changed(()=>draw(after,changed),added);last=after.at(-1)?.event_id||last}}
  catch{}finally{busy=false}};
 read.pause=stick.pause;
 read.stop=()=>{d.removeEventListener('close',read.stop);threadReaders.delete(d);stick.stop()};
 d.addEventListener('close',read.stop,{once:true});threadReaders.set(d,read);if(around.get(key)?.phone)queueMicrotask(read);return read;
}

// The reply window's chat (replyContext): newest at the bottom, new ones added as they come; from a to-do or an Inbox
// jump, the source message in the middle instead, also once the keyboard shrinks the window
function followReply(d,box,content,id,draw){const f=followThread(d,box,content,id,box.mails.findLast(o=>o.event_id)?.event_id,draw);
 if(convRestore(d,id,f.pause)||!d.todo&&!d.ibJump)return;
 const mid=()=>{const r=box.querySelector('.convo-main,.convo-from')?.getBoundingClientRect();if(r)box.scrollTop+=r.top-box.getBoundingClientRect().top-(box.clientHeight-r.height)/2},seen=new ResizeObserver(mid);
 f.pause();mid();seen.observe(box);d.addEventListener('close',()=>seen.disconnect(),{once:true})}

// A sent reply's copy can land behind the live cursor, or replace an event already in view.
function replyCopy(box,p,r){const id=r.message?.event_id;
 if(!id||!r.synced&&p.copy===id)return false;
 if(p.copy&&p.copy!==id){(box.replaced||=new Set()).add(p.copy);box.echoes.delete(p.copy)}
 (box.echoes||=new Map()).set(p.copy=id,r.message);return true
}

// Leave the explicitly opened older message in view. Inbox rows and whole chats open at the end; an email at its top.
function openThreadEnd(box,id,ev,keep,first,near){
 if(keep)return;
 const d=box.closest('dialog'),main=box.querySelector('.convo-main,.convo-from,.email-main');threadReaders.get(d)?.stop();
 // read only (a cleanup to-do's mail): at its top, its title in view, as it slid in
 if(ev?.read){d.scrollTop=0;convRestore(d,first.event_id);return}
 if(!ev||ev.raw||ev.local||!ev.run&&near.after.length&&!around.get(id)?.phone){main?.scrollIntoView({block:main.matches('.email-main')?'start':'center'});convRestore(d,first.event_id);return}
 const chat=isChat(first),f=followThread(d,d,box,near.main,(near.after.findLast(o=>o.event_id)||first).event_id,(rows,changed)=>{
  around.get(id)?.after.push(...rows);
  if(changed)return emailOpen(id,{ev,keep:true});
  const thread=chat&&box.querySelector('.convo');if(thread)return appendChat(thread,rows);
  const bar=box.querySelector('.ed-actions'),htmlRows=htmlNodes(html`${rows.map(o=>emailRow(o,0))}`);
  [...htmlRows.children].forEach((el,i)=>el.addEventListener('toggle',()=>{if(el.open)fillMessage(el,rows[i],'')}));box.insertBefore(htmlRows,bar);
 },id);
 // an email at its top; a to-do's chat with its own message in view (new ones then show the pill)
 if(!chat||ev.todo&&main){f.pause();main?main.scrollIntoView({block:chat?'center':'start'}):d.scrollTop=0}
 convRestore(d,first.event_id,f.pause);
}
