// Browsing for the Machine (extension/control.js), against a fake Chrome and a fake Machine connection. Made-up
// addresses only. Run: node --test extension/tests/
'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const Control = require('../control.js');
const CASES = require('./cdp-cases.json');

const TOKEN = 'tmbr1_' + 'A'.repeat(43);
const KEY = 'tmbr1_' + 'C'.repeat(43);  // browsing's own key: never the history token
const LINK = {machine: 'https://sam.app.themachine.computer/', upload: 'https://m-4f2a9c.app.themachine.computer/', token: TOKEN, control: KEY, label: 'Chrome on Linux'};
const tick = () => new Promise(resolve => setImmediate(resolve));
const settle = async () => { for (let i = 0; i < 40; i++) await tick(); };

function event() {
  const listeners = [];
  return {addListener: f => listeners.push(f), fire: (...args) => listeners.forEach(f => f(...args))};
}

// Chrome's session rules: what was set is what getSessionRules gives
function dnr(did) {
  let rules = [];
  return {
    updateSessionRules: async ({removeRuleIds, addRules}) => {
      rules = rules.filter(r => !removeRuleIds.includes(r.id)).concat(addRules);
      did.push(['rules', addRules.length]);
    },
    getSessionRules: async () => JSON.parse(JSON.stringify(rules)),
  };
}

// Chrome's side of the clipboard check before each command (control.js clipboardChecked): a tab's frame tree, the
// extension's own world in a frame, and what the policy Chrome applies there says (allows: false, the rule's)
const POLICY = {allows: false};
// (once: only the check's own frame tree is the fake's; the Machine's Page.getFrameTree after it is `send`'s)
const policed = (send, tabs, once = false) => { let trees = 0; return async (target, method, params) => {
  const url = (tabs.get(target.tabId) || {}).url || 'about:blank';
  if (method === 'Page.getFrameTree' && !(once && trees++)) return {frameTree: {frame: {id: 'F' + target.tabId, loaderId: 'L' + target.tabId + url, url}}};
  if (method === 'Page.createIsolatedWorld' && params.worldName === 'machine-policy') return {executionContextId: 77};
  if (method === 'Runtime.evaluate' && params.contextId === 77) return {result: {type: 'boolean', value: POLICY.allows}};
  return send(target, method, params);
}; };

function fake({stored = {}} = {}) {
  const store = {...stored};
  const sockets = [];
  const did = [];
  const tabs = new Map([[1, {id: 1, url: 'https://bank.example/', title: 'The person’s own tab', windowId: 1}]]);
  const attached = new Set();
  let nextTab = 10;
  let nextWindow = 50;
  const windows = new Set([1]);
  class FakeSocket {
    constructor(url, protocols) {
      Object.assign(this, {url, protocols, readyState: 0, sent: []});
      sockets.push(this);
    }
    send(data) { this.sent.push(JSON.parse(data)); }
    close() { this.readyState = 3; this.onclose && this.onclose(); }
    open() { this.readyState = 1; this.onopen(); }
    receive(message) { this.onmessage({data: JSON.stringify(message)}); }
    of(type) { return this.sent.filter(m => m.type === type); }
  }
  const ext = {
    action: {setBadgeText: b => did.push(['badge', b.text]), setBadgeBackgroundColor: () => undefined, setTitle: t => did.push(['title', t.title])},
    windows: {
      get: async id => { if (!windows.has(id)) throw new Error('No window'); return {id}; },
      create: async ({url, focused}) => {
        const id = nextWindow++;
        windows.add(id);
        const tab = {id: nextTab++, url, title: '', windowId: id};
        tabs.set(tab.id, tab);
        ext.tabs.onCreated.fire({...tab, pendingUrl: url});  // as Chrome: before the call answers
        did.push(['window', focused]);
        return {id, tabs: [tab]};
      },
    },
    tabs: {
      get: async id => { if (!tabs.has(id)) throw new Error('No tab'); return tabs.get(id); },
      create: async ({windowId, url, active}) => {
        const tab = {id: nextTab++, url, title: '', windowId};
        tabs.set(tab.id, tab);
        ext.tabs.onCreated.fire({...tab, pendingUrl: url});
        did.push(['tab', windowId, active]);
        return tab;
      },
      remove: async id => { tabs.delete(id); did.push(['removed', id]); },
      update: async (id, change) => { did.push(['update', id, change]); if (change.url && tabs.has(id)) tabs.get(id).url = change.url; },
      group: async ({groupId, tabIds}) => {
        did.push(['group', groupId === undefined ? 'new' : groupId, tabIds]);
        const id = groupId === undefined ? 7 : groupId;
        tabIds.forEach(t => { tabs.get(t).groupId = id; });
        return id;
      },
      ungroup: async ids => { did.push(['ungroup', ids]); ids.forEach(t => { if (tabs.has(t)) tabs.get(t).groupId = -1; }); },
      onRemoved: event(),
      onCreated: event(),
      onUpdated: event(),
      onAttached: event(),
    },
    webNavigation: {onCreatedNavigationTarget: event(), onBeforeNavigate: event(), onCommitted: event(), onHistoryStateUpdated: event(), onReferenceFragmentUpdated: event()},
    tabGroups: {update: async (id, change) => { did.push(['named', id, change.title]); }},
    declarativeNetRequest: dnr(did),
    debugger: {
      attach: async ({tabId}, version) => { attached.add(tabId); did.push(['attach', tabId, version]); },
      detach: async ({tabId}) => { attached.delete(tabId); did.push(['detach', tabId]); },
      getTargets: async () => [...tabs.values()].map(t => ({id: 'T' + t.id, tabId: t.id, attached: attached.has(t.id)})),
      sendCommand: policed(async ({tabId}, method, params) => { did.push(['cdp', tabId, method, params]); return {result: {type: 'string', value: method}, ok: method}; }, tabs),
      onEvent: event(),
      onDetach: event(),
    },
  };
  let clock = Date.UTC(2026, 11, 9, 12);
  const intervals = [];
  const visited = [];
  const env = {
    visited: (url, at, tab) => visited.push([url, at, tab]),
    released: (tab, at) => visited.push(['released', tab]),
    ext, WebSocket: FakeSocket, now: () => clock, version: '0.2.0', userAgent: 'Mozilla/5.0 (X11; Linux x86_64) Chrome/146.0.1.2 Safari/537.36',
    setInterval: (f, ms) => { intervals.push({f, ms}); return intervals.length; }, clearInterval: () => undefined,
    storage: {
      get: async keys => Object.fromEntries(keys.filter(k => k in store).map(k => [k, JSON.parse(JSON.stringify(store[k]))])),
      set: async values => { Object.assign(store, JSON.parse(JSON.stringify(values))); },
    },
  };
  const control = Control.create(env);
  control.listen();
  return {control, ext, env, store, sockets, did, tabs, attached, intervals, visited, advance: ms => { clock += ms; }};
}

async function connected(stored) {
  const f = fake({stored});
  await f.control.connect(LINK);
  const socket = f.sockets[0];
  socket.open();
  await settle();
  return {...f, socket};
}

// Resume: a new connection, opened like the first
async function resumed(control, sockets) {
  await control.resume();
  const socket = sockets[sockets.length - 1];
  socket.open();
  await settle();
  return socket;
}

async function call(socket, op, args) {
  const id = (socket.next = (socket.next || 0) + 1);
  socket.receive({type: 'call', id, op, args});
  await settle();
  return socket.of('reply').find(r => r.id === id);
}

test('it connects to the Machine’s own address with its pairing, says hello and keeps the connection alive', async () => {
  const {socket, intervals} = await connected();
  assert.equal(socket.url, 'wss://m-4f2a9c.app.themachine.computer/api/browser/control');
  assert.deepEqual(socket.protocols, ['tm-browser-control.1', KEY]);
  assert.deepEqual(socket.of('hello'), [{type: 'hello', prefer: 'computer', stopped: false, private: false, version: '0.2.0', product: 'Chrome/146.0.1.2',
    ua: 'Mozilla/5.0 (X11; Linux x86_64) Chrome/146.0.1.2 Safari/537.36', label: 'Chrome on Linux', tabs: []}]);
  assert.equal(intervals[0].ms, 20000);
  intervals[0].f();
  assert.deepEqual(socket.of('ping'), [{type: 'ping'}]);
  assert.equal(Control.controlUrl({upload: 'http://m.example/'}), null);
});

test('the Machine works only in tabs it opened, in its own window and group', async () => {
  const {socket, did, attached} = await connected();
  const opened = await call(socket, 'open', {url: 'https://shop.example/'});
  assert.deepEqual(opened.result, {tab: 10, info: {targetId: 'T10', url: 'https://shop.example/', title: ''}});
  assert.ok(did.some(d => d[0] === 'window' && d[1] === false), 'its own window, never focused');
  assert.ok(did.some(d => d[0] === 'named' && d[2] === 'Your Machine is using Chrome'));
  assert.ok(attached.has(10));
  assert.ok(did.some(d => d[0] === 'badge' && d[1] === 'ON'));
  const second = await call(socket, 'open', {url: 'https://shop.example/2'});
  assert.ok(did.some(d => d[0] === 'tab' && d[1] === 50 && d[2] === false), 'the same window again');
  assert.equal(second.result.tab, 11);
  // only what the table names of an answer
  assert.deepEqual((await call(socket, 'cdp', {tab: 10, method: 'Runtime.evaluate', params: {expression: '1'}})).result, {result: {type: 'string', value: 'Runtime.evaluate'}});
  // never the person's own tab, nothing past the page, no files, no other kinds of address
  for (const [op, args] of [['cdp', {tab: 1, method: 'Runtime.evaluate', params: {}}], ['close', {tab: 1}], ['activate', {tab: 1}],
    ['cdp', {tab: 10, method: 'Network.getAllCookies'}], ['cdp', {tab: 10, method: 'Storage.getCookies'}],
    ['cdp', {tab: 10, method: 'DOM.setFileInputFiles', params: {files: ['/etc/passwd']}}], ['cdp', {tab: 10, method: 'Browser.close'}],
    ['cdp', {tab: 10, method: 'Page.navigate', params: {url: 'file:///etc/passwd'}}], ['open', {url: 'chrome://settings'}],
    ['open', {url: 'javascript:alert(1)'}], ['debugger', {}]]) {
    assert.ok((await call(socket, op, args)).error, op + ' ' + JSON.stringify(args));
  }
  assert.ok(!did.some(d => d[0] === 'cdp' && d[1] === 1));
  assert.ok(!did.some(d => d[0] === 'removed' && d[1] === 1));
});

test('events, changes and closed tabs go to the Machine, only for its own tabs', async () => {
  const {socket, ext, tabs} = await connected();
  await call(socket, 'open', {url: 'https://shop.example/'});
  ext.debugger.onEvent.fire({tabId: 10}, 'Page.loadEventFired', {timestamp: 1});
  ext.debugger.onEvent.fire({tabId: 1}, 'Page.loadEventFired', {timestamp: 2});
  await settle();
  assert.deepEqual(socket.of('event'), [{type: 'event', tab: 10, method: 'Page.loadEventFired', params: {timestamp: 1}}]);
  tabs.get(10).title = 'Shop';
  ext.tabs.onUpdated.fire(10, {title: 'Shop'});
  ext.tabs.onUpdated.fire(1, {title: 'Bank'});
  await settle();
  assert.deepEqual(socket.of('tab'), [{type: 'tab', tab: 10, info: {targetId: 'T10', url: 'https://shop.example/', title: 'Shop'}}]);
  ext.tabs.onRemoved.fire(10);
  ext.tabs.onRemoved.fire(1);
  await settle();
  assert.deepEqual(socket.of('gone'), [{type: 'gone', tab: 10}]);
});

test('Stop ends it at once, and the debugging bar closed does too', async () => {
  let {socket, control, did, attached, ext, store, sockets} = await connected();
  await call(socket, 'open', {url: 'https://shop.example/'});
  await control.stop();
  assert.ok(!attached.has(10));
  assert.ok(did.some(d => d[0] === 'removed' && d[1] === 10), 'its tab closed: nothing of its page keeps running');
  assert.ok(did.some(d => d[0] === 'badge' && d[1] === ''));
  assert.deepEqual(socket.of('state').pop(), {type: 'state', prefer: 'computer', stopped: true, private: false});
  assert.ok((await call(socket, 'open', {url: 'https://shop.example/'})).error, 'nothing until the person lets it');
  assert.ok((await call(socket, 'cdp', {tab: 10, method: 'Runtime.evaluate'})).error);
  socket = await resumed(control, sockets);
  assert.equal(store.controlStopped, false);
  await call(socket, 'open', {url: 'https://shop.example/'});
  ext.debugger.onDetach.fire({tabId: 11}, 'canceled_by_user');
  await settle();
  assert.equal(store.controlStopped, true);
  assert.ok(did.some(d => d[0] === 'removed' && d[1] === 11), 'the debugging bar closed: its tab closed too');
  assert.deepEqual(socket.of('state').pop(), {type: 'state', prefer: 'computer', stopped: true, private: false});
});

test('Resume while Stop still closes tabs: a new connection with no borrow, the Machine told of Stop before any wait', async () => {
  let {socket, control, ext, sockets} = await connected({controlPrefer: 'machine'});
  socket.receive({type: 'grant', active: true});
  const tab = (await call(socket, 'open', {url: 'https://shop.example/'})).result.tab;
  assert.ok(tab);
  let letGo;
  const detach = ext.debugger.detach;
  ext.debugger.detach = args => new Promise(resolve => { letGo = () => resolve(detach(args)); });
  const stopping = control.stop();
  assert.deepEqual(socket.of('state').pop(), {type: 'state', prefer: 'machine', stopped: true, private: false}, 'before any wait');
  const resuming = resumed(control, sockets);
  await settle();
  letGo();
  await stopping;
  socket = await resuming;
  assert.equal(sockets.length, 2, 'a new connection');
  assert.equal(sockets[0].readyState, 3, 'the old one closed');
  assert.equal((await call(socket, 'open', {url: 'https://shop.example/'})).error, 'Not borrowed', 'a fresh borrow click first');
  assert.equal((await call(sockets[0], 'open', {url: 'https://shop.example/'})), undefined, 'nothing on the old one');
  assert.equal(socket.of('hello')[0].stopped, false);
  assert.deepEqual(socket.of('hello')[0].tabs, []);
  socket.receive({type: 'grant', active: true});
  assert.ok((await call(socket, 'open', {url: 'https://shop.example/'})).result, 'with one, it acts again');
});

test('an open still on its way when Stop came leaves nothing attached', async () => {
  let {socket, control, ext, attached, tabs, sockets} = await connected();
  let letGo;
  const create = ext.windows.create;
  ext.windows.create = args => new Promise(resolve => { letGo = () => resolve(create(args)); });
  const id = (socket.next = (socket.next || 0) + 1);
  socket.receive({type: 'call', id, op: 'open', args: {url: 'https://shop.example/'}});
  await settle();
  await control.stop();
  letGo();
  await settle();
  assert.equal(socket.of('reply').find(r => r.id === id).error, 'Stopped');
  assert.equal(attached.size, 0);
  assert.ok(![...tabs.keys()].some(k => k >= 10), 'the late tab closed again');
  // and one that was attaching when Stop came
  socket = await resumed(control, sockets);
  const attach = ext.debugger.attach;
  ext.debugger.attach = args => new Promise(resolve => { letGo = () => resolve(attach(args, '1.3')); });
  const second = (socket.next = (socket.next || 0) + 1);
  socket.receive({type: 'call', id: second, op: 'open', args: {url: 'https://shop.example/'}});
  await settle();
  await control.stop();
  letGo();
  await settle();
  assert.equal(socket.of('reply').find(r => r.id === second).error, 'Stopped');
  assert.equal(attached.size, 0);
});

test('only what the table names leaves this browser: every case the Machine’s switch passes too', async () => {
  for (const [url, shown] of CASES.urls) assert.equal(Control.shownUrl(url), shown, url);
  for (const {method, params, shown} of CASES.events) assert.deepEqual(Control.eventParams(method, params), shown, method);
  for (const {method, result, shown} of CASES.results) assert.deepEqual(Control.result(method, result), shown, method);
  for (const {method, params, sent} of CASES.params) assert.deepEqual(Control.sentParams(method, params), sent, method);
  for (const method of CASES.refused) assert.ok(!Control.allowed(method), method);
  // Every command names its params; one the table doesn't name sends none (never all of them)
  const Schema = require('../cdp-schema.js');
  assert.deepEqual(Object.keys(Schema.params).sort(), Object.keys(Schema.commands).sort());
  assert.deepEqual(Control.sentParams('Page.unlisted', {url: 'https://a.example/'}), {});
  // and through a tab: events and answers alike
  const {socket, ext, did, tabs} = await connected();
  await call(socket, 'open', {url: 'https://shop.example/'});
  await call(socket, 'cdp', {tab: 10, method: 'Network.enable'});
  for (const {method, params} of CASES.events) ext.debugger.onEvent.fire({tabId: 10}, method, params);
  await settle();
  assert.deepEqual(socket.of('event').map(e => [e.method, e.params]), CASES.events.filter(e => e.shown).map(e => [e.method, e.shown]));
  for (const {method, result, shown} of CASES.results) {
    ext.debugger.sendCommand = policed(async () => result, tabs, true);
    const params = method === 'Page.navigate' ? {url: 'https://shop.example/'} : {};
    assert.deepEqual((await call(socket, 'cdp', {tab: 10, method, params})).result, shown, method);
  }
  for (const method of CASES.refused) assert.equal((await call(socket, 'cdp', {tab: 10, method, params: {}})).error, 'Not here', method);
  let asked = null;
  ext.debugger.sendCommand = policed(async (target, method, params) => { asked = params; return {}; }, tabs);
  await call(socket, 'cdp', {tab: 10, method: 'Page.createIsolatedWorld', params: {frameId: 'F', grantUniveralAccess: true}});
  assert.deepEqual(asked, {frameId: 'F'});
  // a param of the wrong shape, or a file in a drag: the command doesn't reach the tab at all
  asked = null;
  for (const {method, params} of CASES.params.filter(c => c.sent === null)) {
    assert.equal((await call(socket, 'cdp', {tab: 10, method, params})).error, 'Not here', method);
  }
  assert.equal(asked, null);
  await call(socket, 'cdp', {tab: 10, method: 'Input.dispatchDragEvent', params: {type: 'dragCancel', x: 1, y: 2, data: {items: [], files: [], dragOperationsMask: 1}}});
  assert.deepEqual(asked, {type: 'dragCancel', x: 1, y: 2, data: {items: [], dragOperationsMask: 1}});
  assert.ok(!JSON.stringify(socket.sent).includes('FIXTURE'));
  assert.ok(!did.some(d => d[0] === 'cdp' && CASES.refused.includes(d[2])));
});

test('a signed address opens with its key, and the Machine sees it without', async () => {
  const {socket, tabs} = await connected();
  const signed = 'https://files.example/download?token=FIXTURE&name=report.pdf';
  const opened = await call(socket, 'open', {url: signed});
  assert.equal(tabs.get(10).url, signed);
  assert.equal(opened.result.info.url, 'https://files.example/download?token=&name=');
});

test('no answer of its own reaches the cookie jar', async () => {
  const {socket} = await connected();
  await call(socket, 'open', {url: 'https://shop.example/'});
  for (const method of ['Fetch.fulfillRequest', 'Fetch.continueResponse', 'Network.continueInterceptedRequest', 'Network.setRequestInterception']) {
    assert.ok((await call(socket, 'cdp', {tab: 10, method, params: {requestId: '1'}})).error, method);
  }
  for (const method of ['Fetch.enable', 'Fetch.continueRequest', 'Fetch.failRequest', 'Fetch.continueWithAuth']) assert.ok(Control.allowed(method), method);
});

test('a tab the person moves out of the group or window is theirs again', async () => {
  const {socket, ext, tabs, attached, did} = await connected();
  await call(socket, 'open', {url: 'https://shop.example/'});
  await call(socket, 'open', {url: 'https://shop.example/2'});
  // out of its group, in its window: the page closes, its address opens in a window of the person's own
  tabs.get(10).groupId = -1;
  ext.tabs.onUpdated.fire(10, {groupId: -1});
  await settle();
  assert.deepEqual(socket.of('gone'), [{type: 'gone', tab: 10}]);
  assert.ok(!attached.has(10));
  assert.ok(!tabs.has(10), 'the page the Machine ran is closed');
  const fresh = [...tabs.values()].find(t => t.url === 'https://shop.example/' && t.id !== 10);
  assert.ok(fresh && fresh.windowId !== 50 && did.some(d => d[0] === 'window' && d[1] === true), 'reopened in a window of theirs');
  tabs.get(fresh.id).url = 'https://private.example/';
  ext.tabs.onUpdated.fire(fresh.id, {url: 'https://private.example/', title: 'Private'});
  await settle();
  assert.deepEqual(socket.of('tab'), [], 'nothing about it goes to the Machine');
  assert.equal((await call(socket, 'close', {tab: 10})).error, 'No such tab');
  assert.ok(tabs.has(fresh.id), 'the new one is theirs');
  // dragged to their own window: reopened there
  tabs.get(11).windowId = 1;
  ext.tabs.onAttached.fire(11, {newWindowId: 1, newPosition: 0});
  await settle();
  assert.ok(!attached.has(11));
  assert.ok(!tabs.has(11));
  assert.ok([...tabs.values()].some(t => t.windowId === 1 && t.url === 'https://shop.example/2'));
  assert.equal((await call(socket, 'cdp', {tab: 11, method: 'Runtime.evaluate', params: {}})).error, 'No such tab');
});

test('a tab taken back while a script of the Machine’s runs: that page closes, its answer never goes', async () => {
  const {socket, ext, tabs} = await connected();
  const tab = (await call(socket, 'open', {url: 'https://shop.example/account'})).result.tab;
  const send = ext.debugger.sendCommand;
  let answer;
  ext.debugger.sendCommand = async (target, method, params) => {
    if (method === 'Runtime.evaluate' && params.expression === 'slow') return new Promise(resolve => { answer = resolve; });
    return send(target, method, params);
  };
  const id = (socket.next || 0) + 1;
  call(socket, 'cdp', {tab, method: 'Runtime.evaluate', params: {expression: 'slow'}});
  for (let i = 0; i < 20 && !answer; i++) await settle();
  assert.ok(answer, 'the script is running');
  tabs.get(tab).windowId = 1;  // the person drags it to their own window
  ext.tabs.onAttached.fire(tab, {newWindowId: 1, newPosition: 0});
  await settle();
  assert.ok(!tabs.has(tab), 'closed: nothing the Machine started there keeps running');
  assert.ok([...tabs.values()].some(t => t.windowId === 1 && t.url === 'https://shop.example/account'), 'its address, in a new tab of theirs');
  answer({result: {type: 'string', value: 'READ-AFTER-TAKEN'}});
  let reply;
  for (let i = 0; i < 50 && !(reply = socket.of('reply').find(r => r.id === id)); i++) await settle();
  assert.equal(reply.error, 'No such tab');
  assert.ok(!JSON.stringify(socket.sent).includes('READ-AFTER-TAKEN'));
});

test('a tab of its own on a page that isn’t a web page runs no command', async () => {
  const {socket, tabs} = await connected();
  await call(socket, 'open', {url: 'https://shop.example/'});
  tabs.get(10).url = 'file:///home/person/notes.txt';
  assert.equal((await call(socket, 'cdp', {tab: 10, method: 'Runtime.evaluate', params: {expression: '1'}})).error, 'Not here');
});

test('Disconnect while it connects opens nothing', async () => {
  const f = fake();
  let letGo;
  const targets = f.ext.debugger.getTargets;
  f.ext.debugger.getTargets = () => new Promise(resolve => { letGo = () => resolve(targets()); });
  const connecting = f.control.connect(LINK);
  f.control.connect(LINK);  // the alarm again meanwhile: one connection at most
  await settle();
  await f.control.end();
  letGo();
  await connecting;
  assert.equal(f.sockets.length, 0);
});

test('Browse with: set here or from the Machine’s card, and the Machine is told', async () => {
  const {socket, control, store} = await connected();
  await control.setPrefer('machine');
  assert.deepEqual(socket.of('state').pop(), {type: 'state', prefer: 'machine', stopped: false, private: false});
  socket.receive({type: 'prefer', prefer: 'computer'});
  await settle();
  assert.equal(store.controlPrefer, 'computer');
  socket.receive({type: 'prefer', prefer: 'anywhere'});
  await control.setPrefer('elsewhere');
  await settle();
  assert.equal(store.controlPrefer, 'computer');
});

test('after a bye or a drop it waits before connecting again, its tabs closed; Disconnect ends it', async () => {
  const {socket, control, sockets, advance, attached, did} = await connected();
  await call(socket, 'open', {url: 'https://shop.example/'});
  socket.receive({type: 'bye', reason: 'replaced'});
  socket.close();
  await settle();
  assert.ok(did.some(d => d[0] === 'removed' && d[1] === 10), 'the drop closed its tab');
  assert.ok(!attached.has(10));
  await control.connect(LINK);
  assert.equal(sockets.length, 1);
  advance(301000);
  await control.connect(LINK);
  assert.equal(sockets.length, 2);
  sockets[1].open();
  await settle();
  assert.deepEqual(sockets[1].of('hello')[0].tabs, []);  // a task starts again in new tabs
  await control.end();
  assert.equal(sockets[1].readyState, 3);
});

test('a connection that goes silent (no close, no pong) is lost after missed pongs: its tabs close, nothing pending acts', async () => {
  const {socket, ext, did, attached, intervals, control, sockets} = await connected();
  assert.ok((await call(socket, 'open', {url: 'https://shop.example/'})).result);
  const ping = intervals[intervals.length - 1].f;
  ping();
  socket.receive({type: 'pong'});  // answered: alive
  ping();
  socket.receive({type: 'pong'});
  ping();
  await settle();
  assert.ok(!did.some(d => d[0] === 'removed'), 'an answered ping keeps it');
  socket.close = () => undefined;  // the close never reaches Chrome
  let letGo;
  const get = ext.tabs.get;
  ext.tabs.get = id => { ext.tabs.get = get; return new Promise(resolve => { letGo = () => resolve(get(id)); }); };
  const id = (socket.next += 1);
  socket.receive({type: 'call', id, op: 'cdp', args: {tab: 10, method: 'Runtime.evaluate', params: {expression: '1'}}});
  await settle();
  const before = did.length;
  ping();
  ping();  // two pings left without a pong
  await settle();
  assert.ok(!did.slice(before).some(d => d[0] === 'removed'), 'not yet');
  ping();
  await settle();
  letGo();
  await settle();
  const after = did.slice(before);
  assert.ok(after.some(d => d[0] === 'removed' && d[1] === 10), 'its tab closed');
  assert.ok(!attached.has(10));
  assert.ok(!after.some(d => d[0] === 'cdp' || d[0] === 'update'), 'acted after: ' + JSON.stringify(after));
  assert.deepEqual(socket.of('reply').filter(r => r.id === id), []);
  await control.connect(LINK);  // the next minute's alarm connects again
  assert.equal(sockets.length, 2);
});

test('the browser removed on the Machine mid-task under Prefer this computer: its tabs close and nothing pending acts', async () => {
  for (const [op, args] of [['close', {tab: 10}], ['activate', {tab: 10}], ['cdp', {tab: 10, method: 'Runtime.evaluate', params: {expression: '1'}}]]) {
    const {socket, ext, did, attached, store} = await connected({controlPrefer: 'computer'});
    assert.equal(store.controlPrefer, 'computer');
    assert.ok((await call(socket, 'open', {url: 'https://shop.example/'})).result);
    let letGo;
    const get = ext.tabs.get;
    ext.tabs.get = id => { ext.tabs.get = get; return new Promise(resolve => { letGo = () => resolve(get(id)); }); };  // the next lookup only
    const id = (socket.next += 1);
    socket.receive({type: 'call', id, op, args});
    await settle();
    const before = did.length;
    socket.close();  // the Machine closed the socket (Remove on its card)
    await settle();
    letGo();
    await settle();
    const after = did.slice(before);
    assert.ok(after.some(d => d[0] === 'removed' && d[1] === 10), op + ': its tab closed');
    assert.ok(!attached.has(10));
    assert.ok(!after.some(d => d[0] === 'update' || d[0] === 'cdp' || d[0] === 'activate'), op + ' acted after the close: ' + JSON.stringify(after));
    assert.deepEqual(socket.of('reply').filter(r => r.id === id), [], op + ': no reply on a closed connection');
  }
});

test('after Chrome stopped the worker, its still-attached tabs are closed: a task starts again in a new window', async () => {
  const first = await connected();
  await call(first.socket, 'open', {url: 'https://shop.example/'});
  const again = fake({stored: first.store});
  for (const [id, tab] of first.tabs) again.tabs.set(id, tab);
  again.attached.add(10);
  again.attached.add(1);  // the person's own tab, attached by someone else: never touched
  await again.control.connect(LINK);
  again.sockets[0].open();
  await settle();
  assert.deepEqual(again.sockets[0].of('hello')[0].tabs, []);
  assert.ok(!again.attached.has(10) && again.attached.has(1));
  assert.ok(again.did.some(d => d[0] === 'removed' && d[1] === 10));
  assert.ok(!again.did.some(d => d[0] === 'removed' && d[1] === 1));
  assert.ok((await call(again.sockets[0], 'cdp', {tab: 10, method: 'Page.reload'})).error);
  const reopened = await call(again.sockets[0], 'open', {url: 'https://shop.example/'});
  assert.ok(reopened.result, JSON.stringify(reopened));
  assert.ok(again.did.some(d => d[0] === 'window'), 'a new window of its own');
});

test('the person’s own computer and network stay out, unless they allow private sites', async () => {
  const {socket, ext, control, store, tabs} = await connected();
  const rules = [];
  const chrome = ext.declarativeNetRequest;
  ext.declarativeNetRequest = {...chrome, updateSessionRules: async change => { rules.push(change); await chrome.updateSessionRules(change); }};
  for (const url of ['http://localhost:8080/', 'http://127.1/', 'http://192.168.1.1/', 'http://[::1]/', 'http://printer/', 'http://nas.local/',
    'http://100.101.102.103/', 'http://169.254.169.254/latest/', 'http://[::ffff:7f00:1]/']) {
    assert.ok((await call(socket, 'open', {url})).error, url);
  }
  await call(socket, 'open', {url: 'https://shop.example/'});
  assert.ok((await call(socket, 'cdp', {tab: 10, method: 'Page.navigate', params: {url: 'http://10.0.0.1/'}})).error);
  // Chrome blocks them in its tabs, a redirect or a page's own request too
  const added = rules.pop().addRules;
  assert.ok(added.every(r => r.condition.tabIds.join() === '10'));
  // never the clipboard, whatever the site was allowed: a policy for each page and frame, in place of the site's own
  // (Private sites on too, below)
  assert.deepEqual(added.shift().action.responseHeaders, [{header: 'Permissions-Policy', operation: 'set', value: 'clipboard-read=(), clipboard-write=()'}]);
  // no worker in its pages (a shared or service worker's requests have no tab): one more policy for each
  assert.deepEqual(added.pop().action.responseHeaders, [{header: 'Content-Security-Policy', operation: 'append', value: "worker-src 'none'"}]);
  assert.ok(added.every(r => r.action.type === 'block'));
  // every WebSocket and WebTransport from its tabs, whatever its address
  assert.deepEqual(added.pop().condition, {tabIds: [10], resourceTypes: ['websocket', 'webtransport']});
  assert.deepEqual(added.pop().condition.requestDomains, Control.PRIVATE_NAMES);
  const filters = added.map(r => new RegExp(r.condition.regexFilter));
  const blocked = url => filters.some(f => f.test(url));
  // (as Chrome spells an address: lower case, IPv4 as four numbers)
  for (const url of ['http://127.0.0.1/x', 'http://10.1.2.3:8080/', 'ws://localhost/', 'http://printer/', 'http://u:p@192.168.0.1/',
    'https://172.20.1.1', 'http://100.64.0.1/', 'http://169.254.169.254/latest', 'http://[fd00::1]/', 'http://[::1]:3000/', 'http://[::ffff:7f00:1]/']) {
    assert.ok(blocked(url), url);
  }
  for (const url of ['https://example.com/', 'https://10.example.com/', 'https://example.com/?next=http://10.0.0.1/', 'http://172.32.0.1/',
    'http://100.128.0.1/', 'http://[2606:4700::1111]/']) {
    assert.ok(!blocked(url), url);
  }
  // A name that led to an address on the person's network anyway: that tab closes before anything of it goes out
  ext.debugger.onEvent.fire({tabId: 10}, 'Network.responseReceived', {requestId: '1', response: {url: 'https://rebind.example/', remoteIPAddress: '192.168.1.1', status: 200}});
  await settle();
  assert.ok(!tabs.has(10));
  assert.deepEqual(socket.of('event'), []);
  assert.deepEqual(socket.of('gone'), [{type: 'gone', tab: 10}]);
  // A page with no address to check (a service worker's or the cache's answer): closed the same way
  for (const response of [{fromServiceWorker: true}, {fromDiskCache: true, remoteIPAddress: '93.184.216.34'}, {}]) {
    const {tab} = (await call(socket, 'open', {url: 'https://intranet.example/'})).result;
    assert.ok(tabs.has(tab));
    ext.debugger.onEvent.fire({tabId: tab}, 'Network.responseReceived', {requestId: 'r' + tab, type: 'Document',
      response: {url: 'https://intranet.example/', status: 200, ...response}});
    await settle();
    assert.ok(!tabs.has(tab), JSON.stringify(response));
  }
  assert.deepEqual(socket.of('event'), []);
  // an image from the cache is no page: it stays
  const image = (await call(socket, 'open', {url: 'https://shop.example/'})).result.tab;
  ext.debugger.onEvent.fire({tabId: image}, 'Network.responseReceived', {requestId: 'i', type: 'Image',
    response: {url: 'https://shop.example/a.png', status: 200, fromDiskCache: true}});
  await settle();
  assert.ok(tabs.has(image));
  // Allowed in the settings: the Machine is told, and nothing is blocked
  await control.setPrivate(true);
  assert.equal(store.controlPrivate, true);
  assert.deepEqual(socket.of('state').pop(), {type: 'state', prefer: 'computer', stopped: false, private: true});
  const allowed = (await call(socket, 'open', {url: 'http://192.168.1.1/'})).result.tab;
  assert.deepEqual(rules.pop().addRules.map(r => r.id), [Control.clipboardRule([]).id]);  // the clipboard's only
  ext.debugger.onEvent.fire({tabId: allowed}, 'Network.responseReceived', {requestId: '2', response: {remoteIPAddress: '10.0.0.1', status: 200}});
  await settle();
  assert.ok(tabs.has(allowed));
  // ...but a page whose clipboard policy can't be confirmed closes its tab, Private sites on too (fails closed): one
  // its site's service worker or the cache gave, or one without the policy as Chrome got it
  const POLICY = {'Permissions-Policy': 'camera=()\nclipboard-read=(), clipboard-write=()'};
  for (const response of [{fromServiceWorker: true, remoteIPAddress: '93.184.216.34', headers: POLICY}, {fromDiskCache: true, headers: POLICY},
    {remoteIPAddress: '93.184.216.34', headers: {}}, {remoteIPAddress: '93.184.216.34', headers: {'permissions-policy': 'clipboard-read=()'}}]) {
    const {tab} = (await call(socket, 'open', {url: 'https://shop.example/'})).result;
    ext.debugger.onEvent.fire({tabId: tab}, 'Network.responseReceived', {requestId: 'p' + tab, type: 'Document',
      response: {url: 'https://shop.example/', status: 200, ...response}});
    await settle();
    assert.ok(!tabs.has(tab), JSON.stringify(response));
  }
  const kept = (await call(socket, 'open', {url: 'https://shop.example/'})).result.tab;
  ext.debugger.onEvent.fire({tabId: kept}, 'Network.responseReceived', {requestId: 'k', type: 'Document',
    response: {url: 'https://shop.example/', status: 200, remoteIPAddress: '93.184.216.34', headers: POLICY}});
  await settle();
  assert.ok(tabs.has(kept));
  assert.ok(Control.privateHost('fe80::1') && !Control.privateHost('2606:4700::1111') && !Control.privateHost('8.8.8.8'));
});

test('another site’s frame in a process of its own gets the same checks before it runs, and stays the extension’s', async () => {
  const {socket, ext, did, tabs} = await connected();
  const tab = (await call(socket, 'open', {url: 'https://shop.example/'})).result.tab;
  assert.ok(did.some(d => d[0] === 'cdp' && d[2] === 'Target.setAutoAttach' && d[3].autoAttach && d[3].waitForDebuggerOnStart && d[3].flatten));
  const send = ext.debugger.sendCommand;
  const child = [];
  let release;
  const held = new Promise(resolve => { release = resolve; });
  ext.debugger.sendCommand = async (target, method, params) => {
    if (!target.sessionId) return send(target, method, params);
    child.push([target.sessionId, method]);
    if (method === 'Network.enable') await held;  // set up slowly: the tab waits
    return {};
  };
  ext.debugger.onEvent.fire({tabId: tab}, 'Target.attachedToTarget', {sessionId: 'S1', targetInfo: {type: 'iframe', url: 'https://ads.example/'}, waitingForDebugger: true});
  await settle();
  // a command meanwhile waits for it
  const shot = call(socket, 'cdp', {tab, method: 'Page.captureScreenshot', params: {}});
  await new Promise(resolve => setTimeout(resolve, 100));
  assert.ok(!did.some(d => d[0] === 'cdp' && d[2] === 'Page.captureScreenshot'));
  release();
  await shot;
  for (let i = 0; i < 50 && !did.some(d => d[0] === 'cdp' && d[2] === 'Page.captureScreenshot'); i++) await new Promise(resolve => setTimeout(resolve, 20));
  assert.deepEqual(child, [['S1', 'Network.enable'], ['S1', 'Network.setBypassServiceWorker'], ['S1', 'Network.setCacheDisabled'],
    ['S1', 'Target.setAutoAttach'], ['S1', 'Runtime.runIfWaitingForDebugger']]);
  assert.ok(did.some(d => d[0] === 'cdp' && d[2] === 'Page.captureScreenshot'));
  // its events never reach the Machine; one from an address on the person's network closes the tab
  await call(socket, 'cdp', {tab, method: 'Network.enable'});
  ext.debugger.onEvent.fire({tabId: tab, sessionId: 'S1'}, 'Network.responseReceived', {requestId: 'x', type: 'Image',
    response: {url: 'https://lan.example/a.png', status: 200, remoteIPAddress: '93.184.216.34'}});
  await settle();
  assert.ok(tabs.has(tab));
  assert.ok(!socket.of('event').some(e => e.params && JSON.stringify(e.params).includes('lan.example')));
  ext.debugger.onEvent.fire({tabId: tab, sessionId: 'S1'}, 'Network.responseReceived', {requestId: 'y', type: 'Image',
    response: {url: 'https://lan.example/b.png', status: 200, remoteIPAddress: '192.168.1.20'}});
  await settle();
  assert.ok(!tabs.has(tab));
  // a frame that can't be set up closes its tab
  ext.debugger.sendCommand = send;
  const next = (await call(socket, 'open', {url: 'https://shop.example/'})).result.tab;
  ext.debugger.sendCommand = async (target, method, params) => { if (target.sessionId) throw new Error('gone'); return send(target, method, params); };
  ext.debugger.onEvent.fire({tabId: next}, 'Target.attachedToTarget', {sessionId: 'S2', targetInfo: {type: 'iframe'}});
  await settle();
  assert.ok(!tabs.has(next));
  // where Chrome gives no frame sessions: other sites' frames are blocked in that tab (Private sites off)
  ext.debugger.sendCommand = async (target, method, params) => { if (method === 'Target.setAutoAttach') throw new Error('no'); return send(target, method, params); };
  const bare = (await call(socket, 'open', {url: 'https://shop.example/'})).result.tab;
  const set = await ext.declarativeNetRequest.getSessionRules();
  assert.deepEqual(set.find(r => r.id === Control.framesRule([]).id).condition, {tabIds: [bare], resourceTypes: ['sub_frame'], domainType: 'thirdParty'});
});

test('opening a tab waits for a worker Chrome attaches during navigation', async () => {
  const {socket, ext} = await connected();
  let resume, started = false;
  const held = new Promise(resolve => { resume = resolve; });
  const send = ext.debugger.sendCommand, update = ext.tabs.update;
  ext.debugger.sendCommand = async (target, method, params) => {
    if (target.sessionId && method === 'Runtime.runIfWaitingForDebugger') {
      started = true;
      await held;
    }
    return send(target, method, params);
  };
  ext.tabs.update = async (tabId, change) => {
    await update(tabId, change);
    if (change.url) ext.debugger.onEvent.fire({tabId}, 'Target.attachedToTarget',
      {sessionId: 'worker', targetInfo: {type: 'service_worker'}, waitingForDebugger: true});
  };
  const url = 'https://shop.example/';
  try {
    const early = await call(socket, 'open', {url});
    assert.ok(started);
    assert.equal(early, undefined, 'no Busy error or tab data while the worker is still being set up');
  } finally {
    resume();
  }
  const reply = () => socket.of('reply').find(r => r.id === socket.next);
  for (let i = 0; i < 50 && !reply(); i++) await new Promise(resolve => setTimeout(resolve, 20));
  assert.equal(reply()?.result?.info?.url, url);
  assert.equal((await call(socket, 'cdp', {tab: reply().result.tab, method: 'Runtime.evaluate', params: {expression: '1'}})).error, undefined);
});

test('while a frame is set up nothing of its tab goes: no screencast frame (dropped, not kept), answer or tab update', async () => {
  const {socket, ext, tabs} = await connected();
  const tab = (await call(socket, 'open', {url: 'https://shop.example/'})).result.tab;
  const send = ext.debugger.sendCommand;
  let release, answer;
  const held = new Promise(resolve => { release = resolve; });
  const late = new Promise(resolve => { answer = resolve; });
  ext.debugger.sendCommand = async (target, method, params) => {
    if (target.sessionId) { if (method === 'Network.enable') await held; return {}; }
    if (method === 'Runtime.evaluate' && params.expression === 'slow') return late;  // answers during the setup
    return send(target, method, params);
  };
  await call(socket, 'cdp', {tab, method: 'Page.startScreencast', params: {}});  // a screencast already running
  const frame = n => ext.debugger.onEvent.fire({tabId: tab}, 'Page.screencastFrame', {data: 'FRAME-' + n, sessionId: n, metadata: {}});
  frame(1);
  await settle();
  const before = socket.of('event').filter(e => e.method === 'Page.screencastFrame').length;
  assert.equal(before, 1);
  const slowId = (socket.next || 0) + 1;
  call(socket, 'cdp', {tab, method: 'Runtime.evaluate', params: {expression: 'slow'}});
  await settle();
  ext.debugger.onEvent.fire({tabId: tab}, 'Target.attachedToTarget', {sessionId: 'S1', targetInfo: {type: 'iframe'}, waitingForDebugger: true});
  await settle();
  frame(2);
  tabs.get(tab).title = 'New title';
  ext.tabs.onUpdated.fire(tab, {title: 'New title'}, tabs.get(tab));
  answer({result: {type: 'string', value: 'READ-DURING-SETUP'}});
  let reply;
  for (let i = 0; i < 50 && !(reply = socket.of('reply').find(r => r.id === slowId)); i++) await settle();
  assert.equal(reply.error, 'Busy');
  assert.ok(!JSON.stringify(socket.of('reply')).includes('READ-DURING-SETUP'));
  assert.equal(socket.of('event').filter(e => e.method === 'Page.screencastFrame').length, before);
  assert.ok(!socket.of('tab').some(t => t.info && t.info.title === 'New title'));
  release();
  for (let i = 0; i < 20; i++) await settle();
  frame(3);  // set up: frames go again; the one from the setup never does
  await settle();
  assert.deepEqual(socket.of('event').filter(e => e.method === 'Page.screencastFrame').map(e => e.params.data), ['FRAME-1', 'FRAME-3']);
  // an answer asked before a frame's set up began, coming after that set up is done: dropped too
  let later;
  const after = new Promise(resolve => { later = resolve; });
  ext.debugger.sendCommand = async (target, method, params) => {
    if (target.sessionId) return {};
    if (method === 'Runtime.evaluate' && params.expression === 'slow') return after;
    return send(target, method, params);
  };
  const inFlight = (socket.next || 0) + 1;
  call(socket, 'cdp', {tab, method: 'Runtime.evaluate', params: {expression: 'slow'}});
  await settle();
  ext.debugger.onEvent.fire({tabId: tab}, 'Target.attachedToTarget', {sessionId: 'S2', targetInfo: {type: 'iframe'}, waitingForDebugger: true});
  for (let i = 0; i < 20; i++) await settle();
  later({result: {type: 'string', value: 'ASKED-BEFORE-SETUP'}});
  for (let i = 0; i < 50 && !(reply = socket.of('reply').find(r => r.id === inFlight)); i++) await settle();
  assert.equal(reply.error, 'Busy');
  assert.ok(!JSON.stringify(socket.of('reply')).includes('ASKED-BEFORE-SETUP'));
  assert.equal((await call(socket, 'cdp', {tab, method: 'Runtime.evaluate', params: {expression: '1'}})).error, undefined, 'asked again: it goes');
});

test('a command reaches a page only once Chrome applies the clipboard policy there: else its tab closes first', async () => {
  const {socket, ext, did, tabs} = await connected();
  const tab = (await call(socket, 'open', {url: 'https://shop.example/'})).result.tab;
  // read in the extension's own world of the frame, before the command, once per document
  assert.equal((await call(socket, 'cdp', {tab, method: 'Runtime.evaluate', params: {expression: '1'}})).error, undefined);
  const worlds = () => did.filter(d => d[0] === 'cdp' && d[2] === 'Runtime.evaluate' && d[1] === tab).length;
  assert.equal(worlds(), 1);  // the Machine's own (the check's answers are the fake's: policed)
  // a frame of the page whose policy allows the clipboard (the site's header made it invalid): the tab closes, the
  // command never goes
  const send = ext.debugger.sendCommand;
  ext.debugger.sendCommand = async (target, method, params) => method === 'Page.getFrameTree'
    ? {frameTree: {frame: {id: 'F', loaderId: 'L2', url: 'https://shop.example/'}, childFrames: [{frame: {id: 'C', loaderId: 'L3', url: 'https://shop.example/f'}}]}}
    : method === 'Page.createIsolatedWorld' ? {executionContextId: params.frameId === 'C' ? 78 : 77}
    : method === 'Runtime.evaluate' && params.contextId ? {result: {type: 'boolean', value: params.contextId === 78}}
    : send(target, method, params);
  assert.equal((await call(socket, 'cdp', {tab, method: 'Runtime.evaluate', params: {expression: '2'}})).error, 'No such tab');
  await settle();
  assert.ok(!tabs.has(tab));
  assert.ok(!did.some(d => d[0] === 'cdp' && d[3] && d[3].expression === '2'));
  // the top frame unreadable, or no policy API: closed the same way
  for (const answer of [() => { throw new Error('gone'); }, () => ({result: {type: 'string', value: 'unknown'}})]) {
    ext.debugger.sendCommand = send;
    const next = (await call(socket, 'open', {url: 'https://shop.example/'})).result.tab;
    ext.debugger.sendCommand = async (target, method, params) => method === 'Runtime.evaluate' && params.contextId === 77 ? answer() : send(target, method, params);
    assert.equal((await call(socket, 'cdp', {tab: next, method: 'Runtime.evaluate', params: {expression: '3'}})).error, 'No such tab');
    await settle();
    assert.ok(!tabs.has(next));
  }
});

test('a tab loads nothing before Chrome confirmed the fence and the address check is on', async () => {
  const {socket, did, ext, tabs, control} = await connected();
  await call(socket, 'open', {url: 'https://shop.example/'});
  const at = kind => did.findIndex(d => kind(d));
  const made = did.find(d => d[0] === 'window');
  assert.ok(made);
  assert.equal([...tabs.values()].find(t => t.id === 10).url, 'https://shop.example/');
  const fenced = at(d => d[0] === 'rules' && d[1] > 0), watching = at(d => d[0] === 'cdp' && d[2] === 'Network.enable');
  const loaded = at(d => d[0] === 'update' && d[2].url === 'https://shop.example/');
  assert.ok(fenced >= 0 && watching > fenced && loaded > watching, JSON.stringify(did));
  // A site's own service worker and Chrome's cache are bypassed, before the page loads
  const bypass = at(d => d[0] === 'cdp' && d[2] === 'Network.setBypassServiceWorker' && d[3].bypass === true);
  const uncached = at(d => d[0] === 'cdp' && d[2] === 'Network.setCacheDisabled' && d[3].cacheDisabled === true);
  assert.ok(bypass > watching && uncached > watching && loaded > bypass && loaded > uncached, JSON.stringify(did));
  // ...and Private sites on too: the clipboard policy comes with the network's answer, never a worker's
  await control.setPrivate(true);
  did.length = 0;
  await call(socket, 'open', {url: 'https://shop.example/on'});
  const onLoaded = at(d => d[0] === 'update' && d[2].url === 'https://shop.example/on');
  const onBypass = at(d => d[0] === 'cdp' && d[2] === 'Network.setBypassServiceWorker' && d[3].bypass === true);
  const onUncached = at(d => d[0] === 'cdp' && d[2] === 'Network.setCacheDisabled' && d[3].cacheDisabled === true);
  assert.ok(onBypass >= 0 && onUncached >= 0 && onLoaded > onBypass && onLoaded > onUncached, JSON.stringify(did));
  await control.setPrivate(false);
  // Chrome refused the rules, or has none: no tab, unless the person allowed private sites
  ext.declarativeNetRequest.getSessionRules = async () => [];
  assert.equal((await call(socket, 'open', {url: 'https://shop.example/2'})).error, 'Not here');
  delete ext.declarativeNetRequest;
  assert.equal((await call(socket, 'open', {url: 'https://shop.example/3'})).error, 'Not here');
  assert.ok(![...tabs.keys()].some(k => k > 10), 'the tabs it made closed again');
  // nor without the address check
  const f = await connected();
  f.ext.debugger.sendCommand = async (target, method) => { if (method === 'Network.enable') throw new Error('nope'); return {}; };
  assert.ok((await call(f.socket, 'open', {url: 'https://shop.example/'})).error);
  assert.equal(f.attached.size, 0);
});

test('nothing of a tab goes out after Stop, and an attach that lands after it is undone', async () => {
  let {socket, control, ext, attached, tabs, sockets} = await connected();
  await call(socket, 'open', {url: 'https://shop.example/'});
  // an event Chrome gives as Stop comes (the event is looked at without a wait, so none is half way)
  let letGo;
  const stopping = control.stop();
  ext.debugger.onEvent.fire({tabId: 10}, 'Page.loadEventFired', {timestamp: 1});
  await stopping;
  await settle();
  assert.deepEqual(socket.of('event'), []);
  ext.tabs.onUpdated.fire(10, {title: 'After'});  // (closed by Stop: Chrome may still tell of it)
  await settle();
  assert.deepEqual(socket.of('tab'), []);
  // Stop while it looked the target up: not the Machine's
  socket = await resumed(control, sockets);
  const targets = ext.debugger.getTargets;
  ext.debugger.getTargets = () => new Promise(resolve => { letGo = () => resolve(targets()); });
  const id = (socket.next = (socket.next || 0) + 1);
  socket.receive({type: 'call', id, op: 'open', args: {url: 'https://shop.example/'}});
  await settle();
  await control.stop();
  letGo();
  await settle();
  assert.equal(socket.of('reply').find(r => r.id === id).error, 'Stopped');
  assert.equal(attached.size, 0);
  assert.deepEqual(socket.of('hello')[0].tabs, []);
});

test('the commands it lets through are the table’s', () => {
  assert.ok(Control.allowed('Page.navigate'));
  assert.ok(Control.allowed('Input.dispatchKeyEvent'));
  assert.ok(Control.allowed('Network.getResponseBody') && Control.allowed('IO.read'));
  for (const m of ['Network.getCookies', 'Network.setCookie', 'Storage.clearDataForOrigin', 'Target.createTarget', 'Browser.close',
    'IndexedDB.requestData', 'Network.loadNetworkResource', 'Extensions.loadUnpacked', 'SystemInfo.getInfo']) assert.ok(!Control.allowed(m), m);
});

test('a call waiting on a lookup when Stop came never acts: close, activate and commands alike', async () => {
  for (const [op, args] of [['close', {tab: 10}], ['activate', {tab: 10}], ['cdp', {tab: 10, method: 'Runtime.evaluate', params: {expression: '1'}}]]) {
    const {socket, control, ext, did} = await connected();
    await call(socket, 'open', {url: 'https://shop.example/'});
    let letGo;
    const get = ext.tabs.get;
    ext.tabs.get = id => { ext.tabs.get = get; return new Promise(resolve => { letGo = () => resolve(get(id)); }); };  // the next lookup only
    const id = (socket.next += 1);
    socket.receive({type: 'call', id, op, args});
    await settle();
    const before = did.length;
    const stopping = control.stop();
    letGo();
    await stopping;
    await settle();
    assert.equal(socket.of('reply').find(r => r.id === id).error, 'Stopped', op);
    const after = did.slice(before);
    assert.ok(!after.some(d => d[0] === 'update' || d[0] === 'cdp'), op + ' acted after Stop: ' + JSON.stringify(after));
    assert.equal(after.filter(d => d[0] === 'removed').length, 1, 'closed once, by Stop itself');
    assert.ok(after.findIndex(d => d[0] === 'detach') < after.findIndex(d => d[0] === 'rules'), 'detaching starts before the rules');
  }
});

test('every browser call that changes something goes through act or undo', () => {
  const source = require('fs').readFileSync(require('path').join(__dirname, '..', 'control.js'), 'utf8');
  const READS = ['get', 'getTargets', 'query', 'getSessionRules'];
  const calls = [...source.matchAll(/ext\.(tabs|debugger|windows|tabGroups)\.(\w+)\(/g)].filter(m => !READS.includes(m[2]));
  assert.ok(calls.length > 10);
  for (const m of calls) {
    const line = source.slice(source.lastIndexOf('\n', m.index) + 1, source.indexOf('\n', m.index));
    assert.match(line, /\b(?:act\(began, [\w.]+, \(\) => |undo\(\(\) => )ext\./, line.trim());
  }
});

test('its window holds only tabs it made: any other is closed, and one its pages open elsewhere too', async () => {
  const {socket, ext, did, store} = await connected();
  const opened = await call(socket, 'open', {url: 'https://shop.example/'});
  assert.ok(opened.result, 'its own tab, made by it, stays');
  assert.ok(!did.some(d => d[0] === 'removed' && d[1] === 10));
  const second = await call(socket, 'open', {url: 'https://shop.example/2'});
  assert.ok(second.result && !did.some(d => d[0] === 'removed' && d[1] === 11), 'the second one too');
  // in its window: with its opener, with none, with a wrong one, and the person's own Ctrl+T
  ext.tabs.onCreated.fire({id: 77, openerTabId: 10, url: 'http://192.168.1.1/', windowId: 50});
  ext.tabs.onCreated.fire({id: 74, url: 'https://elsewhere.example/', windowId: 50});
  ext.tabs.onCreated.fire({id: 75, openerTabId: 1, url: 'https://elsewhere.example/', windowId: 50});
  ext.tabs.onCreated.fire({id: 76, pendingUrl: 'chrome://newtab/', windowId: 50});
  ext.tabs.onCreated.fire({id: 73, pendingUrl: 'about:blank#tm-00000000000000000000000000000000', windowId: 50});  // a guess at its own
  // elsewhere: one its page opened (a popup window), by its opener, or with none but by where Chrome says it came from
  ext.tabs.onCreated.fire({id: 80, openerTabId: 10, url: 'https://pop.example/', windowId: 60});
  ext.tabs.onCreated.fire({id: 81, url: 'https://pop.example/', windowId: 61});
  ext.webNavigation.onCreatedNavigationTarget.fire({sourceTabId: 11, tabId: 81, url: 'https://pop.example/'});
  ext.tabs.onCreated.fire({id: 82, openerTabId: 1, url: 'https://pop.example/', windowId: 62});
  ext.webNavigation.onCreatedNavigationTarget.fire({sourceTabId: 10, tabId: 82, url: 'https://pop.example/'});  // a wrong opener
  // the person's own, elsewhere: left alone
  ext.tabs.onCreated.fire({id: 78, openerTabId: 1, url: 'https://news.example/', windowId: 1});
  ext.webNavigation.onCreatedNavigationTarget.fire({sourceTabId: 1, tabId: 78, url: 'https://news.example/'});
  await settle();
  for (const id of [77, 74, 75, 76, 73, 80, 81, 82]) assert.ok(did.some(d => d[0] === 'removed' && d[1] === id), 'closed: ' + id);
  assert.ok(!did.some(d => d[0] === 'removed' && d[1] === 78));
  const rules = await ext.declarativeNetRequest.getSessionRules();
  assert.ok(rules.some(r => r.condition.tabIds.includes(77) && !r.condition.regexFilter && !r.condition.requestDomains), 'every request of it blocked');
  assert.ok(!rules.some(r => r.condition.tabIds.includes(78)));
  // with Private sites on too
  store.controlPrivate = true;
  ext.tabs.onCreated.fire({id: 79, openerTabId: 10, url: 'http://10.0.0.1/', windowId: 50});
  await settle();
  assert.ok(did.some(d => d[0] === 'removed' && d[1] === 79));
});

test('a tab the person moves out while it is being made is theirs for good: never attached, navigated or used', async () => {
  const {socket, ext, did, tabs} = await connected();
  let letGo;
  const targets = ext.debugger.getTargets;
  ext.debugger.getTargets = () => new Promise(resolve => { letGo = () => resolve(targets()); });
  const id = (socket.next = (socket.next || 0) + 1);
  socket.receive({type: 'call', id, op: 'open', args: {url: 'https://shop.example/'}});
  await settle();
  tabs.get(10).windowId = 1;  // dragged to their own window, while it looked the target up
  ext.tabs.onAttached.fire(10, {newWindowId: 1, newPosition: 0});
  letGo();
  await settle();
  assert.ok(socket.of('reply').find(r => r.id === id).error);
  assert.ok(!did.some(d => d[0] === 'update' && d[1] === 10), 'never sent to the address');
  assert.ok(!did.some(d => d[0] === 'removed' && d[1] === 10), 'theirs: left open');
  // and one moved out later, as Chrome has it now, without the event having come yet
  ext.debugger.getTargets = targets;
  const second = await call(socket, 'open', {url: 'https://shop.example/'});
  const tab = second.result.tab;
  tabs.get(tab).windowId = 1;
  assert.ok((await call(socket, 'cdp', {tab, method: 'Runtime.evaluate', params: {expression: '1'}})).error);
  assert.ok(!tabs.has(tab), 'closed, its address reopened as theirs');
  assert.ok((await call(socket, 'cdp', {tab, method: 'Runtime.evaluate', params: {expression: '1'}})).error, 'never again');
  assert.ok(!did.some(d => d[0] === 'cdp' && d[1] === tab && d[2] === 'Runtime.evaluate'));
});

test('an answer from the person’s own network: nothing of that tab leaves from that event on, before any wait', async () => {
  const {socket, ext, did, env} = await connected();
  await call(socket, 'open', {url: 'https://shop.example/'});
  await call(socket, 'cdp', {tab: 10, method: 'Network.enable'});
  // the settings lookup held: the decision waits, but the tab is quarantined already
  const get = env.storage.get;
  const waiting = [];
  env.storage.get = keys => new Promise(resolve => waiting.push(() => resolve(get(keys))));
  ext.debugger.onEvent.fire({tabId: 10}, 'Network.responseReceived', {requestId: '1', response: {url: 'https://router.example/', remoteIPAddress: '192.168.1.20', status: 200, headers: {}}});
  ext.debugger.onEvent.fire({tabId: 10}, 'Page.javascriptDialogOpening', {url: 'https://router.example/', message: 'admin password is hunter2', type: 'alert'});
  await settle();
  assert.deepEqual(socket.of('event'), []);
  env.storage.get = get;
  waiting.forEach(go => go());
  const reply = await call(socket, 'cdp', {tab: 10, method: 'Runtime.evaluate', params: {expression: 'document.body.innerText'}});
  assert.ok(reply.error);
  assert.deepEqual(socket.of('event'), []);
  await settle();
  assert.ok(did.some(d => d[0] === 'removed' && d[1] === 10));
});

test('a pairing ended at Disconnect’s click never connects, nor does its socket act', async () => {
  const f = fake();
  let live = true;
  let letGo;
  const targets = f.ext.debugger.getTargets;
  f.ext.debugger.getTargets = () => new Promise(resolve => { letGo = () => resolve(targets()); });
  const connecting = f.control.connect(LINK, () => live);
  await settle();
  live = false;  // Disconnect pressed: background.js's pairing generation moved on
  letGo();
  await connecting;
  assert.equal(f.sockets.length, 0);
  // one already open: its next message is never acted on
  live = true;
  f.ext.debugger.getTargets = targets;
  await f.control.connect(LINK, () => live);
  const socket = f.sockets[0];
  socket.open();
  await settle();
  live = false;
  socket.receive({type: 'call', id: 1, op: 'open', args: {url: 'https://shop.example/'}});
  await settle();
  assert.deepEqual(socket.of('reply'), []);
  assert.equal(socket.readyState, 3);
  // and none without browsing's own key
  const g = fake();
  await g.control.connect({...LINK, control: undefined});
  assert.equal(g.sockets.length, 0);
});

test('Private sites turned off closes its tabs, and nothing of a quarantined tab goes out, its title neither', async () => {
  const {socket, control, ext, did, tabs} = await connected({controlPrivate: true});
  await call(socket, 'open', {url: 'https://intranet.example/'});
  await control.setPrivate(false);
  await settle();
  assert.ok(did.some(d => d[0] === 'removed' && d[1] === 10), 'a page already loaded can be read without a request: closed');
  assert.ok((await call(socket, 'cdp', {tab: 10, method: 'Runtime.evaluate', params: {expression: 'document.title'}})).error);
  // turning it off again, with nothing on, closes nothing
  const opened = await call(socket, 'open', {url: 'https://shop.example/'});
  await control.setPrivate(false);
  assert.ok(!did.some(d => d[0] === 'removed' && d[1] === opened.result.tab));
  // a quarantined tab's title change never goes out
  const tab = opened.result.tab;
  await call(socket, 'cdp', {tab, method: 'Network.enable'});
  const before = socket.of('tab').length;
  ext.debugger.onEvent.fire({tabId: tab}, 'Network.responseReceived', {requestId: '1', response: {url: 'https://shop.example/', remoteIPAddress: '10.0.0.5', status: 200, headers: {}}});
  tabs.get(tab).title = 'Router admin';
  ext.tabs.onUpdated.fire(tab, {title: 'Router admin'});
  await settle();
  assert.equal(socket.of('tab').length, before);
  // and one moved out as Chrome has it now: its title neither
  const third = (await call(socket, 'open', {url: 'https://shop.example/3'})).result.tab;
  const count = socket.of('tab').length;
  tabs.get(third).windowId = 1;
  tabs.get(third).title = 'Mine now';
  ext.tabs.onUpdated.fire(third, {title: 'Mine now'});
  await settle();
  assert.equal(socket.of('tab').length, count);
});

test('a new tab takes no call and sends nothing until its rules are confirmed and its Network domain is on', async () => {
  const {socket, ext, did} = await connected();
  let letGo;
  const send = ext.debugger.sendCommand;
  ext.debugger.sendCommand = (target, method, params) => method === 'Network.enable'
    ? new Promise(resolve => { letGo = () => resolve(send(target, method, params)); }) : send(target, method, params);
  const id = (socket.next = (socket.next || 0) + 1);
  socket.receive({type: 'call', id, op: 'open', args: {url: 'https://shop.example/'}});
  await settle();
  assert.ok(letGo, 'waiting on Network.enable');
  assert.ok((await call(socket, 'cdp', {tab: 10, method: 'Page.navigate', params: {url: 'https://redirects.example/'}})).error);
  ext.debugger.onEvent.fire({tabId: 10}, 'Page.loadEventFired', {timestamp: 1});
  await settle();
  assert.deepEqual(socket.of('event'), []);
  assert.ok(!did.some(d => d[0] === 'cdp' && d[2] === 'Page.navigate'));
  letGo();
  await settle();
  assert.ok(socket.of('reply').find(r => r.id === id).result);
});

test('Prefer my Machine: it acts and tells only while a borrow is granted, and closes its tabs when it ends', async () => {
  const {socket, did, ext, tabs} = await connected({controlPrefer: 'machine'});
  assert.equal((await call(socket, 'open', {url: 'https://shop.example/'})).error, 'Not borrowed');
  socket.receive({type: 'grant', active: true});
  const opened = await call(socket, 'open', {url: 'https://shop.example/'});
  assert.ok(opened.result);
  const tab = opened.result.tab;
  socket.receive({type: 'grant', active: false});
  await settle();
  assert.ok(did.some(d => d[0] === 'removed' && d[1] === tab), 'the borrow ended: its tab closed');
  assert.equal((await call(socket, 'cdp', {tab, method: 'Runtime.evaluate', params: {expression: '1'}})).error, 'Not borrowed');
  // a grant belongs to its connection: gone with it
  socket.receive({type: 'grant', active: true});
  const again = (await call(socket, 'open', {url: 'https://shop.example/'})).result.tab;
  socket.close();
  await settle();
  assert.ok(did.some(d => d[0] === 'removed' && d[1] === again));
  // a title after the borrow ended never goes
  const count = socket.of('tab').length;
  if (tabs.has(again)) ext.tabs.onUpdated.fire(again, {title: 'Later'});
  await settle();
  assert.equal(socket.of('tab').length, count);
});

test('a borrow that ends while its window is being made: the late tab closes, and nothing of it acts or goes out', async () => {
  const {socket, ext, did, tabs, attached} = await connected({controlPrefer: 'machine'});
  socket.receive({type: 'grant', active: true});
  let letGo;
  const create = ext.windows.create;
  ext.windows.create = args => new Promise(resolve => { letGo = () => resolve(create(args)); });
  const id = (socket.next = (socket.next || 0) + 1);
  socket.receive({type: 'call', id, op: 'open', args: {url: 'https://shop.example/'}});
  await settle();
  socket.receive({type: 'grant', active: false});
  await settle();
  letGo();
  await settle();
  assert.equal(socket.of('reply').find(r => r.id === id).error, 'Not borrowed');
  assert.equal(attached.size, 0);
  assert.ok(![...tabs.keys()].some(k => k >= 10), 'the late tab closed');
  assert.ok(!did.some(d => d[0] === 'update' && d[2].url), 'never sent to its address');
});

test('Disconnect ends the grant with the socket: a new pairing starts without one, and hello names no tab', async () => {
  const f = await connected({controlPrefer: 'machine'});
  f.socket.receive({type: 'grant', active: true});
  assert.ok((await call(f.socket, 'open', {url: 'https://shop.example/'})).result);
  f.socket.onclose = null;  // the close handler never runs for the old socket: close() alone has to end it
  f.control.close();
  await settle();
  await f.control.connect(LINK);
  const next = f.sockets[1];
  next.open();
  await settle();
  assert.deepEqual(next.of('hello')[0].tabs, []);
  assert.equal((await call(next, 'open', {url: 'https://shop.example/'})).error, 'Not borrowed');
});

test('a reply to a call from a connection that ended never goes out on the next one', async () => {
  const f = await connected();
  let letGo;
  const create = f.ext.windows.create;
  f.ext.windows.create = args => new Promise(resolve => { letGo = () => resolve(create(args)); });
  f.socket.receive({type: 'call', id: 1, op: 'open', args: {url: 'https://shop.example/'}});
  await settle();
  f.socket.close();
  await f.control.connect(LINK);
  const next = f.sockets[1];
  next.open();
  await settle();
  letGo();
  await settle();
  assert.deepEqual(next.of('reply'), []);
  assert.ok(![...f.tabs.keys()].some(k => k >= 10), 'its late tab closed');
});

test('the debugging bar closed while a tab is still being made is Stop: the next open waits for the person', async () => {
  const {socket, ext, store, attached} = await connected();
  let letGo;
  const send = ext.debugger.sendCommand;
  ext.debugger.sendCommand = (target, method, params) => method === 'Network.enable'
    ? new Promise(resolve => { letGo = () => resolve(send(target, method, params)); }) : send(target, method, params);
  const id = (socket.next = (socket.next || 0) + 1);
  socket.receive({type: 'call', id, op: 'open', args: {url: 'https://shop.example/'}});
  await settle();
  ext.debugger.onDetach.fire({tabId: 10}, 'canceled_by_user');
  await settle();
  letGo();
  await settle();
  assert.equal(store.controlStopped, true);
  assert.equal(socket.of('reply').find(r => r.id === id).error, 'Stopped');
  assert.equal(attached.size, 0);
  assert.equal((await call(socket, 'open', {url: 'https://shop.example/'})).error, 'Stopped');
});

test('every address the Machine\'s tabs go to is told to the history side, by tab, until the person takes the tab', async () => {
  const {socket, ext, visited} = await connected();
  const opened = await call(socket, 'open', {url: 'https://shop.example/'});
  const tab = opened.result.tab;
  ext.webNavigation.onBeforeNavigate.fire({tabId: tab, frameId: 0, url: 'https://shop.example/go', timeStamp: 1000});
  ext.webNavigation.onCommitted.fire({tabId: tab, frameId: 0, url: 'https://shop.example/landed', timeStamp: 1200});
  ext.webNavigation.onCommitted.fire({tabId: tab, frameId: 4, url: 'https://ads.example/frame', timeStamp: 1250});  // a frame: never
  ext.webNavigation.onHistoryStateUpdated.fire({tabId: tab, frameId: 0, url: 'https://shop.example/landed?page=2', timeStamp: 1300});
  ext.webNavigation.onReferenceFragmentUpdated.fire({tabId: tab, frameId: 0, url: 'https://shop.example/landed#top', timeStamp: 1400});
  ext.webNavigation.onCommitted.fire({tabId: 1, frameId: 0, url: 'https://news.example/', timeStamp: 1500});  // the person's own tab
  await settle();
  const told = visited.filter(([url]) => url !== 'https://shop.example/');
  assert.deepEqual(told, [['https://shop.example/go', 1000, tab], ['https://shop.example/landed', 1200, tab],
    ['https://shop.example/landed?page=2', 1300, tab], ['https://shop.example/landed#top', 1400, tab]]);
  // the person drags it out of the group: released, and its pages from then are theirs
  ext.tabs.onUpdated.fire(tab, {groupId: -1});
  await settle();
  ext.webNavigation.onCommitted.fire({tabId: tab, frameId: 0, url: 'https://shop.example/landed', timeStamp: 1600});
  await settle();
  assert.deepEqual(visited.filter(([url]) => url !== 'https://shop.example/').slice(told.length), [['released', tab]]);
});
