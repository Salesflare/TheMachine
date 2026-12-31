// Older chats, one by one (docs/agents.md, ChatGPT and Claude chats): a part of background.js, and the only one that opens
// a tab. Off until the person turns it on for a site.
//  - the press opens the site's own list of chats once, in a small window of its own; after that one chat every PACE, in a tab in the
//    background that is closed once it was read. The site's page asks its server itself, as always; page.js only copies.
//    Of a long chat the page has only the newest messages there
//  - nothing opens while it is paused, the Machine can't be reached or doesn't allow it, or chats wait for the Machine
//  - the first refusal, check or sign-in page ends it, and a message of the site over three chats in a row: only the person turns it on again. A refusal or sign-in
//    page ends the ordinary reading too (background.js end)
//  - off or ended: what it read and the Machine didn't take yet is thrown away. Paused: that waits
//  - a chat that was opened, by this or by the person, is never opened again
/* global AiChatSites, load, save, send, drop, end, place, tell, signedOut */
/* exported turnOlder, pauseOlder, olderMessage, olderStep, olderStatus, offer, halt, wasRead, resetOlder, isOlderTab */
const PACE = 3 * 60000, YEAR = 365 * 86400000, OLD_ROW = 5;
const NOTICES = 3;  // chats in a row with a message over the page
const HELD = 3;  // this many chats waiting for the Machine: no other is opened
const FOUND_MAX = 10000;
const CHAT_ID = /^[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}$/;
const QUIETS = 2;
const SHORT = 4;
const QUIET_REST = 3600e3;
const WHY = ['refused', 'check', 'notice', 'elsewhere', 'silent', 'changed', 'nolist', 'signin', 'account'];

const olderOf = (state, service) => (state.older[service] ||= {on: false, queue: [], read: {}});
// The tabs it opened, for as long as this browser runs: a tab's number means nothing after a restart
const tabs = async () => (await chrome.storage.session.get('tabs')).tabs || {};
const setTab = async (service, tab) => chrome.storage.session.set({tabs: {...await tabs(), [service]: tab}});

// Closes its own tab, unless the person is looking at it. The list is all there is in its window, so that one closes while it
// still shows the list
async function closeTab(service) {
  const mine = (await tabs())[service];
  if (!mine) return;
  await setTab(service, null);
  const tab = await chrome.tabs.get(mine.tab).catch(() => null);
  if (tab && (!tab.active || (mine.list && String(tab.url || '').split(/[?#]/)[0] === AiChatSites.SITES[service].list))) {
    await chrome.tabs.remove(mine.tab).catch(() => {});
  }
}

// The list gets a window of its own, not in the way of what the person does: a tab behind another one loads no more of its list.
// Wide enough that the site still shows the list
async function openList(service) {
  const made = await chrome.windows.create({url: AiChatSites.SITES[service].list, focused: false, width: 1100, height: 760}).catch(() => null);
  const tab = made?.tabs?.[0];
  if (tab) await setTab(service, {tab: tab.id, since: Date.now(), list: true});
}

async function openTab(service, more) {
  const url = AiChatSites.SITES[service].chat + more.chat;
  // Without a browser window there is nowhere to open it: next time
  const tab = await chrome.tabs.create({url, active: false}).catch(() => null);
  if (tab) await setTab(service, {tab: tab.id, since: Date.now(), ...more});
}

// Whether this Machine takes older chats (its flag), and whether the person deleted what was read there: those stay out
async function offer(state) {
  if (!state.machine) return false;
  let reached = true;
  for (const service of Object.keys(AiChatSites.SITES)) {
    const got = await tell(state, {op: 'older', service});
    if (got.status !== 200) {
      state.signedOut ||= signedOut(got);
      reached = false;
      break;
    }
    Object.assign(olderOf(state, service), {offered: got.data.on === true, cleared: got.data.cleared === true});
  }
  await save(state);
  return reached;
}

async function halt(service, why) {
  const state = await load();
  const older = olderOf(state, service);
  if (older.on) {
    Object.assign(older, {on: false, why: WHY.includes(why) ? why : 'silent', at: Date.now()});
    drop(state, service, true);
    await save(state);
    await place(state);
  }
  await closeTab(service);
}

async function turnOlder(service, on) {
  const state = await load();
  const older = olderOf(state, service);
  if (!on) {
    older.on = false;
    drop(state, service, true);
    await save(state);
    await place(state);
    await closeTab(service);
    return {};
  }
  const site = state.sites[service];
  if (!state.machine || !site?.on) return {};
  if (!await offer(state)) return {error: 'offline'};
  if (!older.offered || older.cleared) return {error: 'off'};
  state.sites[service] = {on: true, last: site.last, account: site.account};
  Object.assign(older, {on: true, paused: false, listed: false, full: false, done: false, why: '', at: 0, queue: older.done ? [] : older.queue || [], old: 0, notices: 0, quiet: 0, rest: 0, short: 0});  // what still waited stays, whatever the list shows now
  await save(state);
  await place(state);
  await closeTab(service);
  await openList(service);
  return {};
}

async function pauseOlder(service, paused) {
  const state = await load();
  olderOf(state, service).paused = paused;
  await save(state);
  if (!paused) await send(state);
  return {};
}

// Every PACE: what became of the last tab, then the next chat
async function olderStep(service) {
  const state = await load();
  const older = olderOf(state, service);
  if (!older.on) return;
  const mine = (await tabs())[service];
  const past = mine ? Date.now() - mine.since : 0;
  if (mine && past < PACE * 0.9) return;  // the list is still being read
  if (mine) {
    const tab = await chrome.tabs.get(mine.tab).catch(() => null);
    if (tab && AiChatSites.serviceOf(tab.url) !== service) return end(service, 'elsewhere');  // such as a sign-in page
    if (tab && mine.chat && past < PACE * 2) return silent(service, mine.chat);  // also a refusal without a page of its own
    // The computer slept, or the person closed the tab or left the list: go on from here
    await closeTab(service);
  }
  if (older.paused || !navigator.onLine || older.rest > Date.now()) return;
  if (!older.listed) {
    if (older.short) return openList(service);
    if (!older.queue.length) return halt(service, 'nolist');
    older.listed = true;
  }
  if (Object.keys(state.waiting).filter(k => k.startsWith(service + ':')).length >= HELD) return save(state);
  if (!older.queue.length) {
    Object.assign(older, {on: false, done: true});
    await save(state);
    return place(state);
  }
  if (!await offer(state) || !older.offered) return;
  if (older.cleared) return turnOlder(service, false);
  await openTab(service, {chat: older.queue[0]});
}

// Older chats go back a year. The list is newest first, except the pinned ones, so it ends at a few old ones in a row. True: this one stays out
function tooOld(older, last) {
  if (!(last < Date.now() - YEAR)) {
    older.old = 0;
    return false;
  }
  older.old = (older.old || 0) + 1;
  older.out = (older.out || 0) + 1;
  if (older.old >= OLD_ROW) Object.assign(older, {on: false, done: true, queue: []});
  return true;
}

// partly: only its newest messages came in
function wasRead(state, service, id, partly) {
  const older = olderOf(state, service);
  older.read[id] = partly === undefined ? older.read[id] || 1 : partly ? 2 : 1;
  older.queue = older.queue.filter(other => other !== id);
}

function resetOlder(state, service) {
  const {offered} = olderOf(state, service);
  state.older[service] = {on: false, queue: [], read: {}, offered};
}

const isOlderTab = async (service, tabId) => (await tabs())[service]?.tab === tabId;

// What older-page.js says from a page. Only the tab opened here counts, never one of the person's own
async function olderMessage(service, message, tabId) {
  const mine = (await tabs())[service];
  if (!mine || mine.tab !== tabId) return {};
  if (message.op === 'halt') {
    if (message.why === 'notice' && mine.chat) return noticed(service, mine.chat);
    if (message.why === 'silent' && mine.chat) return silent(service, mine.chat);
    await (['refused', 'elsewhere', 'signin'].includes(message.why) ? end : halt)(service, message.why);
    return {};
  }
  await setTab(service, {...mine, since: Date.now()});
  if (message.op === 'here') return mine.list ? {list: true} : {chat: mine.chat};
  const state = await load();
  const older = olderOf(state, service);
  if (message.op === 'read' && mine.chat) {
    wasRead(state, service, mine.chat);
    older.quiet = 0;
    older.notices = message.notice === true ? (older.notices || 0) + 1 : 0;
  }
  if (message.op === 'found' && mine.list && Array.isArray(message.ids)) {
    const known = new Set(older.queue);
    for (const id of message.ids) if (CHAT_ID.test(id) && !Object.hasOwn(older.read, id) && older.queue.length < FOUND_MAX && !known.has(id)) older.queue.push(id);
    // A slow page can end the list early: one that shows less than was read of it before isn't the whole list, and the next try reads on
    if (message.end && message.full && message.seen < Object.keys(older.read).length && (older.short = (older.short || 0) + 1) < SHORT) Object.assign(older, {rest: Date.now() + PACE});
    else if (message.end) Object.assign(older, {listed: true, full: message.full === true, short: 0});
  }
  await save(state);
  if (older.notices >= NOTICES) await halt(service, 'notice');
  else if (message.op === 'read' || message.end) await closeTab(service);
  return {};
}

// A message over the page and no chat: that one goes to the end of the list, and the next comes after the usual pace
async function noticed(service, id) {
  const state = await load();
  const older = olderOf(state, service);
  older.notices = (older.notices || 0) + 1;
  older.queue = [...older.queue.filter(other => other !== id), id];
  await save(state);
  await (older.notices >= NOTICES ? halt(service, 'notice') : closeTab(service));
  return {};
}

// A chat that didn't load, such as on a busy computer (a refusal says so itself, and ends it): an hour's rest, and that one goes
// to the end of the list. Twice in a row stops it
async function silent(service, id) {
  const state = await load();
  const older = olderOf(state, service);
  if (!older.on) return {};
  older.quiet = (older.quiet || 0) + 1;
  older.queue = [...older.queue.filter(other => other !== id), id];
  older.rest = Date.now() + QUIET_REST;
  await save(state);
  await (older.quiet >= QUIETS ? halt(service, 'silent') : closeTab(service));
  return {};
}

function olderStatus(state, service) {
  const older = olderOf(state, service);
  const read = Object.keys(older.read).length;
  return {offered: !!older.offered, cleared: !!older.cleared, on: older.on, paused: !!older.paused, listed: !!older.listed, full: !!older.full,
    done: !!older.done, why: older.why || '', at: older.at || 0, read, total: read + older.queue.length, partly: Object.values(older.read).filter(n => n === 2).length, left: older.queue.length * PACE, out: older.out || 0};
}
