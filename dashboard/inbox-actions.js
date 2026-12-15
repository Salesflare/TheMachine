// Inbox, To do and Waiting are chips; the other views sit behind a ⋯ pill, a menu (a fact-menu, as a card's or a
// person's ⋯). A row still too short tries Waiting there too, then the channel on a line of its own, then both, then
// To do there too, and last the pill without its count (ib.fold).
// The pill names the view picked from it.
const IB_SHOW=[['inbox','Inbox'],['me','To do'],['them','Waiting'],['snoozed','Snoozed'],['done','Done'],['all','All']];
function ibBar(){const bar=$('#ib-bar'),a=document.activeElement,had=bar.contains(a)&&!a.matches('select')&&(a.dataset.ibShow||1),f=ib.fold|=0,n=[3,2,3,2,1,1][f],more=IB_SHOW.slice(n),on=more.find(([id])=>id===ib.show),
 count=id=>['me','them','snoozed'].includes(id)?html` <small data-ib-count="${id}">${ib.counts?.[id]??''}</small>`:'',
 chip=([id,label])=>html`<button type="button" data-ib-show="${id}" aria-pressed="${ib.show===id}">${t(label)}${count(id)}</button>`;
 $('#conversations').classList.add('ib-action-list');bar.classList.toggle('ib-wrap',f>1);setHTML(bar,html`<div class="scope-filter" role="group" aria-label="${t('Show')}">${IB_SHOW.slice(0,n).map(chip)}<details class="fact-menu ib-more"><summary aria-haspopup="menu"${on?html` class="ib-on">${t(on[1])}${f<5?count(on[0]):''} <span aria-hidden="true">▾</span>`:html` aria-label="${t('More')}" title="${t('More')}">${DOTS}`}</summary><div class="fact-menu-list" role="menu" aria-label="${t('More')}">${more.map(([id,label])=>html`<button type="button" role="menuitemradio" aria-checked="${ib.show===id}" data-ib-show="${id}">${t(label)}${count(id)}</button>`)}</div></details></div>${ib.channels.length>1?html`<select class="ib-channel" aria-label="${t('Channel')}"><option value="">${t('All channels')}</option>${ib.channels.map(([v,name])=>html`<option value="${v}"${ib.channel===v?html` selected`:''}>${name}</option>`)}</select>`:''}`);
 const row=bar.firstChild;if(f<5&&row.scrollWidth>row.clientWidth){ib.fold++;return ibBar()}
 if(had)(row.querySelector(`:scope>[data-ib-show="${had}"]`)||row.querySelector('summary')).focus();ibSized.observe($('#conversations'))}
// a narrower or wider page tries again from the start (not the bar: side by side, it has no box of its own)
const ibSized=new ResizeObserver(([e])=>{const w=e.contentRect.width;if(w!==ib.w){ib.w=w;ib.fold=0;ibBar()}});
// The menu by keyboard: arrows (on the pill too, which opens it), Home and End; Escape, Tab or a click outside closes it
// and Escape gives the pill its focus back. Opened, the picked view (or the first) has the focus. Before the list's own
// arrows (inbox-split.js, which loads after this part).
document.addEventListener('toggle',e=>{const d=e.target;if(d.matches?.('.ib-more')&&d.open)(d.querySelector('[aria-checked=true]')||d.querySelector('[role=menuitemradio]')).focus()},true);
addEventListener('keydown',e=>{const d=e.target.closest?.('.ib-more');if(!d)return;const k=e.key,s=d.firstChild;
 if(k==='Escape'||k==='Tab'){if(d.open){if(k==='Escape'){e.preventDefault();e.stopImmediatePropagation()}d.open=false;if(k==='Escape')s.focus()}return}
 const items=[...d.querySelectorAll('[role=menuitemradio]')],i=items.indexOf(e.target),to={ArrowDown:i+1,ArrowUp:i<0?-1:i-1,Home:0,End:-1}[k];
 if(to==null)return;e.preventDefault();e.stopImmediatePropagation();if(!d.open){d.open=true;if(k!=='ArrowUp')return}items.at(to%items.length).focus()},true);
// Inbox choices use the same Later picker and toast as To-dos.
const ibPost=(event,choice,more)=>sharePost('inbox_change',{event,choice,...more});
function ibButtons(id,status){const back=()=>ibButton(id,'reopen',status==='done'?'Reopen':'Unsnooze','M8 6H3v-5m0 5a9 9 0 1 1 0 12');return html`<span class="ib-actions">${status==='done'?back():html`${status==='snoozed'?back():ibButton(id,'snooze','Snooze','M12 6v6l4 2M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0')}${ibButton(id,'done','Mark done','m4 12 5 5L20 6')}`}</span>`}
function ibButton(id,choice,label,path){return html`<button type="button" aria-label="${t(label)}" title="${t(label)}" data-ib-act="${choice}" data-ib-id="${id}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="${path}"/></svg></button>`}
// Back from snooze and not opened yet: when it was snoozed, as Gmail's ("Snoozed 3 days ago"); its time is when it came back.
// A to-do under Later leaves its conversation where it is, the row says until when ("To-do snoozed until Mon 09:00")
function ibRowActions(r){return html`${r.snoozed_at?html`<small class="ib-event ib-back">${t('Snoozed {}',ago(r.snoozed_at))}</small>`:r.conversation_state==='snoozed'?html`<small class="ib-event">${t('Snoozed until {}',chatUntil(r.snoozed_until))}</small>`:r.conversation_state==='done'&&r.state!=='done'?html`<small class="ib-event">${t('Marked done')}</small>`:'todo_snoozed_until' in r?html`<small class="ib-event ib-todo-later">${r.todo_snoozed_until?t('To-do snoozed until {}',chatUntil(r.todo_snoozed_until)):t('To-do snoozed')}</small>`:''}${ibButtons(r.id,r.conversation_state)}`}
function ibHeader(d,id){const head=d.querySelector('.snooze-heading'),draw=r=>{if(!r)return;head.querySelector('.ib-actions')?.remove();(head.ibKebab?.parentElement===head?head.ibKebab:head.lastElementChild).before(htmlNodes(ibButtons(r.id,r.conversation_state)))};
 const row=pagers.get(ibKey())?.items.find(r=>r.id===id);if(row)draw(row);else request('api/inbox?event='+id).then(r=>{if(d.open)draw(r.row)}).catch(errCaught);
 d.addEventListener('close',()=>head.querySelector('.ib-actions')?.remove(),{once:true})}
// The Inbox actions may have drawn before the menu was ready.
function ibMenu(more){const head=more.parentElement;head.ibKebab=more;const actions=head.querySelector('.ib-actions');if(actions)more.before(actions)}
// Done, Snooze, Reopen and Undo load their code on the first press (inbox-save.js, part 'ibsave'); a swipe waits for it
const ibSave=(...a)=>lazyPart('ibsave').then(()=>ibSaveNow(...a),e=>toast(e.message,true));
const ibSnooze=(id,closed)=>lazyPart('ibsave').then(()=>ibSnoozeNow(id,closed),e=>{toast(e.message,true);closed?.()});
document.addEventListener('change',e=>{if(e.target.matches('#conversations .ib-channel'))ibPick('channel',e.target.value)});
document.addEventListener('click',e=>{const chip=e.target.closest('#conversations [data-ib-show]');for(const d of document.querySelectorAll('.ib-more[open]'))if(!d.contains(e.target)||chip)d.open=false;
 if(chip)ibPick('show',chip.dataset.ibShow);
 const b=e.target.closest('[data-ib-act]');if(!b)return;
 if(b.dataset.ibAct==='snooze')ibSnooze(+b.dataset.ibId);else ibSave(+b.dataset.ibId,b.dataset.ibAct)});
// Opening a row back from snooze reads it, on every device: no longer new, the Snoozed line gone, its place kept
// (on the way down, before the side-by-side list's own click handler stops it: this part loads first)
// (a swipe's release is no open: inbox-swipe.js skips that click)
addEventListener('click',e=>{const el=e.target.closest('#conversations .ib-new [data-ib-event]');if(!el||typeof ibSwipeSkip<'u'&&performance.now()-ibSwipeSkip<600)return;
 const id=+el.dataset.ibEvent,item=el.closest('.ib-new'),p=pagers.get(ibKey()),r=p?.items.find(x=>x.id===id);
 item.classList.remove('ib-new');item.querySelector('.ib-back')?.remove();if(r){delete r.snoozed_at;delete r.unread;p.html=html`${p.items.map(x=>p.row(x))}`}
 ibPost(id,'seen').catch(errCaught)},true);
// A finger swipes a row instead (inbox-swipe.js): pressing one no longer shows these buttons over its words.
