// Every view is a chip in one row that scrolls sideways (a mouse wheel too) when it doesn't fit.
const IB_SHOW=[['inbox','Inbox'],['me','To do'],['them','Waiting'],['snoozed','Snoozed'],['done','Done'],['all','All']];
function ibBar(){const chip=([id,label])=>html`<button type="button" data-ib-show="${id}" aria-pressed="${ib.show===id}">${t(label)}${['me','them','snoozed'].includes(id)?html` <small data-ib-count="${id}">${ib.counts?.[id]??''}</small>`:''}</button>`;
 $('#conversations').classList.add('ib-action-list');setHTML($('#ib-bar'),html`<div class="scope-filter" role="group" aria-label="${t('Show')}">${IB_SHOW.map(chip)}</div>${ib.channels.length>1?html`<select class="ib-channel" aria-label="${t('Channel')}"><option value="">${t('All channels')}</option>${ib.channels.map(([v,name])=>html`<option value="${v}"${ib.channel===v?html` selected`:''}>${name}</option>`)}</select>`:''}`);
 const row=$('#ib-bar .scope-filter');row.onscroll=()=>ibViews();
 row.addEventListener('wheel',e=>{const was=row.scrollLeft;if(!e.deltaX&&!e.ctrlKey)row.scrollLeft+=e.deltaY;if(row.scrollLeft!==was)e.preventDefault()},{passive:false});
 // the row or a chip changing size (the wide layout, a font, a count) redraws the fades; observing draws them first
 ibSized.disconnect();for(const e of [row,...row.children])ibSized.observe(e)}
const ibSized=new ResizeObserver(()=>ibViews(1));
// The picked view in sight, and a fade on the edge that hides more.
function ibViews(reveal){const row=$('#ib-bar .scope-filter'),on=row?.querySelector('[aria-pressed=true]');if(!on)return;
 if(reveal){const r=row.getBoundingClientRect(),c=on.getBoundingClientRect();row.scrollLeft+=Math.min(0,c.left-r.left-24)||Math.max(0,c.right-r.right+24)}
 const x=row.scrollLeft,k=row.classList;k.toggle('ib-fade-s',x>1);k.toggle('ib-fade-e',x<row.scrollWidth-row.clientWidth-1)}
// Inbox choices use the same Later picker and toast as To-dos.
const ibPost=(event,choice,more)=>sharePost('inbox_change',{event,choice,...more});
function ibButtons(id,status){const back=()=>ibButton(id,'reopen',status==='done'?'Reopen':'Unsnooze','M8 6H3v-5m0 5a9 9 0 1 1 0 12');return html`<span class="ib-actions">${status==='done'?back():html`${status==='snoozed'?back():ibButton(id,'snooze','Snooze','M12 6v6l4 2M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0')}${ibButton(id,'done','Mark done','m4 12 5 5L20 6')}`}</span>`}
function ibButton(id,choice,label,path){return html`<button type="button" aria-label="${t(label)}" title="${t(label)}" data-ib-act="${choice}" data-ib-id="${id}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="${path}"/></svg></button>`}
// Back from snooze and not opened yet: when it was snoozed, as Gmail's ("Snoozed 3 days ago"); its time is when it came back
function ibRowActions(r){return html`${r.snoozed_at?html`<small class="ib-event ib-back">${t('Snoozed {}',ago(r.snoozed_at))}</small>`:r.conversation_state==='snoozed'?html`<small class="ib-event">${t('Snoozed until {}',chatUntil(r.snoozed_until))}</small>`:r.conversation_state==='done'&&r.state!=='done'?html`<small class="ib-event">${t('Marked done')}</small>`:''}${ibButtons(r.id,r.conversation_state)}`}
function ibHeader(d,id){const head=d.querySelector('.snooze-heading'),draw=r=>{if(!r)return;head.querySelector('.ib-actions')?.remove();(head.ibKebab?.parentElement===head?head.ibKebab:head.lastElementChild).before(htmlNodes(ibButtons(r.id,r.conversation_state)))};
 const row=pagers.get(ibKey())?.items.find(r=>r.id===id);if(row)draw(row);else request('api/inbox?event='+id).then(r=>{if(d.open)draw(r.row)}).catch(errCaught);
 d.addEventListener('close',()=>head.querySelector('.ib-actions')?.remove(),{once:true})}
// The Inbox actions may have drawn before the menu was ready.
function ibMenu(more){const head=more.parentElement;head.ibKebab=more;const actions=head.querySelector('.ib-actions');if(actions)more.before(actions)}
// Done, Snooze, Reopen: the row leaves at once and the rest stays while the list refreshes in place (ibFreshNow),
// however slow the Machine; Undo puts it back. All keeps every row.
function ibTake(id){const p=pagers.get(ibKey()),i=p?p.items.findIndex(r=>r.id===id):-1;if(ib.show==='all'||i<0)return null;
 const [row]=p.items.splice(i,1),el=$('#ib-list [data-pager]');el?.querySelector(`.pager-rows [data-ib-event="${id}"]`)?.closest(IB_IN.item)?.remove();
 if(el?._pager===p)pagerFootPaint(el,p);return {p,i,row}}
function ibGive(g){const el=$('#ib-list [data-pager]'),rows=el?.querySelector('.pager-rows');
 if(!g||el?._pager!==g.p||!rows||g.p.items.some(r=>r.id===g.row.id))return;
 g.p.items.splice(g.i,0,g.row);g.p.html=html`${g.p.items.map(x=>g.p.row(x))}`;setHTML(rows,g.p.html);pagerFootPaint(el,g.p)}
let ibActBusy=false;
async function ibSave(id,choice,more,d,taken){if(ibActBusy)return;ibActBusy=true;const gone=choice==='undo'?null:ibTake(id);
 try{const r=await ibPost(id,choice,more);d?.close();const opened=['#send-dialog','#email-dialog'].find(x=>$(x).open&&$(x).querySelector(`[data-ib-id="${id}"]`));if(opened)$(opened).close();
  ibGive(taken);lazyRun('ibfresh',ibFreshNow);refresh().catch(errCaught);
  if(r.undo){const back=r.until&&r.linked?remindBack(r.until):null;
   toastAct(back?.line||t(r.until?'Snoozed it':'Marked done'),back?.act,'inbox');
   const undo=$('#toast [data-unsnooze]');delete undo.dataset.unsnooze;undo.onclick=()=>ibSave(id,'undo',{undo:r.undo},null,gone)}
  else toast(t(r.status==='snoozed'?'Snoozed it':'Back on the list.'))}
 catch(e){errCaught(e);ibGive(gone);if(d?.open)$('#snooze-error').textContent=e.message;else toast(e.message,true)}finally{ibActBusy=false}}
// the snooze dialog's code is its own part (dashboard_parts.py 'snooze'): loaded on the first press. closed: called
// once the picker is gone, picked or not (a swiped row comes back unless it was snoozed), or didn't open
function ibSnooze(id,closed){lazyRun('snooze',async()=>{const d=$('#snooze-dialog'),quick=$('.snooze-presets'),was=[...quick.childNodes];try{
 const r=await ibPost(id,'times');if(d.open)return closed?.();setHTML(quick,html`${r.choices.map(([o,label])=>html`<button type="button" data-snooze="${o}">${label}</button>`)}`);
 snoozePick=pick=>{try{const at=pick?!pick.includes('T')?null:pick:snoozeAt();if(at||pick)ibSave(id,'snooze',at?{snoozed_until:at}:{snooze_option:pick},d)}catch(e){$('#snooze-error').textContent=e.message}};
 d.addEventListener('close',()=>{snoozePick=null;quick.replaceChildren(...was);closed?.()},{once:true});snoozeShow(r.until,false)
 }catch(e){errCaught(e);toast(e.message,true);closed?.()}})}
document.addEventListener('change',e=>{if(e.target.matches('#conversations .ib-channel'))ibPick('channel',e.target.value)});
document.addEventListener('click',e=>{const chip=e.target.closest('#conversations [data-ib-show]');
 if(chip)ibPick('show',chip.dataset.ibShow);
 const b=e.target.closest('[data-ib-act]');if(!b)return;
 if(b.dataset.ibAct==='snooze')ibSnooze(+b.dataset.ibId);else ibSave(+b.dataset.ibId,b.dataset.ibAct)});
// Opening a row back from snooze reads it, on every device: no longer new, the Snoozed line gone, its place kept
// (on the way down, before the side-by-side list's own click handler stops it: this part loads first)
// (a swipe's release is no open: inbox-swipe.js skips that click)
addEventListener('click',e=>{const el=e.target.closest('#conversations .ib-new [data-ib-event]');if(!el||typeof ibSwipeSkip<'u'&&performance.now()-ibSwipeSkip<600)return;
 const id=+el.dataset.ibEvent,item=el.closest('.ib-new'),p=pagers.get(ibKey()),r=p?.items.find(x=>x.id===id);
 item.classList.remove('ib-new');item.querySelector('.ib-back')?.remove();if(r){delete r.snoozed_at;p.html=html`${p.items.map(x=>p.row(x))}`}
 ibPost(id,'seen').catch(errCaught)},true);
// A finger swipes a row instead (inbox-swipe.js): pressing one no longer shows these buttons over its words.
