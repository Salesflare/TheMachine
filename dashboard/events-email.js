// The messages behind each card, read in a dialog. HTML renders in a sandboxed frame:
// no scripts, forms or navigation of the dashboard; links open outside (events-email-frame.js).
const originals=new Map(),emailViews=new Map(),around=new Map();  // around: what was said around a to-do's source message
const fileSize=b=>!b?'':b<1024?b+' B':b<1048576?Math.round(b/1024)+' KB':(b/1048576).toFixed(1)+' MB';
// A mailing list's rewrite as people say it: Google Groups' "'Sam Lee' via Sales" is "Sam Lee via Sales", and a group named
// after its address ("info@acme.com readers") is that address (assistant.group_sender).
const groupSender=v=>{const m=/^'(.+)' via (.+)$/.exec(v);if(!m)return v;const at=/^[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+/.exec(m[2].trim());return `${m[1].trim()} via ${at?at[0]:m[2].trim()}`};
const sender=v=>groupSender(String(v||'').replace(/\s*<[^>]+>/,'').replace(/^"|"$/g,'').trim())||String(v||'');
const linkify=t=>html`${String(t??'').split(/(https?:\/\/[^\s<>"']+[^\s<>"'.,;:!?)\]])/g).map((x,i)=>i%2?html`<a href="${x}" target="_blank" rel="noreferrer">${x}</a>`:x)}`;
const apiURL=path=>new URL(path,document.baseURI).href;
// Any card built from collected messages can show them, including older cards without a source line.
const eventIds=s=>{try{return Array.isArray(s.event_ids)?s.event_ids:JSON.parse(s.event_ids||'[]')}catch{return []}};
// Each service by its own logo (dashboard.html --i-*): where a to-do came from and what its prepared step goes out on.
// An email or a calendar change by the account's service: Google's own logo; Outlook and the rest the plain envelope.
const svcOf=id=>(state?.connectors||[]).find(c=>c.id===id)?.service||'';
const VIA_NAME={gmail:'Gmail',mail:'Email',slack:'Slack',whatsapp:'WhatsApp',telegram:'Telegram',signal:'Signal',linkedin:'LinkedIn',x:'X',intercom:'Intercom',gdocs:'Google Docs',file:'Doc',gcal:'Google Calendar',cal:'Calendar',handoff:'Hand off',browser:'Browser',github:'GitHub'};
// On a button that already says what it does, the logo is only a picture (hidden from screen readers).
const viaIco=(k,quiet)=>k?quiet?html`<i class="via-ico via-${k}" aria-hidden="true"></i>`:html`<i class="via-ico via-${k}" role="img" aria-label="${t(VIA_NAME[k]||service(k)||'The source')}" title="${t(VIA_NAME[k]||service(k)||'The source')}"></i>`:'';
const STEP_VIA={finish:'browser'};for(const k of ['slack','whatsapp','telegram','signal','linkedin','x','intercom','teams','linear','handoff'])STEP_VIA[k]=k;
// A final step on GitHub that runs with gh or a GitHub MCP server (github_route.py) shows GitHub's logo, else the browser.
// Mail and calendar steps by their account: Gmail or Outlook, Google or Outlook Calendar, else the plain line icon
const mailVia=svc=>['gmail','outlook'].includes(svc)?svc:'mail',calVia=svc=>svc==='calendar'?'gcal':svc==='outlook_calendar'?svc:'cal';
const actionVia=a=>a?.kind==='finish'&&['gh','mcp'].includes(a.via)?'github':['email','email_demo'].includes(a?.kind)?mailVia(svcOf(a.account_id)):a?.kind==='calendar'?calVia(svcOf(a.account_id)):['doc_write','doc_reply'].includes(a?.kind)?(a.provider==='microsoft'?'docs':a.provider==='notion'||svcOf(a.account_id)==='notion'?'notion':'gdocs'):STEP_VIA[a?.kind]||'';
// A to-do's source by the message its line names (views.source_marks), never another one's; else by the line's words
const srcHead=s=>(/^Source:\s*([^·\n]+)/i.exec(s.source_line||'')?.[1]||'').trim();
const cardViaIcon=s=>{const v=srcHead(s),svc=(Array.isArray(s.account_ids)?s.account_ids:(()=>{try{return JSON.parse(s.account_ids||'[]')}catch{return []}})()).map(svcOf),m=s.source_mark,k=m&&sourceMark(m.kind,m.account_id,m.app);
 if(/^your fleet$/i.test(v))return 'handoff';
 if(k&&k!=='source'&&!(k==='mail'&&isEmail(s)))return k==='imap'?'mail':k;  // an email on an unlisted account: by its links
 const named=lineNamed(v);if(named)return named;
 if(isEmail(s)||/^(email|gmail|outlook|mail)\b/i.test(v))return (s.original_urls||[]).some(u=>/^https:\/\/mail\.google\.com\//.test(u))||svc.includes('gmail')&&!svc.includes('outlook')?'gmail':svc.includes('outlook')||(s.original_urls||[]).some(u=>/^https:\/\/outlook\./.test(u))?'outlook':'mail';
 // The Machine's own by its mark, whatever account carried it. A source the line doesn't name takes its account's
 // mark only when every account agrees.
 const marks=[...new Set(svc.map(x=>x==='calendar'?'':monoKey(x)).filter(Boolean))];
 return /^the machine$/i.test(v)?'gateway':/note/i.test(v)?'note':/calendar/i.test(v)?calVia(svc.find(x=>/calendar/.test(x))):marks.length===1?marks[0]:'chat'};
// The source a line's first word names
const lineNamed=v=>{const w=v.toLowerCase().replace(/^(microsoft|google) /,'').split(/[^a-z]/)[0];
 return w==='doc'||w==='suggested'?'gdocs':w==='meet'?'google_meet':/^(slack|whatsapp|telegram|signal|linkedin|x|intercom|teams|zoom|github|stripe|salesflare|salesforce|trello|shortcut|notion|linear)$/.test(w)?w:''};
// A card the owner added has their own words as its only signal until the review links an email: nothing to open yet.
const hasOriginal=s=>Boolean(s.source_line||(!['owner','machine'].includes(s.origin)&&eventIds(s).length)||(s.original_urls||[]).length);  // machine: an update's note, no thread
// A meeting's notes lead ("Source: notes from Board meeting", meeting_mail.py): not an email, even with its notes mail among the originals
// and the message the line names decides: a WhatsApp line with an email among the rest is not one
const isEmail=s=>s.source_mark?.kind?/^(gmail|email)\./.test(s.source_mark.kind):/^Source: email/.test(s.source_line||'')||!/^Source: notes from /.test(s.source_line||'')&&!lineNamed(srcHead(s))&&(s.original_urls||[]).some(u=>/^https:\/\/(mail\.google\.com|outlook\.(office|office365|live)\.com)\//.test(u));
const originalsFor=id=>{if(!originals.has(id))originals.set(id,request('api/originals?id='+id).then(r=>{around.set(id,r.around||null);return r.originals}).catch(e=>{originals.delete(id);throw e}));return originals.get(id)};
// How each kind of message reads (its header, text, a chat as one thread) is the lazy part 'msgview' (events-message.js):
// the viewer loads it with the message, so the first load doesn't carry it.
// Files attached to this card's email draft, as links that open over the Tailscale dashboard.
const draftFileLinks=(id,files)=>html`${(files||[]).map(a=>html`<a class="attachment" href="${'api/draft-attachment?id='+encodeURIComponent(id)+'&sha='+encodeURIComponent(a.sha256)}" target="_blank" rel="noreferrer">${CLIP}${a.name}<small>${fileSize(a.size)}</small></a>`)}`;
const draftFiles=s=>{const seen=new Set();return taskActions(s).filter(a=>['email','email_demo'].includes(a.kind)).flatMap(a=>a.attachments||[]).filter(a=>!seen.has(a.sha256)&&seen.add(a.sha256))};
const draftFilesBlock=s=>{const files=draftFiles(s);return files.length?html`<div class="draft-files"><h3>Attached to your draft</h3><div class="attachments">${draftFileLinks(s.id,files)}</div></div>`:''};
const emailViewFor=(id,ev)=>{const key=id+':'+ev;if(!emailViews.has(key))emailViews.set(key,request(`api/email?id=${id}&event=${encodeURIComponent(ev)}`).catch(e=>{emailViews.delete(key);return {html:'',failed:e?.status!==404||!!e.retry}}));return emailViews.get(key)};
// Cards on screen read their email ahead, quietly: two at a time when the browser is idle, each card once, the last
// PREFETCH_KEEP kept. Opening one is then instant.
const PREFETCH_KEEP=30,prefetchQueue=[],prefetched=new Set();let prefetching=0;
const idle=f=>(window.requestIdleCallback||(g=>setTimeout(g,200)))(f);
function trim(map){while(map.size>PREFETCH_KEEP)map.delete(map.keys().next().value)}
function prefetchNext(){while(prefetching<2&&prefetchQueue.length){const id=prefetchQueue.shift();prefetching++;
 idle(async()=>{try{const list=await originalsFor(id),first=list[0];if(first?.kind==='email')await emailViewFor(id,first.event_id);trim(originals);trim(emailViews);trim(around)}catch{prefetched.delete(id)}finally{prefetching--;prefetchNext()}})}}
// A to-do's source sits behind Details: the to-do itself coming into sight reads its original ahead.
const prefetchSeen=window.IntersectionObserver?new IntersectionObserver(entries=>{for(const e of entries){if(!e.isIntersecting)continue;prefetchSeen.unobserve(e.target);const id=e.target.dataset.id||e.target.querySelector('[data-original="read"][data-id]')?.dataset.id;
 if(id&&!prefetched.has(id)&&!originals.has(id)){prefetched.add(id);prefetchQueue.push(id)}}prefetchNext()},{rootMargin:'100px'}):null;
let prefetchScan=0;if(prefetchSeen)new MutationObserver(()=>{cancelAnimationFrame(prefetchScan);prefetchScan=requestAnimationFrame(()=>{for(const b of document.querySelectorAll('[data-original="read"][data-id]'))if(!prefetched.has(b.dataset.id))prefetchSeen.observe(b.closest('.card-details')?b.closest('article'):b)})}).observe(document.body,{childList:true,subtree:true});
const mailDialog=title=>{const d=$('#email-dialog');$('#email-title').textContent=title||t('Original');setHTML($('#email-content'),html`<p class="muted">Loading…</p>`);if(!d.open)d.showModal()};
// What it shows (emailOpen) is in the lazy 'emailframe' part (events-email-frame.js), with the frame it reads in.
async function openEmail(id,o){if(!lazyIn('emailframe'))await lazyPart('emailframe');return emailOpen(id,o)}
// The link to an event in its own calendar: Google Calendar, Outlook, or another one
const calOpenLabel=(url,acct)=>{let h='';try{h=new URL(url).hostname}catch{}const s=svcOf(acct);return /(^|\.)google\.com$/.test(h)||s==='calendar'?'Open in Google Calendar ↗':/(^|\.)(outlook\.(com|office\.com|office365\.com|live\.com)|office\.com|live\.com)$/.test(h)||s==='outlook_calendar'?'Open in Outlook ↗':'Open in calendar ↗'};
