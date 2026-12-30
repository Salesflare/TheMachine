// The AI chats extension's background: the switches, what waits for the Machine, and the only part that talks to it.
//  - a site's switch asks the browser for that one site and puts page.js and relay.js in its pages; off takes both back
//  - a conversation the person opened waits here (chrome.storage.local) until it has been quiet for half an hour and the
//    Machine took it; a newer copy of it replaces the older one
//  - it never asks the sites for anything and opens nothing, except the person's older chats once they turn that on
//    (older.js; docs/agents.md, ChatGPT and Claude chats)
//  - an answer it can't read stops that site for a day, then for a week at a time. A refusal, a sign-in page or another
//    account ends it: only the person turns it on again
//  - off or ended: every open tab hears it at once, and the chats that waited are thrown away
//  - nothing goes to a hosted Machine's address before its gate said it is still the same Machine (sameMachine)
/* global importScripts, Address, AiChatSites, turnOlder, pauseOlder, olderMessage, olderStep, olderStatus, offer, halt, wasRead, resetOlder, isOlderTab */
if (typeof importScripts === 'function') importScripts('address.js', 'sites.js', 'older.js');

const {SITES} = AiChatSites;
const KEY = /^tmac1_[0-9a-f]{64}$/;
const DAY = 86400000, HOUR = 3600000, QUIET = 31 * 60000, PART = 5 * 60000;
const WAITING_MAX = 8 * 1024 * 1024;  // of the 10 MB an extension may keep: the oldest waiting ones make room
const BODY_MAX = 7 * 1024 * 1024;

// Content scripts can't read the pairing or what waits
if (chrome.storage.local.setAccessLevel) chrome.storage.local.setAccessLevel({accessLevel: 'TRUSTED_CONTEXTS'}).catch(() => {});

// How many presses of off still wait their turn below, by site: from the press on, nothing of it is read, kept or sent any more
const leaving = {};
const isOn = (state, service) => !!state.sites[service]?.on && !leaving[service];

let turn = Promise.resolve();
// One change of what is stored at a time
function alone(work) {
  const done = turn.then(work);
  turn = done.catch(() => {});
  return done;
}

async function load() {
  const got = await chrome.storage.local.get(['machine', 'key', 'sites', 'waiting', 'signedOut', 'older', 'upload', 'salt']);
  const address = Address.machineAddress(got.machine);
  const paired = address && KEY.test(got.key || '') && (!address.hosted || Address.HOSTED.test(got.upload || ''));
  return {upload: got.upload || '', salt: got.salt || '', machine: paired ? got.machine : null, key: paired ? got.key : null, sites: got.sites || {}, waiting: got.waiting || {}, older: got.older || {}, signedOut: got.signedOut || false};
}

// An alarm goes on as it was: making it again would start its wait over
async function ring(name, minutes, on) {
  if (!on) await chrome.alarms.clear(name);
  else if (!await chrome.alarms.get(name)) await chrome.alarms.create(name, {periodInMinutes: minutes});
}

async function save(state) {
  const {sites, waiting, signedOut, older, salt} = state;
  await chrome.storage.local.set({sites, waiting, signedOut, older, salt});
  const stopped = Object.values(sites).some(s => s.on ? s.until > Date.now() : s.why) || Object.values(older).some(o => o.why);
  chrome.action.setBadgeText({text: signedOut || stopped ? '!' : ''}).catch(() => {});
  await ring('send', 10, Object.keys(waiting).length > 0);
  for (const service of Object.keys(SITES)) await ring('older:' + service, 3, !!older[service]?.on);
}

// The own name of the hosted Machine behind an address, from the cloud's gate over the person's sign-in: {host}, or {status}.
// A dashboard's name can pass to another account later; this one never does (extension/sync.js uploadHost)
async function ownHost(machine) {
  try {
    const response = await fetch(machine + '_machine/upload-host', {credentials: 'include', cache: 'no-store', redirect: 'error'});
    const host = response.status === 200 ? String((await response.json()).host || '').toLowerCase() : '';
    return Address.HOSTED.test(host) ? {host} : {status: response.status === 200 ? 502 : response.status};
  } catch (e) {
    return {status: 0};
  }
}

// One request to the paired Machine, once its address is known to be the same Machine still. `still`: asked right before it goes
async function tell(state, body, still = () => true) {
  if (Address.machineAddress(state.machine).hosted) {
    const own = await ownHost(state.machine);
    if (!own.host) return {status: own.status, data: {}};
    if (own.host !== state.upload) return {status: 403, data: {error: 'other_machine'}};
  }
  return still() ? ask(state.machine, body, state.key) : {off: true};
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

const signedOut = got => got.data.error === 'other_machine' ? 'other' : got.status === 403 || (got.status === 401 && got.data.error !== 'unknown_key');

async function pair(address) {
  const machine = Address.machineAddress(address);
  if (!machine) return {error: 'address'};
  const own = machine.hosted ? await ownHost(machine.url) : {host: ''};
  if (own.status !== undefined) return own.status === 401 || own.status === 403 ? {error: 'signed_out', machine: machine.url} : {error: own.status ? 'machine' : 'offline'};
  const got = await ask(machine.url, {op: 'pair'});
  if (signedOut(got)) return {error: 'signed_out', machine: machine.url};
  if (got.status === 409) return {error: 'off'};
  if (got.status !== 200 || !KEY.test(got.data.key || '')) return {error: got.status ? 'machine' : 'offline'};
  await chrome.storage.local.set({machine: machine.url, upload: own.host, key: got.data.key, signedOut: false});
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

// The chats that wait for the Machine are thrown away (older: only those older.js opened), and count as not read. A deletion
// still goes: it holds no words, and the person asked for it
function drop(state, service, older = false) {
  for (const [key, item] of Object.entries(state.waiting)) {
    if (!key.startsWith(service + ':') || item.gone || (older && !item.older)) continue;
    delete state.waiting[key];
    delete state.older[service]?.read[key.split(':')[1]];
  }
}

// Every open page of the site hears at once whether it may still be read
async function sayLive(service, on) {
  for (const tab of await chrome.tabs.query({}).catch(() => [])) {  // by number only: the site's permission may be gone already
    chrome.tabs.sendMessage(tab.id, {op: 'live', service, on}).catch(() => {});
  }
}

// The site refused, asked for a sign-in or shows another account: off, until the person turns it on again
async function end(service, why) {
  const state = await load();
  if (!state.sites[service]?.on) return;
  state.sites[service] = {last: state.sites[service].last, on: false, why, at: Date.now()};
  await save(state);
  await sayLive(service, false);
  await halt(service, why);
  const after = await load();
  drop(after, service);
  await save(after);
  await place(after);
}

// Which account a page's address is about, as a hash with a salt of this browser's own; the account itself isn't kept
async function hashOf(state, service, who) {
  state.salt ||= [...crypto.getRandomValues(new Uint8Array(16))].map(n => n.toString(16).padStart(2, '0')).join('');
  const bytes = new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode([state.salt, service, who].join(':'))));
  return [...bytes].map(n => n.toString(16).padStart(2, '0')).join('');
}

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
  await sayLive(service, on);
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
  const got = await tell(state, {op: 'forget', service});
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
  drop(state, service);
  await save(state);
  await halt(service, why);
}

// The newest messages that fit in one request
function sized(chat) {
  let room = BODY_MAX;
  let from = chat.messages.length;
  while (from > 0 && (room -= JSON.stringify(chat.messages[from - 1]).length * 3) > 0) from--;
  return from ? {...chat, partial: true, messages: chat.messages.slice(from)} : chat;
}

// The newest messages of a chat of which more was waiting already: what stood above them stays
function joined(chat, held) {
  const at = chat.partial && held ? held.messages.findIndex(m => m[0] === chat.messages[0][0] && m[2] === chat.messages[0][2]) : -1;
  return at > 0 ? {...chat, partial: held.partial, messages: [...held.messages.slice(0, at), ...chat.messages]} : chat;
}

async function keep(service, chat, who, older) {
  const state = await load();
  const site = state.sites[service];
  if (!isOn(state, service) || site.until > Date.now()) return;
  const account = who ? await hashOf(state, service, who) : '';
  if (account && site.account && account !== site.account) return end(service, 'account');
  state.sites[service] = {on: true, last: site.last, account: site.account || account};  // it reads again: a stop is over
  const before = state.waiting[service + ':' + chat.id];
  const small = sized(joined(chat, before?.chat));
  wasRead(state, service, chat.id, small.partial === true);
  if (!small.messages.length) return;
  const last = Date.parse(small.messages[small.messages.length - 1][0]);
  if (older && tooOld(olderOf(state, service), last)) {
    await save(state);
    return place(state);
  }
  // Only its newest messages: the ones above them come after it when the person scrolls up, and the Machine takes nothing older later
  const quiet = Math.max(last + QUIET, small.partial ? Date.now() + PART : 0);
  state.waiting[service + ':' + chat.id] = {chat: small, since: Date.now(), next: quiet, older: older && !(before?.chat && !before.older)};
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
    if (item.older && state.older[service]?.paused) continue;
    const got = await tell(state, item.gone ? {op: 'gone', service, id} : {op: 'chat', service, chat: item.chat}, () => item.gone || isOn(state, service));
    if (got.off) continue;  // the press of off, next in turn, throws it away
    state.signedOut = signedOut(got) || got.status === 401;
    if (![200, 400].includes(got.status)) break;  // the Machine is away, busy or signed out: all of it waits
    if (got.data.outcome === 'later' || got.data.outcome === 'off') item.next = Date.now() + HOUR;
    else {
      delete state.waiting[key];
      if (got.data.outcome === 'stored' && state.sites[service]) state.sites[service].last = Date.now();
    }
  }
  await save(state);
}

async function status() {
  const state = await load();
  const sites = {};
  for (const service of Object.keys(SITES)) {
    const site = state.sites[service] || {};
    sites[service] = {on: !!site.on, last: site.last || 0, until: site.until > Date.now() ? site.until : 0, why: site.why || '', at: site.at || 0,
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
    if (message.op === 'older') return turnOlder(message.service, message.on === true);
    if (message.op === 'pause') return pauseOlder(message.service, message.on === true);
    return {};
  }
  // A site's page only gives what it holds; which site comes from the tab's address, never from the page
  const service = sender.tab && sender.frameId === 0 && AiChatSites.serviceOf(sender.url);
  if (!service) return {};
  if (message.op === 'live') return {on: isOn(await load(), service)};
  if (message.op === 'chat' && message.chat) await keep(service, message.chat, String(message.who || ''), await isOlderTab(service, sender.tab.id));
  if (message.op === 'gone') await gone(service, message.id);
  if (message.op === 'stop') await (['refused', 'signin'].includes(message.why) ? end(service, message.why) : stop(service, 'changed'));
  if (['here', 'read', 'found', 'halt', 'window'].includes(message.op)) return olderMessage(service, message, sender.tab.id);
  return {};
}

chrome.runtime.onMessage.addListener((message, sender, reply) => {
  const work = () => handle(message || {}, sender);
  const settings = sender.id === chrome.runtime.id && String(sender.url || '').split(/[?#]/)[0] === chrome.runtime.getURL('options.html');
  if (message?.op === 'live' && !settings) {  // asked before every read: it never waits for what is being sent
    work().then(reply, () => reply({}));
    return true;
  }
  const off = !settings ? [] : message?.op === 'disconnect' ? Object.keys(SITES) : message?.op === 'turn' && message.on !== true && Object.hasOwn(SITES, message.service) ? [message.service] : [];
  for (const service of off) {
    leaving[service] = (leaving[service] || 0) + 1;
    sayLive(service, false);
  }
  alone(work).finally(() => { for (const service of off) leaving[service]--; }).then(reply, () => reply({}));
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
        await sayLive(service, false);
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
