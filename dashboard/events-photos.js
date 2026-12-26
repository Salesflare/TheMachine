// WhatsApp photos the Machine read (machine/sources/whatsapp_images.py): a thumbnail where its message shows (a to-do, its chat,
// Messages), and a tap opens it large in its own dialog over the rest. Small ones come inline (data:), the rest from
// api/whatsapp-photo; only those two, never another link. On a WhatsApp connection: Read photos (off until the owner
// turns it on, work chats) and Also in personal chats. Its own style sheet (dashboard.html stays small enough to scan).
document.head.append(Object.assign(document.createElement('style'),{id:'wa-photos',textContent:`
.wa-photos{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0 2px}
.wa-photo{display:block;padding:0;border:1px solid var(--border);border-radius:10px;background:var(--sunken);overflow:hidden;cursor:zoom-in;width:112px;height:112px;min-height:0;line-height:0}
.wa-photo img{width:100%;height:100%;object-fit:cover;display:block}
.wa-photo:focus-visible{outline:2px solid var(--mint);outline-offset:2px}
.wa-reads{display:grid;gap:6px;margin:8px 0}.wa-read{display:flex;align-items:center;justify-content:space-between;gap:12px;font-size:.85rem;color:var(--muted);cursor:pointer}
.wa-read small{display:block;font-size:var(--fs-xs,.78rem);color:var(--muted);opacity:.85}.wa-read .lookup-switch{min-height:0;box-shadow:inset 0 0 0 1px var(--border)}.wa-read .lookup-switch[aria-checked=true]{background:var(--mint)}
`}));
const PHOTO_DATA=/^data:image\/(?:jpeg|png|webp);base64,[A-Za-z0-9+/]+=*$/;
// Images the owner added (machine/chat_files.py: New to-do, a share, the chat) show the same way: a thumbnail, tap for full size.
const photoSrc=p=>PHOTO_DATA.test(p?.src||'')?p.src:/^wp_[0-9a-f]{20}$/.test(p?.id||'')?'api/whatsapp-photo?id='+p.id+(p.sharp?'&sharp=1':''):/^cf_[0-9a-f]{20}$/.test(p?.id||'')?'api/chat-file?id='+p.id:'';
const photoThumb=p=>{const u=photoSrc(p),w=+p?.width,h=+p?.height;return u?html`<button type="button" class="wa-photo" data-photo="${u}" data-alt="${p.alt||''}" aria-label="${t('Open the photo')}"><img src="${u}" alt="${p.alt||t('Photo')}" loading="lazy" decoding="async"${w>0&&h>0?html` width="${w}" height="${h}"`:''}></button>`:''};
const photoThumbs=(list,most=4)=>(list||[]).some(photoSrc)?html`<div class="wa-photos">${list.slice(0,most).map(photoThumb)}</div>`:'';
// A file's name as the owner reads it, for every file they added: its own name, unless a camera, phone or screenshot
// tool made one up (PXL_20261112_175613197.jpg, IMG_0042.jpg, Screenshot 2026-11-12 at 18.56.13.png, a pasted image):
// then what it is, "Photo" for an image, else its kind ("PDF"). The file keeps its real name on download and in mail.
const MADE_UP_NAME=/^(?:pxl|img|image|mvimg|dsc[fn]?|dcim|photo|pic|picture|screenshot|screen ?shot|scan|whatsapp image|signal|pasted image)?[\s_~().-]*(?:\d[\s\d_~().-]*(?:at[\s\d_~().-]*)?(?:wa\d+)?(?:\.[a-z]+)?)?$/i;
const madeUpName=name=>{const stem=String(name||'').replace(/\.[a-z0-9]{1,5}$/i,'').trim();return !stem||/^[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}$/i.test(stem)||MADE_UP_NAME.test(stem)};
const fileLabel=f=>!madeUpName(f?.name)?String(f.name):/^image\//.test(f?.type||'')?t('Photo'):((String(f?.name||'').match(/\.([a-z0-9]{1,5})$/i)||[])[1]||'').toUpperCase()||String(f?.name||'');
const filePhotos=fs=>(fs||[]).filter(f=>/^image\//.test(f?.type||'')).map(f=>({id:f.id,alt:fileLabel(f)}));
document.addEventListener('click',e=>{const b=e.target.closest?.('button.wa-photo');if(!b)return;e.preventDefault();e.stopPropagation();lazyRun('photozoom',()=>openPhoto(b.dataset.photo,b.dataset.alt))},true);
// The WhatsApp connection's switches, under Details like its other switches (machine.app.whatsapp_images.whatsapp_photos_action):
// Read photos (work chats), then Also in personal chats once it is on. Plain rows: the label, the switch.
function photosRow(c){const p=c.photos;if(c.service!=='whatsapp'||!p||c.shared_by)return '';
 const row=(field,on,label,note)=>html`<label class="wa-read"><span>${t(label)}${note?html`<small>${t(note)}</small>`:''}</span><button type="button" class="lookup-switch" role="switch" aria-checked="${on?'true':'false'}" aria-label="${t(label)}" data-wa-photos="${c.id}" data-field="${field}"></button></label>`;
 return html`<div class="wa-reads">${row('read',p.read,'Read photos and voice notes','Receipts, screenshots and voice notes in work chats.')}${p.read?row('personal',p.personal,'Also in personal chats',''):''}</div>`}
document.addEventListener('click',async e=>{const b=e.target.closest?.('[data-wa-photos]');if(!b||b.disabled)return;
 const c=(state.connectors||[]).find(x=>x.id===b.dataset.waPhotos),p={...(c?.photos||{})};p[b.dataset.field]=b.getAttribute('aria-checked')!=='true';if(!p.read)p.personal=false;
 b.disabled=true;try{const r=await connectPost('whatsapp_photos',{account:b.dataset.waPhotos,read:!!p.read,personal:!!p.personal});if(c)c.photos=r.result||r;b.setAttribute('aria-checked',p[b.dataset.field]?'true':'false');toast(t('Saved'));setTimeout(refresh,300)}
 catch(err){errCaught(err);toast(err.message,true)}finally{b.disabled=false}});
