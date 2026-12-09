// A lazy part (dashboard_parts.LAZY 'browserpair'): Browser history's pairing page under + Add; not in 'browser'
// (its browsers on the card), which is at its budget. connections-cards.js draws it only once this part is in
// (lazyIn('browserpair'), else lazyRun).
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
