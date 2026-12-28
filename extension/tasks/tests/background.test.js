// Who may ask the Tasks extension's background what (extension/tasks/background.js): its settings page, in its own tab,
// pairs; a task app's page only looks, hands and opens; any other page or extension gets nothing. Made-up Machine.
// Run: node --test extension/tasks/tests/
'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const ROOT = path.join(__dirname, '..');
const BASE = 'chrome-extension://abcdefghijklmnopabcdefghijklmnop/';
const MACHINE = 'https://example.app.themachine.computer/';
const KEY = 'tmtk1_' + 'a'.repeat(64);

function load(gone = () => null) {  // gone(url): where the account sends that address now
  const stored = {};
  const asked = [];
  let listener;
  const chrome = {
    runtime: {id: 'abcdefghijklmnopabcdefghijklmnop', getURL: p => BASE + p, onMessage: {addListener: f => { listener = f; }},
      onInstalled: {addListener() {}}, openOptionsPage() {}},
    storage: {local: {get: async () => ({...stored}), set: async v => Object.assign(stored, v), clear: async () => { for (const k in stored) delete stored[k]; }}},
    action: {setBadgeText: async () => {}, setTitle: async () => {}, onClicked: {addListener() {}}},
    permissions: {remove: async () => true},
    tabs: {create: async v => asked.push(['tab', v.url])},
  };
  const fetch = async (url, init) => {
    const to = gone(url);
    if (to && init.redirect === 'error') throw new TypeError('Failed to fetch');
    if (init.method !== 'POST') return {url: to || url, redirected: !!to};
    const body = JSON.parse(init.body);
    asked.push([url, body.op]);
    const data = body.op === 'pair' ? {key: KEY} : {tasks: Object.fromEntries(body.ids.map(id => [id, {card: 'c0ffee0000000001'}]))};
    return {status: 200, json: async () => data};
  };
  const context = vm.createContext({chrome, fetch, URL, console});
  for (const file of ['../address.js', 'pages.js', 'background.js']) vm.runInContext(fs.readFileSync(path.join(ROOT, file), 'utf8'), context);
  const send = (message, sender) => new Promise(resolve => listener(message, {id: chrome.runtime.id, ...sender}, v => resolve(JSON.parse(JSON.stringify(v)))));  // out of the vm's realm
  return {send, stored, asked};
}

const settings = {url: BASE + 'options.html', tab: {id: 7, index: 2}};
const todoist = {url: 'https://app.todoist.com/app/today', tab: {id: 8, index: 3}};

test('the settings page pairs from its own tab, and only it', async () => {
  const {send, stored} = load();
  assert.deepEqual(await send({op: 'pair', address: 'example.app.themachine.computer'}, todoist), {});
  assert.deepEqual(await send({op: 'pair', address: 'example.app.themachine.computer'}, {url: BASE + 'other.html', tab: settings.tab}), {});
  assert.deepEqual(await send({op: 'pair', address: 'example.app.themachine.computer'}, {...settings, id: 'another-extension'}), {});
  assert.deepEqual(stored, {});
  assert.deepEqual(await send({op: 'pair', address: 'example.app.themachine.computer'}, settings), {machine: MACHINE});
  assert.deepEqual({...stored}, {machine: MACHINE, key: KEY});
  assert.deepEqual(await send({op: 'status'}, settings), {link: {machine: MACHINE}});
});

test('a Machine that got another name is followed there, and only a hosted one', async () => {
  let to = null;
  const {send, stored, asked} = load(url => url.startsWith(MACHINE) ? to : null);
  await send({op: 'pair', address: 'example.app.themachine.computer'}, settings);
  to = 'https://elsewhere.example.com/';
  assert.deepEqual(await send({op: 'look', ids: ['6Xr7Lp2QmVw9KdTa']}, todoist), {state: 'offline'});
  assert.equal(stored.machine, MACHINE);
  to = 'https://renamed.app.themachine.computer/';
  assert.deepEqual(await send({op: 'look', ids: ['6Xr7Lp2QmVw9KdTa']}, todoist), {tasks: {'6Xr7Lp2QmVw9KdTa': {card: 'c0ffee0000000001'}}});
  assert.deepEqual(asked.at(-1), [to + 'api/tasks/extension', 'look']);
  assert.deepEqual({...stored}, {machine: to, key: KEY});
});

test('a task app page looks and opens, with the app from its own address; other pages get nothing', async () => {
  const {send, asked} = load();
  await send({op: 'pair', address: 'example.app.themachine.computer'}, settings);
  assert.deepEqual(await send({op: 'look', ids: ['6Xr7Lp2QmVw9KdTa', '<b>']}, todoist), {tasks: {'6Xr7Lp2QmVw9KdTa': {card: 'c0ffee0000000001'}}});
  assert.deepEqual(await send({op: 'status'}, todoist), {});
  assert.deepEqual(await send({op: 'look', ids: ['6Xr7Lp2QmVw9KdTa']}, {url: 'https://example.com/', tab: todoist.tab}), {});
  await send({op: 'open', card: 'c0ffee0000000001'}, todoist);
  await send({op: 'open', card: '../x'}, todoist);
  assert.deepEqual(asked.slice(1), [[MACHINE + 'api/tasks/extension', 'look'], ['tab', MACHINE + '#card=c0ffee0000000001']]);
});
