// The Tasks extension's background: the only part that talks to the person's Machine. Plain script, no remote code.
//  - keeps nothing but the pairing: the Machine's address and its key (chrome.storage.local, out of content scripts' reach)
//  - pairing: the person types their Machine's address in the extension's settings while signed in to it in this
//    browser; the Machine gives its key to an extension's request over that sign-in (POST api/tasks/extension, op pair)
//  - a task app's page (content.js) asks which of its task ids the Machine knows (look), hands one over (hand) or opens
//    a to-do (open). Only task ids leave the page, only to the paired Machine, with the person's sign-in and the key.
//    Which app a request is about comes from the sending tab's address, never from the page.
//  - no web page can talk to it (no externally_connectable)
/* global importScripts, Address, TaskPages */
if (typeof importScripts === 'function') importScripts('address.js', 'pages.js');

const KEY = /^tmtk1_[0-9a-f]{64}$/;
const CARD = /^[A-Za-z0-9_-]{1,64}$/;

// Content scripts can't read the pairing
if (chrome.storage.local.setAccessLevel) chrome.storage.local.setAccessLevel({accessLevel: 'TRUSTED_CONTEXTS'}).catch(() => {});

async function pairing() {
  const got = await chrome.storage.local.get(['machine', 'key']);
  return Address.machineAddress(got.machine) && KEY.test(got.key || '') ? {machine: got.machine, key: got.key} : null;
}

function badge(signedOut) {
  chrome.action.setBadgeText({text: signedOut ? '!' : ''}).catch(() => {});
  chrome.action.setTitle({title: signedOut ? 'The Machine: Tasks. Sign in to your Machine in this browser.' : 'The Machine: Tasks'}).catch(() => {});
}

// One request to the Machine: {status, data}, or {status: 0} offline (a redirect is never followed)
async function ask(machine, body, key) {
  try {
    const response = await fetch(machine + 'api/tasks/extension', {
      method: 'POST', credentials: 'include', cache: 'no-store', redirect: 'error',
      headers: {'Content-Type': 'application/json', ...key && {'X-Tasks-Key': key}}, body: JSON.stringify(body),
    });
    let data = {};
    try { data = await response.json(); } catch (e) { data = {}; }
    return {status: response.status, data: data && typeof data === 'object' ? data : {}};
  } catch (e) {
    return {status: 0, data: {}};
  }
}

const signedOut = got => got.status === 403 || (got.status === 401 && got.data.error !== 'unknown_key');

async function pair(address) {
  const machine = Address.machineAddress(address);
  if (!machine) return {error: 'address'};
  const got = await ask(machine.url, {op: 'pair'});
  if (signedOut(got)) return {error: 'signed_out', machine: machine.url};
  if (got.status !== 200 || !KEY.test(got.data.key || '')) return {error: got.status ? 'machine' : 'offline'};
  await chrome.storage.local.set({machine: machine.url, key: got.data.key});
  badge(false);
  return {machine: machine.url};
}

async function disconnect() {
  const link = await pairing();
  await chrome.storage.local.clear();
  badge(false);
  if (link && !Address.machineAddress(link.machine).hosted) {
    await chrome.permissions.remove({origins: [new URL(link.machine).origin + '/*']}).catch(() => false);
  }
  return {};
}

// What the Machine says about these task ids of one app: {tasks: {id: {card} | {hand: true}}}, {error} or {state}
async function tasks(service, op, ids) {
  const link = await pairing();
  if (!link) return {state: 'unpaired'};
  const got = await ask(link.machine, {op, service, ids}, link.key);
  if (signedOut(got)) {
    badge(true);
    return {state: 'signed_out'};
  }
  if (got.status === 401) return {state: 'unpaired'};  // the Machine's key changed: pair again in the settings
  if (got.status === 409) return {error: String(got.data.error || '').slice(0, 200)};
  if (got.status !== 200 || !got.data.tasks || typeof got.data.tasks !== 'object') return {state: got.status ? 'machine' : 'offline'};
  badge(false);
  const out = {};
  for (const id of ids) {
    const item = Object.prototype.hasOwnProperty.call(got.data.tasks, id) ? got.data.tasks[id] : null;
    if (item && CARD.test(item.card || '')) out[id] = {card: item.card};
    else if (item && item.hand === true && op === 'look') out[id] = {hand: true};
  }
  return {tasks: out};
}

async function open(card, tab) {
  const link = await pairing();
  if (!link || !CARD.test(String(card || ''))) return {};
  await chrome.tabs.create({url: link.machine + '#card=' + card, index: tab.index + 1, openerTabId: tab.id});
  return {};
}

async function handle(message, sender) {
  const own = sender.id === chrome.runtime.id;
  // The settings page, which opens in a tab of its own (open_in_tab): only the extension's own page has this address
  if (own && String(sender.url || '').split(/[?#]/)[0] === chrome.runtime.getURL('options.html')) {
    if (message.op === 'status') return {link: await pairing().then(l => l && {machine: l.machine})};
    if (message.op === 'pair') return pair(message.address);
    if (message.op === 'disconnect') return disconnect();
    return {};
  }
  const service = own && sender.tab && TaskPages.serviceOf(sender.url);
  if (!service) return {};
  if (message.op === 'open') return open(message.card, sender.tab);
  const ids = Array.isArray(message.ids) ? message.ids.map(TaskPages.taskId).filter(Boolean).slice(0, message.op === 'hand' ? 1 : 100) : [];
  if (!ids.length || !['look', 'hand'].includes(message.op)) return {};
  return tasks(service, message.op, ids);
}

chrome.runtime.onMessage.addListener((message, sender, reply) => {
  handle(message || {}, sender).then(reply, () => reply({}));
  return true;
});

chrome.action.onClicked.addListener(() => chrome.runtime.openOptionsPage());

chrome.runtime.onInstalled.addListener(details => {
  if (details.reason === 'install') chrome.runtime.openOptionsPage();
});
