// Only File objects count as attachments. On a mixed paste, leave the text to the editor and take only image files.
// The email editor's own plain-text paste handler runs first, so an attachment error replaces any stale error.
function replyFileTip(){return t('Attach, paste, or drop files')}

function replyTransfer(d,chat,s){const allowed=SOURCE_KINDS.sends[s.kind].files,editor=$(chat?'#send-body':'#send-rich-body'),
 ac=new AbortController(),o={signal:ac.signal},isFile=e=>e.dataTransfer?.types.includes('Files');
 let depth=0;
 const mark=on=>d.classList.toggle('reply-drop',!!on&&!!allowed),
  clear=()=>{depth=0;mark(false)},
  take=files=>{if(allowed)s.addFiles(files);else $('#send-error').textContent=t('Files go by WhatsApp or email only')};
 // Linux WebKitGTK omits images from the paste event. Read image items within the real paste gesture.
 const read=async()=>{try{
  const files=[];for(const item of await navigator.clipboard.read()){
   const type=item.types.find(t=>t.startsWith('image/'));if(type)files.push(replyPastedFile(new File([await item.getType(type)],'',{type})));
   if(files.length>allowed)break}
  if(files.length&&d.open&&sendDraft===s)take(files)
 }catch{}};
 d.addEventListener('paste',e=>{if(!editor.contains(e.target))return;
  const data=e.clipboardData;if(!data?.files.length){if(e.isTrusted&&self.machineDesktop&&navigator.userAgent.includes('Linux'))read();return}
  const text=data.getData('text/plain'),mixed=text||data.getData('text/html')||data.getData('text/uri-list'),
   files=[...data.files].filter(f=>!mixed||f.type.startsWith('image/'));
  if(!text)e.preventDefault();if(files.length)take(files.map(replyPastedFile))},o);
 d.addEventListener('dragenter',e=>{if(isFile(e)){depth++;mark(true)}},o);
 d.addEventListener('dragover',e=>{if(isFile(e)){e.preventDefault();e.dataTransfer.dropEffect='copy';mark(true)}},o);
 d.addEventListener('dragleave',e=>{if(isFile(e)&&--depth<=0)clear()},o);
 d.addEventListener('drop',e=>{clear();if(!isFile(e))return;
  e.preventDefault();e.stopPropagation();const files=[...e.dataTransfer.files];
  if(files.length){s.openCompose?.();take(files)}},{...o,capture:true});
 d.addEventListener('close',()=>{ac.abort();clear()},{once:true});
 return allowed}

// Clipboard screenshots are commonly unnamed or called image.png. Keep a real filename when the clipboard has one.
function replyPastedFile(f){if(!f.type.startsWith('image/')||f.name&&!/^image(?:\.[^.]+)?$/i.test(f.name))return f;
 const d=new Date(),p=n=>String(n).padStart(2,'0'),
  stamp=`${d.getFullYear()}-${p(d.getMonth()+1)}-${p(d.getDate())} ${p(d.getHours())}.${p(d.getMinutes())}`,
  ext=f.type.slice(6).split('+')[0].replace(/^jpeg$/,'jpg');
 return new File([f],t('Pasted image {}',stamp)+'.'+ext,{type:f.type})}
