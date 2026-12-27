// The AI chats extension's background: the switches, what waits for the Machine, and the only part that talks to it.
//  - a site's switch asks the browser for that one site and puts page.js and relay.js in its pages; off takes both back
//  - a conversation the person opened waits here (chrome.storage.local) until it has been quiet for half an hour and the
//    Machine took it; a newer copy of it replaces the older one
//  - it never asks the sites for anything and opens nothing, except the person's older chats once they turn that on
//    (older.js; docs/agents.md, ChatGPT and Claude chats)
//  - an answer it can't read, or a refusal, stops that site for a day, then for a week at a time
/* global importScripts, Address, AiChatSites, turnOlder, pauseOlder, olderMessage, olderStep, olderStatus, offer, halt, wasRead, resetOlder */
if (typeof importScripts === 'function') importScripts('address.js', 'sites.js', 'older.js');

const {SITES} = AiChatSites;
const KEY = /^tmac1_[0-9a-f]{64}$/;
const DAY = 86400000, HOUR = 3600000, QUIET = 31 * 60000;
const WAITING_MAX = 8 * 1024 * 1024;  // of the 10 MB an extension may keep: the oldest waiting ones make room
const BODY_MAX = 7 * 1024 * 1024;

// Content scripts can't read the pairing or what waits
if (chrome.storage.local.setAccessLevel) chrome.storage.local.setAccessLevel({accessLevel: 'TRUSTED_CONTEXTS'}).catch(() => {});

let turn = Promise.resolve();
// One change of what is stored at a time
function alone(work) {
  const done = turn.then(work);
  turn = done.catch(() => {});
  return done;
}

async function load() {
  const got = await chrome.storage.local.get(['machine', 'key', 'sites', 'waiting', 'signedOut', 'older']);
  const paired = Address.machineAddress(got.machine) && KEY.test(got.key || '');
  return {machine: paired ? got.machine : null, key: paired ? got.key : null, sites: got.sites || {}, waiting: got.waiting || {}, older: got.older || {}, signedOut: !!got.signedOut};
}

// An alarm goes on as it was: making it again would start its wait over
async function ring(name, minutes, on) {
  if (!on) await chrome.alarms.clear(name);
  else if (!await chrome.alarms.get(name)) await chrome.alarms.create(name, {periodInMinutes: minutes});
}

async function save(state) {
  const {sites, waiting, signedOut, older} = state;
  await chrome.storage.local.set({sites, waiting, signedOut, older});
  const stopped = Object.values(sites).some(s => s.on && s.until > Date.now()) || Object.values(older).some(o => o.why);
  chrome.action.setBadgeText({text: signedOut || stopped ? '!' : ''}).catch(() => {});
  await ring('send', 10, Object.keys(waiting).length > 0);
  for (const service of Object.keys(SITES)) await ring('older:' + service, 3, !!older[service]?.on);
}

// One request to the Machine: {status, data}, or {status: 0} offline (a redirect is never followed)
async function ask(machine, body, key) {
  try {
    const response = await fetch(machine + 'api/ai-chats/extension', {
      method: 'POST', credentials: 'include', cache: 'no-store', redirect: 'error',
      headers: {'Content-Type': 'application/json', ...key && {'X-Ai-Chats-Key': key}}, body: JSON.stringify(body),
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
  if (got.status === 409) return {error: 'off'};
  if (got.status !== 200 || !KEY.test(got.data.key || '')) return {error: got.status ? 'machine' : 'offline'};
  await chrome.storage.local.set({machine: machine.url, key: got.data.key, signedOut: false});
  return {machine: machine.url};
}

// The scripts of exactly the sites that are on and allowed
async function place(state) {
  const have = new Set((await chrome.scripting.getRegisteredContentScripts()).map(s => s.id));
  for (const [service, site] of Object.entries(SITES)) {
    const on = !!state.sites[service]?.on && await chrome.permissions.contains({origins: [site.origin]});
    const ids = [service + '-page', service + '-relay'];
    const older = service + '-older';
    if (!on && ids.some(id => have.has(id))) await chrome.scripting.unregisterContentScripts({ids: ids.filter(id => have.has(id))});
    if (on && !ids.every(id => have.has(id))) {
      const both = {matches: [site.origin], runAt: 'document_start', persistAcrossSessions: true};
      await chrome.scripting.registerContentScripts([
        {...both, id: ids[0], js: ['page.js'], world: 'MAIN'}, {...both, id: ids[1], js: ['sites.js', 'relay.js'], world: 'ISOLATED'},
      ].filter(s => !have.has(s.id)));
    }
    const reads = on && !!state.older[service]?.on;
    if (!reads && have.has(older)) await chrome.scripting.unregisterContentScripts({ids: [older]});
    if (reads && !have.has(older)) {
      await chrome.scripting.registerContentScripts([{id: older, matches: [site.origin], runAt: 'document_start', persistAcrossSessions: true, js: ['sites.js', 'older-page.js'], world: 'ISOLATED'}]);
    }
  }
}

const drop = (state, service) => {
  for (const key of Object.keys(state.waiting)) if (key.startsWith(service + ':')) delete state.waiting[key];
};

async function turnSite(service, on) {
  const state = await load();
  if (!state.machine || (on && !await chrome.permissions.contains({origins: [SITES[service].origin]}))) return {};
  state.sites[service] = {last: state.sites[service]?.last, on};
  if (!on) {
    drop(state, service);
    await turnOlder(service, false);
    if (state.older[service]) state.older[service].on = false;
  }
  await save(state);
  await place(state);
  if (!on) await chrome.permissions.remove({origins: [SITES[service].origin]}).catch(() => false);
  return {};
}

async function disconnect() {
  const state = await load();
  for (const service of Object.keys(SITES)) if (state.sites[service]?.on) await turnSite(service, false);
  await chrome.alarms.clear('send');
  await chrome.storage.local.clear();
  chrome.action.setBadgeText({text: ''}).catch(() => {});
  if (state.machine && !Address.machineAddress(state.machine).hosted) {
    await chrome.permissions.remove({origins: [new URL(state.machine).origin + '/*']}).catch(() => false);
  }
  return {};
}

async function forget(service) {
  const state = await load();
  if (!state.machine) return {error: true};
  const got = await ask(state.machine, {op: 'forget', service}, state.key);
  if (got.status !== 200) return {error: true};
  await turnOlder(service, false);
  drop(state, service);
  resetOlder(state, service);
  if (state.older[service].offered) state.older[service].cleared = true;
  if (state.sites[service]) delete state.sites[service].last;
  await save(state);
  return {forgotten: true};
}

// The person's own Delete on the site: on the Machine too. It waits like a conversation while the Machine can't be reached
async function gone(service, id) {
  const state = await load();
  if (!state.sites[service]?.on) return;
  wasRead(state, service, id);
  state.waiting[service + ':' + id] = {gone: true, since: Date.now(), next: 0};
  await save(state);
  await send(state);
}

async function stop(service, why) {
  const state = await load();
  const site = state.sites[service];
  if (!site?.on || site.until > Date.now()) return;
  site.times = (site.times || 0) + 1;
  site.until = Date.now() + (site.times === 1 ? DAY : 7 * DAY);
  site.why = why;
  await save(state);
  await halt(service, why);
}

// The newest messages that fit in one request
function sized(chat) {
  let room = BODY_MAX;
  let from = chat.messages.length;
  while (from > 0 && (room -= JSON.stringify(chat.messages[from - 1]).length * 3) > 0) from--;
  return from ? {...chat, messages: chat.messages.slice(from)} : chat;
}

async function keep(service, chat) {
  const state = await load();
  const site = state.sites[service];
  if (!site?.on || site.until > Date.now()) return;
  state.sites[service] = {on: true, last: site.last};  // it reads again: a stop is over
  wasRead(state, service, chat.id);
  const small = sized(chat);
  if (!small.messages.length) return;
  const quiet = Date.parse(small.messages[small.messages.length - 1][0]) + QUIET;
  state.waiting[service + ':' + chat.id] = {chat: small, since: Date.now(), next: quiet};
  const size = () => JSON.stringify(state.waiting).length;
  for (const key of Object.keys(state.waiting).sort((a, b) => state.waiting[a].since - state.waiting[b].since)) {
    if (size() <= WAITING_MAX) break;
    if (!state.waiting[key].gone) delete state.waiting[key];  // it comes in the next time it is opened
  }
  await save(state);
  await send(state);
}

async function send(state) {
  if (!state.machine) return;
  for (const [key, item] of Object.entries(state.waiting).sort((a, b) => a[1].since - b[1].since)) {
    if (item.next > Date.now()) continue;
    const [service, id] = key.split(':');
    const got = await ask(state.machine, item.gone ? {op: 'gone', service, id} : {op: 'chat', service, chat: item.chat}, state.key);
    state.signedOut = signedOut(got) || got.status === 401;
    if (![200, 400].includes(got.status)) break;  // the Machine is away, busy or signed out: all of it waits
    if (got.data.outcome === 'later' || got.data.outcome === 'off') item.next = Date.now() + HOUR;
    else {
      delete state.waiting[key];
      if (got.data.outcome === 'stored') state.sites[service].last = Date.now();
    }
  }
  await save(state);
}

async function status() {
  const state = await load();
  const sites = {};
  for (const service of Object.keys(SITES)) {
    const site = state.sites[service] || {};
    sites[service] = {on: !!site.on, last: site.last || 0, until: site.until > Date.now() ? site.until : 0, why: site.why,
      waiting: Object.keys(state.waiting).filter(k => k.startsWith(service + ':')).length, older: olderStatus(state, service)};
  }
  return {machine: state.machine, signedOut: state.signedOut, sites};
}

async function handle(message, sender) {
  if (sender.id !== chrome.runtime.id) return {};
  if (String(sender.url || '').split(/[?#]/)[0] === chrome.runtime.getURL('options.html')) {
    if (message.op === 'status') return status();
    if (message.op === 'pair') return pair(message.address);
    if (message.op === 'disconnect') return disconnect();
    if (message.op === 'offer') return {reached: await offer(await load())};
    if (!Object.hasOwn(SITES, message.service)) return {};
    if (message.op === 'turn') return turnSite(message.service, message.on === true);
    if (message.op === 'forget') return forget(message.service);
    if (message.op === 'older') return turnOlder(message.service, message.on === true, sender.tab?.id);
    if (message.op === 'pause') return pauseOlder(message.service, message.on === true);
    return {};
  }
  // A site's page only gives what it holds; which site comes from the tab's address, never from the page
  const service = sender.tab && sender.frameId === 0 && AiChatSites.serviceOf(sender.url);
  if (!service) return {};
  if (message.op === 'chat' && message.chat) await keep(service, message.chat);
  if (message.op === 'gone') await gone(service, message.id);
  if (message.op === 'stop') await stop(service, message.why === 'refused' ? 'refused' : 'changed');
  if (['here', 'read', 'found', 'halt'].includes(message.op)) return olderMessage(service, message, sender.tab.id);
  return {};
}

chrome.runtime.onMessage.addListener((message, sender, reply) => {
  alone(() => handle(message || {}, sender)).then(reply, () => reply({}));
  return true;
});
chrome.alarms.onAlarm.addListener(alarm => {
  const [name, service] = alarm.name.split(':');
  alone(async () => (name === 'older' && Object.hasOwn(SITES, service) ? olderStep(service) : send(await load())));
});
// A site taken back in the browser's own settings is off here too
chrome.permissions.onRemoved.addListener(() => {
  alone(async () => {
    const state = await load();
    for (const [service, site] of Object.entries(SITES)) {
      if (state.sites[service]?.on && !await chrome.permissions.contains({origins: [site.origin]})) {
        state.sites[service] = {last: state.sites[service].last, on: false};
        drop(state, service);
        if (state.older[service]) state.older[service].on = false;
      }
    }
    await save(state);
    await place(state);
  });
});
chrome.action.onClicked.addListener(() => chrome.runtime.openOptionsPage());
chrome.runtime.onInstalled.addListener(details => {
  alone(async () => place(await load()));
  if (details.reason === 'install') chrome.runtime.openOptionsPage();
});
