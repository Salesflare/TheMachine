// Settings, Export, Backup after a restore (machine/backup/review.py, docs/configuration.md#backup): each setting the restore
// kept as the snapshot had it, or restricted, by name, with its value now and before, Keep and Put back. Its own part,
// asked for after the backup part only when export_status says there is something to confirm (`restored`): it wraps
// the Backup entry's body and go.
const REVIEW_VAL={on:'On',off:'Off',ask:'Ask first',always:'Always',never:'Never',read:'Read',draft:'Read & edit',both:'Work and Personal',work:'Work',personal:'Personal',freebusy:'Free/busy',careful:'Careful',standard:'Standard'};
const REVIEW_SET={ai_level:'Access',ai_area:'Area',ai_messages:'Messages',ai_events:'Events',ai_signin:'Sign-in',rule:'Answers by itself',details:'Names in answers',scope:'Only about',team_graph:'Team Graph',team_graph_account:'Shares to the Team Graph',team_graph_mine:'Team Graph',member:'Member',level:'Security level',
 follow_ups:'Follow-ups',follow_ups_auto:'Sends follow-ups by itself',auto:'Shares learnings by itself',auto_personal:'Shares Personal learnings by itself',vote:'Votes on learnings',errors:'Sends error reports',find:'Finds people on the Network',discoverable:'Can be found on the Network',
 self_fix_auto:'Fixes problems by itself',self_fix_auto_push:'Shares its fixes by itself',self_fix_push:'Sends fixes for review',prepare_ahead:'Prepares ahead',ai_learnings:'Learnings for connected AIs',browser_exit:'Browser exit',paired:'Paired',gbrain:'Second brain',gbrain_work:'Work in the second brain',agent:'Coding agent',
 notify_text:'Text in phone notifications',save_logins:'Offers to save logins',learnings:'Offers to share learnings',people_lookup:'Looks up work contacts',help_topics:'Shares what Help is asked',meet_asks:'What other Machines may ask',
 account_signals:'Brings in signals',account_actions:'Can do things',account_replies:'Reply sign-in',account_connected:'Connected',account_transport:'Connection',account_side:'Work or Personal',account_side_by:'Work or Personal',account_shared:'Shared',account_excluded:'Exclusions'};
const reviewVal=v=>v==null?t('Not set'):t(REVIEW_VAL[v]||'Set');
function backupReviewRow(r){const what=[r.what,r.who].filter(Boolean).join(', ');
 const set=t(r.asked||REVIEW_SET[r.setting]||'A setting');
 const why=r.setting==='scope'?t(r.unknown?"Can't tell if its lists changed.":r.work_only?'Its Work-only setting changed since the backup.':'Its lists changed since the backup.'):r.why==='restricted'?t('Restricted: {}. Before: {}.',reviewVal(r.now),reviewVal(r.back)):t('Now: {}. Before the restore: {}.',reviewVal(r.now),reviewVal(r.back));
 return html`<div class="export-opt" style="flex-wrap:wrap"><span class="grow" style="flex:1 1 200px;min-width:0"><strong>${what?what+': ':''}${set}</strong><small>${why}</small></span><span style="display:flex;gap:8px"><button type="button" class="head-link" data-export-go="backup:keep-${r.id}">${t('Keep')}</button>${r.can_back?html`<button type="button" class="head-link" data-export-go="backup:back-${r.id}">${t('Put back')}</button>`:''}</span></div>`}
{const o=EXPORT_OPTIONS.find(x=>x.id==='backup'),body=o.body,go=o.go;
 o.body=()=>bk.view?.review?.length?html`<div class="backup-review" role="group" aria-label="${t('After the restore')}"><small>${t('After the restore. Confirm each one.')}</small>${bk.view.review.map(backupReviewRow)}</div>${body()}`:body();
 o.go=async what=>{const[step,id]=what.split('-');return step==='keep'||step==='back'?backupSet(await exportCall('backup_review',{id:+id,choice:step})):go(what)}}
renderExport();
