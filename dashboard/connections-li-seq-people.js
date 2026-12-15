// A lazy part (dashboard_parts.LAZY 'lsqpeople'): a LinkedIn sequence's people, in the sequences' dialog
// (connections-li-seq-form.js): add a pasted list of profile links or a CSV file, and each person's step and
// state (waiting and for what, sent, accepted, done, stopped and why) with Stop and Remove. Where the texts use
// {personal_line}, each person's messages as they will be sent, their line marked, and Edit line (the sequence runs on).
let lsqLine=null;  // whose line is being written
const LSQ_WAIT={hour:'Waits for the hourly limit',day:'Waits for tomorrow’s limit'};
async function lsqPeople(id){try{lsqCur=await lsqPost('linkedin_sequence_get',{id});lsqLine=null;lsqPeopleDraw()}catch(e){errCaught(e);toast(e.message,true)}}
function lsqPersonLine(p){
 if(p.state==='done')return t('Done');
 if(p.state!=='waiting')return [t(p.state==='expired'?'Expired':'Stopped'),p.why].filter(Boolean).join(': ');
 if(p.step==='accept')return t('Invited, waits for an accept');
 const what=t('Step {}: {}',p.step_no,t(p.step_type==='invite'?'connection request':'message'));
 if(p.wait==='hours'||p.wait==='pace')return [what,t('Sends at {}',lsqWhen(p.wait_at))].join(' · ');
 if(p.wait)return [what,t(LSQ_WAIT[p.wait]||'Next in line')].join(' · ');
 return [what,new Date(p.due_at)>new Date()?t('Sends at {}',lsqWhen(p.due_at)):t('Next in line')].join(' · ')}
// The message with their line marked: where it isn't written yet, its placeholder
function lsqSays(p,m){const line=p.personal_line||'{personal_line}',[a,...rest]=m.text.split(line);
 return html`<p class="lsq-says"><small class="muted">${t(m.type==='invite'?'Connection request':'Message')}${m.when==='always'?'':' · '+t(LSQ_WHEN.find(x=>x[0]===m.when)[1])}</small><span translate="no">${a}${rest.map(x=>html`<mark>${line}</mark>${x}`)}</span></p>`}
// A line being written and not saved: anything else asks first
const lsqLineLeft=()=>{const x=$('#lsq-people [name=line]');return !x||x.value===x.defaultValue||confirm(t('Close without saving your changes?'))};
const lsqWrite=p=>html`<div class="lsq-write"><label class="lsq-field"><span>${t('Personal line')}</span><textarea name="line" rows="2" maxlength="${lsqCur.line_max}">${p.personal_line||''}</textarea></label>
<div class="sf-actions"><button type="button" class="head-link" data-lsqp="line" data-id="${p.id}">${t('Save')}</button><button type="button" class="head-link" data-lsqp="keep">${t('Cancel')}</button></div></div>`;
function lsqPeopleDraw(typed=''){const s=lsqCur,c=s.counts,btn=(act,label,id)=>html`<button type="button" class="head-link" data-lsqp="${act}" data-id="${id}">${t(label)}</button>`;
 const row=p=>html`<li class="lsq-person"><div class="lsq-name"><b>${p.name||p.slug}</b>${p.company?html`<small class="muted">${p.company}</small>`:''}<small class="muted">${lsqPersonLine(p)}</small>${p.personal_line&&!p.messages.length?html`<small class="muted">${t('Personal line')}: <span translate="no">${p.personal_line}</span></small>`:''}</div>
${p.state==='waiting'||p.messages.length&&p.id!==lsqLine?html`<div class="sf-actions">${p.messages.length&&p.id!==lsqLine?btn('write',p.personal_line?'Edit line':'Write line',p.id):''}${p.state==='waiting'?btn('stop','Stop',p.id):''}${p.state==='waiting'&&p.step_no===1&&!p.invited_at?btn('remove','Remove',p.id):''}</div>`:''}
${p.id===lsqLine?lsqWrite(p):p.messages.map(m=>lsqSays(p,m))}</li>`;
 lsqShell(s.name,html`<form id="lsq-people" class="lsq-form"><p class="muted">${[lsqState(s),t('{} in progress',c.waiting),t('{} done',c.done),t('{} stopped',c.stopped)].join(' · ')}</p>
<label class="lsq-field"><span>${t('Add people')}</span><textarea name="text" rows="3" placeholder="${t('One LinkedIn profile link per line, with a name and company after a comma if you like')}">${typed}</textarea></label>
${lsqOwn(s.steps)?html`<small class="muted">${t('Each person needs a personal line. Upload a CSV with the columns {}, or write them here after adding.',['link','name','company','personal_line'].join(', '))}</small>`:''}
<div class="lsq-add"><button type="button" class="primary" data-lsqp="add">${t('Add')}</button><label class="lsq-file"><input type="file" name="file" accept=".csv,text/csv" data-lsqp-file><span>${t('Upload a CSV')}</span></label></div>
${s.people.length?html`<ul class="lsq-list">${s.people.map(row)}</ul>`:html`<p class="muted">${t('Nobody in it yet.')}</p>`}</form>`,!typed)}
async function lsqAdd(text){const v=lsqCur=await lsqPost('linkedin_sequence_people',{id:lsqCur.id,text});lsqLine=null;lsqPeopleDraw();lsqRefresh();
 toast(v.no_line?t('Added {} of {}. Without a personal line: {}.',v.added,v.given,v.no_line):v.added===v.given?t(['Added {} person.','Added {} people.'],v.added):t('Added {} of {}. The others were in it already.',v.added,v.given))}
document.addEventListener('change',async e=>{const f=e.target.closest('[data-lsqp-file]');if(!f?.files?.[0])return;if(!lsqLineLeft()){f.value='';return}const text=await f.files[0].text();f.value='';lsqWork($('[data-lsqp=add]'),()=>lsqAdd(text))});
document.addEventListener('click',async e=>{const b=e.target.closest('[data-lsqp]');if(!b)return;const act=b.dataset.lsqp;
 const typed=$('#lsq-people').text.value,line=$('#lsq-people [name=line]')?.value;if(act!=='line'&&!lsqLineLeft())return;
 if(act==='add'){const x=$('#lsq-people').text;if(!x.value.trim())return x.focus();return lsqWork(b,()=>lsqAdd(x.value))}
 if(act==='write'||act==='keep'){lsqLine=act==='write'?+b.dataset.id:null;lsqPeopleDraw(typed);$('#lsq-people [name=line]')?.focus();return}
 if(act==='remove'&&!confirm(t('Remove this person from the sequence?')))return;
 lsqWork(b,async()=>{lsqCur=await lsqPost('linkedin_sequence_person',{id:lsqCur.id,person:+b.dataset.id,do:act,...act==='line'?{line}:{}});lsqLine=null;lsqPeopleDraw(typed);lsqRefresh()})});
