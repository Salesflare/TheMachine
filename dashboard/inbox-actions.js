// Inbox choices use the same Later picker and toast as To-dos.
const ibPost=(event,choice,more)=>sharePost('inbox_change',{event,choice,...more});
function ibButtons(id,status){const back=()=>ibButton(id,'reopen',status==='done'?'Reopen':'Unsnooze','M8 6H3v-5m0 5a9 9 0 1 1 0 12');return html`<span class="ib-actions">${status==='done'?back():html`${status==='snoozed'?back():ibButton(id,'snooze','Snooze','M12 6v6l4 2M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0')}${ibButton(id,'done','Mark done','m4 12 5 5L20 6')}`}</span>`}
function ibButton(id,choice,label,path){return html`<button type="button" aria-label="${t(label)}" title="${t(label)}" data-ib-act="${choice}" data-ib-id="${id}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="${path}"/></svg></button>`}
// Back from snooze and not opened yet: when it was snoozed, as Gmail's ("Snoozed 3 days ago"); its time is when it came back.
// A to-do under Later leaves its conversation where it is, the row says until when and which ("To-do snoozed until Mon 09:00 · Send the deck")
function ibRowActions(r){return html`${r.snoozed_at?html`<small class="ib-event ib-back">${t('Snoozed {}',ago(r.snoozed_at))}</small>`:r.conversation_state==='snoozed'?html`<small class="ib-event">${t('Snoozed until {}',chatUntil(r.snoozed_until))}</small>`:r.conversation_state==='done'&&r.state!=='done'?html`<small class="ib-event">${t('Marked done')}</small>`:'todo_snoozed_until' in r?html`<small class="ib-event ib-todo-later">${r.todo_snoozed_until?t('To-do snoozed until {}',chatUntil(r.todo_snoozed_until)):t('To-do snoozed')}${r.todo_snoozed_title?' · '+r.todo_snoozed_title:''}</small>`:''}${ibButtons(r.id,r.conversation_state)}`}
function ibHeader(d,id){const head=d.querySelector('.snooze-heading'),draw=r=>{if(!r)return;d.ibRow=r;head.querySelector('.ib-actions')?.remove();(head.ibKebab?.parentElement===head?head.ibKebab:head.lastElementChild).before(htmlNodes(ibButtons(r.id,r.conversation_state)))};
 const row=self.ibSearchRow?.(id)||pagers.get(ibKey())?.items.find(r=>r.id===id);if(row)draw(row);else request('api/inbox?event='+id).then(r=>{if(d.open)draw(r.row)}).catch(errCaught);
 d.addEventListener('close',()=>{d.ibRow=null;head.querySelector('.ib-actions')?.remove()},{once:true});lazyRun('ibmove',()=>ibMove(d,id))}
// The Inbox actions may have drawn before the menu was ready.
function ibMenu(more){const head=more.parentElement;head.ibKebab=more;const actions=head.querySelector('.ib-actions');if(actions)more.before(actions)}
// Done, Snooze, Reopen and Undo load their code on the first press (inbox-save.js, part 'ibsave'); a swipe waits for it
const ibSave=(...a)=>lazyPart('ibsave').then(()=>ibSaveNow(...a),e=>toast(e.message,true));
const ibSnooze=(id,closed)=>lazyPart('ibsave').then(()=>ibSnoozeNow(id,closed),e=>{toast(e.message,true);closed?.()});
document.addEventListener('click',e=>{const b=e.target.closest('[data-ib-act]');if(!b)return;
 // an open conversation shows what came since it opened: Done and Snooze are about that, not the message it opened on
 const id=b.dataset.ibOn||=b.dataset.ibId,now=(b.closest('#send-dialog')?.ctx?.mails||b.closest('#email-dialog')&&lazyIn('msgview')&&around.get('event='+id)?.after)?.findLast?.(o=>o.event_id)?.event_id;if(now>b.dataset.ibId)b.dataset.ibId=now;
 if(b.dataset.ibAct==='snooze')ibSnooze(+b.dataset.ibId);else ibSave(+b.dataset.ibId,b.dataset.ibAct)});
// Opening a row back from snooze reads it, on every device: no longer new, the Snoozed line gone, its place kept
// (on the way down, before the side-by-side list's own click handler stops it: this part loads first)
// (a swipe's release is no open: inbox-swipe.js skips that click)
addEventListener('click',e=>{const el=e.target.closest('#conversations .ib-new [data-ib-event]');if(!el||typeof ibSwipeSkip<'u'&&performance.now()-ibSwipeSkip<600)return;
 const id=+el.dataset.ibEvent,item=el.closest('.ib-new'),p=pagers.get(ibKey()),r=p?.items.find(x=>x.id===id);
 item.classList.remove('ib-new');item.querySelector('.ib-back')?.remove();if(r){delete r.snoozed_at;delete r.unread;p.html=html`${p.items.map(x=>p.row(x))}`}
 ibPost(id,'seen').catch(errCaught)},true);
// A finger swipes a row instead (inbox-swipe.js): pressing one no longer shows these buttons over its words.
