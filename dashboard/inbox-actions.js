const IB_SHOW=[['inbox','Inbox'],['me','To do'],['them','Waiting']],IB_MORE=[['snoozed','Snoozed'],['done','Done'],['all','All']];
function ibBar(){const more=IB_MORE.find(([id])=>id===ib.show),chip=([id,label])=>html`<button type="button" data-ib-show="${id}" aria-pressed="${ib.show===id}">${t(label)}${['me','them','snoozed'].includes(id)?html` <small data-ib-count="${id}">${ib.counts?.[id]??''}</small>`:''}</button>`;
 $('#conversations').classList.add('ib-action-list');setHTML($('#ib-bar'),html`<div class="scope-filter" role="group" aria-label="${t('Show')}">${IB_SHOW.map(chip)}<details class="ib-more"><summary aria-label="${more?t(more[1]):t('More Inbox filters')}">${more?t(more[1])+' ▾':'…'}</summary><div>${IB_MORE.map(chip)}</div></details></div>${ib.channels.length>1?html`<select class="ib-channel" aria-label="${t('Channel')}"><option value="">${t('All channels')}</option>${ib.channels.map(([v,name])=>html`<option value="${v}"${ib.channel===v?html` selected`:''}>${name}</option>`)}</select>`:''}`)}
// Inbox choices use the same Later picker and toast as To-dos.
const ibPost=(event,choice,more)=>sharePost('inbox_change',{event,choice,...more});
function ibButtons(id,status){const back=()=>ibButton(id,'reopen',status==='done'?'Reopen':'Unsnooze','M8 6H3v-5m0 5a9 9 0 1 1 0 12');return html`<span class="ib-actions">${status==='done'?back():html`${status==='snoozed'?back():ibButton(id,'snooze','Snooze','M12 6v6l4 2M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0')}${ibButton(id,'done','Mark done','m4 12 5 5L20 6')}`}</span>`}
function ibButton(id,choice,label,path){return html`<button type="button" aria-label="${t(label)}" title="${t(label)}" data-ib-act="${choice}" data-ib-id="${id}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="${path}"/></svg></button>`}
function ibRowActions(r){return html`${r.conversation_state==='snoozed'?html`<small class="ib-event">${t('Snoozed until {}',chatUntil(r.snoozed_until))}</small>`:r.conversation_state==='done'&&r.state!=='done'?html`<small class="ib-event">${t('Marked done')}</small>`:''}${ibButtons(r.id,r.conversation_state)}`}
function ibHeader(d,id){const head=d.querySelector('.snooze-heading'),draw=r=>{if(!r)return;head.querySelector('.ib-actions')?.remove();(head.ibKebab?.parentElement===head?head.ibKebab:head.lastElementChild).before(htmlNodes(ibButtons(r.id,r.conversation_state)))};
 const row=pagers.get(ibKey())?.items.find(r=>r.id===id);if(row)draw(row);else request('api/inbox?event='+id).then(r=>{if(d.open)draw(r.row)}).catch(errCaught);
 d.addEventListener('close',()=>head.querySelector('.ib-actions')?.remove(),{once:true})}
// The Inbox actions may have drawn before the menu was ready.
function ibMenu(more){const head=more.parentElement;head.ibKebab=more;const actions=head.querySelector('.ib-actions');if(actions)more.before(actions)}
let ibActBusy=false;
async function ibSave(id,choice,more,d){if(ibActBusy)return;ibActBusy=true;
 try{const r=await ibPost(id,choice,more);d?.close();const opened=['#send-dialog','#email-dialog'].find(x=>$(x).open&&$(x).querySelector(`[data-ib-id="${id}"]`));if(opened)$(opened).close();
  inboxView(true);refresh().catch(errCaught);
  if(r.undo){const back=r.until&&r.linked?remindBack(r.until):null;
   toastAct(back?.line||t(r.until?'Snoozed it':'Marked done'),back?.act,'inbox');
   const undo=$('#toast [data-unsnooze]');delete undo.dataset.unsnooze;undo.onclick=()=>ibSave(id,'undo',{undo:r.undo})}
  else toast(t(r.status==='snoozed'?'Snoozed it':'Back on the list.'))}
 catch(e){errCaught(e);if(d?.open)$('#snooze-error').textContent=e.message;else toast(e.message,true)}finally{ibActBusy=false}}
// the snooze dialog's code is its own part (dashboard_parts.py 'snooze'): loaded on the first press
function ibSnooze(id){lazyRun('snooze',()=>ibSnoozeOpen(id))}
async function ibSnoozeOpen(id){const d=$('#snooze-dialog'),quick=$('.snooze-presets'),was=[...quick.childNodes];try{
 const r=await ibPost(id,'times');if(d.open)return;setHTML(quick,html`${r.choices.map(([o,label])=>html`<button type="button" data-snooze="${o}">${label}</button>`)}`);
 snoozePick=pick=>{try{const at=pick?!pick.includes('T')?null:pick:snoozeAt();if(at||pick)ibSave(id,'snooze',at?{snoozed_until:at}:{snooze_option:pick},d)}catch(e){$('#snooze-error').textContent=e.message}};
 d.addEventListener('close',()=>{snoozePick=null;quick.replaceChildren(...was)},{once:true});snoozeShow(r.until,false)
 }catch(e){errCaught(e);toast(e.message,true)}}
document.addEventListener('change',e=>{if(e.target.matches('#conversations .ib-channel'))ibPick('channel',e.target.value)});
document.addEventListener('click',e=>{const chip=e.target.closest('#conversations [data-ib-show]'),m=$('.ib-more[open]');
 if(chip)ibPick('show',chip.dataset.ibShow);if(m&&(!m.contains(e.target)||chip))m.open=false;
 const b=e.target.closest('[data-ib-act]');if(!b)return;
 if(b.dataset.ibAct==='snooze')ibSnooze(+b.dataset.ibId);else ibSave(+b.dataset.ibId,b.dataset.ibAct)});
// A left swipe or a press and hold reveals the same buttons as hovering. A vertical scroll stays a scroll.
let ibTouch,ibHold,ibSwiped;
function ibReveal(row){$('.ib-item.ib-reveal')?.classList.remove('ib-reveal');row.classList.add('ib-reveal');ibSwiped=row}
document.addEventListener('pointerdown',e=>{ibSwiped=null;const row=e.target.closest('#ib-list .ib-row')?.parentElement;
 if(!row||e.pointerType==='mouse')return;ibTouch=[row,e.clientX,e.clientY];ibHold=setTimeout(()=>ibReveal(row),450)});
document.addEventListener('pointermove',e=>{if(!ibTouch)return;const [row,x,y]=ibTouch;
 if(x-e.clientX>36&&Math.abs(y-e.clientY)<24){ibReveal(row);ibTouch=null}
 if(!ibTouch||Math.abs(x-e.clientX)+Math.abs(y-e.clientY)>10)clearTimeout(ibHold)});
for(const event of ['pointerup','pointercancel'])document.addEventListener(event,()=>{clearTimeout(ibHold);ibTouch=null});
document.addEventListener('click',e=>{if(ibSwiped&&ibSwiped.contains(e.target)&&e.target.closest('.ib-row')){e.stopImmediatePropagation();ibSwiped=null}},true);
document.addEventListener('contextmenu',e=>{if(e.target.closest('.ib-reveal .ib-row'))e.preventDefault()});
document.addEventListener('keydown',e=>{const m=$('.ib-more[open]');if(m&&e.key==='Escape'){m.open=false;m.querySelector('summary').focus()}});
