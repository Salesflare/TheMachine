// A lazy part (dashboard_parts.LAZY 'lsq'): LinkedIn sequences on the LinkedIn card (linkedin_sequences.py,
// machine/app/linkedin_sequences.py), there while the config flag linkedin_sequences is on: the welcome's part hands the
// card over (liwBox). Each sequence with its people in progress, done and stopped and its next planned send, and the
// account-wide limits once. A sequence's editor, its people and the limits open in a dialog of a part of its own
// ('lsqform': connections-li-seq-form.js; its people 'lsqpeople': connections-li-seq-people.js).
let lsq=null;
const lsqSet=v=>{lsq=v;connCardsDraw()};
async function lsqPost(action,args={}){const v=await connectPost(action,args);if(v.sequences)lsqSet(v);return v}  // throws what is refused: the window shows it (lsqFail)
const lsqWhen=at=>!at?'':new Date(at).toDateString()===new Date().toDateString()?fmtHM(at):localeDate(at,DL,{weekday:'short'})+' '+fmtHM(at);
const lsqState=s=>t(s.state==='on'?'On':s.state==='paused'?'Paused':'Off');
function lsqBox(){if(!lsq){if(lsq===null){lsq=false;connectPost('linkedin_sequences_view').then(lsqSet,e=>{lsq=null;errCaught(e)})}return html`<p class="muted">${t('Loading LinkedIn sequences…')}</p>`}
 const L=lsq.limits,btn=(act,label,id='')=>html`<button type="button" class="head-link" data-lsq="${act}" data-id="${id}">${t(label)}</button>`;
 const row=s=>{const c=s.counts;return html`<li class="lsq-row"><div class="lsq-name"><b>${s.name}</b><small class="muted">${[lsqState(s),t('{} in progress',c.waiting),t('{} done',c.done),t('{} stopped',c.stopped)].join(' · ')}</small>
<small class="muted">${s.state==='on'&&s.next_at?t('Next send {}',lsqWhen(s.next_at)):s.why||''}</small></div><div class="sf-actions">${btn('people','People',s.id)}${btn('edit','Edit',s.id)}</div></li>`};
 return html`<div class="lsq-card"><div class="lsq-head"><b>${t('LinkedIn sequences')}</b>${btn('new','New sequence')}</div>
${lsq.sequences.length?html`<ul class="lsq-list">${lsq.sequences.map(row)}</ul>`:html`<p class="muted">${t('No sequences yet.')}</p>`}
<p class="muted lsq-limits"><small>${t('Account limits: {} invites and {} messages a day.',L.invites_day,L.messages_day)}</small> ${btn('limits','Limits')}</p></div>`}
document.addEventListener('click',e=>{const b=e.target.closest('[data-lsq]');if(!b)return;const act=b.dataset.lsq,id=+b.dataset.id||null;
 lazyRun('lsqform',()=>act==='people'?lazyRun('lsqpeople',()=>lsqPeople(id)):act==='limits'?lsqLimits():act==='new'?lsqNew():lsqEdit(id))});
