// A lazy part (dashboard_parts.LAZY 'routinetodos'): todos-cards.js draws a cleanup to-do through lazyIn('routinetodos'),
// its plain text until this part is in. Its to-do has no Do it or Ask for changes (todos-cards.js choices).
// A routine template's cleanup (machine/routines/mail_cleanup.py): a row per newsletter or spam mail with Keep or Unsubscribe (Not spam or
// Spam), kept here until the one confirm; nothing changes before it. Then each row says how it went, and the "Pick …"
// lead gives way to the to-do's Finished line (todos-cards.js cleanupSettled).
const cleanupPicks=new Map();
// the to-do's picks so far: an open item's pick (Spam, for a sender marked as spam before: mail_cleanup.spam_candidates)
// comes picked once, and stays the owner's to change ('' when they unpick it)
const cleanupPicksOf=s=>{const p=cleanupPicks.get(s.id)||{};for(const i of s.cleanup.items)if(i.state==='open'&&i.pick&&!(i.n in p))p[i.n]=i.pick;cleanupPicks.set(s.id,p);return p};
const CLEAN_DONE={one_click:'Unsubscribed',mailto:'Unsubscribed',page:'Unsubscribed',junk:'Moved to Junk',spam:'Marked as spam'};
// unsubscribe_page.REASONS; group: through a group, no way of the sender's own (mail_cleanup.record), its mail opens instead
const CLEAN_WHY={login:'Needs a login',captcha:'Has a captcha',choices:'Asks for choices',unclear:'Couldn’t finish it',browser:'Couldn’t open it',group:'Came through a group'};
// in_mail: spam in read-only Gmail, the owner marks it there
const cleanupOut=(href,label,why,i,hand='Unsubscribe by hand')=>html`<span class="cl-end cl-yours">${why?html`<small>${t(why)}</small>`:''}${href?html`<a href="${safeURL(href)}" target="_blank" rel="noreferrer">${t(label)} ↗</a>`:i.event?html`<button type="button" class="cl-hand" data-cl-open="${i.event}" data-cl-title="${i.title||i.from}">${t(hand)}</button>`:t(hand)}</span>`;
function cleanupRow(s,news,i){const p=cleanupPicksOf(s)[i.n]||'',pick=(to,label)=>html`<button type="button" data-cl="${s.id}" data-cl-n="${i.n}" data-cl-to="${to}" aria-pressed="${p===to}">${t(label)}</button>`;
 const end=i.state==='open'&&!closed(s)?html`<span class="cl-pick" role="group" aria-label="${i.from}">${pick('keep',news?'Keep':'Not spam')}${pick('go',news?'Unsubscribe':'Spam')}</span>`
  :i.state==='done'?html`<span class="cl-end ok">${t(CLEAN_DONE[i.how]||'Done')}</span>`:i.state==='kept'?html`<span class="cl-end">${t(news?'Kept':'Not spam')}</span>`
  :i.state==='yours'&&i.how==='in_mail'?cleanupOut(i.link,'Mark as spam in Gmail','',i,'Mark as spam yourself')
  :i.state==='yours'?cleanupOut(i.link,'Open unsubscribe page',CLEAN_WHY[i.how],i)
  :i.state==='failed'?html`<span class="cl-end bad">${t('Didn’t work')}</span>`:i.state==='unknown'?html`<span class="cl-end">${t('Sent, not confirmed')}</span>`:i.state==='working'?html`<span class="cl-end">${t('Working…')}</span>`:'';
 const what=html`<b translate="no">${i.from}</b><span class="cl-sub${news?'':html` cl-why`}" translate="no">${i.count>1?t('{} emails · {}',i.count,i.why||i.title):i.why||i.title}</span>`;
 // sender and subject open its kept mail in the viewer, read only
 return html`<li class="cl-row">${i.event?html`<button type="button" class="cl-what cl-open" data-cl-open="${i.event}"${news?'':html` data-cl-local`} data-cl-title="${i.title||i.from}">${what}</button>`:html`<div class="cl-what">${what}</div>`}${end}</li>`}
function cleanupBox(s){const c=s.cleanup,news=c.kind==='newsletters',picks=cleanupPicksOf(s),go=Object.values(picks).filter(v=>v==='go').length,open=!closed(s)&&c.items.some(i=>i.state==='open');
 return html`${open?html`<p class="cl-lead">${codeText(s.body).split('\n\n')[0]}</p>`:''}<ul class="cl-list">${c.items.map(i=>cleanupRow(s,news,i))}</ul>${open?html`<p class="fine cl-fine">${t(news?'Unsubscribe uses the list’s own link or unsubscribe email.':c.items.some(i=>i.state==='open'&&i.plan==='in_mail')?'Gmail is read-only here, so Spam gives a link to mark it in Gmail.':'Spam moves it to your spam folder.')}</p>
  <p class="cl-acts"><button type="button" class="primary" data-cl-go="${s.id}"${Object.values(picks).some(Boolean)?'':html` disabled`}>${go?t(news?'Unsubscribe from {}':'Mark {} as spam',go):t('Save picks')}</button>${c.items.filter(i=>i.state==='open').length>1&&c.items.some(i=>i.state==='open'&&!picks[i.n])?html`<button type="button" class="link" data-cl-all="${s.id}">${t(news?'Unsubscribe from all':'Mark all as spam')}</button>`:''}</p>`:''}`}
document.addEventListener('click',async e=>{const o=e.target.closest('[data-cl-open]');if(o){e.preventDefault();openEvent(o.dataset.clOpen,o.dataset.clTitle,{local:'clLocal' in o.dataset,read:true});return}  // spam: no remote images
 const b=e.target.closest('[data-cl],[data-cl-go],[data-cl-all]');if(!b)return;e.preventDefault();
 const id=b.dataset.cl||b.dataset.clGo||b.dataset.clAll,s=(state.suggestions||[]).find(x=>x.id===id);if(!s?.cleanup)return;const picks=cleanupPicksOf(s);
 if(!b.dataset.clGo){if(b.dataset.clAll)s.cleanup.items.filter(i=>i.state==='open').forEach(i=>picks[i.n]='go');else if(picks[b.dataset.clN]===b.dataset.clTo)picks[b.dataset.clN]='';else picks[b.dataset.clN]=b.dataset.clTo;
  cleanupPicks.set(id,picks);render();return}
 b.disabled=true;try{await request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action:'routine_cleanup',args:{suggestion_id:id,picks}})});cleanupPicks.delete(id);await refresh()}
 catch(err){errCaught(err);toast(err.message,true);b.disabled=false}});
// The first to-do of a routine that was turned on for a new person (machine/routines/defaults.py): Turn off, right here
const turnedOn=r=>html`<div class="card-source"><p class="source">${htmlT('The Machine turned on {} for you.',html`<a class="rt-link" href="#routines/${r.id}" translate="no">${r.name}</a>`)} <button type="button" class="link" data-turned-off="${r.id}">${t('Turn off')}</button></p></div>`;
document.addEventListener('click',async e=>{const b=e.target.closest('[data-turned-off]');if(!b)return;b.disabled=true;const id=b.dataset.turnedOff;
 try{await repeatPost('routine_state',{id,to:'stop'});for(const s of state.suggestions)if(s.turned_on?.id===id)delete s.turned_on;if(typeof routinesAt!=='undefined')routinesAt=0;render();toast(t('Routine stopped'))}
 catch(err){errCaught(err);toast(err.message,true);b.disabled=false}});
