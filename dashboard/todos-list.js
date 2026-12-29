let resultId=null,resultText='';
// The draft's files already show as links above the result, so drop a written list of only those files.
function withoutListedFiles(text,files){
const names=files.map(a=>a.name.toLowerCase()),lines=(text||'').split('\n'),out=[];
for(let i=0;i<lines.length;i++){
if(names.length&&/^\s*(?:#{1,6}\s*|\*\*)?(?:attachments?|bijlagen?)(?:\*\*)?\s*:?\s*$/i.test(lines[i])){
let j=i+1;while(j<lines.length&&!lines[j].trim())j++;const start=j;
while(j<lines.length&&/^\s*[-*•]\s+/.test(lines[j])&&names.some(n=>lines[j].toLowerCase().includes(n)))j++;
if(j>start&&(j>=lines.length||!/^\s*[-*•]\s+/.test(lines[j]))){i=j-1;while(out.length&&!out.at(-1).trim()&&j<lines.length&&!lines[j].trim())out.pop();continue}}
out.push(lines[i])}
return out.join('\n')}
async function resultTextFor(s,file){if(!file)return resultBody(s);const doc=await request('api/result?id='+s.id+'&file='+encodeURIComponent(file.path));return doc.pdf?null:doc.text}
async function copyResult(id){const s=cardOf(id);if(!s)throw Error('Result not found');const doc=(s.result_files||[]).find(f=>!/\.pdf$/i.test(f.name)),draft=messageDrafts(s)[0];const text=!doc&&draft?draft.body:resultId===id&&$('#result-dialog').open?resultText:await resultTextFor(s,doc);if(!text)throw Error('Open the PDF to read this result.');try{await navigator.clipboard.writeText(text);toast('Copied.')}catch{await openResult(id);toast('Couldn’t copy automatically. Select the text to copy it.',true)}}
// The message drafts on a ready card, so Read result (also from Telegram) shows what Send would send (2026-10-20).
const messageDrafts=s=>s?.status!=='prepared'?[]:taskActions(s).filter(a=>SENDS.includes(a.kind)&&a.body&&!(sendBusy(a.state||s.action_status)&&!['local_preparation','paused'].includes((a.state||s.action_status)?.status)));
const draftHead=a=>a.kind==='email'?[['To',a.to_options?.length?t('You choose: {}',a.to_options.join(', ')):[movedLine(a)||(a.to||[]).join(', '),leftNote(a)].filter(Boolean).join(' · ')],...['cc','bcc'].filter(k=>a[k]?.length).map(k=>[k==='cc'?'Cc':'Bcc',a[k].join(', ')]),['Subject',a.subject||'']]:[['To',a.kind==='x'&&a.reply_to?'@'+a.to_screen_name:a.to_name||''],...(replyWhere(a)?[['Where',replyWhere(a)]]:[])];
// One draft's Review and send sits in the bar at the bottom, before Copy draft; several each have their own under them.
const messageDraftBlock=s=>messageDrafts(s).map((a,i,all)=>html`<div class="result-draft"><h3>${t('{} draft',t(SOURCE_KINDS.sends[a.kind].name))}</h3>${draftHead(a).map(([k,v])=>html`<p class="muted"><b>${k}:</b> ${v}</p>`)}<div class="draft-text">${a.body}</div>${a.signature?html`<p class="muted">+ your signature</p>`:''}${all.length>1?html`<div class="actions result-actions"><button class="primary" data-send-draft="${a.revision}">Review and send</button></div>`:''}</div>`);
// Copy draft only beside something to copy: a message draft or a text file (as the card's own link); a result that
// only explains (nothing drafted) has none. A Markdown file reads as the chat shows it (chatMarkdown), never as its marks.
// By its path: a link in the to-do's text opens it under the link's own words ("the proposal").
async function openResult(id,file){const s=cardOf(id);if(!s)return;file=file||(s.result_files||[]).find(f=>!/\.pdf$/i.test(f.name));resultId=id;$('#result-title').textContent=codeText(s.title);const files=draftFiles(s);[resultText]=await Promise.all([resultTextFor(s,file),files.length&&lazyPart('mailhtml')]);setHTML($('#result-content'),html`${(/\.md$/i.test(file?.path)?chatMarkdown:format)(withoutListedFiles(resultText,files)||'Open the PDF below to read it.')}${messageDraftBlock(s)}`);setHTML($('#result-files'),html`${(s.result_files||[]).map(f=>{const href='result-file?id='+encodeURIComponent(id)+'&file='+encodeURIComponent(f.path);return /\.pdf$/i.test(f.name)?html`<a href="${href}" target="_blank" rel="noreferrer">Open ${f.name} ↗</a>`:html`<button class="ghost" data-file="${f.path}">${f.name}</button><a href="${href}" download="${f.name}">Download</a>`})}${files.length?draftFilesBlock(id,files):''}`);const drafts=messageDrafts(s),send=$('#result-send');send.hidden=drafts.length!==1;send.dataset.sendDraft=drafts[0]?.revision;$('#result-copy').className=drafts.length?'ghost':'primary';$('#result-copy').parentNode.style.display=drafts.length||(s.result_files||[]).some(f=>!/\.pdf$/i.test(f.name))?'':'none';if(!$('#result-dialog').open)$('#result-dialog').showModal()}
$('#result-files').onclick=async e=>{const file=e.target.closest('[data-file]')?.dataset.file;if(file){try{await openResult(resultId,cardOf(resultId).result_files.find(f=>f.path===file))}catch(e){errCaught(e);toast(e.message,true)}}};
$('#result-dialog').onclick=e=>{const revision=e.target.closest('[data-send-draft]')?.dataset.sendDraft;if(revision){$('#result-dialog').close();openSend(resultId,revision)}};
$('#result-copy').onclick=()=>copyResult(resultId).catch(e=>toast(e.message,true));
// #result=<id> from Telegram and notifications sent before: the card's own page (its chat), as a tap in the list opens.
function openResultLink(){const match=/^#result=([a-f0-9]{16})$/.exec(location.hash);if(match&&state.suggestions){history.replaceState(null,'',location.pathname+location.search+'#chat='+match[1]);openChatLink()}}
// A link the installed app caught while it was open (launch_handler focus-existing): go where it points, any # link (a
// to-do, a chat, a promise), also the same link again. The launch that opened this page with its link comes first and
// is the page's own address: that one the page opens by itself. A link handed in is use: an update waiting for a quiet
// moment doesn't reload the page under it.
{const first=location.href;let seen=false;if('launchQueue' in window)launchQueue.setConsumer(p=>{const u=p.targetURL&&new URL(p.targetURL),opening=!seen;seen=true;
 if(!u||opening&&u.href===first)return;
 if(deskTaken(u))deskSay();if(!u.hash)return;
 try{lastInput=lastTouch=Date.now()}catch{}  // (shell-tabs.js, further down the page: not there yet while the page itself still loads)
 if(u.hash!==location.hash)location.hash=u.hash;else dispatchEvent(new HashChangeEvent('hashchange'))})}
// A draft moved off an address that bounced to the person's working one (bounces.moved): "Bounced, now to <address>".
const movedLine=(a,to)=>{const x=(to||a?.to||[]).map(v=>String(v).toLowerCase()).find(v=>a?.moved?.[v]);return x?t('Bounced, now to {}',x):''};
// Someone who left that organization (machine/people/departures.py): the same quiet line on their page, a draft and the send sheet
const leftLine=x=>{const y=x.last_day,now=localDay(new Date());return y?t(y>now?'Leaves {}, last day {}':'Left {}, last day {}',x.organization,localeDate(new Date(y+'T12:00'),DL,{day:'numeric',month:'short',...(y.slice(0,4)===now.slice(0,4)?{}:{year:'numeric'})})):t('Left {}',x.organization)};
const leftNote=(a,to)=>{const all=to||a?.to||[],x=all.map(v=>a?.left?.[String(v).toLowerCase()]).find(Boolean),w=x?.write_to_instead?.[0];return x?[all.length>1?x.address:'',leftLine(x),w?t('Write to {} instead',w.name&&w.email?`${w.name} (${w.email})`:w.name||w.email):''].filter(Boolean).join(' · '):''};
// A recipient whose address bounced: the sheet says so above the email; Send stays, the owner decides.
const sendBounced=(to,draft)=>{const el=$('#send-bounce'),hit=(to||[]).map(a=>draft?.bounced?.[String(a).toLowerCase()]).find(Boolean),moved=!hit&&movedLine(draft,to),left=leftNote(draft,to);el.hidden=!hit&&!moved&&!left&&!draft?.earlier_reply;el.classList.toggle('quiet',!hit&&!moved&&!draft?.earlier_reply);const note=hit?t(to.length>1?'An address here bounced on {}':'This address bounced on {}',bounceDay(hit)):moved||'',parts=[note,left,earlierReply(draft)].filter(Boolean);setHTML(el,html`${parts.map((x,i)=>html`${i?html`<br>`:''}${x}`)}`)};
// A follow-up held because its address bounced (follow_ups.BOUNCED_HELD) reads in the owner's language like the other holds
const heldLine=e=>{const m=/^Not sent: (\S+@\S+) bounced\.$/.exec(e||'');return m?t('Not sent: {} bounced.',m[1]):t(e)};
// The send dialog is the lazy 'compose' part (todos-send.js): these open it once it's in, at once when it already is.
function openSend(id,revision,step){toastNotAbout(id);lazyOpen('compose',()=>sendOpen(id,revision,step))}
function openSendAll(id){toastNotAbout(id);lazyOpen('compose',()=>sendOpenAll(id))}
function openSendLink(){const match=/^#send=([a-f0-9]{16})&revision=([a-f0-9]{12})(&edit=1)?(&all=1)?$/.exec(location.hash);if(match&&state.suggestions){lazyRun('compose',()=>{openSend(match[1],match[2],match[4]?0:2);if(match[3]&&$('#send-dialog').open)editSend()});history.replaceState(null,'',location.pathname)}}
// Edit the draft yourself: Send then sends exactly the edited text.
// The editor shows plain text: a link reads "words (address)" and Markdown marks are gone. Saving turns those links back
// into links; an untouched text sends exactly as drafted.
const plainDraft=t=>String(t||'').replace(MD_LINK,'$1 ($2)').replace(/\*\*([^*\n]+)\*\*/g,'$1').replace(/__([^_\n]+)__/g,'$1');
const unplainDraft=(edited,original)=>{let out=edited;for(const m of String(original||'').matchAll(MD_LINK))out=out.split(m[1]+' ('+m[2]+')').join(m[0]);return out};
const showTheme=window.showTheme=()=>$('#theme-toggle').setAttribute('aria-checked',String(document.documentElement.dataset.theme==='light'));
$('#theme-toggle').onclick=()=>{chooseTheme(document.documentElement.dataset.theme==='light'?'dark':'light');showTheme()};showTheme();
matchMedia('(prefers-color-scheme: light)').addEventListener('change',showTheme);
// An email address the dashboard shows as a link (a person's page, a link in a to-do or a chat) opens the composer
// (todos-compose.js), not the mail app. A right-click, a middle-click or a modifier key keeps the link's own mailto, as
// does Open in email in the composer. Only a plain address (a subject may come along); anything more stays a mailto.
const composeLink=href=>{const m=/^mailto:([^?#]+)(?:\?([^#]*))?$/i.exec(href);if(!m)return null;let to,q;
 try{to=decodeURIComponent(m[1]).trim();q=new URLSearchParams(m[2]||'')}catch{return null}
 if(!/^[^\s<>@,;"]+@[^\s<>@,;"]+\.[^\s<>@,;"]+$/.test(to)||[...q.keys()].some(k=>k.toLowerCase()!=='subject'))return null;return{to,subject:q.get('subject')||''}};
document.addEventListener('click',e=>{const a=e.target.closest?.('a[href^="mailto:" i]');
 if(!a||e.defaultPrevented||e.button||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey||a.closest('#send-dialog'))return;
 const m=composeLink(a.getAttribute('href'));if(!m)return;e.preventDefault();lazyOpen('compose',()=>openCompose(m.to,m.subject,a.href))});
// The one way a draft goes out from the dashboard: the send dialog's Send and Go through's (todos-clear.js), for exactly
// the revision the owner saw. The server sends that revision or refuses (Store.confirm_action).
async function sendConfirmed(id,revision,kind,extra={},reply=false){await sharePost('confirm_action',{suggestion_id:id,rev:cardOf(id)?.rev,revision,approval_id:crypto.randomUUID(),...extra});self.keptGone?.(id,revision);
 if(['calendar','doc_write','linear','drive'].includes(kind)){const card=cardOf(id);if(card)lazyRun('sentwhere',()=>wentWatch(id,revision,card))}
 if(!extra.later&&SENT_WATCH.includes(kind))sentWatch.set(id,{revision,kind,reply:reply||cardOf(id)?.next_action?.reply_event,at:Date.now()})}
// Once its step is sent or done, a toast says where the to-do went, with Open; never over another to-do or a dialog.
const SENT_WATCH=[...SENDS,'finish'],sentWatch=new Map();
function sentWhere(){for(const [id,w] of sentWatch){const s=state&&cardOf(id),a=s&&(taskActions(s).find(a=>a.revision===w.revision)?.state||s.action_status),st=a?.status;
 if(w.reply&&Date.now()-w.at<=6e5){lazyRun('sentwhere',()=>replyPoll(id,w));continue}
 if(!s||Date.now()-w.at>6e5){sentWatch.delete(id);continue}
 if(snoozeConfirming(a))continue;
 if(snoozeUnconfirmed(a)){sentWatch.delete(id);continue}
 if(todoSendPhase(a)!=='sent'&&(st||s.status==='prepared')){if(['failed','blocked','uncertain','undone'].includes(st))sentWatch.delete(id);continue}
 if(chatId&&chatId!==id||$('dialog[open]'))continue;
 sentWatch.delete(id);lazyRun('sentwhere',()=>sentToast(s,w.kind!=='finish'))}}
function toastOpen(text,id){toast(text);if(!id)return;const b=make('button',{type:'button','data-toast-open':id},t('Open'));$('#toast').append(' ',b);toastFor(8000)}
$('#toast').addEventListener('click',e=>{const b=e.target.closest('[data-toast-open]');if(!b)return;b.closest('dialog')?.close();$('#toast').classList.remove('show');location.hash='#card='+b.dataset.toastOpen});
// A notification's quick button (sw.js quickKeep, #quick=): Snooze (2 hours, or tomorrow on a reminder), Mark done or Write a nudge on its to-do. A browser's
// notification can't ask for an unlock first, so it opens here and this does it, with Undo. The button comes from the
// worker only, once: a #quick= link from anywhere else does nothing. A to-do handled meanwhile opens as it is now.
const QUICK_RUN={snooze2h:['snooze','2h'],snooze:['snooze','tomorrow'],done:['complete'],prepare:['accept']};let quickBusy=false;
// When a snooze comes back (in this device's time zone; the owner's day starts at 03:00, as Tomorrow means it) and how, said honestly: the server's channels (state.reminders: Telegram, devices with notifications)
// plus this browser's own subscription. With neither it waits here, and this device is offered notifications when it
// can have them (iPhone outside the app: Add to Home Screen first, as the device nudge says).
function remindBack(until){const r=state.reminders||{},tg=!!r.telegram,push=(r.push||0)>0||pushOn(),at=new Date(until||NaN),day=v=>new Date(v-108e5).setHours(0,0,0,0),days=Math.round((day(at)-day(Date.now()))/864e5);
 const hm=isNaN(at)?'':fmtHM(at),when=todoSnoozed(!hm||days===1?hm:(days?localeDate(at,DL,days<7?{weekday:'long'}:{day:'numeric',month:'short'})+' ':'')+hm,days===1);
 return {line:when+' '+t(tg?push?'I’ll remind you on Telegram and as a notification.':'I’ll remind you on Telegram.':push?'I’ll send you a notification.':'It’ll be back here then.'),
  act:tg||push?null:pushOK&&devicePush.perm!=='denied'?{label:'Turn on notifications',id:'push-on'}:DEV.ios&&!inApp()?{label:'Add to Home Screen',id:'install-app'}:null}}
function openQuickLink(){const m=/^#quick=(k_[a-f0-9]{16})$/.exec(location.hash);if(!m||!state?.suggestions||quickBusy)return;history.replaceState(null,'',location.pathname+location.search);if(!navigator.serviceWorker)return;quickBusy=true;
 navigator.serviceWorker.ready.then(r=>new Promise((ok,no)=>{const ch=new MessageChannel();ch.port1.onmessage=e=>ok(e.data);setTimeout(()=>no(Error('timeout')),15000);
  (navigator.serviceWorker.controller||r.active).postMessage({quick:m[1]},[ch.port2])})).then(d=>d&&quickRun(d.tag,d.action,d.approval)).catch(e=>{errCaught(e);toast(e.message,true)}).finally(()=>{quickBusy=false})}
async function quickRun(id,action,approval){if(!/^[a-f0-9]{16}$/.test(id))return;
 if(action==='undo_send'&&approval){await undoSend(id,approval);return refresh()}
 const run=QUICK_RUN[action],s=cardOf(id);if(!run)return;
 if(!s||closed(s)||s.status==='snoozed'||action==='prepare'&&!chasing(s)){chatGo(id);return}
 if(action==='prepare'){await saveDecision(id,'accept');return}
 const done=await decideOrWait(id,[{choice:run[0],feedback:'',...(run[1]?{snooze_option:run[1]}:{})}],run[0]);await refresh();if(done?.waiting)return;
 if(run[0]==='complete'){toast(t('Marked done'),false,id);archiveSay(id,done);return}
 lazyRun('snooze',()=>quickSnoozed(id,done))}
function openSnooze(id,custom=false,after){lazyOpen('snooze',()=>{if(snoozeOpen(id,custom))after?.()})}
function openSnoozeLink(){const link=/^#snooze(-custom)?=([a-f0-9]{16})$/.exec(location.hash);if(link&&state.suggestions){if(state.suggestions.some(s=>s.id===link[2]&&!closed(s))){if($('#snooze-dialog').open)$('#snooze-dialog').close();openSnooze(link[2],!!link[1])}history.replaceState(null,'',location.pathname)}}
