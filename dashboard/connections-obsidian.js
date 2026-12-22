// A lazy part (dashboard_parts.LAZY 'obsidian'): Obsidian's page under + Add, every way in at once.
// connections-cards.js draws it only once this part is in (lazyIn('obsidianpair'), else lazyRun).
// Obsidian Sync and a folder start their setup here: obsidian_local.connect, the way answered by connect_form. The
// desktop app (machine/sources/obsidian.py) is set up in the app, so its steps say where. A folder on the Machine's
// computer only where there is one: a self-hosted Machine.
const obWay=(h,l,w)=>html`<section class="ob-way"><h4>${h}</h4>${w?html`<p>${l}</p><button type="button" data-ob="${w}">${t('Set up')}</button>`:l}</section>`;
function obsidianBody(back){const card=(state.connectors||[]).find(c=>c.transport==='obsidian-desktop');
 return html`${obWay('Obsidian Sync',t('If you pay for Obsidian Sync.'),'sync')}
${obWay(t('Desktop app'),html`<ol><li><a href="https://themachine.computer/help/obsidian" target="_blank" rel="noopener">${t('Install The Machine desktop app on the computer with your vault.')}</a></li><li>${t('In its Settings, pick your Obsidian vault.')}</li></ol>`)}
${state.manage_url?'':obWay(t('A folder on this computer'),t('A vault already on your Machine.'),'folder')}
<section class="ob-way"><div class="actions">${card?html`<button type="button" data-connect-card="${card.id}">${t('Open its card')}</button>`:''}${back}</div></section><p class="muted">${t('Personal until you switch it to Work on its card. To edit notes, turn on “Edit notes you approve” there.')}</p>`}
// Set up: its setup's run takes the page over at once (connectStart); one started again replaces it there
document.addEventListener('click',e=>{const w=e.target.closest('[data-ob]');if(w){connectSignin=null;connectStart('obsidian',0,{form:true,answers:{way:w.dataset.ob}})}});
