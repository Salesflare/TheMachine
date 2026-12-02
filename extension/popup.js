// The extension's button: what it does now, Pause, and the visits and searches it sent last, each with Remove (from
// the Machine; the browser's own history stays) and Exclude site. Changes go to the background (background.js OPS).
/* global Sync */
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

function row(entry) {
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
    await ask('forget', {url: entry.url});
    render();
  });
  li.append(text, remove);
  if (!query && host) {
    const exclude = document.createElement('button');
    exclude.textContent = 'Exclude site';
    exclude.addEventListener('click', async () => {
      await ask('exclude', {domain: host});
      render();
    });
    li.append(exclude);
  }
  return li;
}

async function render() {
  const state = await Sync.load(api);
  const start = !state.consent ? ['Nothing is read until you agree to what this extension sends.', 'Review and agree', 'consent.html']
    : !state.link ? ['Connect this browser to your Machine.', 'Connect', 'options.html'] : null;
  $('start').hidden = !start;
  $('main').hidden = !!start;
  if (start) {
    $('start-text').textContent = start[0];
    $('start-link').textContent = start[1];
    $('start-link').onclick = event => { event.preventDefault(); ext.tabs.create({url: ext.runtime.getURL(start[2])}); window.close(); };
    $('state').textContent = '';
    return;
  }
  $('state').textContent = state.settings.paused ? 'Paused' : state.status.error ? 'Waiting for your Machine' : 'On';
  $('dropped').hidden = !state.dropped;
  if (state.dropped) $('dropped').textContent = state.dropped.count + ' older visits were left out because too many waited to be sent.';
  $('paused').checked = !!state.settings.paused;
  const list = $('recent');
  list.textContent = '';
  state.recent.slice(0, 20).forEach(entry => list.append(row(entry)));
  $('empty').hidden = state.recent.length > 0;
}

$('paused').addEventListener('change', async () => {
  await ask('pause', {paused: $('paused').checked});
  render();
});

render();
