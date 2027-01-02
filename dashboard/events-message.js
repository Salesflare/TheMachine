// A lazy part (dashboard_parts.LAZY 'msgview'): how a message reads in the viewer, by its kind. events-email.js
// openEmail, events-list.js openOriginal and openSources, and graph-record.js openTeamThread load it with
// lazyPart('msgview') before they draw a message.
// Its styles (events-message.css, no comments there: a lazy part's styles ship with theirs, comments and all):
// - a chat's header stays below the sticky title;
// - a day or a mark (what the owner did with the conversation, markLine) is a quiet centered pill,
//   as far from the bubbles above as below, and closer to the next pill; in an email's thread (markThread) the marks
//   are a band of their own between two cards;
// - messenger chats look like their app: bubbles on both sides without a line, the owner's in the accent, a run's
//   bubbles close together; a bubble's time sits in its lower right corner and its text ends in a gap as wide as the
//   time, so the bubble grows to fit text and time on one line, the time shares the last line when it fits, else it
//   gets a short row of its own (the bubble's own line height is 0, its children's 1.5);
// - a link bubble is the link (its name and site fill it); a watched page's change shows what it had struck through
//   and quiet, what it has on the accent's tint.
// What a source is, when nobody sent it: never the raw kind ("calendar"), and never "Signal" for a kind nothing names
// (source_kind's 'signal'), which reads as the Signal app
const KIND_LABEL={calendar:'Meeting invite',email:'Email',phone:'Android notification',signal:'Original',note:'Note',message:'Message'};
// a heading starts with a capital, as the to-do's source line does ("meeting notes" reads Meeting notes), never iMessage's i
const kindLabel=k=>t(KIND_LABEL[k]||k||'Original').replace(/^[a-z](?![A-Z])/,c=>c.toUpperCase());
// A message reads by its view (machine/store/message_view.py: email, chat, notification or card), and says each thing
// once: the dialog's title, the header, Details and the body never repeat each other (sameText). `shown`: the dialog's
// title, so a subject or a title that is already up there isn't said again.
const sameText=(a,b)=>{const n=s=>String(s??'').toLowerCase().replace(/[^\p{L}\p{N}]+/gu,' ').trim();return !!n(a)&&n(a)===n(b)};
// "Sam Lee <sam@x.example>, lee@y.example" as [{name,addr}]
const mailPeople=v=>{const out=[];String(v||'').replace(/(?:"([^"]*)"|([^,<"]*?))\s*<([^<>\s]+@[^<>\s]+)>|([^\s,<>"]+@[^\s,<>"]+)/g,(m,q,n,addr,bare)=>{out.push({name:groupSender((q??n??'').trim()),addr:(addr||bare).trim()});return ''});return out};
// '"a@x" <a@x>' has no name; Details writes "Sam Lee <sam@x>", else the address
const mailName=p=>p.name&&!sameText(p.name,p.addr)&&!/^\S+@\S+$/.test(p.name)?p.name:'';
const mailFirst=p=>{const n=mailName(p);return n&&!n.includes('@')?n.split(/\s+/)[0]:p.addr};
const mailFull=p=>{const n=mailName(p);return n?`${n} <${p.addr}>`:p.addr};
const msgWhen=o=>html`<time datetime="${o.occurred_at}">${fmtDHM(o.occurred_at,{weekday:'short',day:'numeric',month:'short'})}</time>`;
// The Inbox opens CRM email as a conversation; the standalone original still opens under its subject.
const viewTitle=o=>location.hash.startsWith('#conversations')&&o.conversation_person?.name||(isChat(o)||o.view==='chat'?o.subject||chatTitle(o)||o.app||'':o.view==='notification'?o.title||o.app_name||'':o.title||'');
// Where it opens outside, named as the to-do cards name it: "Open in Salesflare ↗"
// with the source's own mono icon, as on the to-do cards (via-* in todos-chat.css)
const OPEN_VIA={gmail:'gmail',slack:'slack',whatsapp:'whatsapp',telegram:'telegram',linkedin:'linkedin',x:'x',intercom:'intercom',github:'github',docs:'gdocs',calendar:'gcal'};
// Outlook mail reads as gmail.message too: its link says which
const outlookURL=u=>/^https:\/\/outlook\./.test(u);
const openVia=o=>'via-'+(o.source==='gmail.message'&&outlookURL(o.url)?'outlook':OPEN_VIA[o.source?kindService(o.source):'']||(o.view==='email'||o.kind==='email'?'mail':'link'));
const openLink=o=>!o.url||!safeURL(o.url)?'':html`<p class="email-open"><a class="read-original ${openVia(o)}" href="${o.url}" target="_blank" rel="noreferrer">${o.kind==='calendar'?t(calOpenLabel(o.url,o.account_id)):o.app?t('Open in {} ↗',o.app):o.kind==='email'?t('Open in {} ↗',outlookURL(o.url)?'Outlook':'Gmail'):t('Open original')}</a></p>`;
const attachmentsHTML=(o,id)=>attachmentChips(o.attachments,a=>'api/attachment?id='+id+'&event='+encodeURIComponent(o.event_id)+'&part='+encodeURIComponent(a.part));
const srcIcon=o=>o.source?html`<span class="icon">${markIco(sourceMark(o.source,o.account_id,o.app))}</span>`:'';
// A notification: its app with its icon and the time, then its title (when the dialog's title isn't it) and text, once each
function noteHead(o,shown){const app=o.app_name||o.app||kindLabel(o.kind);
 return html`<div class="email-meta"><div class="email-from"><span class="msg-app">${srcIcon(o)}${sameText(app,shown)?'':html`<strong translate="no">${app}</strong>`}</span>${msgWhen(o)}</div>${o.title&&!sameText(o.title,shown)?html`<div class="msg-note-title" translate="no">${o.title}</div>`:''}</div>`}
// GitHub's reasons a notification came (message_view.GITHUB_REASONS)
const GH_REASON={author:'You opened it',mention:'Mentioned',team_mention:'Your team was mentioned',review_requested:'Review requested',assign:'Assigned to you',comment:'You commented',state_change:'You changed its state',subscribed:'You follow it',security_alert:'Security alert',invitation:'Invitation',ci_activity:'CI activity'};
const GH_STATE={open:'Open (a state)',closed:'Closed',merged:'Merged',draft:'Draft'};
const botTag=bot=>bot?html` <span class="msg-bot">${t('Bot')}</span>`:'';
// An item with a state (an issue, a deal, a payment, a doc comment): where it is, its state, who, why, the time
function cardHead(o,shown){const c=o.card||{},state=GH_STATE[c.state];
 // the Bot tag says it: "sweeper Bot", not "sweeper[bot] Bot"
 const bare=(n,bot)=>bot?String(n).replace(/\[bot\]$/i,''):n;
 const who=c.comment_by?html`${t('Comment by {}',bare(c.comment_by,c.comment_bot))}${botTag(c.comment_bot)}`:c.author?html`${t('By {}',bare(c.author,c.bot))}${botTag(c.bot)}`:o.from&&!sameText(o.from,shown)?html`${sender(o.from)}`:'';
 return html`<div class="email-meta"><div class="email-from"><span class="msg-app">${srcIcon(o)}<strong translate="no">${c.ref||o.app||kindLabel(o.kind)}</strong>${state?html`<span class="msg-state msg-${c.state}">${t(state)}</span>`:''}</span>${msgWhen(o)}</div>${who?html`<div class="email-to" translate="no">${who}</div>`:''}${c.reason&&GH_REASON[c.reason]?html`<div class="msg-why">${t(GH_REASON[c.reason])}</div>`:''}${o.title&&!sameText(o.title,shown)?html`<div class="email-subject" translate="no">${o.title}</div>`:''}${o.details?html`<details class="email-headers"><summary>${t('Details')}</summary><pre class="email-tech">${o.details}</pre></details>`:''}</div>`}
function messageHTML(o,id,i,shown){
const head=o.view==='notification'?noteHead(o,shown):o.view==='card'?cardHead(o,shown):mailHead(o,shown);
return html`${head}${attachmentsHTML(o,id)}<div class="email-body" data-email-body="${i}"><p class="muted">Loading…</p></div>${rxBadge(o)}${o.context?html`<details class="msg-context"><summary>${t(o.recording?'Transcript':'Description')}</summary><div class="msg-md">${chatMarkdown(o.context)}</div></details>`:''}${o.kind==='calendar'&&!o.raw?html`<p class="email-open"><button type="button" class="link" data-open-meeting="${o.event_id}">${t('Notes and transcript')}</button></p>`:''}${openLink(o)}`}
// A plain-text email's body (mailText, its quote behind •••) is the lazy part 'mailtext' (events-message-text.js)
// A watched page's change (message_view.shape_page_change): the lines it had struck through and quiet, the lines it has
// highlighted, the lines around them as they are, a little space between changes far apart. No diff marks.
const pageChangesHTML=o=>html`<div class="email-text page-changes">${o.changes.map(c=>c.kind==='was'?html`<del class="pc-was">${c.text}</del>`
 :c.kind==='now'?html`<ins class="pc-now">${c.text}</ins>`:c.text?html`<span class="pc-same">${c.text}</span>`:html`<span class="pc-gap"></span>`)}</div>`;
// Long bodies fold behind Show more, so a long issue or thread isn't a wall
function foldLong(box){if(box.classList.contains('msg-fold-open')||box.nextElementSibling?.classList.contains('msg-more'))return;box.classList.add('msg-folded');
 if(box.scrollHeight<=box.clientHeight+40){box.classList.remove('msg-folded');return}
 const b=document.createElement('button');b.type='button';b.classList.add('link','msg-more');b.textContent=t('Show more');b.onclick=()=>{box.classList.remove('msg-folded');box.classList.add('msg-fold-open');b.remove()};box.after(b)}
// msgRoute's message (key, o: as eventsFor), and whether it opens in the viewer (read only, or not one to answer here):
// then what the viewer draws with (emailOpen's parts) and an email's full text are here first, so it opens drawn,
// never growing or moving after it slid in.
async function viewReady(key,o,read){await lazyPart('emailframe');const [f]=await eventsFor(key,o);
 return [f,(read||!f?.reply)&&await Promise.all([...['mailtext','rx','msgcall','msgticks','threadend','replywin','convpeople'].map(lazyPart),f?.kind==='email'&&emailViewFor('',f)])]}
// A numbers source's series ("Clicks by week (first day): 2026-09-29 217, 2026-10-06 231") with its days as the owner writes
// them: "Sep 29: 217 · Oct 6: 231", each day kept beside its number
const figureDays=text=>text.replace(/(\d{4}-\d\d-\d\d) (-?[\d.,]*\d%?)(, )?/g,(_,day,n,more)=>`${localeDate(new Date(day+'T12:00'),DL,{day:'numeric',month:'short'})}: ${n}`.replace(/ /g,'\u00a0')+(more?'\u00a0· ':''));
async function fillMessage(container,o,id){
const box=container.querySelector('.email-body');if(!box||box.dataset.filled)return;box.dataset.filled='1';
// an invite's raw guest addresses: the meeting's With has them by name
const said=String(o.body||'').replace(/\r\n/g,'\n').split('\n').filter(l=>!(o.kind==='calendar'&&/^Participants: /.test(l))).map(l=>o.figures?figureDays(l):l).join('\n').trim();
const text=()=>{setHTML(box,o.changes?.length?pageChangesHTML(o):said?o.format==='markdown'?html`<div class="msg-md">${chatMarkdown(said)}</div>`:mailText(said):o.view==='notification'||o.view==='card'&&o.card?'':html`<p class="muted">${t(o.unreadable||'No description.')}</p>`);requestAnimationFrame(()=>foldLong(box))};
// a message around the source reads as its stored text; an email's, when it is HTML, in the email frame (mailShown)
const shown=()=>lazyPart('mailhtml').then(()=>mailShown(box,said,o,id,text),text);
if(o.kind!=='email'||o.near){(o.kind=='email'?shown:text)();return}
const view=await emailViewFor(id,o);if(!view.html){await shown();if(view.failed)emailRetry(container,box,o,id);return}
// its frame (events-email-frame.js)
lazyPart('emailframe').then(()=>emailFrame(box,view,o,id),text)}
function wireMessage(d,o,id=''){const fill=()=>{if(d.open)fillMessage(d,o,id)};fill();d.addEventListener('toggle',fill)}
// The full email didn't come (Gmail or the Machine didn't answer): the saved text stays, with one line to try again.
// Not when there is no full email to read (an email from another provider): that is the saved text alone.
function emailRetry(container,box,o,id){const p=document.createElement('p');p.className='email-retry muted';
setHTML(p,html`${t('Couldn’t load the full email.')} <button type="button" class="link" data-email-retry>${t('Try again')}</button>`);box.append(p);
p.querySelector('button').onclick=()=>{delete box.dataset.filled;setHTML(box,html`<p class="muted">Loading…</p>`);fillMessage(container,o,id)}}
// Chats (Slack, WhatsApp, Telegram, Intercom and the rest: event_views' chat) read as one thread, oldest first: the
// conversation named once on top (it stays in view while the thread scrolls), a day line when the day changes, each
// sender's run of messages under their name and time once, a light time inside a run only after a pause. The to-do's
// own message (main: one or more) is outlined under a "This to-do" line (mark: "This message" or "New messages" when
// opened by itself) when the thread holds more, and the viewer opens on it; quiet: no outline, it only opens on it.
// A Slack thread's replies (slack_thread: their first message's slack_ts) hang under that message, whenever they came,
// indented along one line; when that message isn't stored, they do so where they start, under In thread. The number is
// Slack's own (slack: around's threads), not how many are here: the rest is one press away, in place (slackOpen), and a
// thread with none here is only that line. An older message's thread stands where it was last answered. A reply also
// sent to the channel (slack_both) shows once: in the channel's flow, or in its thread when that is what's open.
// Each sender has their avatar as the Inbox and their page show it (personPic): the Graph's photo (pic), else their
// initials.
// One link opens the whole thread where it lives. Slack's :emoji: codes read as emoji (chatEmoji).
const THREAD_VIA={Slack:'slack',WhatsApp:'whatsapp',Telegram:'telegram',Signal:'signal',iMessage:'imessage',Intercom:'intercom',LinkedIn:'linkedin','X message':'x',Teams:'teams'};
// Messenger chats (convo-im, events-message.css) read like their app: the other side's bubbles on the left under their
// name and avatar, the owner's on the right in the accent, each bubble with its own time. Slack and Intercom keep a
// run's time on its name line.
// machine/kinds.py messenger
const THREAD_IM=new Set(Object.values(SOURCE_KINDS.kinds).filter(r=>r.messenger).map(r=>r.name));
const isChat=o=>typeof o?.chat==='string';
const chatTitle=o=>o.dm&&o.chat?t('DM with {}',o.chat):o.chat||'';
const THREAD_PAUSE=10*6e4;
// What the owner did with the conversation (api/originals' around.marks, machine/app/inbox_timeline.py): a centered line
// between its messages when it happened, as a chat app's, worded as the to-do chat's taps (CHAT_TAPS) and never "You …";
// a task app's own words name it ("Done in Todoist"). A snooze says until when, in the owner's own time format.
const MARK_TEXT={snoozed:'Snoozed it',back:'Back from snooze',unsnoozed:'Unsnoozed it',done:'Marked done',reopened:'Reopened it',not_needed:'Not needed'},
 MARK_VIA={snoozed:'Snoozed in {}',unsnoozed:'Brought back in {}',done:'Done in {}',reopened:'Reopened in {}'};
// A to-do's own snooze (of 'todo') says so, apart from the conversation's: both can sit in one conversation
const MARK_TODO={snoozed:'To-do snoozed',unsnoozed:'To-do unsnoozed'},MARK_TODO_VIA={snoozed:'To-do snoozed in {}',unsnoozed:'To-do brought back in {}'};
const markWords=o=>{const todo=o.of==='todo',when=o.until&&fmtDHM(o.until,{weekday:'short',day:'numeric',month:'short'});
 if(when)return t(todo?'To-do snoozed until {}':'Conversation snoozed until {}',when);
 if(o.via&&(todo?MARK_TODO_VIA:MARK_VIA)[o.mark])return t((todo?MARK_TODO_VIA:MARK_VIA)[o.mark],o.via);
 return t(todo&&MARK_TODO[o.mark]||MARK_TEXT[o.mark])};
const markLine=(o,band)=>html`<p class="convo-mark${band?' convo-band':''}" data-mark="${o.mark}"><span>${markWords(o)} · <time datetime="${o.occurred_at}">${fmtHM(Date.parse(o.occurred_at))}</time></span></p>`;
// the lines among messages from first on (none before the oldest one shown: older messages may sit between)
const marksAmong=(c,first,from)=>(c.marks||[]).filter(x=>Date.parse(x.at)>=from).map(x=>({mark:x.kind,until:x.until,via:x.via,of:x.of,occurred_at:x.at,kind:first.kind,chat:first.chat}));
// an email's reply window draws lines of its own (markThread, events-reply-marks.js) once it has some
new MutationObserver(()=>{const d=$('#send-dialog'),c=typeof sendDraft<'u'&&around.get('event='+sendDraft?.event);if(d.ctx?.mails&&c?.marks?.length)lazyRun('replymarks',()=>markThread(d))}).observe($('#send-dialog'),{childList:true,subtree:true});
function convSaid(o,text){
 const body=ownEmo(o,chatMarkdown(text),1);if(!o.mentions)return body;
 const el=make('template');setHTML(el,body);
 const walk=document.createTreeWalker(el.content,NodeFilter.SHOW_TEXT),nodes=[];
 for(let n;(n=walk.nextNode());)if(n.data.includes('\ue000'))nodes.push(n);
 for(const n of nodes){const plain=n.parentElement?.closest('a,code'),parts=n.data.split(/\ue000(\d+)\ue001/);
  n.replaceWith(htmlNodes(html`${parts.map((x,i)=>{const p=i%2&&o.mentions[x];return p?plain?p.label:html`<b>${p.node?convPerson(p.label,p):p.label}</b>`:x})}`))}
 return nodeHTML(...el.content.childNodes)
}
// An Inbox chat with no one to answer: the viewer's head as the reply window's (replyHead), info: its Conversation info
function viewHead(d,info){const r=d.ibRow,h=$('#email-title');if(!r?.why||!d.querySelector('.convo-chat'))return;
 replyHead(h,r,r.who,ciKind({kind:r.channel,group:r.who[0]==='#'}));
 const b=h.firstChild;b.onclick=b.onkeydown=e=>{if(/^( |Enter|undefined)$/.test(e.key)){e.preventDefault();info.click()}}}
const convoDay=at=>{const d=new Date(at),n=Math.round((new Date().setHours(0,0,0,0)-d.setHours(0,0,0,0))/864e5);
 return!n?t('Today'):n===1?t('Yesterday'):localeDate(d,DL,{weekday:'long',day:'numeric',month:'long',...(d.getFullYear()!==new Date().getFullYear()?{year:'numeric'}:{})})};
const turnHTML=x=>x.line||(x.thread?html`<div class="convo-thread"${x.ts?html` data-slack-thread="${x.ts}"`:''}><p class="convo-at">${x.thread}</p>${x.turns.map(turnHTML)}</div>`:html`<div class="convo-turn${x.me?' me':''}">${x.meta}${x.says}</div>`);
function chatThreadHTML(items,{main=[],mark='',quiet,names=true,head=true,src,earlier,titled,slack}={}){
const about=o=>main.includes(o.event_id)||main.includes(o.phone)||o.phone_match?.some(id=>main.includes(id));
const msgs=reactsIn(items.flatMap(o=>o.turns?.length?o.turns.map(x=>({...x,kind:o.kind,person:x.role?{...x.person,event:o.event_id}:x.person})):[o]).filter(o=>o.mark||o.react||o.attachments?.length||String(o.body||'').trim()||o.photo||o.media).sort((a,b)=>Date.parse(a.occurred_at)-Date.parse(b.occurred_at)));
if(msgs.some(o=>o.photo?.compare))lazyRun('samephoto',()=>samePhotos(msgs));
// What a phone notification said of several messages at once: the newest of those is the to-do's
const told=!mark&&!quiet&&msgs.some(o=>!main.includes(o.event_id)&&about(o))&&msgs.findLast(about),isMain=o=>told?o===told:about(o);
const first=items.findLast(isMain)||items[0]||{},im=THREAD_IM.has(first.kind);
// a messenger's 1:1 (one other person, who the chat is named after) names nobody over the bubbles: the line on top does
const others=new Set(msgs.filter(o=>o.from!=='You'&&!o.role).map(o=>sender(o.from)).filter(Boolean)),firstWord=s=>String(s||'').trim().split(/\s+/)[0].toLowerCase();
const duo=im&&others.size<=1&&(first.dm||!first.chat||[...others].every(w=>sameText(w,first.chat)||firstWord(w)===firstWord(first.chat)));
const days=[],roots=new Map(msgs.filter(o=>o.slack_ts&&!o.slack_thread).map(o=>[o.slack_ts,o])),replies={},threads=slack?.threads||{};let prev=null,named=0,day;
// in the flow: a top-level message, and a reply also sent there unless its own thread is what's open
const flows=o=>!o.slack_thread||o.slack_both&&o.slack_thread!==first.slack_thread;
for(const o of msgs)if(o.slack_thread)(replies[o.slack_thread]||=[]).push(o);
for(const x of Object.values(threads))if(x.at&&'parent' in x){msgs.push({old:x,here:roots.has(x.ts),occurred_at:x.at});if(!roots.has(x.ts))roots.set(x.ts,x.parent)}
if(slack)msgs.sort((a,b)=>Date.parse(a.occurred_at)-Date.parse(b.occurred_at));
const words=o=>o?html`<b>${o.from==='You'?t('You'):sender(o.from)}</b> ${htmlNodes(chatMarkdown(String(o.body||'').replace(/^\[file\] /gm,''))).textContent.replace(/\s+/g,' ').slice(0,160)}`:'',when=at=>{const d=convoDay(at);return (d===t('Today')?'':d+', ')+fmtHM(at)};
// The owner's side on the right: their own messages, and in a support chat (Intercom) the team's and its bot's, each named
const add=(o,turns)=>{const at=Date.parse(o.occurred_at),you=o.from==='You',me=you||o.role==='team'||o.role==='bot',marked=isMain(o)&&!msgs.every(isMain);
 if(o.mark){turns.push({line:markLine(o)});prev=null;return}
 if(o.slack_gone){turns.push({line:html`<p class="convo-at">${t('This message was deleted')}</p>`});prev=null;return}
 // a Slack message's files (machine/sources/slack_text.py): chips that open it in Slack, as another chat's
 const files=o.kind==='Slack'&&[...String(o.body||'').matchAll(/^\[file\] (.+)$/gm)].map(m=>({name:m[1]}));if(files?.length)o={...o,attachments:files,body:o.body.replace(/^\[file\] .+$\n?/gm,''),mention_body:o.mention_body?.replace(/^\[file\] .+$\n?/gm,'')};
 const said=chatLinks(o.media_only||o.call&&self.callChip?'':String(o.mention_body||o.body||'').replace(/\r\n/g,'\n').trim()),only=!said.text&&!o.photo;
 const who=!you&&names?sender(o.from):'',time=html`<time datetime="${o.occurred_at}">${fmtHM(at)}</time>`;
 const say=o.phone?html`${o.body}<small class="convo-phone muted">${t('Phone notification. Full message to follow.')}</small>`:html`${self.quote?.(o)}${o.note?html`<span class="convo-tag">${t('Note')}</span>`:''}${o.call&&self.callChip?callChip(o.call):o.media?mediaChip(o.media,o.media_seconds):''}${o.photo?photoThumbs([o.photo]):''}${said.text?convSaid(o,said.text):''}${said.links.map(linkCard)}${threadAttachments(o)}`;
 if(!prev||prev.from!==o.from||prev.role!==o.role||prev.person?.key!==o.person?.key)turns.push({me,says:[],meta:im&&(me||!who||duo)?'':html`<p class="convo-meta">${who?html`${convSender(o,who,me)}${im||o.untimed?'':' · '}`:''}${im||o.untimed?'':time}</p>`});
 else if(!im&&!o.untimed&&at-Date.parse(prev.occurred_at)>=THREAD_PAUSE)turns.at(-1).says.push(html`<p class="convo-at">${time}</p>`);
 if(o.slack_both)turns.at(-1).says.push(html`<p class="convo-at convo-both">${turns!==days.at(-1).turns?t('Also in the conversation'):roots.get(o.slack_thread)?html`${t('Replied to a thread:')} ${words(roots.get(o.slack_thread))}`:t('In thread')}</p>`);
 if(marked&&!quiet&&!named++)turns.at(-1).says.push(html`<p class="convo-this" aria-hidden="true">${mark||t('This to-do')}</p>`);
 const kind=!only?'':said.links.length?' convo-say-link':o.media||o.call?' convo-say-media':'';
 turns.at(-1).says.push(html`<div class="convo-say${kind}${marked?quiet?' convo-from':' convo-main':''}${o.note?' convo-note':''}" data-t="${fmtHM(at)}" data-rx-wrap${marked&&!quiet?html` aria-label="${mark||t('The message this to-do is about')}"`:''}${o.pend?html` data-pending-at="${o.occurred_at}"`:''}${o.emoji_ask?html` data-emo-ask="${o.event_id}" data-emo-of="${o.emoji_ask}"`:''}>${im?html`<div class="convo-said">${say}</div><span class="convo-t">${time}${self.msgTick?.(o)}</span>`:say}${rxBadge(o)}</div>`);prev=o;if(o.emoji_ask)lazyRun('ownemoji',()=>emoAsk())};
// away: the thread hangs further up, under its message: only its line, to there
const hang=(ts,away)=>{const list=!away&&replies[ts]||[],root=roots.get(ts),turns=[],info=threads[ts],n=root&&Math.max(info?.n||0,root.slack_count||0,list.length);if(!away)delete replies[ts];if(!n&&!list.length&&!info)return;prev=null;
 const inside=list.filter(o=>!flows(o)),more=(!n||n>list.length)&&slack,link=label=>html`<button type="button" class="convo-open" data-slack-open="${ts}">${label}</button>`,count=n?t(['{} reply','{} replies'],n):t('In thread'),
  // what was never read here: in Slack
  read=!away&&(slack?.all?.has(ts)||list.length>=info?.kept),url=safeURL(root?.url||''),out=more&&read&&url?html` · <a href="${url}" target="_blank" rel="noreferrer">${t('Open in {} ↗','Slack')}</a>`:'';
 // none of it here: its line, with when it was last answered
 if(!inside.length){const last=info?.at?' · '+(n===1?when(info.at):t('Last reply {}',when(info.at))):'';if(n||!list.length)days.at(-1).turns.push({ts:!away&&ts,thread:html`${more&&!read?link(count+last):count+last}${out}`,turns});prev=null;return}
 const label=n?t(['{} reply in thread','{} replies in thread'],n):t('In thread'),start=convoDay(inside[0].occurred_at);let on=start;
 for(const o of list){const d=convoDay(o.occurred_at);if(d!==on){on=d;turns.push({line:html`<p class="convo-at">${d}</p>`});prev=null}
  if(flows(o)){turns.push({line:html`<p class="convo-at">${o.from==='You'?t('You'):sender(o.from)} · ${fmtHM(o.occurred_at)} · ${t('Also in the conversation')}</p>`});prev=null}else add(o,turns)}
 days.at(-1).turns.push({ts,thread:html`${start===day?label:label+' · '+start}${more&&!read?html` · ${link(t('Show more'))}`:out}`,turns});prev=null};
for(const o of msgs){const ts=o.slack_thread;if(ts&&!flows(o)&&(roots.has(ts)||!replies[ts]))continue;
 day=convoDay(o.occurred_at);if(days.at(-1)?.day!==day){days.push({day,turns:[]});prev=null}
 if(o.old){const p=o.old.parent;if(p)days.at(-1).turns.push({line:html`<p class="convo-at convo-old"><span>${p.slack_gone?t('This message was deleted'):words(p)}</span><time datetime="${p.occurred_at}"> · ${localeDate(new Date(p.occurred_at),DL,{day:'numeric',month:'short'})}</time></p>`});hang(o.old.ts,o.here);prev=null}
 else if(ts&&!flows(o))hang(ts);
 else{add(o,days.at(-1).turns);if(!ts)hang(o.slack_ts)}
 // what the channel said since the thread that is open, before what is shown of it
 const l=slack?.later;if(l&&(o.slack_ts||o.old?.ts)===first.slack_thread&&!ts)days.at(-1).turns.push({line:html`<p class="convo-at convo-later"><button type="button" class="convo-open" data-slack-later>${l.n?t(['{} newer message in the conversation','{} newer messages in the conversation'],l.n):t('Show more')}${l.at?' · '+when(l.at):''}</button></p>`})}
// titled: the dialog's title names the conversation already, so the line above it names only the app (and its channel)
const via=THREAD_VIA[first.kind],app=via==='x'?'X':via?first.kind:first.app||src,title=titled?app:head?chatTitle(first):'';
const url=[first,...[...items].reverse()].find(o=>o?.url&&safeURL(o.url))?.url;
return html`<div class="convo${im?' convo-im':''}" style="--sent:${JSON.stringify(' '+t('Sent'))}">${title?html`<p class="convo-chat">${viaIco(via,true)}<span translate="no">${title}</span>${im&&app&&!sameText(app,title)?html`<span class="convo-app">${app}</span>`:''}${first.via?html`<span class="msg-via">${t('via {}',first.via)}</span>`:''}</p>`:''}${earlier?earlierButton():''}${days.map(d=>html`<p class="convo-day"><span>${d.day}</span></p>${d.turns.map(turnHTML)}`)}${url?html`<a class="convo-source read-original ${openVia(first)}" href="${url}" target="_blank" rel="noreferrer">${app?t('Open in {} ↗',app):t('Open original')}</a>`:''}</div>`}
// A to-do's chat sources by conversation: the to-do's own conversation first, each one thread.
function chatThreads(list){const by=new Map();for(const o of list)if(isChat(o)){const k=o.kind+'\u0000'+o.chat;(by.get(k)||by.set(k,[]).get(k)).push(o)}return[...by.values()]}
// A to-do's source opens with what was said around it (api/originals' around, machine/store/conversation.py): the
// messages before it and the replies after it, the source tinted and in view, and a quiet Show earlier for older ones.
const earlierButton=()=>html`<button type="button" class="link convo-earlier" data-convo-earlier>${t('Show earlier')}</button>`;
const chatRelated=(list,all)=>{const covered=new Set(all.flatMap(o=>[o.phone,...o.phone_match||[]]));return list.filter(o=>!isChat(o)&&!covered.has(o.event_id))};
// what a Slack view says of its threads, by their first message's stamp: a later answer never lowers a number
const slackMerge=(c,list)=>{let changed=false;for(const x of list||[]){const was=c.threads?.[x.ts],n=Math.max(was?.n||0,x.n||0)||null,at=[was?.at,x.at].filter(Boolean).sort((a,b)=>Date.parse(a)-Date.parse(b)).at(-1);
 if(was&&was.n===n&&was.at===at)continue;(c.threads||={})[x.ts]={...x,...was,n,at};changed=true;
 if(was&&was.n!==n){delete c.threads[x.ts].kept;c.all?.delete(x.ts)}}return changed};  // answered since: that one can be read here too
// A thread's replies, or what the channel said after the open thread, in place: read once, drawn with the rest
async function slackOpen(key,button,draw,box){const c=around.get(key),ts=button.dataset.slackOpen,from=c.slackFrom||0,there=()=>{const e=ts&&box.querySelector(`[data-slack-thread="${ts}"]`);if(e&&e.getBoundingClientRect().top<box.closest('dialog').getBoundingClientRect().top+90)e.previousElementSibling?.scrollIntoView({block:'center'})};
 if(ts&&c.all?.has(ts))return there();button.disabled=true;
 let r;try{r=await request(`api/originals?event=${c.event_id}&${ts?'thread='+ts:'later='+from}`)}catch(e){button.disabled=false;errCaught(e);toast(e.message,true);return}
 (c.opened||=[]).push(...r.items);if(ts)(c.all||=new Set()).add(ts);else{c.later=r.later;c.slackFrom=r.items[0]?.event_id||from}
 // what was pressed stays where it is, also in a window that keeps to its end, and the keyboard's place with it
 self.threadReaders?.get(box.closest('dialog'))?.pause();await draw();there();
 const at=box.querySelector(ts?`[data-slack-thread="${ts}"]`:'.convo-later')||box.querySelector('.convo');if(at&&document.activeElement===document.body){at.tabIndex=-1;at.focus({preventScroll:true})}}
const nearOf=(id,list)=>{const c=around.get(id);if(!c)return {before:[],after:[],rest:[]};if(Array.isArray(c.threads)){const l=c.threads;c.threads={};slackMerge(c,l)}const have=new Set(list.map(o=>o.event_id)),mark=o=>o.own?o:{...o,near:true},keep=o=>{const id=o.event_id;if(id==null)return true;if(have.has(id))return false;have.add(id);return true};
 // an email's reactions on their mail
 const a=[...c.after,...(c.opened||[]).map(o=>({...o,opened:true}))].filter(keep).map(mark),b=c.before.filter(keep).map(mark),k=new Set(isChat(list[0])?[...b,...a]:reactsIn([...b,...list,...a]));
 // what the owner did, in place (an email's reply window places them itself: markThread)
 const f=list[0]||{},at=Date.parse(f.occurred_at),by=(x,y)=>Date.parse(x.occurred_at)-Date.parse(y.occurred_at),
  m=isChat(f)||!$('#send-dialog').open?marksAmong(c,f,Math.min(...[...b,f].map(o=>Date.parse(o.occurred_at)))):[];
 for(const o of [...list,...a,...b])if(c.phone_matches)o.phone_match=c.phone_matches[o.event_id];
 return {before:b.filter(o=>k.has(o)).concat(m.filter(o=>Date.parse(o.occurred_at)<at)).sort(by),after:a.filter(o=>k.has(o)).concat(m.filter(o=>Date.parse(o.occurred_at)>=at),c.phone?.map(o=>({...o,kind:f.kind}))||[]).sort(by),main:c.event_id,earlier:c.earlier,slack:c.threads&&{threads:c.threads,later:c.later,all:c.all},rest:(c.rest||[]).filter(x=>x.items)}};
async function showEarlier(id,button,ev){const c=around.get(id),from=c?.before.find(o=>o.event_id!=null)?.event_id??c?.event_id;if(!c||from==null)return;
 button.disabled=true;let r;try{r=(await request(`api/originals?${ev.todo?'id='+encodeURIComponent(id):'event='+c.event_id}&before=${encodeURIComponent(from)}`)).around}catch(e){button.disabled=false;errCaught(e);toast(e.message,true);return}
 // what was in view stays in view
 const dialog=$('#email-dialog'),fromEnd=dialog.scrollHeight-dialog.scrollTop;
 const seen=new Set(c.before.map(o=>o.event_id)),live=new Set(c.before.filter(o=>o.event_id==null).map(o=>o.occurred_at+o.from));
 slackMerge(c,r?.threads);c.before=[...(r?.before||[]).filter(o=>o.event_id==null?!live.has(o.occurred_at+o.from):!seen.has(o.event_id)),...c.before];c.earlier=!!r?.earlier;
 await emailOpen(id,{keep:true,ev});dialog.scrollTop=dialog.scrollHeight-fromEnd}
// a folded nearby email's first words, on one line
function emailRow(o,i){if(o.mark)return markLine(o);
 const peek=String(o.body||'').replace(/\s+/g,' ').trim().slice(0,160);
 return html`<details class="email email-near${o.own?' email-main':''}" data-msg="${i}"${o.own?' open':''}><summary>${sender(o.from)||kindLabel(o.kind)} · ${mailDay(o.occurred_at)}${peek?html`<span class="email-peek">${peek}</span>`:''}</summary>${messageHTML(o,'',i)}</details>`}
