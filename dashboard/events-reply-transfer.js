// Only File objects count as attachments. On a mixed paste, leave the text to the editor and take only image files.
// The email editor's own plain-text paste handler runs first, so an attachment error replaces any stale error.
function replyTransfer(d,chat,s){const allowed=SOURCE_KINDS.sends[s.kind].files,editor=$(chat?'#send-body':'#send-rich-body'),
 ac=new AbortController(),o={signal:ac.signal,capture:true},
 hint=allowed?make('div',{class:'reply-drop',hidden:''},make('span',{},t('Drop to attach'))):null;
 if(hint)d.append(hint);
 let depth=0;
 // Pin the overlay to the visible pane, even when the email thread itself scrolls.
 const mark=()=>{if(!hint?.hidden)return;const r=d.getBoundingClientRect();
   for(const p of ['top','left','width','height'])hint.style[p]=r[p]+'px';hint.hidden=false},
  clear=()=>{depth=0;if(hint)hint.hidden=true},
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
  if(!text)e.preventDefault();if(files.length)take(files.map(replyPastedFile))},{signal:ac.signal});
 const bind=target=>{for(const type of ['dragenter','dragover','dragleave','drop'])target.addEventListener(type,e=>{
  const data=e.dataTransfer;if(!data?.types.includes('Files'))return;
  if(type==='dragleave')return --depth<=0&&clear();
  if(type==='dragenter')return depth++;
  e.preventDefault();
  if(type==='dragover'){data.dropEffect='copy';return mark()}
  clear();e.stopPropagation();if(data.files.length){s.openCompose?.();take([...data.files])}},o)};
 bind(d);
 // HTML mail has its own document; its drag events don't bubble through the conversation.
 d.addEventListener('load',({target})=>{if(target.contentDocument)bind(target.contentDocument)},o);
 d.addEventListener('close',()=>{ac.abort();hint?.remove()},{once:true});
 return allowed}
