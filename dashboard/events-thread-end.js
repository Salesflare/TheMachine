document.head.append(make('style',{},`
.thread-pinned{overflow-anchor:none}
button.thread-new:not([hidden]){position:sticky;bottom:12px;z-index:4;display:flex;align-items:center;gap:6px;flex:none;width:max-content;height:32px;min-height:0;margin:-32px auto 0;padding:0 12px;border:1px solid var(--border-strong);border-radius:999px;background:var(--surface);color:var(--text);font-size:var(--fs-xs);box-shadow:0 2px 8px #0002}
.thread-new>span{translate:0 1.5px}
`));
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
 return {changed(draw){scrolled();const y=sc.scrollTop;draw();if(pinned)end();else{pending=true;pill.hidden=false;top=sc.scrollTop=y}},
  pause:()=>set(false),stop(){ro.disconnect();sc.removeEventListener('scroll',scrolled);pill.remove();set(false)}}
}

// Use the dashboard's refresh rhythm. Each open view has one request in flight, paging from the last event it drew.
const threadReaders=new Map();
self.threadRefresh=()=>{if(!document.hidden)for(const read of threadReaders.values())read()};
function followThread(d,sc,content,anchor,last,draw){
 threadReaders.get(d)?.stop();
 const stick=stickToBottom(sc,content);let busy=false;
 const read=async()=>{if(!anchor||busy||!d.open||!content.isConnected)return;busy=true;
  try{const {after}=await request(`api/originals?event=${anchor}&after=${last}`);
   if(after?.length&&d.open&&threadReaders.get(d)===read){stick.changed(()=>draw(after));last=after.at(-1).event_id}}
  catch{}finally{busy=false}};
 read.pause=stick.pause;
 read.stop=()=>{d.removeEventListener('close',read.stop);threadReaders.delete(d);stick.stop()};
 d.addEventListener('close',read.stop,{once:true});threadReaders.set(d,read);return read;
}

// The reply window's chat (replyContext): newest at the bottom, new ones added as they come; from a to-do or an Inbox
// jump, the source message in the middle instead, also once the keyboard shrinks the window
function followReply(d,box,content,id,draw){const f=followThread(d,box,content,id,box.mails.at(-1).event_id,draw);if(!d.todo&&!d.ibJump)return;
 const mid=()=>{const r=box.querySelector('.convo-main,.convo-from')?.getBoundingClientRect();if(r)box.scrollTop+=r.top-box.getBoundingClientRect().top-(box.clientHeight-r.height)/2},seen=new ResizeObserver(mid);
 f.pause();mid();seen.observe(box);d.addEventListener('close',()=>seen.disconnect(),{once:true})}

// Leave the explicitly opened older message in view. Inbox rows and whole chats open at the end; an email at its top.
function openThreadEnd(box,id,ev,keep,first,near){
 if(keep)return;
 const d=box.closest('dialog'),main=box.querySelector('.convo-main,.convo-from,.email-main');threadReaders.get(d)?.stop();
 if(!ev||ev.raw||ev.local||!ev.run&&near.after.length){main?.scrollIntoView({block:main.matches('.email-main')?'start':'center'});return}
 const thread=box.querySelector('.convo'),last=near.after.at(-1)||first;
 const f=followThread(d,d,box,near.main,last.event_id,rows=>{
  around.get(id)?.after.push(...rows);
  if(isChat(first)&&thread){appendChat(box.querySelector('.convo'),rows);return}
  const bar=box.querySelector('.ed-actions'),htmlRows=htmlNodes(html`${rows.map(o=>emailRow(o,0))}`);
  [...htmlRows.children].forEach((el,i)=>el.addEventListener('toggle',()=>{if(el.open)fillMessage(el,rows[i],'')}));box.insertBefore(htmlRows,bar);
 });
 // an email at its top; a to-do's chat with its own message in view (new ones then show the pill)
 if(!isChat(first)||ev.todo&&main){f.pause();main?main.scrollIntoView({block:isChat(first)?'center':'start'}):d.scrollTop=0}
}

// Keep the bubbles already on screen (including images still loading) in the DOM when a batch arrives.
function appendChat(thread,items){
 const next=htmlNodes(chatThreadHTML(items,{head:false})).firstElementChild,source=thread.querySelector('.convo-source');
 next.querySelector('.convo-source')?.remove();
 // its first line is its day's: gone when the last day line shown (its class alone: not "In thread"; not a reaction's,
 // whose words are in a span of their own) says the same
 const f=next.firstElementChild;
 if(f&&f.textContent===[...thread.children].findLast(e=>e.className===f.className&&!e.querySelector('[translate]'))?.textContent)f.remove();
 for(const node of [...next.children])thread.insertBefore(node,source);
}
