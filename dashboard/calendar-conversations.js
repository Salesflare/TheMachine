// A lazy part (dashboard_parts.LAZY 'calconv'): the recordings that are on no meeting (api/calendar's talks,
// machine/meetings/conversations.py), in the Calendar and in the viewer they open in. Loaded with the first one there is.
// They are no items of the Calendar (calItems): no count, no "Next", no room taken from an appointment.
const CAL_TALKS=3,calTalkOpen=new Set();  // more than three on a day are one line, which opens
const calTalksOn=k=>calTalks.filter(x=>x.day===k).sort((a,b)=>Date.parse(a.start)-Date.parse(b.start));
const calTalkCount=n=>t(['{} conversation (a recording)','{} conversations (a recording)'],n);
const calTalkRow=x=>html`<button type="button" class="cal-talk" data-cal-talk="${x.id}" data-title="${x.title}"><span>${humanHM(new Date(x.start))}</span><i></i><span translate="no">${x.title}</span></button>`;
// The agenda's day: each at its time between the rows; a fold stands under them
function calTalkRows(k,list){const all=calTalksOn(k),rows=list.map(calRow);
 if(all.length>CAL_TALKS)return rows.join('')+html`<button type="button" class="cal-talk" data-cal-talks="${k}" aria-expanded="${calTalkOpen.has(k)}"><span></span><i></i><span>${calTalkCount(all.length)}</span></button>${calTalkOpen.has(k)?all.map(calTalkRow):''}`;
 for(const x of all.reverse()){const i=list.findIndex(it=>!it.allDay&&it.at>Date.parse(x.start));rows.splice(i<0?list.length:i,0,calTalkRow(x))}
 return rows.join('')}
// The week's grid: a line of its own height where no block is, at its time or as soon after it as there is room (else
// before it); it says its time, so a moved one still reads right
function calTalkLines(k,lay){const H=16*60/CAL_HOUR,all=calTalksOn(k),taken=[...lay.shown.map(x=>[x.s,x.ve]),...lay.more.map(x=>[x.s,x.s+H])];
 const spot=s=>{const ends=taken.map(x=>x[1]),free=at=>at>=0&&at+H<=1440&&!taken.some(([a,b])=>at<b&&at+H>a),
   at=[s,...ends.filter(e=>e>s).sort((a,b)=>a-b),...taken.map(x=>x[0]-H).filter(e=>e<s).sort((a,b)=>b-a)].find(free);if(at!=null)taken.push([at,at+H]);return at};
 const line=(x,attrs,text)=>{const at=spot(Math.min(calMins(x.start,k),1440-H));return at==null?'':html`<button type="button" class="cal-tg-talk" ${attrs} title="${text}" style="top:${at*CAL_HOUR/60}px">${text}</button>`};
 if(all.length>CAL_TALKS)return ''+line(all[0],html`data-cal-open="${k}" data-cal-unfold`,calTalkCount(all.length));
 return all.map(x=>line(x,html`data-cal-talk="${x.id}" data-title="${x.title}" translate="no"`,humanHM(new Date(x.start))+' '+x.title)).join('')}
$('#calendar').addEventListener('click',e=>{const b=e.target.closest('[data-cal-talk],[data-cal-talks],[data-cal-unfold]'),d=b?.dataset;if(!b)return;
 if(d.calTalk)openEvent(d.calTalk,d.title);
 else if(d.calOpen)calTalkOpen.add(d.calOpen);  // the Calendar's own press goes on to the day
 else{if(!calTalkOpen.delete(d.calTalks))calTalkOpen.add(d.calTalks);calRender()}},true);
// Delete in the viewer's ⋮: its notes and transcript together
function calTalkMenu(d,event){const menu=d.querySelector('.reply-menu');if(!d.open||!menu||menu.querySelector('[data-talk-delete]'))return;
 const b=replyMenuButton(t('Delete'),html`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M6.5 7l1 13h9l1-13M9.5 7V4h5v3"/></svg>`);b.dataset.talkDelete='';menu.append(b);
 b.onclick=async()=>{if(!confirm(t('Delete this conversation with its notes and transcript?')))return;
  try{const {deleted}=await sharePost('conversation_delete',{event_id:event});for(const id of deleted)originals.delete('event='+id);
   if(d.open)d.close();toast(t('Deleted'));if(lazyIn('calendar')&&calWeeks.size)await calAgain()}catch(e){toast(e.message,true)}}}
