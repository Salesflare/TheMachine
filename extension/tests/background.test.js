// The service worker itself (extension/background.js), loaded cold in a fake Chrome: what a worker that an event wakes
// has in place before Chrome hands that event out. Made-up addresses only. Run: node --test extension/tests/
'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const DIR = path.join(__dirname, '..');
const NOW = Date.UTC(2026, 11, 2, 12, 0, 0);
const TOKEN = 'tmbr1_' + 'A'.repeat(43);
const LINK = {machine: 'https://sam.app.themachine.computer/', upload: 'https://m-4f2a9c.app.themachine.computer/',
  device: 'br_0123456789abcdef', token: TOKEN};

const event = () => {
  const listeners = [];
  return {listeners, addListener: f => listeners.push(f), removeListener: f => listeners.splice(listeners.indexOf(f) >>> 0, 1),
    hasListener: f => listeners.includes(f), fire: (...args) => listeners.forEach(f => f(...args))};
};

// A worker started cold: storage as the person left it, Share browser history on or off
// browse: this build browses (manifest.json), Chrome letting it act (its permissions and access to every site) or not
function worker({sharing = true, stored = {}, search = async () => [], getVisits = async () => [], statuses = [], browse = null, onFetch = null} = {}) {
  const granted = {history: sharing};
  const BROWSING = ['debugger', 'tabs', 'tabGroups', 'declarativeNetRequest', 'webNavigation'];
  if (browse !== null) [...BROWSING, '<all_urls>'].forEach(p => { granted[p] = browse; });
  const sockets = [];
  const clock = {now: NOW};
  const alarms = new Map();
  const store = {consent: {at: NOW - 1000, version: 2}, link: LINK, status: {keys: true}, history: sharing ? 'on' : 'off', ...stored};
  const sent = [], tabs = [];
  const deleted = [];
  const chrome = {
    runtime: {id: 'ext', getURL: p => 'chrome-extension://ext/' + p,
      getManifest: () => ({version: '0.2.0', permissions: ['storage', 'alarms', ...(browse === null ? [] : BROWSING)], optional_permissions: ['history']}),
      onInstalled: event(), onStartup: event(), onMessage: event()},
    permissions: {contains: async ({permissions = [], origins = []}) => [...permissions, ...origins].every(p => granted[p]), getAll: async () => ({origins: [LINK.upload + '*']}),
      remove: async ({permissions = []}) => { permissions.forEach(p => { granted[p] = false; }); return true; },
      onAdded: event(), onRemoved: event()},
    alarms: {get: async name => alarms.get(name), create: (name, info) => { alarms.set(name, {name, ...info}); },
      clear: async name => alarms.delete(name), onAlarm: event()},
    storage: {local: {get: async keys => Object.fromEntries([].concat(keys).filter(k => k in store).map(k => [k, JSON.parse(JSON.stringify(store[k]))])),
      set: async values => { Object.assign(store, JSON.parse(JSON.stringify(values))); },
      remove: async key => { delete store[key]; }}},
    history: {onVisited: event(), onVisitRemoved: event(), search, getVisits,
      deleteUrl: async ({url}) => { deleted.push(url); chrome.history.onVisitRemoved.fire({allHistory: false, urls: [url]}); }},
    tabs: {create: async ({url}) => { tabs.push(url); return {}; }, remove: async () => undefined, get: async () => ({}),
      onCreated: event(), onRemoved: event(), onUpdated: event(), onAttached: event()},
  };
  // Chrome gives browsing's APIs only with their permissions
  if (browse) chrome.debugger = {getTargets: async () => [], detach: async () => undefined, attach: async () => undefined, onEvent: event(), onDetach: event()};
  const context = vm.createContext({
    chrome, console, URL, URLSearchParams, TextEncoder, AbortController, setTimeout, clearTimeout, setInterval, clearInterval,
    crypto: globalThis.crypto, navigator: {userAgent: 'Mozilla/5.0 Test'}, Date: class extends Date { static now() { return clock.now; } },
    WebSocket: class { constructor(url) { this.url = url; this.readyState = 0; this.closed = false; sockets.push(this); } send() {} close() { this.closed = true; this.readyState = 3; } },
    fetch: async (url, init) => {
      const body = JSON.parse(init.body);
      sent.push(body);
      const extra = onFetch ? await onFetch(body) : null;  // while this request waits; what the answer adds
      const status = statuses.shift();  // the Machine's answers in turn; then 200s
      if (status && status !== 200) return {status, headers: new Map(), text: async () => '{}'};
      const answer = {accepted: body.ops.length, left_out: 0, removed: body.ops.filter(o => o.op !== 'visit').map(o => o.id), ...extra};
      return {status: 200, headers: new Map(), text: async () => JSON.stringify(answer)};
    },
  });
  context.self = context;
  context.importScripts = (...files) => files.forEach(f => vm.runInContext(fs.readFileSync(path.join(DIR, f), 'utf8'), context, {filename: f}));
  vm.runInContext(fs.readFileSync(path.join(DIR, 'background.js'), 'utf8'), context, {filename: 'background.js'});
  // a message from the extension's own settings page
  const ask = message => new Promise(reply => chrome.runtime.onMessage.fire(message, {id: 'ext', url: 'chrome-extension://ext/options.html'}, reply));
  return {chrome, store, sent, ask, alarms, clock, granted, sockets, deleted, tabs};
}

const settle = async () => { for (let i = 0; i < 50; i++) await new Promise(r => setTimeout(r, 2)); };

test('a deletion that wakes a cold worker finds its listener there at once, and reaches the Machine', async () => {
  const {chrome, sent} = worker();
  // before anything the worker awaits: Chrome hands the waking event to the listeners registered by then
  assert.equal(chrome.history.onVisitRemoved.listeners.length, 1);
  assert.equal(chrome.history.onVisited.listeners.length, 1);
  chrome.history.onVisitRemoved.fire({allHistory: false, urls: ['https://www.example.com/articles/42']});
  await settle();
  const removals = sent.flatMap(b => b.ops).filter(o => o.op === 'remove');
  assert.equal(removals.length, 1);
  assert.equal(chrome.history.onVisitRemoved.listeners.length, 1);  // arm never adds a second one
});

test('a page only the Machine visited leaves Chrome\'s history, and that deletion never goes to the Machine as the person\'s', async () => {
  const page = 'https://shop.example/landed';
  const {chrome, sent, deleted, store} = worker({stored: {machineVisits: [{url: page, at: NOW - 5 * 60000}]},
    getVisits: async ({url}) => url === page ? [{visitId: '9', visitTime: NOW - 5 * 60000 + 300, transition: 'link'}] : []});
  chrome.alarms.onAlarm.fire({name: 'read'});
  await settle();
  assert.deepEqual(deleted, [page]);
  assert.deepEqual(store.machineVisits, []);
  assert.equal(sent.flatMap(b => b.ops).filter(o => o.op === 'remove').length, 0);
  chrome.history.onVisitRemoved.fire({allHistory: false, urls: ['https://www.example.com/articles/42']});  // the person's own still goes
  await settle();
  assert.equal(sent.flatMap(b => b.ops).filter(o => o.op === 'remove').length, 1);
});

test('a deletion Chrome gives while a long send waits on the Machine: none of its visits goes, it goes first', async () => {
  const WIKI = 'https://en.wikipedia.org/wiki/';
  const keyOf = url => require('node:crypto').createHash('sha256').update('browser\n' + url).digest('hex').slice(0, 32);
  const ops = Array.from({length: 150}, (_, i) => ({id: 'q' + i, op: 'visit', url: WIKI + 'P' + i, at_ms: NOW - 1000 + i, title: '',
    transition: 'link', synced: false, del: keyOf(WIKI + 'P' + i)}));
  let fired = false;
  const w = worker({stored: {ops, migrated: 99}, onFetch: async () => {
    if (fired) return;
    fired = true;
    w.chrome.history.onVisitRemoved.fire({allHistory: false, urls: [WIKI + 'P140']});  // the second batch's page
    await settle();
  }});
  await settle();
  w.chrome.alarms.onAlarm.fire({name: 'send'});
  await settle();
  await settle();
  const went = w.sent.flatMap(b => b.ops);
  assert.ok(!went.some(o => o.op === 'visit' && o.url === WIKI + 'P140'), 'never sent');
  assert.ok(went.some(o => o.op === 'remove' && o.del === keyOf(WIKI + 'P140')));
  assert.equal(went.filter(o => o.op === 'visit').length, 149);
});

test('the popup’s Remove clicked while a long send waits on the Machine: a revisit in the next batch never goes', async () => {
  const WIKI = 'https://en.wikipedia.org/wiki/';
  const keyOf = url => require('node:crypto').createHash('sha256').update('browser\n' + url).digest('hex').slice(0, 32);
  const ops = Array.from({length: 150}, (_, i) => ({id: 'q' + i, op: 'visit', url: WIKI + 'P' + i, at_ms: NOW - 1000 + i, title: 'Page ' + i,
    transition: 'link', synced: false, del: keyOf(WIKI + 'P' + i)}));
  const recent = [{url: WIKI + 'P140', title: 'Page 140', at_ms: NOW - 3 * 3600 * 1000, del: keyOf(WIKI + 'P140')}];  // sent before
  let clicked = false;
  const w = worker({stored: {ops, recent, migrated: 99, sent: {[keyOf(WIKI + 'P140')]: NOW - 3 * 3600 * 1000}, sentAll: true}, onFetch: async () => {
    if (clicked) return;
    clicked = true;
    w.ask({op: 'forget', args: {url: WIKI + 'P140', del: keyOf(WIKI + 'P140')}});  // batch 1 on its way, the revisit in batch 2
    await settle();
  }});
  await settle();
  w.chrome.alarms.onAlarm.fire({name: 'send'});
  await settle();
  await settle();
  const went = w.sent.flatMap(b => b.ops);
  assert.ok(!went.some(o => o.op === 'visit' && o.url === WIKI + 'P140'), 'the revisit never goes');
  assert.ok(went.some(o => o.op === 'remove' && o.del === keyOf(WIKI + 'P140')));
  assert.equal(went.filter(o => o.op === 'visit').length, 149);
});

test('Chrome quit while a send waits on the Machine: a deletion it reported then is kept, and goes after the restart', async () => {
  const WIKI = 'https://en.wikipedia.org/wiki/';
  const keyOf = url => require('node:crypto').createHash('sha256').update('browser\n' + url).digest('hex').slice(0, 32);
  const shared = WIKI + 'Shared_before';
  const ops = [{id: 'q1', op: 'visit', url: WIKI + 'Other', at_ms: NOW - 1000, title: 'Other', transition: 'link', synced: false, del: keyOf(WIKI + 'Other')}];
  const w = worker({stored: {ops, migrated: 99, sent: {[keyOf(shared)]: NOW - 3600 * 1000}, sentAll: true}, onFetch: async () => {
    w.chrome.history.onVisitRemoved.fire({allHistory: false, urls: [shared]});
    await new Promise(() => undefined);  // the Machine never answers: Chrome quits meanwhile
  }});
  await settle();
  w.chrome.alarms.onAlarm.fire({name: 'send'});
  await settle();
  assert.equal(w.store.incoming.length, 1, 'kept the moment Chrome reported it, before the send ended');
  // a new start with what storage kept
  const again = worker({stored: JSON.parse(JSON.stringify(w.store))});
  await settle();
  assert.deepEqual(again.store.incoming, []);
  again.chrome.alarms.onAlarm.fire({name: 'send'});
  await settle();
  const went = again.sent.flatMap(b => b.ops);
  assert.ok(went.some(o => o.op === 'remove' && o.del === keyOf(shared)));
  // and a journal entry applied before a restart that dropped it too late is applied once only
  const twice = worker({stored: {...JSON.parse(JSON.stringify(again.store)), incoming: [{id: 'jdone', op: 'forget', args: {url: shared}, at: NOW}],
    applied: ['jdone'], ops: []}});
  await settle();
  assert.deepEqual(twice.store.ops, []);
  assert.deepEqual(twice.store.incoming, []);
});

test('with Share browser history off, or before the person agreed, a deletion is not noted', async () => {
  for (const options of [{sharing: false}, {stored: {consent: null}}, {stored: {link: null}}]) {
    const {chrome, store, sent} = worker(options);
    chrome.history.onVisitRemoved.fire({allHistory: false, urls: ['https://www.example.com/articles/42']});
    await settle();
    assert.deepEqual([sent.length, (store.ops || []).length], [0, 0], JSON.stringify(options));
  }
});

test('Remove, then Disconnect while its journal write waits: the removal is applied and sent before the ending', async () => {
  const PAGE = 'https://www.example.com/clinic';
  const keyOf = url => require('node:crypto').createHash('sha256').update('browser\n' + url).digest('hex').slice(0, 32);
  const w = worker({stored: {migrated: 99}});
  await settle();
  const set = w.chrome.storage.local.set;
  let open;
  const gate = new Promise(r => { open = r; });
  w.chrome.storage.local.set = async values => { if ('incoming' in values) await gate; return set(values); };
  const removed = w.ask({op: 'forget', args: {url: PAGE, del: keyOf(PAGE)}});
  const ended = w.ask({op: 'disconnect'});
  await settle();
  open();
  await removed;
  assert.equal((await ended).result, true);
  const went = w.sent.flatMap(b => b.ops.map(o => ({...o, end: !!b.end})));
  const removal = w.sent.findIndex(b => b.ops.some(o => o.op === 'remove' && o.del === keyOf(PAGE)));
  assert.ok(removal >= 0, 'its removal reached the Machine: ' + JSON.stringify(went));
  assert.ok(w.sent.findIndex(b => b.end) > removal, 'the ending came after it');
  assert.equal(w.store.link, null);
});

for (const op of ['disconnect', 'withdraw']) {
  for (const supportsSites of [false, true]) {
    test(`Exclude, then ${op} reaches a Machine ${supportsSites ? 'with' : 'without'} site removal`, async () => {
      let listed = true;
      const w = worker({stored: {migrated: 99, status: {keys: true, wait_until: NOW + 60000}}, onFetch: async body => {
        if (body.end) listed = false;
        const took = body.ops.filter(o => supportsSites || o.op !== 'remove_site');
        return {accepted: took.length, left_out: body.ops.length - took.length,
          removed: took.map(o => o.id), ...supportsSites && {site_removals: true}};
      }});
      assert.equal((await w.ask({op: 'exclude', args: {domain: 'example.org'}})).result, true);
      const [site] = w.store.ops;
      assert.equal(site.op, 'remove_site');
      assert.equal((await w.ask({op})).ok, true);
      assert.equal(listed, false, 'the Machine received the ending');
      assert.equal(w.store.link, null);
      assert.deepEqual(w.store.revokes, {});
      assert.deepEqual(w.sent.map(b => b.ops), [[site], []]);
      assert.deepEqual(w.sent.at(-1), {ops: [], end: true});
      assert.deepEqual(w.store.missed || {}, supportsSites ? {} : {[new URL(LINK.machine).hostname]: 'site'});
      assert.equal(Boolean(w.store.consent), op === 'disconnect');
      assert.equal(w.granted.history, op === 'disconnect');
    });
  }
}

test('Remove, then Disconnect with the Machine away: the removal is kept with the ending, and said not to have reached it', async () => {
  const PAGE = 'https://www.example.com/clinic';
  const keyOf = url => require('node:crypto').createHash('sha256').update('browser\n' + url).digest('hex').slice(0, 32);
  const w = worker({stored: {migrated: 99}, statuses: Array(40).fill(503)});
  await settle();
  const set = w.chrome.storage.local.set;
  let open;
  const gate = new Promise(r => { open = r; });
  w.chrome.storage.local.set = async values => { if ('incoming' in values) await gate; return set(values); };
  w.ask({op: 'forget', args: {url: PAGE, del: keyOf(PAGE)}});
  const ended = w.ask({op: 'disconnect'});
  await settle();
  open();
  assert.equal((await ended).result, false);
  const [revoke] = Object.values(w.store.revokes);
  assert.ok(revoke.ops.some(o => o.op === 'remove' && o.del === keyOf(PAGE)));
});

test('Remove, then Disconnect after the browser was removed on the Machine: the deletion is said not to have reached it', async () => {
  const PAGE = 'https://www.example.com/clinic';
  const keyOf = url => require('node:crypto').createHash('sha256').update('browser\n' + url).digest('hex').slice(0, 32);
  const w = worker({stored: {migrated: 99}, statuses: Array(10).fill(401)});
  await settle();
  w.ask({op: 'forget', args: {url: PAGE, del: keyOf(PAGE)}});
  await w.ask({op: 'disconnect'});
  await settle();
  assert.equal(Object.keys(w.store.revokes || {}).length, 0, 'its token is never used again');
  assert.equal(w.store.link, null);
  assert.equal(JSON.stringify(w.store.missed), JSON.stringify({[new URL(LINK.machine).hostname]: 'failed'}));
  await w.ask({op: 'missed-done'});
  assert.equal(JSON.stringify(w.store.missed), '{}');
});

test('a deletion waiting when the Machine answers 401 to a send: the settings say it didn’t reach it', async () => {
  const PAGE = 'https://www.example.com/clinic';
  const keyOf = url => require('node:crypto').createHash('sha256').update('browser\n' + url).digest('hex').slice(0, 32);
  const ops = [{id: 'r1', op: 'remove', key: keyOf(PAGE), del: keyOf(PAGE), at_ms: NOW - 1000}];
  const w = worker({stored: {ops, migrated: 99}, statuses: [401]});
  await settle();
  w.chrome.alarms.onAlarm.fire({name: 'send'});
  await settle();
  assert.equal(w.store.link, null);
  assert.equal(JSON.stringify(w.store.missed), JSON.stringify({[new URL(LINK.machine).hostname]: 'failed'}));
});

test('a clear the Machine answers as partial: the settings point to Delete shared history there', async () => {
  const w = worker({stored: {migrated: 99}, onFetch: async body => ({partial: body.ops.filter(o => o.op === 'clear').map(o => o.id)})});
  await settle();
  w.chrome.history.onVisitRemoved.fire({allHistory: true, urls: []});
  await settle();
  assert.ok(w.sent.some(b => b.ops.some(o => o.op === 'clear')));
  assert.equal(JSON.stringify(w.store.missed), JSON.stringify({[new URL(LINK.machine).hostname]: 'partial'}));
});

test('Remove during a send the Machine answers 401: the deletion still in the journal is said not to have reached it', async () => {
  const PAGE = 'https://www.example.com/clinic';
  const keyOf = url => require('node:crypto').createHash('sha256').update('browser\n' + url).digest('hex').slice(0, 32);
  const ops = [{id: 'q1', op: 'visit', url: 'https://www.example.org/a', at_ms: NOW - 1000, title: '', transition: 'link', synced: false,
    del: keyOf('https://www.example.org/a')}];
  let fired = false;
  const w = worker({stored: {ops, migrated: 99}, statuses: [401], onFetch: async () => {
    if (fired) return;
    fired = true;
    w.ask({op: 'forget', args: {url: PAGE, del: keyOf(PAGE)}});
    await settle();
  }});
  await settle();
  w.chrome.alarms.onAlarm.fire({name: 'send'});
  await settle();
  await settle();
  assert.ok(fired);
  assert.equal(w.store.link, null);
  assert.equal(JSON.stringify(w.store.missed), JSON.stringify({[new URL(LINK.machine).hostname]: 'failed'}));
  assert.equal((w.store.incoming || []).length, 0);
});

test('a Chrome deletion whose pairing ends (401) before its journal write: kept with that pairing, and said not to have reached it', async () => {
  const PAGE = 'https://www.example.com/clinic';
  const w = worker({stored: {migrated: 99}});
  await settle();
  const {get, set} = w.chrome.storage.local;
  let open;
  const gate = new Promise(r => { open = r; });
  w.chrome.storage.local.get = async keys => { if ([].concat(keys).includes('incoming')) await gate; return get(keys); };
  w.chrome.history.onVisitRemoved.fire({allHistory: false, urls: [PAGE]});
  await settle();
  await set({link: null, ops: [], status: {ended: 'unknown_browser'}});  // a send's 401 between its pairing read and the journal's
  open();
  await settle();
  assert.equal(JSON.stringify(w.store.missed), JSON.stringify({[new URL(LINK.machine).hostname]: 'failed'}));
  assert.equal((w.store.incoming || []).length, 0);
});

test('a journal entry that fails to apply stays for the next drain, and is said once it never does', async () => {
  const w = worker({stored: {migrated: 99, incoming: [{id: 'j1', op: 'forget', args: {url: 'https://www.example.com/clinic'}, at: NOW,
    to: {device: LINK.device, host: 'sam.app.themachine.computer'}, tries: 2}]}});
  w.chrome.storage.local.set = (set => async values => { if ('forgotten' in values) throw new Error('disk'); return set(values); })(w.chrome.storage.local.set);
  await settle();
  assert.equal(JSON.stringify(w.store.missed), JSON.stringify({'sam.app.themachine.computer': 'failed'}));
  assert.equal((w.store.incoming || []).length, 0);
});

test('the popup’s Remove shown before a 401 ended its pairing: said not to have reached it, never applied to another', async () => {
  const PAGE = 'https://www.example.com/clinic';
  const keyOf = url => require('node:crypto').createHash('sha256').update('browser\n' + url).digest('hex').slice(0, 32);
  const w = worker({stored: {migrated: 99}});
  await settle();
  const shown = {device: 'br_fedcba9876543210', host: 'old.app.themachine.computer'};  // the pairing the popup rendered
  await w.ask({op: 'forget', args: {url: PAGE, del: keyOf(PAGE), to: shown}});
  await settle();
  assert.equal(JSON.stringify(w.store.missed), JSON.stringify({'old.app.themachine.computer': 'failed'}));
  assert.ok(!w.sent.some(b => b.ops.some(o => o.op === 'remove')), 'nothing went to the pairing now');
  assert.equal((w.store.incoming || []).length, 0);
});

test('a deletion Chrome gave while sharing was on still reaches the Machine when sharing goes off before its turn', async () => {
  let release;
  const held = new Promise(resolve => { release = resolve; });
  let reads = 0;
  const {chrome, sent, ask} = worker({search: () => { reads++; return held.then(() => []); }});
  await settle();
  chrome.alarms.onAlarm.fire({name: 'read'});  // a history read on its way: the queue waits for it
  await settle();
  assert.ok(reads >= 1, 'the read is held');
  chrome.history.onVisitRemoved.fire({allHistory: false, urls: ['https://www.example.com/private-note']});
  const off = ask({op: 'history', args: {on: false}});  // Share browser history off, while the read still holds the queue
  await settle();
  release();
  await off;
  await settle();
  const ops = sent.flatMap(b => b.ops);
  const removals = ops.filter(o => o.op === 'remove');
  assert.equal(removals.length, 1);
  assert.deepEqual(Object.keys(removals[0]).sort(), ['at_ms', 'del', 'id', 'key', 'op']);  // its keys only, never the address
  assert.ok(!ops.some(o => o.op === 'visit'));
});

test('a deletion queued for one pairing never goes to another made since', async () => {
  let release;
  const held = new Promise(resolve => { release = resolve; });
  const {chrome, store, sent} = worker({search: () => held.then(() => [])});
  await settle();
  chrome.alarms.onAlarm.fire({name: 'read'});
  await settle();
  chrome.history.onVisitRemoved.fire({allHistory: false, urls: ['https://www.example.com/private-note']});
  await settle();
  store.link = {...LINK, device: 'br_fedcba9876543210'};  // paired again with another Machine meanwhile
  release();
  await settle();
  assert.ok(!sent.flatMap(b => b.ops).some(o => o.op === 'remove'));
});

test('a deletion left waiting by a Machine that did not answer goes again with sharing off, a send alone', async () => {
  let release;
  const held = new Promise(resolve => { release = resolve; });
  let reads = 0;
  const {chrome, sent, ask, alarms, clock, store} = worker({search: () => { reads++; return held.then(() => []); }, statuses: [503]});
  await settle();
  chrome.alarms.onAlarm.fire({name: 'read'});
  await settle();
  chrome.history.onVisitRemoved.fire({allHistory: false, urls: ['https://www.example.com/private-note']});
  const off = ask({op: 'history', args: {on: false}});
  await settle();
  release();
  await off;
  await settle();
  const removals = () => sent.flatMap(b => b.ops).filter(o => o.op === 'remove');
  assert.equal(removals().length, 1);  // tried once: the Machine answered 503
  assert.equal(store.ops.filter(o => o.op === 'remove').length, 1, 'still waiting');
  assert.ok(alarms.has('send') && !alarms.has('read') && !alarms.has('read-soon'));
  const readsBefore = reads;
  clock.now += 60 * 60 * 1000;  // past its retry time
  chrome.alarms.onAlarm.fire({name: 'send'});
  await settle();
  assert.equal(removals().length, 2);
  assert.equal(removals()[1].key, removals()[0].key);  // the same key, to the same Machine
  assert.deepEqual(store.ops, []);  // taken
  assert.equal(reads, readsBefore, 'Chrome history never read for it');
  assert.ok(!alarms.has('send'));  // nothing left to send
});

test('the history permission taken away in Chrome while a deletion waits: its send is still retried, never a read', async () => {
  let release;
  const held = new Promise(resolve => { release = resolve; });
  let reads = 0;
  const {chrome, sent, alarms, clock, store} = worker({search: () => { reads++; return held.then(() => []); }, statuses: [503]});
  await settle();
  chrome.alarms.onAlarm.fire({name: 'read'});  // a read on its way
  await settle();
  chrome.history.onVisitRemoved.fire({allHistory: false, urls: ['https://www.example.com/private-note']});
  await chrome.permissions.remove({permissions: ['history']});  // Chrome's own settings
  chrome.permissions.onRemoved.fire({permissions: ['history']});
  await settle();
  release();
  await settle();
  const removals = () => sent.flatMap(b => b.ops).filter(o => o.op === 'remove');
  assert.equal(removals().length, 1);  // the 503
  assert.equal(store.ops.filter(o => o.op === 'remove').length, 1);
  assert.ok(alarms.has('send'), 'a retry is armed');
  assert.ok(!alarms.has('read') && !alarms.has('read-soon'));
  const readsBefore = reads;
  clock.now += 60 * 60 * 1000;
  chrome.alarms.onAlarm.fire({name: 'send'});
  await settle();
  assert.equal(removals().length, 2);
  assert.equal(removals()[1].key, removals()[0].key);
  assert.deepEqual(store.ops, []);
  assert.equal(reads, readsBefore);
  assert.ok(!alarms.has('send'));
});

test('updating removes the retired opt-in without changing the browsing preference', async () => {
  const {chrome, store} = worker({stored: {controlPrivate: true, controlPrefer: 'machine'}});
  chrome.runtime.onInstalled.fire({reason: 'update', previousVersion: '0.2.1'});
  await settle();
  assert.ok(!Object.hasOwn(store, 'controlPrivate'));
  assert.equal(store.controlPrefer, 'machine');
});

test('the new history agreement opens once, keeps sharing, and reaches the Machine only on Agree', async () => {
  const {chrome, ask, store, sent, tabs} = worker({stored: {updateNotice: NOW - 1000}});
  for (let i = 0; i < 2; i++) chrome.runtime.onInstalled.fire({reason: 'update'});
  await ask({op: 'sync-now'});
  assert.deepEqual(tabs, ['chrome-extension://ext/consent.html?update=1']);
  assert.equal(store.history, 'on');
  assert.equal(store.consent.version, 2);
  assert.ok(sent.every(body => body.consent_version === undefined));
  await ask({op: 'consent'});
  assert.equal(store.consent.version, 3);
  assert.equal(sent.at(-1).consent_version, 3);
});

test('without Chrome’s yes to browsing’s permissions, browsing waits and history goes on', async () => {
  const keyed = {link: {...LINK, control: 'tmbr1_' + 'C'.repeat(43)}};
  const {chrome, sent, ask, sockets, alarms} = worker({browse: false, stored: keyed});
  await settle();
  assert.equal(sockets.length, 0);  // no connection without Chrome's yes
  assert.ok(!alarms.has('control'));
  chrome.history.onVisitRemoved.fire({allHistory: false, urls: ['https://www.example.com/articles/42']});
  await settle();
  assert.equal(sent.flatMap(b => b.ops).filter(o => o.op === 'remove').length, 1);  // history as before
  const {result} = await ask({op: 'control-status'});
  assert.deepEqual([result.agreed, result.keyed, result.allowed], [true, true, false]);  // the settings say so
});

test('site access limited in Chrome (on click, or some sites only): browsing stops at once, its tabs closed, until it is back', async () => {
  const keyed = {link: {...LINK, control: 'tmbr1_' + 'C'.repeat(43)}};
  const {chrome, sockets, alarms, granted, ask} = worker({browse: true, stored: keyed});
  await settle();
  assert.equal(sockets.length, 1);
  granted['<all_urls>'] = false;  // Chrome's per-site access: every permission kept, the sites withheld
  chrome.permissions.onRemoved.fire({permissions: [], origins: ['<all_urls>']});
  await settle();
  assert.ok(sockets[0].closed);
  assert.ok(!alarms.has('control'));
  assert.equal((await ask({op: 'control-status'})).result.allowed, false);
  chrome.alarms.onAlarm.fire({name: 'control'});  // a wake meanwhile opens nothing
  await settle();
  assert.equal(sockets.length, 1);
  granted['<all_urls>'] = true;
  chrome.permissions.onAdded.fire({permissions: [], origins: ['<all_urls>']});
  await settle();
  assert.equal(sockets.length, 2);
});

test('site access limited before it starts: no connection at all', async () => {
  const keyed = {link: {...LINK, control: 'tmbr1_' + 'C'.repeat(43)}};
  const made = worker({browse: true, stored: keyed});
  made.granted['<all_urls>'] = false;
  await settle();
  // the worker's first arm may run before the line above: a wake after must close what it opened and open nothing
  made.chrome.permissions.onRemoved.fire({permissions: [], origins: ['<all_urls>']});
  await settle();
  assert.ok(made.sockets.every(s => s.closed));
  assert.ok(!made.alarms.has('control'));
});

test('browsing’s permissions taken away in Chrome: it stops at once, until they are given again', async () => {
  const keyed = {link: {...LINK, control: 'tmbr1_' + 'C'.repeat(43)}};
  const {chrome, sockets, alarms, granted} = worker({browse: true, stored: keyed});
  await settle();
  assert.equal(sockets.length, 1);
  assert.ok(alarms.has('control'));
  for (const p of ['debugger', 'tabs']) granted[p] = false;
  chrome.permissions.onRemoved.fire({permissions: ['debugger', 'tabs']});
  await settle();
  assert.ok(sockets[0].closed);
  assert.ok(!alarms.has('control'));
  chrome.alarms.onAlarm.fire({name: 'control'});  // a wake meanwhile opens nothing
  await settle();
  assert.equal(sockets.length, 1);
  // given again (the settings' button): it connects again
  for (const p of ['debugger', 'tabs']) granted[p] = true;
  chrome.permissions.onAdded.fire({permissions: ['debugger', 'tabs']});
  await settle();
  assert.equal(sockets.length, 2);
});
