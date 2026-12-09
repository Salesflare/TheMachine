// A lazy part (dashboard_parts.LAZY 'browser'): Browser history's page under + Add and its browsers on the card.
// connections-cards.js draws them only once this part is in (lazyIn('browser'), else lazyRun).
// The extension (extension/ in the repository) pairs with a one-time code from here (browser_history_pair,
// machine/sources/browser_history.py), typed in the extension with this Machine's address. No web page can message the
// extension: the person types the code. The page never handles the extension's token, only the code.
let browserCode=null,browserAsking=false;
const browserRedraw=()=>{$('#connect-add').dataset.sig='';connectSignin&&renderConnectSignin()};
async function browserAsk(){if(browserAsking)return;browserAsking=true;
 try{browserCode={...await connectPost('browser_history_pair',{}),at:Date.now()}}catch(err){errCaught(err);toast(err.message,true)}finally{browserAsking=false;browserRedraw()}}
function browserBody(back){const card=(state.connectors||[]).find(c=>c.transport=='extension'),live=card?.browsers||[];
 const fresh=browserCode&&Date.now()-browserCode.at<(browserCode.expires_in||600)*1000-30e3;
 if(!fresh){browserAsk();return html`<p class="muted">${t('Making a code…')}</p><div class="actions">${back}</div>`}
 return html`${live.length?html`<p class="note sent-ok">${t('Connected: {}',live.map(b=>b.label).join(', '))}</p>`:''}
<ol class="browser-steps"><li><a href="https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja" target="_blank" rel="noopener">${t('Install The Machine’s browser extension.')}</a></li><li>${t('In the extension, enter this address and code:')}</li></ol>
${browserCode.address?html`<p class="browser-address" translate="no">${browserCode.address}</p>`:''}<p class="browser-code" translate="no">${browserCode.code}</p>
<div class="actions browser-actions"><button type="button" data-copy-command="${browserCode.code}">${t('Copy code')}</button>${card?html`<button type="button" data-connect-card="${card.id}">${t('Open its card')}</button>`:''}${back}</div>
<p class="muted">${t('It works for 10 minutes, once. Personal by default: switch it to Work on its card.')}</p>`}
// The card's browsers, each with Remove; none yet: where to pair one
const browserRows=c=>c.browsers?.length?html`<ul class="crm-sync-list">${c.browsers.map(b=>html`<li><b>${b.label}</b><span class="muted">${b.last_seen?htmlT('Last heard {}',time(b.last_seen,true)):t('Not heard from yet')}${b.synced===false?' · '+t('This browser only'):''}${b.other?html` · ${t(b.browse)} <button type="button" class="browser-link" data-browser-prefer="${b.other}" data-browser-device="${b.id}">${t('Change')}</button>`:''} · <button type="button" class="browser-link" data-browser-remove="${b.id}">${t('Remove')}</button></span></li>`)}</ul>`
 :html`<p class="note">${t('Install The Machine’s browser extension, then pair it from + Add, Browser history.')}</p>`;
// Remove: that browser's token ends, what it brought in stays. Change: Browse with, kept by the extension
// (machine/browser_control.py), so offered only while that Chrome is connected
document.addEventListener('click',async e=>{const b=e.target.closest('[data-browser-remove],[data-browser-prefer]');if(!b)return;const p=b.dataset.browserPrefer;
 b.disabled=true;try{await connectPost(p?'browser_control_prefer':'browser_history_remove',p?{prefer:p,device:b.dataset.browserDevice}:{id:b.dataset.browserRemove});p||toast(t('Removed'));refresh()}catch(err){errCaught(err);toast(err.message,true);b.disabled=false}});
