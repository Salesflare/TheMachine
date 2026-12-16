// The settings page: connect to a Machine with the code its Connections page shows, Browse with and Stop (control.js),
// Share browser history (asks the browser for the history permission when turned on, gives it back when turned off),
// the synced-devices switch, pause, excluded sites, and withdrawing the agreement. It only reads the extension's state; every change goes to the
// background (background.js OPS), which makes it in turn with the reads and sends.
/* global Sync, Control */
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

const PREFER_NOTES = {
  computer: 'Your Machine uses this Chrome whenever it’s open, and its own browser otherwise.',
  machine: 'Your Machine uses its own browser, and this Chrome only when a site needs you signed in.',
};

async function render() {
  const state = await Sync.load(api);
  const history = await ext.permissions.contains({permissions: ['history']});
  $('needs-consent').hidden = !!state.consent;
  $('connect').hidden = !state.consent || !!state.link;
  $('connected').hidden = !state.consent || !state.link;
  $('history-box').hidden = $('withdraw-box').hidden = !state.consent;
  $('agree-history').hidden = !state.consent || state.consent.version >= Sync.PREPARE_CONSENT;
  $('history').checked = history;
  $('history-off').hidden = history;
  for (const id of ['settings', 'exclusions']) $(id).hidden = !state.consent || !history;
  const control = ext.debugger && state.consent && state.link ? (await ask('control-status')).result : null;
  $('browse').hidden = !control;
  if (control) {
    $('agree-browse').hidden = control.agreed;
    // Agreed after pairing for history only: browsing needs its own key, from a new code (Sync.allowControl)
    $('browse-form').hidden = !control.agreed || control.keyed;
    // Chrome's site access limited (on click, some sites): browsing is off until it is back on all sites
    $('site-access').hidden = !control.agreed || !control.keyed || control.allowed;
    const ready = control.agreed && control.keyed && control.allowed;
    for (const id of ['prefer-box', 'prefer-note', 'control-state']) $(id).hidden = !ready;
    $('prefer').value = control.prefer;
    $('prefer-note').textContent = PREFER_NOTES[control.prefer];
    $('control-state').textContent = control.stopped ? 'Stopped. Your Machine uses its own browser.'
      : control.using ? 'Your Machine is browsing in this Chrome now.' : control.connected ? '' : 'Waiting for your Machine.';
    $('stop').hidden = !ready || control.stopped;
    $('resume').hidden = !ready || !control.stopped;
  }
  if (state.link) {
    $('machine').textContent = new URL(state.link.machine).host;
    $('last').hidden = !history;
    $('last').textContent = state.status.last_sent ? 'Last sent ' + when(state.status.last_sent) + '.'
      : state.status.error ? 'Your Machine didn’t answer yet. The extension tries again by itself.' : 'Nothing sent yet.';
    $('dropped').hidden = !state.dropped;
    if (state.dropped) $('dropped').textContent = state.dropped.count + ' older visits were left out because too many waited to be sent.';
  } else if (state.status.ended) {
    $('pair-note').textContent = ENDED[state.status.ended] || '';
  }
  // Removals waiting on a Machine from before that can't take them by key (Sync.flush, retryRevoke)
  $('update-note').hidden = !(state.ops.some(o => o.op === 'remove' && state.status.keys === false ||
    o.op === 'remove_site' && state.status.sites === false) || Object.values(state.revokes).some(r => r.keys === false));
  const hosts = [...new Set(Object.values(state.revokes).map(r => r.host))];
  $('revoke-note').hidden = !hosts.length;
  if (hosts.length) {
    const removals = Object.values(state.revokes).some(r => (r.ops || []).length);
    $('revoke-note').textContent = (removals ? 'Your deletions didn’t reach ' + hosts.join(', ') + ' yet, and removing this browser from it didn’t finish.'
      : 'Removing this browser from ' + hosts.join(', ') + ' didn’t finish yet.') + ' The extension tries again by itself.';
  }
  // Removals a Machine never took, or a deletion that may have left pages there
  const missed = Object.entries(state.missed || {});
  const notice = missed.map(([host, kind]) => kind === 'site'
    ? 'Earlier history may still be on ' + host + ', including from excluded sites. On its Browser history card, choose Delete shared history.'
    : (kind === 'failed' ? 'Your deletions didn’t reach ' + host + '.'
      : kind === 'elsewhere' ? 'A page you deleted came from another device, so ' + host + ' may still have it from that browser.'
      : 'Clearing history may have left some pages on ' + host + '.') + ' Use Delete shared history there.').join(' ');
  $('missed').hidden = !missed.length;
  if ($('missed-note').textContent !== notice) $('missed-note').textContent = notice;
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

$('browse-form').addEventListener('submit', async event => {
  event.preventDefault();
  const note = $('browse-note');
  if (!Sync.pairCode($('browse-code').value)) { note.textContent = ERRORS.code; return; }
  const answer = await ask('allow-browse', {code: $('browse-code').value});
  const error = !answer || !answer.ok ? 'machine' : answer.result && answer.result.error;
  note.textContent = error ? ERRORS[error] || ERRORS.machine : '';
  if (!error) $('browse-code').value = '';
  render();
});

$('missed-done').addEventListener('click', async () => {
  await ask('missed-done');
  render();
});

$('disconnect').addEventListener('click', async () => {
  await ask('disconnect');
  render();
});

$('prefer').addEventListener('change', async () => {
  await ask('prefer', {prefer: $('prefer').value});
  render();
});

$('stop').addEventListener('click', async () => {
  await ask('stop');
  render();
});

$('resume').addEventListener('click', async () => {
  await ask('resume');
  render();
});

$('history').addEventListener('change', () => {
  const on = $('history').checked;
  $('history-note').textContent = '';
  // Asked for at once, while the click still counts (Firefox)
  const asked = on ? ext.permissions.request({permissions: ['history']}) : Promise.resolve(true);
  asked.then(async granted => {
    if (!granted) $('history-note').textContent = 'Your browser didn’t allow access to your history. Nothing was read.';
    else await ask('history', {on});
    render();
  });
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
