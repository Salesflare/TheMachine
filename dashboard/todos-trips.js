// A trip ahead, one quiet line over the to-dos (state.trips, trip_notes.ahead, config trip_line): from a week before it
// starts, or two when some of its nights have a stay and others don't, until it ends. Its words follow the days: its dates and the
// nights without a stay, tomorrow's or today's ride with its time and seat, a time a later mail changed. No to-do: it
// counts nowhere and never notifies, and it stays out of the row of extras (todos-extras.js), which would hide a flight
// tomorrow. The line opens the trip's page; × takes it away for this trip, on every device (trip_line_hide). With more
// than two trips the later ones fold. A lazy part (dashboard_parts.LAZY 'trips'), asked for by shell-render.js tripSlot.
const TRIP_ICON='<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="7.5" width="17" height="12" rx="2"/><path d="M9 7.5V5.5a1.5 1.5 0 0 1 1.5-1.5h3A1.5 1.5 0 0 1 15 5.5v2M8 7.5v12M16 7.5v12"/></svg>';
const TRIP_TO={flight:'Flight to {} (a trip)',train:'Train to {} (a trip)',bus:'Bus to {} (a trip)',boat:'Ferry to {} (a trip)'},TRIP_RIDE={flight:'Flight',train:'Train',bus:'Bus',boat:'Ferry'};
let tripAll=false;
const tripTime=at=>fmtHM(new Date(at)),tripStamp=at=>shortDay(at.slice(0,10))+' '+tripTime(at);
const tripRide=r=>r.to?t(TRIP_TO[r.type],r.to):t(TRIP_RIDE[r.type]);
// a booking's times are the clock on the ticket, read as this device's own
function tripSays(x){const now=new Date(),today=localDay(now),next=new Date(now);next.setDate(next.getDate()+1);const tomorrow=localDay(next),
  hm=today+'T'+String(now.getHours()).padStart(2,'0')+':'+String(now.getMinutes()).padStart(2,'0'),
  rides=x.rides.filter(r=>r.at>=hm),soon=rides.find(r=>r.at.slice(0,10)<=tomorrow),moved=rides.find(r=>r.was&&r!==soon),
  was=(r,when)=>r.was?t('{}, was {}',when,r.was.slice(0,10)===r.at.slice(0,10)?tripTime(r.was):tripStamp(r.was)):when;
 return [soon?was(soon,t(soon.at.slice(0,10)===today?'Today {}':'Tomorrow {}',tripTime(soon.at))):x.ends===x.starts?shortDay(x.starts):rangeText(shortDay(x.starts),shortDay(x.ends)),
  soon&&tripRide(soon),soon?.seat&&t('Seat {} (a trip)',soon.seat),moved&&t('{}: {}',tripRide(moved),was(moved,tripStamp(moved.at))),
  x.nights&&t(['{} night without a stay','{} nights without a stay'],x.nights)].filter(Boolean)}
// A day without school or an activity, from a school's or a club's mail (state.school, machine/app/school_days.py, config school_days): the same line,
// always Personal; it opens that mail
const SCHOOL_ICON='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5 2.5 9.5 12 14l9.5-4.5zM6.5 11.6V16c0 1.3 2.4 2.6 5.5 2.6s5.5-1.3 5.5-2.6v-4.4M21.5 9.5V15"/></svg>';
const lineOf=(x,icon,href,name,says,data='',close=html`data-trip-x="${x.id}"`)=>html`<div class="trip-line">${raw(icon)}<a href="${href}"${data}><b translate="no">${name}</b><span>${says.map((s,i)=>html`${i?' · ':''}<span>${s}</span>`)}</span></a><button type="button" class="setup-x" ${close} aria-label="${t('Close')}" title="${t('Close')}">${raw(SETUP_X)}</button></div>`;
const tripLine=x=>lineOf(x,TRIP_ICON,'#graph/'+encodeURIComponent(x.id),/\btrip$/i.test(x.name)?x.name:t('{} trip',x.name),tripSays(x));
const schoolLine=x=>lineOf(x,SCHOOL_ICON,'#',x.says,[x.when,x.who].filter(Boolean),html` data-school="${x.event_id}" data-title="${x.title}"`);
function tripLines(){const today=localDay(new Date()),here=x=>scopeFilter==='all'||(x.area==='personal')===(scopeFilter==='personal'),
  trips=(state.trips||[]).filter(x=>x.ends>=today&&here(x)),school=(state.school||[]).filter(x=>x.end>=today&&here(x)),
  all=[...trips.map(x=>[x.starts,tripLine,x]),...school.map(x=>[x.start,schoolLine,x])].sort((a,b)=>a[0]<b[0]?-1:a[0]>b[0]?1:0);
 if(!all.length)return '';const few=all.length>2&&!tripAll,shown=few?all.slice(0,1):all;
 return html`<div class="trip-lines">${shown.map(([,line,x])=>line(x))}${few?html`<button type="button" class="trip-more" data-trip-more>${school.length?t('{} more coming up',all.length-1):t(['{} more trip','{} more trips'],all.length-1)}</button>`:''}</div>`}
document.addEventListener('click',async e=>{const s=e.target.closest('[data-school]');if(s){e.preventDefault();msgOpen({id:Number(s.dataset.school),kind:'gmail.message',title:s.dataset.title});return}
 if(e.target.closest('[data-trip-more]')){tripAll=true;render();return}
 const id=e.target.closest('[data-trip-x]')?.dataset.tripX;if(!id)return;const had=[state.trips,state.school],keep=([trips,school])=>{state.trips=trips;state.school=school};keep(had.map(l=>(l||[]).filter(x=>x.id!==id)));render();
 try{const r=await sharePost('trip_line_hide',{id});keep([r.trips,r.school])}catch(err){errCaught(err);keep(had);toast(err.message,true)}render()});
