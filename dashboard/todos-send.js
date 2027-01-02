// A lazy part (dashboard_parts.LAZY 'compose'): the send dialog. todos-list.js opens it through openSend(), nothing here until it's in.
let sendTask=null,sendRevision=null,sendDraft=null,sendHeader=null,sendBatch=null;
let sendPending=null;
// Review and send opens on the draft itself, ready to edit, with Ask for changes (an instruction I redo the draft from) beside Send.
function sendShow(){const edit=SENDS.includes(sendDraft.kind);$('#send-ask').hidden=true;$('#send-act').hidden=false;$('#send-ask-text').value='';$('#send-ask-open').hidden=!edit;
 setHTML($('#send-ask-pills'),changePills(sendDraft));
 sendStep();lazyPart('keys');if(!$('#send-dialog').open)$('#send-dialog').showModal();$('#send-dialog').scrollTop=0;if(edit)editSend(matchMedia('(pointer:fine)').matches)}
// Several ready: each shows in turn, the last Send sends all
function sendOpenAll(id){const ready=sendReady(cardOf(id));if(ready.length<2){openSend(id,ready[0]?.revision);return}
 sendBatch={id,list:ready.map(a=>a.revision),mail:ready.every(a=>a.kind==='email'),at:0,done:[]};openSend(id,ready[0].revision,1)}
function sendStep(){const b=sendBatch;$('#send-step').hidden=!b;$('#send-later').hidden=b&&b.at<b.list.length-1||[sendDraft,...b?.done||[]].some(x=>x.part||!SOURCE_KINDS.sends[x.kind]?.send_later);if(!b)return;const n=b.list.length;
 $('#send-step').textContent=t('{} of {}',b.at+1,n);$('#send-confirm').textContent=b.at<n-1?t('Next'):t(b.mail?'Send {} emails':'Send all {}',n)}
// A WhatsApp message that carries a file: the file leads (above the text), and the text is a caption, short and optional, a
// few lines that grow as it's typed (sendCaptionFit). Any other send keeps its files below the message.
function sendFileFirst(on){const d=$('#send-dialog'),files=$('#send-files'),label=$('#send-body-label').firstChild;d.classList.toggle('with-file',on);
 if(on)$('#send-preview').before(files);else $('#send-editor').after(files);label.nodeValue=on?t('Caption (optional)'):t('Message');$('#send-body').style.height=''}
function sendCaptionFit(){const el=$('#send-body');if(!$('#send-dialog').classList.contains('with-file'))return;el.style.height='auto';el.style.height=Math.min(el.scrollHeight+2,Math.round(innerHeight*.4))+'px'}
$('#send-body').addEventListener('input',sendCaptionFit);
// step: 1 in Send all, 2 for only this calendar change of several (a link to it)
function sendOpen(id,revision,step){if(step!==1)sendBatch=null;sendFileFirst(false);$('#send-mailapp').hidden=true;$('#send-ask').hidden=true;$('#send-bounce').hidden=true;$('#send-act').hidden=false;$('#send-ask-open').hidden=$('#send-later').hidden=true;
const task=cardOf(id),draft=taskActions(task).find(a=>revision?a.revision===revision:a.kind==='email');
if(!task||task.status!=='prepared'||!SEND_KINDS.includes(draft?.kind)){toast('That draft changed. Review the current result.',true);return}
const st=draft.state||task.action_status;
if(snoozeConfirming(st))return toast(actionNote(st,draft.kind,draft));
sendPending?.();
sendTask=id;sendRevision=draft.revision;sendDraft=draft;$('#send-event')?.remove();for(const x of ['send-editor','send-recipients','send-files'])$('#'+x).hidden=true;$('#send-confirm').hidden=$('#send-confirm').disabled=false;$('#send-cancel').textContent='Cancel';$('#send-error').textContent='';
// Done already from another to-do, or tried there unconfirmed (action_effects.reply_note): the card's line, here too. An email's comes with its recipients (sendBounced).
if(draft.kind!=='email'&&draft.earlier_reply){$('#send-bounce').hidden=false;setHTML($('#send-bounce'),earlierReply(draft))}
// A new doc or a doc edit: all of it, before and after (todos-docwrite.js)
if(draft.kind==='doc_write'){lazyRun('docwrite',()=>openDocWrite(draft));return}
if(draft.kind==='drive'){lazyRun('docwrite',()=>openDrive(id,draft));return}
// A Linear change: exactly what it posts or changes; the tap here makes it (machine/sending/linear_writes.py)
if(draft.kind==='linear'){$('#send-edit').hidden=true;$('#send-title').textContent={comment:'Post this comment?',state:'Change the status?',assign:'Reassign this issue?',create:'Create this issue?'}[draft.op];$('#send-confirm').textContent={comment:'Post',state:'Change',assign:'Reassign',create:'Create'}[draft.op];$('#send-preview').classList.remove('code');
sendHeader=()=>sendRows([['Linear',draft.workspace],...(draft.op==='create'?[['Team',draft.team],['Title',draft.title]]:[['Issue',[draft.identifier,draft.issue_title].filter(Boolean).join(' ')]]),...(draft.op==='state'?[['Status',draft.state],...(draft.was?[['Was',draft.was]]:[])]:[]),...(draft.assignee?[['Assignee',draft.assignee]]:[])]);sendHeader();
const words=draft.op==='comment'?draft.body:draft.op==='create'?draft.description||'':'';$('#send-preview').hidden=!words;sendBody(words);sendFine(draft.op==='comment'?'Posted as you. People on the issue see it.':'Changed as you in Linear.');$('#send-dialog').showModal();return}
if(draft.kind==='calendar')return lazyRun('calsteps',()=>lazyRun('caledit',()=>calAsk(task,draft,step)));
$('#send-confirm').textContent=draft.kind==='merge'?'Merge now':draft.kind==='finish'?'Confirm':draft.kind==='doc_reply'?'Post now':'Send now';$('#send-preview').classList.toggle('code',draft.kind==='merge');
// A fix to The Machine itself: what it changes, the files, and the full diff to read before merging.
if(draft.kind==='merge'){$('#send-preview').hidden=false;$('#send-edit').hidden=true;$('#send-title').textContent='Merge this fix into The Machine?';
sendHeader=()=>sendRows([['Fix',draft.summary],['Files',t(['{} file','{} files'],draft.files.length)+', '+t(['{} commit','{} commits'],draft.commits)]]);sendHeader();sendBody(draft.diff);$('#send-preview').append(make('p',{},make('a',{class:'full-diff',href:'api/merge-diff?id='+encodeURIComponent(id)+'&revision='+encodeURIComponent(draft.revision),target:'_blank',rel:'noreferrer',download:'the-machine-fix.diff'},'Download complete diff')));
sendFine((draft.plugin?'The OpenClaw plugin changes too: it takes effect after openclaw plugins reload personal-assistant-bridge. ':'')+'Merge now runs the tests again, then updates the running code and restarts The Machine.');$('#send-dialog').showModal();return}
// The last step of a prepared task: what goes out; Confirm runs only that step.
if(draft.kind==='finish'){$('#send-preview').hidden=false;$('#send-edit').hidden=false;$('#send-subject-label').hidden=true;$('#send-title').textContent=draft.label+'?';
// It posts a message: the exact text, which Edit changes; Confirm types exactly that (replacing any earlier draft on the page).
// Files it uploads are listed and open from the card; without any, the dialog says nothing gets attached.
const files=draft.attachments||[];$('#send-files').hidden=!files.length;setHTML($('#send-files'),draftFileLinks(id,files));
sendHeader=()=>sendRows([...(draft.url?[['Page',draft.url]]:[]),...(githubWay(draft)?[[t('How'),githubWay(draft)]]:[]),...(draft.message&&draft.to_name?[['To',draft.to_name]]:[]),...(draft.message?[['What',draft.preview]]:[]),...(draft.message&&!files.length?[['Files','None']]:[])]);sendHeader();sendBody(draftText(draft));
sendFine(draft.message?files.length?t(['Confirm types exactly this text on the page (replacing an earlier draft there), attaches {} file, submits it, checks that it went through and reports back.','Confirm types exactly this text on the page (replacing an earlier draft there), attaches {} files, submits it, checks that it went through and reports back.'],files.length):'Confirm types exactly this text on the page (replacing an earlier draft there), attaches no file, submits it, checks that it went through and reports back.':files.length?files.length>1?'Confirm does only this last step with these files, checks that it went through and reports back.':'Confirm does only this last step with this file, checks that it went through and reports back.':'Confirm does only this last step, checks that it went through and reports back.');$('#send-dialog').showModal();if(self.keptMark?.(task,draft))editSend();return}
$('#send-preview').hidden=false;$('#send-edit').hidden=draft.kind==='email_demo';$('#send-subject-label').hidden=TEXT_SENDS.includes(draft.kind);
// Handing it to someone: the card then waits for their reply.
const waits=draft.delegate?`After sending, this to-do waits ${draft.wait_days} day${draft.wait_days>1?'s':''} for ${draft.to_name?draft.to_name+'’s':'a'} reply; it closes when they answer.`:'';
if(TEXT_SENDS.includes(draft.kind)){$('#send-title').textContent=draft.kind==='doc_reply'?'Post this reply in the doc?':draft.kind==='x'?(draft.reply_to?'Reply on X?':'Send this X message?'):draft.kind==='slack'?'Send this Slack message?':draft.kind==='whatsapp'?'Send this WhatsApp message?':draft.kind==='telegram'?'Send this Telegram message?':draft.kind==='signal'?'Send this Signal message?':draft.kind==='imessage'?'Send this iMessage?':draft.kind==='teams'?'Send this Teams message?':draft.kind==='intercom'?'Send this reply in Intercom?':'Send this LinkedIn message?';
// A WhatsApp message may carry one file: it leads, above a short caption field, and opens before Send now.
// To: a group chat's to_line says it is a group ("WhatsApp group · Team · 5 people", next_actions.validate), so it never
// reads as a person of the same name; a Slack thread in a channel names the channel under Where.
const files=draft.attachments||[];$('#send-files').hidden=!files.length;setHTML($('#send-files'),draftFileLinks(id,files));sendFileFirst(files.length&&draft.kind==='whatsapp');
sendHeader=()=>sendRows(draft.kind==='doc_reply'?[['To',draft.to_name],['On',draft.doc_title]]:draft.kind==='intercom'?[['To',draft.to_name],['As',draft.as_name+' in Intercom']]:draft.kind==='x'?[['As','@'+draft.handle],draft.reply_to?['Replying to','@'+draft.to_screen_name+(draft.to_text?': “'+draft.to_text+'”':'')]:['To',draft.to_line||draft.to_name]]:[['To',draft.profile?linkedinRecipient(draft):(draft.to_line||draft.to_name)+(draft.to_email?' ('+draft.to_email+')':'')],...(replyWhere(draft)?[['Where',replyWhere(draft)]]:[])]);
sendHeader();sendBody(draft.body);sendFine(waits);sendShow();return}
const demo=draft.kind==='email_demo';$('#send-title').textContent=demo?'Demo email preview':INTERCOM_WHY[draft.intercom_fallback]?'Send by email instead?':'Send this email?';$('#send-confirm').hidden=demo;$('#send-cancel').textContent=demo?'Back':'Cancel';
// No verified recipient: pick from the thread's addresses (the first is preselected); To updates as you tick.
const options=draft.to_options||[];$('#send-recipients').hidden=!options.length;
// a working address is preselected
const pre=Math.max(0,options.findIndex(x=>!draft.bounced?.[x.toLowerCase()]));
setHTML($('#send-recipients div'),html`${options.map((x,i)=>html`<label><input type="checkbox" value="${x}" ${i===pre?html`checked`:''}>${x}${bounceNote(draft.bounced?.[x.toLowerCase()])}${draft.left?.[x.toLowerCase()]?html` <small class="muted">${leftLine(draft.left[x.toLowerCase()])}</small>`:''}</label>`)}`);
// Like the site's send preview: From/To/Subject rows, then the message in its own box.
// From: a small picker when this mailbox may also send as an alias of theirs (only ones Gmail confirms; own_addresses.senders);
// it opens the app's own menu (cmMenu), never the browser's list.
const froms=draft.from_options||[];sendFrom=draft.from;
const header=(subject=true)=>{const to=options.length?sendRecipients():draft.to;sendBounced(to,draft);const rows=[['From',sendFrom],['To',to.length===1&&draft.to_name&&!options.length?draft.to_name+' <'+to[0]+'>':to.join(', ')||'(choose above)']];for(const key of ['cc','bcc'])if(draft[key]?.length)rows.push([key[0].toUpperCase()+key.slice(1),draft[key].join(', ')]);if(subject)rows.push(['Subject',draft.subject]);$('#send-confirm').disabled=!to.length;sendRows(rows);
 if(froms.length>1){cmLists.from={label:'Send from',choices:()=>froms.map(a=>({value:a,label:a,name:true})),value:()=>sendFrom,pick:v=>{sendFrom=v;const s=$('#send-from>span');if(s)s.textContent=v}};
  setHTML($('#send-head dd'),cmTrigger('from','from',sendFrom,'from-pick',html` id="send-from" translate="no"`))}};
sendHeader=header;$('#send-recipients').onchange=()=>header($('#send-editor').hidden);
header();sendBody(draft.body,draft.signature);sendFine([INTERCOM_WHY[draft.intercom_fallback]||'',replyElsewhere(draft),draft.snooze_days?t(['Leaves your inbox for {} day after sending, or until a reply.','Leaves your inbox for {} days after sending, or until a reply.'],draft.snooze_days):'',draft.still_owed?t('The to-do stays open for the work this promises.'):'',waits].filter(Boolean).join(' '));
const files=draft.attachments||[];$('#send-files').hidden=!files.length;
setHTML($('#send-files'),draftFileLinks(id,files));
$('#send-error').textContent=demo?'Demo only. Nothing will be sent.':'';$('#send-confirm').disabled=options.length&&!sendRecipients().length;sendShow();
}
const linkedinRecipient=d=>html`${d.to_name} (${linkedinLink('https://www.linkedin.com/in/'+d.profile)})`;
const sendRows=rows=>{setHTML($('#send-head'),html`${rows.map(([k,v])=>html`<div><dt>${k}</dt><dd>${v}</dd></div>`)}`)};
const sendBody=(body,signature)=>{const mail=['email','email_demo'].includes(sendDraft?.kind);$('#send-preview').classList.toggle('mail',mail);setHTML($('#send-preview'),html`${draftBody(sendDraft||{},body)}${signature?mail?html`<span class="sig">+ your signature</span>`:html`<span class="sig">\n\n+ your signature</span>`:''}`)};
const sendFine=text=>{$('#send-fine').textContent=text;$('#send-fine').hidden=!text};
let sendFrom=null;
const sendRecipients=()=>[...document.querySelectorAll('#send-recipients input:checked')].map(x=>x.value);
function editSend(focus=true){const mail=sendDraft.kind==='email';$('#send-subject').value=sendDraft.subject||'';$('#send-body-label').hidden=mail;$('#send-rich').hidden=!mail;$('#send-rich-link').hidden=true;
 // on a Mac the keys are ⌘
 if(mail){mailLoad(draftText(sendDraft));if(KB_MAC)for(const[k,v]of[['b','Bold (Ctrl B)'],['i','Italic (Ctrl I)'],['link','Link (Ctrl K)']]){const x=document.querySelector(`[data-mail-tool="${k}"]`);if(x)x.title=t(v).replace('Ctrl ','⌘')}}
 else $('#send-body').value=plainDraft(draftText(sendDraft));
 $('#send-editor').hidden=false;sendHeader(false);subjectFit();sendCaptionFit();$('#send-preview').hidden=true;$('#send-edit').hidden=true;if(focus!==false)(mail?mailRich():$('#send-body')).focus();lazyRun('kept',()=>keptOpen());
 const s=sendDraft;if(state.fleet?.on)lazyRun('teamline',()=>teamLine(s));
 // "@" lists a WhatsApp group's members (events-mention-picker.js)
 if(s.mention?.length||!s.compose&&s.kind==='whatsapp'&&s.group&&!s.attachments?.length)lazyRun('mention',()=>mentionEdit(s))}
// An email is edited as it will look (bold, italic, lists, links), never as marks or HTML. The editor holds only what
// an email can carry: a paste or a drop comes in as plain text, and Send reads the page back into the email's marks
// (mailBody), draws those once more the way the mail will be written (mailHtml) and sends only when both read the same.
// When they don't, the editor shows what would go out and Send waits for another tap. An untouched draft sends as drafted.
const mailRich=()=>$('#send-rich-body');
const mailStyled=(el,k)=>k==='b'?/^(B|STRONG)$/.test(el.tagName)||/^(bold|bolder|[6-9]00)$/.test(el.style.fontWeight):/^(I|EM)$/.test(el.tagName)||el.style.fontStyle==='italic';
// The page as lines: {type:'line'|'ul'|'ol', start, runs:[{t,b,i,h}]}; a bare address that is its own link counts as text
// Anything the email can't carry: other blocks (a heading, a quote), media, or text that looks different from its line
// (a color, a size, underline). Bold, italic and links are carried; their own look is theirs.
const MAIL_KEEP=/^(DIV|BR|B|STRONG|I|EM|UL|OL|LI|SPAN|FONT|A)$/;
function mailForeign(el){if(!MAIL_KEEP.test(el.tagName))return true;if(el.tagName==='A')return !/^https:\/\//.test(el.getAttribute('href')||'');if(/^(DIV|BR|UL|OL|LI)$/.test(el.tagName)||!el.isConnected)return false;
 const c=getComputedStyle(el),p=getComputedStyle(el.parentElement);return ['color','fontSize','fontFamily','textDecorationLine','verticalAlign','letterSpacing'].some(k=>c[k]!==p[k])||!/^(rgba\(0, 0, 0, 0\)|transparent)$/.test(c.backgroundColor)}
function mailModel(root){const blocks=[];let cur=null,foreign=false;
 const line=type=>cur||(cur={type,runs:[]});const end=()=>{if(cur)blocks.push(cur);cur=null};
 const after=n=>{for(let x=n;x&&x!==root&&!/^(DIV|P|LI|UL|OL)$/.test(x.tagName||'');x=x.parentNode)for(let s=x.nextSibling;s;s=s.nextSibling)if(s.nodeType===1||s.data?.trim())return true;return false};
 const walk=(n,m,type)=>{for(const c of n.childNodes){
  if(c.nodeType===3){c.data.split('\n').forEach((p,k)=>{if(k){line(type);end()}if(p)line(type).runs.push({t:p.replace(/ /g,' '),...m})});continue}
  if(c.nodeType!==1)continue;const tag=c.tagName;if(!foreign&&mailForeign(c))foreign=true;
  if(tag==='BR'){line(type);if(after(c))end();continue}
  if(tag==='UL'||tag==='OL'){end();let first=true;for(const li of c.children){cur={type:tag.toLowerCase(),runs:[]};if(first&&tag==='OL')cur.start=c.start||1;first=false;walk(li,m,cur.type);line(tag.toLowerCase());end()}continue}
  if(/^(DIV|P|H[1-6]|BLOCKQUOTE|PRE|LI|TABLE|TR|TD|TH|SECTION|ARTICLE)$/.test(tag)){end();walk(c,m,type);end();continue}
  const h=tag==='A'&&/^https:\/\//.test(c.getAttribute('href')||'')?c.getAttribute('href'):m.h;
  walk(c,{b:m.b||mailStyled(c,'b'),i:m.i||mailStyled(c,'i'),h},type)}};
 walk(root,{b:false,i:false,h:''},'line');end();
 // Spaces carry no bold or italic (they look the same either way), so a mark never has to open or close on one
 for(const bl of blocks){const runs=[],add=x=>{if(!x.t)return;const l=runs[runs.length-1];if(l&&l.b===x.b&&l.i===x.i&&l.h===x.h)l.t+=x.t;else runs.push(x)};
  for(const r of bl.runs){const h=r.h&&r.h!==r.t?r.h:'',m=/^(\s*)([\s\S]*?)(\s*)$/.exec(r.t);add({t:m[1],b:false,i:false,h});add({t:m[2],b:!!r.b,i:!!r.i,h});add({t:m[3],b:false,i:false,h})}
  bl.runs=runs;if(bl.type==='ol'&&bl.start==null)delete bl.start}
 blocks.foreign=foreign;return blocks}
const mailSame=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const mailModelOf=body=>{const d=document.createElement('div');setHTML(d,mailHtml(body,false));return mailModel(d)};
let mailStart=null;
// fresh: the draft as it stands (an untouched editor sends exactly it); else only the page changes, to show what goes out
function mailLoad(body,fresh=true){const r=mailRich();setHTML(r,mailHtml(body,false));if(fresh)mailStart=mailModel(r);mailTools()}
// What goes out from the editor: the draft as it was when nothing changed, else the page read back. null: not the same yet.
function mailOut(original){const now=mailModel(mailRich());if(!now.foreign&&mailStart&&mailSame(now,mailStart))return original;const body=mailBody(now);
 if(!now.foreign&&mailSame(mailModelOf(body),now))return body;
 mailLoad(body,false);$('#send-error').textContent=t('Some formatting can’t go in an email, so it was taken out. Check the message, then send.');return null}
function mailTools(){const on=document.activeElement===mailRich()||mailRich().contains(document.getSelection()?.anchorNode);
 for(const b of document.querySelectorAll('[data-mail-tool]')){const k=b.dataset.mailTool;let v=false;
  if(on)try{v=k==='link'?!!document.getSelection().anchorNode?.parentElement?.closest('#send-rich-body a'):document.queryCommandState({b:'bold',i:'italic',ul:'insertUnorderedList',ol:'insertOrderedList'}[k])}catch{}
  b.setAttribute('aria-pressed',String(v))}}
let mailRange=null;
function mailTool(k){const r=mailRich();r.focus();if(mailRange){const s=getSelection();s.removeAllRanges();s.addRange(mailRange);mailRange=null}
 if(k==='link'){const a=getSelection().anchorNode?.parentElement?.closest('#send-rich-body a');
  if(a){const range=document.createRange();range.selectNodeContents(a);const s=getSelection();s.removeAllRanges();s.addRange(range);document.execCommand('unlink');mailTools();return}
  mailRange=getSelection().rangeCount?getSelection().getRangeAt(0).cloneRange():null;$('#send-rich-link').hidden=false;$('#send-rich-url').value='';$('#send-rich-url').focus();return}
 document.execCommand({b:'bold',i:'italic',ul:'insertUnorderedList',ol:'insertOrderedList'}[k]);mailTools()}
// A link is an https address; a bare name.example gets https:// in front. Anything else (javascript:, mailto:…) is refused.
function mailLinkAdd(){let u=$('#send-rich-url').value.trim();if(u&&!/^[a-z][a-z0-9+.-]*:/i.test(u))u='https://'+u.replace(/^\/+/,'');
 let ok=false;try{const x=new URL(u);ok=x.protocol==='https:'&&!!x.hostname}catch{}
 if(!ok){$('#send-rich-url').setCustomValidity(t('Use a web address that starts with https://'));$('#send-rich-url').reportValidity();return}
 u=u.replace(/[\s()<>]/g,c=>'%'+c.charCodeAt(0).toString(16).toUpperCase().padStart(2,'0'));
 $('#send-rich-link').hidden=true;const r=mailRich();r.focus();const s=getSelection();if(mailRange){s.removeAllRanges();s.addRange(mailRange)}mailRange=null;
 if(s.isCollapsed)document.execCommand('insertHTML',false,String(html`<a href="${safeHref(u)}">${u}</a>`));else document.execCommand('createLink',false,u);mailTools()}
$('#send-rich-url').addEventListener('input',e=>e.target.setCustomValidity(''));
$('#send-rich-url').addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();mailLinkAdd()}else if(e.key==='Escape'){e.preventDefault();e.stopPropagation();$('#send-rich-link').hidden=true;mailRich().focus()}});
$('#send-rich-add').onclick=mailLinkAdd;$('#send-rich-cancel').onclick=()=>{$('#send-rich-link').hidden=true;mailRange=null;mailRich().focus()};
// keeps the selection in the text
$('#send-rich').addEventListener('mousedown',e=>{if(e.target.closest('[data-mail-tool]'))e.preventDefault()});
$('#send-rich').addEventListener('click',e=>{const b=e.target.closest('[data-mail-tool]');if(b)mailTool(b.dataset.mailTool)});
document.addEventListener('selectionchange',()=>{if(!$('#send-rich').hidden)mailTools()});
{const r=mailRich();
 r.addEventListener('keydown',e=>{const mod=KB_MAC?e.metaKey&&!e.ctrlKey:e.ctrlKey&&!e.metaKey,k=e.key.toLowerCase();
  // one line per line, as the mail writes it
  if(e.key==='Enter'&&e.shiftKey){e.preventDefault();document.execCommand('insertParagraph');return}
  if(!mod||e.altKey)return;
  if(k==='b'||k==='i'){e.preventDefault();mailTool(k);return}
  if(k==='k'){e.preventDefault();mailTool('link');return}
  if(k==='u'||(e.shiftKey&&(k==='7'||k==='8'))){e.preventDefault();if(k!=='u')mailTool(k==='7'?'ol':'ul')}});
 const plain=(e,data)=>{const text=data?.getData('text/plain');e.preventDefault();if(text)document.execCommand('insertText',false,text.replace(/\r\n?/g,'\n'))};
 r.addEventListener('paste',e=>plain(e,e.clipboardData));r.addEventListener('drop',e=>plain(e,e.dataTransfer));
 r.addEventListener('input',()=>{$('#send-error').textContent='';mailTools()})}
$('#send-edit').onclick=()=>editSend();
// Ask for changes inside the dialog: the same instruction as the card's, and the draft is redone from it.
$('#send-ask-open').onclick=()=>{$('#send-act').hidden=true;$('#send-ask').hidden=false;const x=$('#send-ask-text');x.placeholder=t(keyHint('Tell me what to change','Tell me what to change (Ctrl+Enter saves)'));x.focus()};
$('#send-ask-back').onclick=()=>{$('#send-ask').hidden=true;$('#send-act').hidden=false};
$('#send-ask-save').onclick=async()=>{const text=$('#send-ask-text').value.trim(),b=$('#send-ask-save');if(!text){$('#send-ask-text').focus();toast('Tell me what to change first.');return}
 b.disabled=true;try{await saveDecision(sendTask,'other',text);$('#send-ask-text').value='';self.ktType?.();$('#send-dialog').close()}catch(e){errCaught(e);$('#send-error').textContent=e.message}finally{b.disabled=false}};
$('#send-ask-text').addEventListener('keydown',e=>{if(e.key==='Enter'&&(e.ctrlKey||e.metaKey)&&!e.isComposing){e.preventDefault();$('#send-ask-save').click()}});
$('#send-cancel').onclick=()=>$('#send-dialog').close();
// The window's close event: Chromium fires it with the next frame. Each reply opening tidies away its conversation,
// head and Draft it for me on it, so a window opened again before then lost them, and the info over it (a CI run, 30 s
// on a window with no conversation). Closed, the window keeps a promise of that event (closing) for openReply to wait
// on, as the Inbox's own switch waits (ibOpen, inbox-split.js).
{const d=$('#send-dialog'),shut=d.close;d.close=function(...a){if(this.open&&!this.closing)this.closing=new Promise(r=>this.addEventListener('close',()=>{this.closing=null;r()},{once:true}));sendPending?.();return shut.apply(this,a)}}
// A closed send panel keeps nothing: the next one fills it again, and a sent or canceled draft never reads as typing
$('#send-dialog').addEventListener('close',()=>{if($('#send-dialog').open)return;sendPending?.();sendBatch=null;if(sendDraft?.compose)sendDraft=null;$('#send-mailapp').hidden=true;$('#send-step').hidden=true;for(const id of ['send-subject','send-body','send-ask-text'])$('#'+id).value='';$('#send-rich-body').replaceChildren();$('#send-error').textContent=''});
// The subject wraps as it grows (field-sizing, or its height here where that's missing) but stays one line of text:
// Enter adds no line break and a pasted one becomes a space.
const subjectFit=()=>{const x=$('#send-subject');if(CSS.supports?.('field-sizing','content')||!x.offsetParent)return;x.style.height='auto';x.style.height=x.scrollHeight+'px'};
$('#send-subject').onkeydown=e=>{if(e.key==='Enter'&&!e.isComposing)e.preventDefault()};
$('#send-subject').oninput=e=>{const x=e.target,v=x.value.replace(/[ \t]*[\r\n]+[ \t]*/g,' ');if(v!==x.value){const at=x.selectionStart-(x.value.length-v.length);x.value=v;x.setSelectionRange(at,at)}subjectFit()};
addEventListener('resize',()=>{if($('#send-dialog').open)subjectFit()});
$('#send-confirm').onclick=()=>sendGo();$('#send-later').onclick=()=>lazyRun('sendlater',()=>laterPick(null,sendGo));
const sendDone=(later,text,close=true)=>{if(close)$('#send-dialog').close();toast(later?t('Sends {}.',chatUntil(later)):text);return refresh()};
// Replies waiting in the outbox, shared by windows for the same conversation.
const replyQueue=new Set(),replyCurrent=p=>sendDraft?.thread===p.thread&&$('#send-dialog').ctx;
function replyTrack(p){replyQueue.add(p);if(replyQueue.size>40)replyQueue.delete(replyQueue.values().next().value)}
function replyRestore(box,s){for(const o of s.recent||[]){
 if(!o.sid){(box.echoes||=new Map()).set(o.event_id,o);continue}
 if(box.pend.some(p=>p.sid===o.sid))continue;
 o.thread=s.thread;o.cancelled=()=>replyDrop(o);
 box.pend.push(o);replyTrack(o);lazyRun('replysent',()=>replyGo(o,s,box,true))
}}
// r: an email's To, Cc, Bcc, subject and From, when they were changed (gmBox)
function replyKeep(k,b,missing,r){ktWrite(k,x=>missing&&x||(b.trim()?{k,id:'reply',rev:'',at:Date.now(),by:ktTab,open:false,v:{b,...r?{r}:{}},o:[]}:null))}
// A reply kept before 2026-12-22 was kept under the chat's name: it moves to its conversation when no other one has
// that name; otherwise it stays out, as it could be the other's
async function replyOld(s){const e=ktGet(s.named);if(!e||ktGet(s.key))return;
 try{if((await sharePost('message_reply',{event:s.event,named:true})).alone){ktWrite(s.key,()=>({...e,k:s.key}));ktWrite(s.named,()=>null)}}catch(x){errCaught(x)}}
// All this dialog showed of a to-do's line: the Machine only takes the yes for exactly that (machine/store/matters.py SHOWN)
const sendShown=s=>({...Object.fromEntries(['to','cc','bcc','subject','body','message','preview','description','title','when','notes','guests','removed'].filter(k=>Array.isArray(s[k])?s[k].length:s[k]).map(k=>[k,s[k]])),...(s.attachments?.length?{files:s.attachments.map(f=>f.name||'')}:{})});
async function sendGo(later){const d=$('#send-dialog'),b=$('#send-confirm');let s=sendDraft;
if(!d.open||b.disabled||sendPending)return;
b.disabled=true;const label=b.textContent,go=s.button,busy=!later&&SENDS.includes(s.kind)&&label!==t('Next')&&t('Sending…');
const active=()=>d.open&&sendPending===release&&sendDraft===s;
function release(){if(sendPending!==release)return;sendPending=null;if(busy){b.ariaBusy=null;if(b.textContent===busy)b.textContent=label;if(go){go.ariaDisabled=null;go.ariaLabel=t('Send')}}if(sendDraft===s)b.disabled=false}
sendPending=release;
if(busy){b.textContent=busy;b.ariaBusy='true';if(go){go.ariaDisabled='true';go.ariaLabel=busy}}
try{
// A new email (todos-compose.js) or a reply (events-reply-window.js), there while it's open
if(s.compose){await (s.go||composeSend)(b,later,active);return}
if(!$('#send-editor').hidden&&s.kind==='calendar'){if(!await cseSave(active))return;s=sendDraft}
else if(!$('#send-editor').hidden){const mail=s.kind==='email',typed=$('#send-body').value,original=draftText(s),body=mail?mailOut(original):typed===plainDraft(original)?original:unplainDraft(typed,original),subject=[...TEXT_SENDS,'finish'].includes(s.kind)?undefined:$('#send-subject').value;
if(body==null)return;
if(body!==original||subject!==undefined&&subject!==(s.subject||'')){const r=await fleetPost('revise_draft',{suggestion_id:sendTask,revision:sendRevision,body,subject});if(!active())return;sendRevision=r.revision;
 // The saved text is what goes out. When saving changed it (a blank line before the name), it shows first and Send waits.
 if(r.body!=null){sendDraft=s={...s,revision:r.revision,...(subject===undefined?{}:{subject}),[s.kind==='finish'?(s.message?'message':'preview'):'body']:r.body};self.keptGone?.();
  if(r.body.trim()!==body.trim()){if(mail)mailLoad(r.body);else $('#send-body').value=plainDraft(r.body);$('#send-error').textContent=t('Saved with a small change. Check the message, then send.');return}}}}
const extra={later,revisions:s.revisions,...(s.part?{shown:sendShown(s)}:{}),...($('#send-recipients').hidden?{}:{recipients:sendRecipients()}),...(s.kind==='email'&&s.from_options?.length>1&&sendFrom?{sender:sendFrom}:{})};
// Several: Next keeps this one, the last Send sends each in order
if(sendBatch){await lazyPart('sendlater');if(active())await sendBatchGo(extra,active);return}
await sendConfirmed(sendTask,sendRevision,s.kind,extra);
await sendDone(later,s.kind==='merge'?'Testing and merging the fix…':s.kind==='finish'?'On it. I’ll report back.':s.kind==='calendar'?'Changing the calendar…':s.kind==='doc_write'?docBusy(s):LIN_BUSY[s.kind]||'Sending your approved draft…',active());
}catch(e){errCaught(e);if(active())$('#send-error').textContent=e.offline&&!e.slow?t('Offline. Send again when you’re back online.'):e.message;else if(s.go)toast(t('Reply not sent.'),true)}
finally{release()}}
// A recipient whose address bounced: the sheet says so above the email; Send stays, the owner decides.
const sendBounced=(to,draft)=>{const el=$('#send-bounce'),hit=(to||[]).map(a=>draft?.bounced?.[String(a).toLowerCase()]).find(Boolean),moved=!hit&&movedLine(draft,to),left=leftNote(draft,to);el.hidden=!hit&&!moved&&!left&&!draft?.earlier_reply;el.classList.toggle('quiet',!hit&&!moved&&!draft?.earlier_reply);const note=hit?t(to.length>1?'An address here bounced on {}':'This address bounced on {}',bounceDay(hit)):moved||'',parts=[note,left,earlierReply(draft)].filter(Boolean);setHTML(el,html`${parts.map((x,i)=>html`${i?html`<br>`:''}${x}`)}`)};
