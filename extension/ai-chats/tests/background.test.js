// The switches, what waits, and who may ask the background what (extension/ai-chats/background.js). Made-up Machine.
// Run: node --test extension/ai-chats/tests/
'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const ROOT = path.join(__dirname, '..');
const BASE = 'chrome-extension://abcdefghijklmnopabcdefghijklmnop/';
const MACHINE = 'https://example.app.themachine.computer/';
const KEY = 'tmac1_' + 'a'.repeat(64);
const ID = '6b1f0c2e-1111-4222-8333-444455556666';
const settings = {url: BASE + 'options.html', tab: {id: 1}, frameId: 0};
const page = {url: 'https://chatgpt.com/c/' + ID, tab: {id: 2}, frameId: 0};
const older = {url: 'https://chatgpt.com/', tab: {id: 50}, frameId: 0};
const ids = [1, 2, 3].map(n => ID.replace('6b1f', '6b1' + n));
const chat = (time = '2026-12-01T09:00:00.000Z', id = ID) => ({id, title: 'Shed', messages: [[time, 'owner', 'How steep?'], [time, 'ai', 'Ten degrees.']]});

async function load({allowed = ['https://chatgpt.com/*'], on = true} = {}) {
  const stored = {}, session = {}, tabs = new Map(), alarms = new Map(), opened = [], told = [];
  const asked = [];
  const scripts = new Map();
  const granted = new Set(allowed);
  const machine = {status: 200, outcome: 'stored', older: true, cleared: false, host: 'm-1234.app.themachine.computer', gate: 200};
  const net = {onLine: true, busy: null};  // busy: the Machine takes this long for a chat
  const clock = {now: Date.parse('2026-12-02T09:00:00Z')};
  let listener, alarm;
  const on_ = {addListener() {}};
  const chrome = {
    runtime: {id: 'abcdefghijklmnopabcdefghijklmnop', getURL: p => BASE + p, onMessage: {addListener: f => { listener = f; }}, onInstalled: on_, openOptionsPage() {}},
    storage: {local: {get: async () => structuredClone(stored), set: async v => Object.assign(stored, structuredClone(v)), clear: async () => { for (const k in stored) delete stored[k]; }},
      session: {get: async () => structuredClone(session), set: async v => Object.assign(session, structuredClone(v))}},
    tabs: {query: async () => [{id: 2}], sendMessage: async (id, m) => { told.push([m.service, m.on]); }, create: async v => { if (machine.windowless) throw Error('no window'); const tab = {id: 50 + opened.length, ...v}; opened.push([v.url, v.active]); tabs.set(tab.id, tab); return structuredClone(tab); },
      get: async id => { if (!tabs.has(id)) throw Error('gone'); return tabs.get(id); }, remove: async id => { tabs.delete(id); }},
    windows: {create: async ({url, focused}) => ({tabs: [await chrome.tabs.create({url, active: focused ? 'in the way' : 'window'})]})},
    action: {setBadgeText: async v => { stored.badge = v.text; }, onClicked: on_},
    alarms: {get: async n => alarms.get(n), create: async (n, v) => alarms.set(n, v), clear: async n => alarms.delete(n), onAlarm: {addListener: f => { alarm = f; }}},
    permissions: {contains: async v => v.origins.every(o => granted.has(o)), remove: async v => v.origins.forEach(o => granted.delete(o)), onRemoved: on_},
    scripting: {getRegisteredContentScripts: async () => [...scripts.values()], registerContentScripts: async list => list.forEach(s => scripts.set(s.id, s)),
      unregisterContentScripts: async ({ids}) => ids.forEach(id => scripts.delete(id))},
  };
  const fetch = async (url, init) => {
    if (url === MACHINE + '_machine/upload-host') return {status: machine.gate, json: async () => ({host: machine.host})};
    const body = JSON.parse(init.body);
    asked.push([url, body.op, body.service, body.chat?.messages.length, init.headers['X-Ai-Chats-Key']]);
    if (body.op === 'chat') await net.busy;
    return {status: machine.status, json: async () => (body.op === 'pair' ? {key: KEY} : body.op === 'older' ? {on: machine.older, cleared: machine.cleared} : {outcome: machine.outcome})};
  };
  class Clock extends Date {
    constructor(...args) { super(...(args.length ? args : [clock.now])); }
    static now() { return clock.now; }
  }
  const context = vm.createContext({chrome, fetch, navigator: net, crypto: globalThis.crypto, TextEncoder, URL, console, Date: Clock, structuredClone});
  for (const file of ['../address.js', 'sites.js', 'older.js', 'background.js']) vm.runInContext(fs.readFileSync(path.join(ROOT, file), 'utf8'), context);
  const send = (message, sender) => new Promise(resolve => listener(message, {id: chrome.runtime.id, ...sender}, v => resolve(JSON.parse(JSON.stringify(v)))));
  const ring = async (name = 'send') => { alarm({name}); await send({op: 'status'}, settings); };
  await send({op: 'pair', address: 'example.app.themachine.computer'}, settings);
  if (on) await send({op: 'turn', service: 'chatgpt', on: true}, settings);
  return {send, told, stored, asked, scripts, granted, machine, clock, net, ring, tabs, opened, alarms, status: async () => (await send({op: 'status'}, settings)).sites};
}

test('a site is read only once it is on and the browser allowed it', async () => {
  const {send, scripts, status, asked} = await load({on: false});
  await send({op: 'chat', chat: chat()}, page);
  assert.equal(asked.length, 1);  // the pairing
  await send({op: 'turn', service: 'claude', on: true}, settings);  // not allowed in the browser
  assert.equal((await status()).claude.on, false);
  assert.equal(scripts.size, 0);
  await send({op: 'turn', service: 'chatgpt', on: true}, settings);
  assert.deepEqual([...scripts.values()].map(s => [s.matches[0], s.world]), [['https://chatgpt.com/*', 'MAIN'], ['https://chatgpt.com/*', 'ISOLATED']]);
});

test('a quiet conversation goes at once with the key, one still going waits', async () => {
  const {send, asked, status, clock, ring} = await load();
  await send({op: 'chat', chat: chat()}, page);
  assert.deepEqual(asked.at(-1), [MACHINE + 'api/ai-chats/extension', 'chat', 'chatgpt', 2, KEY]);
  assert.deepEqual([(await status()).chatgpt.waiting, (await status()).chatgpt.last], [0, clock.now]);
  const before = asked.length;
  await send({op: 'chat', chat: chat('2026-12-02T08:55:00.000Z')}, page);
  await ring();
  assert.equal(asked.length, before);
  assert.equal((await status()).chatgpt.waiting, 1);
  clock.now += 30 * 60000;
  await ring();
  assert.equal(asked.length, before + 1);
  assert.equal((await status()).chatgpt.waiting, 0);
});

test('it waits while the Machine is away, signed out or says later', async () => {
  const {send, machine, status, clock, ring, stored} = await load();
  machine.status = 0;
  await send({op: 'chat', chat: chat()}, page);
  assert.equal((await status()).chatgpt.waiting, 1);
  machine.status = 403;
  await ring();
  assert.equal(stored.badge, '!');
  machine.status = 200;
  machine.outcome = 'later';
  await ring();
  assert.equal((await status()).chatgpt.waiting, 1);
  machine.outcome = 'stored';
  await ring();
  assert.equal((await status()).chatgpt.waiting, 1);  // not before the hour is over
  clock.now += 3600001;
  await ring();
  assert.deepEqual([(await status()).chatgpt.waiting, stored.badge], [0, '']);
});

test('a changed page stops the site for a day, then a week, and it says so', async () => {
  const {send, asked, status, clock, stored} = await load();
  await send({op: 'stop', why: 'changed'}, page);
  assert.equal((await status()).chatgpt.until, clock.now + 86400000);
  assert.equal(stored.badge, '!');
  const before = asked.length;
  await send({op: 'chat', chat: chat()}, page);
  assert.equal(asked.length, before);
  clock.now += 86400001;
  await send({op: 'stop', why: 'changed'}, page);
  assert.equal((await status()).chatgpt.until, clock.now + 7 * 86400000);
  clock.now += 7 * 86400000 + 1;
  await send({op: 'chat', chat: chat()}, page);
  assert.equal((await status()).chatgpt.until, 0);
  await send({op: 'stop', why: 'changed'}, page);
  assert.equal((await status()).chatgpt.until, clock.now + 86400000);  // it worked in between: a day again
});

test('off takes the scripts, the permission and what waits back; Forget and a deletion reach the Machine', async () => {
  const {send, asked, scripts, granted, machine, status} = await load();
  await send({op: 'gone', id: ID}, page);
  assert.deepEqual(asked.at(-1).slice(1, 3), ['gone', 'chatgpt']);
  assert.deepEqual(await send({op: 'forget', service: 'chatgpt'}, settings), {forgotten: true});
  machine.status = 0;
  assert.deepEqual(await send({op: 'forget', service: 'chatgpt'}, settings), {error: true});
  await send({op: 'chat', chat: chat()}, page);
  await send({op: 'turn', service: 'chatgpt', on: false}, settings);
  assert.deepEqual([scripts.size, granted.size, (await status()).chatgpt.waiting], [0, 0, 0]);
});

test('no other page, frame or extension gets anything', async () => {
  const {send, asked} = await load();
  const before = asked.length;
  for (const sender of [{...page, url: 'https://example.com/'}, {...page, frameId: 3}, {...page, id: 'another'}, {...settings, url: BASE + 'other.html'}]) {
    assert.deepEqual(await send({op: 'chat', chat: chat()}, sender), {});
    assert.deepEqual(await send({op: 'status'}, sender), {});
  }
  assert.deepEqual(await send({op: 'forget', service: 'chatgpt'}, page), {});
  assert.equal(asked.length, before);
});

// Older chats turned on, with a list of three, newest first
async function reading() {
  const all = await load();
  await all.send({op: 'older', service: 'chatgpt', on: true}, settings);
  assert.deepEqual(all.opened, [['https://chatgpt.com/', 'window']]);  // the list, in a window of its own, from the person's own press
  assert.deepEqual(await all.send({op: 'here'}, older), {list: true});
  await all.send({op: 'found', ids: [...ids, 'nonsense']}, older);
  await all.send({op: 'found', ids: [], end: true, full: true}, older);
  assert.equal(all.tabs.size, 0);
  const next = async () => { all.clock.now += 180000; await all.ring('older:chatgpt'); };
  const tab = () => ({url: 'https://chatgpt.com/c/' + all.opened.at(-1)[0].slice(-36), tab: {id: 49 + all.opened.length}, frameId: 0});
  return {...all, next, tab, state: async () => (await all.status()).chatgpt.older};
}

test('older chats are off until the person turns them on, and only where the Machine takes them', async () => {
  const {send, machine, opened, alarms, status, ring, scripts} = await load();
  await ring('older:chatgpt');
  assert.deepEqual([opened, alarms.has('older:chatgpt'), (await status()).chatgpt.older.on], [[], false, false]);
  machine.older = false;
  assert.deepEqual(await send({op: 'older', service: 'chatgpt', on: true}, settings), {error: 'off'});
  machine.older = true;
  assert.deepEqual(await send({op: 'older', service: 'claude', on: true}, settings), {});  // that site isn't on
  assert.deepEqual(await send({op: 'older', service: 'chatgpt', on: true}, page), {});  // a site's page can't
  assert.deepEqual([opened, scripts.size], [[], 2]);
});

test('older chats open newest first, one at a time in the background, and never twice', async () => {
  const {send, next, tab, tabs, opened, state, scripts, alarms, clock} = await reading();
  assert.equal(scripts.size, 3);
  for (const [n, id] of ids.entries()) {
    await next();
    assert.deepEqual([opened.length, opened.at(-1)], [n + 2, ['https://chatgpt.com/c/' + id, false]]);
    assert.deepEqual(await send({op: 'here'}, tab()), {chat: id});
    await send({op: 'chat', chat: chat(undefined, id)}, tab());
    await send({op: 'read'}, tab());
    assert.deepEqual([tabs.size, (await state()).read, (await state()).total], [0, n + 1, 3]);
  }
  await next();
  assert.deepEqual([(await state()).on, (await state()).done, scripts.size, alarms.has('older:chatgpt')], [false, true, 2, false]);
  await send({op: 'older', service: 'chatgpt', on: true}, settings);
  await send({op: 'found', ids, end: true, full: true}, {...older, tab: {id: 49 + opened.length}});
  const before = opened.length;
  await next();
  assert.equal(opened.length, before);
  assert.ok(clock.now);
});

test('older chats go back a year: an old pinned one stays out, and five old ones in a row end it', async () => {
  const {send, next, tab, state, asked} = await reading();
  const more = [4, 5, 6, 7, 8, 9].map(n => ID.replace('6b1f', '6b1' + n));
  await send({op: 'older', service: 'chatgpt', on: true}, settings);
  const list = {...older, tab: tab().tab};
  await send({op: 'found', ids: [...ids, ...more], end: true, full: true}, list);
  const read = async time => { await next(); const id = (await send({op: 'here'}, tab())).chat; await send({op: 'chat', chat: chat(time, id)}, tab()); await send({op: 'read'}, tab()); };
  const kept = () => asked.filter(a => a[1] === 'chat').length;
  await read('2024-05-01T09:00:00.000Z');  // pinned
  await read();
  assert.deepEqual([kept(), (await state()).out, (await state()).on], [1, 1, true]);
  for (let n = 0; n < 5; n++) await read('2025-11-01T09:00:00.000Z');
  assert.deepEqual([kept(), (await state()).on, (await state()).done, (await state()).read - (await state()).out], [1, false, true, 1]);
});

test('a chat the person opened meanwhile is not opened again', async () => {
  const {send, next, opened, state} = await reading();
  await send({op: 'chat', chat: chat(undefined, ids[0])}, page);
  await send({op: 'read'}, page);  // the person's own tab says nothing about older chats
  await next();
  assert.deepEqual([opened.at(-1)[0].slice(-36), (await state()).read], [ids[1], 1]);
});

test('the first refusal, check or other page ends it until the person turns it on again', async () => {
  for (const why of ['refused', 'check', 'elsewhere']) {
    const {send, next, tab, tabs, opened, state, stored, status} = await reading();
    await next();
    await send({op: 'here'}, tab());
    await send({op: 'halt', why}, tab());
    assert.deepEqual([(await state()).on, (await state()).why, tabs.size, stored.badge], [false, why, 0, '!']);
    for (let n = 0; n < 5000; n += 1000) await next();
    assert.equal(opened.length, 2, why);
    if (!(await status()).chatgpt.on) await send({op: 'turn', service: 'chatgpt', on: true}, settings);
    await send({op: 'older', service: 'chatgpt', on: true}, settings);
    assert.deepEqual([(await state()).on, (await state()).why, opened.length, stored.badge], [true, '', 3, '']);
  }
});

test('a message over the page: another chat first, and the third in a row ends it', async () => {
  const {send, next, tab, tabs, opened, stored} = await reading();
  const state = async () => stored.older.chatgpt;
  const first = (await state()).queue[0];
  await next();
  await send({op: 'halt', why: 'notice'}, tab());
  assert.deepEqual([(await state()).on, (await state()).notices, (await state()).queue.at(-1), tabs.size], [true, 1, first, 0]);
  assert.deepEqual((await state()).read, {}, 'it is tried again');
  await next();
  await send({op: 'read', notice: true}, tab());  // the page had the chat all the same
  assert.deepEqual([(await state()).on, (await state()).notices, Object.keys((await state()).read).length], [true, 2, 1]);
  await next();
  await send({op: 'halt', why: 'notice'}, tab());
  assert.deepEqual([(await state()).on, (await state()).why, tabs.size, opened.length], [false, 'notice', 0, 4]);
  const other = await reading();
  await other.next();
  await other.send({op: 'halt', why: 'notice'}, other.tab());
  await other.next();
  await other.send({op: 'read', notice: false}, other.tab());
  assert.equal(other.stored.older.chatgpt.notices, 0, 'not in a row');
});

test('a chat of which the page had only the newest messages says so, and keeps what already waited', async () => {
  const {send, stored, status, clock} = await reading();
  const row = n => [new Date(clock.now - 86400000 + n * 1000).toISOString(), n % 2 ? 'ai' : 'owner', 'Message ' + n];
  const part = (from, to, partial) => ({op: 'chat', chat: {id: ID, title: 'Shed', messages: Array.from({length: to - from}, (_, n) => row(from + n)), ...(partial && {partial})}});
  const waits = () => stored.waiting['chatgpt:' + ID];
  await send(part(4, 8, true), page);
  assert.ok(waits().next > clock.now + 60000, 'more of it may come');
  await send(part(2, 8, true), page);
  assert.deepEqual([waits().chat.partial, waits().chat.messages.length], [true, 6]);
  await send(part(6, 10, true), page);  // the page asked again
  assert.deepEqual([waits().chat.partial, waits().chat.messages.map(m => m[2])], [true, [2, 3, 4, 5, 6, 7, 8, 9].map(n => 'Message ' + n)]);
  assert.equal((await status()).chatgpt.older.partly, 1);
});

test('a page the extension can not read, or a sign-in on another address, ends it too', async () => {
  const one = await reading();
  await one.next();
  await one.send({op: 'stop', why: 'changed'}, one.tab());
  assert.deepEqual([(await one.state()).why, one.tabs.size], ['changed', 0]);
  const two = await reading();
  await two.next();
  two.tabs.get(51).url = undefined;  // an address the extension may not see
  await two.next();
  assert.deepEqual([(await two.state()).why, two.opened.length], ['elsewhere', 2]);
});

test('turned on again: what still waited stays, and a list that shows less than was read is not the whole one', async () => {
  const {send, next, tab, opened, stored} = await reading();
  const state = () => stored.older.chatgpt;
  const waited = [...state().queue];
  await send({op: 'older', service: 'chatgpt', on: false}, settings);
  await send({op: 'older', service: 'chatgpt', on: true}, settings);
  assert.deepEqual(state().queue, waited);
  state().read = Object.fromEntries(Array.from({length: 30}, (_, n) => [`gone-${n}`, 1]));
  for (let n = 1; n <= 4; n++) {
    const lists = opened.length;
    await send({op: 'found', ids: [], end: true, full: true, seen: 20}, tab());
    assert.equal(state().listed, n === 4, `try ${n}`);
    if (n === 4) break;
    for (let steps = 0; opened.length === lists && steps < 5; steps++) await next();
    assert.equal(opened.length, lists + 1, `try ${n} opens the list again`);
  }
  assert.deepEqual(state().queue, waited);
});

test('a chat that never loads: an hour of rest and another chat first, and the second in a row ends it', async () => {
  for (const how of ['page', 'watch']) {
    const {send, next, tab, tabs, opened, stored} = await reading();
    const state = async () => stored.older.chatgpt;
    const quiet = async () => how === 'page' ? send({op: 'halt', why: 'silent'}, tab()) : next();
    const first = (await state()).queue[0];
    await next();
    await quiet();
    assert.deepEqual([(await state()).on, (await state()).why, tabs.size, opened.length, (await state()).queue.at(-1)], [true, '', 0, 2, first], how);
    let steps = 0;
    while (opened.length === 2 && steps++ < 100) await next();
    assert.ok(steps > 3, 'it rests');
    assert.notEqual((await state()).queue[0], first);
    await send({op: 'here'}, tab());
    await quiet();
    if ((await state()).on) await next();
    assert.deepEqual([(await state()).on, (await state()).why, tabs.size, opened.length], [false, 'silent', 0, 3], how);
  }
});

test('offline, asleep, without a window or with the tab closed it goes on later', async () => {
  const {next, tabs, opened, state, machine, clock, net} = await reading();
  net.onLine = false;
  await next();
  assert.equal(opened.length, 1);
  net.onLine = true;
  await next();
  clock.now += 3600000;
  await next();  // the computer slept: the same chat once more
  assert.deepEqual([tabs.size, opened.length, opened.at(-1)[0]], [1, 3, 'https://chatgpt.com/c/' + ids[0]]);
  tabs.clear();
  machine.status = 0;
  await next();
  assert.equal(opened.length, 3);
  machine.status = 200;
  machine.windowless = true;
  await next();
  machine.windowless = false;
  await next();
  assert.deepEqual([opened.length, (await state()).on], [4, true]);
});

test('it can be paused, and waits while the Machine has chats to take', async () => {
  const {send, next, opened, machine, state} = await reading();
  await send({op: 'pause', service: 'chatgpt', on: true}, settings);
  await next();
  assert.deepEqual([opened.length, (await state()).paused], [1, true]);
  await send({op: 'pause', service: 'chatgpt', on: false}, settings);
  machine.outcome = 'later';
  for (const n of [4, 5, 6]) await send({op: 'chat', chat: chat(undefined, ID.replace('6b1f', '6b1' + n))}, page);
  await next();
  assert.equal(opened.length, 1);
});

test('a tab the person looks at stays open, and Delete what was read ends it for good', async () => {
  const {send, next, tab, tabs, state, machine} = await reading();
  await next();
  tabs.get(51).active = true;
  await send({op: 'read'}, tab());
  assert.equal(tabs.size, 1);
  await next();
  await send({op: 'forget', service: 'chatgpt'}, settings);
  assert.deepEqual([tabs.size, (await state()).on, (await state()).total, (await state()).cleared], [1, false, 0, true]);
  machine.cleared = true;
  assert.deepEqual(await send({op: 'older', service: 'chatgpt', on: true}, settings), {error: 'off'});
});

test('the 10 minutes of what waits are not started over by every chat', async () => {
  const {send, alarms, machine} = await load();
  machine.status = 0;
  await send({op: 'chat', chat: chat()}, page);
  const first = alarms.get('send');
  await send({op: 'chat', chat: chat()}, page);
  assert.equal(alarms.get('send'), first);
});

test('off counts from the press, also while the Machine is slow with what waited', async () => {
  const {send, asked, told, stored, granted, machine, net, ring, clock} = await load();
  machine.status = 0;
  for (const id of ids) await send({op: 'chat', chat: chat(undefined, id)}, page);
  await send({op: 'gone', id: ID}, page);
  assert.equal(Object.keys(stored.waiting).length, 4);
  machine.status = 200;
  asked.length = told.length = 0;
  let through;
  net.busy = new Promise(resolve => { through = resolve; });
  clock.now += 1000;
  const sending = ring();
  while (!asked.length) await new Promise(resolve => setImmediate(resolve));
  const off = send({op: 'turn', service: 'chatgpt', on: false}, settings);  // pressed while the first one is on its way
  const heard = await Promise.race([send({op: 'live'}, page), new Promise(resolve => setTimeout(resolve, 1000, 'waits'))]);
  if (heard === 'waits') through();
  assert.deepEqual(heard, {on: false}, 'a page hears it at once');
  assert.deepEqual(told, [['chatgpt', false]]);
  const late = send({op: 'chat', chat: chat(undefined, ID.replace('6b1f', '6b19'))}, page);  // read just before
  through();
  await Promise.all([sending, off, late]);
  assert.deepEqual(asked.map(a => a[1]), ['chat', 'gone'], 'the one on its way, no other; the deletion still goes');
  assert.deepEqual(stored.waiting, {});
  granted.add('https://chatgpt.com/*');
  await send({op: 'turn', service: 'chatgpt', on: true}, settings);
  assert.deepEqual(await send({op: 'live'}, page), {on: true}, 'on again is on again');
});

test('off and a stop tell every open page at once', async () => {
  const {send, told, granted} = await load();
  await send({op: 'turn', service: 'chatgpt', on: false}, settings);
  assert.deepEqual(told.at(-1), ['chatgpt', false]);
  assert.deepEqual(await send({op: 'live'}, page), {on: false});
  granted.add('https://chatgpt.com/*');
  await send({op: 'turn', service: 'chatgpt', on: true}, settings);
  assert.deepEqual([told.at(-1), await send({op: 'live'}, page)], [['chatgpt', true], {on: true}]);
  await send({op: 'stop', why: 'refused'}, page);
  assert.deepEqual([told.at(-1), await send({op: 'live'}, page)], [['chatgpt', false], {on: false}]);
});

test('a refusal or a sign-in page ends the ordinary reading until the person turns it on again', async () => {
  for (const why of ['refused', 'signin']) {
    const {send, asked, status, clock, stored, machine, scripts} = await load();
    machine.status = 0;
    await send({op: 'chat', chat: chat()}, page);
    await send({op: 'stop', why}, page);
    machine.status = 200;
    const before = asked.length;
    clock.now += 60 * 86400000;
    await send({op: 'chat', chat: chat(undefined, ids[0])}, page);
    const site = (await status()).chatgpt;
    assert.deepEqual([site.on, site.why, site.waiting, asked.length, stored.badge, scripts.size], [false, why, 0, before, '!', 0]);
    await send({op: 'turn', service: 'chatgpt', on: true}, settings);
    await send({op: 'chat', chat: chat()}, page);
    assert.deepEqual([(await status()).chatgpt.why, asked.length, stored.badge], ['', before + 1, '']);
  }
});

// One older chat read while the Machine is away, and one the person opened
async function held() {
  const all = await reading();
  await all.next();
  all.machine.status = 0;
  await all.send({op: 'chat', chat: chat(undefined, ids[0])}, all.tab());
  await all.send({op: 'read'}, all.tab());
  await all.send({op: 'chat', chat: chat(undefined, ID)}, page);
  assert.equal((await all.status()).chatgpt.waiting, 2);
  const sent = () => all.asked.filter(a => a[1] === 'chat').length;
  const back = async () => { const before = sent(); all.machine.status = 200; await all.ring(); return sent() - before; };
  return {...all, back};
}

test('older chats turned off or stopped: what waited of them is thrown away, the ordinary ones still go', async () => {
  const off = await held();
  await off.send({op: 'older', service: 'chatgpt', on: false}, settings);
  assert.deepEqual([(await off.status()).chatgpt.waiting, (await off.state()).read, await off.back()], [1, 1, 1]);
  const all = await held();
  all.machine.status = 200;
  all.machine.outcome = 'later';
  await all.next();
  await all.send({op: 'halt', why: 'check'}, all.tab());
  assert.deepEqual([(await all.state()).why, (await all.status()).chatgpt.waiting], ['check', 1]);
});

test('paused: what waits of the older chats stays and goes once it goes on', async () => {
  const all = await held();
  await all.send({op: 'pause', service: 'chatgpt', on: true}, settings);
  assert.deepEqual([await all.back(), (await all.status()).chatgpt.waiting], [1, 1]);
  await all.send({op: 'pause', service: 'chatgpt', on: false}, settings);
  assert.equal((await all.status()).chatgpt.waiting, 0);
});

test('another account ends it, and only a hash of the first one is kept', async () => {
  const claude = {url: 'https://claude.ai/chat/' + ID, tab: {id: 3}, frameId: 0};
  const {send, stored, status, asked} = await load({allowed: ['https://claude.ai/*']});
  await send({op: 'turn', service: 'claude', on: true}, settings);
  const [mine, other] = ['aaaaaaaa-1111-4222-8333-444455556666', 'bbbbbbbb-1111-4222-8333-444455556666'];
  await send({op: 'chat', chat: chat(), who: mine}, claude);
  await send({op: 'chat', chat: chat(undefined, ids[0]), who: mine}, claude);
  assert.match(stored.sites.claude.account, /^[0-9a-f]{64}$/);
  assert.ok(!JSON.stringify(stored).includes(mine));
  const before = asked.length;
  await send({op: 'chat', chat: chat(undefined, ids[1]), who: other}, claude);
  assert.deepEqual([(await status()).claude.on, (await status()).claude.why, asked.length], [false, 'account', before]);
  await send({op: 'turn', service: 'claude', on: true}, settings);
  await send({op: 'chat', chat: chat(undefined, ids[1]), who: other}, claude);
  assert.equal(asked.length, before + 1);  // the person chose that account now
});

test('nothing goes to an address that is another Machine now', async () => {
  const {send, machine, asked, status, stored, ring} = await load();
  assert.equal(stored.upload, 'm-1234.app.themachine.computer');
  const before = asked.length;
  machine.host = 'm-9999.app.themachine.computer';
  await send({op: 'chat', chat: chat()}, page);
  assert.deepEqual([asked.length, (await status()).chatgpt.waiting, (await send({op: 'status'}, settings)).signedOut], [before, 1, 'other']);
  machine.gate = 401;  // someone else's: the gate says only that the person isn't signed in
  await ring();
  assert.equal(asked.length, before);
  machine.gate = 200;
  machine.host = stored.upload;
  await ring();
  assert.deepEqual([asked.length, (await status()).chatgpt.waiting], [before + 1, 0]);
});
