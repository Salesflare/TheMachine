// A lazy part (dashboard_parts.LAZY 'ibsave'): what an Inbox press does, loaded on the first Done, Snooze, Reopen or
// swipe (ibSave and ibSnooze in inbox-actions.js), not with the list.
// Done, Snooze, Reopen: the row leaves at once and the rest stays while the list refreshes in place (ibFreshNow),
// however slow the Machine; Undo puts it back. All keeps every row.
function ibTake(id){const p=pagers.get(ibKey()),i=p?p.items.findIndex(r=>r.id===id):-1;if(self.ibSearching?.()||ib.show==='all'||i<0)return null;
 const [row]=p.items.splice(i,1),el=$('#ib-list [data-pager]');el?.querySelector(`.pager-rows [data-ib-event="${id}"]`)?.closest(IB_IN.item)?.remove();
 if(el?._pager===p)pagerFootPaint(el,p);return {p,i,row}}
function ibGive(g){const el=$('#ib-list [data-pager]'),rows=el?.querySelector('.pager-rows');
 if(!g||el?._pager!==g.p||!rows||g.p.items.some(r=>r.id===g.row.id))return;
 g.p.items.splice(g.i,0,g.row);g.p.html=html`${g.p.items.map(x=>g.p.row(x))}`;setHTML(rows,g.p.html);pagerFootPaint(el,g.p)}
// The conversations being saved, each with its row taken off the list (null: it stays there): one press at a time for
// each, and a list that loads meanwhile leaves those rows out (ibFresh)
var ibBusy={};
async function ibSaveNow(id,choice,more,d,taken){if(id in ibBusy)return;const gone=ibBusy[id]=choice==='undo'?null:ibTake(id);
 try{const r=await ibPost(id,choice,more);d?.close();const opened=['#send-dialog','#email-dialog'].find(x=>$(x).open&&$(x).querySelector(`[data-ib-id="${id}"]`));if(opened)$(opened).close();
  ibGive(taken);self.ibSearchChanged?.(id,r);lazyRun('ibfresh',()=>ibFreshNow());refresh().catch(errCaught);
  if(r.undo){const back=r.until&&r.linked?remindBack(r.until):null;
   toastAct(back?.line||t(r.until?'Snoozed it':'Marked done'),back?.act,'inbox');
   const undo=$('#toast [data-unsnooze]');delete undo.dataset.unsnooze;undo.onclick=()=>ibSaveNow(id,'undo',{undo:r.undo},null,gone)}
  else toast(t(r.status==='snoozed'?'Snoozed it':'Back on the list.'))}
 catch(e){errCaught(e);ibGive(gone);if(d?.open)$('#snooze-error').textContent=e.message;else toast(e.message,true)}finally{delete ibBusy[id]}}
// the snooze dialog's code is its own part (dashboard_parts.py 'snooze'): loaded on the first press. closed: called
// once the picker is gone, picked or not (a swiped row comes back unless it was snoozed), or didn't open
function ibSnoozeNow(id,closed){lazyRun('snooze',async()=>{const d=$('#snooze-dialog'),quick=$('.snooze-presets'),was=[...quick.childNodes];if(d.open)return closed?.();let on=true;try{
 setHTML(quick,html`<p class="muted" role="status">${t('Loading…')}</p>`);
 snoozePick=pick=>{try{const at=pick?!pick.includes('T')?null:pick:snoozeAt();if(at||pick)ibSaveNow(id,'snooze',at?{snoozed_until:at}:{snooze_option:pick},d)}catch(e){$('#snooze-error').textContent=e.message}};
 d.addEventListener('close',()=>{on=false;snoozePick=null;quick.replaceChildren(...was);closed?.()},{once:true});snoozeShow(null,false);  // open at once, its times when they are in
 const r=await ibPost(id,'times');if(!on)return;setHTML(quick,html`${r.choices.map(([o,label])=>html`<button type="button" data-snooze="${o}">${label}</button>`)}`);
 if(!$('#snooze-quick').hidden)snoozeShow(r.until,false)
 }catch(e){errCaught(e);if(on){quick.replaceChildren();$('#snooze-error').textContent=e.message}}})}
