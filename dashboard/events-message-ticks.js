const tickSeen=new Map();
function msgTick({delivery,event_id:id,kind,from,pend,call,delivery_pic:pic}){
 const style=tickStyles.get(kind);
 if(!style||from!=='You'||pend||call)return '';
 const cached=tickSeen.get(id);
 return receiptArt(style,style!=='linkedin'&&tickRanks.indexOf(cached)>tickRanks.indexOf(delivery)?cached:delivery,{id,pic});
}
function readTicks(anchor,last,content,current){
 const marks=[...content.querySelectorAll('[data-delivery-id]')].filter(n=>n.dataset.deliveryId&&(n.dataset.delivery!=='read'||n.dataset.tickStyle==='linkedin')).slice(-150);
 return request(`api/originals?event=${anchor}&after=${last}`+(marks.length?'&receipts='+marks.map(n=>n.dataset.deliveryId):'')).then(({after,receipts})=>{
  if(current()&&receipts)for(const n of marks){const {deliveryId:id,delivery:before,tickStyle:style,tickPic:pic}=n.dataset,state=receipts[id];
   if(style==='linkedin'?state!==before:tickRanks.indexOf(state)>tickRanks.indexOf(before)){
    if(style!=='linkedin'){tickSeen.set(+id,state);if(tickSeen.size>512)tickSeen.delete(tickSeen.keys().next().value)}
    n.replaceWith(htmlNodes(receiptArt(style,state,{id,pic})))}}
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
