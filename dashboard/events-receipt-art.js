// The viewer and Inbox use the same channel's evidence and the same mark.
const tickStyles=new Map(Object.entries(SOURCE_KINDS.kinds).filter(([,r])=>r.receipts).flatMap(([k,r])=>[[k,k.split('.')[0]],[r.name,k.split('.')[0]]]));
const tickRanks=['sent','delivered','read'];
const ibReceipt=r=>r.delivery?receiptArt(tickStyles.get(r.kind),r.delivery,{pic:r.delivery_pic,preview:true}):'';
function receiptArt(style,delivery,{id='',pic='',preview=false}={}){
 const rank=tickRanks.indexOf(delivery),attrs=preview?'':html` data-delivery-id="${id}" data-tick-style="${style}"${pic?html` data-tick-pic="${pic}"`:''}`;
 if(rank<0)return preview?'':html`<span${attrs}></span>`;
 const name=style==='linkedin'&&rank===2?t('Seen'):[t('Sent'),t('Delivered'),t('Read')][rank];
 if(style==='linkedin')return rank===2?html`<span class="msg-seen"${attrs} data-delivery="read" role="img" aria-label="${name}" title="${name}">${personPic({profile:{photo:pic}})}</span>`:
  html`<span class="msg-sent"${attrs} data-delivery="sent">${name}</span>`;
 const signal=style==='signal',count=rank?2:1;
 return html`<svg class="msg-tick ${style}" data-delivery="${delivery}"${attrs} viewBox="0 0 15 10" role="img" aria-label="${name}"><title>${name}</title>${signal?
  Array.from({length:count},(_,i)=>{const x=count===1?7.5:4.4+6.2*i;return html`<circle cx="${x}" cy="5" r="3.9" fill="${rank===2?'currentColor':'var(--tick-back)'}" stroke="currentColor" stroke-width=".8"/><path d="M${x-1.65} 5l1 1.1 2.25-2.4" stroke="${rank===2?'var(--tick-back)':'currentColor'}" stroke-width=".8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`}):
  html`<path fill="none" stroke="currentColor" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round" d="m${rank?1.1:2.5} 5.1 2.5 2.5 5.7-6${rank?(style==='telegram'?'M6.7 6.55l.96 1.05 5.7-6':'M6.3 6.8l.8.8 5.7-6'):''}"/>`}</svg>`;
}
