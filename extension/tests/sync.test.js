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

// The Machine's own answer to a batch: it counts what came
const counted = body => ({status: 200, body: {accepted: body.ops.length, left_out: 0}});

function fake({visits = [], answers = [], stored = {}, broken = []} = {}) {
  const store = {consent: {at: NOW - DAY, version: 1}, link: LINK, ...stored};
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
const urlsOf = (body, op) => body.ops.filter(o => o.op === op).map(o => o.url);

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
  const {api, store, sent} = fake({visits: [visit(1, long, NOW - 1000), visit(2, WIKI + 'Short', NOW - 900)], stored: {floor: NOW - DAY}});
  assert.equal(await Sync.read(api), 1);
  await Sync.noteRemoved(api, {allHistory: false, urls: [long, WIKI + 'Gone']});
  assert.equal(store.quarantined, 1);
  assert.deepEqual(store.ops.map(o => [o.op, o.url]), [['visit', WIKI + 'Short'], ['remove', WIKI + 'Gone']]);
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

test('a visit synced from another device comes in, unless the person turned that off', async () => {
  const synced = visit(7, WIKI + 'From-phone', NOW - 3 * DAY, {isLocal: false});
  let {api, store} = fake({visits: [synced], stored: {floor: NOW - 7 * DAY}});
  assert.equal(await Sync.read(api), 1);
  assert.equal(store.ops[0].synced, true);
  ({api, store} = fake({visits: [synced], stored: {floor: NOW - 7 * DAY, settings: {synced: false}}}));
  assert.equal(await Sync.read(api), 0);
});

test('turning synced visits off or excluding a site purges what waits, also when the switch lands between reads and sends', async () => {
  const [one] = queued(1);
  const waiting = [{...one, id: 'a', url: WIKI + 'Phone', synced: true}, {...one, id: 'b', url: 'https://news.example.org/'}, {...one, id: 'c', url: WIKI + 'Here'}];
  const {api, sent, store} = fake({stored: {ops: waiting, recent: [{url: 'https://news.example.org/', at_ms: NOW - 5}]}});
  await Sync.setSynced(api, false);
  assert.deepEqual(store.ops.map(q => q.url), ['https://news.example.org/', WIKI + 'Here']);
  store.settings = {...store.settings, exclusions: ['example.org']};  // a change the worker hasn't settled yet
  await Sync.flush(api);
  assert.deepEqual(urlsOf(sent[0].body, 'visit'), [WIKI + 'Here'], 'checked again before the request');
  assert.ok(await Sync.exclude(api, 'example.org'));
  await Sync.flush(api);
  assert.deepEqual(urlsOf(sent[1].body, 'remove'), ['https://news.example.org/'], 'what was sent of it is removed');
});

test('a resume reads nothing from the pause', async () => {
  const {api} = fake({visits: [visit(1, WIKI + 'During', NOW - 60 * 1000)], stored: {floor: NOW - 7 * DAY}});
  await Sync.setPaused(api, true);
  assert.equal(await Sync.read(api), 0);
  await Sync.setPaused(api, false);
  assert.equal(await Sync.read(api), 0);
});

test('removals and exclusions reach the Machine; all history cleared removes everything', async () => {
  const [one] = queued(1);
  const {api, sent, store} = fake({stored: {recent: [{url: 'https://news.example.org/', at_ms: NOW - 9}], ops: [{...one, url: 'https://news.example.org/'}]}});
  await Sync.noteRemoved(api, {allHistory: false, urls: [WIKI + 'A?x=1#y']});
  assert.ok(await Sync.exclude(api, 'example.org'));
  assert.deepEqual(store.settings.exclusions, ['example.org']);
  assert.deepEqual(store.ops.map(o => o.op), ['remove', 'remove']);
  await Sync.flush(api);
  assert.deepEqual(urlsOf(sent[0].body, 'remove').sort(), ['https://en.wikipedia.org/wiki/A', 'https://news.example.org/']);
  assert.ok(sent[0].body.ops.every(o => o.at_ms === NOW));
  assert.deepEqual(store.ops, []);
  await Sync.noteRemoved(api, {allHistory: true, urls: []});
  await Sync.flush(api);
  assert.deepEqual(sent[1].body.ops.map(o => [o.op, o.at_ms]), [['clear', NOW]]);
});

test('one ordered stream: a revisit after a queued removal goes after it, and ids stay the same until counted', async () => {
  const {api, sent, store} = fake({visits: [visit(1, WIKI + 'A', NOW - 5000)], stored: {floor: NOW - DAY}, answers: [{status: 502}]});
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

test('a removed page never comes back with the backfill after pairing again, but a later visit does', async () => {
  const visits = [visit(1, WIKI + 'A', NOW - 2 * DAY), visit(2, WIKI + 'B', NOW - DAY)];
  const {api, store} = fake({visits, stored: {floor: NOW - 7 * DAY}, answers: [{status: 200, body: {accepted: 2, left_out: 0}}]});
  await Sync.read(api);
  await Sync.flush(api);
  await Sync.forget(api, WIKI + 'A');  // the popup's Remove: the browser keeps it
  await Sync.noteRemoved(api, {allHistory: false, urls: [WIKI + 'B']});
  await Sync.unpair(api);
  assert.deepEqual(Object.keys(store.forgotten.urls).sort(), [WIKI + 'A', WIKI + 'B']);
  visits.push(visit(3, WIKI + 'A', NOW + 1000));
  const {api: again, store: kept} = fake({visits, stored: {...store, link: null}, answers: [HOST, PAIRED]});
  again.clock = NOW + 2000;
  await Sync.pair(again, 'sam.app.themachine.computer', 'ABCD-EFGH');
  assert.equal(await Sync.read(again), 1);
  assert.deepEqual(kept.ops.map(o => [o.url, o.at_ms]), [[WIKI + 'A', NOW + 1000]]);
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

test('at most QUEUE_MAX visits wait, the oldest going first, and removals always stay', async () => {
  const visits = Array.from({length: Sync.QUEUE_MAX + 10}, (_, i) => visit(i, WIKI + 'P' + (i % 250), NOW - 1000 - i));
  const {api, store} = fake({visits, stored: {floor: NOW - DAY, ops: [{id: 'r', op: 'remove', url: WIKI + 'Gone', at_ms: NOW - 5}, ...queued(Sync.QUEUE_MAX)]}});
  await Sync.read(api);
  assert.equal(store.ops.filter(o => o.op === 'visit').length, Sync.QUEUE_MAX);
  assert.equal(store.ops[0].id, 'r');
  assert.ok(store.dropped.count > 0);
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
  assert.deepEqual(sent[1].body, {code: 'ABCDEFGH', label: 'Chrome on Linux'});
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
  const {api, sent, store} = fake({stored: {ops}, answers: ['offline', {status: 502}, {status: 200, body: {accepted: 1, left_out: 0}}]});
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
