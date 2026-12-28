// A lazy part (dashboard_parts.LAZY 'replyattach'): files in the reply window, and an email's Forward
// (message_reply_send in machine/app/message_reply.py, docs/help/people.md). replyMore runs it.
// - Only where its send path carries files (SOURCE_KINDS.sends files, machine/kinds.py: how many one message takes), so
//   no paperclip fails on Send. A chat (WhatsApp): a paperclip inside the pill on the right, a camera next to it on a
//   phone; one file, what's typed under it its caption, as WhatsApp sends it. An email: a paperclip in the toolbar, the
//   camera beside it on a phone, up to five files. Intercom: as a chat, up to five files with the words.
// - The camera goes while there are words in the box, as in WhatsApp, so the pill keeps room to type (the box's
//   placeholder gone: events-reply-attach.css, which also drops a tap's leftover hover). The capture input opens the
//   camera through Android's MachineChrome or iOS's WKWebView. The paperclip's input has no capture attribute.
// - Each file uploads at once (machine/chat_files.py, under this window's own key) and shows over the box as a chip with ×,
//   as the to-do chat's do; Send takes them with the words, approved and sent as any reply is. Closed unsent, they go.
// - Forward, beside Reply under an email's thread: a new email, not in the thread, To empty, "Fwd:" before the subject,
//   the email under the words as Gmail forwards it (under •••), its files as chips. Send waits for those (off if they
//   can't be read) and takes exactly the ones shown; its words are kept apart from a reply's.
function replyAttach(d,chat,box,go,most){const s=sendDraft,one=most<2,key=[...crypto.getRandomValues(new Uint8Array(8))].map(b=>b.toString(16).padStart(2,'0')).join(''),
  text=$('#send-body'),rich=$('#send-rich-body'),editor=chat?text:rich,tray=make('div',{class:'reply-tray',hidden:''}),ac=new AbortController(),o={signal:ac.signal},err=$('#send-error');
 let files=[],got=0;
 const busy=()=>files.some(f=>f.state==='up'),
  ready=()=>{if(chat&&files.length)go.disabled=busy()||!one&&!text.value.trim()},
  draw=()=>{const at=[...tray.children].indexOf(document.activeElement.parentElement);
   setHTML(tray,chatTrayHTML(files,'ra-x'));tray.hidden=!files.length;ready();
   if(at>=0)(tray.children[Math.min(at,files.length-1)]?.lastElementChild||editor).focus()},
  forget=list=>{for(const f of list)if(f.id&&!f.orig)sharePost('chat_file_remove',{draft:key,id:f.id}).catch(()=>{})},
  add=s.addFiles=list=>{err.textContent='';
   for(const f of one?list.slice(0,1):list){const name=chatFileName(f),img=CHAT_IMAGE.test(name),why=chatFileProblem(f,name);if(why){err.textContent=why;continue}
    if(one){forget(files);files=[]}else if(files.filter(x=>!x.orig).length>=most){err.textContent=t('A message can carry up to {} files.',most);break}
    const item={key:crypto.randomUUID(),name,size:f.size,type:img?f.type||'image/png':'file',url:'',state:'up'};files.push(item);
    (async()=>{try{const url=await chatDataUrl(f);if(img)item.url=url;draw();
      const r=await chatUpload({draft:key},name,url);
      item.id=r.id;if(!files.includes(item))return forget([item]);Object.assign(item,{name:r.name,type:r.type,state:'ok'})}
     catch(e){errCaught(e);files=files.filter(x=>x!==item);err.textContent=`${name}: ${e.message}`}draw()})()}
   draw();editor.focus()},
  btn=(label,ico,cam)=>{const b=make('button',{type:'button',class:cam?'reply-clip reply-cam':'reply-clip','aria-label':label,title:cam?label:t('Attach, paste, or drop files')});setHTML(b,ico);
   b.onclick=()=>{const i=make('input',{type:'file',hidden:'',accept:cam?'image/*':CHAT_ACCEPT});if(cam)i.setAttribute('capture','environment');i.multiple=!one;
    i.onchange=()=>{add([...i.files]);i.remove()};d.append(i);i.click()};return b},
  put=s.fileButtons=[btn(t('Attach a file'),CLIP)];
 if(matchMedia('(pointer:coarse)').matches)put.push(btn(t('Take a photo'),CAMERA,1));
 if(chat){$('#send-body-label').parentNode.append(...put);$('#send-editor').before(tray)}  // in the pill
 else{$('#send-rich .mail-tools').append(...put);$('#send-rich').append(tray)}
 tray.addEventListener('click',e=>{const picked=e.target.closest('[data-ra-x]')?.dataset.raX,i=files.findIndex(f=>f.key===picked);if(i<0)return;
  forget(files.splice(i,1));draw();text.dispatchEvent(new Event('input'))},o);
 text.addEventListener('input',ready,o);
 d.addEventListener('keydown',e=>{if(e.target===text&&e.key==='Enter'&&busy()){e.preventDefault();e.stopPropagation()}},{capture:true,signal:ac.signal});
 // what Send takes (replySend)
 s.hasFiles=()=>files.length;
 s.carries=()=>one&&s.hasFiles()||s.forward;
 s.attach=()=>{if(busy()||s.forward&&!got)throw Error(t('Wait for the files to upload.'));const up=files.filter(f=>!f.orig).map(f=>f.id);
  return {...up.length?{draft:key,files:up}:{},...s.forward?{forward:true,keep:files.filter(f=>f.orig).map(f=>f.orig)}:{}}};
 s.sent=()=>{files=[];draw()};
 const hold=on=>{for(const b of [go,$('#send-confirm'),$('#send-later')])b.disabled=on};
 s.forwardTo=async()=>{if(s.forward)return;s.forward=true;hold(true);s.key+='|fwd';
  const p=s.sendTo(),head=$('#send-head'),subj=String(s.subject||'').replace(/^(\s*(re|fwd?|aw|sv)\s*:\s*)+/i,'');
  for(const f of ['to','cc','bcc'])p[f].length=0;s.people={to:[],cc:[],all:false};$('#send-subject').value=t('Fwd: {}',subj);
  if(head.querySelector('[data-f=cc]'))head.querySelector('[data-more]')?.click();s.rowsAre?.();sendHeader('to');setHTML(box,'');
  lazyRun('kept',()=>{const e=s.forward&&ktGet(s.key);if(e?.v&&!rich.textContent.trim()){s.putRows?.(e.v.r);mailLoad(e.v.b,false)}});
  try{const r=await sharePost('message_reply',{event:s.event,forward:true}),q=r.quote;if(sendDraft!==s||!s.forward)return;
   setHTML(box,html`<div class="reply-fwd"><p>${q.wrote}${q.forward.map(line=>html`<br>${line}`)}</p>${mailText(q.text.trim())}</div>`);  // under •••, as it goes (message_reply_send)
   files=[...r.files.map(f=>({...f,key:'o'+f.id,orig:f.id,type:'file',state:'ok'})),...files];got=1;draw();hold(false);r.clipped&&sendFine(t('Only the first part of the email goes with it.'))}
  catch(e){errCaught(e);err.textContent=e.message}};
 s.unforward=()=>{s.forward=false;s.key=s.key.slice(0,-4);files=files.filter(f=>!f.orig);hold(false);draw()};  // back to a reply (gmBox's reply mode)
 d.addEventListener('close',()=>{ac.abort();forget(files);files=[];hold(false);for(const x of [...put,tray,...d.querySelectorAll('input[type=file][hidden]')])x.remove()},{once:true})}

// Clipboard screenshots are commonly unnamed or called image.png. Keep a real filename when the clipboard has one.
function replyPastedFile(f){if(!f.type.startsWith('image/')||f.name&&!/^image(?:\.[^.]+)?$/i.test(f.name))return f;
 const d=new Date(),p=n=>String(n).padStart(2,'0'),stamp=`${localDay(d)} ${p(d.getHours())}.${p(d.getMinutes())}`,
  ext=f.type.slice(6).split('+')[0].replace(/^jpeg$/,'jpg');
 return new File([f],t('Pasted image {}',stamp)+'.'+ext,{type:f.type})}
