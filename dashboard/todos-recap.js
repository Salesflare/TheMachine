// A lazy part (dashboard_parts.LAZY 'recap'): the weekly recap's page, Your week (#recap), the last recap as it went
// (the recap_page action, machine/app/recap_week.py): how the week went, what needs the owner, next week, the rest and
// what may stop. No row in the menu: a tapped notification, the recap's message or its email opens it. Every line opens
// what it is about and counts its kind (recapTap, shell-tabs.js).
let rcWeek=null;
function recapOpen(){const s=$('#recap');if(!s.hidden)return;
 for(const b of document.querySelectorAll('nav button[data-tab]')){b.classList.remove('active');b.setAttribute('aria-current','false')}
 $('#open-settings').setAttribute('aria-current','false');for(const x of document.querySelectorAll('main>section'))x.hidden=x!==s;
 pageMarks();tabsDue();scrollTo(0,0);recapDraw();recapLoad()}
async function recapLoad(){try{rcWeek=await request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action:'recap_page',args:{}})})}
 catch(err){errCaught(err);if(!rcWeek){setHTML($('#recap'),html`<div class="empty graph-load-failed" role="alert"><div><strong>${t('Couldn’t load this page.')}</strong></div><button type="button" data-rc-again>${t('Try again')}</button></div>`);return}toast(err.message,true)}recapDraw()}
const rcRow=x=>{const said=html`<span class="rc-t">${x.when?html`<em>${x.when}</em>`:''}<b translate="no">${x.text}</b></span>${x.tail?html`<small>${x.tail}</small>`:''}`;
 return html`<li>${x.to?html`<a href="#${x.to}" data-rc="${x.kind}">${said}</a>`:html`<span class="rc-a">${said}</span>`}</li>`};
const rcList=(title,rows,after='')=>rows?.length?html`<section class="rc-part"><h3>${title}</h3><ul class="rc-card">${rows.map(rcRow)}</ul>${after}</section>`:'';
const RC_ASK={noise:[['filter','Stop checking'],['keep','Keep checking']],snoozed:[['drop','Not needed'],['now','Do it'],['keep','Keep']]};
const RC_DONE={filtered:'No longer checked',kept:'Kept',dropped:'Not needed',started:'Started'};
const rcChoice=c=>html`<li class="rc-pick" data-rc-item="${c.id}"><span class="rc-say">${c.card?html`<a href="#card=${c.card}" data-rc="soon" translate="no">${c.title}</a>`:html`<b translate="no">${c.title}</b>`}<small>${c.where?c.where+' · ':''}<span class="rc-whole">${c.said}</span></small>${c.note?html`<small>${c.note}</small>`:''}</span>
 <div>${c.status==='open'?RC_ASK[c.kind].map(([v,l])=>html`<button type="button" data-rc-do="${v}">${t(l)}</button>`):html`<small role="status">${t(RC_DONE[c.status]||'Kept')}</small>${c.status==='filtered'?html`<button type="button" data-rc-do="undo">${t('Undo')}</button>`:''}`}</div></li>`;
function recapDraw(){const w=rcWeek,s=$('#recap');if(s.hidden)return;
 if(!w)return setHTML(s,html`<p class="muted" role="status">${t('Loading…')}</p>`);
 if(!w.lead)return setHTML(s,html`<p class="muted">${t('Your first recap shows up here. It comes once a week.')}</p>`);
 setHTML(s,html`<p class="rc-span">${w.span}</p><p class="rc-lead">${w.lead}</p>
 ${rcList(t('Needs you'),w.needs)}${rcList(t('Also needs you'),w.also,w.left?html`<p class="rc-fine"><a href="#todos">${t('+{} more',w.left)}</a></p>`:'')}
 ${rcList(t('Next week'),w.next)}${rcList(t('Also next week'),w.later)}${w.rows.map(r=>rcList(r.title,r.items))}
 ${w.choices.length?html`<section class="rc-part"><h3>${t('Still useful?')}</h3><ul class="rc-card">${w.choices.map(rcChoice)}</ul></section>`:''}`)}
$('#recap').addEventListener('click',async e=>{if(e.target.closest('[data-rc-again]')){recapDraw();recapLoad();return}
 const a=e.target.closest('[data-rc]');if(a){recapTap(a.dataset.rc);return}
 const b=e.target.closest('[data-rc-do]'),id=b?.closest('[data-rc-item]').dataset.rcItem;if(!b)return;
 for(const x of b.parentNode.querySelectorAll('button'))x.disabled=true;
 try{const r=await request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action:'recap_decide',args:{id,choice:b.dataset.rcDo,decision_id:'dashboard:'+(crypto.randomUUID?.()||Date.now())}})});
  const c=rcWeek.choices.find(x=>x.id===id);if(c)c.status=r.status;if(r.reason)toast(r.reason)}
 catch(err){errCaught(err);toast(err.message,true)}recapDraw()});
// Another page opened: its address goes, as Settings' does
$('nav').addEventListener('click',e=>{if(e.target.closest('button')?.dataset.tab&&location.hash==='#recap')history.replaceState(null,'',location.pathname+location.search)},true);
