// A lazy part (dashboard_parts.LAZY 'lsqform'): the dialog of LinkedIn sequences (connections-li-seq.js): New
// sequence (a name and a preset), a sequence's editor and the account-wide limits. The editor holds the steps (type,
// condition, timing, text: add, remove, reorder), the daily and hourly limits, the send hours and the keys that add
// people; Save keeps them, Approve and turn on saves and approves exactly that revision. A change to the steps or keys
// pauses a running sequence until approved again (linkedin_sequences.save). Its people: connections-li-seq-people.js.
// What is refused shows in the window, at its field or by the buttons (lsqFail): a toast sits outside the dialog.
let lsqCur=null,lsqWas='',lsqMade=null;
const LSQ_TYPES=[['either','Message or invite'],['message','Message'],['invite','Invite']];
const LSQ_WHEN=[['always','Anyone'],['connected','If connected'],['not-connected','If not connected']];
const LSQ_FROM=[['previous','after the previous step'],['accept','after they accept']];
const LSQ_UNITS=[['minutes','minutes'],['hours','hours'],['days','days']];
const LSQ_LONG={first_name:'Maximiliana',name:'Maximiliana Oppenheimer-Llewellyn',company:'Northwind Consolidated',personal_line:'x'};  // long values, for the note's length
const lsqIcon=d=>html`<svg viewBox="0 0 16 16" aria-hidden="true"><path d="${d}"/></svg>`;
const lsqOpts=(list,v)=>list.map(([k,l])=>html`<option value="${k}"${k===v?html` selected`:''}>${t(l)}</option>`);
const lsqField=(label,control)=>html`<label class="lsq-field"><span>${t(label)}</span>${control}</label>`;
function lsqDialog(){let d=$('#lsq-dialog');if(d)return d;d=document.createElement('dialog');d.id='lsq-dialog';d.setAttribute('aria-labelledby','lsq-title');document.body.append(d);
 d.addEventListener('click',lsqClick);d.addEventListener('input',()=>{lsqClear();lsqCount()});
 d.addEventListener('close',()=>{lsqMade=null;d.querySelector('.lsq-made')?.remove()});d.addEventListener('cancel',lsqLeave);d.addEventListener('submit',lsqLeave);return d}
// Closing it (the cross, Esc, a phone's back) asks first when something typed isn't saved
const lsqRead=()=>JSON.stringify([...document.querySelectorAll('#lsq-dialog [name]')].map(x=>x.type==='checkbox'?x.checked:x.type==='file'?'':x.value));
function lsqLeave(e){if(lsqRead()!==lsqWas&&!confirm(t('Close without saving your changes?')))e.preventDefault()}
const lsqClear=()=>{$('#lsq-error')?.remove();for(const x of document.querySelectorAll('#lsq-dialog [aria-invalid]')){x.removeAttribute('aria-invalid');x.removeAttribute('aria-describedby')}};
// e.field (linkedin_sequences.py): a field's name, or step:<n>:<name>
function lsqFail(e,b){const d=$('#lsq-dialog');if(!d?.open)return toast(e.message,true);lsqClear();
 const [kind,n,name]=(e.field||'').split(':'),at=kind&&(kind==='step'?d.querySelectorAll('.lsq-step')[n]?.querySelector(`[name=${name}]`):d.querySelector(`[name=${kind}]`));
 if(!b.isConnected)b=d.querySelector(`[data-lsqf="${b.dataset.lsqf}"]`)||d.querySelector('button.primary');
 const p=make('p',{id:'lsq-error',class:'field-error',role:'alert'},t(e.message)),row=b.closest('li');
 if(at){at.setAttribute('aria-invalid','true');at.setAttribute('aria-describedby','lsq-error');(at.closest('.lsq-pair,.lsq-timing,.lsq-days')||at).after(p)}
 else if(row)row.append(p);else b.closest('.actions,.sf-actions,.lsq-add,.lsq-keyrow,.note').before(p);
 (at||b).focus({preventScroll:true});(at||p).scrollIntoView({block:'center'})}
// What a button does: while it runs, the button says so and the form takes no typing that would be lost
async function lsqWork(b,run){const f=b.closest('form'),was=b.textContent;let err;lsqClear();f.inert=true;b.textContent=t('Saving…');
 try{await run()}catch(e){errCaught(e);err=e}f.inert=false;b.textContent=was;if(err)lsqFail(err,b)}
function lsqShell(title,body,fresh=true){const d=lsqDialog();setHTML(d,html`<form method="dialog"><div class="snooze-heading"><h2 id="lsq-title">${title}</h2><button aria-label="${t('Close')}">${lsqIcon('m4 4 8 8m0-8-8 8')}</button></div></form>${body}`);if(!d.open)d.showModal();lsqCount();if(fresh)lsqWas=lsqRead();return d}
function lsqNew(){lsqMade=null;lsqShell(t('New sequence'),html`<form id="lsq-new" class="lsq-form">${lsqField('Name',html`<input name="name" maxlength="80" required>`)}
${lsqField('Start from',html`<select name="preset">${lsq.presets.map(p=>html`<option value="${p.id}">${p.name}</option>`)}</select>`)}
<div class="actions"><button type="button" class="primary" data-lsqf="create">${t('Create')}</button></div></form>`);const f=$('#lsq-new');f.name.focus();f.onsubmit=e=>{e.preventDefault();e.stopPropagation();f.querySelector('.primary').click()}}  // Enter in the name creates it
function lsqLimits(){const L=lsq.limits,M=lsq.limit_max,box=(k,label)=>lsqField(label,html`<input type="number" name="${k}" min="1" max="${M[k]}" value="${L[k]}">`);
 lsqShell(t('Account limits'),html`<form id="lsq-limits" class="lsq-form"><p class="muted">${t('For every sequence on this LinkedIn account, and for replies sent from Inbox.')}</p>
<div class="lsq-pair">${box('invites_day','Invites a day')}${box('invites_hour','Invites an hour')}${box('messages_day','Messages a day')}${box('messages_hour','Messages an hour')}</div>
<div class="actions"><button type="button" class="primary" data-lsqf="limits">${t('Save')}</button></div></form>`)}
async function lsqEdit(id){lsqMade=null;try{lsqCur=await lsqPost('linkedin_sequence_get',{id});lsqDraw()}catch(e){errCaught(e);toast(e.message,true)}}
function lsqStep(x,i,n){const tool=(act,label,d,off)=>html`<button type="button" class="lsq-tool" data-lsqf="${act}" aria-label="${t(label)}"${off?html` disabled`:''}>${lsqIcon(d)}</button>`;
 return html`<fieldset class="lsq-step" data-key="${x.key}" data-pair="${x.pair||''}"><div class="lsq-step-head"><b>${t('Step {}',i+1)}</b><span>${tool('up','Move up','m4 10 4-4 4 4',!i)}${tool('down','Move down','m4 6 4 4 4-4',i===n-1)}${tool('drop','Remove step','m4 4 8 8m0-8-8 8')}</span></div>
<div class="lsq-pair"><select name="type" aria-label="${t('Type')}">${lsqOpts(LSQ_TYPES,x.type)}</select>${x.type==='either'?html`<small class="muted lsq-hint">${t('Message if connected, invite if not')}</small>`:html`<select name="when" aria-label="${t('Condition')}">${lsqOpts(LSQ_WHEN,x.when)}</select>`}</div>
<div class="lsq-timing"><span>${t('Wait')}</span><input type="number" name="after" min="0" max="999" value="${x.after}" aria-label="${t('How long')}"><select name="unit" aria-label="${t('Unit')}">${lsqOpts(LSQ_UNITS,x.unit)}</select><select name="from" aria-label="${t('From')}">${lsqOpts(LSQ_FROM,x.from)}</select></div>
<textarea name="text" rows="3" maxlength="2000" placeholder="${t(x.type==='invite'?'Note, optional':'Message')}">${x.text}</textarea>${x.type!=='message'?html`<small class="muted" data-count></small>`:''}</fieldset>`}
function lsqDraw(fresh=true){const s=lsqCur,h=s.hours||s.work_hours,[dayMax,hourMax]=s.allowed,btn=(act,label)=>html`<button type="button" class="head-link" data-lsqf="${act}">${t(label)}</button>`;
 const state=s.state==='on'?t('On. It sends by itself within its limits and send hours.'):s.state==='paused'?t('Paused.')+' '+[s.why,s.approved?'':t('Approve again to turn it back on.'),s.goes_on].filter(Boolean).join('. '):t('Off.');
 const day=i=>html`<label class="lsq-day"><input type="checkbox" name="day" value="${i+1}"${h.days.includes(i+1)?html` checked`:''}><span>${localeDate(new Date(2026,0,5+i),DL,{weekday:'short'})}</span></label>`;
 lsqShell(s.name,html`<form id="lsq-form" class="lsq-form"><p class="note">${state}${s.goes_on?html` <button type="button" class="link" data-lsqf="pause">${t('Keep it paused')}</button>`:''}</p>
<div class="lsq-pair">${lsqField('Name',html`<input name="name" maxlength="80" value="${s.name}">`)}${lsqField('Area',html`<select name="area">${lsqOpts([['work','Work'],['personal','Personal']],s.area)}</select>`)}</div>
<h3>${t('Steps')}</h3><small class="muted">${t('Use {} in the texts. Wait 0 sends right away.','{first_name}, {name}, {company}, {personal_line}')}</small>
<div id="lsq-steps">${s.steps.map((x,i)=>lsqStep(x,i,s.steps.length))}</div><div>${btn('add','Add a step')}</div>
<h3>${t('Limits')}</h3><div class="lsq-pair">${lsqField('People a day',html`<input type="number" name="cap" min="1" max="${dayMax}" value="${s.cap}">`)}${lsqField('People an hour',html`<input type="number" name="hourly" min="1" max="${hourMax}" value="${s.hourly}">`)}</div>
<small class="muted lsq-allowed">${t('At most {} a day and {} an hour, by the account limits.',dayMax,hourMax)}</small>
<h3>${t('Send hours')}</h3><div class="lsq-days">${[0,1,2,3,4,5,6].map(day)}</div>
<div class="lsq-pair">${lsqField('From',html`<input type="time" name="start" value="${h.start}">`)}${lsqField('Until',html`<input type="time" name="end" value="${h.end}">`)}</div>
<small class="muted">${t('Sends spread evenly over these hours.')}</small>
<h3>${t('Who can add people')}</h3><small class="muted">${t('Connected AIs and API keys with Read & edit. A key works in Zapier, Make or your own script.')}</small>
${s.connections.length?html`<div class="lsq-keys">${s.connections.map(c=>html`<label class="lsq-check"><input type="checkbox" name="source" value="${c.id}"${s.sources.includes(c.id)?html` checked`:''}><span>${c.name}</span></label>`)}</div>`:''}
${lsqMade?html`<div class="lsq-made" role="status"><span><strong>${t('Your new key')}</strong><small class="muted">${t('Copy it now. It won’t show again.')}</small><code translate="no">${lsqMade}</code></span><button type="button" data-lsqf="copy">${t('Copy')}</button></div>`:''}
<div class="lsq-keyrow">${btn('key','New key')}<small><a href="https://themachine.computer/help/linkedin#add-people-with-your-api-key" target="_blank" rel="noopener">${t('See the request')}</a></small></div>
${s.state==='on'?html`<p class="fine">${t('Changing the steps or keys pauses it until you approve again.')}</p>`:''}
<p class="fine" id="lsq-own" hidden>${t('{} is written for each person by whoever adds them. It goes out without a separate approval. People shows each message before it goes.','{personal_line}')}</p>
<div class="actions"><button type="button" class="primary" data-lsqf="approve">${t('Approve and turn on')}</button><button type="button" data-lsqf="save">${t('Save')}</button></div>
<div class="sf-actions">${s.state==='on'?btn('pause','Pause'):''}${s.state==='paused'&&s.approved?btn('resume','Resume'):''}${s.state!=='off'?btn('stop','Stop'):''}${btn('delete','Delete')}</div></form>`,fresh)}
const lsqOwn=steps=>steps.some(x=>x.text.includes('{personal_line}'));
const lsqSteps=()=>[...document.querySelectorAll('#lsq-steps .lsq-step')].map(f=>{const v=n=>f.querySelector(`[name=${n}]`).value;
 return {key:f.dataset.key,pair:f.dataset.pair,type:v('type'),when:f.elements.when?.value||'always',after:+v('after')||0,unit:v('unit'),from:v('from'),text:v('text')}});
function lsqForm(){const f=$('#lsq-form'),checked=n=>[...f.querySelectorAll(`[name=${n}]:checked`)].map(x=>x.value);
 return {id:lsqCur.id,name:f.name.value,area:f.area.value,steps:lsqSteps(),cap:+f.cap.value,hourly:+f.hourly.value,
  hours:{days:checked('day').map(Number),start:f.start.value,end:f.end.value},sources:checked('source')}}
function lsqCount(){for(const f of document.querySelectorAll('#lsq-steps .lsq-step')){const c=f.querySelector('[data-count]');if(!c)continue;
 const raw=f.querySelector('textarea').value,text=raw.replace(/\{(\w+)\}/g,(m,k)=>LSQ_LONG[k]??m).split(/\s+/).join(' ').trim(),room=lsqCur.note_max-text.length+1;
 c.textContent=lsqOwn([{text:raw}])?t(['{} character left for the personal line','{} characters left for the personal line'],Math.max(room,0)):t('{} / {}',text.length,lsqCur.note_max)}
 const own=$('#lsq-own');if(own)own.hidden=!lsqOwn(lsqSteps())}
async function lsqClick(e){const b=e.target.closest('[data-lsqf]');if(!b)return;const act=b.dataset.lsqf;
 if(['up','down','drop','add'].includes(act)){const steps=lsqSteps(),i=[...document.querySelectorAll('#lsq-steps .lsq-step')].indexOf(b.closest('.lsq-step'));
  if(act==='add')steps.push({key:'',type:'message',when:'always',after:1,unit:'days',from:'previous',text:''});
  else if(act==='drop')steps.splice(i,1);else{const j=act==='up'?i-1:i+1;[steps[i],steps[j]]=[steps[j],steps[i]]}
  lsqCur={...lsqCur,...lsqForm(),steps};lsqDraw(false);return}
 if(act==='stop'&&!confirm(t('Stop this sequence? Nobody in it gets anything more.')))return;
 if(act==='delete'&&!confirm(t('Delete this sequence? Nobody in it gets anything more.')))return;
 if(act==='approve'&&!confirm(t('Send these steps by themselves to each person added?')+(lsqOwn(lsqSteps())?'\n\n'+$('#lsq-own').textContent:'')))return;
 if(act==='copy'){try{await navigator.clipboard.writeText(lsqMade);b.textContent=t('Copied.')}catch{$('.lsq-made code').focus()}return}
 if(act==='key')return lsqWork(b,async()=>{const now=lsqForm(),was=lsqCur,r=await lsqPost('ai_key',{name:t('{} sequence',now.name.trim()||lsqCur.name),level:'draft',area:'both',expiry:'1y'}),
  c=r.connections.find(x=>x.id===r.made.id);if(lsqCur!==was||!lsqDialog().open)return;lsqMade=r.made.key;lsqCur={...lsqCur,...now,connections:[...lsqCur.connections,c],sources:[...now.sources,c.id]};lsqDraw(false)});
 const f=b.closest('form');if(act==='create'&&!f.name.value.trim())return f.name.focus();
 return lsqWork(b,async()=>{
  if(act==='create'){lsqCur=await lsqPost('linkedin_sequence_create',{name:f.name.value,preset:f.preset.value});lsqDraw();lsqRefresh();return}
  if(act==='limits'){await lsqPost('linkedin_limits_save',{limits:Object.fromEntries(Object.keys(lsq.limits).map(k=>[k,+f[k].value]))});lsqDialog().close();toast(t('Saved.'));return}
  if(act==='save'||act==='approve'){lsqCur=await lsqPost('linkedin_sequence_save',lsqForm());
   if(act==='approve')try{await lsqPost('linkedin_sequence_approve',{id:lsqCur.id,revision:lsqCur.revision})}
    catch(e){lsqDraw();lsqRefresh();e.message=t('Saved, but not turned on: {}',t(e.message));throw e}
   lsqDialog().close();lsqRefresh();toast(act==='approve'?t('On'):t('Saved.'));return}
  const v=await lsqPost('linkedin_sequence_state',{id:lsqCur.id,do:act});if(act==='delete')return lsqDialog().close();
  lsqCur={...v,...lsqForm()};lsqDraw(false);lsqRefresh()})}  // what was typed and not saved stays
const lsqRefresh=()=>lsqPost('linkedin_sequences_view').catch(errCaught);
