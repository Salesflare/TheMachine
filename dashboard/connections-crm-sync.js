// A lazy part (dashboard_parts.LAZY 'crmsync'): Update contact details, a section of the Salesforce card
// (connectors/salesforce.py card, machine/people/crm_sync.py): off until the owner turns it on, and only after they saw what it would
// change (Show what would change, then Turn on). On, it lists the last contacts it updated.
const sfPreview={};
function crmChanges(items){return html`<ul class="crm-sync-list">${items.map(i=>html`<li><b>${i.name}</b>${i.changes.map(x=>html`<span class="crm-sync-change"><span>${x.label}</span>: ${x.new}${x.old?html` <small class="muted">${t('(was {})',x.old)}</small>`:''}</span>`)}</li>`)}</ul>`}
function crmSyncBox(c){const v=c.crm_sync||{},id=c.id,p=sfPreview[id];if(c.shared_by||v.can_write===false)return'';
 const btn=(act,label,cls='head-link')=>html`<button type="button" class="${cls}" data-crm-sync="${act}" data-account="${id}">${label}</button>`,fold=(meta,body)=>connFold('crm-'+id,t('Update contact details'),meta,'',html`<div class="crm-sync">${body}</div>`);
 if(v.contact_sync)return fold(v.contact_failed?[t('on'),t('{} not updated',v.contact_failed)]:[t('on')],html`<p class="note crm-sync-line">Updates contact details in Salesforce.</p>${(v.contact_updates||[]).length?crmChanges(v.contact_updates):''}${v.contact_failed?html`<details class="crm-sync-refused"><summary class="muted crm-sync-aside">${t(['{} contact not updated: Salesforce refused the change','{} contacts not updated: Salesforce refused the change'],v.contact_failed)}</summary>${(v.contact_refused||[]).length?html`<ul class="crm-sync-list">${v.contact_refused.map(r=>html`<li><b>${r.name}</b><span class="muted">${r.why}</span></li>`)}</ul>`:''}</details>`:''}<div class="sf-actions">${btn('off','Turn off')}</div>`);
 if(p)return fold([t('off')],html`<p class="note crm-sync-line">${p.length?t(['Turning it on now changes {} contact:','Turning it on now changes {} contacts:'],p.length):'Nothing to change right now. It checks again every few hours.'}</p>${p.length?crmChanges(p):''}<div class="sf-actions">${btn('on','Turn on','primary')}${btn('cancel','Not now')}</div>`);
 return fold([t('off')],html`<p class="muted crm-sync-line">It can keep job titles, phone numbers and LinkedIn links current in Salesforce.</p><div class="sf-actions">${btn('preview','Show what would change')}</div>`)}
document.addEventListener('click',async e=>{const b=e.target.closest('[data-crm-sync]');if(!b)return;const act=b.dataset.crmSync,id=b.dataset.account;
 if(act==='cancel'){delete sfPreview[id];await refresh();return}
 b.disabled=true;try{const r=await connectPost('connector_contact_sync',{account:id,do:act});
  if(act==='preview')sfPreview[id]=r.changes||[];else delete sfPreview[id];
  if(act!=='preview')toast(act==='on'?'On. It updates these contacts in a moment.':'Off. It no longer changes Salesforce.');await refresh()}catch(err){errCaught(err);toast(err.message,true)}finally{b.disabled=false}});
