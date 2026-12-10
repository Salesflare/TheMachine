// The disclosure page: nothing starts before Agree. Someone who agreed before to history only comes here to turn
// browsing on; Decline then leaves their history as it was. Agree only records it, then the settings page opens to connect a
// Machine with its code. Browser history stays off until the person turns on Share browser history there, which asks
// the browser for the history permission (optional_permissions).
const ext = typeof browser !== 'undefined' ? browser : chrome;
const note = document.getElementById('note');
const ask = (op, args) => ext.runtime.sendMessage({op, args});
// Firefox has no chrome.debugger: there it only sends history
if (!ext.debugger) document.querySelectorAll('.control-only').forEach(el => { el.hidden = true; });

document.getElementById('agree').addEventListener('click', async () => {
  await ask('consent');
  location.href = 'options.html';
});

document.getElementById('decline').addEventListener('click', async () => {
  // Agreed before to history only: that stays as it is, browsing stays off
  if ((await ext.storage.local.get(['consent'])).consent) {
    location.href = 'options.html';
    return;
  }
  await ask('withdraw');
  note.textContent = 'Nothing was read. You can remove the extension, or agree later from its button.';
});
