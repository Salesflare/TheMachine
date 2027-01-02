// A lazy part (dashboard_parts.LAZY 'msshare'): the milestone's share dialog, which todos-milestone.js msShare loads
// when it opens. On a computer Share opens it straight away (a computer's own share sheet, like Windows', offers little
// for an image); on a phone it's there where no share sheet is. The image (Square or For links), Download image, Copy
// image (or, on a phone, Share image where the clipboard takes no image but a share sheet is there), and the text to
// post. Download is a blob: link, which a browser saves and the phone app takes (a data: link does nothing in a
// WebView); that WebView puts no image on the clipboard, so no Copy image there. What each button did shows in the
// dialog: a toast would sit under it. Capture (main-chat-capture.js) has the same dialog, with a picture of its own (msOpen).
const msCopyImage=()=>!msApp()&&isSecureContext&&!!(window.ClipboardItem&&navigator.clipboard?.write);
const msShareImage=()=>!msDesk()&&(msAppSheet()||msWebShare(new File([new Blob(['x'],{type:'image/png'})],'x.png',{type:'image/png'})));
// What is open: {sizes: [[its name here, its words], ...], draw(size) → a canvas, name(size) → the file's, alt, text: to post, more: what stands under the picture, drawn(): once a new one shows,
// said: a button did something, back: what gets the focus once it closes}
let msOf=null,msSize='',msShown=null,msShownUrl=null,msDrawing=0;
const msSay=(text,bad=false)=>{const p=$('#ms-share .ms-said');if(!p)return;p.textContent=text;p.hidden=!text;p.classList.toggle('bad',bad)};
// A copy or share that didn't work says so; on a computer it never falls back to the share sheet
const msNoSheet=async file=>{if(msDesk()||!await msSheet(file,msOf.text))msSay(t('That didn’t work here. Download the image instead.'),true)};
const msDialog=n=>msOpen({sizes:[['square',t('Square')],['wide',t('For links')]],draw:size=>msImage(n,size==='wide',msDark()),name:size=>msName(n,size==='wide'),alt:t('{} to-dos done',msNum(n)),text:msPost(n),back:'#milestone [data-ms-share]'});
async function msOpen(o){let d=$('#ms-share');
 if(!d){d=document.createElement('dialog');d.id='ms-share';d.setAttribute('aria-labelledby','ms-share-title');document.body.append(d);
  d.addEventListener('click',async e=>{const b=e.target.closest('button');if(e.target===d){d.close();return}if(!b)return;
   if(b.dataset.msSize!=null){msSize=b.dataset.msSize;msSay('');await msPreview();return}
   if(b.hasAttribute('data-ms-close-share'))return d.close();
   if(!b.closest('.ms-acts,.ms-post')||msOf.gone?.())return;
   const name=msOf.name(msSize),file=()=>new File([msShown],name,{type:'image/png'});msSay('');
   if(b.hasAttribute('data-ms-download')){const a=make('a',{href:msShownUrl,download:name});document.body.append(a);a.click();a.remove()}
   else if(b.hasAttribute('data-ms-copy-image')){try{await navigator.clipboard.write([new ClipboardItem({'image/png':msShown})]);msSay(t('Image copied.'))}catch{await msNoSheet(file())}}
   else if(b.hasAttribute('data-ms-share-image'))await msNoSheet(file());
   else if(b.hasAttribute('data-ms-copy-text')){try{await navigator.clipboard.writeText(msOf.text);msSay(t('Copied.'))}catch{msSay(t('Couldn’t copy. Select it and copy it yourself.'),true)}}});
  // closed (×, Esc, a click outside): focus back on the card's Share, which was disabled while the dialog opened
  d.addEventListener('close',()=>{msDrawing++;if(msShownUrl)URL.revokeObjectURL(msShownUrl);msShown=msShownUrl=null;const back=msOf.back;msOf=null;d.replaceChildren();document.querySelector(back)?.focus()})}
 msOf=o;msSize=o.sizes[0][0];const share=msShareImage()&&(!msCopyImage()||o.both);
 setHTML(d,html`<div class="snooze-heading"><h2 id="ms-share-title">${t('Share it')}</h2><button type="button" data-ms-close-share aria-label="${t('Close')}" title="${t('Close')}">×</button></div>
<div class="ms-sizes" role="group" aria-label="${t('Size')}">${o.sizes.map(([k,words])=>html`<button type="button" data-ms-size="${k}" aria-pressed="false">${words}</button>`)}</div>
<div class="ms-frame"><img class="ms-preview" alt="${o.alt}"></div>${o.more||''}
<div class="ms-acts"><button type="button" class="primary" data-ms-download autofocus>${t('Download image')}</button>${share?html`<button type="button" data-ms-share-image>${t('Share image')}</button>`:''}${msCopyImage()?html`<button type="button" data-ms-copy-image>${t('Copy image')}</button>`:''}</div>
<p class="ms-said" role="status" hidden></p>
${o.text?html`<div class="ms-post"><span>${t('Text to post')}</span><button type="button" class="quiet" data-ms-copy-text>${t('Copy text')}</button><p class="ms-post-text">${o.text}</p></div>`:''}`);
 await msPreview();if(msOf===o&&!d.open)d.showModal()}
// The image shown is the one every button uses, made a PNG once, so a tap acts at once (Safari and the phone app
// want the download or copy to follow the tap). While a new one is drawn the buttons wait: the one before it may show what was just hidden
async function msPreview(){const d=$('#ms-share'),o=msOf,now=++msDrawing,acts=d.querySelectorAll('.ms-acts button');acts.forEach(b=>b.disabled=true);
 const blob=await msBlob(await o.draw(msSize));if(now!==msDrawing)return;msShown=blob;if(msShownUrl)URL.revokeObjectURL(msShownUrl);
 msShownUrl=URL.createObjectURL(msShown);d.querySelector('.ms-preview').src=msShownUrl;acts.forEach(b=>b.disabled=false);
 d.querySelector('.ms-frame').className='ms-frame '+msSize;d.querySelectorAll('[data-ms-size]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.msSize===msSize)));o.drawn?.()}
