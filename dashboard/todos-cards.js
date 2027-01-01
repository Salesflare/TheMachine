// The files the owner made the to-do with (New to-do, a share): an image as a thumbnail that opens full size, like a
// WhatsApp photo it came from (events-photos.js), any other file as a chip that downloads it; each by fileLabel
const cardFiles=s=>{const docs=(s.files||[]).filter(f=>!/^image\//.test(f.type||''));
 return html`${photoThumbs([...filePhotos(s.files),...(s.photos||[]).slice(0,4)],9)}${docs.length?html`<div class="chat-files card-files">${docs.map(f=>html`<a class="agent-file via-file" href="api/chat-file?id=${encodeURIComponent(f.id)}" target="_blank" rel="noopener" download="${f.name}">${fileLabel(f)}</a>`)}</div>`:''}`};
// What a to-do's body says beyond its title (machine/text.py body_after_title, the same rule): '' when it only repeats
// the title (New to-do's own words, before the review fills it in), the rest when its first line or sentence is the
// title (Talk's title, then a note), else all of it. Case, spacing and punctuation don't count; a title cut short (…)
// keeps the whole body, which says it in full.
const bodyAfterTitle=(title,body)=>{const words=x=>[...String(x||'').matchAll(/[\p{L}\p{N}]+/gu)],head=String(title||'').trim(),text=String(body||'');
 const t=words(head),b=words(text),n=t.length;if(!n||b.length<n||t.some((w,i)=>w[0].toLowerCase()!==b[i][0].toLowerCase()))return text;if(b.length===n)return '';
 const end=b[n-1].index+b[n-1][0].length;return !/…$/.test(head)&&/[\n.!?:;…]/.test(head.slice(-1)+text.slice(end,b[n].index))?text.slice(end).replace(/^[\s.!?:;,…–—-]+/,''):text};
const NUDGE='Write a nudge',chasing=s=>s.labels?.accept===NUDGE&&s.preparation_status!=='blocked',DO_LABELS=['Do it',NUDGE,'Write reply','Write email','Write message','Write it'];
function cardBody(s,section){const asked=section==='Chat'?'':askedBody(s);if(asked)return asked;if(section!=='Chat'&&chasing(s))return html`${skillProposal(s)}${proposedSkillBox(s)}`;const named=resultLinks(s),parts=named.parts;let text=parts[0],lead='';
const m=text.match(/^\*\*([^*\n]+)\*\*(?:\s*\n([\s\S]+)|$)/);if(m&&(m[2]||parts.length>1)){lead=m[1];text=m[2]||''}
// no body that only repeats the title, only what follows it
parts[0]=lead||s.step_stopped?text:bodyAfterTitle(s.title,text);
const inline=v=>richText(v,true,{br:true,code:true,pieces:(x,mark)=>named.mark(cardLinks(x,s,mark),mark)});
const body=html`${lead?html`<p class="lead-line" translate="no">${inline(lead)}</p>`:''}${parts.map(p=>p.code==null?p.split(/\n\s*\n/).map(x=>x.trim()).filter(Boolean).map(x=>html`<p>${inline(x)}</p>`):html`<div class="md-value">${codeBlock(p.code)}<button type="button" class="quiet" data-copy-command="${p.code}" aria-label="${t('Copy code')}">${t('Copy')}</button></div>`)}`;
const proposal=html`${skillProposal(s)}${proposedSkillBox(s)}`;
// nothing more to say than the title
const plain=named.plain();if(!lead&&!plain.trim())return proposal;
// Short by default: the status line says where it stands; the rest folds behind Show more. A ready draft's card has one
// Show more, under the draft, that opens both (cardDrafted). The length only rules out a text too short to ever need it;
// whether it is really cut off is measured once drawn (clampKey).
const lines=2,rows=plain.split('\n').reduce((n,l)=>n+(l.trim()?Math.ceil(l.length/30):.6),0);
if(closed(s)||rows<=lines)return html`<div class="body" translate="no">${body}</div>${proposal}`;const open=expandedBodies.has(s.id),shared=section!=='Chat'&&cardDrafted(s);
return html`<div class="body${open?'':html` clamp`}" style="--lines:${lines}" data-clamp="${s.id}" translate="no">${body}</div>${shared?'':html`<button type="button" class="more" data-more="${s.id}" aria-expanded="${open}">${open?'Show less':'Show more'}</button>`}${proposal}`}
// For you says when a reply of the owner's is on its way
const sectionNote=(key,items)=>key==='foryou'&&items.some(snoozeChecks)?html`<p class="section-note">${t('Sending your reply…')}</p>`:'';
// A ready to-do with a draft to read: its summary and the first 3 lines of the draft, then one Show more for the rest
// Under 600px, as innerWidth<600 (scrollbar included) without reading innerWidth, which lays the page out again
// when anything changed since: once per to-do while the list is drawn
const DRAFT_NARROW=matchMedia('(max-width:599.98px)');
const DRAFT_LINES=3,draftRows=text=>{const per=DRAFT_NARROW.matches?34:64;return String(text).split('\n').reduce((n,l)=>n+(l.trim()?Math.ceil(l.length/per):0),0)};
// 4 lines still show whole
const draftFolds=(s,a)=>a.kind!=='finish'&&!(a.kind==='calendar'&&calMany(s))&&(a.state||s.action_status)?.status!=='sent'&&draftRows(draftText(a))>DRAFT_LINES+1;
const cardDrafted=s=>s.status==='prepared'&&!closed(s)&&taskActions(s).some(a=>DRAFT_KINDS.includes(a.kind)&&draftText(a)&&draftFolds(s,a));
const snoozedUntil=v=>localeDate(new Date(v),DL,{weekday:'short',day:'numeric',month:'short'})+t(' at {}',fmtHM(v));
// With a teammate who hasn't answered a handoff: Later is when it comes back to check in with them, not a snooze.
const checkinLabel=s=>'Check in with '+s.handoff_wait.name+' '+chatUntil(s.snoozed_until)+' if no answer';
// A message that waits for its time (Send later): when it goes, or that its conversation can't be read yet
const laterLine=s=>s.send_later.unread?t('Couldn’t check for a new message yet. Trying until {}.',fmtHM(s.send_later.until)):t('Sends {}',fmtDHM(s.send_later.send_at,{weekday:'short',day:'numeric',month:'short'}));
const backLabel=v=>t('Back {}',fmtDHM(v,{weekday:'short',day:'numeric',month:'short'}))+' · '+ago(v);
// The stored line ("Source: email from Sam · Tue, Oct 27 (+2 more)") in the UI language. Its date is written again in
// the UI language in the region's order, whichever language it was stored in (English since the server writes the
// words in English, the owner's language before: "di 27 okt" reads "Tue 27 Oct" in English).
const SRC_MON=(()=>{const m={};for(const row of ['jan feb mar apr may jun jul aug sep oct nov dec','jan feb mrt apr mei jun jul aug sep okt nov dec',
 'janv févr mars avr mai juin juil août sept oct nov déc','jan feb märz apr mai juni juli aug sep okt nov dez','ene feb mar abr may jun jul ago sept oct nov dic',
 'gen feb mar apr mag giu lug ago set ott nov dic','jan fev mar abr mai jun jul ago set out nov dez'])row.split(' ').forEach((w,i)=>{m[w]=i});return m})();
const sourceDay=d=>{const m=/^[\p{L}.]+,?\s+(?:([\p{L}]+)\.?\s+(\d{1,2})|(\d{1,2})\.?\s+(?:de\s+)?([\p{L}]+)\.?)$/u.exec(d);if(!m)return d;const mon=SRC_MON[(m[1]||m[4]).toLowerCase()];if(mon==null)return d;
 const now=new Date(),at=new Date(now.getFullYear(),mon,+(m[2]||m[3]),12);if(at-now>864e5*31)at.setFullYear(at.getFullYear()-1);return localeDate(at,DL,{weekday:'short',day:'numeric',month:'short'})};
// A line's parts: what and who, its day, how many more
const sourceParts=v=>/^(?:Source:\s*)?(.*?)(?: · ((?:(?! · ).)*?))?(?: \(\+(\d+) more\))?$/is.exec(v||'');
const sourceText=v=>{const [,head,day,more]=sourceParts(v),rt=/^your routine (.+)$/.exec(head),m=/^(.+?) (from|to) (.+)$/.exec(head),dm=/^Slack DM with (.+)$/.exec(head);
 const up=x=>x&&!/^i[A-Z]/.test(x)?x[0].toUpperCase()+x.slice(1):x;return up(rt?t('From your routine {}',rt[1]):head==='your Fleet'?t('From your Fleet'):dm?t('Slack DM with {} (a source)',dm[1]):m?m[2]==='to'?t('{} to {} (a message)',t(up(m[1])),m[3]):t('{} from {} (a source)',t(up(m[1])),m[3]):t(up(head)))+(day?' · '+sourceDay(day):'')+(more?' '+t('(+{} more) (a source)',more):'')};
// A routine's to-do (its draft, machine/app/routines.py): "From your routine Check what shipped", the name a link to that routine on
// the Routines page (#routines/<id>, routines-page.js openRoutineLink) while it is there. Its draft is the to-do's own text,
// so there is no original to read.
const routineSource=s=>{const r=s.routine,day=sourceDay(sourceParts(s.source_line)[2]||'');
 const name=r.live?html`<a class="rt-link" href="#routines/${r.id}" translate="no">${r.name}</a>`:html`<span translate="no">${r.name}</span>`;
 return html`<p class="source"><span class="src">${htmlT('From your routine {}',name)}${day?html` · <span class="src-date">${day}</span>`:''}</span></p>`};
// Its main source is a meeting's notes (meeting.notes, zoom.summary, google_meet.notes, ...: machine/kinds.py)
const notesTodo=s=>/\.(notes|summary)$/.test(s.source_mark?.kind||'')&&hasOriginal(s);
// the date never splits over two lines
const sourceHtml=v=>{const t=sourceText(v),i=t.lastIndexOf(' · ');return html`<span class="src">${i<0?t:html`${t.slice(0,i+3)}<span class="src-date">${t.slice(i+3)}</span>`}</span>`};
const syncError=v=>v==='android_feed_unavailable'?'Notification bridge unavailable':v==='android_offline'?'Phone disconnected':v==='android_notifications_unavailable'?'Android notifications unavailable':v==='android_needs_app'?'Connect your phone again, from The Machine app on it':v==='android_gateway_unavailable'?'Connection to The Machine unavailable':/^network/.test(v)?'Connection problem':v==='timeout'?'Connection timed out':/^slack(:HTTP_429|_ratelimited)$/.test(v)?'Slack rate limit':readableError(v);
// Error codes like linkedin_read_failed, in words: the source's name and what went wrong.
// A source stopped until the owner fixes it, or their organization's admin (microsoft_signin_blocked): said on its card, never a silent gap (telegram_store.ERRORS)
const TELEGRAM_STOP={telegram_logged_out:'Logged out of Telegram',telegram_app_blocked:'Telegram stopped accepting the app ID',signal_unlinked:'Signal unlinked this Machine',whatsapp_unlinked:'WhatsApp unlinked this Machine',signal_outdated:'Update The Machine for Signal',imessage_no_access:'Needs Full Disk Access on the Mac',microsoft_signin_blocked:'Blocked by your organization',search_console_site_required:'Choose your sites',connector_code:'Its code needs an update',rankshift_no_brand:'No brand to follow',trakkr_no_brand:'No brand to follow'};
function readableError(v){if(!v)return 'Sync error';const m=/^([a-z]+)[_:](.+)$/.exec(v),name=m?service(m[1]):'',what=m?m[2]:v;
// The service busy (google_meet_http:HTTP_503, docs_drive:HTTP_429): the service by its full name, which can have a _ in it
const busy=/:HTTP_(5\d\d|429)$/.exec(v);if(busy){const k=Object.keys(SERVICE_NAMES).filter(s=>v.startsWith(s)).sort((a,b)=>b.length-a.length)[0],who=k?SERVICE_NAMES[k]:t('The source');
 return busy[1]==='429'?t('{} asked to slow down',who):t('{} had a problem on its side',who)}
if(/signed_out$/.test(what))return name?'Signed out of '+name:'Signed out';
if(TELEGRAM_STOP[v])return TELEGRAM_STOP[v];
if(/:not_set_up$/.test(v))return 'Not set up yet';
if(/:not_installed$/.test(v))return t('{} needs a program that isn’t on this computer',name);
if(v==='docs_not_connected')return 'Reading docs needs its own OK';
if(v==='docs_no_signin')return 'Sign in with Microsoft for this address';
if(/^google_meet_(not_connected|signin_expired)$/.test(v))return 'Connect Google Meet again';
if(/^teams_(not_connected|signin_expired|not_granted)$/.test(v))return 'Connect Microsoft Teams again';
if(v==='teams_work_only')return 'Teams needs a work or school account';
if(/google_signin_expired/.test(what))return name?t('Google sign-in for {} expired',name):t('Google sign-in for this account expired');
if(/microsoft_signin_pending|microsoft_broker_busy/.test(v))return 'Microsoft is still setting up access; it retries by itself';
if(/microsoft_signin_expired/.test(what))return name?t('Microsoft sign-in for {} expired',name):t('Microsoft sign-in for this account expired');
// Any other mailbox over IMAP (machine/sources/imap_mail.py): what its mail server answered, in words
if(/^imap_auth_failed/.test(v))return 'The mail server refused the password';
// Calendars over CalDAV, a calendar link or Exchange Server (machine/sources/caldav_calendar.py, machine/sources/ics_feed.py, machine/sources/ews_calendar.py)
if(/^(caldav|ews)_auth_failed/.test(v))return 'The calendar server refused the password';
if(/^(caldav|ics|ews)_tls_failed/.test(v))return 'No secure connection to the calendar server';
if(/^(caldav|ics|ews)_unreachable/.test(v))return 'Couldn’t reach the calendar server';
if(/^ics_gone/.test(v))return 'The calendar link stopped working';
if(/^exchange_online/.test(v))return 'A Microsoft 365 mailbox: connect Outlook Calendar instead';
if(/^imap_tls_failed/.test(v))return 'No secure connection to the mail server';
if(/^imap_unreachable/.test(v))return 'Couldn’t reach the mail server';
if(/^imap_password_missing/.test(v))return 'No saved password for this mailbox';
if(/browser_busy$/.test(what))return 'The browser was busy with another read';
if(/browser_unreachable$/.test(what))return 'The browser stopped answering; it restarts by itself';
if(/browser_stalled$/.test(what))return 'The browser didn’t answer; it retries by itself';
if(/timeout$|^request_timeout:/.test(what))return t('{} was slow to answer',name||t('The source'));
if(/rate_?limit/.test(what))return t('{} asked to slow down',name||t('The source'));
if(/read_failed$|query_un/.test(what))return name?t('Couldn’t read {}',name):t('Couldn’t read the source');
// Slack's own trouble said as a label (slack_internal_error:users.info): the same as its 5xx
if(/^(HTTP_5|(internal_error|fatal_error|service_unavailable)(:|$))/.test(what))return t('{} had a problem on its side',name||t('The source'));
// Any other code (ms_todo_http:HTTP_400): its service and the kind of trouble, never the code itself
const k=Object.keys(SERVICE_NAMES).filter(s=>v==s||v.startsWith(s+'_')||v.startsWith(s+':')).sort((a,b)=>b.length-a.length)[0],who=SERVICE_NAMES[k];
if(!who)return 'Sync error';
if(/signin_expired|not_granted|not_connected|identity_mismatch|password_missing|auth_failed|key_rejected/.test(v))return t('Connect {} again',who);
if(/unreachable|network/.test(v))return t('Couldn’t reach {}',who);
return /HTTP_4\d\d$/.test(v)?t('{} turned down a request',who):t('Couldn’t read {}',who)}
// The tools underneath (gog, wacli, msgraph-cli, the OpenClaw feed) are never a name on screen: one of their keys from
// data reads as nothing, and the line says the source instead (the same list as machine/names.py INTERNAL)
const INTERNAL_NAME=/^(?:gog(?:cli)?|wacli|himalaya|msgraph(?:[-_]cli)?|openclaw|codex[-_]cli|gh|journald|maton|broker|api|rest|existing_\w+|[a-z]+[-_](?:feed|local|inbox|rest|store|mirror))(?:[-_][\w-]*)?$/i;
const service=v=>SERVICE_NAMES[v]||(INTERNAL_NAME.test(String(v||'').trim())?'':v);
// A blocker waiting on the owner (a sign-in in the kept tab) resumes with Continue; same rule as the service.
const retryLabel=r=>/\b(?:sign(?:ed)?[ -]?in|log(?:ged)?[ -]?in|signed out|2fa|two-factor|authenticator|passkey|tap continue)\b/i.test(r||'')&&!/try again/i.test(r||'')?'Continue':'Try again';
// One calm line at the top of a page, in a quiet card; with a button when there is somewhere to go (data: its data-* attributes).
const nobr=s=>typeof s=='string'?s.split(/(\S+-\S+)/).map((p,i)=>i%2?html`<span class="nobr">${p}</span>`:p):s;
const pageNotice=(text,button,data={},cls='')=>html`<div class="notice-card${cls?' '+cls:''}" role="status"><span>${nobr(text)}</span>${button?html`<button type="button" class="head-link"${Object.entries(data).map(([k,v])=>html` data-${k}="${v}"`)}>${button}</button>`:''}</div>`;
// A state still at work ("Preparing…", "Sending…", "Writing 3 follow-ups…"): its dot pulses gently (.busy, .busy-dot), still
// with reduced motion, and goes with the word once the work is done or stopped
const busyDot=html`<i class="busy-dot" aria-hidden="true"></i>`;
const chip=(text,t,cls='')=>html`<span class="chip t-${t}${cls}"><span class="ct">${text}</span></span>`;
// A closed to-do says when it closed, not when it came in: "Done 5 minutes ago" (a send counts as done then)
const closedLooksDone=s=>s.status==='completed'&&!!s.handled_hint&&/^(handled|looks-done):/.test(s.closed_decision_id||'');
const closedChip=s=>{const at=closedAt(s);return html`<span class="chip t-${lapsed(s)?'muted':tone(s.status)}" title="${date(at)}"><span class="ct">${t(closedLooksDone(s)?'Looks done {}':s.status==='completed'&&!lapsed(s)?'Done {}':'Marked not needed {}',ago(at))}</span></span>`};
const chipNode=(text,tone)=>make('span',{class:`chip t-${tone}`},make('span',{class:'ct'},text));
// Deadlines in local days: overdue and today stand out; the rest read as a weekday or date.
function dueChip(s){if(!s.due||closed(s)||looksDone(s))return '';const today=new Date(localDay(new Date())+'T12:00'),due=new Date(s.due+'T12:00'),days=Math.round((due-today)/864e5);
 // With a time (New to-do's "15:00", "in 2 hours"): the time shows, and it is overdue from that moment
 const at=s.due_at?new Date(s.due_at):null,timed=at&&!isNaN(at),late=timed?at<new Date():days<0;
 const text=late?'Overdue':timed?'Due '+(days===0?'':localeDate(at,DL,days<7?{weekday:'short'}:{day:'numeric',month:'short'})+' ')+fmtHM(at)
  :days===0?'Due today':days===1?'Due tomorrow':'Due '+localeDate(due,DL,days<7?{weekday:'long'}:{day:'numeric',month:'short'});
 return html`<span class="chip t-${late||days<=0?'orange':days===1?'amber':'muted'}" title="Due ${localeDate(due,DL,{weekday:'long',day:'numeric',month:'long'})+(timed?' '+fmtHM(at):'')}">${text}</span>`}
// A done to-do keeps its title (what needed doing); how it ended goes under it: what went out has its own line
// (outboxLine), the sign that it was handled is this one.
const doneLine=s=>{if(s.status!=='completed')return '';let why='';try{why=JSON.parse(s.handled_hint||'{}').reason||''}catch{}
 return why?html`<p class="note status-line done-line">${t(s.digest?'Closed by itself: {}':'Done: {}',why)}</p>`:''};
// A to-do that outlived its moment closed by itself (Store.expire_passed): when that was reads from the stored time, so
// "yesterday" is right on the day it is read, never a word saved the day before.
const expiredLine=s=>{const at=new Date(s.expires_at||'');if(!s.expired_at||isNaN(at))return '';const what=s.expires_what||'',hm=fmtHM(at),
 days=Math.round((new Date(localDay(new Date())+'T12:00')-new Date(localDay(at)+'T12:00'))/864e5);
 return days===0?t('No longer needed: {} was today at {}.',what,hm):days===1?t('No longer needed: {} was yesterday at {}.',what,hm)
  :t('No longer needed: {} was on {} at {}.',what,localeDate(at,DL,{weekday:'short',day:'numeric',month:'short'}),hm)};
// Left waiting by the review after the owner did their part (its outcome says until when; Store.wait_on_others): no run
// made it, so there is no result to read, and its chat has no result that says what it waits on.
// The same for one they snoozed until a reply before any run worked on it.
const waitsAfterOwner=s=>{const o=outOf(s);return waitsOnOthers(s)&&!!(o.until||o.before&&o.before.status!=='prepared')};
// Brought back when the wait was over with nothing new (Store.return_waiting): what it still waits on, or ''
const stillWaiting=s=>{if(s.status!=='pending')return '';const w=outOf(s);return w.state==='still_waiting'&&w.waiting_on?t('Still waiting on: {}',sentence(w.waiting_on)):''};
// Its one line of evidence: the hint's reason, else the result's first sentence (what shows it)
function doneWhy(s){try{const h=JSON.parse(s.handled_hint||'null');if(h?.reason)return codeText(h.reason)}catch{}
 const plain=codeText(s.body).replace(/\[([^\]]*)\]\([^)]*\)/g,'$1').replace(/[*_]/g,'').replace(/\s+/g,' ').trim();
 return (plain.match(/^.*?[.!?](?=\s|$)/)?.[0]||plain).replace(/\.$/,'').slice(0,200)}
const ICONS={x:'<path d="M4 4l16 16M20 4L4 20"/>',plugin:'<circle cx="12" cy="12" r="8"/><path d="M12 8v8M8 12h8"/>',gateway:'<rect x="4" y="4" width="16" height="6" rx="1.5"/><rect x="4" y="14" width="16" height="6" rx="1.5"/><path d="M8 7h.01M8 17h.01"/>',gmail:'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 7 8.5 6 8.5-6"/>',calendar:'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',slack:'<path d="M10 3 8 21M16 3l-2 18M4 9h16M3.5 15h16"/>',salesflare:'<path d="M4 20V8l8-4 8 4v12"/><path d="M9 20v-5h6v5M9 11h.01M15 11h.01"/>',android:'<rect x="7" y="2.5" width="10" height="19" rx="2.2"/><path d="M11 18h2"/>',whatsapp:'<path d="M20 12a8 8 0 0 1-11.6 7.1L4 20l1.2-4.2A8 8 0 1 1 20 12z"/>',telegram:'<path d="M21 4L3 11l6 2.5L11 20l3.5-4.5L19 19z"/><path d="M9 13.5L21 4"/>',linkedin:'<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M8 10v7M8 7h.01M12 17v-7M12 13a3 3 0 0 1 6 0v4"/>',github:'<circle cx="6" cy="6" r="2.2"/><circle cx="6" cy="18" r="2.2"/><circle cx="18" cy="8" r="2.2"/><path d="M6 8.2v7.6M18 10.2c0 4-6 3-10.5 6.3"/>',stripe:'<rect x="3" y="5.5" width="18" height="13" rx="2"/><path d="M3 10h18M7 15h4"/>'};
ICONS.docs=html`<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h4"/>`;ICONS.outlook=ICONS.gmail;ICONS.imap=ICONS.gmail;ICONS.outlook_calendar=ICONS.calendar;for(const k of ['icloud_calendar','caldav','proton_calendar','ics','exchange'])ICONS[k]=ICONS.calendar;ICONS.zoom=html`<rect x="3" y="6.5" width="12.5" height="11" rx="2"/><path d="m15.5 10.5 5-3v9l-5-3"/>`;ICONS.google_meet=ICONS.zoom;ICONS.teams=html`<path d="M4 5h12a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2H9l-4 4v-4H4a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z"/><path d="M7 9h8M7 12h5"/>`;
const icon=s=>html`<span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24">${raw(ICONS[s]||ICONS.plugin)}</svg></span>`;
const kindService=k=>({'meeting.notes':'calendar','gateway.alert':'gateway','machine.system_log':'gateway'}[k]||(/^[a-z][a-z0-9_]*\./.test(k)&&k!=='gmail.message'?k.split('.')[0]:'gmail'));
// The team brief's to-dos (fleet-brief-todo.js, LAZY 'brief'): loaded when one is on screen
const briefOwn=s=>!!s.fleet_brief?.own&&!closed(s)&&s.status!=='snoozed',briefIn=s=>!!s.fleet_brief&&(lazyIn('brief')||slotIn('brief'));
// by to-do: each question's answer so far; those Answer found without one
const changing=new Set(),dismissing=new Set(),askPicks=new Map(),askMissing=new Map();
// Messages to send: several go out together (openSendAll)
const sendReady=s=>s?.status!=='prepared'?[]:taskActions(s).filter(a=>SENDS.includes(a.kind)&&!sendBusy(a.state));
const responseDraft=s=>sendReady(s).find(a=>a.response_options);
const changePills=a=>a?.response_options?.change_pills?.length?html`<div class="change-pills" translate="no">${a.response_options.change_pills.map(p=>html`<button type="button" data-change-pill>${p.text}</button>`)}</div>`:'';
const changeBar=(id,s,q,ask,b)=>html`<textarea id="${id}" spellcheck="true" autocapitalize="sentences" data-keep="ask|${s.id}|" rows="2" placeholder="${t(q?'Your answer to The Machine':'Tell me what to change')}" aria-label="${ask}"></textarea>${q?'':changePills(responseDraft(s))}${b('ask-save',t(q?'Send answer':'Send changes'),kbText('mod+enter'),1)}${b('ask-back',t('Back'),'Esc')}`;
// Who its messages go (or went) to, names and addresses: a search finds a to-do by recipient too (assistant.card_recipients)
const cardWho=s=>{const a=s?.next_actions||(s?.next_action?.kind==='menu'?s.next_action.actions:s?.next_action?[s.next_action]:[]);
 return (Array.isArray(a)?a:[]).flatMap(x=>[x?.to_name,x?.to_email,...[x?.to,x?.cc].flatMap(v=>Array.isArray(v)?v:[v])]).filter(v=>typeof v==='string'&&v).join(' ')};
// Handed to someone: the card waits for their reply and closes when they answer.
// What we don't know (machine/todos/gap_note.py): one quiet line when the last word with the person is old or unanswered, from synced
// signals only, and the channels they may have answered on that aren't synced here. A fresh conversation gets none.
const gapOr=list=>andList(list,'disjunction');
// The message from someone else the draft or decision follows (based_on: a teammate's input in Slack, another thread): one
// quiet line under the body that opens it here, in Read message (its Open in Slack or Gmail sits inside), so the owner never
// has to dig for it in the project. The service leaves it out when the source line already names that message.
const basedOnLine=s=>{const b=s.based_on;if(!b||typeof b!=='object')return '';
 const what=b.who&&b.where?t('Based on {} in {}',b.who,b.where):b.who?t('Based on {}',b.who):b.where?t('Based on a message in {}',b.where):t('Based on a message');
 const day=b.at?localeDate(new Date(b.at),DL,{weekday:'short',day:'numeric',month:'short'}):'';
 // opens here, so no ↗ (that is for links out)
 const label=html`${what}${day?html` · <span class="src-date">${day}</span>`:''}`;
 return html`<p class="note gap-line based-on"><button type="button" class="link"${b.event_id!=null?html` data-evidence="${b.event_id}"`:html` data-original="read" data-id="${s.id}"`}>${label}</button></p>`};
const explainLabels={short:q=>t('Kept it short: “{}”',q),timing:q=>t('Chose the timing: “{}”',q),channel:q=>t('Chose the channel: “{}”',q),omit:q=>t('Left something out: “{}”',q),format:q=>t('Chose the format: “{}”',q),recipient:q=>t('Chose who to ask: “{}”',q),order:q=>t('Chose what comes first: “{}”',q)};
const explanationLine=s=>{const x=s.explanation;if(s.status!=='prepared'||!x||!explainLabels[x.choice])return '';
 return html`<p class="note gap-line based-on card-explanation"><button type="button" class="link"${x.kind==='message'?html` data-evidence="${x.id}"`:html` data-card-learning="${x.id}"`}>${explainLabels[x.choice](x.quote)}</button></p>`};
// machine/todos/gap_note.py ELSEWHERE
const gapLine=(s,hint)=>{const g=s.gap;let w={};try{w=JSON.parse(s.awaiting||'{}')||{}}catch{}
 if(!g||closed(s)||s.status==='snoozed'||hint||w.delegated||s.follow_up||withTeammate(s))return '';
 const via=g.channel==='email'?t('email'):g.channel,more=g.unsynced?.length?' '+t('They may have replied on {} (not synced).',gapOr(g.unsynced)):'';
 // the first channel not synced here (gap_note.ELSEWHERE, a send's name) gets its Connect, straight to that source in Connections, + Add (connectOpen)
 const conn=g.unsynced?.length&&SENDS.find(k=>SOURCE_KINDS.sends[k].name===g.unsynced[0]);
 return html`<p class="note gap-line">${(g.wrote_last?t('Your last message: {} days ago by {}; no reply since.',g.days,via):t('Last contact {} days ago by {}; nothing since.',g.days,via))+more}${conn?html` <button type="button" class="link gap-connect" data-connect-open="${conn}">${t('Connect {}',g.unsynced[0])}</button>`:''}</p>`};
// A calendar clash: the other events in full (two, then how many more), for the owner only. The to-do itself names only
// its own side, so a Fleet never sees the personal one (machine/meetings/calendar_clashes.py).
const ownHM=v=>fmtHM(v,{timeZone:state?.hours?.timezone||undefined});
// Why it sits ahead: the goal of its own area it moves forward (goals.helps), on the owner's own dashboard only
// Take care of this: where a to-do can start it (its side has mail or chat), and not on one its plan made. careHint: suggested on
// a to-do it fits, at most once a week, on Try next's turn (state.care_hint, machine/app/care_hints.py); no other offer line then
const careFits=s=>!closed(s)&&!s.care_goal&&!!state.goals?.sides?.includes(s.scope==='personal'?'personal':'work'),CARE_SAYS='I plan it, prepare the steps and follow up until it’s done. You approve each send.';
let careSeen='';const careHint=s=>{const h=state.care_hint;if(!h||h.id!==s.id||!careFits(s)||state.recurring_offer||state.routine_offer||state.reset_nudge)return '';
 if(careSeen!==h.id)requestAnimationFrame(()=>{if(careSeen!==h.id&&$('.care-hint')?.getClientRects().length){careSeen=h.id;connectPost('try_answer',{id:'care:'+h.id,answer:'seen'}).catch(()=>{careSeen=''})}});
 return html`<p class="note gap-line care-hint">${t(h.why==='back'?'This keeps coming back.':'This has several steps.')} <button type="button" class="link" data-take-care="${s.id}" title="${t(CARE_SAYS)}">${t('Take care of this')}</button><span aria-hidden="true"> · </span><button type="button" class="link care-no" data-care-no="${s.id}">${t('Not now')}</button></p>`};
const helpsLine=s=>closed(s)?'':s.care_goal?html`<p class="note gap-line care-of"><button type="button" class="link" data-goal-show="${s.care_goal.id}">${t('Part of: {}',s.care_goal.text)}</button></p>`:s.helps?html`<p class="note gap-line">${t('Helps: {}',s.helps)}</p>`:'';
const clashLine=s=>s.clash&&!closed(s)?[s.clash,...s.clash.more||[]].map((c,i,l)=>i<3?html`<p class="note gap-line">${i<2?t('Clashes with {} ({})',c.title,ownHM(c.start)+'–'+ownHM(c.end)):t('+{} more',l.length-2)}</p>`:''):'';
// Its message is from a domain that only looks like one the owner deals with (machine/people/lookalike.py): it says so plainly.
// Domains stay whole on a phone: their hyphens don't break (U+2011).
const lookalikeLine=s=>{const p=(s.people||[]).find(x=>x.lookalike?.from);if(!p)return '';const l=p.lookalike,d=x=>String(x).replace(/-/g,'‑');
 return html`<p class="note lookalike">${l.name?t('This isn’t {}. It came from {}, not {}.',l.name,d(l.from),d(l.domain)):t('Lookalike address: this came from {}, not {}.',d(l.from),d(l.domain))}</p>`};
const handedNote=s=>{let w={};try{w=JSON.parse(s.awaiting||'{}')}catch{}if(!w.delegated)return '';const text=s.status==='snoozed'?t('Sent to {}. Waiting for their reply; it closes when they answer.',w.name):s.status==='completed'&&w.answered?t('{} replied, so I closed this.',w.name):s.status==='prepared'?t('No reply from {} yet.',w.name):'';return text?html`<p class="note">${text}</p>`:''};
// a sent note in the owner's language: the plain sentence, or the one with the time it went out
const sentNote=(a,plain,timed,...x)=>a?.sent_at?t(timed,...x,ownHM(a.sent_at)):t(plain,...x);
const snoozeUnverified=a=>snoozeConfirming(a)||snoozeUnconfirmed(a);
const actionNote=(a,kind,action,m=a?.message_id||'')=>{
 const status=a?.status==='queued'?'sending':a?.status;
 return snoozeConfirming(a)?t('Checking it went out…'):snoozeUnconfirmed(a)?a.snooze_error:['linear','drive'].includes(kind)?status==='sending'?LIN_BUSY[kind]:status==='sent'?(kind==='drive'?'Done in Drive.':'Done in Linear.'):a?.error||'':kind==='doc_write'?({sending:docBusy(action),sent:docDoneText(action||{},a),blocked:a?.error,uncertain:a?.error,failed:a?.error})[status]||'':kind==='calendar'?({sending:'Changing the calendar…',sent:action?calDoneText(action,a):'Done.',blocked:a?.error,uncertain:a?.error,failed:a?.error})[status]||'':kind==='merge'?({sending:'Testing and merging the fix…',sent:(a?.auto?'Merged by itself and restarted. You can undo it for 24 hours; it undoes itself if the error comes back.':'Merged. The Machine restarts with the fix.')+(a?.error?' '+a.error:''),blocked:(a?.error||'')+(a?.auto?' Tap Merge fix to merge it anyway.':''),uncertain:a?.error,failed:a?.error,undoing:'Undoing the merge…',undone:a?.error||'Merge undone.'})[status]||'':({sending:'Sending your approved draft…',sent:/^x:/.test(m)?sentNote(a,'Reply posted on X.','Reply posted on X at {}.'):/^xdm:/.test(m)?sentNote(a,'X message sent.','X message sent at {}.'):/^imessage:/.test(m)?sentNote(a,'iMessage sent.','iMessage sent at {}.'):/^(linkedin|slack|whatsapp|telegram|signal|teams)$/.test(kind)?sentNote(a,'{} message sent.','{} message sent at {}.',SOURCE_KINDS.sends[kind].name):/^intercom:/.test(m)?sentNote(a,'Sent as {} in Intercom.','Sent as {} in Intercom at {}.',a?.as_name||t('your Intercom admin')):/^doc:/.test(m)?sentNote(a,'Reply posted in the doc.','Reply posted in the doc at {}.'):sentNote(a,'Email sent.','Email sent at {}.')+(['queued','snoozed'].includes(a?.snooze_status)&&a?.snooze_until?' '+t('Thread out of your inbox until {}.',fmtDHM(a.snooze_until,{weekday:'short',day:'numeric',month:'short'},{timeZone:state?.hours?.timezone||undefined})):a?.snooze_status==='failed'?' '+(a.snooze_error||'I couldn’t snooze the thread in Gmail.'):''),blocked:a?.error,uncertain:a?.error,failed:a?.error})[status]||''}
const safeURL=u=>{try{return ['https:','http:'].includes(new URL(u).protocol)?u:''}catch{return ''}};
const resultLink=/\[[^\]]*\]\((?:\/[^\s<>"\)]*\/workspace\/)?memory\/assistant\/[^\s\)]+\)|(?:\/[^\s<>"\)]*\/workspace\/)?memory\/assistant\/[^\s<>"\)]+/g;
// Result links become the Read result button; drop the lines they leave empty and the gaps after them (same rule as Telegram).
// A sentence the link ended ("The draft is at <path>.") points at nothing without it, so it goes too (strip_result_links).
const danglingPointer=/(^|[.!?]\s+)[^.!?]*\b(?:at|in|to|under|into|on|see|here)\s*[.:]?\s*$/i;
// A named link to a result ("Your [plan](memory/assistant/x.md) is ready") keeps its words: link(words,path) says how
// they show (the card: a link that opens that file), plain words otherwise. A bare path has no words, so it goes.
// The words hold no ] (two links on one line stay two), and an image's ! goes with its link.
const resultNamed=/!?\[([^\]\n]*[^\]\s][^\]\n]*)\]\((?:\/[^\s<>"\)]*\/workspace\/)?(memory\/assistant\/[^\s\)]+)\)/g;
// Any other link the card can't open (another local file, a script) shows its words only, never its markup.
const localLink=/!?\[([^\[\]\n]*[^\[\]\s][^\[\]\n]*)\]\((?!https?:|mailto:)[^\s()]*(?:\([^\s()]*\)[^\s()]*)*\)/gi;
const resultBody=(s,link)=>s.body.split('\n').flatMap(line=>{const named=line.replace(resultNamed,(m,words,path)=>link?link(words.trim(),path.replace(/[.,;\]]+$/,'')):words.trim()).replace(localLink,(m,words)=>words.trim());
 let kept=named.replace(resultLink,'').trimEnd();if(kept!==named.trimEnd())kept=kept.replace(/  /g,' ').replace(danglingPointer,'$1').replace(/([.!?])\s+[.!?](?=\s|$)/g,'$1').trimEnd();return kept!==named.trimEnd()&&(/^[\s·•|,;:()\-–—]*$/.test(kept)||/^\s*[-*•]?\s*[^\s:]+(?: [^\s:]+){0,3}:$/.test(kept))?[]:[kept]}).join('\n').replace(/\n{3,}/g,'\n\n').trim();
// On the card a named result link opens that file like Read result does; one the task doesn't serve stays plain words.
const resultLinks=s=>{const found=[],r={parts:codeBlocks(s.step_stopped||s.body).map(p=>{
 if(p.code!=null||s.step_stopped)return p;
 const text=resultBody({body:p},(words,path)=>{found.push({words,path});return ''+(found.length-1)+''});
 return s.skill_proposal?.related?text.split(/\n\s*\n/).filter(x=>!x.trim().startsWith('Related to ')).join('\n\n'):text}),
 piece:i=>{const f=found[i];return (s.result_files||[]).some(r=>r.path===f.path)?html`<button type="button" class="link result-link" data-id="${s.id}" data-result="read" data-file="${f.path}" data-file-name="${f.words}">${f.words}</button>`:f.words},
 plain:()=>r.parts.map(p=>p.code??codeText(p.replace(/(\d+)/g,(m,i)=>found[i]?.words??m))).filter(Boolean).join('\n')};
 r.mark=(x,mark)=>x.replace(/(\d+)/g,(m,i)=>{if(!found[i])return m;const p=r.piece(i);return p instanceof SafeHTML?mark(p):p.replace(/[\u0000\u0001]/g,'')});return r};
// A to-do held for later (deliver_after): when it reaches the owner, and where, as deliver_one sends it
// (state.todo_channels, from Settings, Notifications: New to-dos). Nowhere but here: no chip.
function deliveryLabel(value,ch=state?.todo_channels){
const tg=!!ch?.telegram,push=(ch?.push||0)>0;if(!tg&&!push)return '';
const target=new Date(value),today=localDay(new Date()),tomorrow=new Date();tomorrow.setDate(tomorrow.getDate()+1);
const day=localDay(target)===today?t('Today'):localDay(target)===localDay(tomorrow)?t('Tomorrow'):localeDate(target,DL,{weekday:'short',day:'numeric',month:'short'});
const when=day+' · '+fmtHM(target);
return tg&&push?t('Telegram and notification {}',when):tg?t('Telegram {}',when):t('Notification {}',when);
}
// A Linear change (machine/sending/linear_writes.py): what it does, and to which issue
const LIN_LABEL={comment:'Review and post',state:'Change status',assign:'Reassign',create:'Create issue'};
const LIN_DO={comment:'Comment on {} in Linear',state:'Move {} in Linear',assign:'Reassign {} in Linear',create:'New issue in {}'};
const linearWhere=a=>a.op==='create'?a.team:a.identifier||a.issue_title||'';
const linRows=a=>[...(a.op!=='create'&&a.issue_title?[['Issue',a.issue_title]]:[]),...(a.op==='create'?[['Title',a.title]]:[]),...(a.op==='state'?[['Status',a.state],...(a.was?[['Was',a.was]]:[])]:[]),...(a.assignee?[['Assignee',a.assignee]]:[])];
const linWords=a=>a.op==='comment'?a.body:a.op==='create'?a.description||'':'';
// A change in Google Drive (machine/sending/drive_writes.py): its card is drawn in the send dialog's lazy part (todos-send-doc.js)
const driveBox=(s,a)=>lazyIn('docwrite')?driveCard(s,a):slotIn('docwrite');
// A calendar change on a card (kind calendar): what it adds, changes or deletes, on which calendar, and every guest it invites or takes off.
const CAL_DO={create:'Add to {}',update:'Change on {}',delete:'Delete from {}'},CAL_DID={create:'Added to {}',update:'Changed on {}',delete:'Deleted from {}'};
const CAL_DID_DOT={create:'Added to {}.',update:'Changed on {}.',delete:'Deleted from {}.'},CAL_DID_AT={create:'Added to {} at {}.',update:'Changed on {} at {}.',delete:'Deleted from {} at {}.'},CAL_DID_INV={create:'Added to {}, invited {}.',update:'Changed on {}, invited {}.',delete:'Deleted from {}, invited {}.'};
const CAL_LABEL={create:'Add to calendar',update:'Save event',delete:'Delete event'};
const calDoneText=(a,sent)=>CAL_DID[a.op]?sentNote(sent,CAL_DID_DOT[a.op],CAL_DID_AT[a.op],a.calendar_name):a.calendar_name;
// What a calendar change does, as label and value rows: on the card and in its review.
const calText=(a,k,f)=>a[f]?[[k,a[f]]]:a.changed?.includes(f)?[[k,t('Removed')]]:[];
const calStay=a=>(a.was?.guests||[]).filter(g=>!a.removed?.includes(g));
const calInvites=a=>[['Invites',a.guests],['No longer invited',a.removed],['Invited already',calStay(a)]].filter(x=>x[1]?.length).map(([k,l])=>[k,l.map(g=>a.guest_names?.[g]?a.guest_names[g]+' <'+g+'>':g).join('\n')]);
// Who hears of it once approved: Google mails the guests
const calMails=a=>[a.guests?.length&&t('Everyone it invites gets an invitation by email.'),a.removed?.length&&t('Everyone it takes off gets a cancellation by email.'),calStay(a).length&&t('The other guests may get an update.')].filter(Boolean).join(' ');
const calRows=a=>[['What',a.title],['When',a.when],...(a.op==='update'&&a.was&&(a.was.title!==a.title||a.was.when!==a.when)?[['Was',a.was.title+', '+a.was.when]]:[]),...calText(a,'Where','location'),...calInvites(a),...calText(a,'Notes','notes'),...(a.google_account?[['Google account',a.google_account]]:[])];
const calChangeText=a=>[a.title,a.when,a.op==='update'&&a.was&&(a.was.title!==a.title||a.was.when!==a.when)?t('Was: {}',a.was.title+', '+a.was.when):'',a.location?t('Where: {}',a.location):'',...calInvites(a).map(([k,v])=>t(k)+': '+v.split('\n').join(', ')),calMails(a),a.notes?t('Notes: {}',a.notes):''].filter(Boolean).join('\n');
// Several calendar changes on one to-do are one list with one button (todos-cal-steps.js, LAZY 'calsteps'), which waits while some are
// still on their way and then names what is left.
const calSteps=s=>taskActions(s).filter(a=>a.kind==='calendar'),calMany=s=>calSteps(s).length>1,calLeft=s=>calSteps(s).filter(a=>a.revision&&!sendBusy(a.state)),
 calGoing=s=>calMany(s)&&(calSteps(s).some(a=>['queued','sending'].includes(a.state?.status))||!calStepsIn()),calStepsIn=()=>lazyIn('calsteps')||slotIn('calsteps');
// The text a draft sends, or a final step posts (its message; else what goes out). Edit changes exactly this.
const LIN_BUSY={linear:'Changing it in Linear…',drive:'Changing it in Drive…'};
const draftText=a=>a.kind==='finish'?(a.message||a.preview):a.kind==='calendar'?calChangeText(a):a.kind==='linear'?linWords(a):a.kind==='doc_write'?docWriteText(a):a.kind==='drive'?a.body||a.name||a.file_name||a.to:a.body;
// Email and Slack turn [words](https://...) into a real link when sent, so the draft shows it as one; a handoff
// reaches the teammate as plain text, words (URL), so the draft shows that.
const MD_LINK=/\[([^\[\]\n]{1,200})\]\((https:\/\/[^\s()<>]{1,2000})\)/g;
// An email's text marks, drawn exactly as the send writes them (next_actions.mail_html; tests/mail_format_cases.json
// keeps the two in step): **bold**, _italic_ or *italic*, [words](https://link), "- " and "1. " lines as lists, \* for
// a mark meant as itself. Everything else is text. The preview, the editor and the sent mail are one and the same.
const MAIL_ESCAPE=/\\([\\*_\[\]()\-.#])/g,MAIL_LINK=/\[([^\[\]\n]{1,200})\]\((https:\/\/[^\s()<>]{1,2000})\)|(https:\/\/[^\s<>]*[^\s<>.,;:!?)\]])/g,MAIL_KEPT=/[\uE000-\uF8FF]/g;
const MAIL_BOLD=/\*\*([^\s*](?:(?:[^*]|\*(?!\*))*[^\s])?)\*\*(?!\*)/g,mailSpan=c=>html`(?:[^\\s${c}<]|<b>[^<]*</b>)(?:(?:[^${c}<]|<b>[^<]*</b>)*(?:[^\\s${c}<]|<b>[^<]*</b>))?`;
const MAIL_ITALIC=[new RegExp(`(^|[^\\p{L}\\p{N}_*])\\*(${mailSpan('*')})\\*(?![\\p{L}\\p{N}_*])`,'gu'),new RegExp(`(^|[^\\p{L}\\p{N}_])_(${mailSpan('_')})_(?![\\p{L}\\p{N}_])`,'gu')];
// Escapes, links and & < > wait as kept characters (one each, as their entities did for the marks), the marks become
// <b> and <i> in the text, and then it is built with html``: the marks and links as markup, everything else as text.
const MAIL_TAG={'<b>':html`<b>`,'</b>':html`</b>`,'<i>':html`<i>`,'</i>':html`</i>`};
function mailInline(text,nested=false,attrs=''){const kept=[],keep=v=>String.fromCharCode(0xE000+kept.push(v)-1),back=x=>x.replace(MAIL_KEPT,c=>kept[c.charCodeAt(0)-0xE000]);
 let s=String(text??'').replace(MAIL_KEPT,'').replace(MAIL_ESCAPE,(m,c)=>keep(c));
 if(!nested)s=s.replace(MAIL_LINK,(m,w,u,bare)=>keep(w?html`<a href="${safeHref(back(u))}"${attrs}>${mailInline(w,true)}</a>`:html`<a href="${safeHref(back(bare))}"${attrs}>${back(bare)}</a>`));
 s=s.replace(/[&<>]/g,keep).replace(MAIL_BOLD,'<b>$1</b>');for(const r of MAIL_ITALIC)s=s.replace(r,'$1<i>$2</i>');
 return html`${s.split(/(<\/?[bi]>|[\uE000-\uF8FF])/).map((x,i)=>i%2?MAIL_TAG[x]||kept[x.charCodeAt(0)-0xE000]:x)}`}
// Line ends as next_actions.paragraphs reads them: \r\n is one break, a line of only spaces an empty line (a blank line between paragraphs).
function mailBlocks(body){const out=[];for(const line of String(body??'').split(/\r\n?|\n/).map(l=>l.trim()?l:'')){const b=/^- ([\s\S]*)$/.exec(line),n=/^([0-9]{1,3})\. ([\s\S]*)$/.exec(line),last=out[out.length-1];
  if(b){if(last?.type==='ul')last.items.push(b[1]);else out.push({type:'ul',items:[b[1]]})}
  else if(n){if(last?.type==='ol')last.items.push(n[2]);else out.push({type:'ol',start:+n[1],items:[n[2]]})}
  else if(last?.type==='text')last.items.push(line);else out.push({type:'text',items:[line]})}return out}
// The HTML part as sent; links=true opens them in a new tab here (the mail itself has plain links)
const mailHtml=(body,here=true)=>{const at=here?html` target="_blank" rel="noreferrer"`:'';return html`${mailBlocks(body).map(b=>b.type==='text'?b.items.map(l=>{const v=mailInline(l,false,at);return html`<div>${String(v)?v:html`<br>`}</div>`})
 :html`${b.type==='ol'?html`<ol${b.start!==1?html` start="${b.start}"`:''} style="margin:0 0 0 1.6em;padding:0">`:html`<ul style="margin:0 0 0 1.6em;padding:0">`}${b.items.map(i=>html`<li>${mailInline(i,false,at)}</li>`)}${b.type==='ol'?html`</ol>`:html`</ul>`}`)}`};
// Slack's links are found in the escaped text, as before; each piece goes back to text for html`` to escape once.
const unesc=s=>s.replace(/&(amp|lt|gt|quot|#39);/g,(m,k)=>({amp:'&',lt:'<',gt:'>',quot:'"','#39':"'"}[k]));
const slackBody=text=>{const p=esc(text).split(MD_LINK),out=[];for(let i=0;i<p.length;i+=3){out.push(unesc(p[i]));if(i+2<p.length)out.push(html`<a href="${safeHref(unesc(p[i+2]))}" target="_blank" rel="noreferrer">${unesc(p[i+1])}</a>`)}return html`${out}`};
const draftBody=(a,text)=>['email','email_demo'].includes(a.kind)?mailHtml(text):a.kind==='slack'?slackBody(text):html`${String(text).replace(MD_LINK,'$1 ($2)')}`;
// An email that goes instead of a reply in the to-do's Intercom conversation: why (next_actions.INTERCOM_FALLBACK, the same words).
const INTERCOM_WHY={shared:'Intercom is shared with you to read only, so this goes by email.',off:'Intercom replies are off here, so this goes by email. Sign in with Intercom to reply there.',missing:'Intercom isn’t connected on this Machine, so this goes by email.'};
// How a final step on GitHub runs (machine/sending/github_route.py): gh as their login, a GitHub MCP server, or the browser when nothing
// GitHub is connected, with the one step that connects it. Files go in through the browser: GitHub's API takes no images.
const githubWay=a=>a.kind!=='finish'||!a.via?'':a.via==='gh'?t('Runs with GitHub’s gh tool as {}.',a.via_login||'gh'):a.via==='mcp'?t('Runs with your GitHub MCP server.'):t('GitHub isn’t connected, so this runs in your Machine’s browser.');
const githubWhy=a=>{const way=githubWay(a);if(!way)return '';const files=a.via!=='browser'&&(a.attachments||[]).length?' '+t('Files go in through your Machine’s browser.'):'';
 return html`<p class="draft-why">${way}${files}${a.via==='browser'?html` <a href="#health" class="draft-connect" data-connect-open="github">${t('Connect GitHub')}</a>`:''}</p>`};
// A reply from another mailbox than the one the email came in on (next_actions.REPLY_ELSEWHERE, the same words).
const earlierReply=a=>a?.earlier_reply?html`<a href="#card=${a.earlier_reply.id}" target="_blank" rel="noopener">${a.earlier_reply.warning}</a>`:'';
// Done already from another to-do, or tried there without a confirmed outcome (action_effects.reply_note): one line before approval.
const earlierLine=(a,done)=>!done&&a?.earlier_reply?html`<p class="draft-why">${earlierReply(a)}</p>`:'';
const replyElsewhere=a=>a.kind==='email'&&a.reply_elsewhere?t('Goes from {}, not {} where the email came in. It still lands in their thread.',a.from,a.reply_elsewhere):'';
// Where a Slack or WhatsApp reply lands: in the thread of the message the to-do came from, or quoting it (next_actions.slack_thread, whatsapp_quote).
const replyWhere=a=>a.kind==='slack'&&a.thread?(a.thread.dm?t('In thread'):t('In thread in #{}',a.thread.channel_name||'')):a.kind==='whatsapp'&&a.quote?t('As a reply'):'';
// The draft's header line: To · Subject in small type. A final step (Submit, Pay…): its label, and who gets the message when it posts one.
function draftHeadLine(a,label,sent,fin,mail){const to=a.kind==='x'&&!a.to_name&&a.to_screen_name?'@'+a.to_screen_name:a.to_name||(a.to||[]).join(', ');
 return fin?(sent?'Done: ':'')+a.label+(to?' · '+t('To: {}',to):''):(label?label+' · ':'')+(sent?'Sent to':'To')+': '+(to||'…')+(replyWhere(a)?' · '+replyWhere(a):'')+(mail&&a.subject?' · '+a.subject:'')}
// The other approach: the same header as the first draft (icon, To, its own subject), so the two read as versions of one message.
function otherDraft(s,a){const o=a?.response_options?.alternative;if(!o)return '';const mail=['email','email_demo'].includes(a.kind);
 return html`<details class="other-draft"><summary>${t('Other approach: {}',o.label)}</summary><div class="draft" translate="no"><div class="dm">${viaIco(actionVia(a))}<span>${draftHeadLine({...a,subject:o.subject||a.subject},'',false,false,mail)}</span></div><div class="db${mail?html` mail`:''}">${draftBody(a,o.body)}</div></div><button type="button" class="link" data-id="${s.id}" data-use-draft="${a.revision}" data-alternative="${o.revision}">${t('Use this draft')}</button></details>`}
// The draft as written: the header line, the text with its line breaks; long drafts fold behind Show more.
function draftBox(s,a,label){if(a.kind==='doc_write')return docWriteBox(s,a);if(a.kind==='linear'){const done=(a.state||s.action_status)?.status==='sent';
 return html`<div class="draft cal-change${done?html` sent`:''}" role="group" aria-label="Linear change"><div class="dm">${viaIco('linear')}<span>${t(LIN_DO[a.op],linearWhere(a))}</span></div>${earlierLine(a,done)}${linRows(a).length?html`<dl class="cal-rows">${linRows(a).map(([k,v])=>html`<div><dt>${t(k)}</dt><dd>${v}</dd></div>`)}</dl>`:''}${linWords(a)?html`<div class="lin-text" translate="no">${linWords(a)}</div>`:''}</div>`}
if(a.kind==='drive')return driveBox(s,a);
if(a.kind==='calendar'&&calMany(s))return calStepsIn()?calGroup(s):'';
if(a.kind==='calendar'){const done=(a.state||s.action_status)?.status==='sent';
 return html`<div class="draft cal-change${done?html` sent`:''}" role="group" aria-label="Calendar change"><div class="dm">${viaIco(actionVia(a))}<span>${(done?CAL_DID:CAL_DO)[a.op]?t((done?CAL_DID:CAL_DO)[a.op],a.calendar_name):a.calendar_name}</span>${!done&&s.status==='prepared'&&a.op!=='delete'&&a.start&&!a.was?.guests?.length&&!sendBusy(a.state)?html`<button type="button" class="link cal-edit" data-id="${s.id}" data-smart="${a.revision}">Edit</button>`:''}</div>${self.keptMark?.(s,a)||''}${earlierLine(a,done)}<dl class="cal-rows">${calRows(a).map(([k,v])=>html`<div><dt>${k}</dt><dd>${v}</dd></div>`)}</dl>${!done&&a.later?html`<p class="cal-news">${a.later.line}</p>`:''}${!done&&a.later?.edit&&s.status==='prepared'&&!sendBusy(a.state)?html`<button type="button" class="secondary cal-later" data-id="${s.id}" data-use-draft="${a.revision}" data-event="${JSON.stringify(a.later.edit)}">${a.later.label}</button>`:''}${!done&&calMails(a)?html`<p class="fine muted">${calMails(a)}</p>`:''}</div>`}
const fin=a.kind==='finish',st=a.state||s.action_status,sent=st?.status===(fin?'done':'sent')&&!snoozeUnverified(st),mail=['email','email_demo'].includes(a.kind),text=draftText(a);
const head=draftHeadLine(a,label,sent,fin,mail);
const short=s.status==='prepared'&&!closed(s)&&draftFolds(s,a),rows=String(text).split('\n').reduce((n,l)=>n+(l.trim()?Math.ceil(l.length/56):1),0);
const key=short?s.id:'draft-'+s.id+'-'+a.revision,fold=short||rows>16,open=expandedBodies.has(key);
return html`<div class="draft${sent?html` sent`:''}${short?html` short`:''}${fold&&!open?html` clamp`:''}" data-clamp="${key}"${sent||fin?'':html` data-rev="${a.revision||''}"`} role="group" aria-label="${fin?(a.message?'Message to post':'What goes out'):(sent?'Sent':'Draft')+' '+(mail?'email':'message')}"><div class="dm">${viaIco(actionVia(a))}<span>${head}</span></div>${mail&&!sent&&leftNote(a)?html`<p class="draft-why">${leftNote(a)}</p>`:''}${mail&&!sent&&INTERCOM_WHY[a.intercom_fallback]?html`<p class="draft-why">${INTERCOM_WHY[a.intercom_fallback]}${a.intercom_fallback==='off'?'':html` <a href="#health" class="draft-connect" data-connect-open="intercom">Connect your own Intercom</a>`}</p>`:''}${earlierLine(a,sent)}${!sent&&replyElsewhere(a)?html`<p class="draft-why">${replyElsewhere(a)}</p>`:''}${!sent?githubWhy(a):''}${self.keptMark?.(s,a)||''}<div class="db${mail?html` mail`:''}">${draftBody(a,text)}</div>${(a.attachments||[]).length?html`<div class="attachments">${draftFileLinks(s.id,a.attachments)}</div>`:''}</div>${fold&&!short?html`<button type="button" class="more" data-more="${key}" aria-expanded="${open}">${open?'Show less':'Show more'}</button>`:''}`}
// The order of the choices in a to-do's … menu (cardActions): a decision's Snooze first, a ready one's Ask for changes.
const SECONDARY={pending:['snooze','reject','complete','accept','change','handoff'],snoozed:['accept','checkin','snooze','complete','reject'],prepared:['change','complete','snooze','reject','handoff']};
// Already handled (a later message, or the teammate's own Machine): nothing to hand on.
// Who an open to-do is about (the one waited on first): a chip that opens their page in the Graph.
// The to-do's pills (status, Work or Personal, who, their organization, the project) are one size; who, organization
// and project each start with the Graph's own icon for it, drawn the same way
const CHIP_ICON={person:'<svg class="ci" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8.5" r="3.2"/><path d="M5.5 19.5c.8-3.4 3.4-5.2 6.5-5.2s5.7 1.8 6.5 5.2"/></svg>',
 org:'<svg class="ci" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 20V5.5h8V20M14 9.5h4V20M4 20h16M9 9h2M9 12.5h2M9 16h2"/></svg>',
 project:'<svg class="ci" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7.5V18a1.5 1.5 0 0 0 1.5 1.5h13A1.5 1.5 0 0 0 20 18V9.5A1.5 1.5 0 0 0 18.5 8H12l-2-2.5H5.5A1.5 1.5 0 0 0 4 7z"/></svg>'};
// Small pictures (a to-do's chips, the Graph's lists and pages), all round (base-design.css): a person's photo
// cover-cropped, an organization's logo contain-fit on a white disc, each with a faint ring that reads on either theme. Their initials sit
// underneath (drawn from data-i, so they're never part of a name's text): they show until the picture loads, when it can't, and when a logo wouldn't read this small (logoReads).
// Photos only as saved on this Machine; logos also as an https link, with no referrer, asked with CORS so its pixels can
// be checked and asked again without when the host refuses that.
const LOGO_URL=/^https:\/\/[^\s"'<>\\]+$/,PHOTO_URL=/^api\/person-photo\?p=[0-9a-f]{32}$/;
// A channel (#general: Slack, Teams, Discord) gets its # in the circle, set as the letters are; a name without letters gets ?
const initials=name=>{const s=String(name||'').trim(),w=s.split(/\s+/).filter(x=>/^\p{L}/u.test(x));return s[0]==='#'?'#':((w[0]?.[0]||'?')+(w.length>1?w.at(-1)[0]:'')).toUpperCase()};
const picImg=(u,px,cors)=>html`<img src="${u}" alt="" width="${px}" height="${px}" loading="lazy" decoding="async" referrerpolicy="no-referrer"${cors?html` crossorigin="anonymous"`:''}>`;
const personPic=(n,big,cls='')=>{const u=PHOTO_URL.test(n.profile?.photo||'')?n.profile.photo:'';return html`<span class="person-pic${big?' big':''}${cls}" data-i="${initials(n.name)}" aria-hidden="true">${u?picImg(u,big?44:26):''}</span>`};
// The owner's photo, else their initials (message_reply's me): their own message in an email's thread and the card they write in
const mePic=s=>personPic({name:s.me?.name||s.from||'',profile:{photo:s.me?.pic}},true);
// Small, the site's own square icon comes before a looked-up logo (often a wide wordmark); big, the other way round.
const orgPic=(n,big,cls='')=>{const p=n.profile||{},u=(big?[p.logo,p.icon]:[p.icon,p.logo]).find(l=>LOGO_URL.test(l||'')||PHOTO_URL.test(l||''))||'';
 return html`<span class="org-pic${big?' big':''}${cls}" data-i="${(String(n.name||'').trim()[0]||'?').toUpperCase()}" aria-hidden="true">${u?picImg(u,big?44:26,LOGO_URL.test(u)):''}</span>`};
// A logo reads small when it draws enough on the white tile, and isn't a wide wordmark (by its shape, or by what it
// draws inside a square). One that fills its square edge to edge (an app icon) drops the tile's padding. A host that
// refuses CORS leaves only its shape to judge.
const logoReads=i=>{const w=i.naturalWidth,h=i.naturalHeight;if(!w||!h||w>2.2*h||h>2.2*w)return false;
 let d;try{const c=document.createElement('canvas');c.width=c.height=24;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(i,0,0,24,24);d=x.getImageData(0,0,24,24).data}catch{return true}
 const ink=k=>255-Math.min(d[k],d[k+1],d[k+2])*d[k+3]/255-(255-d[k+3])>56;
 let n=0,l=24,r=-1,t=24,b=-1;for(let k=0;k<d.length;k+=4)if(ink(k)){n++;const px=k/4%24,py=k/96|0;l=Math.min(l,px);r=Math.max(r,px);t=Math.min(t,py);b=Math.max(b,py)}
 if(n<18||(r-l+1)>2.6*(b-t+1))return false;
 if([0,92,2208,2300].every(ink))i.classList.add('bleed');return true};
document.addEventListener('error',e=>{const i=e.target;if(i?.tagName!=='IMG'||!i.parentElement?.matches('.org-pic,.person-pic'))return;
 if(i.hasAttribute('crossorigin'))i.removeAttribute('crossorigin');else i.remove()},true);
document.addEventListener('load',e=>{const i=e.target;if(i?.tagName==='IMG'&&i.parentElement?.matches('.org-pic:not(.logo-own)')&&!logoReads(i))i.remove()},true);
const chipIcon=(k,n)=>k==='org'?orgPic({name:n.name,profile:{logo:n.logo}},0,' chip-av'):personPic({name:n.name,profile:{photo:n.photo}},0,' chip-av');
const whoFirst=s=>{const p=(s.people||[])[0];if(!p?.name)return null;let w={};try{w=JSON.parse(s.awaiting||'{}')||{}}catch{}
 const waited=s.handoff_wait?.name||w.name;return waited&&(s.people||[]).find(x=>x.name===waited)||p};
// The organization chip shows only when the to-do is about that organization: the review named it (org_node), or the
// to-do's project is with it (one the owner or a review set: graph.card_project_view). Never only because someone on it works
// there (a partner's employer on a home matter).
// A Work to-do no review has judged yet (org_said false: from before this) keeps its person's organization.
const cardOrg=s=>{if(s.org_node?.id)return s.org_node;if(s.project_node?.org?.id)return s.project_node.org;const first=whoFirst(s);
 return s.scope==='work'&&!s.org_said&&first?.org?.id?first.org:null};
const whoChip=s=>{const first=whoFirst(s);if(!first)return orgChip(s);
 // A lookalike sender (machine/people/lookalike.py): their own address, no picture and no link, never the contact they imitate
 if(first.lookalike)return html`<span class="chip scope who lookalike" translate="no">${first.lookalike.sender||first.name}</span>`;
 // A chat the Graph has nobody for (a phone notification's): its name, with no page to open and no picture
 if(!first.id)return html`<span class="chip scope who plain" translate="no"><span>${first.name}</span></span>${orgChip(s,first)}`;
 const short=String(first.name).split(' ')[0];return html`<a class="chip scope who" href="${graphHash(first.id)}" title="Open ${first.name}" aria-label="Open ${first.name}">${chipIcon('person',first)}<span class="who-full">${first.name}</span>${short!==first.name?html`<span class="who-short">${short}</span>`:''}</a>${orgChip(s,first)}`};
const orgChip=(s,first)=>{const o=cardOrg(s);return o?.name&&o.name!==first?.name&&o.name.toLowerCase()!==String(s.project_node?.name||'').toLowerCase()?html`<a class="chip scope who org" href="${graphHash(o.id)}" title="Open ${o.name}" aria-label="Open ${o.name}">${chipIcon('org',o)}<span>${o.name}</span></a>`:''};
// A to-do a teammate has now: Take it back makes it yours again; Hand off to someone else gives it to another one
// (and takes it back from them, see handoffEditor). Both sit in sight, beside the to-do's own buttons.
const canReassign=s=>!closed(s)&&!s.handled_hint&&!!state?.fleet?.on&&['asked','waiting for them'].includes(s.fleet_handoff?.stage)&&!handingOff.has(s.id)&&!redirect(s);
const canHandoff=s=>!closed(s)&&!s.handled_hint&&!!state?.fleet?.on&&s.scope==='work'&&(!s.fleet_handoff||['declined','expired'].includes(s.fleet_handoff.stage))&&!handingOff.has(s.id);
// The way into a card's chat: optional, a small quiet link on the card's top row ("Chat ›"); a dot on its icon when there is
// a conversation behind it already (a run, a note of yours, a coding agent's answer). Typing in Change still changes the card in place.
const CHAT_ICON=html`<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" d="M5 5.5h14a1.5 1.5 0 0 1 1.5 1.5v8.5a1.5 1.5 0 0 1-1.5 1.5h-7.5L7 20.5V17H5a1.5 1.5 0 0 1-1.5-1.5V7A1.5 1.5 0 0 1 5 5.5z"/></svg>`;
const chatHad=s=>!!(s.agent_job||s.latest_feedback||s.change_prompt||s.preparation_status&&s.preparation_status!=='queued');
// A field's words, with its key where there is a keyboard and a mouse
const keyHint=(text,keyed)=>matchMedia('(pointer:fine)').matches?keyed:text;
const chatLink=s=>html`<a class="card-chat-link${chatHad(s)?html` had`:''}" href="#chat=${s.id}" title="${chatHad(s)?'Open the conversation':'Open as a chat'}">${raw(CHAT_ICON)}<span>Chat</span><span aria-hidden="true">›</span></a>`;
// A ready draft the Machine can't send itself (no send path, such as an internal note): Copy draft leads, with why.
// A skill the to-do's run proposed (proposed_skill): what is in it on the card, and Create skill (or Update skill, its before
// and after first) leads. It goes through the owner's own Approve (skill_decide); nothing is installed before that tap.
const skillDecided=s=>!!(s.proposed_skill?.dismissed||s.proposed_skill?.created);
const skillLead=s=>s.status==='prepared'&&!!s.proposed_skill&&!skillDecided(s)&&!stepLeft(s);
// Another step on it still waits for the owner (a message to send, a change to approve): that one leads, and the skill
// has its own button under Read the skill. Creating it then leaves the to-do open (skill_task_waits, machine/app/skills.py).
const stepLeft=s=>taskActions(s).some(a=>{const st=a.state||s.action_status;return [...DRAFT_KINDS,'merge'].includes(a.kind)&&!sendBusy(st)&&st?.status!=='done'});
const skillAside=s=>s.status==='prepared'&&!!s.proposed_skill&&!skillDecided(s)&&stepLeft(s)?html`<div class="skill-do">${skillButton(s,()=>'link')}</div>`:'';
// Created or dismissed (here or in Learning, Skills): the to-do says so and Mark done leads; closing it stays the owner's call.
// The run's saved "Needs you: approve …" no longer holds then, so the status line leaves it out (the stored text stays),
// unless it is a question, a step of the owner's or about a step still left.
const proposedSkillBox=s=>{const p=s.proposed_skill;if(!p||closed(s))return '';if(p.dismissed)return html`<p class="note skill-dismissed">${t('Skill dismissed')}</p>`;if(p.created)return html`<p class="note skill-created">${t('Skill created. Your Machine uses it from now on.')}</p>`;
 if(p.update)return html`<details class="skill-notes"><summary>${t('Read the change')}</summary><div class="skill-ba">${skillBeforeAfter(p.update)}</div></details>${skillAside(s)}`;
 return html`<details class="skill-notes"><summary>${t('Read the skill')}</summary><p><strong translate="no">${p.name}</strong></p><p class="note" translate="no">${t('When: {}',p.description)}</p><div translate="no">${p.body.replace(/^#{1,6}\s+(.+)$/gm,'**$1**').split(/\n\s*\n/).map(x=>x.trim()).filter(Boolean).map(x=>html`<p>${format(x,true)}</p>`)}</div></details>${skillAside(s)}`};
const skillButton=(s,k=ID)=>{const p=s.proposed_skill;return 'update' in p?html`<button class="${k('primary','button')}" data-skill-update="${p.id}" data-settings>${t('Update skill')}</button>`
 :html`<button class="${k('primary','button')}" data-skill-create="${p.id}" data-card="${s.id}">${t('Create skill')}</button>`};
document.addEventListener('click',async e=>{const b=e.target.closest('[data-skill-create]');if(!b)return;e.preventDefault();b.disabled=true;
 try{await skillAct('skill_decide',{id:b.dataset.skillCreate,choice:'approve'});toast(t('Skill created. Your Machine uses it from now on.'));await refresh()}
 catch(err){errCaught(err);b.disabled=false;toast(err.message,true)}});
const draftOnly=(s,smart)=>!needsAsk(s)&&!s.proposed_skill&&s.status==='prepared'&&!smart.some(a=>a.kind!=='open')&&/\bdraft/i.test(s.body||'')&&(s.result_files||[]).some(f=>!/\.pdf$/i.test(f.name));
// One for a web page (a form, a post): its browser can put it there, so Do it leads (the run fills it in and submits after that tap). Same rule as page_draft() in machine/cards.py.
const pageDraft=(s,smart)=>draftOnly(s,smart)&&!s.handled_hint&&smart.some(a=>/^https?:/i.test(a.url||'')&&!a.browser);
const copyLead=(s,smart)=>draftOnly(s,smart)&&!pageDraft(s,smart);
const COPY_WHY='This can’t be sent from here. Copy it to send it yourself.';
// The button row: the action that fits this to-do (its prepared send, Do it, Answer, Mark done, Check in now), Ask for
// changes when there is a draft or result to review, Snooze, and Mark done on a ready one without a draft; then a quiet
// … with Hand off… (a teammate, a connected coding agent and Ask to review on one small sheet), Repeat… and Not
// needed last. Mark done that isn't in sight that way (on a decision, a draft, a pick, behind another lead) is a plain
// button at the row's end on a wider screen, where the whole row fits one line, and tops the … everywhere else (a phone, a
// narrow card, long labels): one of the two at any width, never both. On a run that stopped to ask, and while a teammate has the
// to-do, it only tops the …. A decision has Ask for changes in sight beside its lead (Do it, Prepare). The title, project
// and area change in place (a tap on the title; the project and area under Details). On a phone the … opens as a bottom
// sheet. Ask for changes not in sight stays hidden for the keys and the chat.
// A lead is k=>html``, k mapping its class (and tag): ID keeps it, mmClass makes it a plain … item (no primary; a button goes ghost).
const shStopped=s=>!!s.secondhand?.blocked&&!closed(s);
const ID=c=>c,mmClass=(c,tag)=>[...c.split(' ').filter(x=>x&&x!=='primary'),...(tag==='button'&&!/\bghost\b/.test(c)?['ghost']:[])].join(' '),mmPlain=f=>f(mmClass);
// A doc The Machine made while preparing (Store.make_new_docs): Open the doc leads (a new tab), Mark done and Ask for
// changes beside it, Snooze and the rest in the …. A made doc without a link (Word) has Mark done lead.
const docMade=(s,a)=>a.kind==='doc_write'&&(a.state||s.action_status)?.status==='sent';
const docMadeLink=(s,a)=>docMade(s,a)&&safeURL(a.url||(a.state||s.action_status)?.url)||'';
// LinkedIn sequences that stopped by themselves (machine/app/sequence_stops.py): Resume, or LinkedIn's sign-in window. A
// security check needs both: Open LinkedIn leads until it was pressed, then Resume.
const seqOpened=new Set(),seqLeads=s=>{const {sequences:why,account}=s.reconnect,
 open=k=>html`<button class="${k('primary','button')}" data-signin="${account}" data-seq-open="${s.id}">${t(why==='signed-out'?'Sign in to LinkedIn':'Open LinkedIn')}</button>`,
 go=k=>html`<button class="${k('primary','button')}" data-seq-resume="${s.id}">${t('Resume')}</button>`;
 return why==='signed-out'?[open]:why!=='security-check'?[go]:seqOpened.has(s.id)?[go,open]:[open,go]};
document.addEventListener('click',async e=>{const b=e.target.closest('[data-seq-open],[data-seq-resume]');if(!b)return;
 if(b.dataset.seqOpen){seqOpened.add(b.dataset.seqOpen);render();return}
 const s=(state.suggestions||[]).find(x=>x.id===b.dataset.seqResume);if(!s?.reconnect)return;b.disabled=true;
 try{await sharePost('linkedin_sequences_resume',{why:s.reconnect.sequences,account:s.reconnect.account});toast(t('Resumed'));await refresh()}
 catch(err){errCaught(err);toast(err.message,true);b.disabled=false}});
// a goal's question or test: answered on it, never "done" (todos-goal.js)
function cardActions(s,choices,smartButtons,unmerge,hint,smart){if(s.goal||s.experiment)choices=choices.filter(([c])=>c!=='complete');
 const skill=skillLead(s),copy=copyLead(s,smart)||skill,asked=moveAsk(s)||useAsk(s)||connectAsk(s);
 const made=smart.some(a=>docMade(s,a)),madeLink=smart.some(a=>docMadeLink(s,a));
 if(moveAsk(s))smartButtons=[k=>html`<button class="${k('primary','button')}" data-card-move="${s.id}" data-area="${s.preparation_move_to}">${moveText(s.preparation_move_to)}</button>`,...smartButtons];
 else if(useAsk(s))smartButtons=[k=>html`<button class="${k('primary','button')}" data-card-use="${s.id}">${useText(s.preparation_use)}</button>`,...smartButtons];
 else if(connectAsk(s)&&lazyIn('askconn')&&hereAlready(s))smartButtons=[k=>acFor(hereAlready(s),s.preparation_connect,k('primary','button')),...smartButtons];
 else if(connectAsk(s))smartButtons=[k=>html`<button class="${k('primary','button')}" data-connect-open="${s.preparation_connect}">${t('Connect {}',SERVICE_NAMES[s.preparation_connect]||s.preparation_connect)}</button>`,...smartButtons];
 // A second-hand search the site stopped: Open (its search in The Machine's browser, todos-secondhand.js) leads, Mark done beside it
 else if(shStopped(s))smartButtons=[k=>html`<button type="button" class="${k('primary','button')}" data-sh-open="${s.id}">${t('Open')}</button>`,...smartButtons];
 else if(s.reorder&&self.roGo)smartButtons=[roGo(s)];
 else if(s.reconnect?.sequences&&!closed(s))smartButtons=[...seqLeads(s),...smartButtons];
 // Reconnect: a hosted Machine's sign-in under + Add; a self-hosted one's is its source's, as on its Connections card
 else if(s.reconnect&&!closed(s))smartButtons=[k=>state.manage_url?html`<button class="${k('primary','button')}" data-hosted-reconnect="${s.reconnect.provider}" data-email="${s.reconnect.email}"${s.reconnect.personal?html` data-personal="1"`:''}>${t('Reconnect')}</button>`
  :html`<button class="${k('primary','button')}" data-reconnect="${s.reconnect.source||''}" data-account="${s.reconnect.account||''}" data-signin-source="${s.reconnect.provider}"${s.reconnect.personal?html` data-personal="1"`:''}>${t('Reconnect')}</button>`,...smartButtons];
 if(skill)smartButtons=[k=>skillButton(s,k),...smartButtons];
 else if(copy)smartButtons=[k=>html`<button class="${k('primary','button')}" data-id="${s.id}" data-result="copy">Copy draft</button>`,...smartButtons];
 const answered=s.status==='prepared'&&(outState(s)==='answered'||pageDraft(s,smart));
 const ask=askQuestion(s,smart,hint);
 const mine=ownerStep(s)&&!ask;
 // Mark done leads a result without a draft. One that leaves the owner a step on a page (needs_you) has that page's link,
 // its first button, lead instead, with Mark done beside it; not when another button leads (Copy draft, Reconnect, Retry)
 const done=!copy&&!withTeammate(s)&&!untilReply(s)&&(hint||(s.status==='prepared'&&!answered&&!ask&&!finalStep(s)&&!smart.some(a=>a.kind!=='open')));
 const to=done&&!hint&&!mine&&outState(s)==='needs_you'&&s.preparation_status!=='blocked'&&/^<a (?!.*data-browser)/.test(smartButtons[0]?.(ID));
 if(to){const f=smartButtons.shift();smartButtons.unshift(k=>f((c,x)=>k('open doc-open primary',x)))}
 // machine_fix: Do it runs its one fix
 const base=c=>c==='send'||c==='answer'||(c==='complete'&&(toRead(s)||made&&!madeLink||mine&&!ownFix(s)||done&&!to))||(c==='checkin'&&withTeammate(s))||(c==='retry'&&!ask&&!asked)||(c==='accept'&&(s.status==='pending'||answered||waitAhead(s)||openWriting(s))&&!hint&&(!mine||!!ownFix(s)));
 // Nothing else leads and nothing waits (a pick, a run, a send): Mark done leads, never only in the …
 const waits=ask||/^(queued|starting|running|working)$/.test(s.preparation_status)||s.cleanup&&!cleanupSettled(s)||s.facebook_birthdays||smart.some(a=>{const x=a.state||s.action_status;return a.kind==='shop'||sendBusy(x)&&!/^(sent|undone)$/.test(x.status)});
 const lone=/^(pending|prepared)$/.test(s.status)&&!waits&&!untilReply(s)&&!smartButtons.length&&!choices.some(([c])=>c!=='complete'&&base(c));
 // To read: nothing leads, Done is as quiet as Snooze
 const isPrimary=c=>c==='complete'&&toRead(s)?false:(base(c)&&!(c==='complete'&&shStopped(s)))||(c==='complete'&&lone);
 const btn=([c,t],pre='',k=ID)=>c==='accept'&&s.status==='pending'&&s.skill_proposal?.update?html`<button${pre} class="${k(isPrimary(c)?'primary':'ghost','button')}" data-skill-update="${s.id}">${t}</button>`:c==='change'&&agentAsk(s)?html`<button${pre} class="${k('ghost','button')}" data-agent-ask="${s.id}">Ask for changes</button>`:c==='handoff'?html`<button${pre} class="${k('ghost','button')}" data-fleet-handoff="${s.id}">${t}</button>`:c==='takeback'?html`<button${pre} class="${k('ghost','button')}" data-handoff-take-back="${s.id}">${t}</button>`:c==='checkin'?html`<button${pre} class="${k(isPrimary(c)?'primary':'ghost','button')}" data-handoff-checkin="${s.id}" title="Draft a short nudge for you to send">${t}</button>`:c.startsWith('agent:')?html`<button${pre} class="${k('ghost','button')}" data-agent-hand="${c.slice(6)}" data-card="${s.id}">${t}</button>`:html`<button${pre} class="${k(isPrimary(c)?'primary':c==='reject'?'quiet':'ghost','button')}" data-id="${s.id}" data-choice="${c}"${c==='change'?html` title="${s.status==='pending'?'Tell me how to do it instead':s.status==='prepared'&&smart.some(a=>DRAFT_KINDS.includes(a.kind))?'Tell me what to change in the draft, and I redo it':'Tell me what to change, and I redo it'}"`:c==='accept'&&DO_LABELS.includes(t)?html` title="${window.t(DO_TIP)}"`:''}>${t}</button>`;
 const all=[...choices,...(canHandoff(s)&&s.status!=='snoozed'&&!smart.some(a=>a.kind==='handoff')?[['handoff',s.fleet_handoff?.back?'Hand off to someone else':'Hand off']]:canReassign(s)?[['takeback','Take it back'],['handoff','Hand off to someone else']]:[]),...(canAgent(s)?agentTools().map(t=>['agent:'+t.id,window.t('Hand to {}',t.name)]):[]),...(agentAsk(s)&&!choices.some(([c])=>c==='change')?[['change','']]:[])];
 const head=all.filter(([c])=>isPrimary(c)),order=(toRead(s)?['complete','snooze','reject']:mine&&s.status==='pending'?['accept','snooze','reject','change','handoff']:ask?['handoff','complete','retry','snooze','reject']:answered?['snooze','change','complete','reject','handoff']:SECONDARY[untilReply(s)?'snoozed':s.status])||['complete','snooze','change','reject','handoff'];
 const rank=c=>c.startsWith('agent:')?99:c==='change'&&agentAsk(s)?-1:order.indexOf(c),rest=all.filter(([c])=>!isPrimary(c)).sort((a,b)=>rank(a[0])-rank(b[0]));
 const handing=([c])=>c==='handoff'||c.startsWith('agent:');
 // The lead: the prepared action, else the to-do's primary choice, else its first plain one in order (Check in now while a teammate has it, Unsnooze on a snoozed one)
 // Answer comes before a draft that can't go yet (needs_first)
 const leads=head.map(x=>k=>btn(x,'',k));leads[ask&&outOf(s).needs_first?'push':'unshift'](...smartButtons);
 // a primary leads over a plain link (Open in Maps)
 const first=leads.findIndex(f=>/^<\w+[^>]* class="[^"]*\bprimary\b/.test(String(f(ID))));if(first>0)leads.unshift(...leads.splice(first,1));
 let others=rest;if(!leads.length){const can=rest.filter(x=>!handing(x)&&x[0]!=='reject'),x=can.find(x=>order.includes(x[0]))||can[0];if(x){leads.push(k=>btn(x,'',k));others=rest.filter(y=>y!==x)}}
 // Hand off…: who or what can take it, on one small sheet; a single one is a plain item with its whole name
 const agentName=c=>agentTools().find(t=>'agent:'+t.id===c)?.name;
 const hand=[...others.filter(x=>x[0]==='takeback').map(x=>btn(x)),...others.filter(handing).map(x=>{const full=x[0]==='handoff'?t(x[1]):x[1];return [btn([x[0],x[0]==='handoff'?t('A teammate'):agentName(x[0])||x[1]],html` data-full="${full}"`),btn([x[0],full])]}),...(String(reviewMore(s))?[reviewMore(s)]:[])];
  const sheet=hand.length>1?html`<button type="button" class="ghost" data-mm-open="handoff" aria-haspopup="true">${t('Hand off…')}</button>`:html`${hand.map(h=>Array.isArray(h)?h[1]:h)}`;
 const sub=hand.length>1?html`<div class="mm-sub" role="group" aria-label="${t('Hand off')}" hidden><p class="mm-head"><button type="button" class="mm-back" data-mm-back aria-label="${t('Back')}">‹</button><span>${t('Hand off')}</span></p>${hand.map(h=>Array.isArray(h)?h[0]:h)}</div>`:'';
 const repeat=closed(s)||s.repeats?'':html`<button type="button" class="ghost" data-repeat="${s.id}">${t('Repeat…')}</button>`;
 // Take care of this: hand the whole outcome over as a goal (learning-goals.js goalOpen); not on one its plan made
 const care=!careFits(s)?'':html`<button type="button" class="ghost" data-take-care="${s.id}">${t('Take care of this')}${state.care_hints===true?html`<small>${t(CARE_SAYS)}</small>`:''}</button>`;
 // In sight: Ask for changes on a decision, a draft or a result (each right after the lead), Snooze, and Mark
 // done on a ready one without a draft (with one, at the row's end: tail)
 const draft=smart.some(a=>DRAFT_KINDS.includes(a.kind)),ready=s.status==='prepared'&&!answered&&!ask&&!mine&&!withTeammate(s);
 const review=s.status==='prepared'||(s.status==='pending'&&!mine)||!!agentAsk(s);
 const shown=x=>/^send-/.test(x[0])||x[0]==='snooze'&&!made||x[0]==='change'&&review||x[0]==='complete'&&(ready&&(!draft||made)||ask&&!askBlocked(s)||s.reorder||!!ownFix(s)||shStopped(s));
 const plain=others.filter(x=>!handing(x)&&x[0]!=='reject'&&x[0]!=='takeback');
 // Mark done not in sight (also one behind another lead): twice, at the row's end and atop the …, one of them shown (the CSS and actionsSize)
 const isDone=f=>/choice="complete"/.test(f?.(ID)),tail=!isDone(leads[0])&&all.find(x=>x[0]==='complete'&&(isPrimary(x[0])||!shown(x))),both=tail&&!ask&&!withTeammate(s);
 const items=html`${[tail&&btn(tail,both?html` data-row-fold-menu="d"`:'',mmClass),...leads.slice(1).filter(f=>!isDone(f)).map(mmPlain),...plain.filter(x=>!shown(x)&&x[0]!=='change'&&x[0]!=='complete').map(x=>btn(x)),sheet,repeat,care,unmerge,...others.filter(x=>x[0]==='reject').map(b=>html`<hr class="mm-sep">${btn(b)}`)].filter(Boolean)}`;
 // Snooze folds into the … when its line runs out of room (a long label, a narrow phone), so the … never sits alone on a line: actionsSize below
 // on a phone: the lead on its own row, the rest on one (a long Use … lead too)
 const two=(leads[0]?1:0)+plain.filter(shown).length>2||useAsk(s);
 const fold=String(items)&&plain.find(x=>x[0]==='snooze'&&shown(x));
 const menu=String(items)?html`<details class="more-actions"><summary aria-label="${t('More actions')}" title="${t('More actions')}">${DOTS}</summary><div class="more-menu" role="group" aria-label="${t('More actions')}">${fold?btn(fold,html` data-row-fold-menu`):''}${items}${sub}</div></details>`:'';
 return html`<div class="actions${two?html` two-rows`:''}">${leads[0]?leads[0](ID):''}${plain.filter(shown).sort((a,b)=>made||s.reorder?(a[0]==='complete'?-1:b[0]==='complete'?1:0):(b[0]==='change')-(a[0]==='change')).map(x=>btn(x,x===fold?html` data-row-fold`:''))}${both?btn(tail,html` data-row-fold="d"`,mmClass):''}${menu}${plain.filter(x=>!shown(x)&&x[0]==='change').map(x=>btn(x,html` hidden`))}</div>${copy&&!skill?html`<p class="copy-why">${COPY_WHY}</p>`:''}`}
// A line that runs out of room (a long label in another language, a narrow card) hands its Snooze to the … (it tops the
// menu there) instead of wrapping onto another line (under a lead, the second line; without one, the only one); Ask for changes stays in sight. Measured per row, always
// with Snooze in it (no paint in between), so a row folds only when it really doesn't fit and never flips back and forth.
// A Mark done at its end goes first (tight): it shows only where the whole row is one line, the lead's too.
const actionsWrap=a=>a.querySelector(':scope>.more-actions')?.getBoundingClientRect().top>a.children[a.matches('.two-rows.tight')?1:0].getBoundingClientRect().top+1;
// Many rows at once: every row unfolded, then all measured (one layout), then the ones that wrap folded. Row by row,
// each measure came after the row before's change: a whole layout per to-do on a first load.
function actionsSize(rows){for(const a of rows)a.classList.remove('folded','tight');for(const c of ['tight','folded'])for(const a of rows.filter(actionsWrap))a.classList.add(c)}
// A width it was fitted at already (a list put back as it was, a chat's open and close) or none (out of the page) needs no
// measuring: only a new width does.
const actionsFit=new ResizeObserver(rows=>{const now=[];for(const {target:a,contentRect:r} of rows)if(r.width&&a._fitW!==r.width){a._fitW=r.width;now.push(a)}actionsSize(now)});
// A row drawn anew is fitted before it is painted (by actionsFit alone, which sees it in the same frame: measured here too, it was laid out twice), and again when its width, its labels (a translation) or the font change (all).
// A change in the page measures only the rows it touched and the ones drawn anew, not every row on it (a chat that streams
// in, a time that ticks or a list put back re-measured them all, a forced layout each)
const actionsTouched=new Set();let actionsQueued=0;
const actionsSome=all=>{actionsQueued=0;const rows=[...actionsTouched];actionsTouched.clear();
 for(const f of document.querySelectorAll(`.card .actions${all===true?'':':not([data-fit])'}>[data-row-fold]`))rows.push(f.parentElement);
 const now=[];for(const a of new Set(rows)){if(!a.isConnected||!a.querySelector(':scope>[data-row-fold]'))continue;if(a.dataset.fit==null){a.dataset.fit='';actionsFit.observe(a);if(all!==true)continue}now.push(a)}actionsSize(now)};
// (once a frame at most, still before it is painted: a streaming chat changes the page many times a second)
new MutationObserver(records=>{for(const m of records){const n=m.target.nodeType===1?m.target:m.target.parentElement,a=n?.closest('.card .actions[data-fit]');if(a)actionsTouched.add(a)}
 if(!actionsQueued)actionsQueued=requestAnimationFrame(actionsSome)}).observe(document.body,{childList:true,subtree:true,characterData:true});document.fonts?.ready.then(()=>actionsSome(true));
// A folding text (data-clamp, its Show more data-more with the same key) shows Show more and the fade over its last line
// only when some of it is really cut off. Measured once drawn, before it is painted, and again when its width or the font
// changes and after Show more or Show less: where its text ends against the bottom of its box, so a text that fills its
// lines exactly stays whole at any display scaling (fractional pixels) and line height. Never just one line folded away:
// Show more takes about a line itself, so a text one line over shows whole too, unless another text under the same Show
// more (a ready draft's) needs it anyway: then each folds that is cut at all. A box out of sight keeps what it has.
const clampBox=el=>[el,...el.querySelectorAll(':scope>.db')].find(x=>getComputedStyle(x).maxHeight!=='none')||el;
// How far its text runs past its fold, in lines (0 when it fits), read with the fold on (clampKeys puts it on first)
function clampCut(el){const box=clampBox(el),r=document.createRange();r.selectNodeContents(box);const end=r.getBoundingClientRect().bottom,b=box.getBoundingClientRect(),cs=getComputedStyle(box);
 const ls=getComputedStyle(box.querySelector('p,div')||box),lh=parseFloat(ls.lineHeight)||parseFloat(ls.fontSize)*1.4;
 const over=end-(b.bottom-parseFloat(cs.paddingBottom)-parseFloat(cs.borderBottomWidth))-1;return over>0?over/lh:0}
// All these keys at once: which are in sight, then every fold on, then every measure, then what each shows. One layout
// for them all: measured one by one (fold on, measure, fold off), each forced the whole page's layout again, most of
// the frame that first shows the to-dos on a phone. Each text is measured in its own box, so the others' folds don't
// change what it reads.
function clampKeys(keys){const sets=[];
 for(const key of keys){if(key==null)continue;const k=CSS.escape(key),els=[...document.querySelectorAll(`[data-clamp="${k}"]`)],btns=[...document.querySelectorAll(`button.more[data-more="${k}"]`)];
  if(els.length&&btns.length)sets.push({els,btns,open:btns[0].getAttribute('aria-expanded')==='true',seen:els.map(el=>el.getClientRects().length>0)})}
 for(const s of sets)s.els.forEach((el,i)=>{if(s.seen[i])el.classList.add('clamp')});
 // null: out of sight, keeps what it has
 for(const s of sets)s.over=s.els.map((el,i)=>s.seen[i]?clampCut(el):null);
 for(const s of sets){const any=s.over.some(o=>o==null||o>1);
  s.els.forEach((el,i)=>{if(s.over[i]!=null)el.classList.toggle('clamp',any&&s.over[i]>0&&!s.open)});
  for(const b of s.btns)b.hidden=!any}}
function clampKey(key){clampKeys([key])}
// Behind an open modal (a phone's full-screen sheet, which also takes away the page's scrollbar gutter, so every to-do
// widens a little) a text is measured once the modal closes, and only if its width then differs: measuring each one
// costs the whole page's style and layout twice, and in the frame that opens the sheet that was most of Snooze's time.
const clampLater=new Set();
const clampSeen=new ResizeObserver(rows=>{const keys=new Set(),modal=modalOpen();for(const {target:e,contentRect:r} of rows)if(r.width&&e._fitW!==r.width){if(modal&&!e.closest('dialog[open]')){clampLater.add(e);continue}e._fitW=r.width;keys.add(e.dataset.clamp)}if(keys.size)clampKeys(keys)});
// Observed again, the observer reports each one's width now: no work when it is back where it was measured
document.addEventListener('close',()=>{if(!clampLater.size||modalOpen())return;for(const e of clampLater)if(e.isConnected){clampSeen.unobserve(e);clampSeen.observe(e)}clampLater.clear()},true);
let clampQueued=0;const clampNew=()=>{clampQueued=0;for(const e of document.querySelectorAll('[data-clamp]:not([data-cfit])')){e.dataset.cfit='';clampSeen.observe(e)}};
new MutationObserver(()=>{if(!clampQueued)clampQueued=requestAnimationFrame(clampNew)}).observe(document.body,{childList:true,subtree:true});
const clampAll=()=>clampKeys(new Set([...document.querySelectorAll('[data-clamp][data-cfit]')].map(e=>e.dataset.clamp)));
document.fonts?.ready.then(clampAll);document.fonts?.addEventListener('loadingdone',clampAll);
// after the list's own handler folded or opened it
document.addEventListener('click',e=>{const m=e.target.closest?.('button.more[data-more]');if(m)clampKey(m.dataset.more)});
// A tap on folded text presses its Show more (or a chat text's More), which stays the keyboard's control. Not on open
// text, a link, a selection, a drag or a long press; stopped here so the card's handlers see only the press.
let fDown;document.addEventListener('pointerdown',e=>{fDown=e},true);
document.addEventListener('click',e=>{const x=e.target.closest?.('[data-clamp].clamp,.chat-clamp[data-unclamp-by]:not(.open)'),d=fDown,s=getSelection();
 if(!x||e.button||!e.isTrusted||e.target.closest('a,button,input,select,textarea,summary,label,[role=button],[role=link],[contenteditable]')||!s.isCollapsed&&s.containsNode(x,true)||d&&(Math.hypot(e.clientX-d.clientX,e.clientY-d.clientY)>8||e.timeStamp-d.timeStamp>500))return;
 const q=x.dataset.clamp!=null?`button.more[data-more="${CSS.escape(x.dataset.clamp)}"]:not([hidden])`:`[data-unclamp="${CSS.escape(x.dataset.unclampBy)}"]`;let b;
 for(let p=x.parentElement;p&&!b;p=p.parentElement)b=p.querySelector(q);if(!b||b.getAttribute('aria-expanded')==='true')return;e.stopPropagation();b.click()},true);
// The … menu's Hand off… opens its sheet in place (Back returns); a click outside, Escape or a choice closes the menu.
document.addEventListener('click',e=>{const o=e.target.closest('[data-mm-open],[data-mm-back]');if(!o)return;e.preventDefault();const m=o.closest('.more-menu,.chat-menu-list'),sub=m.querySelector('.mm-sub'),go=o.dataset.mmOpen!=null;
 m.classList.toggle('mm-in',go);if(sub)sub.hidden=!go;(go?sub?.querySelector('button:not([data-mm-back])'):m.querySelector('[data-mm-open]'))?.focus()});
document.addEventListener('toggle',e=>{const d=e.target;if(!d.matches?.('.more-actions,.chat-menu')||d.open)return;const m=d.lastElementChild;m?.classList.remove('mm-in');const sub=m?.querySelector('.mm-sub');if(sub)sub.hidden=true},true);
document.addEventListener('keydown',e=>{if(e.key!=='Escape')return;const d=document.activeElement?.closest?.('.more-actions[open],.chat-menu[open]');if(!d)return;e.preventDefault();d.open=false;d.querySelector('summary')?.focus()});
// A Needs you line ends with one mark: a question keeps its "?" instead of getting ".".
const sentence=t=>{t=String(t).trim();return /[.?!…]$/.test(t)?t:t+'.'};
// A card waiting on the owner's answer: Answer leads and opens the Change editor under the question; Hand off steps back,
// and so does Mark done on a stopped run. Either a result that asks (needsAsk), with nothing to send, or a run that stopped to
// ask the owner: a blocker it wrote itself (no error of the service's own), not a sign-in and not waiting in the browser.
// A result that left the final click (submit, pay, book) to the owner: what that click is, or ''. Same rule as card() in assistant.py.
const finalStep=s=>{if(s.status!=='prepared'||s.handled_hint)return '';const o=outOf(s);return o.state==='your_step'&&o.step||''};
// One that names its questions counts even after a browser step. Same rules as ask_blocked(), ask_text() and
// retry_pointless() in assistant.py.
// A run that named no questions asks nothing (it says what stopped it): Stuck and Try again, never Answer.
const askBlocked=s=>s.preparation_status==='blocked'&&!s.preparation_error&&!!String(s.preparation_reason||'').trim()&&retryLabel(s.preparation_reason)!=='Continue'&&(!!s.preparation_questions?.length||!s.preparation_no_questions&&!s.preparation_browser);
const askNamed=s=>askBlocked(s)&&!!s.preparation_questions?.length;
// To be prepared ahead and not started yet (its turn, or saving usage): Do it starts it now, ahead of the rest (Store._decide)
const waitAhead=s=>s.early&&s.status==='accepted'&&!s.preparation_opened&&(s.preparation_status||'queued')==='queued';
// Its draft is being written because they opened it (machine/app/draft_on_open.py): Do it stays, and joins it
const openWriting=s=>s.early&&s.status==='accepted'&&!!s.preparation_opened;
// The card's state in a word: its chip, and the chat's status line while it is stuck or preparing (chatStatus), so the two never
// disagree. A stopped run comes first: a card whose run stopped is not Preparing any more, whatever its status says.
// Closed by itself once its moment passed (expired_at): Not needed, like a dismissed one, so it never reads as done by them
const lapsed=s=>s.status==='completed'&&!!s.expired_at;
// Everything it had to send went out: Sent, and what the run drafted steps back (Read result has it)
const allSent=s=>{const l=s.status==='prepared'&&!s.needs_owner?taskActions(s):[];return l.length&&l.every(a=>{const st=a.state||s.action_status;return SENDS.includes(a.kind)&&st?.status==='sent'&&!snoozeUnverified(st)})};
const cardState=s=>lapsed(s)?'Not needed':toRead(s)?'To read':cleanupSettled(s)?'Prepared':allSent(s)?'Sent':(s.preparation_status==='working'||s.experiment?.state==='landing'&&!s.experiment.receipts?.landed&&!s.experiment.receipts?.yours)&&!closed(s)?'Working…':s.preparation_status==='blocked'&&!closed(s)&&s.status!=='snoozed'?(s.preparation_error==='stopped'?'Stopped':askBlocked(s)||moveAsk(s)||useAsk(s)||connectAsk(s)||s.preparation_browser&&!s.preparation_error?'Needs your help':'Stuck'):waitAhead(s)?'Not started yet':TODO.PREPARING.includes(s.status)&&s.preparation_status!=='handed'?'Preparing…':label((s.needs_owner||snoozeNeedsAttention(s))?'pending':s.status);
const askQuestion=(s,smart,hint)=>{if(closed(s)||s.status==='snoozed'||hint)return '';if(askBlocked(s))return s.preparation_questions?.length?s.preparation_questions.map(q=>q.question).join(' '):String(s.preparation_reason).trim();
 return s.status!=='prepared'||s.preparation_status==='blocked'||!outOf(s).needs_first&&smart.some(a=>a.kind!=='open')?'':needsAsk(s)};
// A result that waits on what the owner says, not on a tap: a question, or any need with nothing on it that settles it
// (needs_owner). Not a step they do themselves (owner_step: Mark done leads). Same rule as result_ask() in machine/cards.py.
const needsAsk=s=>{const o=outOf(s),q=String(o.needs||'').trim();return o.state==='needs_you'&&(/\?$/.test(q)&&o.needs_first!==false||s.needs_owner===q&&!o.owner_step&&!s.owner_step&&!withTeammate(s))?q:''};
const doVerb=s=>s.do_label||'Do it';
// A draft's Send opens the preview first: the button says so.
const sendLabel=(a,s)=>s&&a.kind==='calendar'&&calMany(s)&&calLeft(s).length&&lazyIn('calsteps')?calAll(calLeft(s)):a.kind==='linear'?(a.label||LIN_LABEL[a.op]):a.kind==='calendar'?a.guests?.length?t(a.op==='create'?'Add and invite':'Save and invite')+' '+a.guests.length:a.removed?.length?'Save guest list':CAL_LABEL[a.op]:a.kind==='doc_write'?DOC_LABEL[a.op]:a.kind==='doc_reply'?'Review and post':[...PERSON_SENDS,'email_demo'].includes(a.kind)&&/^Send\b/.test(a.label||'')?reviewSend(a.label):a.label;
// A step only the owner can do (a visit, a pickup; the review's owner_step): Mark done leads, and Plan it is what The Machine
// can do around it (a calendar slot, directions, a message if plans change). Never Do it. Same rule as controls() in assistant.py.
const ownerStep=s=>!!s.owner_step&&!closed(s)&&s.status!=='snoozed';
// The Machine's own (origin machine): Done, Snooze. From its logs (machine_log): also Not needed, and Do it for a safe fix
// (machine_fix). A set-aside fix (parked_redo): Redo it. reconnect: Reconnect.
const redoLead=s=>s?.parked_redo=='redo'&&s.preparation_status!='blocked',ownFix=s=>s?.machine_fix||redoLead(s)||s?.reconnect;
const ownerStepChoices=(choices,s)=>[...(s?.origin==='machine'&&s.machine_fix?[['accept','Do it']]:redoLead(s)?[['accept','Redo it']]:[]),['complete','Mark done'],...choices.filter(([c])=>c!=='complete'&&(s?.origin!=='machine'||c==='snooze'||(c==='reject'&&(s.machine_log||s.reconnect))||(c==='retry'&&s.parked_redo))).map(([c,t])=>c==='accept'?[c,'Plan it']:[c,t])];
// A to-do's project (graph.set_card_project): a chip to its page, and a small picker to change it or take it off.
// Set by hand it stays; otherwise the review or the project its thread or people are on chose it.
// The chip opens the project's page; Project under Details opens the picker. Its Save waits for a new choice.
const projectChip=s=>s.project_node?html`<a class="chip project-link" href="${graphHash(s.project_node.node_id)}" title="${s.project_node.name}">${raw(CHIP_ICON.project)}<span>${s.project_node.name}</span></a>`:'';
async function cardProjectPick(id,anchor){const inChat=!!anchor.closest('.chat-main');let names=[];try{const r=await request('api/graph?view=projects');names=r.projects||[]}catch(e){errCaught(e);toast(e.message,true);return}
 // The chat or card may have been drawn again while the projects came: the picker goes where its button is now
 if(!anchor.isConnected)anchor=(inChat?document.querySelector(`.chat-layout[data-chat="${CSS.escape(id)}"]`):document.getElementById('task-'+id))?.querySelector('[data-card-project]')||anchor;
 const s=(state.suggestions||[]).find(x=>x.id===id)||{},cur=s.project_node?.node_id||'';document.querySelector('.project-picker')?.remove();
 const box=document.createElement('div');box.className='project-picker';box.setAttribute('role','dialog');box.setAttribute('aria-label','Project for this to-do');
 setHTML(box,html`<label>Project <select>${cur?'':html`<option value="" selected>Choose a project</option>`}${names.map(p=>html`<option value="${p.id}"${p.id===cur?html` selected`:''}>${p.name}</option>`)}</select></label>${cur?html`<a class="pp-open" href="${graphHash(cur)}">${t('Open project')} ›</a>`:''}<div class="actions"><button type="button" class="primary" data-pp="save" disabled>Save</button>${cur?html`<button type="button" class="ghost" data-pp="none">No project</button>`:''}<button type="button" class="quiet" data-pp="cancel">Cancel</button></div>`);
 anchor.closest('details.more-actions,details.chat-menu')?.removeAttribute('open');(anchor.closest('.card')||anchor.closest('.chat-main')||document.body).appendChild(box);const sel=box.querySelector('select');sel.focus();sel.onchange=()=>box.querySelector('[data-pp]').disabled=sel.value===cur;
 box.onclick=async e=>{const b=e.target.closest('[data-pp]');if(!b)return;const k=b.dataset.pp;if(k==='cancel'){box.remove();return}
  const v=k==='none'?'':sel.value;b.disabled=true;
  try{const r=await sharePost('card_project',{suggestion_id:id,project:v});
   const t=(state.suggestions||[]).find(x=>x.id===id);if(t){t.project_node=r.project;t.project=r.project?.name||null}box.remove();toast(r.project?'On '+r.project.name+'.':'Off its project.');if(typeof render==='function')render()}catch(err){errCaught(err);b.disabled=false;toast(err.message,true)}}}
document.addEventListener('click',e=>{const b=e.target.closest('[data-card-project]');if(!b)return;e.preventDefault();cardProjectPick(b.dataset.cardProject,b)});
// A to-do's area (machine/todo_areas.py): a tap on its area chip opens a small picker; Move moves it, with Undo on the toast.
// Its accounts become that area's, so what it may read and send from follows. A run that stopped to ask for a move (preparation_move_to) gets it as the to-do's lead button.
// A company by the name Connections shows (Work · Acme), from api/status areas: only real companies, never a profile's
// own source (todo_areas.companies). The picker starts on the area the run asked for, else where the to-do's people
// point (area_hint), else on Choose… with Move off until one is picked: never just the first.
const areaOrg=id=>(state.areas||[]).find(a=>a.id===id)?.name||String(id).slice(5),manyWork=()=>(state.areas||[]).filter(a=>a.id!=='personal').length>1;
const areaName=id=>id==='personal'?t('Personal'):manyWork()?t('Work at {}',areaOrg(id)):t('Work');
const moveText=id=>id==='personal'?t('Move to Personal'):manyWork()?t('Move to Work at {}',areaOrg(id)):t('Move to Work');
const movedText=id=>id==='personal'?t('Moved to Personal'):manyWork()?t('Moved to Work at {}',areaOrg(id)):t('Moved to Work');
// area_open: the owner gave none and nothing placed it yet: Not placed yet, and any of them can be picked
const moveTargets=s=>!s.area||closed(s)?[]:(state.areas||[]).filter(a=>s.area_open||a.id!==s.area);
// Personal as a chip on its line, under All (Work is the default, and the Work or Personal filter says it already);
// Area under Details shows either and changes it (the picker).
const areaChip=s=>s.scope==='personal'&&scopeFilter==='all'?html`<span class="chip scope">Personal</span>`:'';
const moveAsk=s=>!closed(s)&&s.preparation_status==='blocked'&&!s.preparation_error&&!!s.preparation_move_to&&moveTargets(s).some(a=>a.id===s.preparation_move_to);
// A run stuck on messages from another area (preparation_blocked use_event_ids): "Use this email for this to-do" leads;
// the tap makes them its sources (Store.use_sources) and it carries on by itself. Its accounts and area stay.
const useAsk=s=>!closed(s)&&s.preparation_status==='blocked'&&!s.preparation_error&&!!s.preparation_use?.n&&TODO.RUN_CAN_ASK.includes(s.status);
// A run that needs a source that isn't connected (preparation_blocked connect): Connect Slack leads and opens it in
// Connections; Try again carries on after. Never a setting to change: the to-do asks for nothing else.
const hereAlready=s=>(state.connectors||[]).find(c=>c.service===s.preparation_connect&&!c.shared_by);
const connectAsk=s=>!closed(s)&&s.preparation_status==='blocked'&&!s.preparation_error&&!!s.preparation_connect&&TODO.RUN_CAN_ASK.includes(s.status);
const useText=u=>u.mail?(u.n===1?t('Use this email for this to-do'):t('Use these emails for this to-do')):(u.n===1?t('Use this message for this to-do'):t('Use these messages for this to-do'));
async function cardUse(id,b){if(b)b.disabled=true;
 try{const r=await sharePost('card_use_sources',{suggestion_id:id,decision_id:crypto.randomUUID()});
  await refresh();if(typeof chatId!=='undefined'&&chatId===id&&typeof chatPoll==='function')chatPoll();toast(r.line)}
 catch(err){errCaught(err);toast(err.message,true)}finally{if(b)b.disabled=false}}
document.addEventListener('click',e=>{const b=e.target.closest('[data-card-use]');if(!b)return;e.preventDefault();b.closest('details.more-actions,details.chat-menu')?.removeAttribute('open');cardUse(b.dataset.cardUse,b)});
async function cardMove(id,area,b,undo){if(b)b.disabled=true;
 try{const r=await sharePost('card_move',{suggestion_id:id,decision_id:crypto.randomUUID(),...(undo?{undo}:{area})});
  document.querySelector('.area-picker')?.remove();await refresh();if(typeof chatId!=='undefined'&&chatId===id&&typeof chatPoll==='function')chatPoll();
  if(undo){toast(t('Undone.'));return}
  // one that asked for it carries on by itself: Preparing shows on it
  toast(movedText(r.area));
  toastEl.append(' ',make('button',{type:'button','data-move-undo':r.decision_id,'data-id':id},t('Undo')));toastFor(15000)}
 catch(err){errCaught(err);toast(err.message,true)}finally{if(b)b.disabled=false}}
function cardAreaPick(id,anchor){const s=(state.suggestions||[]).find(x=>x.id===id)||{},to=moveTargets(s);document.querySelector('.area-picker')?.remove();if(!to.length)return;
 const pick=[s.preparation_move_to,s.area_hint,to.length===1&&to[0].id].find(x=>x&&to.some(a=>a.id===x))||'';
 const box=document.createElement('div');box.className='project-picker area-picker';box.setAttribute('role','dialog');box.setAttribute('aria-label',t('Area for this to-do'));
 setHTML(box,html`<label>${t('Move to')} <select>${pick?'':html`<option value="" disabled selected>${t('Choose…')}</option>`}${to.map(a=>html`<option value="${a.id}"${a.id===pick?html` selected`:''}>${areaName(a.id)}</option>`)}</select></label><div class="actions"><button type="button" class="primary" data-ap="move"${pick?'':html` disabled`}>${t('Move')}</button><button type="button" class="quiet" data-ap="cancel">${t('Cancel')}</button></div>`);
 anchor.closest('details.more-actions,details.chat-menu')?.removeAttribute('open');(anchor.closest('.card')||anchor.closest('.chat-main')||document.body).appendChild(box);
 const sel=box.querySelector('select');sel.focus();sel.onchange=()=>{box.querySelector('[data-ap="move"]').disabled=!sel.value};
 box.onclick=e=>{const b=e.target.closest('[data-ap]');if(!b)return;if(b.dataset.ap==='cancel'){box.remove();return}if(sel.value)cardMove(id,sel.value,b)}}
document.addEventListener('click',e=>{const m=e.target.closest('[data-card-move]');if(m){e.preventDefault();m.closest('details.more-actions,details.chat-menu')?.removeAttribute('open');cardMove(m.dataset.cardMove,m.dataset.area,m);return}
 const p=e.target.closest('[data-card-area]');if(p){e.preventDefault();cardAreaPick(p.dataset.cardArea,p);return}
 const u=e.target.closest('[data-move-undo]');if(u){e.preventDefault();$('#toast').classList.remove('show');cardMove(u.dataset.id,null,null,u.dataset.moveUndo)}});
// First-use tips (Store.first_tips): on a new person's first to-dos, one short line under the buttons of the to-do it is
// about, one at a time. 'send' on the first ready draft (nothing goes out until Send), else 'change' on the first open
// to-do (Ask for changes and Not needed, named as their buttons and working like them). A tip goes
// for good, on every device, once its button is used or × closes it. render() picks the to-do (tipSend, tipChange).
let tipSend='',tipChange='';const tipsGone=new Set();
const firstTips=()=>(state.first_tips||[]).filter(x=>!tipsGone.has(x));
const TIP_SEND_KINDS=[...SENDS,'email_demo'];
const sendTipFits=s=>s.status==='prepared'&&!closed(s)&&!s.handled_hint&&!withTeammate(s)&&taskActions(s).some(a=>TIP_SEND_KINDS.includes(a.kind)&&draftText(a)&&!sendBusy(a.state||s.action_status));
function tipDone(tip){if(!firstTips().includes(tip))return;tipsGone.add(tip);
 sharePost('tip_done',{tip})
  .then(r=>{if(Array.isArray(r?.first_tips))state.first_tips=r.first_tips}).catch(()=>{})}
const tipLine=(tip,text)=>lazyIn('milestone')?milestoneTip(tip,text):slotIn('milestone');
function firstTip(s,section,choices){if(closed(s)||section!=='For you')return '';
 if(tipSend)return tipSend===s.id?tipLine('send',t('You can edit it before it goes. It only goes out when you press Send.')):'';
 const change=choices.find(([c])=>c==='change'),reject=choices.find(([c])=>c==='reject');
 if(tipChange==='next'&&change&&reject&&!agentAsk(s)&&!withTeammate(s))tipChange=s.id;
 if(tipChange!==s.id||!change||!reject)return '';  // drawn again as the result it was (todos-redo.js), it may have neither
 const act=([c,label])=>html`<button type="button" class="tip-act" data-id="${s.id}" data-choice="${c}">${t(label)}</button>`;
 return tipLine('change',html`${choices.some(([c,l])=>c=='accept'&&DO_LABELS.includes(l))?html`${t(DO_TIP)}<br>`:''}${htmlT('Not quite right? {} tells me what to change. {} clears it.',act(change),act(reject))}`)}
// A send held for a new message in the thread: that message (who, when, a few words), a tap to read it, and a redo of the draft for it.
function heldBy(s,m){const who=m.from||'';
 return html`<div class="held-by"><p class="held-who">${who?html`<b translate="no">${who}</b>`:''}${who&&m.at?' · ':''}${m.at?time(m.at,true):''}</p>${m.snippet?html`<p class="held-snip" translate="no">${m.snippet}</p>`:''}<div class="held-acts"><button type="button" class="ghost" data-id="${s.id}" data-held-redo="${who}">${t('Redo for this message')}</button>${m.event_id?html`<button type="button" class="link" data-id="${s.id}" data-held-read="${m.event_id}">${t('Read it')}</button>`:''}</div></div>`}
// Whether a link opens one of the to-do's own source messages (original_urls): the same page, its query aside.
const ownConversation=(s,url)=>{const key=u=>{try{const x=new URL(u);return x.origin+x.pathname.replace(/\/$/,'')+x.hash}catch{return null}};
 const k=key(url);return k!=null&&(s.original_urls||[]).some(u=>key(u)===k)};
function suggestionCard(s,section){if(s.went)return wentRow(s);writtenHere(s);
const reply=s.conversation_reply,checking=reply?.todo_state==='checking',smart=checking?[]:taskActions(s),tpSent=taskPageSent(s,smart);
// A result that only answered, explained or planned leaves the task itself to do: Do it leads again. So does a draft for a web page.
const answered=s.status==='prepared'&&(outState(s)==='answered'||pageDraft(s,smart));
const buy=smart[0]?.kind==='shop'&&!closed(s);
// A kind's own box, drawn by its lazy part as <box>Box (cleanupBox and fbBirthdaysBox under 'routinetodos'; goalBox: a goal proposal)
const box=buy?'buy':s.cleanup?.kind==='inbox'?'inboxclean':s.cleanup||s.facebook_birthdays?'routinetodos':s.digest?'digest':s.subs?'subs':s.secondhand?'secondhand':s.reorder?'reorder':s.goal||s.experiment?'goal':'';
const handled=!closed(s)&&s.handled_hint?(()=>{try{return JSON.parse(s.handled_hint)}catch{return {}}})():{},hint=handled.reason||'';
const ask=!checking&&askQuestion(s,smart,hint);
// Try again already ran without anything new and stopped asking again: retrying alone won't help, so it isn't offered.
const retryPointless=s.preparation_cause==='retry'&&askBlocked(s);
const asked=s.send_later?[['send-now','Send now'],['send-time','Change time'],['send-cancel','Cancel'],['reject','Not needed']]:ask?[...(askNamed(s)?[]:[['answer','Answer']]),...(s.preparation_status==='blocked'&&!retryPointless?[['retry',retryLabel(s.preparation_reason)]]:[]),['complete','Mark done'],['snooze','Snooze'],['reject','Not needed']]:withTeammate(s)?[['checkin','Check in now'],['complete','Mark done'],['snooze','Snooze'],['reject','Not needed']]:s.status==='pending'?[...(s.preparation_status==='blocked'?[['retry',retryLabel(s.preparation_reason)]]:[['accept',s.labels?.accept||doVerb(s)]]),['complete','Mark done'],['snooze','Snooze'],['change','Ask for changes'],['reject',s.labels?.reject||'Not needed']]:s.status==='snoozed'||untilReply(s)?[s.handoff_wait?['checkin','Check in now']:['accept','Unsnooze'],['snooze',untilReply(s)?'Snooze':'Change time'],['complete','Mark done'],['reject','Not needed']]:[...(s.preparation_status==='blocked'?[['retry',retryLabel(s.preparation_reason)]]:answered||waitAhead(s)||openWriting(s)?[['accept',doVerb(s)]]:[]),['complete','Mark done'],['snooze','Snooze'],['change','Ask for changes'],['reject','Not needed']];
const choices=checking?[['complete','Mark done']]:toRead(s)?[['complete','Done'],['snooze','Snooze'],['reject','Not needed']]:box&&!closed(s)?asked.filter(([c])=>(s.facebook_birthdays?['snooze','reject']:['complete','snooze','reject']).includes(c)):ownerStep(s)&&!ask?ownerStepChoices(asked,s):asked;
const undo=closed(s)&&s.undo_until&&Date.parse(s.undo_until)>Date.now();
const confirming=!closed(s)&&snoozeChecks(s),status=confirming?t('Sending…'):cardState(s),tn=confirming?'lavender':lapsed(s)||toRead(s)?'muted':tone(cleanupSettled(s)?'prepared':(s.needs_owner||snoozeNeedsAttention(s))?'pending':s.status);
// One status line, under the title: where it stands and what's left for you. A later sign that it's
// handled wins over the result's own line; nothing else repeats it.
const letters=x=>String(x||'').toLowerCase().replace(/[^\p{L}\p{N}]+/gu,''),titleSays=x=>letters(x)===letters(s.title);  // "Reseal the shower." under that title says nothing
const statusLine=(()=>{const line=(text,cls='',mood)=>html`<p class="note status-line${cls}"${moodAt(mood)}>${format(text)}</p>`;
 // Snoozed from a Change ("remind me about this on Tuesday"): the card says until when, like the Snooze button's.
 if(s.send_later&&(s.status==='snoozed'||s.send_later.unread))return line(laterLine(s));
 if(s.status==='snoozed'&&s.snoozed_until&&outState(s)==='snoozed')return line('Snoozed until '+snoozedUntil(s.snoozed_until));
 if(closed(s)&&expiredLine(s))return line(expiredLine(s),' outcome done');
 if(closed(s))return doneLine(s);
 if(reply)return line(reply.text);
 if(s.checking)return line(s.checking,' done-line');
 if(s.status==='snoozed')return '';
 // To read says so in words, in place of its chip
 if(readHint(s))return line(readHint(s),' read-line');
 let o=null;if(s.status==='prepared'&&s.outcome)try{o=JSON.parse(s.outcome)}catch{}
 if(o?.state==='already_done')return line('Looks done already. Mark it done if that’s right.',' outcome done');
 // rows left by hand
 if(cleanupSettled(s)){const n=s.cleanup.items.filter(i=>i.state==='yours').length;return line(n?t(s.cleanup.kind==='inbox'?'Done, except {} to finish by hand.':s.cleanup.kind==='spam'?'Done, except {} to mark as spam yourself.':'Done, except {} to unsubscribe by hand.',n):'Finished. Mark it done if it looks right.',' outcome done')}
 // Back by itself after waiting on someone (return_waiting): why it is here again
 if(!hint&&stillWaiting(s))return line(stillWaiting(s)+(chasing(s)?' '+t('A short nudge may help now.'):''),' outcome');
 if(hint)return line((handled.fleet?'Done: ':'Looks handled: ')+hint,' handled');
 if(ask&&s.preparation_status==='blocked')return askLine(s,ask);
 // Not started yet: its wait line (preparationNote) is the one line
 if(s.early&&s.status==='accepted'&&!waitAhead(s))return line('Preparing this ahead, so it arrives ready.');
 // A send on its way or done has its own line below; the result's needs line no longer holds.
 if(smart.some(a=>sendBusy(a.state||s.action_status)&&!['local_preparation','paused'].includes((a.state||s.action_status)?.status)))return '';
 // With a teammate (and nothing new to send them): their line says where it is, not an older "Needs you".
 if(withTeammate(s)||['asked','waiting for them'].includes(s.fleet_handoff?.stage)&&!redirect(s)&&['needs_you','your_step'].includes(o?.state))return '';
 // Only a holding reply is ready, the work itself is still to do (holding_reply, machine/cards.py)
 if(s.needs_owner&&!titleSays(s.needs_owner)&&smart.some(a=>a.still_owed))return line(cap(s.needs_owner),' outcome','needs');
 // What the run left for the owner: amber only on a Needs you one (its chip says so); beside a ready draft, plain
 if(o?.state==='needs_you'&&!titleSays(o.needs)&&(!skillDecided(s)||/\?$/.test(o.needs)||o.owner_step||stepLeft(s)))return line(/\?$/.test(o.needs)&&!needsAsk(s)?t(messageDrafts(s).length||copyLead(s,smart)?'The draft is ready. One question: {}':'The result is ready. One question: {}',o.needs):cap(sentence(o.needs)),s.needs_owner?' outcome':'',s.needs_owner&&'needs');
 // Waiting on a step still open elsewhere (a review, a merge, their reply): an open to-do, never "Looks done"
 if(o?.state==='waiting')return line(t('Waiting on: {}',sentence(o.waiting_on||'')),' outcome');
 // For you's header says it once (sectionNote)
 if(s.early&&s.status==='prepared'&&smart.some(a=>a.kind!=='open'))return '';
 // Prepared is not done: while a draft, change or final click still waits for them, never "Finished" (next_actions.WAITING_KINDS).
 // said once, in For you's header
 if(s.status==='prepared'&&(!o||o.state==='done')&&smart.some(a=>[...DRAFT_KINDS,'merge'].includes(a.kind)))return '';
 if(o?.state==='answered')return line('Answered. Nothing done yet.');
 if(o?.state==='snoozed')return line('Back, as you asked.');
 if(o?.state==='your_step')return line('Ready for you to check and '+o.step+'.',' outcome');
 if(o?.state==='done')return line('Finished. Mark it done if it looks right.',' outcome done');
 return ''})();
// Like the site's demo card: a ready draft shows in an inset box, the source line sits under the content, and the prepared action leads the button grid.
const drafts=(s.status==='prepared'||s.send_later)&&!tpSent?smart.filter(a=>DRAFT_KINDS.includes(a.kind)&&draftText(a)):[];
// One faint line, like the site: the source itself opens the original; Read result and Copy draft (when there is a draft or file) sit at its end.
    const calOnly=smart.length&&smart.every(a=>a.kind==='calendar')&&!s.result_files?.length;
    const links=html`${(s.status==='prepared'&&!calOnly&&!waitsAfterOwner(s))||s.result_files?.length?html`<button type="button" class="link" data-id="${s.id}" data-result="read">Read result</button>${(messageDrafts(s).length||s.result_files?.length)&&!copyLead(s,smart)&&!s.proposed_skill?html`<button type="button" class="link" data-id="${s.id}" data-result="copy">Copy draft</button>`:''}`
     // a to-do from meeting notes (a recording's, a meeting app's): Read notes opens them whole, as its source line does
     :notesTodo(s)?html`<button type="button" class="link" data-id="${s.id}" data-original="read">Read notes</button>`:''}`,results=String(links)?html`<span class="foot-links">${links}</span>`:'';
    const readLabel=isEmail(s)?'Read email':'Read message',src=s.source_line?sourceHtml(s.source_line):'';
    // an open to-do shows where it came from on the to-do itself, a closed one under Details
    const srcOut=!closed(s)&&section!=='Chat';
    const original=s.routine?.name?routineSource(s):hasOriginal(s)?html`<button type="button" class="link read-original via-${cardViaIcon(s)}" data-id="${s.id}" data-original="read" aria-label="${readLabel}" title="${readLabel}">${src||readLabel}</button>`:src?html`<p class="source">${src}</p>`:'';
// What only matters on a second look folds behind one Details: a closed to-do's coding agent result and the files it was
// made with, your note and the source line. The row under it keeps
// Details, when it comes back and the result links; a closed to-do's Reopen sits on the same row.
    // Back to chase someone: its line says what is left, so its summary, from when the wait began, is only here
    const panel=html`${section!=='Chat'&&chasing(s)&&!askedBody(s)?html`<div class="body" translate="no">${format(bodyAfterTitle(s.title,resultLinks(s).plain()),true)}</div>`:''}${section==='Chat'||!briefIn(s)?'':fleetBriefDetails(s)}${section==='Chat'?'':cardFields(s)}${section==='Chat'?'':techPanel(s,ask)}${closed(s)?html`${agentBlock(s)}${cardFiles(s)}`:''}${teamLearningsUsed(s)}${s.latest_feedback?html`<div class="saved-feedback" data-chat-open="${s.id}" title="Open the chat"><div class="row"><strong>${s.latest_feedback.asked?.length?'Your answer':'Your note'}</strong>${time(s.latest_feedback.created_at,true)}<a class="see-chat" href="#chat=${s.id}">See in chat ›</a></div><blockquote>${format(s.latest_feedback.feedback)}</blockquote></div>`:''}${original&&!srcOut?html`<div class="card-source">${original}</div>`:''}`;
    // a closed one's body is one line until Details opens
    const detailsOpen=expandedDetails.has(s.id),toggle=String(panel)||closed(s)&&section!=='Chat'&&String(s.body||'').length>40;
    // the one Show more of a short ready to-do leads the row
    const shared=section!=='Chat'&&cardDrafted(s),sharedOpen=expandedBodies.has(s.id);
    const back=s.snoozed_until&&!s.handoff_wait&&!s.send_later,foot=shared||toggle||back||results||section!=='Chat'?html`<div class="card-foot"><span class="foot-row">${shared?html`<button type="button" class="more" data-more="${s.id}" aria-expanded="${sharedOpen}">${sharedOpen?'Show less':'Show more'}</button>`:''}${toggle?html`<button type="button" class="link details-toggle" data-details="${s.id}" aria-expanded="${detailsOpen}" aria-controls="details-${s.id}">Details</button>`:''}${back?html`<span class="back-on" title="${date(s.snoozed_until)}">${backLabel(s.snoozed_until)}</span>`:''}${results}</span>${section==='Chat'?'':chatLink(s)}</div>${toggle?html`<div class="card-details" id="details-${s.id}"${detailsOpen?'':html` hidden`}>${panel}</div>`:''}`:'';
// A step without a draft box above it (one with nothing to read first) carries its service's logo on its button instead.
// A page the task's own run worked on opens in the Machine's browser (its viewer, with that tab in front), never in yours.
// A link to the to-do's own conversation (its source message in Slack, Gmail, Teams…) reads it here, in the viewer
// with what was said around it; the viewer keeps the link out at its foot.
const viewHere=a=>a.kind==='open'&&!a.browser&&hasOriginal(s)&&ownConversation(s,a.url);
const viewIn=s.browser_view&&!smart.some(a=>a.browser)?[{kind:'open',browser:true,label:s.browser_view.label,site:s.browser_view.site}]:[];
const smartButtons=s.status==='prepared'&&!buy?[...smart.filter(a=>a.kind!=='calendar'||!calGoing(s)&&a===(calLeft(s)[0]||a)),...viewIn].map(a=>a.kind==='handoff'?(canHandoff(s)||redirect(s)?k=>html`<button class="${k('primary','button')}" data-fleet-handoff="${s.id}">${drafts.includes(a)?'':viaIco(actionVia(a),true)}${a.to_name?'Review handoff to '+String(a.to_name).split(' ')[0]:a.label||'Hand off'}</button>`:''):a.kind==='open'&&a.browser?k=>html`<a class="${k('open'+(finalStep(s)?' primary':''),'a')}" href="${safeHref(state.browser_link||'#')}" target="_blank" rel="noopener" data-browser-show="${s.id}"${a.site?html` title="${a.site}, in your Machine’s browser"`:''}>${a.label} ↗</a>`:viewHere(a)?k=>html`<button type="button" class="${k('open','button')}" data-id="${s.id}" data-original="read">${a.label}</button>`:a.kind==='open'?k=>html`<a class="${k('open','a')}" href="${safeURL(a.url)}" target="_blank" rel="noreferrer">${a.label} ↗</a>`:docMadeLink(s,a)?k=>html`<a class="${k('open doc-open primary','a')}" href="${safeHref(docMadeLink(s,a))}" target="_blank" rel="noreferrer">${t('Open the doc')}</a>`:!(a.kind==='finish'&&(a.state||s.action_status)?.status==='done')&&!sendBusy(a.state||s.action_status)?Object.assign(k=>html`<button class="${k('primary','button')}" data-id="${s.id}" data-smart="${a.revision}">${drafts.includes(a)?'':viaIco(actionVia(a),true)}${sendLabel(a,s)||(a.kind==='prepare'?'Prepare next step':'Review and send')}</button>`,{send:esc(a.revision)!==''}):'').filter(Boolean):[];
// A stuck run's technical details, under the to-do's Details (one toggle on the to-do, never two).
function techPanel(s,ask){return s.preparation_status==='blocked'&&s.preparation_details&&!closed(s)&&s.status!=='snoozed'?html`<div class="tech-log"><p class="tech-head">Technical details</p><pre>${linkText(ask?plainDetails(s.preparation_details):s.preparation_details)}</pre></div>`:''}
// Under Details, a to-do's name, project and area (an open one's), each a tap to change (Rename, the project picker, the area
// picker). The title also renames with a tap on it, or E. What only matters on a second look sits here too, off the to-do's
// line: its area when it can't move (Work isn't on the line), how it repeats in full, and who added it (with when).
function cardFields(s){const f=(k,v,attr)=>html`<div><dt>${t(k)}</dt><dd><button type="button" class="field" ${attr}="${s.id}"><span translate="no">${v}</span></button></dd></div>`,ro=(k,v)=>html`<div><dt>${t(k)}</dt><dd class="ro">${v}</dd></div>`;
 const rule=!closed(s)&&s.repeats?.rule?repeatText(s.repeats.rule,s.repeats.anchor):'',came=cameIn(s);
 return html`<dl class="card-fields">${f('Name',codeText(s.title),'data-rename')}${s.project_node?f('Project',s.project_node.name,'data-card-project'):''}${moveTargets(s).length?f('Area',s.area_open?t('Not placed yet'):areaName(s.area),'data-card-area'):s.scope&&!closed(s)?ro('Area',s.scope==='work'?t('Work'):t('Personal')):''}${s.done_when?html`<div><dt>${t('Done when')}</dt><dd class="ro" translate="no">${s.done_when}</dd></div>`:''}${rule?ro('Repeats',rule):''}${came?ro('Added',html`${time(came,true)}${s.origin==='owner'?html` · <span>${t('by you')}</span>`:''}`):''}</dl>`}
// A merged fix stays reversible for a day.
const unmerge=TODO.WITH_RESULT.includes(s.status)&&smart.some(a=>a.kind==='merge'&&Date.parse((a.state||s.action_status)?.undo_until||'')>Date.now())?html`<button data-id="${s.id}" data-unmerge="1">${t('Undo merge (a fix)')}</button>`:'';
// Title first, then one quiet line: its state (when the section doesn't say it already), due, how it repeats, who, their
// organization, the project and Personal (only under All: Work is the default), and when it came in at the end. Who added
// it is under Details (cardFields). Chat sits at the end of the Details row. Closed ones
// are compact (is-closed).
const sendNotes=!s.send_later?.unread&&(s.status==='prepared'||s.status==='completed')?smart.map(a=>{
 const st=a.state||s.action_status;
 if(a===tpSent||s.status==='completed'&&st?.status!=='sent')return '';
 if(a.kind==='calendar'&&calMany(s))return s.status==='completed'&&calStepsIn()?calDoneNote(s,a):'';  // open: each line of the list says it
 const note=actionNote(a.kind==='intercom'&&st?{...st,as_name:a.as_name}:st,a.kind,a);
 if(!note)return '';
 const warn=snoozeUnconfirmed(st),ok=st.status==='sent'&&!snoozeUnverified(st);
 return html`<p class="note${warn?' send-warning':ok?' sent-ok':''}"${warn?html` role="alert"`:''}>${smart.length>1&&a.label?a.label+': ':''}${note}</p>${st.status==='blocked'&&st.held_by?heldBy(s,st.held_by):''}${['queued','sending'].includes(st.status)?html`<div class="send-progress" aria-hidden="true"><i></i></div>`:''}`
}):'';
return html`<article id="task-${s.id}" class="card todo t-${tn}${closed(s)?html` is-closed`:''}" data-status="${s.status}"><h3>${section==='Chat'?html`<span translate="no">${codeText(s.title)}</span>`:html`<a class="title-link" href="#chat=${s.id}" title="Open the chat"><span translate="no">${codeText(s.title)}</span></a>`}</h3><div class="meta"><div class="card-badges">${closed(s)?closedChip(s):status!==section&&!readHint(s)&&!['Look done','Waiting on others'].includes(section)?chip(status,tn,(confirming?' sending':'')+(/…$/.test(status)?' busy':'')):''}${dueChip(s)}${repeatChip(s)}${s.routines?lazyIn('routinetodos')?routineChip(s):slotIn('routinetodos'):''}${whoChip(s)}${projectChip(s)}${areaChip(s)}${s.status==='pending'&&s.deliver_after&&new Date(s.deliver_after)>new Date()&&deliveryLabel(s.deliver_after)?chip(deliveryLabel(s.deliver_after),'muted'):''}<span class="meta-side">${closed(s)?'':time(cameIn(s),true)}</span></div></div>${mergeOffer(s)}${stillLine(s)}${doneElsewhere(s)}${statusLine}${outboxLine(s)}${tpSent&&s.task_page.lead?html`<p class="tp-lead" translate="no">${s.task_page.lead}</p>`:box&&lazyIn(box)?html`<div class="kind-box">${self[(box!=='routinetodos'?box:s.cleanup?'cleanup':'fbBirthdays')+'Box'](s,smart[0],section)}</div>`:(box&&lazyRun(box,render),briefOwn(s)||section!=='Chat'&&allSent(s)?'':cardBody(s,section))}${lookalikeLine(s)}${gapLine(s,hint)}${helpsLine(s)}${section==='Chat'?'':careHint(s)}${clashLine(s)}${basedOnLine(s)}${closed(s)?'':cardFiles(s)}${handedNote(s)}${s.follow_up?.advice&&s.status==='prepared'?html`<p class="note">${t('The Machine would stop here: {}',s.follow_up.advice)}</p>`:''}${skillHintNote(s)}${s.family_invite?lazyIn('faminvite')?familyInviteNote(s):slotIn('faminvite'):''}${fleetNote(s)}${briefIn(s)?fleetBriefNote(s):''}${meetBlock(s)}${reviewBlock(s)}${closed(s)?'':agentBlock(s)}${original&&srcOut?html`<div class="card-source">${original}</div>`:''}${srcOut&&s.turned_on?lazyIn('routinetodos')?turnedOn(s.turned_on):slotIn('routinetodos'):''}${drafts.filter(a=>a.kind!=='calendar'||!calMany(s)||a===drafts.find(x=>x.kind==='calendar')).map(a=>draftBox(s,a,drafts.length>1?a.label:''))}${section!=='Chat'?explanationLine(s):''}${!changing.has(s.id)&&otherDraft(s,responseDraft(s))||''}${s.routine_change&&!closed(s)?lazyIn('routinetodos')?routineChangeBlock(s):slotIn('routinetodos'):''}${tpSent?taskPageSentLine(s,tpSent):''}${taskPageBlock(s)}${['queued','starting','running','blocked'].includes(s.preparation_status)&&!closed(s)&&s.status!=='snoozed'?preparationNote(s,ask,section!=='Chat'):''}${s.change_prompt?.status==='uncertain'&&!closed(s)&&s.status!=='snoozed'?html`<p class="note">I couldn’t confirm the message asking what to change. If it arrived, reply to it; otherwise use Ask for changes here.</p>`:''}${sendNotes}${foot}${confirming?'':closed(s)?html`<div class="actions">${s.follow_up?.back?html`<button class="ghost" data-fu-back="${s.id}">${t('Bring back')}</button>`:undo&&s.status!=='completed'?html`<button class="ghost" data-id="${s.id}" data-choice="undo">Undo</button>`:''}${s.status==='completed'&&undo&&(s.expired_at||closedLooksDone(s))?html`<button class="ghost" data-id="${s.id}" data-choice="undo">Undo</button>`:s.status==='completed'?html`<button class="ghost" data-id="${s.id}" data-choice="reopen">Reopen</button>`:''}</div>`:html`${changing.has(s.id)?html`<div class="change-editor${ask?html` answer-editor`:''}"><label for="feedback-${s.id}">${ask?'Your answer to The Machine':s.status==='pending'?'How should I do it instead?':'What should I change?'}</label><div class="mic-wrap"><textarea id="feedback-${s.id}" spellcheck="true" autocapitalize="sentences" data-keep="ask|${s.id}|${ask||''}" placeholder="${keyHint(ask?'Type it here':'Tell me what to change',ask?'Type it here (Ctrl+Enter sends)':'Tell me what to change (Ctrl+Enter saves)')}"></textarea>${micBtn()}</div>${ask?'':changePills(responseDraft(s))}<div class="actions"><button class="primary" data-id="${s.id}" data-choice="other"${ask?html` data-answer="1"`:''}>${ask?'Send answer':'Save changes'}</button>${ask?'':smartButtons.filter(f=>f.send).map(f=>f(()=>'ghost'))}<button class="ghost" data-id="${s.id}" data-choice="cancel-change">Cancel</button></div></div>`:''}${handoffEditor(s)}${reviewEditor(s)}${agentEditor(s)}${agentAskEditor(s)}${dismissing.has(s.id)?html`<div class="change-editor dismiss-editor"><p class="dismiss-q" id="dismiss-q-${s.id}">Why isn’t this needed? <small>Optional</small></p><div class="reason-chips" role="group" aria-labelledby="dismiss-q-${s.id}">${['Not relevant','Wrong facts','Already handled'].map(r=>html`<button type="button" class="reason" aria-pressed="false" data-id="${s.id}" data-choice="dismiss-pick" data-reason="${r}">${r}</button>`)}</div><textarea id="dismiss-${s.id}" spellcheck="true" autocapitalize="sentences" rows="1" aria-label="Note (optional)" placeholder="Add a note (optional)"></textarea><div class="actions"><button class="primary" data-id="${s.id}" data-choice="dismiss-typed">Confirm not needed</button><button class="ghost" data-id="${s.id}" data-choice="cancel-dismiss">Cancel</button></div></div>`:''}${changing.has(s.id)||dismissing.has(s.id)||handingOff.has(s.id)||reviewing.has(s.id)||reviewHolds(s)||agentEditing.has(s.id)||agentAsking.has(s.id)||pageApprove.has(s.id)||s.routine_change&&lazyIn('routinetodos')&&routineChangeOpen.has(s.id)?'':html`${meetOpen(s)?meetActions(s):briefOwn(s)?briefIn(s)?fleetBriefActions(s):'':s.fleet_handoff?.back&&s.status!=='snoozed'&&!ask?handoffBackActions(s,choices,unmerge,hint,smart):cardActions(s,choices,smartButtons,unmerge,hint,smart)}${firstTip(s,section,choices)}`}`}</article>`;
}
// Success notices clear themselves after a few seconds; errors stay until the next notice.
let noticeTimer;const notice=(text,error=false)=>{const n=$('#notice');n.textContent=text;n.className=error?'error':'';clearTimeout(noticeTimer);if(text&&!error)noticeTimer=setTimeout(()=>{if(n.textContent===text)n.textContent=''},4500)};
// Preparing shows a live clock and the latest steps the AI run took; Needs your help keeps the technical details folded away.
const steps=new Map(),liveDrafts=new Map(),openTech=new Set();
const elapsed=v=>{const t=Math.max(0,Math.floor((Date.now()-new Date(v))/1000));return Math.floor(t/60)+':'+String(t%60).padStart(2,'0')};
// A preparation that waits on the browser (a sign-in, a captcha, a code) offers it: the viewer when this install has one
// (with the task's tab brought to the front there too), otherwise its tab brought to the front on this computer.
// Sign in only while the run waits on a sign-in right now (b.sign_in); past that step, even while still on the
// browser, it's only Open the browser.
// Open the browser: a link to the viewer when there is one (the Browser pane on a computer), else a button that brings
// the browser on this computer to the front. In the chat the run's live picture is that link (peekHTML).
const browserOpen=(id,b,img='')=>{const at=html`data-browser-focus="${id}" data-task="${id}" data-page="${b.page||''}"`,cls=img?'peek-thumb':'browser-link',lab=img?html` aria-label="Open the browser" title="What the browser shows now"`:'';
 return safeURL(b.link)?html`<a class="${cls}" href="${safeHref(b.link)}" target="_blank" rel="noopener" ${at}${lab} data-quiet>${img||'Open the browser'}</a>`:html`<button type="button" class="${cls}" ${at}${lab}>${img||'Open the browser'}</button>`};
const browserLink=(id,b)=>!b?'':html`${b.sign_in?html`<button type="button" class="browser-link" data-signin data-task="${id}" data-page="${b.page||''}">Sign in</button> `:''}${browserOpen(id,b)}`;
// A run that stopped to ask: its questions as the Needs you line, each answered on its own (its quick picks, else a
// short field with the run's suggestion in it), and one Answer that sends them all (todos-ask.js).
const askValue=(s,i)=>{const p=askPicks.get(s.id)||{},q=s.preparation_questions[i];return i in p?p[i]:q.options?.length?'':q.suggestion||''};
// What the robot shows beside a to-do's question or why it stopped (todos-moods.js)
const moodAt=m=>state?.robot_moods&&m?(lazyPart('moods').catch(()=>{}),html` data-mood="${m}"`):'';
function askLine(s,ask){const qs=s.preparation_questions||[],one=qs.length===1,miss=askMissing.get(s.id);
 if(!qs.length)return html`<p class="note status-line outcome"${moodAt('needs')}>${'Needs you: '+sentence(ask)}</p>`;
 return html`<div class="note status-line outcome ask-line">${one?'':html`<span${moodAt('needs')}>Needs you:</span>`}${qs.map((q,i)=>{const v=askValue(s,i),f=`ask-${s.id}-${i}`;
  return html`<div class="ask-q" data-q="${i}"><p id="${f}-q"${moodAt(one&&'needs')}>${(one?'Needs you: ':'')+sentence(q.question)}</p>${q.options?.length?html`<div class="reason-chips" role="group" aria-labelledby="${f}-q">${q.options.map(o=>html`<button type="button" class="reason pick" aria-pressed="${String(v===o)}" data-id="${s.id}" data-choice="pick" data-q="${i}" data-pick="${o}">${o}</button>`)}</div>`:html`<textarea class="ask-field" id="${f}" rows="1" maxlength="500" data-ask-field="${s.id}" data-q="${i}" data-keep="ask|${s.id}|q${q.question}" aria-labelledby="${f}-q" placeholder="Your answer">${v}</textarea>`}${miss?.has(i)?html`<p class="ask-need">${t('Needs an answer')}</p>`:''}</div>`})}<div class="ask-send"><button class="primary" data-id="${s.id}" data-choice="ask-send"${qs.every((q,i)=>q.options?.length&&!askValue(s,i))?html` disabled`:''}>Answer</button></div></div>`}
// What is typed is kept for a redraw, and takes the mark off; Ctrl+Enter sends them all, as Answer does (todos-ask.js)
$('#suggestions').addEventListener('input',e=>{const f=e.target.closest?.('[data-ask-field]');if(!f)return;const id=f.dataset.askField,q=+f.dataset.q;
 askPicks.set(id,{...askPicks.get(id),[q]:f.value});if(f.value.trim()&&askMissing.get(id)?.delete(q))render()});
$('#suggestions').addEventListener('keydown',e=>{const f=e.target.closest?.('[data-ask-field]');if(f&&e.key==='Enter'&&(e.ctrlKey||e.metaKey)&&!e.isComposing){e.preventDefault();f.closest('.ask-line').querySelector('[data-choice=ask-send]').click()}});
// Typing in a box that keeps its text (todos-kept-box.js) has that part come now
document.addEventListener('input',e=>{if(e.target.dataset.keep)lazyPart('keptbox').catch(()=>{})});
// Technical details on a card that asks: without local paths or long internal IDs.
const plainDetails=t=>String(t||'').replace(/(?:~|\/home|\/tmp|\/var|\/Users|memory|data)\/[^\s,;:)"'”]+/g,'…').replace(/\b(?=[A-Za-z0-9_-]*\d)[A-Za-z0-9_-]{20,}\b|\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b/g,'…');
// A run's latest three steps, one line each, in a box that keeps its height from the start: the to-do doesn't grow
// line by line while it works.
const stepItems=list=>{if(state?.robot_at_work)lazyPart('atwork').catch(()=>{});return html`${(list||[]).slice(-1).map(x=>html`<li title="${x.title}" data-look="${x.look||''}">${x.title}</li>`)}`};
// A plain reply while it is written (machine/app/one_turn.py), where its draft lands.
// The draft as it is written, with no buttons. The saved one takes its place unfolded, so the text under their eyes stays; however its run ended, this one goes
const liveDraft=id=>liveDrafts.get(id)?html`<div class="draft"><div class="db" translate="no">${liveDrafts.get(id)}</div></div>`:'';
const writtenHere=s=>{if(['starting','running'].includes(s.preparation_status)||!liveDrafts.delete(s.id))return;for(const k of [s.id,...(s.next_actions||[]).map(a=>'draft-'+s.id+'-'+a.revision)])expandedBodies.add(k)};
// Why a queued run waits (s.preparation_hold from the dispatcher: why, until): said on its to-do instead of "I'll start
// shortly." for minutes. No hold: it starts within seconds. ai: its start waits for the Gateway to come back (a reboot,
// a restart), shown instead of a live "Preparing…" timer; it carries on by itself (assistant.py PREPARATION_WAITING).
function holdNote(h){if(!h)return '';const when=pauseWhen(h.until);
 if(h.why==='slack')return t('Waiting for {}…','Slack');
 if(h.why==='ai')return h.note||t('Waiting for the AI to come back. Then I’ll carry on.');
 if(h.why==='signin')return t('{} is signed out. Sign in again and I’ll carry on.',h.name);
 if(h.why==='limit')return when?t('Waiting for the usage limit to reset. Starts around {}.',when):t('Your AI is at its limit. I’ll carry on when there’s room.');
 if(h.why==='budget')return when?t('Saving usage for now. Starts around {}.',when):t('Saving usage for now. Starts when there’s room.');
 if(h.why==='retry')return when?t('Trying again around {}.',when):'';
 return {after:t('Starts after the current one.'),busy:t('Starts when one of the running to-dos finishes.'),others:t('Starts after the other to-dos.'),paused:t('Follow-ups are paused.')}[h.why]||''}
// A running to-do's line: that it works, how long, and its step. Its chat has the same one (todos-chat-thread.js), with the robot beside it.
const prepRow=(s,more='')=>html`<div class="prep-main"><p class="note">${s.preparation_ran_long?'This is taking longer than usual. Trying once more.':html`<span class="prep-word">Preparing…</span>`} ${s.preparation_started_at?html`<span class="elapsed" data-since="${s.preparation_started_at}">${elapsed(s.preparation_started_at)}</span>`:''}${s.preparation_retried&&!s.preparation_ran_long?' · second try':''} ${more}</p><ul class="steps" data-steps="${s.id}" aria-live="polite">${stepItems(steps.get(s.id))}</ul></div>`;
// folded: the run's technical details sit under the to-do's one Details (techPanel), not in a second toggle here.
function preparationNote(s,ask='',folded=false){
if(s.preparation_hold?.why==='slack')return html`<p class="note">${holdNote(s.preparation_hold)}</p>`;
if(s.preparation_status==='starting'&&s.preparation_error==='openclaw_unavailable')return html`<p class="note">${holdNote({why:'ai'})}</p>`;
if(s.preparation_status==='queued')return html`<p class="note">${holdNote(s.preparation_hold)||(s.preparation_ran_long?'This is taking longer than usual. Trying once more.':s.preparation_retried?'That attempt didn’t finish, so I’m trying once more…':s.preparation_signed_in?'Signed in. I’ll start shortly.':'I’ll start shortly.')}</p>`;
// A blocker that asks the owner already leads as the Needs you line: not said twice.
if(s.preparation_status==='blocked')return html`${ask?(s.preparation_browser?html`<p class="note">${browserLink(s.id,s.preparation_browser)}</p>`:''):html`<p class="note"${moodAt({Stuck:'sorry','Needs your help':'needs'}[cardState(s)])}>${format(s.preparation_reason||'I couldn’t finish this. You can try again or change the request.')} ${browserLink(s.id,s.preparation_browser)}</p>`}${s.preparation_details&&!folded?html`<details class="tech" data-tech="${s.id}" ${openTech.has(s.id)?'open':''}><summary>${ask?'Technical details':'Details'}</summary><pre>${linkText(ask?plainDetails(s.preparation_details):s.preparation_details)}</pre></details>`:''}`;
return html`<div class="prep">${prepRow(s,html`<span data-browser="${s.id}">${browserLink(s.id,s.preparation_browser)}</span>`)}<div class="peek" data-peek="${s.id}">${peekHTML(s.id)}</div></div><div class="live-draft" data-live-draft="${s.id}">${liveDraft(s.id)}</div>`}
// While a preparation works in the browser, its card shows that tab live: a small picture every few seconds (right of
// the steps; below them on a phone), larger on a click. Only the tab the run opened itself. It stays, with its last
// picture, between browser steps (the model thinking, a command in between: run_tab) and goes once the run is done
// with the browser (it ends, is ready, or waits on the owner) or closes that tab.
const peeks=new Map();
// The chat shows the same picture where its Open the browser link is (a slot with data-peek-via): a click there opens
// the Browser pane, as the link does; without a picture the slot holds the link itself, or nothing (quiet) while the
// run isn't waiting on the browser.
const peekHTML=(id,b)=>{const p=peeks.get(id);if(!(p?.on&&p.image))return b&&!b.quiet?browserLink(id,b):'';const img=html`<img alt="The Machine’s browser, now" src="${p.image}">`;
 return b?browserOpen(id,b,img):html`<button type="button" class="peek-thumb" data-peek-open="${id}" aria-label="See the browser larger" title="What the browser shows now">${img}</button>`};
function paintPeek(id){const p=peeks.get(id);for(const slot of document.querySelectorAll(`[data-peek="${CSS.escape(id)}"]`)){const img=slot.querySelector('img');
 if(img&&p?.on&&p.image){if(img.getAttribute('src')!==p.image)img.src=p.image;continue}
 // In the chat the picture coming or going keeps the thread where it is (at the end it stays at the end)
 const h=html`${peekHTML(id,'peekVia' in slot.dataset?JSON.parse(slot.dataset.peekVia||'{}'):null)}`;if(slot.innerHTML===String(h))continue;
 if(slot.closest('.chat-main'))chatKeepPlace(()=>setHTML(slot,h));else setHTML(slot,h)}
 const d=$('#peek-dialog');if(d.open&&d.dataset.task===id){if(p?.on&&p.image)$('#peek-image').src=p.image;else d.close()}}
// Stop in the larger view: the Browser view's own stop (chat_stop, via the browser) for the to-do whose run it shows,
// with no question first. Only while that run is on the browser; once pressed it goes, and the view with it. The
// close keeps the focus when the view opens (autofocus), so Enter never stops a run.
function peekStopPaint(){const d=$('#peek-dialog'),b=$('#peek-stop'),id=d.dataset.task,s=(state.suggestions||[]).find(x=>x.id===id),on=!!(d.open&&id&&peeks.get(id)?.on);
 b.hidden=!on;b.disabled=false;const label=s?.title?t('Stop “{}”',s.title):t('Stop');b.title=label;b.setAttribute('aria-label',label)}
$('#peek-stop').onclick=async()=>{const d=$('#peek-dialog'),b=$('#peek-stop'),id=d.dataset.task,title=(state.suggestions||[]).find(x=>x.id===id)?.title||'';if(b.hidden||!id)return;b.disabled=true;
 try{const r=await sharePost('chat_stop',{suggestion_id:id,via:'browser'});
  b.hidden=true;const p=peeks.get(id);if(p)p.on=false;paintPeek(id);toast(r?.stopped?t('Stopped “{}”',title):t('“{}” had already finished.',title))}
 catch(err){errCaught(err);toast(err.message,true);b.disabled=false;return}
 // The to-do, as it waits now (Stopped, Try again), is brought into view and takes the focus the closed view gave up
 try{await refresh()}catch{}listAll();const el=document.getElementById('task-'+id);if(el){el.scrollIntoView({block:'center'});kbFocus(el,false)}};
$('#peek-dialog').addEventListener('close',()=>{$('#peek-stop').hidden=true});
setInterval(async()=>{if(document.hidden)return;for(const [id,p] of peeks){if(!p.on)continue;if(!document.getElementById('task-'+id)){peeks.delete(id);continue}
 try{const r=await request('api/peek?id='+encodeURIComponent(id));p.on=r.on;if(r.image)p.image=r.image;paintPeek(id)}catch{}}},2500);
document.addEventListener('click',e=>{const b=e.target.closest('[data-peek-open]');if(!b)return;const id=b.dataset.peekOpen,p=peeks.get(id);if(!p?.image)return;const d=$('#peek-dialog');d.dataset.task=id;$('#peek-image').src=p.image;d.showModal();peekStopPaint()});
// Just done: to-dos the owner confirmed a final step on ("On it. I'll report back.") that the step closed by itself
// (assistant.py report_done). They show at the top with what happened until Got it, for at most a day, then only in Done.
const REPORT_MS=864e5;
const justDone=list=>list.filter(s=>s.status==='completed'&&s.done_report&&Date.now()-Date.parse(s.done_report)<REPORT_MS);
const justDoneList=items=>items.length?html`<div class="section-head just-done-head" id="section-just-done"><h2>Just done</h2><span class="count">${items.length}</span><button type="button" class="ghost just-done-seen" data-report-seen="${items.map(s=>s.id).join(',')}">Got it</button></div>${items.map(s=>suggestionCard(s,'Just done'))}`:'';
document.addEventListener('click',async e=>{const b=e.target.closest?.('[data-report-seen]');if(!b)return;e.preventDefault();b.disabled=true;const ids=b.dataset.reportSeen.split(',').filter(Boolean);
 try{await sharePost('card_report_seen',{ids});
  for(const s of state.suggestions||[])if(ids.includes(s.id))s.done_report=null;render()}
 catch(x){errCaught(x);toast(x.message,true);b.disabled=false}});
