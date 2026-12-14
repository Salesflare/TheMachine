// The lazy part 'imessagepair' (dashboard_parts.LAZY), drawn like Obsidian's page, set up from the desktop app too:
// iMessage's page under + Add (machine/sources/imessage.py). On a self-hosted Machine on a Mac, Set up reads Messages
// right here once it has Full Disk Access (imessage.connect checks); anywhere else the desktop app on the Mac brings it in.
const imWay=(h,body)=>html`<section class="im-way"><h4>${h}</h4>${body}</section>`;
function imessageBody(back){const card=(state.connectors||[]).find(c=>c.service==='imessage'&&!c.replaced_by),src=(connectList?.sources||[]).find(x=>x.service==='imessage')||{};
 return html`${src.mac?imWay(t('This Mac'),html`<p>${t('Give your Machine Full Disk Access: System Settings, Privacy & Security, Full Disk Access.')}</p><button type="button" data-im-setup>${t('Set up')}</button>`):''}
${imWay(src.mac?t('Or the desktop app'):t('Desktop app on your Mac'),html`<ol><li><a href="https://themachine.computer/help/imessage" target="_blank" rel="noopener">${t('Install The Machine desktop app on your Mac.')}</a></li><li>${t('In its Settings, turn on iMessage.')}</li><li>${t('Give it Full Disk Access, as it shows you.')}</li></ol>`)}
<section class="im-way"><div class="actions">${card?html`<button type="button" data-connect-card="${card.id}">${t('Open its card')}</button>`:''}${back}</div></section><p class="muted">${src.replaces?t('Takes over from your own iMessage connector. What it brought in stays.'):t('Personal until you switch it to Work on its card. Replies wait for your OK.')}</p>`}
document.addEventListener('click',e=>{if(e.target.closest('[data-im-setup]')){connectSignin=null;connectStart('imessage',0,{form:true})}});
