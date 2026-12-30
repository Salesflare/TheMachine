// A lazy part (dashboard_parts.LAZY 'caledit'): a prepared calendar change, ready to edit in the send dialog as an email is
// (todos-send.js editSend). What the form shows is what the press adds or saves: only what was changed goes to the Machine first
// (revise_draft, machine/sending/calendar_writes.py revise), which gives the step a new revision, so a tab with the old one can't add it.
// Dates and times are on the owner's own clock (Settings), as the to-do shows them, wherever this device is.
let cse=null,cseCals=null;
const cseBox=()=>$('#send-event'),cseEl=k=>cseBox().querySelector(`[data-ev="${k}"]`);
const cseLocal=v=>{if(/^\d{4}-\d\d-\d\d$/.test(v))return [v,''];const p=Object.fromEntries(new Intl.DateTimeFormat('en-GB',{timeZone:state?.hours?.timezone||undefined,year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).formatToParts(new Date(v)).map(x=>[x.type,x.value]));
 return [`${p.year}-${p.month}-${p.day}`,`${p.hour}:${p.minute}`]};
// Whether this one opens as a form: not a delete, one whose time was never kept, or the guest list of an event others are on
const cseCan=a=>a.op!=='delete'&&!!(a.start?a.end:a.was?.end)&&!a.was?.guests?.length;
const cseMinutes=(day,at)=>Date.parse(day+'T'+at+'Z')/6e4,cseAt=m=>new Date(m*6e4).toISOString().slice(0,16).split('T');
function cseOpen(a,back){const at=a.start?a:a.was,[date,start]=cseLocal(at.start),[until,end]=cseLocal(at.end);
 cse={a,back,guests:[...(a.guests||[])],long:at.all_day?60:cseMinutes(until,end)-cseMinutes(date,start)};
 const field=(k,label,input)=>html`<label data-ev-field="${k}">${t(label)}${input}</label>`,text=(k,label,v,max,ph)=>field(k,label,html`<input data-ev="${k}" value="${v||''}" maxlength="${max}" autocomplete="off" placeholder="${ph||''}">`);
 const box=make('div',{id:'send-event',class:'cse-box'});$('#send-editor').append(box);$('#send-body-label').hidden=$('#send-rich').hidden=true;
 setHTML(box,html`${a.op==='create'?field('calendar','Calendar',html`<select data-ev="calendar"></select>`):''}${text('title','What',a.title,200)}
<label class="ev-check"><input type="checkbox" data-ev="all_day" ${at.all_day?html`checked`:''}> ${t('All day')}</label>
<div class="ev-row">${field('date','Date',html`<input type="date" data-ev="date" value="${date}">`)}${field('start','Start',html`<input type="time" data-ev="start" step="300" value="${start}">`)}${field('until','End date',html`<input type="date" data-ev="until" value="${until}">`)}${field('end','End',html`<input type="time" data-ev="end" step="300" value="${end}">`)}</div>
${text('location','Where',a.location,300,a.op==='create'?'':t(a.changed?.includes('location')?'Removed':'As it is now'))}
${a.notes?field('notes','Notes',html`<textarea data-ev="notes" maxlength="2000" rows="3">${a.notes}</textarea>`):''}
${a.guests?.length?html`<div class="ev-guests" role="group" aria-label="${t('Invites')}"><span>${t('Invites')}</span><div></div></div>`:''}`);
 if(a.op==='create')cseCalendars();cseGuests();cseDay(false);$('#send-editor').hidden=false;$('#send-preview').hidden=true;cse.base=cseVals();
 lazyRun('kept',()=>keptOpen())}
// Which of the owner's calendars: those that may be written to (api/calendar), and only their own for an event with guests
function cseCalendars(){const {a}=cse,sel=cseEl('calendar'),now=a.google_calendar||a.account_id;
 const draw=()=>{const at=sel.value||now,list=(cseCals||[]).filter(c=>c.id!==now&&(c.invite||!cse.guests.length));
  setHTML(sel,html`<option value="${now}">${a.calendar_name}</option>${list.map(c=>html`<option value="${c.id}">${c.name}</option>`)}`);sel.value=[now,...list.map(c=>c.id)].includes(at)?at:now;sel.disabled=!list.length};
 cse.draw=draw;draw();if(cseCals)return;const at=new Date(),mine=cse;
 request('api/calendar?from='+encodeURIComponent(at.toISOString())+'&to='+encodeURIComponent(new Date(+at+6e4).toISOString())).then(r=>{if(r?.calendars?.length)cseCals=r.calendars;if(cse===mine&&cseBox()){draw();if(mine.want)cseEl('calendar').value=mine.want}}).catch(errCaught)}
function cseGuests(){const {a,guests}=cse,box=cseBox().querySelector('.ev-guests');
 if(box){box.hidden=!guests.length;setHTML(box.lastElementChild,html`${guests.map(g=>html`<span class="ev-guest"><span>${a.guest_names?.[g]?a.guest_names[g]+' <'+g+'>':g}</span><button type="button" data-ev-guest="${g}" aria-label="${t('Don’t invite {}',a.guest_names?.[g]||g)}">×</button></span>`)}`)}
 cse.draw?.();cseHead()}
// Its title and button say what the press does with the form as it is
function cseHead(){const {a,back,guests}=cse,now={...a,guests},sel=cseEl('calendar');
 $('#send-title').textContent=a.op==='create'?t('Add to {}?',sel.selectedOptions[0].textContent):t('Change this event?');
 $('#send-confirm').textContent=back?t('Save'):guests.length?sendLabel(now):t(a.op==='create'?'Add':'Save');
 sendFine([calMails(now)||t('Nobody is invited or gets an update.'),cseEl('all_day').checked&&a.busy?t('Your calendar shows you as busy.'):''].filter(Boolean).join(' '))}
function cseDay(moved=true){const all=cseEl('all_day').checked;for(const k of ['start','end'])cseBox().querySelector(`[data-ev-field="${k}"]`).hidden=all;
 cseBox().querySelector('[data-ev-field="until"]').firstChild.data=t(all?'Last day':'End date');if(moved){cseHead();if(!all&&!cseEl('start').value)cseEl('start').focus()}}
// text: as todos-kept.js keeps it
const cseVals=text=>{const v={...Object.fromEntries([...cseBox().querySelectorAll('[data-ev]')].map(x=>[x.dataset.ev,x.type==='checkbox'?x.checked:x.value])),guests:[...cse.guests]};return text?JSON.stringify(v):v};
// Saved: the to-do has the new version until the next refresh
function cseKept(a){for(const k in a)if(k!=='state')delete a[k];Object.assign(a,sendDraft)}
// What was typed before, back in the form (todos-kept.js)
function cseFill(text){const v=JSON.parse(text);for(const x of cseBox().querySelectorAll('[data-ev]')){const k=x.dataset.ev;if(!(k in v))continue;if(x.type==='checkbox')x.checked=v[k];else x.value=v[k]}
 cse.want=v.calendar;cse.guests=cse.a.guests?.filter(g=>v.guests.includes(g))||[];cseGuests();if(v.calendar&&[...cseEl('calendar').options].some(o=>o.value===v.calendar))cseEl('calendar').value=v.calendar;cseDay(false);cseHead()}
// The end follows: as long after the start as it was, an hour when nobody said, and never before it
document.addEventListener('change',e=>{const k=e.target.dataset?.ev;if(!k||!cse||!cseBox())return;$('#send-error').textContent='';
 if(k==='calendar'){cse.want='';cseHead()}
 if(k==='all_day'){cseDay();if(cseEl('until').value<cseEl('date').value)cseEl('until').value=cseEl('date').value}
 const v=cseVals();
 if(k==='date'&&v.date&&(v.until===cse.day||v.until<v.date||!v.until))cseEl('until').value=v.date;
 if(!v.all_day&&v.date&&v.start&&(k==='start'||k==='date'&&v.end)){const a=cseMinutes(v.date,v.start),b=v.end?cseMinutes(cseEl('until').value,v.end):0;
  if(k==='start'||b<=a){const [day,at]=cseAt(a+cse.long);cseEl('until').value=day;cseEl('end').value=at}}
 if((k==='end'||k==='until')&&!v.all_day&&v.start&&v.end){if(k==='end'&&v.until===v.date&&v.end<=v.start)cseEl('until').value=cseAt(cseMinutes(v.date,'00:00')+1440)[0];
  const n=cseMinutes(cseEl('until').value,v.end)-cseMinutes(v.date,v.start);if(n>0)cse.long=n}
 self.ktType?.()});
document.addEventListener('focusin',e=>{if(e.target.dataset?.ev==='date'&&cse)cse.day=e.target.value});
document.addEventListener('click',e=>{const b=e.target.closest?.('[data-ev-guest]');if(!b||!cse)return;cse.guests=cse.guests.filter(g=>g!==b.dataset.evGuest);cseGuests();(cseBox().querySelector('[data-ev-guest]')||cseEl('title')).focus()});
document.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.matches?.('#send-event input')&&!e.isComposing){e.preventDefault();$('#send-confirm').click()}});
// Before the press goes on: the form as it is, saved as the step's new version. False: it stays here, with why
async function cseSave(active){const v=cseVals(),b=cse.base,a=cse.a,err=x=>{$('#send-error').textContent=t(x);return false},event={};
 if(!v.title.trim())return err('Give it a title.');
 if(!v.date||!v.all_day&&!v.start)return err('Pick a date and times.');
 if(v.all_day?v.until&&v.until<v.date:v.end&&cseMinutes(v.until||v.date,v.end)<=cseMinutes(v.date,v.start))return err('It ends before it starts.');
 for(const k of ['calendar','title','location','notes'])if(k in v&&v[k]!==b[k])event[k]=v[k];
 if(v.guests.length!==b.guests.length)event.guests=v.guests;
 if(['all_day','date','until',...(v.all_day?[]:['start','end'])].some(k=>v[k]!==b[k]))Object.assign(event,{all_day:v.all_day,start:v.all_day?v.date:v.date+'T'+v.start,end:v.all_day?v.until||v.date:v.end?(v.until||v.date)+'T'+v.end:''});
 if(Object.keys(event).length){const r=await fleetPost('revise_draft',{suggestion_id:sendTask,revision:sendRevision,event});if(!active())return false;
  if(r.action){sendRevision=r.revision;sendDraft={...r.action,state:a.state};cse.a=sendDraft;cse.base=cseVals();self.keptGone?.()}}
 if(!cse.back)return true;
 const id=sendTask,rev=sendRevision;self.ktLeave?.();await refresh();if($('#send-dialog').open&&sendTask===id)setTimeout(()=>openSend(id,rev));return false}
