// What comes near among what the owner bought or pays for (state.near, machine/admin/near.py, flag admin): one quiet line each over the
// to-dos, two a day at most, in the look of a trip's (todos-trips.css). No to-do, no count, no notification. A press opens it in Admin;
// × closes it for good. Being on the screen once is enough: it doesn't come back the next day. A lazy part (dashboard_parts.LAZY 'near').
const NEAR_ICON='<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="5.5" width="16" height="14.5" rx="2"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4"/></svg>';
let nearTold='';
const nearDay=v=>{const today=localDay(new Date()),next=new Date();next.setDate(next.getDate()+1);return v===today?t('today'):v===localDay(next)?t('tomorrow'):shortDay(v)};
const nearSays=x=>({return:t('Can be returned until {}',nearDay(x.day)),warranty:t('Under warranty until {}',nearDay(x.day)),voucher:t('Voucher, valid until {}',nearDay(x.day)),
 inspection:t('Check again by {}',nearDay(x.day)),notice:t('Cancel by {}',nearDay(x.day))}[x.kind]);
function nearLines(){const today=localDay(new Date()),all=state.near.filter(x=>x.day>=today&&(scopeFilter==='all'||(x.side!=='work')===(scopeFilter==='personal')));if(!all.length)return '';
 if(nearTold!==today&&!document.hidden){nearTold=today;setTimeout(()=>sharePost('admin_page',{op:'shown'}).catch(()=>{nearTold=''}),1500)}
 return html`<div class="trip-lines">${all.map(x=>html`<div class="trip-line">${raw(NEAR_ICON)}<a href="#admin" data-near="${x.id}" data-near-in="${x.section}"><b translate="no">${x.name}</b><span>${nearSays(x)}</span></a><button type="button" class="setup-x" data-near-x="${x.id}" data-near-kind="${x.kind}" aria-label="${t('Close')}" title="${t('Close')}">${raw(SETUP_X)}</button></div>`)}</div>`}
document.addEventListener('click',async e=>{const a=e.target.closest('[data-near]');if(a){self.puWant={id:a.dataset.near,section:a.dataset.nearIn};return}
 const b=e.target.closest('[data-near-x]');if(!b)return;const had=state.near;state.near=had.filter(x=>x.id!==b.dataset.nearX);render();
 try{await sharePost('admin_page',{op:'close',id:b.dataset.nearX,kind:b.dataset.nearKind})}catch(err){errCaught(err);state.near=had;toast(err.message,true);render()}});
