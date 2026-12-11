// Only a confirmed WhatsApp send carries a delivery state. Update its mark in
// place on the existing conversation refresh, leaving bubbles and scroll alone.
const convoDay=at=>{const d=new Date(at),n=Math.round((new Date().setHours(0,0,0,0)-d.setHours(0,0,0,0))/864e5);
 return!n?t('Today'):n===1?t('Yesterday'):localeDate(d,DL,{weekday:'long',day:'numeric',month:'long',...(d.getFullYear()!==new Date().getFullYear()?{year:'numeric'}:{})})};
document.head.append(make('style',{},`
.msg-tick{width:15px;height:10px;margin-inline-start:4px;vertical-align:-1.75px}
.msg-tick[data-delivery=read]{color:#12689e}
[data-theme=dark] .msg-tick[data-delivery=read]{color:#53bdeb}
`));
const tickRanks=['sent','delivered','read'],tickSeen=new Map();
function msgTick({delivery:state,event_id:id}){
 let rank=tickRanks.indexOf(state);if(rank<0)return '';
 if(id&&rank<(tickSeen.get(id)??0)){rank=tickSeen.get(id);state=tickRanks[rank]}
 else if(id&&rank){tickSeen.set(id,rank);if(tickSeen.size>512)tickSeen.delete(tickSeen.keys().next().value)}
 const name=[t('Sent'),t('Delivered'),t('Read')][rank];
 return html`<svg class="msg-tick" data-delivery="${state}" data-delivery-id="${id||''}" viewBox="0 0 15 10" role="img" aria-label="${name}"><title>${name}</title><path fill="none" stroke="currentColor" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round" d="${rank?'m1.1 5.1 2.5 2.5 5.7-6M6.3 6.8l.8.8 5.7-6':'m2.5 5.1 2.5 2.5 5.7-6'}"/></svg>`;
}
function readTicks(anchor,last,content,current){
 const marks=[...content.querySelectorAll('.msg-tick[data-delivery-id]:not([data-delivery=read])')].filter(n=>n.dataset.deliveryId).slice(-150);
 return request(`api/originals?event=${anchor}&after=${last}`+(marks.length?'&receipts='+marks.map(n=>n.dataset.deliveryId):'')).then(({after,receipts})=>{
  if(current())for(const n of marks){const id=n.dataset.deliveryId,state=receipts?.[id];
   if(tickRanks.indexOf(state)>tickRanks.indexOf(n.dataset.delivery))n.replaceWith(htmlNodes(msgTick({delivery:state,event_id:+id})))}
  return after});
}
// A send shown before its stored copy comes into the thread. Match the service's
// reference, never the text or time, so repeated messages stay distinct.
function mergeTickSends(box,rows){
 if(!box?.pend?.length)return false;
 const keep=box.pend.filter(p=>!p.send_ref||!rows.some(o=>o.event_id&&o.send_ref===p.send_ref));
 return keep.length!==box.pend.length&&(box.pend=keep,true);
}
function tickSent(p,r,s,box){
 if(s.kind!=='whatsapp')return;
 p.delivery='sent';p.send_ref=r.send_ref;mergeTickSends(box,box?.mails);
}
function appendReplyChat(box,content,added,rows){
 // Slack channels redraw to keep Reply in thread and match synced posts.
 added.push(...rows);if(box.mix||mergeTickSends(box,rows))return box.rd();
 box.mails.push(...rows);appendChat(content.firstElementChild,rows);
}
