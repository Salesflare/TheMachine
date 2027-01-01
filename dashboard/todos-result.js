// Read result's window (LAZY 'press'): a to-do's result and the drafts ready to send in it, opened or copied by the
// to-do's own buttons (shell-page-head.js).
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
