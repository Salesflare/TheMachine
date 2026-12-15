// In the lazy part 'lsqform' (dashboard_parts.LAZY): a LinkedIn sequence's people, in the sequences' dialog
// (connections-li-seq-form.js): add a pasted list of profile links or a CSV file, and each person's step and
// state (waiting and for what, sent, accepted, done, stopped and why) with Stop and Remove.
const LSQ_WAIT={hour:'Waits for the hourly limit',day:'Waits for tomorrow’s limit'};
async function lsqPeople(id){try{lsqCur=await lsqPost('linkedin_sequence_get',{id});lsqPeopleDraw()}catch(e){errCaught(e);toast(e.message,true)}}
function lsqPersonLine(p){
 if(p.state==='done')return t('Done');
 if(p.state!=='waiting')return [t(p.state==='expired'?'Expired':'Stopped'),p.why].filter(Boolean).join(': ');
 if(p.step==='accept')return t('Invited, waits for an accept');
 const what=t('Step {}: {}',p.step_no,t(p.step_type==='invite'?'connection request':'message'));
 if(p.wait==='hours'||p.wait==='pace')return [what,t('Sends at {}',lsqWhen(p.wait_at))].join(' · ');
 if(p.wait)return [what,t(LSQ_WAIT[p.wait]||'Next in line')].join(' · ');
 return [what,new Date(p.due_at)>new Date()?t('Sends at {}',lsqWhen(p.due_at)):t('Next in line')].join(' · ')}
function lsqPeopleDraw(typed=''){const s=lsqCur,c=s.counts,btn=(act,label,id)=>html`<button type="button" class="head-link" data-lsqp="${act}" data-id="${id}">${t(label)}</button>`;
 const row=p=>html`<li class="lsq-person"><div class="lsq-name"><b>${p.name||p.slug}</b>${p.company?html`<small class="muted">${p.company}</small>`:''}<small class="muted">${lsqPersonLine(p)}</small></div>
${p.state==='waiting'?html`<div class="sf-actions">${btn('stop','Stop',p.id)}${p.step_no===1&&!p.invited_at?btn('remove','Remove',p.id):''}</div>`:''}</li>`;
 lsqShell(s.name,html`<form id="lsq-people" class="lsq-form"><p class="muted">${[lsqState(s),t('{} in progress',c.waiting),t('{} done',c.done),t('{} stopped',c.stopped)].join(' · ')}</p>
<label class="lsq-field"><span>${t('Add people')}</span><textarea name="text" rows="3" placeholder="${t('One LinkedIn profile link per line, with a name and company after a comma if you like')}">${typed}</textarea></label>
<div class="lsq-add"><button type="button" class="primary" data-lsqp="add">${t('Add')}</button><label class="lsq-file"><input type="file" name="file" accept=".csv,text/csv" data-lsqp-file><span>${t('Upload a CSV')}</span></label></div>
${s.people.length?html`<ul class="lsq-list">${s.people.map(row)}</ul>`:html`<p class="muted">${t('Nobody in it yet.')}</p>`}</form>`,!typed)}
async function lsqAdd(text){const v=lsqCur=await lsqPost('linkedin_sequence_people',{id:lsqCur.id,text});lsqPeopleDraw();lsqRefresh();
 toast(v.added===v.given?t(['Added {} person.','Added {} people.'],v.added):t('Added {} of {}. The others were in it already.',v.added,v.given))}
document.addEventListener('change',async e=>{const f=e.target.closest('[data-lsqp-file]');if(!f?.files?.[0])return;const text=await f.files[0].text();f.value='';lsqWork($('[data-lsqp=add]'),()=>lsqAdd(text))});
document.addEventListener('click',async e=>{const b=e.target.closest('[data-lsqp]');if(!b)return;const act=b.dataset.lsqp;
 if(act==='add'){const x=$('#lsq-people').text;if(!x.value.trim())return x.focus();return lsqWork(b,()=>lsqAdd(x.value))}
 if(act==='remove'&&!confirm(t('Remove this person from the sequence?')))return;
 lsqWork(b,async()=>{lsqCur=await lsqPost('linkedin_sequence_person',{id:lsqCur.id,person:+b.dataset.id,do:act});lsqPeopleDraw($('#lsq-people').text.value);lsqRefresh()})});
