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
const cseMinutes=(day,at)=>Date.parse(day+'T'+at+'Z')/6e4,cseTime=m=>new Date(m*6e4).toISOString().slice(0,16).split('T');
function cseOpen(a,back){const at=a.start?a:a.was,[date,start]=cseLocal(at.start),[until,end]=cseLocal(at.end);
 cse={a,back,asked:{},guests:(a.guests||[]).map(g=>({email:g,name:a.guest_names?.[g]||''})),long:at.all_day?60:cseMinutes(until,end)-cseMinutes(date,start)};
 const field=(k,label,input)=>html`<label data-ev-field="${k}">${t(label)}${input}</label>`,text=(k,label,v,max,ph)=>field(k,label,html`<input data-ev="${k}" value="${v||''}" maxlength="${max}" autocomplete="off" placeholder="${ph||''}">`);
 const box=make('div',{id:'send-event',class:'cse-box'});$('#send-editor').append(box);$('#send-body-label').hidden=$('#send-rich').hidden=true;
 setHTML(box,html`${a.op==='create'?field('calendar','Calendar',html`<select data-ev="calendar"></select>`):''}${text('title','What',a.title,200)}
<label class="ev-check"><input type="checkbox" data-ev="all_day" ${at.all_day?html`checked`:''}> ${t('All day')}</label>
<div class="ev-row">${field('date','Date',html`<input type="date" data-ev="date" value="${date}">`)}${field('start','Start',html`<input type="time" data-ev="start" step="300" value="${start}">`)}${field('until','End date',html`<input type="date" data-ev="until" value="${until}">`)}${field('end','End',html`<input type="time" data-ev="end" step="300" value="${end}">`)}</div>
${text('location','Where',a.location,300,a.op==='create'?'':t(a.changed?.includes('location')?'Removed':'As it is now'))}
<div class="cse-invite" hidden><div></div><div class="cal-usual"></div></div><p class="fine muted cse-none" role="status" hidden></p>
${a.notes?field('notes','Notes',html`<textarea data-ev="notes" maxlength="2000" rows="3">${a.notes}</textarea>`):''}`);
 cse.invite=inviteField(box.querySelector('.cse-invite>div'),'send-invite',cse.guests,()=>{cseGuests();self.ktType?.()},x=>{$('#send-error').textContent=x},g=>g.name?g.name+' <'+g.email+'>':g.email);
 if(a.op==='create')cseCalendars();cseGuests();cseAsk();cseDay(false);$('#send-editor').hidden=false;$('#send-preview').hidden=true;cse.base=cseVals();
 lazyRun('kept',()=>keptOpen())}
// Which of the owner's calendars: those that may be written to (api/calendar)
function cseCalendars(){const {a}=cse,sel=cseEl('calendar'),now=a.google_calendar||a.account_id;
 const draw=()=>{const at=sel.value||now,list=(cseCals||[]).filter(c=>c.id!==now);
  setHTML(sel,html`<option value="${now}">${a.calendar_name}</option>${list.map(c=>html`<option value="${c.id}">${c.name}</option>`)}`);sel.value=[now,...list.map(c=>c.id)].includes(at)?at:now;sel.disabled=!list.length};
 cse.draw=draw;draw();if(cseCals)return;const at=new Date(),mine=cse;
 request('api/calendar?from='+encodeURIComponent(at.toISOString())+'&to='+encodeURIComponent(new Date(+at+6e4).toISOString())).then(r=>{if(r?.calendars?.length)cseCals=r.calendars;if(cse===mine&&cseBox()){draw();if(mine.want)cseEl('calendar').value=mine.want;cseGuests();cseAsk()}}).catch(errCaught)}
// Whether the calendar it is on can have guests here, and who the owner usually takes along (api/invitees?todo=): asked per calendar
const cseAt=()=>cseEl('calendar')?.value||cse.a.google_calendar||cse.a.account_id;
function cseAsk(){const mine=cse,at=cseAt();if(mine.asked[at])return;mine.asked[at]={people:[]};
 request('api/invitees?'+new URLSearchParams({todo:sendTask,revision:mine.a.revision,calendar:at})).then(r=>{mine.asked[at]={can:!!r.can,people:r.people||[]};if(cse===mine&&cseBox())cseGuests()}).catch(errCaught)}
// A calendar that sends no invitations takes the guests away, in sight, and another one brings them back
function cseGuests(){const {a,guests}=cse,box=cseBox(),asked=cse.asked[cseAt()],can=asked?.can??cseCals?.find(c=>c.id===cseAt())?.invite??!!a.guests?.length;
 if(!can&&guests.length)cse.away=guests.splice(0);else if(can&&cse.away){guests.push(...cse.away.filter(g=>!guests.some(x=>x.email===g.email)));cse.away=null}
 const none=box.querySelector('.cse-none');none.hidden=can||!cse.away;none.textContent=none.hidden?'':t('{} can’t send invitations, so nobody is invited.',cseEl('calendar')?.selectedOptions[0].textContent||a.calendar_name);
 const first=g=>(g.name||'').split(' ')[0],left=(asked?.people||[]).filter(p=>!guests.some(g=>g.email===p.email)),same=p=>[...asked.people,...guests].some(g=>g.email!==p.email&&first(g)===first(p));
 box.querySelector('.cse-invite').hidden=!can;setHTML(box.querySelector('.cal-usual'),html`${left.map(p=>html`<button type="button" data-ev-usual="${p.email}" title="${p.name?p.name+' <'+p.email+'>':p.email}">${t('Invite {}',(same(p)?p.name:first(p))||p.email)}</button>`)}`);
 cse.invite.draw();cseHead()}
// Its title and button say what the press does with the form as it is
function cseHead(){const {a,back}=cse,guests=cse.guests.map(g=>g.email),now={...a,guests,guest_names:Object.fromEntries(cse.guests.map(g=>[g.email,g.name]))},sel=cseEl('calendar');
 $('#send-title').textContent=a.op==='create'?t('Add to {}?',sel.selectedOptions[0].textContent):t('Change this event?');
 $('#send-confirm').textContent=back?t('Save'):guests.length?sendLabel(now):t(a.op==='create'?'Add':'Save');
 sendFine([calMails(now)||t('Nobody is invited or gets an update.'),cseEl('all_day').checked&&a.busy?t('Your calendar shows you as busy.'):''].filter(Boolean).join(' '))}
function cseDay(moved=true){const all=cseEl('all_day').checked;for(const k of ['start','end'])cseBox().querySelector(`[data-ev-field="${k}"]`).hidden=all;
 cseBox().querySelector('[data-ev-field="until"]').firstChild.data=t(all?'Last day':'End date');if(moved){cseHead();if(!all&&!cseEl('start').value)cseEl('start').focus()}}
// text: as todos-kept.js keeps it
const cseVals=text=>{const v={...Object.fromEntries([...cseBox().querySelectorAll('[data-ev]')].map(x=>[x.dataset.ev,x.type==='checkbox'?x.checked:x.value])),guests:cse.guests.map(g=>({...g}))};return text?JSON.stringify(v):v};
// Saved: the to-do has the new version until the next refresh
function cseKept(a){for(const k in a)if(k!=='state')delete a[k];Object.assign(a,sendDraft)}
// What was typed before, back in the form (todos-kept.js)
function cseFill(text){const v=JSON.parse(text);for(const x of cseBox().querySelectorAll('[data-ev]')){const k=x.dataset.ev;if(!(k in v))continue;if(x.type==='checkbox')x.checked=v[k];else x.value=v[k]}
 cse.want=v.calendar;cse.guests.splice(0,Infinity,...v.guests.map(g=>g.email?g:{email:g,name:cse.a.guest_names?.[g]||''}));if(v.calendar&&[...cseEl('calendar').options].some(o=>o.value===v.calendar))cseEl('calendar').value=v.calendar;cseDay(false);cseGuests();cseAsk()}
// The end follows: as long after the start as it was, an hour when nobody said, and never before it
document.addEventListener('change',e=>{const k=e.target.dataset?.ev;if(!k||!cse||!cseBox())return;$('#send-error').textContent='';
 if(k==='calendar'){cse.want='';cseGuests();cseAsk()}
 if(k==='all_day'){cseDay();if(cseEl('until').value<cseEl('date').value)cseEl('until').value=cseEl('date').value}
 const v=cseVals();
 if(k==='date'&&v.date&&(v.until===cse.day||v.until<v.date||!v.until))cseEl('until').value=v.date;
 if(!v.all_day&&v.date&&v.start&&(k==='start'||k==='date'&&v.end)){const a=cseMinutes(v.date,v.start),b=v.end?cseMinutes(cseEl('until').value,v.end):0;
  if(k==='start'||b<=a){const [day,at]=cseTime(a+cse.long);cseEl('until').value=day;cseEl('end').value=at}}
 if((k==='end'||k==='until')&&!v.all_day&&v.start&&v.end){if(k==='end'&&v.until===v.date&&v.end<=v.start)cseEl('until').value=cseTime(cseMinutes(v.date,'00:00')+1440)[0];
  const n=cseMinutes(cseEl('until').value,v.end)-cseMinutes(v.date,v.start);if(n>0)cse.long=n}
 self.ktType?.()});
document.addEventListener('focusin',e=>{if(e.target.dataset?.ev==='date'&&cse)cse.day=e.target.value});
document.addEventListener('click',e=>{const b=e.target.closest?.('[data-ev-usual]');if(!b||!cse)return;const p=cse.asked[cseAt()].people.find(p=>p.email===b.dataset.evUsual);cse.invite.add(p);cseBox().querySelector(`[data-guest="${CSS.escape(p.email)}"]`)?.focus()});
document.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.matches?.('#send-event input')&&!e.isComposing&&!e.defaultPrevented){e.preventDefault();$('#send-confirm').click()}});
// Before the press goes on: the form as it is, saved as the step's new version. False: it stays here, with why
async function cseSave(active){const v=cseVals(),b=cse.base,a=cse.a,err=x=>{$('#send-error').textContent=t(x);return false},event={};
 if(cse.invite.input.value.trim()&&!cseBox().querySelector('.cse-invite').hidden){cse.invite.input.focus();return err('Add or clear the address under Invite.')}
 if(!v.title.trim())return err('Give it a title.');
 if(!v.date||!v.all_day&&!v.start)return err('Pick a date and times.');
 if(v.all_day?v.until&&v.until<v.date:v.end&&cseMinutes(v.until||v.date,v.end)<=cseMinutes(v.date,v.start))return err('It ends before it starts.');
 for(const k of ['calendar','title','location','notes'])if(k in v&&v[k]!==b[k])event[k]=v[k];
 {const who=l=>l.map(g=>g.email).sort().join();if(who(v.guests)!==who(b.guests))event.guests=v.guests.map(g=>g.email)}
 if(['all_day','date','until',...(v.all_day?[]:['start','end'])].some(k=>v[k]!==b[k]))Object.assign(event,{all_day:v.all_day,start:v.all_day?v.date:v.date+'T'+v.start,end:v.all_day?v.until||v.date:v.end?(v.until||v.date)+'T'+v.end:''});
 if(Object.keys(event).length){const r=await fleetPost('revise_draft',{suggestion_id:sendTask,revision:sendRevision,event});if(!active())return false;
  if(r.action){sendRevision=r.revision;sendDraft={...r.action,state:a.state};cse.a=sendDraft;cse.base=cseVals();self.keptGone?.()}}
 if(!cse.back)return true;
 const id=sendTask,rev=sendRevision;self.ktLeave?.();await refresh();if($('#send-dialog').open&&sendTask===id)setTimeout(()=>openSend(id,rev));return false}
