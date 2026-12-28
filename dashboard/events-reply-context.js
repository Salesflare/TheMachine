// A lazy part (dashboard_parts.LAZY 'replyctx'): the conversation with the reply window's box (openReply in
// events-reply-window.js), so a reply is written with what was said in view, as a chat app or a mail app has it, from
// the message viewer's own api/originals and its cache (events-message.js, part 'msgview'). A chat's thread fills the
// window over the box, newest at the bottom, and scrolling up reads older ones, as the viewer's Show earlier does; it
// gives way as a phone's keyboard opens (events-reply-context.css). An email's thread sits under the box as its quoted
// history, one page with it, and scrolling down reads older ones (replyBox's mailQuote, events-reply-box.js).
async function replyContext(id,hit=self.ibChatHit?.(id)||id){const key='event='+hit,d=$('#send-dialog');let list;
 try{list=await(originals.get(key)||eventsFor(key,{ids:[hit]}))}catch(e){errCaught(e);if(hit!==id)return replyContext(id);return}
 if(!d.open||sendDraft?.event!==id||!list[0]||$('#send-ctx'))return;
 // Use the snapshot for this opening only. Reopening gets new messages, including replies sent while it was closed.
 originals.delete(key);
 const [first]=list,chat=isChat(first),td=d.todo,box=make('div',{id:'send-ctx',class:'send-ctx'}),sc=chat?box:$('#send-editor'),content=chat?box.appendChild(make('div')):box,added=[];let more,busy;
 const draw=()=>{const near=nearOf(key,list),slack=near.slack,rows=replyRows(box,[...near.before,first,...near.after,...added]),all=chat?rows:reactsIn(rows);more=near.earlier;
  box.mails=box.mix?.(all)||all;setHTML(content,chat?chatThreadHTML(box.mails.filter(isChat),{main:td?.ids||[first.event_id],quiet:!td,head:false,slack}):mailQuote([...all].reverse()));self.replySentMark?.(box);box.cancelPosts?.()};box.rd=draw;d.ctx=box;
 // older ones, near the far end or while there is nothing to scroll yet; what was in view stays in view
 const older=async()=>{const c=around.get(key),from=c?.before.find(o=>o.event_id!=null)?.event_id??c?.event_id;
  if(!more||busy||from==null||!box.offsetParent||(chat?sc.scrollTop:sc.scrollHeight-sc.scrollTop-sc.clientHeight)>80&&sc.scrollHeight>sc.clientHeight)return;busy=1;
  try{const r=(await request(`api/originals?${key}&before=${encodeURIComponent(from)}`)).around,seen=new Set(c.before.map(o=>o.event_id));
   slackMerge(c,r?.threads);c.before=[...(r?.before||[]).filter(o=>o.event_id==null||!seen.has(o.event_id)),...c.before];c.earlier=Boolean(r?.earlier);
   const h=sc.scrollHeight;draw();if(chat)sc.scrollTop+=sc.scrollHeight-h}catch(e){errCaught(e);more=0}busy=0;older()};
 // a chat's box: a line, growing as it's typed in (an email's page grows by itself)
 const text=$('#send-body'),grow=()=>{text.style.height='auto';text.style.height=Math.min(text.scrollHeight+2,Math.round(innerHeight*.4))+'px'};
 draw();content.addEventListener('click',e=>{const b=e.target.closest('[data-slack-open],[data-slack-later]');if(b)slackOpen(key,b,draw,box)});sc.addEventListener('scroll',older);if(chat)$('#send-editor').before(box);else $('#send-rich').after(box);d.classList.add('ctx-on');sendDraft.named=`reply|${first.kind}|${first.chat}`;sendDraft.key=chat?`reply|${first.kind}|${sendDraft.thread}`:key;replyBox(d,chat,box);
 text.rows=1;text.addEventListener('input',grow);grow();if(chat)followReply(d,box,content,hit,rows=>{added.push(...rows);draw()},hit!==id);older();
 d.addEventListener('close',()=>{sc.removeEventListener('scroll',older);box.remove();d.classList.remove('ctx-on');text.removeEventListener('input',grow);text.style.height='';text.removeAttribute('rows')},{once:true})}
// The window couldn't open (the message can't be answered, the Machine didn't answer): it opens with only who it is with
// (its Inbox row's name), why and Try again (reply-failed hides the rest), over whatever is open (the message viewer),
// where a toast would sit behind it unseen
async function replyFail(why,id,inbox,todo){const d=$('#send-dialog'),b=make('button',{type:'button'},t('Try again')),c=d.classList;if(d.open)d.close();await d.closing;
 b.onclick=()=>{b.disabled=1;openReply(id,0,inbox,todo)};c.add('reply-failed');d.addEventListener('close',()=>c.remove('reply-failed'),{once:true});
 $('#send-title').textContent=$(`[data-ib-event="${id}"] b`)?.textContent||t('Reply');$('#send-error').replaceChildren(why,b);d.showModal()}
