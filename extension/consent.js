// The disclosure page: nothing is read before Agree. Agree asks the browser for the history permission (it is
// optional: the extension holds none before this), then the settings page opens to connect a Machine with its code.
const ext = typeof browser !== 'undefined' ? browser : chrome;
const note = document.getElementById('note');
const ask = (op, args) => ext.runtime.sendMessage({op, args});

document.getElementById('agree').addEventListener('click', () => {
  // At once, while the click still counts (Firefox)
  ext.permissions.request({permissions: ['history']}).then(async granted => {
    if (!granted) {
      note.textContent = 'Without access to your history the extension can’t do anything. Nothing was read.';
      return;
    }
    await ask('consent');
    location.href = 'options.html';
  });
});

document.getElementById('decline').addEventListener('click', async () => {
  await ask('withdraw');
  note.textContent = 'Nothing was read. You can remove the extension, or agree later from its button.';
});
