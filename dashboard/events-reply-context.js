// A lazy part (dashboard_parts.LAZY 'replyctx'): the conversation over the reply window's box (openReply in
// events-reply-window.js), so a reply is written with what was said in view, as a chat app or a mail app has it. It
// reads as the message viewer reads it (events-message.js, part 'msgview', from the viewer's own api/originals and its
// cache): a chat as its thread, an email's thread folded with the one answered open. It opens scrolled to the newest,
// and scrolling up reads older ones, as the viewer's Show earlier does. It takes the height the box leaves, so the box
// stays in reach with a phone's keyboard open (events-reply-context.css).
async function replyContext(id){const key='event='+id,d=$('#send-dialog');let list;
 try{[list]=await Promise.all([lazyPart('emailframe').then(()=>originals.get(key)||eventsFor(key,{ids:[id]})),lazyPart('msgview')])}catch(e){errCaught(e);return}
 if(!d.open||sendDraft?.event!==id||!list[0]||$('#send-ctx'))return;
 const [first]=list,box=make('div',{id:'send-ctx',class:'send-ctx'});let more,busy;
 const draw=()=>{const near=nearOf(key,list),all=[...near.before,first,...near.after].sort((a,b)=>Date.parse(a.occurred_at)-Date.parse(b.occurred_at));more=near.earlier;
  if(isChat(first)){setHTML(box,chatThreadHTML(all.filter(isChat),{main:[first.event_id],quiet:true,head:false}));return}
  // the one answered as the viewer opens it, its subject left to the window's own Subject line
  setHTML(box,html`${all.map((o,i)=>o.own?html`<div class="email email-main" data-msg="${i}">${messageHTML(o,'',i,o.title)}</div>`:emailRow(o,i))}`);
  box.querySelectorAll('[data-msg]').forEach(x=>{const fill=()=>{if(x.open!==false)fillMessage(x,all[+x.dataset.msg],'')};fill();x.addEventListener('toggle',fill)})};
 // older ones, near the top or while there is nothing to scroll yet; what was in view stays in view
 const older=async()=>{const c=around.get(key),from=c?.before.find(o=>o.event_id!=null)?.event_id??c?.event_id;
  if(!more||busy||from==null||box.scrollTop>80&&box.scrollHeight>box.clientHeight)return;busy=true;
  try{const r=(await request(`api/originals?${key}&before=${encodeURIComponent(from)}`)).around,seen=new Set(c.before.map(o=>o.event_id));
   c.before=[...(r?.before||[]).filter(o=>o.event_id==null||!seen.has(o.event_id)),...c.before];c.earlier=Boolean(r?.earlier);
   const h=box.scrollHeight;draw();box.scrollTop+=box.scrollHeight-h}catch(e){errCaught(e);more=false}busy=false;older()};
 // the newest in view, also once the keyboard shrinks the conversation
 const end=()=>{box.scrollTop=box.scrollHeight},seen=new ResizeObserver(end);
 // the box: a chat's a line or two, an email's a few more, each growing as it's typed in (events-reply-context.css)
 const text=$('#send-body'),grow=()=>{text.style.height='auto';text.style.height=Math.min(text.scrollHeight+2,Math.round(innerHeight*.4))+'px'};
 draw();box.onscroll=older;$('#send-editor').before(box);text.rows=1;text.addEventListener('input',grow);grow();end();seen.observe(box);older();
 d.addEventListener('close',()=>{seen.disconnect();box.remove();text.removeEventListener('input',grow);text.style.height='';text.removeAttribute('rows')},{once:true})}
// The window couldn't open (the message can't be answered, the Machine didn't answer): it opens with only why, over
// whatever is open (the message viewer), where a toast would sit behind it unseen
function replyFail(why){const d=$('#send-dialog');if(d.open)d.close();
 for(const x of ['send-step','send-recipients','send-bounce','send-files','send-ask','send-editor','send-preview','send-subject-label','send-confirm','send-later','send-edit','send-ask-open','send-mailapp','send-fine'])$('#'+x).hidden=true;
 $('#send-head').replaceChildren();$('#send-title').textContent=t('Reply');$('#send-act').hidden=false;$('#send-cancel').textContent=t('Close');$('#send-error').textContent=why;d.showModal()}
