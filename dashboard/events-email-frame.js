// A lazy part (dashboard_parts.LAZY 'emailframe'): the messages dialog and an email's HTML in its sandboxed frame.
// events-email.js loads it through lazyPart('emailframe') when a to-do's messages are first opened.
// An HTML email reads as its sender drew it, as Gmail shows it: its own colors, tables and pictures (a card it centers
// at its own width stays centered), a light card on a dark page, never with its colors turned. One that says it has a
// dark look of its own (its color-scheme or a prefers-color-scheme rule) gets the dark page to draw it on. On the dark
// page the card keeps a margin of white around what the mail draws, also when its body asks for none; on the light one
// the mail is drawn on the page itself, from the text's edge, as a text mail is.
const dark=()=>document.documentElement.dataset.theme!=='light';
const DARK_OK=/color-scheme[^;>]*dark|prefers-color-scheme\s*:\s*dark/i;
// The color under the frame, so the page shows around the card: the html's own color is the page's (else the body's
// white would fill the whole frame).
const under=e=>{for(;e;e=e.parentElement){const c=getComputedStyle(e).backgroundColor;if(!/^transparent$|, 0\)$/.test(c))return c}return '#fff'};
// local: nothing from outside loads (a mail opened from Spam cleanup: a tracking pixel would tell the sender the address is live)
function emailDoc(html,images,id,ev,local,page){
const doc=html.replace(/cid:([^"'\s)>]+)/gi,(m,c)=>{const p=images[c]??images[decodeURIComponent(c)];return p===undefined?m:new URL(`api/attachment?id=${id}&event=${encodeURIComponent(ev)}&part=${encodeURIComponent(p)}`,document.baseURI).href});
return `<!doctype html><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src ${location.origin}${local?'':' https:'} data:; style-src 'unsafe-inline'; font-src${local?'':' https:'} data:"><meta name="referrer" content="no-referrer"><base target="_blank"><style>${dark()&&DARK_OK.test(html)?'html{background:#16191d;color-scheme:dark}body{color:#e6e3dc}a{color:#BCCBA8}':`html{background:${page};color-scheme:light}body{color:#202124;${dark()?'background:#fff;border-radius:8px;padding:18px!important':'padding:0!important'}}`}body{margin:0;padding:18px;box-sizing:border-box;font:15px/1.5 system-ui,-apple-system,sans-serif;overflow-wrap:anywhere}img{max-width:100%;height:auto}table{max-width:100%}
</style>`+doc}
// A link in an email opens outside: a new tab, or the phone's browser in the app. The app's WebView has no windows, so
// a new-tab link goes to the top page, which the frame's sandbox (no top navigation) blocks: the dashboard opens it.
// Only http(s) and mailto, never the dashboard's own addresses; no opener, no referrer.
const mailLink=h=>{try{const u=new URL(h);return /^(https?|mailto):$/.test(u.protocol)&&u.origin!==location.origin?u.href:''}catch{return ''}};
function openMailLink(e){const a=e.target.closest?.('a[href]');if(!a||e.button||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
 // A jump inside the email.
 if(a.getAttribute('href').startsWith('#'))return;
 e.preventDefault();const url=mailLink(a.href);
 if(url)Object.assign(document.createElement('a'),{href:url,target:'_blank',rel:'noopener noreferrer'}).click()}
function emailFrame(box,view,o,id){
const frame=document.createElement('iframe');frame.className='email-frame';frame.title='Email';frame.setAttribute('sandbox','allow-same-origin allow-popups allow-popups-to-escape-sandbox');frame.referrerPolicy='no-referrer';
frame.style.visibility='hidden';frame.style.colorScheme=dark()&&DARK_OK.test(view.html)?'dark':'light';
const adjust=lazyPart('mailfit').then(()=>mailFit,()=>null);
// The frame takes the email's own height. Templates tie theirs to the frame's (html,body{height:100%!important},
// min-height:100vh): measured as drawn, the frame stayed as small as it started, or grew with every fit. So html and
// body get their natural height (inline !important outranks the email's own), and the email is measured in a frame of
// no height (no vh to fill), its box holding its place meanwhile so nothing above it scrolls.
// The sandbox runs no script, so check from the parent while drawing. Skip the initial about:blank document
// and stop checking as soon as the email markup is parsed (or the frame is removed).
function ready(){if(!frame.isConnected)return;const doc=frame.contentDocument;
 if(doc?.URL!=='about:srcdoc'||doc.readyState==='loading')return requestAnimationFrame(ready);
 const root=doc.documentElement;doc.addEventListener('click',openMailLink);
 for(const el of [root,doc.body])el.style.cssText+=';height:auto!important;min-height:0!important;max-height:none!important;overflow:'+(el===root?'hidden':'visible')+'!important';
 // On the light page from the text's edge: a card centered a few pixels narrower than the frame (its own width) gets a
 // frame of its width, so its edge is the text's, not a step in from it; one centered well inside stays centered
 if(!dark()){const W=root.clientWidth;let l=W,r=W;for(const e of doc.body.querySelectorAll('*')){const b=e.getBoundingClientRect();if(b.width&&b.width<W-1){l=Math.min(l,b.left);r=Math.min(r,W-b.right)}}
  if(l>.5&&l<=24&&Math.abs(l-r)<=1)frame.style.width=`calc(100% - ${2*l}px)`}
 let tables;const fit=()=>{tables?.();box.style.minHeight=frame.offsetHeight+'px';frame.style.height='0';
  const h=Math.max(root.scrollHeight,doc.body.scrollHeight,80);frame.style.height=Math.min(h,20000)+'px';box.style.minHeight='';
  root.style.setProperty('overflow-y',h>20000?'auto':'hidden','important')};  // longer than the frame gets: the rest scrolls in it
 adjust.then(f=>{if(f&&frame.isConnected){tables=f(doc);fit()}});
 fit();frame.style.visibility='';new ResizeObserver(fit).observe(doc.body);doc.fonts?.ready.then(fit)}
 frame.srcdoc=emailDoc(view.html,view.images||{},id,o.event_id,o.local,under(box));box.replaceChildren(frame);requestAnimationFrame(ready)}
// The reply window's thread (gmThread, events-reply-gmail.js): each email's body as the viewer draws it, its HTML in
// this frame, else its text (mailText), and a text body that is HTML in the frame too (mailMarkup, the lazy part
// 'mailhtml'). A folded one's is read as it opens, and its line under the sender ([data-gist]) is its words, never tags.
async function mailBodies(list,mails){await lazyPart('mailhtml');for(const b of list.querySelectorAll('.email-body[data-ev]')){const o=mails.find(x=>String(x.event_id)===b.dataset.ev),d=b.closest('details');if(!o)continue;
 const said=String(o.body||'').trim(),m=mailMarkup(said),g=d?.querySelector('[data-gist]');if(g)g.textContent=(m?new DOMParser().parseFromString(m,'text/html').body.textContent:said).replace(/\s+/g,' ').trim().slice(0,140);
 const fill=async()=>{const v=await emailViewFor('',o);v.html||m?emailFrame(b,v.html?v:{html:m},o,''):setHTML(b,mailText(said))};
 d&&!d.open?d.addEventListener('toggle',fill,{once:true}):fill()}}
// The message viewer: one message opened by itself (ev: {ids, title, raw, local, run, todo}, openOriginal in
// events-list.js) that can't be answered from here, with what was said around it. ev.ids: the newest last; several
// are the new ones of one row, all marked. ev.run: a Graph row that is itself a conversation (chatThreadHTML's options),
// with nothing in it marked. ev.todo: a to-do's messages (todoOpen, events-todo-open.js), read by the to-do's id (id),
// each of them marked "This to-do".
const eventsFor=(id,ev)=>{const last=ev.ids.at(-1),r=request('api/originals?'+(ev.ids.length>1?`events=${ev.ids}&near=${last}`:'event='+last)).then(({originals:list,around:c})=>{
 const own=new Map(list.map(o=>[o.event_id,Object.assign(o,{own:true,raw:!!ev.raw,local:!!ev.local})])),first=own.get(last)||list[0];own.delete(first?.event_id);
 // the row's other messages take their place in what is around, each as it is when opened (an email's HTML and files)
 const place=l=>l.map(o=>{const m=own.get(o.event_id);own.delete(o.event_id);return m?{...o,...m}:o});
 if(c){c.before=place(c.before);c.after=place(c.after);if(c.opened)c.opened=place(c.opened);for(const x of ev.run?[]:c.rest||[]){x.items=[...place(x.before),...x.ids.filter(i=>own.has(i)).map(i=>own.get(i)),...place(x.after)];x.ids.forEach(i=>own.delete(i))}}
 // one that failed (the Machine away) isn't kept: opened again, it's asked again (as originalsFor)
 around.set(id,c||null);return first?[first,...own.values()]:[]}).catch(e=>{originals.delete(id);throw e});originals.set(id,r);return r};
const relatedHTML=(list,id,at)=>list.length?html`<h3 class="email-earlier">${t(['{} related message','{} related messages'],list.length)}</h3>${list.map(o=>html`<details class="email" data-msg="${at(o)}"><summary>${sender(o.from)||kindLabel(o.kind)} · ${mailDay(o.occurred_at)}</summary>${messageHTML(o,id,at(o))}</details>`)}`:'';
async function emailOpen(id,{keep,ev}){const box=$('#email-content'),todo=ev.todo,error=msg=>setHTML(box,html`<p class="muted">${msg}</p>`);
let list;try{[list]=await Promise.all([originals.get(id)||eventsFor(id,ev),...['msgview','mailtext','rx','msgcall','msgticks','threadend','replywin','convpeople'].map(lazyPart)])}catch(e){errCaught(e);return error(e.message)}
if(!list.length)return error(t('The original is no longer available.'));
const [first,...rest]=list,near=nearOf(id,list),all=[...list,...near.before,...near.after],at=o=>all.indexOf(o),src=todo?id:'';
if(first.kind==='calendar'&&!(todo&&rest.length)&&!first.raw){openMeeting(first.event_id,ev.title);return}  // the meeting itself
// titled by the conversation or message, not by the row or to-do it was opened from
const shown=ev.run&&ev.title||viewTitle(first)||ev.title||t('Original');if(!keep)$('#email-title').textContent=shown;
const mark=todo?'':t(ev.ids.length>1?'New messages':'This message');  // '': "This to-do" (chatThreadHTML)
const wire=()=>{box.querySelectorAll('details.email').forEach(d=>wireMessage(d,all[+d.dataset.msg],src));
 box.querySelector('[data-convo-earlier]')?.addEventListener('click',e=>showEarlier(id,e.currentTarget,ev));for(const b of box.querySelectorAll('[data-slack-open],[data-slack-later]'))b.onclick=()=>slackOpen(id,b,()=>emailOpen(id,{keep:true,ev}),box);if(!keep)openThreadEnd(box,id,ev,first,near,emailOpen)};
const chat=isChat(first),related=relatedHTML(chatRelated(rest,chat?all:[]),src,at),bar=ev.read==='spam'?html`<div class="ed-actions">${first.reply?html`<button type="button" class="ghost" data-reply="${first.event_id}">${t('Reply')}</button>`:''}<span class="grow"></span><button type="button" class="primary" data-rt-notspam="${first.event_id}">${t('Not spam')}</button></div>`:replyBar(first);
// A chat: its conversation as one thread, with what was said around it (its other conversations after it); anything else still as related messages
if(chat){const main=near.main??first.event_id,marks=todo&&!near.before.length&&!near.after.length?[main]:ev.ids;  // a to-do that is the whole chat: its main one
 setHTML(box,html`${chatThreads(all).map((c,i)=>chatThreadHTML(c,{main:marks,mark,...(c.some(o=>o.event_id===main)?{earlier:near.earlier,slack:near.slack}:{}),titled:!ev.run&&!i,...ev.run}))}${near.rest.map(x=>chatThreadHTML(x.items,{main:marks,mark,head:false,titled:!x.thread}))}${related}${bar}`);
 return wire()}
// An email: the thread's earlier mail folded above it and the replies below, the opened one open and marked
const threaded=near.earlier||near.before.length||near.after.length;
setHTML(box,html`${near.earlier?earlierButton():''}${near.before.map(o=>emailRow(o,at(o)))}<div class="email${threaded?' email-main':''}" data-msg="0"${threaded?html` aria-label="${mark||t('The message this to-do is about')}"`:''}>${messageHTML(first,src,0,shown)}</div>${near.after.map(o=>emailRow(o,at(o)))}${related}${chatThreads(rest).map(c=>chatThreadHTML(c))}${bar}`);
fillMessage(box.querySelector('[data-msg="0"]'),first,src);wire()}
// The channel label shared by the conversation header and Conversation info.
const ciKind=({kind,group})=>{const k=SOURCE_KINDS.sends[kind]?.name||'';return group===true?t(kind==='slack'?'{} channel':'{} group',k):k};
const replyInfoItem=d=>Object.assign(replyMenuButton(t('Conversation info'),replyDial('M12 11v5m0-8h.01')),{showIf:()=>!self.ibDocked?.(d)});
const viewMore=event=>lazyRun('viewer',()=>ciViewer(event));
