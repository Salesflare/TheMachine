// Reserve the check mark's space so a receipt can appear without moving the time.
document.head.append(make('style',{},`
[data-delivery-id]{display:inline-block;width:15px;height:10px;margin-inline-start:4px;vertical-align:-1.75px}
.msg-tick[data-delivery=read]{color:#12689e}
[data-theme=dark] .msg-tick[data-delivery=read]{color:#53bdeb}
`));
const tickRanks=['sent','delivered','read'],tickSeen=new Map();
function msgTick({delivery,event_id:id,kind,from,pend,call}){
 const rank=Math.max(tickRanks.indexOf(delivery),tickSeen.get(id)??-1);
 if(rank<0)return kind==='WhatsApp'&&from==='You'&&!pend&&!call?html`<span data-delivery-id="${id||''}"></span>`:'';
 if(id){tickSeen.set(id,rank);if(tickSeen.size>512)tickSeen.delete(tickSeen.keys().next().value)}
 const name=[t('Sent'),t('Delivered'),t('Read')][rank];
 return html`<svg class="msg-tick" data-delivery="${tickRanks[rank]}" data-delivery-id="${id||''}" viewBox="0 0 15 10" role="img" aria-label="${name}"><title>${name}</title><path fill="none" stroke="currentColor" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round" d="m${rank?1.1:2.5} 5.1 2.5 2.5 5.7-6${rank?'M6.3 6.8l.8.8 5.7-6':''}"/></svg>`;
}
function readTicks(anchor,last,content,current){
 const marks=[...content.querySelectorAll('[data-delivery-id]:not([data-delivery=read])')].filter(n=>n.dataset.deliveryId).slice(-150);
 return request(`api/originals?event=${anchor}&after=${last}`+(marks.length?'&receipts='+marks.map(n=>n.dataset.deliveryId):'')).then(({after,receipts})=>{
  if(current())for(const n of marks){const id=n.dataset.deliveryId,state=receipts?.[id];
   if(tickRanks.indexOf(state)>tickRanks.indexOf(n.dataset.delivery))n.replaceWith(htmlNodes(msgTick({delivery:state,event_id:+id})))}
  return after});
}
function replyRows(box,items){const rows=new Map(),live=[],used=new Set();
 for(const o of [...items,...box.echoes?.values()||[]]){
  const id=o.event_id;
  if(id==null)live.push(o);else if(!box.replaced?.has(id)&&(!o.send_local||!rows.has(id)))rows.set(id,o)
 }
 // Only a confirmed send can match, and a stored message can cover only one optimistic bubble.
 box.shown=(box.pend||[]).filter(p=>{
  if(p.pend)return true;if(rows.has(p.copy)){used.add(p.copy);return false}
  const o=[...rows.values()].find(o=>!used.has(o.event_id)&&(o.send_refs||[o.send_ref]).some(r=>p.refs?.includes(r)));
  if(!o)return true;used.add(o.event_id);return false
 });
 return [...live,...rows.values()].sort((a,b)=>Date.parse(a.occurred_at)-Date.parse(b.occurred_at)).concat(box.shown)
}
