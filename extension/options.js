// The settings page: connect to a Machine with the code its Connections page shows, the synced-devices switch,
// pause, excluded sites, and withdrawing the agreement. It only reads the extension's state; every change goes to the
// background (background.js OPS), which makes it in turn with the reads and sends.
/* global Sync */
const ext = typeof browser !== 'undefined' ? browser : chrome;
const $ = id => document.getElementById(id);
const ask = (op, args) => ext.runtime.sendMessage({op, args});

const api = {
  storage: {get: keys => ext.storage.local.get(keys), set: () => Promise.reject(new Error('the background writes'))},
  now: () => Date.now(),
};

const ERRORS = {
  address: 'That address isn’t a Machine’s. Check it and try again.',
  code: 'That code didn’t work. Ask your Machine for a new one.',
  signed_out: 'Sign in to your Machine in this browser, then try again.',
  offline: 'Your Machine didn’t answer. Try again in a minute.',
  machine: 'Your Machine couldn’t connect this browser. Try again in a minute.',
  permission: 'The extension needs your permission to reach that address.',
  paired: 'This browser already sends to a Machine. Disconnect it first.',
  consent: 'Agree to what this extension sends first.',
};
const ENDED = {
  unknown_browser: 'Your Machine no longer knows this browser. Connect it again.',
  turned_off: 'Browser history was disconnected on your Machine. Connect it again.',
  address: "That address can't be a Machine's, so this browser was disconnected. Connect it to your Machine's address.",
};

function when(ms) {
  return ms ? new Date(ms).toLocaleString([], {dateStyle: 'medium', timeStyle: 'short'}) : '';
}

async function render() {
  const state = await Sync.load(api);
  $('needs-consent').hidden = !!state.consent;
  $('connect').hidden = !state.consent || !!state.link;
  $('connected').hidden = !state.consent || !state.link;
  for (const id of ['settings', 'exclusions', 'withdraw-box']) $(id).hidden = !state.consent;
  if (state.link) {
    $('machine').textContent = new URL(state.link.machine).host;
    $('last').textContent = state.status.last_sent ? 'Last sent ' + when(state.status.last_sent) + '.'
      : state.status.error ? 'Your Machine didn’t answer yet. The extension tries again by itself.' : 'Nothing sent yet.';
    $('dropped').hidden = !state.dropped;
    if (state.dropped) $('dropped').textContent = state.dropped.count + ' older visits were left out because too many waited to be sent.';
  } else if (state.status.ended) {
    $('pair-note').textContent = ENDED[state.status.ended] || '';
  }
  const hosts = [...new Set(Object.values(state.revokes).map(r => r.host))];
  $('revoke-note').hidden = !hosts.length;
  if (hosts.length) {
    $('revoke-note').textContent = 'Removing this browser from ' + hosts.join(', ') + ' didn’t finish yet. The extension tries again by itself.';
  }
  $('synced').checked = !!state.settings.synced;
  $('paused').checked = !!state.settings.paused;
  const list = $('excluded');
  list.textContent = '';
  for (const domain of state.settings.exclusions) {
    const li = document.createElement('li');
    const name = document.createElement('span');
    name.textContent = domain;
    const remove = document.createElement('button');
    remove.textContent = 'Include again';
    remove.addEventListener('click', async () => {
      await ask('include', {domain});
      render();
    });
    li.append(name, remove);
    list.append(li);
  }
}

// Where the history goes, shown before Connect
$('address').addEventListener('input', () => {
  const machine = Sync.machineAddress($('address').value);
  $('destination').hidden = !machine;
  if (machine) $('destination').textContent = 'This browser’s history will go to ' + machine.host + '.';
});

$('pair-form').addEventListener('submit', event => {
  event.preventDefault();
  const note = $('pair-note');
  const machine = Sync.machineAddress($('address').value);
  if (!machine) { note.textContent = ERRORS.address; return; }
  if (!Sync.pairCode($('code').value)) { note.textContent = ERRORS.code; return; }
  const code = $('code').value;
  // Asked for at once, while the click still counts (Firefox): a Machine of their own, that one address only
  // (optional_host_permissions, Sync.originPattern); a hosted Machine's is in the manifest already
  ext.permissions.request({origins: [Sync.originPattern(machine.origin)]}).then(async allowed => {
    if (!allowed) { note.textContent = ERRORS.permission; return; }
    note.textContent = 'Connecting to ' + machine.host + '…';
    const answer = await ask('pair', {address: machine.url, code,
      label: Sync.browserLabel(navigator.userAgent, navigator.userAgentData && navigator.userAgentData.brands)});
    const error = !answer || !answer.ok ? 'machine' : answer.result && answer.result.error;
    note.textContent = error ? ERRORS[error] || ERRORS.machine : '';
    render();
  });
});

$('disconnect').addEventListener('click', async () => {
  await ask('disconnect');
  render();
});

$('synced').addEventListener('change', async () => {
  await ask('synced', {synced: $('synced').checked});
  render();
});

$('paused').addEventListener('change', async () => {
  await ask('pause', {paused: $('paused').checked});
  render();
});

$('exclude-form').addEventListener('submit', async event => {
  event.preventDefault();
  if ((await ask('exclude', {domain: $('domain').value})).result) $('domain').value = '';
  render();
});

$('withdraw').addEventListener('click', async () => {
  await ask('withdraw');
  render();
});

ext.storage.onChanged.addListener(render);
render();
