// The extension's button: whether the Machine is using this Chrome, Stop, Browse with (control.js); then, while history
// is shared, Pause and the visits and searches it sent last, each with Remove (from the Machine; the browser's own
// history stays) and Exclude site. Changes go to the background (background.js OPS).
/* global Sync, Control */
const ext = typeof browser !== 'undefined' ? browser : chrome;
const $ = id => document.getElementById(id);

const ask = (op, args) => ext.runtime.sendMessage({op, args});

const api = {
  storage: {get: keys => ext.storage.local.get(keys), set: () => Promise.reject(new Error('the background writes'))},
  now: () => Date.now(),
};

function time(ms) {
  return new Date(ms).toLocaleString([], {weekday: 'short', hour: 'numeric', minute: '2-digit'});
}

function searchOf(url) {
  try {
    const u = new URL(url);
    return u.searchParams.get('q') || '';
  } catch (e) { return ''; }
}

// to: the pairing this list was shown for: a Remove goes to it alone (background.js drain)
function row(entry, to) {
  const li = document.createElement('li');
  const text = document.createElement('div');
  const what = document.createElement('span');
  const query = searchOf(entry.url);
  let host = '';
  try { host = new URL(entry.url).hostname.replace(/^www\./, ''); } catch (e) { host = ''; }
  what.textContent = query ? 'Searched “' + query + '”' : entry.title || host;
  const where = document.createElement('small');
  where.textContent = (query ? '' : host + ' · ') + time(entry.at_ms) + (entry.synced ? ' · from another device' : '');
  text.append(what, where);
  const remove = document.createElement('button');
  remove.textContent = 'Remove';
  remove.title = 'Remove from your Machine';
  remove.addEventListener('click', async () => {
    await ask('forget', {url: entry.url, del: entry.del, to});  // this page alone, not others shortened to its address
    render();
  });
  li.append(text, remove);
  if (!query && host) {
    const exclude = document.createElement('button');
    exclude.textContent = 'Exclude site';
    exclude.addEventListener('click', async () => {
      await ask('exclude', {domain: host, to});
      render();
    });
    li.append(exclude);
  }
  return li;
}

async function render() {
  const state = await Sync.load(api);
  const start = !state.consent ? ['Nothing starts until you agree to how this extension works.', 'Review and agree', 'consent.html']
    : !state.link ? ['Connect this browser to your Machine.', 'Connect', 'options.html'] : null;
  $('start').hidden = !start;
  for (const id of ['main', 'browse', 'history-off']) $(id).hidden = true;
  if (start) {
    $('start-text').textContent = start[0];
    $('start-link').textContent = start[1];
    $('start-link').onclick = event => { event.preventDefault(); ext.tabs.create({url: ext.runtime.getURL(start[2])}); window.close(); };
    $('state').textContent = '';
    return;
  }
  const history = await ext.permissions.contains({permissions: ['history']});
  const control = ext.debugger ? (await ask('control-status')).result : null;
  $('browse').hidden = !control;
  if (control) {
    $('control-state').textContent = !control.agreed ? 'Your Machine can now browse here too' : control.stopped ? 'Stopped'
      : control.using ? 'Your Machine is browsing in this Chrome now' : control.connected ? 'Ready for your Machine' : 'Waiting for your Machine';
    $('stop').hidden = !control.agreed || control.stopped || !control.connected && !control.using;
    $('resume').hidden = !control.agreed || !control.stopped;
    $('agree-browse').hidden = control.agreed;
    $('prefer-box').hidden = !control.agreed;
    $('prefer').value = control.prefer;
  }
  $('history-off').hidden = history;
  $('main').hidden = !history;
  $('state').textContent = !history ? '' : state.settings.paused ? 'History paused' : state.status.error && !control ? 'Waiting for your Machine' : '';
  $('dropped').hidden = !state.dropped;
  if (state.dropped) $('dropped').textContent = state.dropped.count + ' older visits were left out because too many waited to be sent.';
  $('paused').checked = !!state.settings.paused;
  const list = $('recent');
  list.textContent = '';
  let machine = '';
  try { machine = new URL(state.link.machine).hostname; } catch (e) { machine = ''; }
  const to = {device: state.link.device, host: machine};
  state.recent.slice(0, 20).forEach(entry => list.append(row(entry, to)));
  $('empty').hidden = state.recent.length > 0;
}

$('agree-browse').addEventListener('click', event => {
  event.preventDefault();
  ext.tabs.create({url: ext.runtime.getURL('consent.html')});
  window.close();
});

$('stop').addEventListener('click', async () => {
  await ask('stop');
  render();
});

$('resume').addEventListener('click', async () => {
  await ask('resume');
  render();
});

$('prefer').addEventListener('change', async () => {
  await ask('prefer', {prefer: $('prefer').value});
  render();
});

$('paused').addEventListener('change', async () => {
  await ask('pause', {paused: $('paused').checked});
  render();
});

render();
