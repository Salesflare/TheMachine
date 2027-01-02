// A lazy part (dashboard_parts.LAZY 'matter', drawn through matterBox in todos-cards.js): a to-do with everything one change touches
// (machine/store/matters.py). A line per thing with its own step: See message opens exactly that one, whole, with its Send under it; Not
// needed puts only that line aside (Undo beside it). What isn't sure is a question to the owner. One main button: the first line left.
const MT_DID={create:'Added',update:'Saved',delete:'Deleted'};
// What the button opens, never what it would do: nothing goes out before it was read there (matters.refuse holds the same)
const mtLabel=a=>a.kind==='calendar'?'See change':[...PERSON_SENDS,'email_demo'].includes(a.kind)||a.message?'See message':'See details';
function mtStep(s,a,lead){const cls=lead?'primary':'',name=html` aria-label="${t(mtLabel(a))}${a.to_name?`, ${a.to_name}`:a.title?`, ${a.title}`:''}"`;
 return a.kind==='open'?html`<a class="mt-go" href="${safeURL(a.url)}" target="_blank" rel="noreferrer">${a.label} ↗</a>`
  :html`<button type="button" class="${cls} mt-go" data-id="${s.id}" data-smart="${a.revision}"${name}>${t(mtLabel(a))}</button>`}
function mtLine(s,p,a,lead){const st=a?.state||{},busy=['queued','sending'].includes(st.status),went=p.state==='sent'||st.status==='sent',say=(to,label)=>html`<button type="button" class="link mt-say" data-mt="${s.id}" data-mt-line="${p.id}" data-mt-to="${to}">${t(label)}</button>`,
 // A question: its own choices, each shown by what it does, or It's fine and Change it. Choosing sends nothing
 picks=()=>(p.picks||[{label:t('It’s fine'),to:'done'},{label:t('Change it'),to:'waiting'}]).map((c,n)=>html`<button type="button" class="${n?'link':''} ${n?'mt-say':'mt-go'}" data-mt="${s.id}" data-mt-line="${p.id}" data-mt-to="${c.to}" data-mt-pick="${n}">${c.label}</button>`);
 const end=went?html`<span class="mt-end sent-ok">${t(a?.kind==='calendar'?MT_DID[a.op]:'Sent')}${p.at?html` · ${time(p.at,true)}`:''}</span>`
  :busy?html`<span class="mt-end">${t(a.kind==='calendar'?'Changing the calendar…':'Sending…')}</span>`
  :p.state==='skipped'?html`<span class="mt-end">${t('Not needed')}</span>${say('open','Undo')}`
  :p.state==='done'?html`<span class="mt-end">${t('Done')}</span>`
  :p.ask&&p.state==='open'?picks()
  :html`${a?mtStep(s,a,lead):''}${p.id?say('skipped','Not needed'):''}`;
 return html`<li class="mt-line${p.picks?.length>2&&p.ask&&p.state==='open'?' mt-wide':''}${went||['skipped','done'].includes(p.state)?' mt-over':''}"><p class="mt-what" translate="no">${p.text}${!went&&!busy&&st.error?html`<span class="mt-bad" role="alert">${st.error}</span>`:''}</p><div class="mt-acts">${end}</div></li>`}
function matterBox(s){if(closed(s))return '';
 const steps=taskActions(s),of=id=>steps.find(a=>a.part===id),lines=[...s.matter.parts.map(p=>[p,of(p.id)]),...steps.filter(a=>!a.part).map(a=>[{text:a.label,state:'open'},a])];
 const free=([p,a])=>a&&a.kind!=='open'&&!(p.ask&&p.state==='open')&&['open','waiting'].includes(p.state)&&!['queued','sending','sent'].includes(a.state?.status),lead=lines.find(free),over=([p])=>['sent','done','skipped'].includes(p.state);
 // What still needs something first, then the questions, then what is settled
 lines.sort((x,y)=>over(x)-over(y)||!!x[0].ask-!!y[0].ask);
 return html`${s.body?html`<p class="mt-lead" translate="no">${s.body}</p>`:''}<ul class="mt-list">${lines.map(r=>mtLine(s,r[0],r[1],r===lead))}</ul>`}
document.addEventListener('click',async e=>{const b=e.target.closest('[data-mt]');if(!b)return;b.disabled=true;
 try{await sharePost('matter_line',{suggestion_id:b.dataset.mt,part:b.dataset.mtLine,to:b.dataset.mtTo,...b.dataset.mtPick?{pick:+b.dataset.mtPick}:{}});await refresh()}catch(err){errCaught(err);b.disabled=false;toast(err.message,true)}});
