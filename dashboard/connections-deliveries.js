const deliveryTone=s=>({sent:'mint',delivered:'mint',queued:'lavender',pending:'lavender',grouped:'lavender',sending:'amber',uncertain:'amber',failed:'orange'}[s]||'muted');
// One delivery on Connections: what happened, to which to-do, when, and why it waits. Every status the deliveries table
// takes has a label (tests/test_delivery_labels.py); one without reads "Other", never its raw key. The to-do's title
// stays as written (translate="no"): a catalog entry like "Send {}" would otherwise translate its first word only.
const DELIVERY_LABEL={sent:'Sent',delivered:'Sent',queued:'Waiting to send',pending:'Waiting to send',grouped:'Grouped with others',sending:'Sending',uncertain:'Checking delivery',cancelled:'Canceled',previewed:'Preview, not sent',not_sent:'In the app only'};
const deliveryStatusLabel=s=>Object.prototype.hasOwnProperty.call(DELIVERY_LABEL,s)?DELIVERY_LABEL[s]:'Other';
const DELIVERY_ERROR={gateway_preflight_failed:'Couldn’t send yet. It retries.',delivery_not_admitted:'This send was held back. It retries.',delivery_outcome_unknown:'Not sure it arrived. Checking before it resends.',interrupted_delivery:'Send interrupted. Checking before it resends.',direct_outcome_unknown:'Not sure it arrived in Telegram, so it isn’t sent again.'};
const deliveryRow=d=>make('div',{},chipNode(deliveryStatusLabel(d.status),deliveryTone(d.status)),make('span',{class:'grow',translate:'no'},d.title||state.suggestions.find(s=>s.id===d.suggestion_id)?.title||d.suggestion_id),timeNode(d.updated_at),
 d.error?make('small',{class:'error'},DELIVERY_ERROR[d.error]||d.error):'',d.needs_edit?make('small',{},'Telegram update pending'):'');
// The status brings the newest ones, how many there are and where the older ones start (deliveries_next); Show more past
// those asks for them (api/deliveries). Every one seen stays, so one pushed out of the newest by a new one leaves no gap.
const deliveriesSeen=new Map();let deliveriesFrom,deliveriesBusy=false;
function deliveriesDraw(){for(const d of state.deliveries)deliveriesSeen.set(d.suggestion_id,d);
 const items=[...deliveriesSeen.values()].sort((a,b)=>String(b.updated_at).localeCompare(String(a.updated_at))),have=items.length,next=deliveriesFrom===undefined?state.deliveries_next:deliveriesFrom;
 items.length=Math.max(have,next?state.deliveries_count||0:0);
 $('#deliveries').replaceChildren(...clipNodes('deliveries',clipRows(items,deliveryRow),()=>[make('div',{class:'muted'},'No deliveries yet.')]).filter(Boolean));
 if(next&&(listShown.deliveries||0)>have)deliveriesOlder(next,have)}
async function deliveriesOlder(next,have){if(deliveriesBusy)return;deliveriesBusy=true;
 try{const r=await request('api/deliveries?cursor='+encodeURIComponent(next));for(const d of r.deliveries)if(!deliveriesSeen.has(d.suggestion_id))deliveriesSeen.set(d.suggestion_id,d);deliveriesFrom=r.deliveries_next}
 catch(e){listShown.deliveries=have;toast(e.message,true)}finally{deliveriesBusy=false}
 if(!$('#health').hidden)deliveriesDraw()}
