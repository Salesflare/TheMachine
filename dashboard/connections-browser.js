// A lazy part (dashboard_parts.LAZY 'browser'): Browser history's page under + Add and its browsers on the card.
// connections-cards.js draws them only once this part is in (lazyIn('browser'), else lazyRun).
// The extension (extension/ in the repository) pairs with a one-time code from here (browser_history_pair,
// machine/sources/browser_history.py), typed in the extension with this Machine's address. No web page can message the
// extension: the person types the code. The page never handles the extension's token, only the code.
let browserCode=null,browserAsking=false;
const browserRedraw=()=>{$('#connect-add').dataset.sig='';if(connectSignin)renderConnectSignin()};
const browserCard=(k='extension')=>(state.connectors||[]).find(c=>c.transport===k);
async function browserAsk(){if(browserAsking)return;browserAsking=true;
 try{browserCode={...await connectPost('browser_history_pair',{}),at:Date.now()}}catch(err){errCaught(err);toast(err.message,true)}finally{browserAsking=false;browserRedraw()}}
// Obsidian (machine/sources/obsidian.py): The Machine desktop app reads the vault, so this page says where; Other ways
// starts its setup here (obsidian_local.connect: Obsidian Sync, or a folder on a self-hosted Machine's computer)
function desktopBody(back){const card=browserCard('obsidian-desktop');
 return html`<ol class="browser-steps"><li><a href="https://themachine.computer/help/obsidian" target="_blank" rel="noopener">${t('Install The Machine desktop app on the computer with your vault.')}</a></li><li>${t('In its Settings, pick your Obsidian vault.')}</li></ol>
<div class="actions browser-actions">${card?html`<button type="button" data-connect-card="${card.id}">${t('Open its card')}</button>`:''}<button type="button" data-connect="obsidian">${t('Other ways')}</button>${back}</div>
<p class="muted">${t('Read only. Personal until you switch it to Work on its card.')}</p>`}
function browserBody(back,s){if(s.source=='obsidian')return desktopBody(back);const card=browserCard(),live=card?.browsers||[];
 const fresh=browserCode&&Date.now()-browserCode.at<(browserCode.expires_in||600)*1000-30e3;
 if(!fresh){browserAsk();return html`<p class="muted">${t('Making a code…')}</p><div class="actions">${back}</div>`}
 return html`${live.length?html`<p class="note sent-ok">${t('Connected: {}',live.map(b=>b.label).join(', '))}</p>`:''}
<ol class="browser-steps"><li><a href="https://themachine.computer/help/browser#before-it-s-in-the-store" target="_blank" rel="noopener">${t('Install The Machine’s browser extension.')}</a></li><li>${t('In the extension, enter this address and code:')}</li></ol>
${browserCode.address?html`<p class="browser-address" translate="no">${browserCode.address}</p>`:''}<p class="browser-code" translate="no">${browserCode.code}</p>
<div class="actions browser-actions"><button type="button" data-copy-command="${browserCode.code}">${t('Copy code')}</button>${card?html`<button type="button" data-connect-card="${card.id}">${t('Open its card')}</button>`:''}${back}</div>
<p class="muted">${t('It works for 10 minutes, once. Personal by default: switch it to Work on its card.')}</p>`}
// The card's browsers, each with Remove; none yet: where to pair one
const browserRows=c=>c.browsers?.length?html`<ul class="crm-sync-list">${c.browsers.map(b=>html`<li><b>${b.label}</b><span class="muted">${b.last_seen?htmlT('Last heard {}',time(b.last_seen,true)):t('Not heard from yet')}${b.synced===false?' · '+t('This browser only'):''} · <button type="button" class="browser-link" data-browser-remove="${b.id}">${t('Remove')}</button></span></li>`)}</ul>`
 :html`<p class="note">${t('Install The Machine’s browser extension, then pair it from + Add, Browser history.')}</p>`;
document.addEventListener('click',async e=>{const b=e.target.closest('[data-browser-remove]');if(!b)return;
 // Remove: that browser's token ends, what it brought in stays
 b.disabled=true;try{await connectPost('browser_history_remove',{id:b.dataset.browserRemove});toast(t('Removed'));refresh()}catch(err){errCaught(err);toast(err.message,true);b.disabled=false}});
