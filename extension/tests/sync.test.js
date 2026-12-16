// How the extension reads history and sends it (extension/sync.js), against a fake browser and a fake Machine.
// Made-up addresses only. Run: node --test extension/tests/
'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const Sync = require('../sync.js');

const DAY = 24 * 3600 * 1000;
const NOW = Date.UTC(2026, 11, 2, 12, 0, 0);
const TOKEN = 'tmbr1_' + 'A'.repeat(43);
const UPLOAD = 'https://m-4f2a9c.app.themachine.computer/';  // the gate's own host for the Machine, not its name
const LINK = {machine: 'https://sam.app.themachine.computer/', upload: UPLOAD, device: 'br_0123456789abcdef', token: TOKEN};
const PAIRED = {status: 200, body: {id: 'br_0123456789abcdef', token: TOKEN}};
const HOST = {status: 200, body: {host: 'm-4f2a9c.app.themachine.computer'}};

// The Machine's own answer to a batch: it counts what came, and names the removals and clears it took (by their key)
const counted = body => ({status: 200, body: {accepted: body.ops.length, left_out: 0,
  removed: body.ops.filter(o => o.op !== 'visit').map(o => o.id), site_removals: true}});
// A Machine from before key removals: a removal by key is left out, and no `removed`
const before = body => ({status: 200, body: {accepted: body.ops.filter(o => o.op !== 'remove').length, left_out: body.ops.filter(o => o.op === 'remove').length}});

function fake({visits = [], answers = [], stored = {}, broken = []} = {}) {
  // a browser that only ever ran this version (indexed: its sent index kept since its first pairing), unless a test says otherwise
  const store = {consent: {at: NOW - DAY, version: 1}, link: LINK, indexed: true, ...stored};
  store.status = {keys: true, ...store.status};  // a Machine known to take removals by key, unless a test says otherwise
  const sent = [];
  const searches = [];
  const api = {
    clock: NOW,
    now: () => api.clock,
    storage: {
      get: async keys => Object.fromEntries(keys.filter(k => k in store).map(k => [k, JSON.parse(JSON.stringify(store[k]))])),
      set: async values => { Object.assign(store, JSON.parse(JSON.stringify(values))); },
    },
    history: {
      // As Chrome's: the addresses visited in the window, newest first, at most maxResults
      search: async ({startTime, endTime, maxResults}) => {
        searches.push({startTime, endTime, maxResults});
        const urls = new Map();
        for (const v of visits) {
          if (v.visitTime < startTime || (endTime !== undefined && v.visitTime > endTime)) continue;
          const had = urls.get(v.url);
          if (!had || had.lastVisitTime < v.visitTime) urls.set(v.url, {url: v.url, title: v.title, lastVisitTime: v.visitTime});
        }
        return [...urls.values()].sort((a, b) => b.lastVisitTime - a.lastVisitTime).slice(0, maxResults);
      },
      getVisits: async ({url}) => {
        if (broken.includes(url)) throw new Error('unreadable');
        return visits.filter(v => v.url === url);
      },
    },
    fetch: async (url, init) => {
      const body = init.body ? JSON.parse(init.body) : null;
      sent.push({url, method: init.method, credentials: init.credentials, redirect: init.redirect, headers: init.headers, body});
      const answer = answers.length ? answers.shift() : body && body.ops ? counted(body) : {status: 404};
      if (answer === 'offline') throw new TypeError('Failed to fetch');
      return {status: answer.status, json: async () => answer.body || {}, headers: {get: () => null}};
    },
  };
  return {api, store, sent, searches};
}

function visit(id, url, at, extra = {}) {
  return {visitId: String(id), url, title: 'Page ' + id, visitTime: at, transition: 'link', isLocal: true, ...extra};
}

const WIKI = 'https://en.wikipedia.org/wiki/';
const queued = (n = 1) => Array.from({length: n}, (_, i) => ({id: 'q' + i, op: 'visit', url: WIKI + 'P' + i, at_ms: NOW - n + i, title: '',
  transition: 'link', synced: false}));
// Addresses the Machine has had a visit of: only their removals go
// The Machine's key of an address (machine/sources/browser_history.py url_key): what `sent` keeps and a removal names
const Sanitize = require('../sanitize.js');
const keyOf = url => require('node:crypto').createHash('sha256').update('browser\n' + url).digest('hex').slice(0, 32);
const sentOf = urls => Object.fromEntries(urls.map(u => [keyOf(u), NOW - DAY]));
const urlsOf = (body, op) => body.ops.filter(o => o.op === op).map(o => o.url || o.key);

test('nothing is read before agreement and pairing, nor while paused', async () => {
  for (const stored of [{consent: null}, {link: null}, {link: {...LINK, upload: undefined}}, {settings: {paused: true}}]) {
    const {api, sent} = fake({visits: [visit(1, WIKI + 'A', NOW - 1000)], stored});
    assert.equal(await Sync.read(api), 0);
    await Sync.flush(api);
    assert.equal(sent.filter(s => s.body.ops.length).length, 0);
  }
});

test('the first read goes back seven days, sends each visit once, and only what may leave', async () => {
  const visits = [
    visit(1, WIKI + 'Hiking?utm=1#x', NOW - 2 * DAY),
    visit(2, WIKI + 'Old', NOW - 9 * DAY),
    visit(3, 'https://accounts.google.com/signin', NOW - DAY),
    visit(4, 'https://www.google.com/search?q=hiking+boots', NOW - 3600 * 1000),
    visit(5, WIKI + 'Frame', NOW - 1000, {transition: 'auto_subframe'}),
    visit(6, 'https://mail.example.com/help/start', NOW - 2000, {title: 'Your verification code is 123456'}),
  ];
  const {api, sent, store} = fake({visits, stored: {floor: NOW - 7 * DAY}});
  assert.equal(await Sync.read(api), 3);
  await Sync.flush(api);
  assert.equal(sent.length, 1);
  assert.equal(sent[0].url, UPLOAD + 'api/browser/history');
  assert.equal(sent[0].headers['X-Browser-Token'], TOKEN);
  assert.deepEqual(urlsOf(sent[0].body, 'visit').sort(),
    ['https://en.wikipedia.org/wiki/Hiking', 'https://mail.example.com/help/start', 'https://www.google.com/search?q=hiking+boots']);
  for (const v of sent[0].body.ops) if (!v.url.includes('wikipedia')) assert.equal(v.title, '');  // a search's words, a code
  assert.equal(new Set(sent[0].body.ops.map(o => o.id)).size, 3);
  assert.equal(store.ops.length, 0);
  api.clock += 5 * 60 * 1000;  // again: nothing new
  assert.equal(await Sync.read(api), 0);
});

test('the Machine\'s own pages in this Chrome are never sent as the person\'s history, and leave Chrome\'s once only its own', async () => {
  const MACHINE = WIKI + 'Machine', SHARED = WIKI + 'Both', MINE = WIKI + 'Mine';
  const visits = [visit(1, MACHINE, NOW - 9000), visit(2, SHARED, NOW - 8000), visit(3, SHARED, NOW - DAY), visit(4, MINE, NOW - 7000),
    visit(5, MACHINE, NOW - 2 * DAY)];  // the person's own visit of it, an older one from before
  const {api, sent, store} = fake({visits, stored: {floor: NOW - 7 * DAY}});
  const deleted = [];
  api.history.deleteUrl = async url => { deleted.push(url); for (let i = visits.length - 1; i >= 0; i--) if (visits[i].url === url) visits.splice(i, 1); };
  // what control.js tells as its tabs go somewhere (a navigation starting a moment before Chrome dates its visit)
  await Sync.noteMachine(api, MACHINE, NOW - 9500);
  await Sync.noteMachine(api, SHARED, NOW - 8200);
  await Sync.noteMachine(api, 'chrome://settings/', NOW - 8000);  // never a web page: not kept
  assert.deepEqual(store.machineVisits.map(o => o.url), [MACHINE, SHARED]);
  assert.equal(await Sync.read(api), 3);
  await Sync.flush(api);
  assert.deepEqual(sent[0].body.ops.map(o => [o.url, o.at_ms]).sort((a, b) => a[1] - b[1]),
    [[MACHINE, NOW - 2 * DAY], [SHARED, NOW - DAY], [MINE, NOW - 7000]]);
  // too soon: Chrome may not have written its visits yet
  assert.equal(await Sync.purgeMachine(api), 0);
  api.clock += 2 * 60 * 1000;
  // MACHINE has the person's own older visit too: it stays in Chrome, as SHARED does; both are still never sent for the Machine's
  assert.equal(await Sync.purgeMachine(api), 0);
  assert.deepEqual(deleted, []);
  visits.splice(visits.findIndex(v => v.visitId === '5'), 1);  // the person deleted their own visit of it
  assert.equal(await Sync.purgeMachine(api), 1);
  assert.deepEqual(deleted, [MACHINE]);
  assert.deepEqual(store.machineVisits.map(o => o.url), [SHARED]);
  // a catch-up over the same days later: the Machine's visit of SHARED is still left out
  store.lastRead = 0; store.seen = {};
  assert.equal(await Sync.read(api), 2);
  await Sync.flush(api);
  assert.deepEqual(sent[1].body.ops.map(o => o.at_ms).sort(), [NOW - DAY, NOW - 7000]);
});

test('a tab the person took from the Machine: their own visits of its address from then go as theirs, and stay in Chrome', async () => {
  const PAGE = WIKI + 'Taken';
  const visits = [visit(1, PAGE, NOW - 9000), visit(2, PAGE, NOW - 4000)];  // the Machine's, then the person's after taking the tab
  const {api, sent} = fake({visits, stored: {floor: NOW - 7 * DAY}});
  const deleted = [];
  api.history.deleteUrl = async url => { deleted.push(url); };
  await Sync.noteMachine(api, PAGE, NOW - 9200, 12);
  await Sync.noteMachine(api, WIKI + 'Other', NOW - 9100, 13);
  await Sync.releaseMachine(api, 12, NOW - 5000);
  assert.equal(await Sync.read(api), 1);
  await Sync.flush(api);
  assert.deepEqual(sent[0].body.ops.map(o => [o.url, o.at_ms]), [[PAGE, NOW - 4000]]);
  api.clock += 2 * 60 * 1000;
  await Sync.purgeMachine(api);
  assert.deepEqual(deleted, []);  // not every visit is the Machine's: it stays in Chrome
});

test('nothing raw is stored: only cleaned visits, never the address or title as the browser had them', async () => {
  const {api, store} = fake({visits: [visit(1, WIKI + 'reset-link/aGVsbG8gd29ybGQgdGhpcw==?k=1', NOW - 1000)],
    stored: {floor: NOW - DAY}});
  await Sync.read(api);
  await Sync.noteRemoved(api, {allHistory: false, urls: ['https://sam:pw@www.example.com/x', 'https://www.example.com/y?token=1#z']});
  const kept = JSON.stringify(store);
  for (const raw of ['aGVsbG8', 'k=1', 'sam:pw', 'token=1', '#z']) assert.ok(!kept.includes(raw), raw);
  assert.deepEqual(store.ops.map(q => q.url), [WIKI + 'reset-link']);
});

test('an address longer than the Machine takes is never stored, and its removal is set aside, not sent', async () => {
  const long = WIKI + 'hiking/'.repeat(300);  // words, not a token: it keeps its length
  const {api, store, sent} = fake({visits: [visit(1, long, NOW - 1000), visit(2, WIKI + 'Short', NOW - 900)],
    stored: {floor: NOW - DAY, sent: sentOf([WIKI + 'Gone'])}});
  assert.equal(await Sync.read(api), 1);
  await Sync.noteRemoved(api, {allHistory: false, urls: [long, WIKI + 'Gone']});
  assert.equal(store.quarantined, 1);
  assert.deepEqual(store.ops.map(o => [o.op, o.url || o.key]), [['visit', WIKI + 'Short'], ['remove', keyOf(WIKI + 'Gone')]]);
  await Sync.flush(api);
  assert.equal(sent[0].body.ops.length, 2);
});

test('one page that fails to read is skipped alone', async () => {
  const {api, store} = fake({visits: [visit(1, WIKI + 'Broken', NOW - 1000), visit(2, WIKI + 'Fine', NOW - 900)], broken: [WIKI + 'Broken'],
    stored: {floor: NOW - DAY}});
  assert.equal(await Sync.read(api), 1);
  assert.deepEqual(store.ops.map(o => o.url), [WIKI + 'Fine']);
});

test('a long backfill walks back with a stored cursor, never the same addresses twice', async () => {
  const visits = Array.from({length: Sync.URLS_PER_READ + 50}, (_, i) => visit(i, WIKI + 'P' + i, NOW - 1000 - i * 60 * 1000));
  const {api, store, searches} = fake({visits, stored: {floor: NOW - 7 * DAY}});
  assert.equal(await Sync.read(api), Sync.URLS_PER_READ);
  assert.ok(store.cursor && store.cursor.to < NOW, 'more to read');
  assert.equal(store.lastRead, undefined, 'not done yet');
  assert.equal(await Sync.read(api), 50);
  assert.equal(store.cursor, null);
  assert.equal(store.lastRead, NOW);
  assert.ok(searches[1].endTime <= searches[0].endTime);
  assert.equal(new Set(store.ops.map(q => q.url)).size, Sync.URLS_PER_READ + 50);
});

test('a phone visit that syncs late with an old time is found by the bounded pass over the last days', async () => {
  const late = visit(9, WIKI + 'From-phone', NOW - 3 * DAY, {isLocal: false});
  const {api, store, searches} = fake({visits: [late], stored: {floor: NOW - 7 * DAY, lastRead: NOW - 60 * 1000, reconciled: NOW - 1000}});
  assert.equal(await Sync.read(api), 0);  // not in the window since the last read
  api.clock += Sync.RECONCILE_EVERY;
  assert.equal(await Sync.read(api), 1);
  assert.equal(store.ops[0].url, WIKI + 'From-phone');
  assert.equal(searches[searches.length - 1].maxResults, Sync.RECONCILE_URLS);
  assert.ok(searches[searches.length - 1].startTime >= api.clock - 7 * DAY);
  api.clock += Sync.RECONCILE_EVERY;
  assert.equal(await Sync.read(api), 0);  // once
});

test('after a gap (Chrome turned the extension off after an update) the visits since the last read still come in', async () => {
  const visits = [visit(1, WIKI + 'During-the-gap', NOW - 40 * DAY), visit(2, WIKI + 'Too-old', NOW - 95 * DAY)];
  const {api, store} = fake({visits, stored: {floor: NOW - 120 * DAY, lastRead: NOW - 60 * DAY, reconciled: NOW - 1000}});
  assert.equal(await Sync.read(api), 1);
  assert.deepEqual(store.ops.map(o => o.url), [WIKI + 'During-the-gap']);
  // A pause's floor still holds: nothing from before it
  const paused = fake({visits, stored: {floor: NOW - 30 * DAY, lastRead: NOW - 60 * DAY, reconciled: NOW - 1000}});
  assert.equal(await Sync.read(paused.api), 0);
});

test('with half the queue still waiting, a read waits too, so a long catch-up drops nothing', async () => {
  const waiting = Array.from({length: 1000}, (_, i) => ({id: 'v' + i, op: 'visit', url: WIKI + i, at_ms: NOW - i}));
  const {api} = fake({visits: [visit(1, WIKI + 'Next', NOW - 1000)], stored: {floor: NOW - 7 * DAY, lastRead: NOW - DAY, ops: waiting}});
  assert.equal(await Sync.read(api), 0);
});

test('a visit synced from another device comes in, unless the person turned that off', async () => {
  const synced = visit(7, WIKI + 'From-phone', NOW - 3 * DAY, {isLocal: false});
  let {api, store} = fake({visits: [synced], stored: {floor: NOW - 7 * DAY}});
  assert.equal(await Sync.read(api), 1);
  assert.equal(store.ops[0].synced, true);
  ({api, store} = fake({visits: [synced], stored: {floor: NOW - 7 * DAY, settings: {synced: false}}}));
  assert.equal(await Sync.read(api), 0);
});

test('a Chrome deletion no removal goes for: said while another browser may have shared it, its key kept here', async () => {
  const PHONE = WIKI + 'From-phone';
  const base = {floor: NOW - 7 * DAY, sent: {}, history: 'on'};
  // the reviews' sequences: the switch turned off while the synced visit waited; deleted before any read; a page
  // visited here on a site excluded here only, or visited here and never sent: the Machine says another browser
  // may have it (or doesn't say: one from before)
  const synced = visit(7, PHONE, NOW - 3 * DAY, {isLocal: false});
  let {api, store} = fake({visits: [synced], stored: base});
  assert.equal(await Sync.read(api), 1);
  await Sync.setSynced(api, false);
  await Sync.noteRemoved(api, {allHistory: false, urls: [PHONE]});
  assert.ok(!store.ops.some(o => o.op === 'remove'), 'its key stays here');
  assert.equal(Object.values(store.missed).join(), 'elsewhere');
  for (const [url, extra] of [[PHONE, {}], ['https://example.org/health-notes', {settings: {exclusions: ['example.org']}}], [WIKI + 'Here', {}]]) {
    ({api, store} = fake({visits: [visit(8, WIKI + 'Here', NOW - DAY)], stored: {...base, ...extra, status: {keys: true, others: true}}}));
    await Sync.read(api);
    store.ops = [];
    await Sync.noteRemoved(api, {allHistory: false, urls: [url]});
    assert.ok(!store.ops.some(o => o.op === 'remove'));
    assert.equal(Object.values(store.missed).join(), 'elsewhere', url);
  }
  // no other browser ever shared to this Machine: nothing to say
  ({api, store} = fake({stored: {...base, status: {keys: true, others: false}}, answers: [{status: 200, body: {accepted: 0, left_out: 0, removed: [], others: false}}]}));
  await Sync.noteRemoved(api, {allHistory: false, urls: [PHONE]});
  assert.equal(JSON.stringify(store.missed || {}), '{}');
});

test('a Chrome deletion no removal goes for asks the Machine first: a stale `others` never hides it, and no key goes', async () => {
  const PHONE = WIKI + 'From-phone';
  const base = {floor: NOW - 7 * DAY, sent: {}, history: 'on'};
  const said = others => ({status: 200, body: {accepted: 0, left_out: 0, removed: [], ...others !== undefined && {others}}});
  // the review's case: the last answer said none, another browser shared since; then a stale yes; no answer; one not saying
  for (const [kept, reply, expect] of [[false, said(true), 'elsewhere'], [true, said(false), ''], [false, 'offline', 'elsewhere'],
    [false, {status: 401}, 'elsewhere'], [false, said(undefined), 'elsewhere']]) {
    const {api, store, sent} = fake({stored: {...base, status: {keys: true, others: kept}}, answers: [reply]});
    await Sync.noteRemoved(api, {allHistory: false, urls: [PHONE]});
    assert.equal(Object.values(store.missed || {}).join(), expect, JSON.stringify(reply));
    assert.equal(sent.length, 1);
    assert.deepEqual(sent[0].body.ops, [], 'nothing of the deletion goes');
    if (typeof reply === 'object' && typeof (reply.body || {}).others === 'boolean') assert.equal(store.status.others, reply.body.others);
    assert.ok(store.link, 'the pairing stays (a send handles a 401)');
  }
});

test('once the sent index let addresses go, a deletion none goes for is said even when no other browser shared', async () => {
  const none = {status: 200, body: {accepted: 0, left_out: 0, removed: [], others: false}};
  const ops = queued(3);
  const {api, store, sent} = fake({stored: {ops, sent: {}, sentAll: true, history: 'on', status: {keys: true, others: false}}});
  api.sentMax = 2;  // SENT_MAX, small
  await Sync.flush(api);
  assert.equal(store.sentCut, true);
  assert.equal(Object.keys(store.sent).length, 2);
  const [gone] = ops.filter(o => !store.sent[o.del]);
  const before = sent.length;
  await Sync.noteRemoved(api, {allHistory: false, urls: [gone.url]});
  assert.equal(Object.values(store.missed || {}).join(), 'elsewhere');
  assert.ok(!store.ops.some(o => o.op === 'remove'), 'no key leaves');
  assert.equal(sent.length, before, 'nothing goes');
  // an index that kept all it sent: the Machine's no stands
  const fresh = fake({stored: {ops: queued(2), sent: {}, sentAll: true, history: 'on', status: {keys: true}}, answers: [{status: 200, body: {accepted: 2, left_out: 0, removed: [], others: false}}, none]});
  fresh.api.sentMax = 2;
  await Sync.flush(fresh.api);
  assert.notEqual(fresh.store.sentCut, true);
  await Sync.noteRemoved(fresh.api, {allHistory: false, urls: [WIKI + 'Never-sent']});
  assert.equal(JSON.stringify(fresh.store.missed || {}), '{}');
});

test('clearing all history before a left-out other-device visit’s own time: said, also in a browser upgraded from 0.1.3', async () => {
  for (const upgraded of [false, true]) {
    const phone = visit(7, WIKI + 'From-phone', NOW - 60_000, {isLocal: false});
    const stored = upgraded ? {floor: NOW - 7 * DAY, settings: {synced: false}}  // 0.1.3 kept no history state, nor sent
      : {floor: NOW - 7 * DAY, sent: {}, history: 'on', settings: {synced: false}};
    const {api, store} = fake({visits: [phone], stored});
    if (upgraded) delete store.indexed;
    api.sharing = async () => true;  // Chrome's permission and the switch
    await Sync.migrate(api);  // the worker's start
    assert.equal(await Sync.read(api), 0);
    if (upgraded) assert.equal(store.history, 'on');
    await Sync.noteRemoved(api, {allHistory: true, urls: []}, upgraded ? LINK.device : undefined, {at: NOW - 30 * 60_000});  // this clock set back since
    assert.equal(Object.values(store.missed).join(), 'elsewhere', upgraded ? 'upgraded' : 'current');
  }
});

test('each answer’s `others` is kept: whether another browser may still have shared history on the Machine', async () => {
  const [one] = queued(1);
  const {api, store} = fake({stored: {ops: [one]}, answers: [{status: 200, body: {accepted: 1, left_out: 0, removed: [], others: false}}]});
  await Sync.flush(api);
  assert.equal(store.status.others, false);
});

test('clearing all history keeps a removal waiting, ahead of the clear, and drops only the visits', async () => {
  const [one] = queued(1);
  const waiting = [{...one, id: 'v1'}, {id: 'r1', op: 'remove', key: keyOf(WIKI + 'Gone'), del: keyOf(WIKI + 'Gone'), at_ms: NOW - 10}];
  const {api, store} = fake({stored: {ops: waiting}});
  await Sync.noteRemoved(api, {allHistory: true, urls: []});
  assert.deepEqual(store.ops.map(o => o.op), ['remove', 'clear']);
  assert.equal(store.ops[0].id, 'r1');
});

test('turning synced visits off or excluding a site purges what waits, also when the switch lands between reads and sends', async () => {
  const [one] = queued(1);
  const waiting = [{...one, id: 'a', url: WIKI + 'Phone', synced: true}, {...one, id: 'b', url: 'https://news.example.org/'}, {...one, id: 'c', url: WIKI + 'Here'}];
  const {api, sent, store} = fake({stored: {ops: waiting, recent: [{url: 'https://news.example.org/', at_ms: NOW - 5}], sent: sentOf(['https://news.example.org/'])}});
  await Sync.setSynced(api, false);
  assert.deepEqual(store.ops.map(q => q.url), ['https://news.example.org/', WIKI + 'Here']);
  store.settings = {...store.settings, exclusions: ['example.org']};  // a change the worker hasn't settled yet
  await Sync.flush(api);
  assert.deepEqual(urlsOf(sent[0].body, 'visit'), [WIKI + 'Here'], 'checked again before the request');
  assert.ok(await Sync.exclude(api, 'example.org'));
  await Sync.flush(api);
  assert.deepEqual(urlsOf(sent[1].body, 'remove'), [keyOf('https://news.example.org/')], 'what was sent of it is removed');
});

test('a resume reads nothing from the pause', async () => {
  const {api} = fake({visits: [visit(1, WIKI + 'During', NOW - 60 * 1000)], stored: {floor: NOW - 7 * DAY}});
  await Sync.setPaused(api, true);
  assert.equal(await Sync.read(api), 0);
  await Sync.setPaused(api, false);
  assert.equal(await Sync.read(api), 0);
});

test('Share browser history: the last days the first time, nothing from while it was off, and what waited never goes', async () => {
  const first = fake({visits: [visit(1, WIKI + 'Before', NOW - 2 * DAY)], stored: {floor: NOW - 7 * DAY}});
  await Sync.historyOn(first.api);
  assert.equal(await Sync.read(first.api), 1);
  const [one] = queued(1);
  const removal = {id: 'r1', op: 'remove', url: WIKI + 'Gone', at_ms: NOW - 5};
  const {api, store} = fake({visits: [visit(2, WIKI + 'WhileOff', NOW - 60 * 1000)],
    stored: {floor: NOW - 7 * DAY, lastRead: NOW - DAY, ops: [one, removal], recent: [{url: one.url, at_ms: one.at_ms}]}});
  await Sync.historyOff(api);
  assert.deepEqual(store.ops, [removal]);
  assert.deepEqual(store.recent, []);
  await Sync.historyOn(api);
  assert.equal(await Sync.read(api), 0);
});

test('Share browser history off mid-backfill: on again reads nothing from while it was off; a send stops sending visits', async () => {
  const {api, store} = fake({visits: [visit(2, WIKI + 'WhileOff', NOW - 60 * 1000)], stored: {floor: NOW - 7 * DAY}});
  await Sync.historyOn(api);  // the first time: lastRead stays 0 until the backfill is done
  await Sync.historyOff(api);
  await Sync.historyOn(api);
  assert.equal(store.floor, NOW);
  assert.equal(await Sync.read(api), 0);
  const [one] = queued(1);
  const removal = {id: 'r1', op: 'remove', url: WIKI + 'Gone', at_ms: NOW - 5};
  const off = fake({stored: {ops: [one, removal]}});
  off.api.sharing = async () => false;  // turned off while this send ran
  await Sync.flush(off.api);
  assert.deepEqual(off.sent[0].body.ops.map(o => o.op), ['remove']);
});

test('removals and exclusions reach the Machine; all history cleared removes everything', async () => {
  const [one] = queued(1);
  const {api, sent, store} = fake({stored: {recent: [{url: 'https://news.example.org/', at_ms: NOW - 9}], ops: [{...one, url: 'https://news.example.org/'}],
    sent: sentOf(['https://news.example.org/', WIKI + 'A'])}});
  await Sync.noteRemoved(api, {allHistory: false, urls: [WIKI + 'A?x=1#y']});
  assert.ok(await Sync.exclude(api, 'example.org'));
  assert.deepEqual(store.settings.exclusions, ['example.org']);
  assert.deepEqual(store.ops.map(o => o.op), ['remove', 'remove', 'remove_site']);
  await Sync.flush(api);
  assert.deepEqual(urlsOf(sent[0].body, 'remove').sort(), [keyOf('https://en.wikipedia.org/wiki/A'), keyOf('https://news.example.org/')].sort());
  assert.ok(sent[0].body.ops.every(o => o.at_ms === NOW));
  assert.deepEqual(store.ops, []);
  await Sync.noteRemoved(api, {allHistory: true, urls: []});
  await Sync.flush(api);
  assert.deepEqual(sent[1].body.ops.map(o => [o.op, o.at_ms]), [['clear', NOW]]);
});

test('a site outside Recently sent is removed, even across an older Machine’s harmless ignore', async () => {
  const old = {...queued(1)[0], url: 'https://news.example.org/old', at_ms: NOW - 1000};
  const {api, store, sent} = fake({stored: {ops: [old, ...queued(55).map(o => ({...o, id: 'new-' + o.id}))]}});
  await Sync.flush(api);
  assert.equal(store.recent.length, 50);
  assert.ok(!store.recent.some(o => o.url === old.url));
  await Sync.exclude(api, 'example.org');
  const remove = store.ops.at(-1);
  assert.deepEqual([remove.op, remove.key], ['remove_site', keyOf('example.org')]);
  const oldMachine = {status: 200, json: async () => ({accepted: 0, left_out: 1, removed: []})};
  const fetch = api.fetch;
  api.fetch = async () => oldMachine;
  await Sync.flush(api);
  assert.deepEqual(store.ops, [remove]);
  assert.equal(store.status.sites, false);
  api.fetch = fetch;
  api.clock += 3600000;
  await Sync.flush(api);
  assert.deepEqual(sent.at(-1).body.ops, [remove]);
  assert.deepEqual(store.ops, []);
});

test('one ordered stream: a revisit after a queued removal goes after it, and ids stay the same until counted', async () => {
  const {api, sent, store} = fake({visits: [visit(1, WIKI + 'A', NOW - 5000)], stored: {floor: NOW - DAY, sent: sentOf([WIKI + 'A'])}, answers: [{status: 502}]});
  await Sync.read(api);
  await Sync.noteRemoved(api, {allHistory: false, urls: [WIKI + 'A']});
  assert.deepEqual(store.ops.map(o => o.op), ['remove'], 'the visit before it never goes');
  const {api: later, sent: laterSent, store: laterStore} = fake({visits: [visit(1, WIKI + 'A', NOW - 5000), visit(2, WIKI + 'A', NOW + 1000)],
    stored: {...store, status: {}}, answers: [{status: 502}]});
  later.clock = NOW + 2000;
  assert.equal(await Sync.read(later), 1, 'the revisit only');
  await Sync.flush(later);
  const first = laterSent[0].body.ops.map(o => [o.op, o.id]);
  assert.deepEqual(first.map(([op]) => op), ['remove', 'visit']);
  later.clock += 3600 * 1000;
  await Sync.flush(later);
  assert.deepEqual(laterSent[1].body.ops.map(o => [o.op, o.id]), first, 'sent again with the same ids');
  assert.deepEqual(laterStore.ops, []);
  assert.equal(sent.length, 0);
});

test('history off, then pairing again: nothing from while it was off goes, before or after it is on again', async () => {
  const visits = [visit(1, WIKI + 'WhileOff', NOW - 60 * 1000)];
  const {api, store} = fake({visits, stored: {floor: NOW - 7 * DAY, lastRead: NOW - DAY}});
  await Sync.historyOff(api);
  assert.equal(await Sync.read(api), 0);  // off: nothing is read, whatever Chrome's permission says
  await Sync.unpair(api);
  const again = fake({visits, stored: {...store, link: null}, answers: [HOST, PAIRED]});
  again.api.clock = NOW + 2000;
  await Sync.pair(again.api, 'sam.app.themachine.computer', 'ABCD-EFGH');
  assert.equal(await Sync.read(again.api), 0);  // still off after pairing
  await Sync.historyOn(again.api);
  assert.equal(await Sync.read(again.api), 0);
  // On again, then a new pairing: its backfill starts where it was turned on, not seven days back
  const later = fake({visits, stored: {...again.store, link: null}, answers: [HOST, PAIRED]});
  later.api.clock = NOW + 4000;
  await Sync.unpair(later.api);
  await Sync.pair(later.api, 'sam.app.themachine.computer', 'ABCD-EFGH');
  assert.equal(await Sync.read(later.api), 0);
});

test('a removed page never comes back with the backfill after pairing again, but a later visit does', async () => {
  const visits = [visit(1, WIKI + 'A', NOW - 2 * DAY), visit(2, WIKI + 'B', NOW - DAY)];
  const {api, store} = fake({visits, stored: {floor: NOW - 7 * DAY}, answers: [{status: 200, body: {accepted: 2, left_out: 0}}]});
  await Sync.read(api);
  await Sync.flush(api);
  await Sync.forget(api, WIKI + 'A');  // the popup's Remove: the browser keeps it
  await Sync.noteRemoved(api, {allHistory: false, urls: [WIKI + 'B']});
  await Sync.unpair(api);
  assert.deepEqual(Object.keys(store.forgotten.keys).sort(), [keyOf(WIKI + 'A'), keyOf(WIKI + 'B')].sort());  // by deletion key, never the address
  visits.push(visit(3, WIKI + 'A', NOW + 1000));
  const {api: again, store: kept} = fake({visits, stored: {...store, link: null}, answers: [HOST, PAIRED]});
  again.clock = NOW + 2000;
  await Sync.pair(again, 'sam.app.themachine.computer', 'ABCD-EFGH');
  assert.equal(await Sync.read(again), 1);
  assert.deepEqual(kept.ops.map(o => [o.url, o.at_ms]), [[WIKI + 'A', NOW + 1000]]);
});

test('a Machine that dropped what it kept gets it all again from the same browser, back to when it first shared, never another Machine', async () => {
  // shared since 40 days back; the Machine changed its rules and ended the pairing (401), and asks for 90 days
  const visits = [visit(1, WIKI + 'Old', NOW - 60 * DAY), visit(2, WIKI + 'Month', NOW - 30 * DAY), visit(3, WIKI + 'Week', NOW - 2 * DAY)];
  const ended = fake({visits, stored: {floor: NOW - 40 * DAY, lastRead: NOW - DAY, sentFor: UPLOAD}, answers: [{status: 401}]});
  ended.store.ops = queued();
  await Sync.flush(ended.api);
  assert.equal(ended.store.link, null);
  const refill = {status: 200, body: {...PAIRED.body, backfill_days: 90}};
  for (const [stored, answer, urls] of [
    [{sentFor: UPLOAD}, refill, [WIKI + 'Month', WIKI + 'Week']],  // the same Machine: back to its first sharing, no further
    [{sentFor: 'https://other.example/'}, refill, [WIKI + 'Week']],  // another Machine: the last seven days
    [{sentFor: UPLOAD}, PAIRED, [WIKI + 'Week']],  // no refill: the last seven days
  ]) {
    const again = fake({visits, stored: {...ended.store, ...stored, link: null}, answers: [HOST, answer]});
    again.api.clock = NOW + 1000;
    assert.ok((await Sync.pair(again.api, 'sam.app.themachine.computer', 'ABCD-EFGH')).link);
    while (await Sync.read(again.api)) { /* the whole window */ }
    assert.deepEqual(again.store.ops.filter(o => o.op === 'visit').map(o => o.url).sort(), urls, JSON.stringify(stored) + JSON.stringify(answer.body));
  }
});

test('a Machine that no longer knows the browser ends the pairing and forgets the token', async () => {
  for (const status of [401, 410]) {
    const {api, store} = fake({answers: [{status}], stored: {ops: queued()}});
    await Sync.flush(api);
    assert.equal(store.link, null);
    assert.equal(store.ops.length, 0);
  }
});

test("the stream leaves only on the Machine's own count: a bare or wrong 200 keeps it", async () => {
  for (const body of [undefined, {}, {accepted: 1}, {accepted: 2, left_out: 0}, {accepted: '1', left_out: 0}]) {
    const {api, store} = fake({answers: [{status: 200, body}], stored: {ops: queued()}});
    await Sync.flush(api);
    assert.equal(store.ops.length, 1, JSON.stringify(body));
    assert.ok(store.status.wait_until > NOW);
  }
  const {api, store} = fake({answers: [{status: 200, body: {accepted: 0, left_out: 1}}], stored: {ops: queued()}});
  await Sync.flush(api);
  assert.equal(store.ops.length, 0);
});

test('errors back off, and honor Retry-After', async () => {
  let {api, sent, store} = fake({answers: ['offline'], stored: {ops: queued()}});
  await Sync.flush(api);
  assert.equal(store.status.wait_until, NOW + 60 * 1000);
  await Sync.flush(api);
  assert.equal(sent.length, 1);  // still waiting
  ({api, store} = fake({answers: [{status: 503, body: {error: 'inbox_full', retry_after: 300}}], stored: {ops: queued()}}));
  await Sync.flush(api);
  assert.equal(store.status.wait_until, NOW + 300 * 1000);
  assert.equal(store.ops.length, 1);
  assert.equal(Sync.backoff(20, 0), 60 * 60 * 1000);
});

test('404, 403, 429 and 502 keep the stream and try later (429 after its retry_after)', async () => {
  for (const [answer, wait] of [[{status: 404}, 60], [{status: 403}, 60], [{status: 502}, 60], [{status: 429, body: {retry_after: 90}}, 90]]) {
    const {api, sent, store} = fake({answers: [answer], stored: {ops: queued()}});
    await Sync.flush(api);
    assert.equal(store.ops.length, 1, String(answer.status));
    assert.equal(store.link.token, TOKEN);
    assert.equal(store.status.wait_until, NOW + wait * 1000);
    await Sync.flush(api);
    assert.equal(sent.length, 1, 'waits');
    api.clock = NOW + wait * 1000;
    await Sync.flush(api);
    assert.equal(store.ops.length, 0, 'sent later');
  }
});

test('a batch too big is halved; one the Machine can never take is set aside and holds up nothing behind it', async () => {
  const ops = queued(4);
  const {api, sent, store} = fake({answers: [{status: 413}], stored: {ops}});
  await Sync.flush(api);
  assert.deepEqual(sent.map(s => s.body.ops.length), [4, 2, 2]);
  assert.equal(store.ops.length, 0);
  const one = fake({answers: [{status: 400}], stored: {ops: ops.slice(0, 2), status: {batch: 1}}});
  await Sync.flush(one.api);
  assert.equal(one.store.ops.length, 0);
  assert.equal(one.store.quarantined, 1);
  assert.equal(one.sent.length, 2, 'the next one went');
});

test('batches stay under 256 KiB of UTF-8, removals and visits alike', async () => {
  const wide = 'é'.repeat(299);
  const ops = [...queued(100).map(q => ({...q, title: wide})),
    ...Array.from({length: 500}, (_, i) => ({id: 'r' + i, op: 'remove', url: WIKI + 'ü'.repeat(400) + i, at_ms: NOW}))];
  const {api, sent, store} = fake({stored: {ops}});
  await Sync.flush(api);
  for (const s of sent) assert.ok(Buffer.byteLength(JSON.stringify(s.body)) <= Sync.BATCH_BYTES, String(Buffer.byteLength(JSON.stringify(s.body))));
  assert.ok(sent.length > 1);
  assert.equal(store.ops.length, 0);
});

test('at most QUEUE_MAX visits wait: a read brings only what fits, drops none, and removals always stay', async () => {
  const visits = Array.from({length: Sync.QUEUE_MAX + 10}, (_, i) => visit(i, WIKI + 'P' + (i % 250), NOW - 1000 - i));
  const {api, store} = fake({visits, stored: {floor: NOW - DAY, ops: [{id: 'r', op: 'remove', url: WIKI + 'Gone', at_ms: NOW - 5}, ...queued(Sync.QUEUE_MAX / 2 - 1)]}});
  await Sync.read(api);  // under half: it reads, up to the queue's room
  assert.equal(store.ops.filter(o => o.op === 'visit').length, Sync.QUEUE_MAX);
  assert.equal(store.ops[0].id, 'r');
  assert.ok(!store.dropped);
  assert.ok(store.cursor && store.cursor.skip, 'the next read goes on from the last visit queued');
});

test('a pause stays out of every pairing after it, also for a version-1 agreement', async () => {
  const pausedAt = NOW - 2 * DAY, resumedAt = NOW - DAY;
  const visits = [visit(1, WIKI + 'Before', pausedAt - 1000), visit(2, WIKI + 'Paused', pausedAt + 1000), visit(3, WIKI + 'After', resumedAt + 1000)];
  const {api, store} = fake({visits, answers: [{status: 200, body: {}}, HOST, PAIRED], stored: {floor: NOW - 3 * DAY, lastRead: pausedAt}});
  api.clock = pausedAt;
  await Sync.setPaused(api, true);
  api.clock = resumedAt;
  await Sync.setPaused(api, false);
  api.clock = NOW;
  await Sync.unpair(api);
  assert.ok((await Sync.pair(api, 'sam.app.themachine.computer', 'ABCD-EFGH', 'Chrome')).link);
  await Sync.read(api);
  assert.deepEqual(store.ops.map(o => o.url), [WIKI + 'After']);  // nothing from the pause, nor before it
});

test('a removal goes only for an address the Machine has had: one read while paused stays here', async () => {
  const {api, store, sent} = fake({stored: {settings: {paused: true}, sent: sentOf([WIKI + 'Sent'])}});
  await Sync.noteRemoved(api, {allHistory: false, urls: [WIKI + 'Private', WIKI + 'Sent']});
  assert.deepEqual(store.ops.map(o => [o.op, o.key]), [['remove', keyOf(WIKI + 'Sent')]]);
  await Sync.flush(api);
  assert.ok(!JSON.stringify(sent).includes('Private'));
});

test('paired before the extension kept what it sent: Remove still reaches the Machine, an unsent address only as its key', async () => {
  // 0.1 kept no sent index: Recently sent says what went; any other address may have gone before that list began
  const {api, store, sent} = fake({stored: {recent: [{url: WIKI + 'Shown', title: 'Shown', at_ms: NOW - 5000}]}});
  await Sync.forget(api, WIKI + 'Shown');
  await Sync.noteRemoved(api, {allHistory: false, urls: [WIKI + 'Older']});
  await Sync.flush(api);
  const ops = sent[0].body.ops;
  assert.deepEqual(ops.map(o => o.op), ['remove', 'remove']);
  assert.equal(ops[0].key, keyOf(WIKI + 'Shown'));
  assert.ok(!JSON.stringify(sent).includes('Older') && !JSON.stringify(sent).includes('Shown'));
  assert.deepEqual(Object.keys(ops[1]).sort(), ['at_ms', 'del', 'id', 'key', 'op']);
  assert.equal(ops[1].key, keyOf(WIKI + 'Older'));  // the Machine's url_key
  assert.equal(store.sentAll, false);  // stays so after the first send
  // Paired again: this Machine has had nothing, and nothing unsent goes
  store.sent = {};
  store.sentAll = true;
  await Sync.noteRemoved(api, {allHistory: false, urls: [WIKI + 'Never']});
  assert.deepEqual(store.ops, []);
});

test('Disconnect or Withdraw pressed: nothing more is read or sent, also what a read or batch had started', async () => {
  let halt = false;
  const {api, store, sent} = fake({visits: [visit(1, WIKI + 'A', NOW - 5000)], stored: {floor: NOW - DAY, sent: {}, sentAll: true}});
  api.halted = () => halt;
  const search = api.history.search;
  api.history.search = async args => { halt = true; return search(args); };  // pressed while Chrome reads
  assert.equal(await Sync.read(api), 0);
  assert.equal((store.ops || []).length, 0);
  halt = false;
  api.history.search = search;
  await Sync.read(api);
  halt = true;
  await Sync.flush(api);
  assert.equal(sent.length, 0);
  assert.equal(store.ops.length, 1);  // stays here: Withdraw's own step decides what happens to it
  // Chrome is asked nothing more once it's pressed: no visits of the pages a search gave, no second search
  const asked = [];
  const visits = api.history.getVisits;
  api.history.getVisits = async args => { asked.push(args.url); return visits(args); };
  halt = false;
  store.cursor = null;
  store.lastRead = 0;
  store.seen = {};
  api.history.search = async args => { const found = await search(args); halt = true; return found; };
  assert.equal(await Sync.read(api), 0);
  assert.deepEqual(asked, []);
});

test('a batch counts as sent before it goes: an answer lost on the way still lets its visits be removed', async () => {
  const {api, store, sent} = fake({visits: [visit(1, WIKI + 'A', NOW - 5000)], stored: {floor: NOW - DAY, sent: {}, sentAll: true}, answers: ['offline']});
  await Sync.read(api);
  await Sync.flush(api);
  assert.equal(sent.length, 1);
  assert.ok(store.sent[keyOf(WIKI + 'A')], 'kept before the request');
  await Sync.noteRemoved(api, {allHistory: false, urls: [WIKI + 'A']});
  assert.deepEqual(store.ops.map(o => [o.op, o.key]), [['remove', keyOf(WIKI + 'A')]]);
  // pressed while the batch was being kept: nothing goes
  const later = fake({visits: [visit(2, WIKI + 'B', NOW - 4000)], stored: {floor: NOW - DAY, sent: {}, sentAll: true}});
  await Sync.read(later.api);
  let halt = false;
  const set = later.api.storage.set;
  later.api.storage.set = async values => { if (values.sent) halt = true; return set(values); };
  later.api.halted = () => halt;
  await Sync.flush(later.api);
  assert.equal(later.sent.length, 0);
});

test('a long catch-up skips no visit: each read takes what fits and goes on from the last one queued', async () => {
  // 100 pages visited 21 times each during a gap, all over eight days ago (seen forgets those)
  const visits = [];
  for (let page = 0; page < 100; page++) for (let n = 0; n < 21; n++) visits.push(visit(page * 100 + n, WIKI + 'Gap' + page, NOW - 9 * DAY - page * 60000 - n));
  const {api, store, sent} = fake({visits, stored: {floor: NOW - 20 * DAY, lastRead: NOW - 10 * DAY, reconciled: NOW}});
  for (let round = 0; round < 20 && (round === 0 || store.cursor); round++) {
    await Sync.read(api);
    await Sync.flush(api);
  }
  const went = sent.flatMap(s => s.body.ops.filter(o => o.op === 'visit').map(o => o.at_ms + ' ' + o.url));
  assert.equal(new Set(went).size, 2100);
  assert.equal(went.length, 2100, 'none twice');
  assert.ok(!store.dropped);
});

test('a long catch-up of pages visited all through it sends each visit once', async () => {
  // 707 pages, each visited three times spread over a 30-day gap: their visits stay known until the catch-up is done
  const visits = [];
  for (let page = 0; page < 707; page++) for (let n = 0; n < 3; n++) visits.push(visit(page * 10 + n, WIKI + 'Long' + page, NOW - 2 * DAY - (page * 3 + n) * 20 * 60000));
  const {api, store, sent} = fake({visits, stored: {floor: NOW - 40 * DAY, lastRead: NOW - 35 * DAY, reconciled: NOW}});
  for (let round = 0; round < 40 && (round === 0 || store.cursor); round++) {
    await Sync.read(api);
    await Sync.flush(api);
  }
  const went = sent.flatMap(s => s.body.ops.filter(o => o.op === 'visit').map(o => o.at_ms + ' ' + o.url));
  assert.equal(new Set(went).size, 2121);
  assert.equal(went.length, 2121, 'none twice');
});

test('a yes or no to browsing reaches the Machine at once, where browsing exists', async () => {
  const {api, store, sent} = fake({stored: {status: {last_sent: NOW - 60000}}});
  await Sync.flush(api);
  assert.deepEqual(sent.map(s => s.body.control), [false]);  // version 1: history only
  store.consent = {at: NOW, version: 2};
  await Sync.flush(api);
  assert.equal(sent.length, 1, 'no browsing here (Firefox): nothing new to say');
  api.control = true;
  await Sync.flush(api);
  await Sync.flush(api);
  assert.deepEqual(sent.map(s => [s.body.control, s.body.ops.length]), [[false, 0], [true, 0]]);
});

test('an hourly empty batch says the browser is still there', async () => {
  const {api, sent} = fake({stored: {status: {last_sent: NOW - 2 * 3600 * 1000}}});
  await Sync.flush(api);
  assert.equal(sent.length, 1);
  assert.deepEqual(sent[0].body.ops, []);
  await Sync.flush(api);
  assert.equal(sent.length, 1);
});

test('pairing: the address and code are checked, the upload host asked first, and the token comes back once', async () => {
  const {api, store, sent} = fake({stored: {link: null}, answers: [HOST, PAIRED]});
  assert.deepEqual(await Sync.pair(api, 'localhost', 'ABCD-EFGH'), {error: 'address'});
  assert.deepEqual(await Sync.pair(api, 'sam.app.themachine.computer', '12'), {error: 'code'});
  const done = await Sync.pair(api, 'Sam.App.TheMachine.Computer', 'abcd-efgh', 'Chrome on Linux');
  assert.equal(done.link.token, TOKEN);
  assert.deepEqual([sent[0].url, sent[0].method, sent[0].credentials, sent[0].redirect],
    ['https://sam.app.themachine.computer/_machine/upload-host', 'GET', 'include', 'error']);
  assert.equal(sent[1].url, 'https://sam.app.themachine.computer/api/browser/pair');
  assert.equal(sent[1].redirect, 'error');
  assert.deepEqual(sent[1].body, {code: 'ABCDEFGH', label: 'Chrome on Linux', control: false});  // history only: consent version 1
  assert.equal(store.link.machine, 'https://sam.app.themachine.computer/');
  assert.equal(store.link.upload, UPLOAD);
  assert.equal(store.floor, NOW - 7 * DAY);
});

test('the upload host: a hosted Machine pairs only with another host of its own; anything else stops before the code is used', async () => {
  for (const [answer, error] of [[{status: 404}, 'machine'], [{status: 200, body: {host: 'sam.app.themachine.computer'}}, 'machine'],
    [{status: 200, body: {host: 'evil.example.com'}}, 'machine'], [{status: 200, body: {host: 'a.b.app.themachine.computer'}}, 'machine'],
    [{status: 200, body: {}}, 'machine'], [{status: 403}, 'signed_out'], ['offline', 'offline'], [{status: 502}, 'machine']]) {
    const {api, store, sent} = fake({stored: {link: null}, answers: [answer, PAIRED]});
    assert.deepEqual(await Sync.pair(api, 'sam.app.themachine.computer', 'ABCD-EFGH'), {error}, JSON.stringify(answer));
    assert.equal(sent.length, 1, 'the code stays unused');
    assert.equal(store.link, null);
  }
  const {api, store, sent} = fake({stored: {link: null}, answers: [PAIRED]});  // a Machine of their own: no gate to ask
  await Sync.pair(api, 'desk.tail1234.ts.net:8443/assistant', 'ABCD-EFGH');
  assert.equal(sent[0].url, 'https://desk.tail1234.ts.net:8443/assistant/api/browser/pair');
  assert.equal(store.link.upload, 'https://desk.tail1234.ts.net:8443/assistant/');
});

test('another Machine needs Disconnect first; pairing needs the agreement', async () => {
  let {api, sent} = fake({answers: [HOST, PAIRED]});
  assert.deepEqual(await Sync.pair(api, 'other.app.themachine.computer', 'ABCD-EFGH'), {error: 'paired'});
  assert.equal(sent.length, 0);
  ({api, sent} = fake({stored: {link: null, consent: null}}));
  assert.deepEqual(await Sync.pair(api, 'sam.app.themachine.computer', 'ABCD-EFGH'), {error: 'consent'});
  assert.equal(sent.length, 0);
});

test('uploads go to the stored upload host, never the name host, with one token, no cookies and no redirects', async () => {
  const {api, sent, store} = fake({stored: {ops: queued()}, answers: [{status: 200, body: {accepted: 1, left_out: 0}}, {status: 200, body: {accepted: 0, left_out: 0}}]});
  await Sync.flush(api);
  assert.equal(await Sync.unpair(api), true);
  assert.equal(sent.length, 2);
  for (const s of sent) {
    assert.equal(s.url, UPLOAD + 'api/browser/history');
    assert.ok(!s.url.startsWith(LINK.machine));
    assert.deepEqual([s.credentials, s.redirect], ['omit', 'error']);
    assert.deepEqual(Object.keys(s.headers).filter(h => h.toLowerCase() === 'x-browser-token'), ['X-Browser-Token']);
  }
  assert.equal(sent[1].body.end, true);
  assert.deepEqual(store.revokes, {});
});

test('a Disconnect offline forgets the pairing here and keeps telling the Machine, with its removals, until it lands', async () => {
  const ops = [...queued(), {id: 'r1', op: 'remove', url: WIKI + 'Gone', at_ms: NOW - 1}];
  const {api, sent, store} = fake({stored: {ops}, answers: ['offline', {status: 502}, {status: 200, body: {accepted: 1, left_out: 0, removed: ['r1']}}]});
  assert.equal(await Sync.unpair(api), false);
  assert.equal(store.link, null);
  assert.equal(store.ops.length, 0);
  const revoke = store.revokes[LINK.device];
  assert.deepEqual([revoke.upload, revoke.host, revoke.ops.map(o => o.id)], [UPLOAD, 'sam.app.themachine.computer', ['r1']]);
  assert.equal(await Sync.retryRevoke(api), false);
  assert.equal(await Sync.retryRevoke(api), true);
  assert.deepEqual(store.revokes, {});
  assert.equal(sent.length, 4);
  assert.ok(sent.every(s => s.url === UPLOAD + 'api/browser/history'));
  assert.ok(sent.slice(0, 3).every(s => !s.body.end && s.body.ops[0].id === 'r1'), 'the removals first');
  assert.deepEqual(sent[3].body, {ops: [], end: true}, 'then an empty end');
});

for (const supportsSites of [false, true]) {
  test(`Disconnect after an exclusion retries offline and server errors before reaching a Machine ${supportsSites ? 'with' : 'without'} site removal`, async () => {
    const answers = ['offline', {status: 503}];
    const {api, sent, store} = fake({answers});
    await Sync.exclude(api, 'example.org');
    const [site] = store.ops;
    const host = new URL(LINK.machine).hostname;
    assert.equal(await Sync.unpair(api), false);
    assert.equal(await Sync.retryRevoke(api), false);
    assert.deepEqual(store.revokes[LINK.device].ops, [site]);
    assert.deepEqual(store.missed || {}, {});
    assert.deepEqual(sent.map(s => s.body.ops), [[site], [site]]);

    const answered = supportsSites ? counted({ops: [site]}) : {status: 200, body: {accepted: 0, left_out: 1, removed: []}};
    answers.push(answered, 'offline');
    assert.equal(await Sync.retryRevoke(api), false, 'the Machine answered the removal but the ending was interrupted');
    assert.deepEqual(store.revokes[LINK.device].ops, []);
    assert.deepEqual(store.missed || {}, supportsSites ? {} : {[host]: 'site'});
    await Sync.clearMissed(api);
    assert.equal(await Sync.retryRevoke(api), true);
    assert.deepEqual(store.revokes, {});
    assert.deepEqual(store.missed, {}, 'retrying the ending does not show the dismissed warning again');
    assert.deepEqual(sent.slice(2).map(s => s.body.ops), [[site], [], []]);
    assert.deepEqual(sent.slice(3).map(s => s.body), Array(2).fill({ops: [], end: true}));
  });
}

test('a Disconnect with more removals than one batch takes sends them in batches, keeps what was counted, then ends', async () => {
  const ops = Array.from({length: 1200}, (_, i) => ({id: 'r' + i, op: 'remove', url: WIKI + 'Gone' + i, at_ms: NOW - 1}));
  const {api, sent, store} = fake({stored: {ops}});
  const fetch = api.fetch;  // the Machine counts five batches, then is unreachable once
  let calls = 0;
  api.fetch = (url, init) => (++calls === 6 ? Promise.reject(new TypeError('Failed to fetch')) : fetch(url, init));
  assert.equal(await Sync.unpair(api), false);
  assert.equal(store.revokes[LINK.device].ops.length, 1200 - 5 * Sync.BATCH_MAX, 'progress kept');
  assert.equal(await Sync.retryRevoke(api), true);
  assert.deepEqual(store.revokes, {});
  const removals = sent.filter(s => !s.body.end);
  assert.ok(removals.every(s => s.body.ops.length <= Sync.BATCH_MAX && Buffer.byteLength(JSON.stringify(s.body)) <= Sync.BATCH_BYTES));
  assert.equal(new Set(removals.flatMap(s => s.body.ops.map(o => o.id))).size, 1200);
  assert.deepEqual(sent[sent.length - 1].body, {ops: [], end: true});
});

test('two Disconnects still to land are both kept, each told once it can be', async () => {
  const other = {machine: 'https://desk.tail1234.ts.net:8443/', upload: 'https://desk.tail1234.ts.net:8443/', device: 'br_1111111111111111', token: 'tmbr1_' + 'B'.repeat(43)};
  const {api, store, sent} = fake({answers: ['offline', 'offline', 'offline']});
  assert.equal(await Sync.unpair(api), false);
  store.link = other;
  assert.equal(await Sync.unpair(api), false);
  assert.deepEqual(Object.keys(store.revokes).sort(), [LINK.device, other.device]);
  assert.equal(await Sync.retryRevoke(api), true);  // both land now (the fake counts them)
  assert.deepEqual(store.revokes, {});
  assert.deepEqual(new Set(sent.slice(3).map(s => s.headers['X-Browser-Token'])), new Set([TOKEN, other.token]));
});

test('address permissions nothing needs any more are given back', () => {
  const own = {...LINK, machine: 'https://desk.tail1234.ts.net:8443/assistant/', upload: 'https://desk.tail1234.ts.net:8443/assistant/'};
  const state = {link: own, revokes: {br_2: {upload: 'https://old.example.net/'}}};
  const granted = ['https://desk.tail1234.ts.net:8443/*', 'https://old.example.net/*', 'https://gone.example.net/*', 'https://*.app.themachine.computer/*'];
  assert.deepEqual(Sync.releasable(granted, state), ['https://gone.example.net/*']);
  assert.deepEqual(Sync.releasable(granted, {link: null, revokes: {}}), granted.slice(0, 3));
});

// The scripts as an extension page loads them (no module), at a Firefox or a Chrome extension address
function inBrowser(protocol) {
  const ctx = {location: {protocol}, URL, TextEncoder, console};
  ctx.self = ctx;
  for (const f of ['sanitize.js', 'address.js', 'sync.js']) vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', f), 'utf8'), ctx);
  return ctx.Sync;
}

// Firefox takes no port in a match pattern: a Machine on :8443 is asked for, kept and given back as its host's
test('Firefox: an address permission is its host\'s, without the port; Chrome keeps the port', () => {
  const firefox = inBrowser('moz-extension:'), chrome = inBrowser('chrome-extension:');
  const origin = firefox.machineAddress('my.themachine.computer:8443/assistant').origin;
  assert.equal(firefox.originPattern(origin), 'https://my.themachine.computer/*');
  assert.equal(chrome.originPattern(origin), 'https://my.themachine.computer:8443/*');
  assert.equal(firefox.originPattern('https://desk.example.net'), 'https://desk.example.net/*');
  assert.equal(chrome.originPattern('https://desk.example.net'), 'https://desk.example.net/*');
  assert.equal(firefox.originPattern('not a url'), null);
  // Paired on :8443 with an ending still to tell on 443 of the same host: either keeps the grant, the last one gives it back
  const own = 'https://my.themachine.computer:8443/assistant/';
  const both = {link: {...LINK, machine: own, upload: own}, revokes: {br_2: {upload: 'https://my.themachine.computer/'}}};
  const granted = ['https://my.themachine.computer/*', 'https://gone.example.net/*', 'https://*.app.themachine.computer/*'];
  assert.deepEqual([...firefox.neededOrigins(both)], ['https://my.themachine.computer/*']);
  assert.deepEqual(firefox.releasable(granted, both), ['https://gone.example.net/*']);
  assert.deepEqual(firefox.releasable(granted, {link: both.link, revokes: {}}), ['https://gone.example.net/*']);
  assert.deepEqual(firefox.releasable(granted, {link: null, revokes: both.revokes}), ['https://gone.example.net/*']);
  assert.deepEqual(firefox.releasable(granted, {link: null, revokes: {}}), granted.slice(0, 2));
  // Chrome: the :8443 grant is its own, as before
  assert.deepEqual(chrome.releasable(['https://my.themachine.computer:8443/*', ...granted], {link: both.link, revokes: {}}), granted.slice(0, 2));
  // The port check stays in code: only 443 and 8443
  assert.equal(firefox.machineAddress('my.themachine.computer:8080'), null);
});

test('a Machine address: hosted, or their own https on 443 or 8443', () => {
  assert.equal(Sync.machineAddress('desk.tail1234.ts.net:8443/assistant').url, 'https://desk.tail1234.ts.net:8443/assistant/');
  assert.equal(Sync.machineAddress('sam.app.themachine.computer').hosted, true);
  for (const bad of ['http://desk.example.com', 'https://desk.example.com:8080', 'https://192.168.1.2', 'app.themachine.computer',
    'https://a.b.app.themachine.computer', 'javascript:alert(1)', 'localhost', 'themachine.computer', 'https://www.themachine.computer/',
    'https://app.themachine.computer/assistant/', 'https://-x.app.themachine.computer', 'sam.app.themachine.computer:8443',
    'my.themachine.computer:8080', 'http://my.themachine.computer']) {
    assert.equal(Sync.machineAddress(bad), null, bad);
  }
});

// Deeper under themachine.computer only a hosted dashboard is a Machine's: <name>.mcp.themachine.computer ends TLS on
// that tenant's own Machine, so a look-alike there would get the pairing code and the history. Right under it, the
// names the cloud serves itself are no Machine's.
const TENANT_OR_CLOUD = ['https://sam.mcp.themachine.computer/', 'Sam.MCP.TheMachine.Computer:8443/assistant',
  'https://x.mcp.themachine.computer/', 'https://my.mcp.themachine.computer/', 'https://a.b.mcp.themachine.computer/',
  'https://mcp.themachine.computer/', 'https://app.themachine.computer/', 'https://www.themachine.computer/',
  'https://api.themachine.computer/', 'https://network.themachine.computer/', 'https://network2.themachine.computer/',
  'https://relay.themachine.computer/', 'https://mail.themachine.computer/', 'https://themachine.computer/',
  'https://a.b.themachine.computer/', 'https://my.x.themachine.computer/', 'https://sam.mcp.themachine.computer./',
  'https://my.themachine.computer./', 'https://a.b.app.themachine.computer/'];

test('under themachine.computer: a hosted dashboard, or a self-hosted name right under it that is not the cloud\'s', () => {
  for (const bad of TENANT_OR_CLOUD) assert.equal(Sync.machineAddress(bad), null, bad);
  assert.deepEqual(Sync.machineAddress('https://sam.app.themachine.computer/'),
    {url: 'https://sam.app.themachine.computer/', origin: 'https://sam.app.themachine.computer', host: 'sam.app.themachine.computer', hosted: true});
  assert.deepEqual(Sync.machineAddress('https://my.themachine.computer/'),
    {url: 'https://my.themachine.computer/', origin: 'https://my.themachine.computer', host: 'my.themachine.computer', hosted: false});
  assert.equal(Sync.machineAddress('My.TheMachine.Computer:8443/assistant').url, 'https://my.themachine.computer:8443/assistant/');
  assert.equal(Sync.machineAddress('https://themachine.computer.example.net/').host, 'themachine.computer.example.net');
});

test('pairing with a self-hosted Machine right under themachine.computer: its own address, no gate', async () => {
  const {api, store, sent} = fake({stored: {link: null}, answers: [PAIRED]});
  const done = await Sync.pair(api, 'https://my.themachine.computer/', 'ABCD-EFGH', 'Chrome on Linux');
  assert.equal(done.link.token, TOKEN);
  assert.deepEqual(sent.map(s => s.url), ['https://my.themachine.computer/api/browser/pair']);
  assert.deepEqual([store.link.machine, store.link.upload], ['https://my.themachine.computer/', 'https://my.themachine.computer/']);
  assert.equal(Sync.paired(store), true);
});

test('pairing is refused at a tenant-controlled address: no code goes there', async () => {
  for (const bad of TENANT_OR_CLOUD) {
    const {api, store, sent} = fake({stored: {link: null}, answers: [PAIRED]});
    assert.deepEqual(await Sync.pair(api, bad, 'ABCD-EFGH', 'Chrome on Linux'), {error: 'address'}, bad);
    assert.deepEqual([sent, store.link], [[], null]);
  }
});

test('a pairing made before to an address refused now ends on the next sync, and nothing goes there again', async () => {
  for (const machine of ['https://sam.mcp.themachine.computer/', 'https://network.themachine.computer/']) {
    const link = {...LINK, machine, upload: machine};
    const {api, store, sent} = fake({stored: {link, ops: queued(3), recent: [{url: WIKI, title: '', at_ms: NOW}]}});
    const status = await Sync.flush(api);
    assert.deepEqual([sent, store.link, store.ops, store.recent], [[], null, [], []], machine);
    assert.equal(status.ended, 'address');
    assert.equal(Sync.paired(store), false);
  }
  // A hosted dashboard whose upload host is a tenant's: the same
  const {api, store, sent} = fake({stored: {link: {...LINK, upload: 'https://m-4f2a9c.mcp.themachine.computer/'}, ops: queued()}});
  await Sync.flush(api);
  assert.deepEqual([sent, store.link], [[], null]);
  // An ending still to tell such an address is dropped, never sent; one to an allowed address still goes
  const ended = fake({stored: {link: null, revokes: {
    br_1: {upload: 'https://sam.mcp.themachine.computer/', token: TOKEN, ops: []},
    br_2: {upload: 'https://desk.example.net/', token: TOKEN, ops: []}}}});
  assert.equal(await Sync.retryRevoke(ended.api), true);
  assert.deepEqual(ended.sent.map(s => s.url), ['https://desk.example.net/api/browser/history']);
});

test('pairing with a Machine of their own: no gate, its own address for the code and the uploads', async () => {
  const {api, store, sent} = fake({stored: {link: null}, answers: [PAIRED]});
  const done = await Sync.pair(api, 'https://desk.example.net/', 'ABCD-EFGH', 'Chrome on Linux');
  assert.equal(done.link.token, TOKEN);
  assert.deepEqual(sent.map(s => [s.url, s.method, s.redirect]), [['https://desk.example.net/api/browser/pair', 'POST', 'error']]);
  assert.equal(store.link.machine, 'https://desk.example.net/');
  assert.equal(store.link.upload, 'https://desk.example.net/');
  // Its address permission is kept while paired, and given back once nothing needs it
  const granted = ['https://desk.example.net/*', 'https://*.app.themachine.computer/*'];
  const paired = {link: store.link, revokes: {}};
  assert.deepEqual(Sync.neededOrigins(paired), ['https://desk.example.net/*']);
  assert.deepEqual(Sync.releasable(granted, paired), []);
  assert.deepEqual(Sync.releasable(granted, {link: null, revokes: {}}), ['https://desk.example.net/*']);
  // Uploads go there, with the token and no cookies
  api.clock = NOW + 1000;
  await Sync.flush(api);
  const upload = sent[sent.length - 1];
  assert.deepEqual([upload.url, upload.credentials, upload.redirect, upload.headers['X-Browser-Token']],
    ['https://desk.example.net/api/browser/history', 'omit', 'error', TOKEN]);
});

test("the browser's name on the Machine's card", () => {
  assert.equal(Sync.browserLabel('Mozilla/5.0 (X11; Linux x86_64) Chrome/131.0 Safari/537.36', []), 'Chrome on Linux');
  assert.equal(Sync.browserLabel('Mozilla/5.0 (Windows NT 10.0) Chrome/131.0 Edg/131.0', []), 'Edge on Windows');
  assert.equal(Sync.browserLabel('Mozilla/5.0 (Macintosh; Intel Mac OS X 14.0; rv:133.0) Gecko/20100101 Firefox/133.0'), 'Firefox on Mac');
});

test('after an update, removals an earlier version queued go by their key alone, with their ids and times: once', async () => {
  const old = [{id: 'r1', op: 'remove', url: WIKI + 'Secret?token=abc', at_ms: NOW - 9}, ...queued(1), {id: 'r2', op: 'remove', url: WIKI + 'Other', at_ms: NOW - 8}];
  const revokes = {br_00000000000000aa: {host: 'old.app.themachine.computer', token: TOKEN, upload: UPLOAD, ops: [{id: 'r3', op: 'remove', url: WIKI + 'Third', at_ms: NOW - 7}]}};
  const {api, store, sent} = fake({stored: {ops: old, revokes, recent: [{url: WIKI + 'Shown', at_ms: NOW - 50}]}});
  await Sync.migrate(api);
  assert.deepEqual(store.ops[0], {id: 'r1', op: 'remove', key: keyOf(WIKI + 'Secret?token=abc'), del: keyOf(WIKI + 'Secret?token=abc'), at_ms: NOW - 9});
  assert.deepEqual(store.ops[2], {id: 'r2', op: 'remove', key: keyOf(WIKI + 'Other'), del: keyOf(WIKI + 'Other'), at_ms: NOW - 8});
  assert.equal(store.ops[1].op, 'visit');
  assert.deepEqual(store.revokes.br_00000000000000aa.ops, [{id: 'r3', op: 'remove', key: keyOf(WIKI + 'Third'), del: keyOf(WIKI + 'Third'), at_ms: NOW - 7}]);
  assert.deepEqual(store.sent, {[keyOf(WIKI + 'Shown')]: NOW - 50});
  assert.equal(store.sentAll, false);
  // once: what changes after is this version's own
  store.ops.push({id: 'r9', op: 'remove', url: WIKI + 'Later', at_ms: NOW});
  await Sync.migrate(api);
  assert.equal(store.ops[3].url, WIKI + 'Later');
  // and a removal with an address never leaves with it, whatever is stored
  await Sync.flush(api);
  assert.ok(!JSON.stringify(sent).includes('Secret') && !JSON.stringify(sent).includes('Later'), JSON.stringify(sent));
  for (const o of sent[0].body.ops.filter(o => o.op === 'remove')) assert.deepEqual(Object.keys(o).sort(), ['at_ms', 'del', 'id', 'key', 'op']);
});

test('after an update, a long search an earlier cleaner cut before a space is removed by the key the Machine stored', async () => {
  // v1 cut 60 × "word " + "end" before the last space and kept it ("…+word+"); the Machine stored it without
  const search = 'https://www.google.com/search?q=' + 'word+'.repeat(60) + 'end';
  const stored = Sanitize.clean(search, {}).url;
  assert.ok(!stored.endsWith('+'));
  const v1 = stored + '+';
  const revokes = {br_00000000000000aa: {host: 'old.app.themachine.computer', token: TOKEN, upload: UPLOAD, ops: [{id: 'r2', op: 'remove', url: v1, at_ms: NOW - 7}]}};
  const {api, store} = fake({stored: {ops: [{id: 'r1', op: 'remove', url: v1, at_ms: NOW - 9}], revokes, recent: [{url: v1, at_ms: NOW - 50}]}});
  await Sync.migrate(api);
  assert.equal(store.ops[0].key, keyOf(stored));
  assert.equal(store.revokes.br_00000000000000aa.ops[0].key, keyOf(stored));
  assert.deepEqual(store.sent, {[keyOf(stored)]: NOW - 50});
});

test('a flush migrates first: an update with removals waiting sends no address', async () => {
  const {api, sent} = fake({stored: {ops: [{id: 'r1', op: 'remove', url: WIKI + 'Gone', at_ms: NOW - 9}]}});
  await Sync.flush(api);
  assert.deepEqual(sent[0].body.ops, [{id: 'r1', op: 'remove', key: keyOf(WIKI + 'Gone'), del: keyOf(WIKI + 'Gone'), at_ms: NOW - 9}]);
});

test('after an update, visits an earlier version queued are cleaned again before they go: a key never leaves', async () => {
  const keyed = 'https://files.example/get/Zx3-Qp9_Lm2Kd7-Rt4_Vb8w/report.pdf';  // kept whole by the cleaner before
  const ops = [
    {id: 'v1', op: 'visit', url: keyed, title: 'Quarterly report', at_ms: NOW - 9, transition: 'link', synced: false},
    {id: 'v2', op: 'visit', url: 'https://www.google.com/search?q=Zx3-Qp9_Lm2Kd7-Rt4_Vb8w', title: '', at_ms: NOW - 8, transition: 'link', synced: false},
    {id: 'v3', op: 'visit', url: WIKI + 'Hiking', title: 'Hiking', at_ms: NOW - 7, transition: 'link', synced: false},
  ];
  const {api, sent, store} = fake({stored: {ops}});
  assert.deepEqual(Sync.pack({ops, settings: {exclusions: []}, link: LINK}, 10).ops.map(o => o.url),
    ['https://files.example/get', WIKI + 'Hiking']);
  await Sync.flush(api);
  assert.deepEqual(sent[0].body.ops.map(o => [o.id, o.url, o.title]),
    [['v1', 'https://files.example/get', 'Quarterly report'], ['v3', WIKI + 'Hiking', 'Hiking']]);
  assert.ok(!JSON.stringify(sent).includes('Zx3'));
  assert.ok(!JSON.stringify(store.ops || []).includes('Zx3'));  // the search with the key never goes: gone from the queue
});

test('Share browser history off between packing and sending: its visits stay here, its removals go', async () => {
  const {api, sent} = fake({stored: {ops: [...queued(2), {id: 'r1', op: 'remove', key: keyOf(WIKI + 'Gone'), at_ms: NOW - 1}], sent: {}, sentAll: true}});
  let calls = 0;
  api.sharing = async () => ++calls === 1;  // on while it packed, off at dispatch
  await Sync.flush(api);
  assert.ok(sent.every(s => s.body.ops.every(o => o.op !== 'visit')), JSON.stringify(sent.map(s => s.body.ops)));
});

test('uploads with visits say so, for history off to abort only them', async () => {
  const {api} = fake({stored: {ops: queued(1)}});
  const inits = [];
  const fetch = api.fetch;
  api.fetch = (url, init) => { inits.push(init); return fetch(url, init); };
  await Sync.flush(api);
  assert.equal(inits[0].visits, true);
});

const CONTROL = 'tmbr1_' + 'C'.repeat(43);

test('browsing gets its own key at pairing, never the history token', async () => {
  const {api, store} = fake({stored: {link: null, consent: {at: NOW, version: 2}}, answers: [HOST, {status: 200, body: {...PAIRED.body, control: CONTROL}}]});
  api.control = true;
  await Sync.pair(api, 'sam.app.themachine.computer', 'ABCD-EFGH');
  assert.equal(store.link.control, CONTROL);
  const same = fake({stored: {link: null, consent: {at: NOW, version: 2}}, answers: [HOST, {status: 200, body: {...PAIRED.body, control: TOKEN}}]});
  same.api.control = true;
  await Sync.pair(same.api, 'sam.app.themachine.computer', 'ABCD-EFGH');
  assert.equal(same.store.link.control, null);
});

test('browsing turned on after pairing for history: a new code and the token give its own key', async () => {
  const {api, store, sent} = fake({stored: {consent: {at: NOW, version: 2}},
    answers: [{status: 200, body: {id: LINK.device, control: CONTROL}}]});
  api.control = true;
  assert.deepEqual(await Sync.allowControl(api, '12'), {error: 'code'});
  const done = await Sync.allowControl(api, 'abcd-efgh');
  assert.equal(done.link.control, CONTROL);
  assert.equal(store.link.token, TOKEN);
  assert.equal(sent[0].url, LINK.machine + 'api/browser/pair');
  assert.deepEqual(sent[0].body, {code: 'ABCDEFGH', control: true, token: TOKEN});
  // without the agreement to browsing, nothing is asked
  const v1 = fake({});
  v1.api.control = true;
  assert.deepEqual(await Sync.allowControl(v1.api, 'ABCD-EFGH'), {error: 'consent'});
  assert.equal(v1.sent.length, 0);
});

test('a Machine from before key removals: they wait here, left_out is never taken for done, and the settings say so', async () => {
  const removal = {id: 'r1', op: 'remove', key: keyOf(WIKI + 'Gone'), at_ms: NOW - 9};
  const {api, store, sent} = fake({stored: {ops: [...queued(1), removal], status: {keys: undefined}}});
  const fetch = api.fetch;
  let machine = before;
  api.fetch = async (url, init) => { const body = JSON.parse(init.body); await fetch(url, init); const a = machine(body); return {status: a.status, json: async () => a.body, headers: {get: () => null}}; };
  await Sync.flush(api);
  assert.ok(sent.every(s => s.body.ops.every(o => o.op !== 'remove')), 'no removal to a Machine that would drop it');
  assert.equal(store.status.keys, false);
  assert.deepEqual(store.ops.map(o => o.id), ['r1'], 'the visit went, the removal waits');
  // even if one went and it said left_out: still waiting
  store.status = {keys: true};
  await Sync.flush(api);
  assert.deepEqual(store.ops.map(o => o.id), ['r1']);
  assert.equal(store.status.keys, false);
  // updated: the next batch takes it
  machine = counted;
  store.status = {last_sent: NOW - 2 * 3600 * 1000, keys: false};
  await Sync.flush(api);
  assert.deepEqual(store.ops, []);
  assert.equal(store.status.keys, true);
});

test('a Disconnect to a Machine from before keeps its removals and the ending waiting', async () => {
  const ops = [{id: 'r1', op: 'remove', key: keyOf(WIKI + 'Gone'), at_ms: NOW - 1}];
  const {api, store, sent} = fake({stored: {ops, status: {keys: undefined}}, answers: [{status: 200, body: {accepted: 0, left_out: 0}}]});
  assert.equal(await Sync.unpair(api), false);
  assert.deepEqual(sent.map(s => s.body), [{ops: []}], 'asked, never the removal, never the end');
  assert.equal(store.revokes[LINK.device].keys, false);
  assert.deepEqual(store.revokes[LINK.device].ops.map(o => o.id), ['r1']);
});

test('every send and history read carries its mark for the dispatch check', async () => {
  const marks = [];
  const {api} = fake({visits: [visit(1, WIKI + 'A', NOW - 1000)], stored: {floor: NOW - DAY, ops: queued(1)}});
  api.mark = () => ({pairing: 7, history: 3});
  const {search, getVisits} = api.history;
  api.history.search = (q, mark) => { marks.push(['search', mark]); return search(q); };
  api.history.getVisits = (d, mark) => { marks.push(['visits', mark]); return getVisits(d); };
  const fetch = api.fetch;
  api.fetch = (url, init) => { marks.push(['fetch', init.mark]); return fetch(url, init); };
  await Sync.read(api);
  await Sync.flush(api);
  assert.ok(marks.length >= 3);
  for (const [what, mark] of marks) assert.deepEqual(mark, {pairing: 7, history: 3}, what);
});

test('pairing with the same Machine again keeps what it was sent: a visit older than the backfill can still be removed', async () => {
  const old = WIKI + 'Old';
  const {api, store} = fake({visits: [visit(1, old, NOW - 10 * DAY)], stored: {floor: NOW - 30 * DAY, lastRead: 0},
    answers: [{status: 200, body: {accepted: 1, left_out: 0, removed: []}}]});
  // sent ten days ago, as this Machine's (its upload address: its own, whatever its dashboard is named)
  store.link.machine = 'https://sam.app.themachine.computer/';
  store.sentFor = 'https://m-4f2a9c.app.themachine.computer/';
  store.sent = sentOf([old]);
  await Sync.unpair(api);
  // paired again under a renamed dashboard: the same Machine, its index with it
  const {api: again, store: kept} = fake({stored: {...store, link: null}, answers: [HOST, PAIRED]});
  again.clock = NOW + 1000;
  await Sync.pair(again, 'samuel.app.themachine.computer', 'ABCD-EFGH');
  assert.ok(kept.sent[keyOf(old)], 'kept across Disconnect, a rename and pairing again');
  await Sync.noteRemoved(again, {allHistory: false, urls: [old]});
  assert.deepEqual(kept.ops.map(o => [o.op, o.key]), [['remove', keyOf(old)]]);
  // another Machine, even under the first one's old name: none of it, and the first one's index kept for later
  await Sync.unpair(again);
  const {api: third, store: other} = fake({stored: {...kept, link: null},
    answers: [{status: 200, body: {host: 'm-77aa00.app.themachine.computer'}}, PAIRED]});
  assert.ok((await Sync.pair(third, 'sam.app.themachine.computer', 'ABCD-EFGH')).link);
  assert.deepEqual([other.sent, other.sentAll, other.sentFor], [{}, true, 'https://m-77aa00.app.themachine.computer/']);
  assert.ok(other.sentBy['https://m-4f2a9c.app.themachine.computer/'].sent[keyOf(old)]);
});

test('two Machines of their own on one host, under different paths: one’s index never goes to the other', async () => {
  const old = WIKI + 'Old';
  const pairAt = async (stored, address) => {
    const made = fake({stored: {...stored, link: null}, answers: [PAIRED]});
    const got = await Sync.pair(made.api, address, 'ABCD-EFGH');
    assert.ok(got.link, address + ' ' + JSON.stringify(got));
    return made;
  };
  const first = await pairAt({}, 'https://assistant.example/a/');
  first.store.sent = sentOf([old]);  // shared with A, older than any backfill
  await Sync.unpair(first.api);
  const other = await pairAt(first.store, 'https://assistant.example/b/');
  await Sync.noteRemoved(other.api, {allHistory: false, urls: [old]});
  assert.deepEqual(other.store.ops.filter(o => o.op === 'remove'), []);  // B never had it: nothing goes
  await Sync.unpair(other.api);
  const back = await pairAt(other.store, 'https://assistant.example/a/');
  await Sync.noteRemoved(back.api, {allHistory: false, urls: [old]});
  assert.deepEqual(back.store.ops.filter(o => o.op === 'remove').map(o => o.key), [keyOf(old)]);  // A again: it goes
});

test('an earlier version unpaired by a 401: after the update no index, its ending keeps its removals, and any Machine gets every removal', async () => {
  const shown = WIKI + 'From_b';
  // paired with B and shared, removed there (a 401: link gone, Recently sent kept); A's ending still waits, removals queued
  const ending = {host: 'sam.app.themachine.computer', token: TOKEN, upload: UPLOAD, at: NOW - 99,
    ops: [{id: 'r1', op: 'remove', url: WIKI + 'Gone_from_a', at_ms: NOW - 98}]};
  const {api, store} = fake({stored: {consent: {at: NOW - 9000}, link: null, recent: [{url: shown, at_ms: NOW - 50}], ops: [],
    revokes: {br_00000000000000aa: ending}}});
  for (const k of ['sent', 'sentAll', 'sentFor', 'sentBy', 'migrated', 'indexed']) delete store[k];
  await Sync.migrate(api);
  assert.deepEqual([store.sent, store.sentAll, store.sentFor], [{}, true, null]);
  assert.deepEqual(store.revokes.br_00000000000000aa.ops, [{id: 'r1', op: 'remove', key: keyOf(WIKI + 'Gone_from_a'), del: keyOf(WIKI + 'Gone_from_a'), at_ms: NOW - 98}]);
  // pairing with A again: which Machine had which visit was never kept, so a deletion here goes by its keys alone
  assert.equal(store.indexed, false);
  const {api: again, store: kept} = fake({stored: {...store, link: null}, answers: [HOST, PAIRED]});
  assert.ok((await Sync.pair(again, 'sam.app.themachine.computer', 'ABCD-EFGH')).link);
  await Sync.noteRemoved(again, {allHistory: false, urls: [shown]});
  assert.deepEqual(kept.ops.filter(o => o.op === 'remove').map(o => o.key), [keyOf(shown)]);
});

test('after an update from the history-only version, its index is its Machine’s: again under a new name it goes, and another may have had it too', async () => {
  const shown = WIKI + 'Clinic_results';
  // as 0.1 left it: paired, Recently sent, no index of what it sent and no record of whose
  const v1 = () => ({consent: {at: NOW - 9000}, link: {machine: 'https://sam.app.themachine.computer/', upload: UPLOAD, device: 'br_00000000000000aa', token: TOKEN},
    recent: [{url: shown, at_ms: NOW - 50}], ops: [], floor: NOW - DAY, lastRead: NOW - 60});
  // (0.1 paired with others before, keeping no index: any Machine may have had it, so it goes to each by its keys)
  for (const [name, host, reaches] of [['samuel.app.themachine.computer', 'm-4f2a9c.app.themachine.computer', true],
    ['other.app.themachine.computer', 'm-77aa00.app.themachine.computer', true]]) {
    const {api, store} = fake({stored: v1()});
    for (const k of ['sent', 'sentAll', 'sentFor', 'sentBy', 'migrated', 'indexed']) delete store[k];
    await Sync.migrate(api);
    assert.equal(store.sentFor, 'https://m-4f2a9c.app.themachine.computer/');  // in the same write as the index
    await Sync.unpair(api);
    const {api: again, store: kept} = fake({stored: {...store, link: null}, answers: [{status: 200, body: {host}}, PAIRED]});
    assert.ok((await Sync.pair(again, name, 'ABCD-EFGH')).link, name);
    await Sync.noteRemoved(again, {allHistory: false, urls: [shown]});
    assert.deepEqual(kept.ops.filter(o => o.op === 'remove').map(o => o.key), reaches ? [keyOf(shown)] : [], name);
  }
});

test('after a released 0.1.3 Disconnect and pairing again, every deletion in Chrome still reaches the Machine', async () => {
  // as 0.1.3 left it after Disconnect: agreed, not paired, its Recently sent and pairing forgotten, no index
  const {api, store} = fake({stored: {consent: {at: NOW - 9000}, link: null, recent: [], ops: [], seen: {v9: NOW - DAY}, lastRead: NOW - DAY, floor: NOW - 30 * DAY}});
  for (const k of ['sent', 'sentAll', 'sentFor', 'sentBy', 'migrated', 'indexed']) delete store[k];
  await Sync.migrate(api);
  const {api: again, store: kept, sent} = fake({stored: {...store, link: null}, answers: [HOST, PAIRED]});
  assert.ok((await Sync.pair(again, 'sam.app.themachine.computer', 'ABCD-EFGH')).link);
  assert.deepEqual([kept.sent, kept.sentAll], [{}, false], 'an empty index here is not a whole one');
  const shared = WIKI + 'Shared_under_0.1.3';  // went to this Machine before the Disconnect
  await Sync.noteRemoved(again, {allHistory: false, urls: [shared]});
  await Sync.flush(again);
  assert.deepEqual(sent.at(-1).body.ops.map(o => [o.op, o.key]), [['remove', keyOf(shared)]]);
  assert.ok(!JSON.stringify(sent).includes('Shared_under'));
  // a browser that only ever ran this version: a new Machine has had nothing, and nothing unsent goes
  const fresh = fake({stored: {consent: null, link: null}});
  for (const k of ['indexed', 'consent']) delete fresh.store[k];
  await Sync.migrate(fresh.api);
  assert.equal(fresh.store.indexed, true);
});

test('a visit queued offline by an earlier version and deleted in Chrome after the update never goes, and the removal goes first', async () => {
  // v1 kept the address whole (its key part too); the cleaner now shortens it to /get, as it does report.pdf's
  const first = 'https://files.example/get/Zx3-Qp9_Lm2Kd7-Rt4_Vb8w/first.pdf';
  const report = 'https://files.example/get/Zx3-Qp9_Lm2Kd7-Rt4_Vb8w/report.pdf';
  const v1 = (id, url, title, at) => ({id, op: 'visit', url, title, at_ms: at, transition: 'link', synced: false});
  const {api, store, sent} = fake({stored: {ops: [v1('v1', first, 'Quarterly report', NOW - 9), v1('v2', report, 'Quarterly report full', NOW - 8)]},
    answers: ['offline']});
  for (const k of ['migrated']) delete store[k];
  await Sync.migrate(api);
  await Sync.noteRemoved(api, {allHistory: false, urls: [first]});
  assert.deepEqual(store.ops.map(o => [o.op, o.id || '']).map(([op, id]) => op === 'visit' ? id : op), ['v2', 'remove'], 'only first.pdf’s visit leaves the queue');
  await Sync.flush(api);  // offline: the first POST fails
  assert.deepEqual(sent[0].body.ops.map(o => o.op), ['remove', 'visit'], 'the removal before any visit');
  assert.ok(!JSON.stringify(sent).includes('"Quarterly report"'), 'first.pdf’s visit never goes');
  // the deletion record is checked again as each visit is packed: one put back in the queue still stays here
  store.ops.push(v1('v3', first, 'Quarterly report', NOW - 9));
  store.ops[store.ops.length - 1].del = store.ops.find(o => o.op === 'remove').del;
  const body = Sync.pack({...store, settings: {exclusions: []}}, 10);
  assert.ok(!body.ops.some(o => o.id === 'v3'));
  // a removal that doesn't fit holds every visit back
  assert.deepEqual(Sync.pack({...store, settings: {exclusions: []}}, 1).ops.map(o => o.op), ['remove']);
});

test('Remove in the popup takes that row’s page alone, never another one shortened to the same address', async () => {
  const first = 'https://files.example/get/Zx3-Qp9_Lm2Kd7-Rt4_Vb8w/first.pdf';
  const report = 'https://files.example/get/Zx3-Qp9_Lm2Kd7-Rt4_Vb8w/report.pdf';
  const shown = [{url: 'https://files.example/get', title: 'First', at_ms: NOW - 60000, del: keyOf(first)},
    {url: 'https://files.example/get', title: 'Report', at_ms: NOW - 1000, del: keyOf(report)}];
  const {api, store} = fake({stored: {recent: shown}});
  await Sync.forget(api, 'https://files.example/get', keyOf(first));
  assert.deepEqual(store.ops.map(o => [o.op, o.del]), [['remove', keyOf(first)]]);
  assert.deepEqual(store.recent.map(r => r.title), ['Report']);
  // a row kept before rows had a deletion key: by its address
  const old = fake({stored: {recent: [{url: WIKI + 'Old', title: 'Old', at_ms: NOW - 9}]}});
  await Sync.forget(old.api, WIKI + 'Old');
  assert.deepEqual(old.store.ops.map(o => [o.op, o.key]), [['remove', keyOf(WIKI + 'Old')]]);
});

test('a deletion Chrome gives during a send of more than one batch: none of its visits goes, and it is kept before the next batch', async () => {
  // 150 visits wait (two batches); the page deleted is in the second, and Chrome reports it while the first POST waits
  const ops = Array.from({length: 150}, (_, i) => ({id: 'q' + i, op: 'visit', url: WIKI + 'P' + i, at_ms: NOW - 1000 + i, title: '',
    transition: 'link', synced: false, del: keyOf(WIKI + 'P' + i)}));
  const {api, store, sent} = fake({stored: {ops}});
  const pending = new Set();
  api.pending = () => pending.size ? {all: false, urls: [...pending]} : null;
  const fetch = api.fetch;
  api.fetch = async (url, init) => { if (!sent.length) pending.add(WIKI + 'P140'); return fetch(url, init); };
  await Sync.flush(api);
  assert.equal(sent.length, 1, 'it stops after the batch on its way, so the deletion is kept first');
  assert.ok(!JSON.stringify(sent).includes('/P140"'));
  await Sync.noteRemoved(api, {allHistory: false, urls: [WIKI + 'P140']});  // the queue's next step (background.js)
  pending.clear();
  await Sync.flush(api);
  assert.deepEqual(sent[1].body.ops[0].op, 'remove');
  assert.ok(!JSON.stringify(sent).includes(WIKI + 'P140"'), 'never sent');
  assert.equal(sent.flatMap(s => s.body.ops).filter(o => o.op === 'visit').length, 149);
  assert.deepEqual(store.ops, []);
});

test('a fresh install: deleting a page never shared sends nothing, even when its address shortens to one that was', async () => {
  // report.pdf shared; oncology.pdf visited with sharing off; both shorten to /get
  const report = 'https://files.example/get/Zx3-Qp9_Lm2Kd7-Rt4_Vb8w/report.pdf';
  const unshared = 'https://files.example/get/Zx3-Qp9_Lm2Kd7-Rt4_Vb8w/oncology.pdf';
  const {api, store, sent} = fake({stored: {sent: {}, sentAll: true,
    ops: [{id: 'q1', op: 'visit', url: 'https://files.example/get', title: 'Report', at_ms: NOW - 9000, transition: 'link', synced: false, del: keyOf(report)}]}});
  await Sync.flush(api);
  assert.deepEqual(Object.keys(store.sent), [keyOf(report)], 'indexed by the page’s own deletion key');
  await Sync.noteRemoved(api, {allHistory: false, urls: [unshared]});
  assert.deepEqual(store.ops, [], 'no hash of the page never shared');
  await Sync.noteRemoved(api, {allHistory: false, urls: [report]});
  assert.deepEqual(store.ops.map(o => [o.op, o.del]), [['remove', keyOf(report)]]);
  await Sync.flush(api);
  assert.ok(!JSON.stringify(sent).includes(keyOf(unshared)));
});

test('Remove after the clock was set back reaches the row’s visit: the removal goes up to its time', async () => {
  const later = NOW + 2 * 3600 * 1000;  // sent while the clock ran ahead
  const {api, store} = fake({stored: {recent: [{url: WIKI + 'Ahead', title: 'Ahead', at_ms: later, del: keyOf(WIKI + 'Ahead')}],
    sent: {[keyOf(WIKI + 'Ahead')]: later}, sentAll: true}});
  await Sync.forget(api, WIKI + 'Ahead', keyOf(WIKI + 'Ahead'));
  assert.deepEqual(store.ops.map(o => [o.op, o.at_ms]), [['remove', later]]);
  assert.equal(store.forgotten.keys[keyOf(WIKI + 'Ahead')], later);  // its backfill stays out here too
});

test('a Remove then Disconnect against the Machine\'s own answers: the removals leave and the ending goes', async () => {
  const contract = JSON.parse(fs.readFileSync(path.join(__dirname, 'history-contract.json'), 'utf8'));
  const [, first, later] = contract.exchanges.map(e => e.send.ops);  // asked first, then each removal
  const {api, store, sent} = fake({stored: {ops: first, status: {keys: undefined}},
    answers: contract.exchanges.map(e => ({status: 200, body: e.answer}))});
  await Sync.flush(api);
  assert.deepEqual(store.ops, [], 'the removal left on the Machine\'s count');
  store.ops = later;  // removed in Chrome meanwhile, then Disconnect
  assert.equal(await Sync.unpair(api), true);
  assert.deepEqual(store.revokes, {});
  assert.deepEqual(sent.map(s => s.body), contract.exchanges.map(e => e.send));
});
