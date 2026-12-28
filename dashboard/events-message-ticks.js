const tickSeen=new Map();
function msgTick({delivery,event_id:id,kind,from,pend,call,delivery_pic:pic}){
 const style=tickStyles.get(kind);
 if(!style||from!=='You'||pend||call)return '';
 const cached=tickSeen.get(id);
 return receiptArt(style,style!=='linkedin'&&tickRanks.indexOf(cached)>tickRanks.indexOf(delivery)?cached:delivery,{id,pic});
}
function threadUpdates(key,content,current,update){let opened=false;
 return (anchor,last)=>{
  const c=around.get(key),marks=[...content.querySelectorAll('[data-delivery-id]')].filter(n=>n.dataset.deliveryId&&(n.dataset.delivery!=='read'||n.dataset.tickStyle==='linkedin')).slice(-150);
  return request(`api/originals?event=${anchor}&after=${last}`+(!opened&&c?.phone?'&phone_open=1':'')+(marks.length?'&receipts='+marks.map(n=>n.dataset.deliveryId):'')).then(r=>{
   if(!current())return;
   if(r.receipts)for(const n of marks){const {deliveryId:id,delivery:before,tickStyle:style,tickPic:pic}=n.dataset,state=r.receipts[id];
    if(style==='linkedin'?state!==before:tickRanks.indexOf(state)>tickRanks.indexOf(before)){
     if(style!=='linkedin'){tickSeen.set(+id,state);if(tickSeen.size>512)tickSeen.delete(tickSeen.keys().next().value)}
     n.replaceWith(htmlNodes(receiptArt(style,state,{id,pic})))}}
   opened=true;update(phoneArrivals(c,r))});
 }
}
function phoneArrivals(c,r){const {after=[],phone,phone_matches}=r;
 const changed=phone&&c&&JSON.stringify([phone,phone_matches])!==JSON.stringify([c.phone,c.phone_matches]);
 const seen=id=>c?.phone?.some(o=>o.phone===id||o.phone_match?.includes(id));
 const threads=c&&r.threads&&slackMerge(c,r.threads);
 const added=after.some(o=>!(phone_matches?.[o.event_id]||[]).some(seen))||phone?.some(o=>!seen(o.phone));
 if(phone&&c)Object.assign(c,{phone,phone_matches});
 for(const o of after)o.phone_match=phone_matches?.[o.event_id];
 return {after,changed:changed||threads,added}
}
function replyRows(box,items){const rows=new Map(),live=[],used=new Set();
 if(!box.pend)replyPending(box,sendDraft);
 for(const o of [...items,...box.echoes?.values()||[]]){
  const id=o.event_id;
  if(id==null)live.push(o);else if(!box.replaced?.has(id)&&(!o.send_local||!rows.has(id)))rows.set(id,o)
 }
 // One that went in a Slack thread that isn't in view isn't shown apart from it
 const own=new Set(items.map(o=>o.event_id)),here=ts=>!ts||items.some(o=>o.slack_ts===ts||o.slack_thread===ts);
 // Only a confirmed send can match, and a stored message can cover only one optimistic bubble.
 box.shown=(box.pend||[]).filter(p=>{
  if(p.pend)return true;if(rows.has(p.copy)){used.add(p.copy);return false}
  const o=[...rows.values()].find(o=>!used.has(o.event_id)&&(o.send_refs||[o.send_ref]).some(r=>p.refs?.includes(r)));
  if(!o)return here(p.slack_thread);used.add(o.event_id);return false
 });
 return [...live,...[...rows.values()].filter(o=>own.has(o.event_id)||here(o.slack_thread))].sort((a,b)=>Date.parse(a.occurred_at)-Date.parse(b.occurred_at)).concat(box.shown)
}
function replySentMark(box){replySendMarks(box,p=>replyGo(p,sendDraft,box),(why,redraw)=>{
 $('#send-error').textContent=why;if(redraw)box.rd()
})}
