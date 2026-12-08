// A lazy part (dashboard_parts.LAZY 'replyctx'): the conversation over the reply window's box (openReply in
// events-reply-window.js), so a reply is written with what was said in view, as a chat app or a mail app has it. It
// reads as the message viewer reads it (events-message.js, part 'msgview', from the viewer's own api/originals and its
// cache): a chat's last messages as its thread, an email's thread folded with the one answered open. It scrolls on its
// own and gives way to the box, so the box stays in reach with a phone's keyboard open (events-reply-context.css).
const REPLY_SHOWN=8;
async function replyContext(id){const key='event='+id,d=$('#send-dialog');let list;
 try{[list]=await Promise.all([lazyPart('emailframe').then(()=>originals.get(key)||eventsFor(key,{ids:[id]})),lazyPart('msgview')])}catch(e){errCaught(e);return}
 if(!d.open||sendDraft?.event!==id||!list[0]||$('#send-ctx'))return;
 const [first]=list,near=nearOf(key,list),box=make('div',{id:'send-ctx',class:'send-ctx'});
 const all=[...near.before,first,...near.after].sort((a,b)=>Date.parse(a.occurred_at)-Date.parse(b.occurred_at)).slice(-REPLY_SHOWN);
 if(isChat(first))setHTML(box,chatThreadHTML(all.filter(isChat),{main:[first.event_id],quiet:true,head:false}));
 // the one answered as the viewer opens it, its subject left to the window's own Subject line
 else{setHTML(box,html`${all.map((o,i)=>o.own?html`<div class="email email-main" data-msg="${i}">${messageHTML(o,'',i,o.title)}</div>`:emailRow(o,i))}`);
  box.querySelectorAll('[data-msg]').forEach(x=>{const fill=()=>{if(x.open!==false)fillMessage(x,all[+x.dataset.msg],'')};fill();x.addEventListener('toggle',fill)})}
 // the message answered in view, also once the keyboard shrinks the box: a chat's newest at the bottom, an email open at its top
 const main=box.querySelector('.email-main'),end=()=>{box.scrollTop=main?main.offsetTop:box.scrollHeight},seen=new ResizeObserver(end);
 $('#send-editor').before(box);end();seen.observe(box);d.addEventListener('close',()=>{seen.disconnect();box.remove()},{once:true})}
