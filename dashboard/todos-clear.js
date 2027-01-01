// Go through (For you): one to-do at a time with its whole draft and the card's own actions.
// Send posts the send dialog's confirm (sendConfirmed) for the revision on screen only. Header pace: machine/todos/clear_pace.py.
const crDraft=s=>taskActions(s).find(a=>DRAFT_KINDS.includes(a.kind)&&!['handoff','email_demo'].includes(a.kind)&&!sendBusy(a.state||s.action_status)&&!(a.kind==='finish'&&(a.state||s.action_status)?.status==='done')&&!docMade(s,a)&&!(a.kind==='calendar'&&calGoing(s)));
// 'send', 'dialog' (the send dialog decides), 'do', 'look' (no tap goes: a step or question of the owner's, a
// handoff, a stuck run; read it, answer or ask for changes, mark it done or snooze it), or '' (not in the run: while it
// is being prepared, it joins once its result is ready, todos-clear-live.js crTick)
function crKind(s){if(!s||!state.suggestions.includes(s)||closed(s)||s.status==='snoozed'||snoozeChecks(s)||looksDone(s)||waitsOnOthers(s)||s.handled_hint||withTeammate(s)||s.review_in||TODO.PREPARING.includes(s.status)&&s.preparation_status!=='blocked')return '';
 if(ownerStep(s)||needsAsk(s)||s.matter||s.skill_proposal?.update)return 'look';
 if(s.status==='pending')return 'do';
 const a=s.status==='prepared'&&crDraft(s);if(!a)return 'look';
 return SENDS.includes(a.kind)&&!self.keptMark?.(s,a)&&!a.to_options?.length&&(a.from_options||[]).length<2&&!movedLine(a)&&!(a.to||[]).some(x=>a.bounced?.[String(x).toLowerCase()])&&!leftNote(a)?'send':'dialog'}
const crList=(v,key)=>(v[key]||[]).filter(s=>plainTodo(s)&&crKind(s));
let crFuv=null;
function clearHead(key,v){if(key!=='foryou')return '';crFuv=v;const n=crList(v,key).length,min=Math.max(1,Math.ceil(n*(+state?.clear_pace||30)/60));
 return n>1?html`<button type="button" class="clear-go" data-clear-run="${key}" title="${t('Nothing goes out until you approve it.')}">${t('Go through')} <span class="clear-time">${t('{} min',min)}</span></button>`:''}
// Go through's dialog loads when first needed (todos-clear-run.js, dashboard_parts.LAZY 'clearrun').
document.addEventListener('click',e=>{const b=e.target.closest?.('[data-clear-run]');if(b){e.stopPropagation();const key=b.dataset.clearRun;lazyOpen('clearrun',()=>openClearRun(key))}},true);
document.addEventListener('keydown',e=>{if(e.target.closest?.('[data-clear-run]')&&(e.key==='Enter'||e.key===' '))e.stopPropagation()},true);
