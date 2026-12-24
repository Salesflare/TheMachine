// A lazy part (dashboard_parts.LAZY 'docwrite'): a new doc, a doc edit or a change in Google Drive in the send dialog (todos-send.js).
// The review dialog for it: everything that goes in, then Create or Save. The tap here writes it, once.
function openDocWrite(draft){if(draft.file_kind&&!lazyIn('filewrite'))return lazyRun('filewrite',()=>openDocWrite(draft));$('#send-edit').hidden=true;
 const page=draft.provider==='notion',file=draft.file_kind;
 $('#send-title').textContent=draft.op==='done'?t('Mark it done in Notion?'):draft.op==='create'?(page?t('Create this page?'):t('Create this doc?')):t('Save these changes?');$('#send-confirm').textContent=draft.op==='done'?t('Mark done'):draft.op==='create'?t('Create'):t('Save');
 $('#send-preview').classList.remove('code','mail');
 sendHeader=()=>sendRows(draft.op==='done'?[['Task',draft.doc_title],['Where',docWhere(draft)]]:draft.op==='create'?[[page?'Page':'Doc',draft.title],['Where',docWhere(draft)+(draft.account_name?' · '+draft.account_name:'')]]:[[file?'File':'Doc',draft.doc_title],['Where',docWhere(draft)],['Changes',String((draft.changes||[]).length)]]);sendHeader();
 $('#send-preview').hidden=false;setHTML($('#send-preview'),html`<div class="dw">${docWriteHtml(draft)}</div>`);
 sendFine(draft.op==='done'?t('Only its status changes.'):draft.op==='create'?(page?t('Only you can see the new page until you share it.'):draft.provider==='obsidian'?t('It goes in your vault.'):t('Only you can see the new doc until you share it.')):file?t('Only these changes are made, and only if the file hasn’t changed since.'):t('Only these changes are made, and only if the doc hasn’t changed since.'));$('#send-dialog').showModal()}
// A change in Google Drive (machine/sending/drive_writes.py): what it does, where, and who else gets to see it. On the card, then in the review; the files
// can be opened in both.
const DRIVE_DO={folder:'New folder in Drive',upload:'Add to Drive',move:'Move in Drive',rename:'Rename in Drive',reply:'Reply to a comment in Drive'};
const driveRows=a=>[[a.op==='folder'?'Folder':a.op==='upload'&&a.attachments.length>1?'Files':'File',a.op==='folder'?a.name:a.op==='upload'?a.name||a.attachments.map(f=>f.name).join(', '):a.file_name],...(a.op==='move'?[['From',a.from_name]]:[]),...(a.to?[[a.op==='move'?'To':'In',a.to]]:[]),
 ...(a.op==='rename'?[['New name',a.name]]:[]),...(a.op==='reply'?[['Comment',(a.comment_by?a.comment_by+': ':'')+a.comment_text]]:[]),['Google account',a.account]];
const driveNotes=a=>[a.shared?t('The folder is shared: everyone with access to it can open this.'):'',a.was_shared?t('It leaves a shared folder: people who opened it there may lose it.'):'',a.same_name?.length?t('There already, and stays: {}. The new one comes beside it.',a.same_name.join(', ')):''].filter(Boolean).join(' ');
const driveCard=(s,a)=>html`<div class="draft cal-change${(a.state||s.action_status)?.status==='sent'?html` sent`:''}" role="group" aria-label="${t('Change in Google Drive')}"><div class="dm">${viaIco(actionVia(a))}<span>${t(DRIVE_DO[a.op])}</span></div>${earlierLine(a,(a.state||s.action_status)?.status==='sent')}<dl class="cal-rows">${driveRows(a).map(([k,v])=>html`<div><dt>${t(k)}</dt><dd translate="no">${v}</dd></div>`)}</dl>${driveNotes(a)?html`<p class="draft-why">${driveNotes(a)}</p>`:''}${a.body?html`<div class="lin-text" translate="no">${a.body}</div>`:''}${a.attachments?html`<div class="attachments">${draftFileLinks(s.id,a.attachments)}</div>`:''}</div>`;
function openDrive(id,draft){$('#send-edit').hidden=true;
 $('#send-title').textContent=t({folder:'Make this folder?',upload:'Add this to Drive?',move:'Move this in Drive?',rename:'Rename this in Drive?',reply:'Post this reply?'}[draft.op]);
 $('#send-confirm').textContent=t({folder:'Make folder',upload:'Add',move:'Move',rename:'Rename',reply:'Post'}[draft.op]);$('#send-preview').classList.remove('code','mail');
 sendHeader=()=>sendRows(driveRows(draft).map(([k,v])=>[t(k),v]));sendHeader();$('#send-preview').hidden=!draft.body;sendBody(draft.body||'');
 const files=draft.attachments||[];$('#send-files').hidden=!files.length;setHTML($('#send-files'),draftFileLinks(id,files));
 sendFine([draft.op==='reply'?t('Posted as you. People on the file see it.'):t('Only this changes, and only if it is still as shown here.'),driveNotes(draft)].filter(Boolean).join(' '));$('#send-dialog').showModal()}
