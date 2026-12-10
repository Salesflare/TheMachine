// A lazy part (dashboard_parts.LAZY 'browser'): Browser history's browsers on the card, and Delete shared history.
// connections-cards.js draws them and Delete only once this part is in (lazyIn('browser'), else lazyRun). Its
// pairing page under + Add is the 'browserpair' part (connections-browser-pair.js).
// The card's browsers, each with Remove; none yet: where to pair one
const browserRows=c=>html`${c.browsers?.length?html`<ul class="crm-sync-list">${c.browsers.map(b=>html`<li><b>${b.label}</b><span class="muted">${b.last_seen?htmlT('Last heard {}',time(b.last_seen,true)):t('Not heard from yet')}${b.synced===false?' · '+t('This browser only'):''}${b.other?html` · ${t(b.browse)} <button type="button" class="browser-link" data-browser-prefer="${b.other}" data-browser-device="${b.id}">${t('Change')}</button>`:''} · <button type="button" class="browser-link" data-browser-remove="${b.id}">${t('Remove')}</button></span></li>`)}</ul>`
 :html`<p class="note">${t('Install The Machine’s browser extension, then pair it from + Add, Browser history.')}</p>`}`;
// in the card's action row (connections-cards.js), after Disconnect
const browserForget=()=>html`<button type="button" class="ghost danger" data-browser-forget>${t('Delete shared history')}</button>`;
// Remove: that browser's token ends, what it brought in stays. Change: Browse with, kept by the Machine (Saved once
// stored there; machine/browser_control.py), offered only while that Chrome is connected
// Delete shared history: all the browsers shared goes from this Machine (browser_history.forget_all); Chrome keeps its own
document.addEventListener('click',async e=>{const b=e.target.closest('[data-browser-remove],[data-browser-prefer],[data-browser-forget]');if(!b)return;const p=b.dataset.browserPrefer,f='browserForget'in b.dataset;
 if(f&&!confirm(t('Delete all browser history shared with this Machine? Chrome keeps its own.')))return;
 b.disabled=true;try{await connectPost(f?'browser_history_forget':p?'browser_control_prefer':'browser_history_remove',p?{prefer:p,device:b.dataset.browserDevice}:{id:b.dataset.browserRemove});toast(t(f?'Deleted':p?'Saved':'Removed'));refresh()}catch(err){errCaught(err);toast(err.message,true);b.disabled=false}});
