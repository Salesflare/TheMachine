// A lazy part (dashboard_parts.LAZY 'replyctx'): the conversation with the reply window's box (openReply in
// events-reply-window.js), so a reply is written with what was said in view, as a chat app or a mail app has it, from
// the message viewer's own api/originals and its cache (events-message.js, part 'msgview'). A chat's thread fills the
// window over the box, newest at the bottom, and scrolling up reads older ones, as the viewer's Show earlier does; it
// gives way as a phone's keyboard opens (events-reply-context.css). An email's thread sits under the box as its quoted
// history, one page with it, and scrolling down reads older ones (replyBox's mailQuote, events-reply-box.js).
async function replyContext(id){const key='event='+id,d=$('#send-dialog');let list;
 try{[list]=await Promise.all([lazyPart('emailframe').then(()=>originals.get(key)||eventsFor(key,{ids:[id]})),lazyPart('msgview'),lazyPart('mailtext'),lazyPart('replybox'),lazyPart('rx'),lazyPart('msgcall'),lazyPart('threadend')])}catch(e){errCaught(e);return}
 if(!d.open||sendDraft?.event!==id||!list[0]||$('#send-ctx'))return;
 const [first]=list,chat=isChat(first),td=d.todo,box=make('div',{id:'send-ctx',class:'send-ctx'}),sc=chat?box:$('#send-editor'),content=chat?box.appendChild(make('div')):box,added=[];let more,busy;
 const draw=()=>{const near=nearOf(key,list),all=[...near.before,first,...near.after,...added].sort((a,b)=>Date.parse(a.occurred_at)-Date.parse(b.occurred_at)).concat(box.pend||[]);more=near.earlier;
  box.mails=box.mix?.(all)||all;setHTML(content,chat?chatThreadHTML(box.mails.filter(isChat),{main:td?.ids||[first.event_id],quiet:!td,head:false}):mailQuote([...all].reverse()));self.replySentMark?.(box)};box.rd=draw;d.ctx=box;
 // older ones, near the far end or while there is nothing to scroll yet; what was in view stays in view
 const older=async()=>{const c=around.get(key),from=c?.before.find(o=>o.event_id!=null)?.event_id??c?.event_id;
  if(!more||busy||from==null||!box.offsetParent||(chat?sc.scrollTop:sc.scrollHeight-sc.scrollTop-sc.clientHeight)>80&&sc.scrollHeight>sc.clientHeight)return;busy=true;
  try{const r=(await request(`api/originals?${key}&before=${encodeURIComponent(from)}`)).around,seen=new Set(c.before.map(o=>o.event_id));
   c.before=[...(r?.before||[]).filter(o=>o.event_id==null||!seen.has(o.event_id)),...c.before];c.earlier=Boolean(r?.earlier);
   const h=sc.scrollHeight;draw();if(chat)sc.scrollTop+=sc.scrollHeight-h}catch(e){errCaught(e);more=false}busy=false;older()};
 // a chat's box: a line, growing as it's typed in (an email's page grows by itself)
 const text=$('#send-body'),grow=()=>{text.style.height='auto';text.style.height=Math.min(text.scrollHeight+2,Math.round(innerHeight*.4))+'px'};
 draw();sc.addEventListener('scroll',older);if(chat)$('#send-editor').before(box);else $('#send-rich').after(box);sendDraft.key=chat?`reply|${first.kind}|${first.chat}`:key;replyBox(d,chat,box);
 // new ones as they come; a Slack channel's redrawn whole, so each keeps its Reply in thread and a sent one its synced copy
 text.rows=1;text.addEventListener('input',grow);grow();if(chat)followReply(d,box,content,id,rows=>{added.push(...rows);if(box.mix)return draw();box.mails.push(...rows);appendChat(content.firstElementChild,rows)},td||d.ibJump);older();
 d.addEventListener('close',()=>{sc.removeEventListener('scroll',older);box.remove();text.removeEventListener('input',grow);text.style.height='';text.removeAttribute('rows')},{once:true})}
// The window couldn't open (the message can't be answered, the Machine didn't answer): it opens with only why, over
// whatever is open (the message viewer), where a toast would sit behind it unseen
function replyFail(why){const d=$('#send-dialog');if(d.open)d.close();
 for(const x of 'step recipients bounce files ask editor preview subject-label confirm later edit ask-open mailapp fine'.split(' '))$('#send-'+x).hidden=true;
 $('#send-head').replaceChildren();$('#send-title').textContent=t('Reply');$('#send-act').hidden=false;$('#send-cancel').textContent=t('Close');$('#send-error').textContent=why;d.showModal()}
