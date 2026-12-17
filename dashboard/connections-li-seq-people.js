// A lazy part (dashboard_parts.LAZY 'lsqpeople'): a LinkedIn sequence's people, in the sequences' dialog
// (connections-li-seq-form.js): add a pasted list of profile links or a CSV file, and each person's step and
// state (waiting and for what, sent, accepted, done, stopped and why) with Stop and Remove. Where the texts use
// {personal_line}, each person's messages as they will be sent, their line marked, and Edit line (the sequence runs on).
// In the server's order (linkedin_sequences.in_order), in three parts: who needs a line, who goes next (the first
// LSQ_OPEN with their messages open, the rest behind Show messages) and, folded when long, who is done or stopped.
const LSQ_OPEN=10;
let lsqLine=null;  // whose line is being written
async function lsqPeople(id){try{lsqCur=await lsqPost('linkedin_sequence_get',{id});lsqLine=null;lsqPeopleDraw()}catch(e){errCaught(e);toast(e.message,true)}}
const lsqPersonLine=p=>[...(p.skipped||[]).map(x=>t(x.why==='connected'?'Step {} skipped: connected':'Step {} skipped: not connected',x.step_no)),lsqNow(p)].join(' · ');
// Later than the next person: a rounded time today or tomorrow, then only the weekday (linkedin_sequences._scheduled)
function lsqEstimate(at,now=new Date()){
 const d=new Date(at),day=localDay(d),tomorrow=new Date(now),time=new Date(Math.round(+d/3e5)*3e5);
 tomorrow.setDate(tomorrow.getDate()+1);
 return day===localDay(now)?t('Around {}',fmtHM(time)):day===localDay(tomorrow)?t('Tomorrow, around {}',fmtHM(time)):localeDate(d,DL,{weekday:'long'})}
function lsqNow(p){
 if(p.needs_line)return t('No personal line: add one to send');
 if(p.state==='done')return t('Done');
 if(p.state!=='waiting')return [t(p.state==='expired'?'Expired':'Stopped'),p.why].filter(Boolean).join(': ');
 if(p.step==='accept')return [p.step_no&&t('Step {}: connection request',p.step_no),t('Invited, waits for an accept')].filter(Boolean).join(' · ');
 const what=t(p.step_type==='invite'?'Step {}: connection request':p.step_type==='either'?'Step {}: message or invite':'Step {}: message',p.step_no);
 return p.send_at?[what,p.sends_next?t('Sends at {}',lsqWhen(p.send_at)):lsqEstimate(p.send_at)].join(' · '):what}
// The message with their line marked: where it isn't written yet, its placeholder
function lsqSays(p,m){const line=p.personal_line||'{personal_line}',[a,...rest]=m.text.split(line);
 return html`<p class="lsq-says"><small class="muted">${t(m.type==='invite'?'Connection request':'Message')}${m.when==='always'?'':' · '+t(LSQ_WHEN.find(x=>x[0]===m.when)[1])}</small><span translate="no">${a}${rest.map(x=>html`<mark>${line}</mark>${x}`)}</span></p>`}
// A line being written and not saved: anything else asks first
const lsqLineLeft=()=>{const x=$('#lsq-people [name=line]');return !x||x.value===x.defaultValue||confirm(t('Close without saving your changes?'))};
const lsqWrite=p=>html`<div class="lsq-write"><label class="lsq-field"><span>${t('Personal line')}</span><textarea name="line" rows="2" maxlength="${lsqCur.line_max}">${p.personal_line||''}</textarea></label>
<div class="sf-actions"><button type="button" class="head-link" data-lsqp="line" data-id="${p.id}">${t('Save')}</button><button type="button" class="head-link" data-lsqp="keep">${t('Cancel')}</button></div></div>`;
function lsqPeopleDraw(typed=''){const s=lsqCur,c=s.counts,shown=new Set([...document.querySelectorAll('dialog[open] .lsq-msgs[open]')].map(d=>+d.dataset.id)),btn=(act,label,id)=>html`<button type="button" class="head-link" data-lsqp="${act}" data-id="${id}">${t(label)}</button>`;
 const row=(p,i=LSQ_OPEN)=>html`<li class="lsq-person"><div class="lsq-name"><b>${p.name||p.slug}</b>${p.company?html`<small class="muted">${p.company}</small>`:''}<small class="muted">${lsqPersonLine(p)}</small>${p.personal_line&&!p.messages.length?html`<small class="muted">${t('Personal line')}: <span translate="no">${p.personal_line}</span></small>`:''}</div>
${p.state==='waiting'||p.messages.length&&p.id!==lsqLine?html`<div class="sf-actions">${p.messages.length&&p.id!==lsqLine?btn('write',p.personal_line?'Edit line':'Write line',p.id):''}${p.state==='waiting'?btn('stop','Stop',p.id):''}${p.state==='waiting'&&p.step_no===1&&!p.invited_at?btn('remove','Remove',p.id):''}</div>`:''}
${p.id===lsqLine?lsqWrite(p):!p.messages.length?'':i<LSQ_OPEN?p.messages.map(m=>lsqSays(p,m)):html`<details class="lsq-msgs" data-id="${p.id}"${shown.has(p.id)?html` open`:''}><summary>${t('Show messages')}</summary>${p.messages.map(m=>lsqSays(p,m))}</details>`}</li>`;
 const asks=s.people.filter(p=>p.needs_line||p.state!=='waiting'&&p.messages.length),next=s.people.filter(p=>p.state==='waiting'&&!p.needs_line),rest=s.people.filter(p=>p.state!=='waiting'&&!p.messages.length);
 const part=(label,list,open)=>list.length?html`<h3>${t(label)} <span class="muted">${list.length.toLocaleString(DL)}</span></h3><ul class="lsq-list">${list.map((p,i)=>row(p,open?i:LSQ_OPEN))}</ul>`:'';
 lsqShell(s.name,html`<form id="lsq-people" class="lsq-form"><p class="muted">${[lsqState(s),t('{} in progress',c.waiting),t('{} done',c.done),t('{} stopped',c.stopped)].join(' · ')}</p>
<label class="lsq-field"><span>${t('Add people')}</span><textarea name="text" rows="3" placeholder="${t('One LinkedIn profile link per line, with a name and company after a comma if you like')}">${typed}</textarea></label>
${lsqOwn(s.steps)?html`<small class="muted">${t('Each person needs a personal line. Upload a CSV with the columns {}, or write them here after adding.',['link','name','company','personal_line'].join(', '))}</small>`:''}
<div class="lsq-add"><button type="button" class="primary" data-lsqp="add">${t('Add')}</button><label class="lsq-file"><input type="file" name="file" accept=".csv,text/csv" data-lsqp-file><span>${t('Upload a CSV')}</span></label></div>
${s.people.length?html`${part('Needs a personal line',asks)}${part('In progress',next,true)}${rest.length?html`<details id="lsq-rest"${rest.length<=LSQ_OPEN||$('dialog[open] #lsq-rest[open]')?html` open`:''}><summary>${t('Done and stopped')} <span class="muted">${rest.length.toLocaleString(DL)}</span></summary><ul class="lsq-list">${rest.map(p=>row(p))}</ul></details>`:''}`:html`<p class="muted">${t('Nobody in it yet.')}</p>`}</form>`,!typed)}
async function lsqAdd(text){const v=lsqCur=await lsqPost('linkedin_sequence_people',{id:lsqCur.id,text});lsqLine=null;lsqPeopleDraw();lsqRefresh();
 toast(v.no_line?t('Added {} of {}. Without a personal line: {}.',v.added,v.given,v.no_line):v.added===v.given?t(['Added {} person.','Added {} people.'],v.added):t('Added {} of {}. The others were in it already.',v.added,v.given))}
document.addEventListener('change',async e=>{const f=e.target.closest('[data-lsqp-file]');if(!f?.files?.[0])return;if(!lsqLineLeft()){f.value='';return}const text=await f.files[0].text();f.value='';lsqWork($('[data-lsqp=add]'),()=>lsqAdd(text))});
document.addEventListener('click',async e=>{const b=e.target.closest('[data-lsqp]');if(!b)return;const act=b.dataset.lsqp;
 const typed=$('#lsq-people').text.value,line=$('#lsq-people [name=line]')?.value;if(act!=='line'&&!lsqLineLeft())return;
 if(act==='add'){const x=$('#lsq-people').text;if(!x.value.trim())return x.focus();return lsqWork(b,()=>lsqAdd(x.value))}
 if(act==='write'||act==='keep'){lsqLine=act==='write'?+b.dataset.id:null;lsqPeopleDraw(typed);$('#lsq-people [name=line]')?.focus();return}
 if(act==='remove'&&!confirm(t('Remove this person from the sequence?')))return;
 lsqWork(b,async()=>{lsqCur=await lsqPost('linkedin_sequence_person',{id:lsqCur.id,person:+b.dataset.id,do:act,...act==='line'?{line}:{}});lsqLine=null;lsqPeopleDraw(typed);lsqRefresh()})});
