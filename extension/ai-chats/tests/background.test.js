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
const chat = (time = '2026-12-01T09:00:00.000Z', id = ID) => ({id, title: 'Shed', messages: [[time, 'owner', 'How steep?'], [time, 'ai', 'Ten degrees.']]});

async function load({allowed = ['https://chatgpt.com/*'], on = true} = {}) {
  const stored = {};
  const asked = [];
  const scripts = new Map();
  const granted = new Set(allowed);
  const machine = {status: 200, outcome: 'stored'};
  const clock = {now: Date.parse('2026-12-02T09:00:00Z')};
  let listener, alarm;
  const on_ = {addListener() {}};
  const chrome = {
    runtime: {id: 'abcdefghijklmnopabcdefghijklmnop', getURL: p => BASE + p, onMessage: {addListener: f => { listener = f; }}, onInstalled: on_, openOptionsPage() {}},
    storage: {local: {get: async () => structuredClone(stored), set: async v => Object.assign(stored, structuredClone(v)), clear: async () => { for (const k in stored) delete stored[k]; }}},
    action: {setBadgeText: async v => { stored.badge = v.text; }, onClicked: on_},
    alarms: {create: async () => {}, clear: async () => {}, onAlarm: {addListener: f => { alarm = f; }}},
    permissions: {contains: async v => v.origins.every(o => granted.has(o)), remove: async v => v.origins.forEach(o => granted.delete(o)), onRemoved: on_},
    scripting: {getRegisteredContentScripts: async () => [...scripts.values()], registerContentScripts: async list => list.forEach(s => scripts.set(s.id, s)),
      unregisterContentScripts: async ({ids}) => ids.forEach(id => scripts.delete(id))},
  };
  const fetch = async (url, init) => {
    const body = JSON.parse(init.body);
    asked.push([url, body.op, body.service, body.chat?.messages.length, init.headers['X-Ai-Chats-Key']]);
    return {status: machine.status, json: async () => (body.op === 'pair' ? {key: KEY} : {outcome: machine.outcome})};
  };
  class Clock extends Date {
    constructor(...args) { super(...(args.length ? args : [clock.now])); }
    static now() { return clock.now; }
  }
  const context = vm.createContext({chrome, fetch, URL, console, Date: Clock, structuredClone});
  for (const file of ['../address.js', 'sites.js', 'background.js']) vm.runInContext(fs.readFileSync(path.join(ROOT, file), 'utf8'), context);
  const send = (message, sender) => new Promise(resolve => listener(message, {id: chrome.runtime.id, ...sender}, v => resolve(JSON.parse(JSON.stringify(v)))));
  const ring = async () => { alarm(); await send({op: 'status'}, settings); };
  await send({op: 'pair', address: 'example.app.themachine.computer'}, settings);
  if (on) await send({op: 'turn', service: 'chatgpt', on: true}, settings);
  return {send, stored, asked, scripts, granted, machine, clock, ring, status: async () => (await send({op: 'status'}, settings)).sites};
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

test('a changed page or a refusal stops the site for a day, then a week, and it says so', async () => {
  const {send, asked, status, clock, stored} = await load();
  await send({op: 'stop', why: 'changed'}, page);
  assert.equal((await status()).chatgpt.until, clock.now + 86400000);
  assert.equal(stored.badge, '!');
  const before = asked.length;
  await send({op: 'chat', chat: chat()}, page);
  assert.equal(asked.length, before);
  clock.now += 86400001;
  await send({op: 'stop', why: 'refused'}, page);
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
