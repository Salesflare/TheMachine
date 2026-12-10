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
const doc=html.replace(/cid:([^"'\s)>]+)/gi,(m,c)=>{const p=images[c]??images[decodeURIComponent(c)];return p===undefined?m:apiURL(`api/attachment?id=${id}&event=${encodeURIComponent(ev)}&part=${encodeURIComponent(p)}`)});
return `<!doctype html><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src ${location.origin}${local?'':' https:'} data:; style-src 'unsafe-inline'; font-src${local?'':' https:'} data:"><meta name="referrer" content="no-referrer"><base target="_blank"><style>${dark()&&DARK_OK.test(html)?'html{background:#16191d;color-scheme:dark}body{color:#e6e3dc}a{color:#BCCBA8}':`html{background:${page};color-scheme:light}body{color:#202124;${dark()?'background:#fff;border-radius:8px;padding:18px!important':'padding:0!important'}}`}body{margin:0;padding:18px;box-sizing:border-box;font:15px/1.5 system-ui,-apple-system,sans-serif;overflow-wrap:anywhere}html,body{height:auto!important;min-height:0!important}img{max-width:100%;height:auto}table{max-width:100%}
</style>`+doc}
// A link in an email opens outside: a new tab, or the phone's browser in the app. The app's WebView has no windows, so
// a new-tab link goes to the top page, which the frame's sandbox (no top navigation) blocks: the dashboard opens it.
// Only http(s) and mailto, never the dashboard's own addresses; no opener, no referrer.
const mailLink=h=>{try{const u=new URL(h);return /^(https?|mailto):$/.test(u.protocol)&&u.origin!==location.origin?u.href:''}catch{return ''}};
function openMailLink(e){const a=e.target.closest?.('a[href]');if(!a||e.button||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
 if(/^#/.test(a.getAttribute('href')))return;  // a jump inside the email
 e.preventDefault();const url=mailLink(a.href);
 if(url)Object.assign(document.createElement('a'),{href:url,target:'_blank',rel:'noopener noreferrer'}).click()}
function emailFrame(box,view,o,id){
const frame=document.createElement('iframe');frame.className='email-frame';frame.title='Email';frame.setAttribute('sandbox','allow-same-origin allow-popups allow-popups-to-escape-sandbox');frame.setAttribute('referrerpolicy','no-referrer');
frame.style.visibility='hidden';frame.style.colorScheme=dark()&&DARK_OK.test(view.html)?'dark':'light';const reveal=()=>{frame.style.visibility=''};setTimeout(reveal,1500);
// The frame takes the email's own height. Templates tie theirs to the frame's (html,body{height:100%!important},
// min-height:100vh): measured as drawn, the frame stayed as small as it started, or grew with every fit. So html and
// body get their natural height (inline !important outranks the email's own), and the email is measured in a frame of
// no height (no vh to fill), its box holding its place meanwhile so nothing above it scrolls.
frame.addEventListener('load',()=>{reveal();const doc=frame.contentDocument,root=doc?.documentElement;if(!doc?.body)return;doc.addEventListener('click',openMailLink);lazyPart('mailhtml').then(()=>foldQuotes(doc),()=>{})
 for(const el of [root,doc.body])for(const [k,v] of [['height','auto'],['min-height','0'],['max-height','none'],['overflow','visible']])el.style.setProperty(k,v,'important');
 const fit=()=>{box.style.minHeight=frame.offsetHeight+'px';frame.style.height='0';
  frame.style.height=Math.min(Math.max(root.scrollHeight,doc.body.scrollHeight,80),20000)+'px';box.style.minHeight=''};
 fit();new ResizeObserver(fit).observe(doc.body);doc.addEventListener('load',fit,true);doc.fonts?.ready.then(fit)});
frame.srcdoc=emailDoc(view.html,view.images||{},id,o.event_id,o.local,under(box));box.replaceChildren(frame)}
// The reply window's thread (events-reply-mail.js): each email's body as the viewer draws it, its HTML in this frame,
// else its text (mailText), and a text body that is HTML in the frame too (mailMarkup, the lazy part 'mailhtml'). A
// folded one's is read as it opens, and its line under the sender (its summary's last span) is its words, never tags.
async function mailBodies(list,mails){await lazyPart('mailhtml');for(const b of list.querySelectorAll('.email-body[data-ev]')){const o=mails.find(x=>String(x.event_id)===b.dataset.ev),d=b.closest('details');if(!o)continue;
 const said=String(o.body||'').trim(),m=mailMarkup(said),g=d?.firstElementChild.lastElementChild;if(g)g.textContent=(m?new DOMParser().parseFromString(m,'text/html').body.textContent:said).replace(/\s+/g,' ').trim().slice(0,140);
 const fill=async()=>{const v=await emailViewFor('',o.event_id);v.html||m?emailFrame(b,v.html?v:{html:m},o,''):setHTML(b,mailText(said))};
 d&&!d.open?d.addEventListener('toggle',fill,{once:true}):fill()}}
// The dialog with a to-do's messages (openEmail in events-email.js opens it once this part is in), or with one opened
// from anywhere else (ev: {ids, title, raw, local, run}, openOriginal in events-list.js): read the same way, with what was
// said around it. ev.ids: the newest last; several are the new ones of one row, all marked. ev.run: a Graph row that is
// itself a conversation (chatThreadHTML's options), with nothing in it marked.
const eventsFor=(id,ev)=>{const last=ev.ids.at(-1),r=request('api/originals?'+(ev.ids.length>1?`events=${ev.ids}&near=${last}`:'event='+last)).then(({originals:list,around:c})=>{
 const own=new Map(list.map(o=>[o.event_id,Object.assign(o,{own:true,raw:!!ev.raw,local:!!ev.local})])),first=own.get(last)||list[0];own.delete(first?.event_id);
 // the row's other messages take their place in what is around, each as it is when opened (an email's HTML and files)
 const place=l=>l.map(o=>{const m=own.get(o.event_id);own.delete(o.event_id);return m?{...o,...m}:o});
 if(c){c.before=place(c.before);c.after=place(c.after);for(const x of ev.run?[]:c.rest||[]){x.items=[...place(x.before),...x.ids.filter(i=>own.has(i)).map(i=>own.get(i)),...place(x.after)];x.ids.forEach(i=>own.delete(i))}}
 around.set(id,c||null);return first?[first,...own.values()]:[]});originals.set(id,r);return r};
const relatedHTML=(list,id,at)=>list.length?html`<h3 class="email-earlier">${t(['{} related message','{} related messages'],list.length)}</h3>${list.map(o=>html`<details class="email" data-msg="${at(o)}"><summary>${sender(o.from)||kindLabel(o.kind)} · ${localeDate(new Date(o.occurred_at),DL,{day:'numeric',month:'short'})}</summary>${messageHTML(o,id,at(o))}</details>`)}`:'';
async function emailOpen(id,{keep,ev}={}){const s=ev?null:state.suggestions.find(s=>s.id===id),box=$('#email-content'),files=s?draftFilesBlock(s):'';
if(!keep&&!ev)mailDialog(s?.title);
let list;try{[list]=await Promise.all([ev&&!keep?originals.get(id)||eventsFor(id,ev):originalsFor(id),lazyPart('msgview'),lazyPart('mailtext'),lazyPart('rx'),lazyPart('msgcall'),ev&&lazyPart('replywin')])}catch(e){errCaught(e);setHTML(box,html`<p class="muted">${e.message}</p>`);return}
if(!list.length){setHTML(box,html`${files}<p class="muted">The original is no longer available.</p>`);return}
const [first,...rest]=list,near=nearOf(id,list),all=[...list,...near.before,...near.after],at=o=>all.indexOf(o),src=ev?'':id,bar=ev?replyBar(first):'';
if(first.kind==='calendar'&&(ev||!rest.length)&&!first.raw&&!files){openMeeting(first.event_id,(ev||s)?.title);return}  // the meeting itself
// Opened by itself: titled by the message (an email's subject, a chat's conversation), not by the row it was opened from
const shown=ev?ev.run&&ev.title||viewTitle(first)||ev.title||t('Original'):s?.title;if(ev)$('#email-title').textContent=shown;
const mark=ev?t(ev.ids.length>1?'New messages':'This message'):'';
const wire=()=>{box.querySelectorAll('details.email').forEach(d=>{const fill=()=>{if(d.open)fillMessage(d,all[+d.dataset.msg],src)};fill();d.addEventListener('toggle',fill)});
 box.querySelector('[data-convo-earlier]')?.addEventListener('click',e=>showEarlier(id,e.currentTarget,ev))};
const inView=()=>{const main=box.querySelector('.convo-main,.convo-from,.email-main');if(!keep)main?.scrollIntoView({block:main.matches('.email-main')?'start':'center'})};
// A chat: its conversation as one thread, with what was said around it (its other conversations after it); anything else still as related messages
if(isChat(first)){const others=list.filter(o=>!isChat(o)),main=near.main??first.event_id,marks=ev?ev.ids:[main];
 setHTML(box,html`${files}${chatThreads([...list,...near.before,...near.after]).map((c,i)=>chatThreadHTML(c,{main:marks,mark,earlier:near.earlier&&c.some(o=>o.event_id===main),titled:ev&&!ev.run&&!i,...ev?.run}))}${near.rest.map(x=>chatThreadHTML(x.items.map(o=>({...o,thread:x.thread})),{main:marks,mark,plain:x.thread,head:false,titled:!x.thread}))}${relatedHTML(others,src,at)}${bar}`);
 wire();inView();return}
// An email: the thread's earlier mail folded above it and the replies below, the opened one open and marked
const threaded=near.before.length||near.after.length||near.earlier;
setHTML(box,html`${files}${near.earlier?earlierButton():''}${near.before.map(o=>emailRow(o,at(o)))}<div class="email${threaded?' email-main':''}" data-msg="0"${threaded?html` aria-label="${mark||t('The message this to-do is about')}"`:''}>${messageHTML(first,src,0,shown)}</div>${near.after.map(o=>emailRow(o,at(o)))}${relatedHTML(rest.filter(o=>!isChat(o)),src,at)}${chatThreads(rest).map(c=>chatThreadHTML(c))}${bar}`);
fillMessage(box.querySelector('[data-msg="0"]'),first,src);wire();inView()}
