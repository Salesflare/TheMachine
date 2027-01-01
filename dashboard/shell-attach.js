// A lazy part (dashboard_parts.LAZY 'attach'): what the + left of the message box opens on a phone or tablet (attachOpen, todos-chat-thread.js), in Chat, a
// to-do's chat and New to-do. A small menu over it: Camera, Photos, Files. All three end in the same tray as any file (add).
// The camera is a live view inside the app. Each press adds a picture of exactly what the view shows; ✓, Back or a tap beside it closes it.
// Its stream stops on closing, with the last picture there is room for, when the page goes to the background and on any error. It asks for
// video only, so a talk keeps its microphone, and a picture leaves the page as a chosen file does, never before.
// Where the app or browser gives no live view, the phone's own camera opens (a file input with `capture`). Our phone apps say they can
// with machinePhone.camera (mobile/www/inject.js).
const AT_ICO={photos:html`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5.5 4.5h13a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2h-13a2 2 0 0 1-2-2v-11a2 2 0 0 1 2-2zM4 17l4.8-4.8 3.4 3.4 2.6-2.6 5.2 5.2M15 9h.01"/></svg>`,
 sticker:html`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13 20H7a3 3 0 0 1-3-3V7a3 3 0 0 1 3-3h10a3 3 0 0 1 3 3v6zM13 20v-4a3 3 0 0 1 3-3h4M9 9.2h.01M15 9.2h.01M8.5 12.8a4 4 0 0 0 2.3 1.7"/></svg>`,
 back:html`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14.5 5.5L8 12l6.5 6.5"/></svg>`,done:html`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.7 4.7L19 7.5"/></svg>`,
 flip:html`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.5 11a7.6 7.6 0 0 1 13.6-3.6l1.9 2M20 4.6v4.8h-4.8M19.5 13a7.6 7.6 0 0 1-13.6 3.6l-1.9-2M4 19.4v-4.8h4.8"/></svg>`};
const atImages=CHAT_ACCEPT.split(',').filter(x=>x.startsWith('image/')).join();
function atPick(at,add,own){const i=make('input',{type:'file',hidden:'',accept:own?'image/*':atImages});if(own)i.setAttribute('capture','environment');else i.multiple=true;
 i.onchange=()=>{add([...i.files]);i.remove()};i.oncancel=()=>i.remove();at.append(i);i.click()}
// A window of ours that a tap beside it closes, like Esc and a phone's back do (shell-back.js)
function atDialog(id,label,body){const d=make('dialog',{id,'aria-label':label});setHTML(d,body);document.body.append(d);
 d.addEventListener('click',e=>{const r=d.getBoundingClientRect();if(e.target===d&&(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom))d.close()});
 d.addEventListener('close',()=>d.remove());return d}
// Shown right over the button that opened it, also once the keyboard has gone down
function atOver(d,btn){const place=()=>{const r=btn.getBoundingClientRect();if(!r.width)return;d.style.left=Math.max(8,Math.min(r.left-6,innerWidth-d.offsetWidth-8))+'px';d.style.top=Math.max(8,r.top-d.offsetHeight-18)+'px'};
 d.showModal();place();const moved=new ResizeObserver(place);moved.observe(btn.closest('.chat-box')||btn);addEventListener('resize',place);visualViewport?.addEventListener('resize',place);
 d.addEventListener('close',()=>{moved.disconnect();removeEventListener('resize',place);visualViewport?.removeEventListener('resize',place)})}
// pick: the robot's stickers (main-chat-stickers.js). A computer opens the menu only for those, without the camera and photos
function attachMenu(btn,file,add,have,pick){if($('#attach-menu'))return;
 const at=btn.closest('dialog')||document.body,row=(k,ico,word)=>html`<button type="button" data-at="${k}"><i>${ico}</i>${word}</button>`,
  d=atDialog('attach-menu',t('Add files'),html`${attachMany?html`${row('camera',CAMERA,t('Camera'))}${row('photos',AT_ICO.photos,t('Photos'))}`:''}${row('files',CLIP,t('Files'))}${pick?row('stickers',AT_ICO.sticker,t('Stickers')):''}`);
 d.addEventListener('click',e=>{const k=e.target.closest('[data-at]')?.dataset.at;if(!k)return;d.close();
  if(k==='files')file.click();else if(k==='stickers')lazyRun('stickers',()=>stickerPick(btn,pick));else if(k==='photos')atPick(at,add);else if(have()>=CHAT_LIMIT.count)toast(t('A message can carry up to {} files.',CHAT_LIMIT.count),true);else attachCamera(at,add,CHAT_LIMIT.count-have())});
 atOver(d,btn)}
async function attachCamera(at,add,room){const own=()=>atPick(at,add,true),media=navigator.mediaDevices;
 if(!media?.getUserMedia||(self.machinePhone?!machinePhone.camera:(await navigator.permissions?.query({name:'camera'}).catch(()=>0))?.state==='denied'))return own();
 const d=atDialog('attach-camera',t('Camera'),html`<video playsinline muted autoplay></video><div class="at-shots" aria-live="polite"></div><div class="at-none" hidden><button type="button" class="at-own">${CAMERA}${t('Take a photo')}</button></div>
  <div class="at-bar"><button type="button" class="at-x" aria-label="${t('Back')}">${AT_ICO.back}</button><button type="button" class="at-shoot" aria-label="${t('Take a photo')}" disabled></button><button type="button" class="at-flip" aria-label="${t('Switch camera')}" hidden>${AT_ICO.flip}</button></div>`),
  q=s=>d.querySelector(s),v=q('video'),shoot=q('.at-shoot'),flip=q('.at-flip'),away=()=>{if(document.hidden&&stream)shut()};
 let stream=null,front=false,turn=0,urls=[];
 const end=s=>s?.getTracks().forEach(x=>{x.onended=null;x.stop()}),stop=()=>{turn++;end(stream);stream=v.srcObject=null;shoot.disabled=true},shut=()=>{stop();d.close()},
 start=async()=>{stop();const mine=turn;flip.disabled=true;
  try{const s=await media.getUserMedia({video:{facingMode:{ideal:front?'user':'environment'},width:{ideal:2560},height:{ideal:1920}}});if(mine!==turn)return end(s);if(document.hidden){end(s);return shut()}
   stream=s;const [track]=s.getVideoTracks();track.onended=shut;v.classList.toggle('mirror',track.getSettings().facingMode==='user');v.srcObject=s;v.play().catch(()=>{});
   const all=await media.enumerateDevices().catch(()=>[]);flip.hidden=all.filter(x=>x.kind==='videoinput').length<2;flip.disabled=false}
  catch(e){if(mine!==turn)return;stop();const none=q('.at-none');
   // Our app, once it may ask for the camera, can't open the phone's own one either after a No: where to turn it on
   if(e?.name==='NotAllowedError'&&self.machinePhone?.camera){setHTML(none,html`<p>${t('The camera is off for The Machine.')}</p><button type="button" class="at-own">${t('Open settings')}</button>`);none.onclick=x=>{if(x.target.closest('button')){shut();machinePhone.settings().catch(()=>{})}}}
   // A No to the browser's question: the phone's own camera at once, or on a press when that question took too long for the browser to still count the first one
   else if(navigator.userActivation?.isActive===false)q('.at-own').onclick=()=>{shut();own()};else{shut();return own()}
   shoot.hidden=flip.hidden=true;none.hidden=false}};
 v.onloadeddata=()=>{shoot.disabled=!stream};
 shoot.onclick=()=>{const b=v.getBoundingClientRect(),W=v.videoWidth,H=v.videoHeight;if(!stream||!W)return;
  const k=Math.min(W/b.width,H/b.height),w=Math.round(b.width*k),h=Math.round(b.height*k),c=make('canvas');c.width=w;c.height=h;c.getContext('2d').drawImage(v,(W-w)/2,(H-h)/2,w,h,0,0,w,h);
  const now=new Date(),p=n=>String(n).padStart(2,'0'),name='IMG_'+localDay(now).replace(/-/g,'')+'_'+[now.getHours(),now.getMinutes(),now.getSeconds()].map(p).join('')+'.jpg',last=!--room;
  c.toBlob(f=>{if(!f)return;add([new File([f],name,{type:'image/jpeg'})]);if(!d.open)return;urls.push(URL.createObjectURL(f));q('.at-shots').append(make('img',{src:urls.at(-1),alt:t('Photo')}));
   const x=q('.at-x');x.classList.add('done');x.setAttribute('aria-label',t('Done (with the camera)'));setHTML(x,AT_ICO.done)},'image/jpeg',.9);
  if(last)shut();else v.animate([{opacity:.25},{opacity:1}],200)};
 q('.at-x').onclick=shut;flip.onclick=()=>{front=!front;start()};
 document.addEventListener('visibilitychange',away);for(const on of ['pagehide','hashchange'])addEventListener(on,shut);
 d.addEventListener('close',()=>{stop();document.removeEventListener('visibilitychange',away);for(const on of ['pagehide','hashchange'])removeEventListener(on,shut);urls.forEach(u=>URL.revokeObjectURL(u))});
 d.showModal();shoot.focus();start()}
