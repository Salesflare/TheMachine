// Settings, Export, Backup (machine/app/backup_settings.py, backup.py, docs/configuration.md#backup): the built-in
// nightly backup of a self-hosted Machine, one EXPORT_OPTIONS entry. Set up asks where it goes; the answer carries the
// recovery key once, held only in this page (bk.key) until I saved it, with Print and Save as file. Nothing keeps
// it: a reload or another device never sees it again. New key makes another one the same way. Hosted: the server backs
// up by itself; Make a recovery key makes the key here, the server adds it to the backup that night (backup.hosted_key).
// After a restore, each setting it kept as the snapshot had it or restricted is listed by name, with Keep and Put back
// (backup_review.py); FLEET_KIND_Q (fleet-rules.js) words a Fleet's kind of question.
var bk={view:null,busy:false,form:false,ask:false,key:null,at:null,timer:null};
async function backupLoad(){if(bk.busy)return;bk.busy=true;
 try{bk.view=await exportCall('backup_status')}catch(e){errCaught(e)}finally{bk.busy=false}backupDraw()}
function backupDraw(){const where=$('#backup-where')?.value;renderExport();if(where&&$('#backup-where'))$('#backup-where').value=where;
 clearTimeout(bk.timer);if(bk.view?.running&&!$('#settings').hidden)bk.timer=setTimeout(backupLoad,3000)}
const backupSet=v=>{if(v.new_key){bk.key=v.new_key;bk.at=new Date;delete v.new_key}bk.view=v;bk.form=bk.ask=false;backupDraw()};
function backupLine(b){if(!b)return t('Checking…');
 if(b.hosted)return!b.recovery_key?t('Your server backs up every night. A recovery key lets you open the backup without us.'):b.waiting?t('Recovery key made {}. It goes into tonight’s backup.',exportWhen(b.made_at)):t('Recovery key made {}.',exportWhen(b.made_at));
 if(!b.on)return b.restic?'':t('Needs restic on this computer first.');
 if(b.running)return t('Backing up…');
 const last=b.nightly,failed=b.last_failure;
 if(failed&&(!last?.ok||failed.at>last.at))return t('The last backup didn’t finish. It tries again tonight.');
 return last?.ok?t('Last backup {}.',exportWhen(last.at)):t('On. The first backup runs tonight.')}
const REVIEW_VAL={on:'On',off:'Off',ask:'Ask first',always:'Always',never:'Never',read:'Read',draft:'Read & edit',both:'Work and Personal',work:'Work',personal:'Personal',freebusy:'Free/busy',careful:'Careful',standard:'Standard'};
const REVIEW_SET={ai_level:'Access',ai_area:'Area',ai_messages:'Messages',ai_events:'Events',ai_signin:'Sign-in',rule:'Answers by itself',details:'Names in answers',scope:'Only about',team_graph:'Team Graph',team_graph_account:'Shares to the Team Graph',team_graph_mine:'Team Graph',member:'Member',level:'Security level',
 follow_ups:'Follow-ups',follow_ups_auto:'Sends follow-ups by itself',auto:'Shares learnings by itself',auto_personal:'Shares Personal learnings by itself',vote:'Votes on learnings',find:'Finds people on the Network',discoverable:'Can be found on the Network',
 self_fix_auto:'Fixes problems by itself',self_fix_auto_push:'Shares its fixes by itself',self_fix_push:'Sends fixes for review',prepare_ahead:'Prepares ahead',ai_learnings:'Learnings for connected AIs',browser_exit:'Browser exit',paired:'Paired',gbrain:'Second brain',gbrain_work:'Work in the second brain',agent:'Coding agent',
 notify_text:'Text in phone notifications',save_logins:'Offers to save logins',learnings:'Offers to share learnings',people_lookup:'Looks up work contacts',help_topics:'Shares what Help is asked',meet_asks:'What other Machines may ask',
 account_signals:'Brings in signals',account_actions:'Can do things',account_replies:'Reply sign-in',account_connected:'Connected',account_transport:'Connection',account_side:'Work or Personal',account_side_by:'Work or Personal',account_shared:'Shared',account_excluded:'Exclusions'};
const reviewVal=v=>v==null?t('Not set'):t(REVIEW_VAL[v]||'Set');
function backupReviewRow(r){const what=[r.what,r.who].filter(Boolean).join(', ');
 const set=r.question&&FLEET_KIND_Q[r.question]?FLEET_KIND_Q[r.question]:t(REVIEW_SET[r.setting]||'A setting');
 const why=r.why==='restricted'?t('Restricted: {}. Before: {}.',reviewVal(r.now),reviewVal(r.back)):t('Now: {}. Before the restore: {}.',reviewVal(r.now),reviewVal(r.back));
 return html`<div class="export-opt"><span class="grow"><strong>${what?what+': ':''}${set}</strong><small>${why}</small></span><button type="button" class="head-link" data-export-go="backup:keep-${r.id}">${t('Keep')}</button>${r.can_back?html`<button type="button" class="head-link" data-export-go="backup:back-${r.id}">${t('Put back')}</button>`:''}</div>`}
const backupReview=b=>b?.review?.length?html`<div class="backup-review" role="group" aria-label="${t('After the restore')}"><small>${t('After the restore. Confirm each one.')}</small>${b.review.map(backupReviewRow)}</div>`:'';
const backupText=()=>[t('The Machine recovery key'),'',bk.key,'',t('It opens your backup. Keep it somewhere safe, away from this computer.'),t('Made {}.',exportWhen(bk.at))].join('\n');
function backupPrint(){const box=document.createElement('pre');box.id='backup-print';box.textContent=backupText();
 document.body.append(box);document.body.classList.add('printing-key');
 addEventListener('afterprint',()=>{box.remove();document.body.classList.remove('printing-key')},{once:true});print()}
function backupSave(){const a=document.createElement('a');a.href='data:text/plain,'+encodeURIComponent(backupText()+'\n');
 a.download='the-machine-recovery-key.txt';a.click()}
exportOption({id:'backup',order:5,title:'Backup',note:'Every night, encrypted, to another disk or a server you pick.',learn:'https://themachine.computer/help/security-and-privacy#backups',
 shown:()=>true,
 line(){if(!bk.view&&!bk.busy)backupLoad();return backupLine(bk.view)},
 actions(){const b=bk.view;if(!b||bk.key||bk.ask)return'';
  if(b.hosted)return b.recovery_key?'':html`<button type="button" class="head-link" data-export-go="backup:key">${t('Make a recovery key')}</button>`;
  if(!b.on)return b.restic&&!bk.form?html`<button type="button" class="head-link" data-export-go="backup:form">${t('Set up')}</button>`:'';
  return b.running?'':html`<button type="button" class="head-link" data-export-go="backup:now">${t('Back up now')}</button>`},
 body(){const review=backupReview(bk.view),rest=backupBody();return review?html`${review}${rest}`:rest},
 async go(what){
  const[step,id]=what.split('-');if(step==='keep'||step==='back')return backupSet(await exportCall('backup_review',{id:+id,choice:step}));
  return backupGo(what)}});
function backupBody(){if(bk.key)return html`<div class="backup-key"><strong>${t('Recovery key')}</strong><code translate="no">${bk.key.split(/(?<=-)/).map(g=>html`<span>${g}</span>`)}</code><small>${t('It opens your backup, and it isn’t shown again. Print it or save it away from this computer.')}</small><div class="actions"><button type="button" data-export-go="backup:print">${t('Print')}</button><button type="button" data-export-go="backup:save">${t('Save as file')}</button><button type="button" class="primary" data-export-go="backup:done">${t('I saved it')}</button></div></div>`;
  if(bk.ask)return html`<div class="export-detail export-ask" role="group" aria-label="${t('New key')}"><small>${bk.view?.hosted?t('The current key stops opening your backup.'):t('The current key stops opening the backup. Backups from before today still need it.')}</small><div class="actions"><button type="button" class="primary" data-export-go="backup:key">${t('Make a new key')}</button><button type="button" class="quiet" data-export-go="backup:no">${t('Cancel')}</button></div></div>`;
  if(bk.view?.on&&!bk.view.running||bk.view?.recovery_key&&bk.view.hosted)return html`<div class="export-opt"><span class="grow"><strong>${t('Recovery key')}</strong><small>${t('Lost it, or someone saw it? Make a new one.')}</small></span><button type="button" class="head-link" data-export-go="backup:ask">${t('New key')}</button></div>`;
  if(!bk.form)return'';
  return html`<div class="backup-form"><label><span>${t('Where')}</span><input id="backup-where" autocomplete="off" spellcheck="false" placeholder="/media/disk/machine-backup"></label><small>${t('A folder on another disk, or a restic repository like sftp:host:/backup.')}</small><div class="actions"><button type="button" class="primary" data-export-go="backup:setup">${t('Turn on')}</button><button type="button" class="ghost" data-export-go="backup:cancel">${t('Cancel')}</button></div></div>`}
async function backupGo(what){
  if(what==='form'||what==='cancel'){bk.form=what==='form';backupDraw();if(bk.form)$('#backup-where')?.focus();return}
  if(what==='ask'||what==='no'){bk.ask=what==='ask';backupDraw();return}
  if(what==='print'||what==='save'){(what==='print'?backupPrint:backupSave)();backupDraw();return}
  if(what==='done'){bk.key=bk.at=null;$('#backup-print')?.remove();backupDraw();return}
  if(what==='setup')return backupSet(await exportCall('backup_setup',{repository:$('#backup-where')?.value||''}));
  if(what==='key')return backupSet(await exportCall('backup_key'));
  if(what==='now')backupSet(await exportCall('backup_now'))}
