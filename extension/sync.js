// How the extension reads the browser's history and sends it to the paired Machine, written against a small `api`
// (history, storage, fetch, now) so extension/tests can run it in Node with fakes. background.js wires it to the
// browser and runs every change through itself, one at a time (the worker owns this state; the extension's pages ask
// it). Nothing is read before the person agreed in the extension's own page (consent.html) and paired a Machine, and
// nothing while they paused it. Only cleaned visits are ever stored here (sanitize.js), within the Machine's own size
// limits: never a raw address or title.
//  - reads: history.search over a window that a stored cursor walks back, URLS_PER_READ addresses a read, then
//    getVisits for each one's visits; each visit once (seen, by its id, for SEEN_DAYS). Every RECONCILE_EVERY a
//    bounded pass also looks over the last days again, for visits another device (a phone) synced late with their
//    own, older times. One page that fails is skipped alone.
//  - one ordered stream (ops): visits, removals and clears in the order they happened, each with a stable id that
//    stays until the Machine counts it. A removal forgets that address up to its time, a clear everything up to then:
//    here too (forgotten, kept after Disconnect), so a backfill after pairing again never sends it back, and a visit
//    after it still goes
//  - sends: POST <upload host>api/browser/history (uploadHost: never a hosted dashboard's name), no cookies, no
//    redirects, with the device token (X-Browser-Token), at most BATCH_MAX operations and BATCH_BYTES a batch; at most
//    QUEUE_MAX visits wait (the oldest go first when it is full, and the popup says so); removals always wait
//  - a batch leaves the stream only when the Machine's answer counts it (accepted + left_out)
//  - keeps the stream and backs off on errors (404, 403, 429, 502, 503, offline: Retry-After, else 1, 2, 4 ... 60
//    minutes); 401 and 410 end the pairing and forget the token
//  - Disconnect: one ending per Machine paired (revokes, never overwritten), with the removals still to send, tried
//    again until it lands; a Machine's address permission is given back once nothing needs it (neededOrigins)
(function (root) {
  'use strict';
  const Sanitize = typeof module === 'object' && module.exports ? require('./sanitize.js') : root.Sanitize;
  const Address = typeof module === 'object' && module.exports ? require('./address.js') : root.Address;

  const DAY = 24 * 3600 * 1000;
  const BATCH_MAX = 100;
  const BATCH_BYTES = 250 * 1024;  // the Machine and the hosted gate take 256 KiB
  const QUEUE_MAX = 2000;
  const URL_MAX = 2048;  // the Machine's: a longer address never goes, nor is it stored here
  const FORGOTTEN_MAX = 2000;
  const RECONCILE_EVERY = 6 * 3600 * 1000;
  const RECONCILE_URLS = 300;
  const URLS_PER_READ = 300;
  const SEEN_DAYS = 8;
  const SEEN_MAX = 50000;
  const SENT_MAX = 50000;  // addresses this Machine has had a visit of (sent): only those ever go out again as a removal
  const RECENT_MAX = 50;
  const BACKFILL_DAYS = 7;
  const OVERLAP = 15 * 60 * 1000;
  const CATCH_UP_DAYS = 90;  // after a gap (Chrome turned the extension off, the computer was away): back to the last read, as far as Chrome keeps history
  const HEARTBEAT = 3600 * 1000;
  const CONTROL_CONSENT = 2;  // the agreement that covers browsing (background.js)
  const PREPARE_CONSENT = 3;  // the agreement that also covers preparation with shared history
  const BATCHES_PER_FLUSH = 10;
  // Frames inside a page and reloads are not visits of their own
  const SKIP_TRANSITIONS = ['auto_subframe', 'manual_subframe', 'reload'];
  const DEFAULTS = {paused: false, synced: true, exclusions: []};
  const KEYS = ['consent', 'link', 'settings', 'seen', 'ops', 'seq', 'forgotten', 'cursor', 'lastRead', 'floor', 'recent',
    'status', 'dropped', 'revokes', 'reconciled', 'quarantined', 'history', 'sent', 'sentAll', 'sentCut', 'sentFor', 'sentBy', 'indexed', 'applied',
    'missed', 'elsewhere'];
  const SENT_MACHINES = 5;  // other Machines' sent indexes kept for pairing with them again (sentBy)
  const MIGRATED = 4;
  const APPLIED_MAX = 200;  // the journal's removals kept as applied (load)  // migrate: this version's own keeping, once
  const MANIFEST_ORIGINS = ['https://*.app.themachine.computer/*'];
  const {HOSTED, machineAddress} = Address;  // address.js: which Machine addresses the extensions take
  const bytes = text => new TextEncoder().encode(text).length;
  const KEY = /^tmbr1_[A-Za-z0-9_-]{43}$/;  // a token, or browsing's own key (the Machine's TOKEN)

  // A Machine by its whole upload address (two Machines can share a host under different paths)
  const machineOf = url => { try { const u = new URL(url); return u.origin + u.pathname.replace(/\/*$/, '/'); } catch (e) { return null; } };

  // The sent index for pairing with `machine`: its whole upload address (machineOf), the Machine's own and stable (a
  // hosted dashboard's name can change, or pass to another account). Its own when it is the one the index is of, or one
  // kept from an earlier pairing with it; a Machine never paired with has had none, and one whose Machine is unknown
  // goes to none (its keys would tell another Machine what this browser visited). What it was of is kept for the others.
  // A Machine with no index kept counts as never paired with only when this browser kept an index since its first
  // pairing (indexed); after an earlier version (0.1 kept none, and its Disconnect forgot whose Recently sent was)
  // any Machine may have had any visit: every removal goes to it (sentAll false).
  function sentIndexFor(state, machine, now) {
    const by = {...state.sentBy};
    const had = Object.keys(state.sent).length > 0 || !state.sentAll;
    if (state.sentFor === machine) return {sent: state.sent, sentAll: state.sentAll, sentCut: state.sentCut, sentBy: by};
    if (state.sentFor && had) by[state.sentFor] = {sent: state.sent, sentAll: state.sentAll, sentCut: state.sentCut, at: now};
    const kept = by[machine];
    delete by[machine];
    const others = Object.keys(by).sort((x, y) => (by[y].at || 0) - (by[x].at || 0)).slice(0, SENT_MACHINES);
    const sentBy = Object.fromEntries(others.map(k => [k, by[k]]));
    if (kept) return {sent: kept.sent || {}, sentAll: kept.sentAll !== false, sentCut: kept.sentCut === true, sentBy};
    return {sent: {}, sentAll: state.indexed === true, sentCut: false, sentBy};
  }

  async function load(api) {
    const got = await api.storage.get(KEYS);
    return {
      floor: got.floor || 0, cursor: got.cursor || null,
      consent: got.consent || null, link: got.link || null, settings: {...DEFAULTS, ...(got.settings || {})},
      seen: got.seen || {}, ops: got.ops || [], seq: got.seq || 0, forgotten: {urls: {}, keys: {}, all: 0, ...got.forgotten},
      lastRead: got.lastRead || 0, recent: got.recent || [], status: got.status || {},
      dropped: got.dropped || null, revokes: got.revokes || {}, reconciled: got.reconciled || 0, quarantined: got.quarantined || 0,
      // Share browser history: 'never' turned on here, 'on' or 'off'
      history: got.history || 'never',
      // Paired before this extension kept what it sent (0.1): what it sent is known only from Recently sent (migrate,
      // sentAll false), so a removal of any other address goes as its key alone (removeUrls)
      sent: got.sent || {},
      sentAll: got.sentAll !== undefined ? got.sentAll !== false : 'sent' in got || !got.link,
      // Addresses left the index (SENT_MAX reached): it no longer knows every one sent, so a deletion none goes for is said
      sentCut: got.sentCut === true,
      // Which Machine `sent` is of (its upload address: the same after Disconnect and pairing again, also under a
      // renamed dashboard), and the indexes
      // of the others this browser was paired with, so pairing with one again still sends its removals
      sentFor: got.sentFor || (got.link ? machineOf(got.link.upload) : null),
      sentBy: got.sentBy || {},
      // Whether this browser kept a sent index since its first pairing (migrate): unknown counts as no
      indexed: got.indexed === true,
      // The removals kept from background.js's journal (by its id), in the same write as what they changed: one
      // replayed after a restart is never applied twice
      applied: got.applied || [],
      // Machines (by host) that may still have history the browser tried to remove. Shown until the person closes it
      missed: got.missed || {},
      // The latest time of a visit from another device this browser left out (Include visits from my other devices
      // off): a clear before it (this clock set back since) may leave it on the Machine from another browser (noteRemoved)
      elsewhere: got.elsewhere || 0,
    };
  }

  // The first use after an update, before anything is sent: what an earlier version kept becomes what this one keeps.
  // Its removals waiting (in the stream, and in each ending still to tell a Machine) go by their key alone, never
  // their address, keeping their ids and times; what it sent is known from Recently sent (sentAll false). Once.
  // Each address is cleaned again first, as the Machine cleaned what it stored (an earlier cleaner could leave it
  // other than the Machine's: a long search cut before a space).
  async function migrate(api) {
    const got = await api.storage.get(['migrated', 'ops', 'revokes', 'recent', 'sent', 'sentAll', 'link', 'indexed', 'consent', 'seen', 'lastRead', 'history']);
    // One from before Share browser history had its own state (0.1): sharing as Chrome's permission and the switch say
    if (got.history === undefined && (got.consent || got.link) && api.sharing) {
      await api.storage.set({history: await api.sharing() ? 'on' : 'off'});
    }
    if (got.migrated >= MIGRATED) return;
    const keyOf = url => { try { return urlKey(Sanitize.clean(url, {}).url || url); } catch (e) { return urlKey(url); } };
    // Each waiting visit and removal, and each one Recently sent, gets its deletion key (deletionKey): what an earlier
    // version kept is its address as key rules 1 cleaned it
    const delOf = url => { try { return deletionKey(url); } catch (e) { return urlKey(url); } };
    const keyed = async ops => (await Promise.all((ops || []).map(async o => o.op === 'visit' ? (o.del ? o : {...o, del: await delOf(o.url)})
      : o.op !== 'remove' || o.key ? o
      : typeof o.url === 'string' && o.url ? {id: o.id, op: 'remove', key: await keyOf(o.url), del: await delOf(o.url), at_ms: o.at_ms} : null))).filter(Boolean);
    const revokes = {};
    for (const [device, revoke] of Object.entries(got.revokes || {})) revokes[device] = {...revoke, ops: await keyed(revoke.ops)};
    const recent = await Promise.all((got.recent || []).map(async r => r.del ? r : {...r, del: await delOf(r.url)}));
    const change = {migrated: MIGRATED, ops: await keyed(got.ops), revokes, recent};
    // An earlier version used before this one (agreed, paired, read or sent): its pairings kept no index
    if (got.indexed === undefined) change.indexed = !!got.migrated || !(got.consent || got.link || got.recent || got.seen || got.lastRead || got.revokes);
    if (!got.sent) {
      // Recently sent is the paired Machine's (an earlier version kept it after a 401 ended the pairing too): its index
      // only while paired, by its upload address, in this same write; otherwise none. Removals waiting for a Machine
      // stay with their own ending (revokes: its device and upload address).
      if (got.link && got.link.upload) {
        change.sent = Object.fromEntries(await Promise.all((got.recent || []).map(async r => [await keyOf(r.url), r.at_ms])));
        Object.assign(change, {sentAll: false, sentFor: machineOf(got.link.upload)});
      } else {
        Object.assign(change, {sent: {}, sentAll: true, sentFor: null});
      }
    }
    await api.storage.set(change);
  }

  // A new operation's id: stable from here until the Machine counts it, never the same twice in this browser
  function opId(state) {
    state.seq += 1;
    return 'o' + state.seq.toString(36);
  }

  // The Machine's key of an address (machine/sources/browser_history.py url_key): what `sent` keeps (never the address),
  // and what a removal names
  async function urlKey(url) {
    const hash = new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode('browser\n' + url)));
    return [...hash].map(b => b.toString(16).padStart(2, '0')).join('').slice(0, 32);
  }

  // A visit's deletion key (machine/sources/browser_history.py original_key): the key of its address as key rules 1
  // cleaned it, before any shortening since, so a removal reaches that visit only, never another page whose address
  // shortens to the same one (kept as its hash only)
  async function deletionKey(raw, hosts) {
    const first = Sanitize.clean(raw, {rules: 1, machineHosts: hosts || []});
    return urlKey(first.url || Sanitize.clean(raw, {machineHosts: hosts || []}).url || String(raw || ''));
  }

  // The sent index: each visit sent by its deletion key, so a deletion names only a page this Machine had, never
  // another one whose address shortens to the same (visited while sharing was off, say)
  async function markSent(state, visits, now, max = SENT_MAX) {
    for (const o of visits) state.sent[o.del || await deletionKey(o.url)] = now;
    const keys = Object.keys(state.sent);
    if (keys.length <= max) return;
    keys.sort((x, y) => state.sent[x] - state.sent[y]).slice(0, keys.length - max).forEach(k => delete state.sent[k]);
    state.sentCut = true;
  }

  // A visit removed before: by its deletion key (keys), all history cleared (all), or an address an earlier version
  // forgot (urls)
  function isForgotten(state, entry) {
    const f = state.forgotten || {};
    return entry.at_ms <= Math.max(f.all || 0, (f.urls || {})[entry.url] || 0, entry.del && (f.keys || {})[entry.del] || 0);
  }

  // Removals a backfill must respect for SEEN_DAYS (older visits are never read again), the newest FORGOTTEN_MAX
  function pruneForgotten(forgotten, now) {
    const newest = list => Object.fromEntries(Object.entries(list || {}).filter(([, at]) => at >= now - SEEN_DAYS * DAY)
      .sort((a, b) => b[1] - a[1]).slice(0, FORGOTTEN_MAX));
    return {urls: newest(forgotten.urls), keys: newest(forgotten.keys), all: forgotten.all >= now - SEEN_DAYS * DAY ? forgotten.all : 0};
  }

  // Visits past QUEUE_MAX leave, the oldest first; removals and clears always stay
  function trim(state, now, change) {
    const visits = state.ops.filter(o => o.op === 'visit').length;
    if (visits <= QUEUE_MAX) return;
    let over = visits - QUEUE_MAX;
    const left = over;
    state.ops = state.ops.filter(o => !(o.op === 'visit' && over-- > 0));
    change.dropped = {count: ((state.dropped && state.dropped.count) || 0) + left, at: now};
  }

  function paired(state) {
    return !!(state.consent && state.link && state.link.token && state.link.upload);
  }

  function ready(state) {
    return paired(state) && !state.settings.paused;
  }

  // A pairing whose dashboard and upload addresses are both still ones machineAddress takes
  function allowedLink(link) {
    return !!(link && machineAddress(link.machine) && machineAddress(link.upload));
  }

  function hostOf(url) {
    try { return new URL(url).hostname; } catch (e) { return ''; }
  }

  function machineHosts(link) {  // its dashboard's and its upload host's own pages stay out
    return link ? [link.machine, link.upload].map(hostOf).filter(Boolean) : [];
  }

  // One visit as it leaves the browser (its id and deletion key come when it joins the stream, take), or null when it
  // stays: left out by the rules, or too long for the Machine
  function item(rawUrl, rawTitle, visit, state) {
    if (SKIP_TRANSITIONS.includes(visit.transition)) return null;
    if (visit.isLocal === false && !state.settings.synced) return null;
    const clean = Sanitize.clean(rawUrl, {exclusions: state.settings.exclusions, machineHosts: machineHosts(state.link)});
    if (clean.drop || clean.url.length > URL_MAX) return null;
    const at = Math.round(visit.visitTime);
    return {op: 'visit', url: clean.url, title: Sanitize.title(rawTitle, clean), at_ms: at,
      transition: String(visit.transition || '').slice(0, 40), synced: visit.isLocal === false};
  }

  // A stored visit as the cleaner now leaves it, or null when it no longer goes: one queued by an earlier version (or
  // under rules since changed) is cleaned again before it is sent, never sent as it was kept
  function recleaned(entry, state) {
    const clean = Sanitize.clean(entry.url, {exclusions: (state.settings || {}).exclusions || [], machineHosts: machineHosts(state.link)});
    if (clean.drop || clean.url.length > URL_MAX) return null;
    return clean.url === entry.url ? entry : {...entry, url: clean.url, title: Sanitize.title(entry.title, clean)};
  }

  // Whether a stored visit may still leave under the settings as they are now (the synced switch, excluded sites)
  function allowed(entry, settings) {
    if (entry.synced && !settings.synced) return false;
    const host = hostOf(entry.url);
    return !settings.exclusions.some(d => Sanitize.underDomain(host, d));
  }

  // `keep`: while a catch-up is still paging through its window, every visit from its oldest on stays known (forgetting
  // one there sends it again when a later page of the same window lists that address)
  function prune(seen, now, keep = Infinity) {
    const keys = Object.keys(seen);
    for (const k of keys) if (seen[k] < now - SEEN_DAYS * DAY && seen[k] < keep) delete seen[k];
    const left = Object.keys(seen).filter(k => seen[k] < keep);
    if (left.length > SEEN_MAX) left.sort((a, b) => seen[a] - seen[b]).slice(0, left.length - SEEN_MAX).forEach(k => delete seen[k]);
  }

  // The Machine's own browsing in this Chrome (control.js, its tabs) is never this person's history. Each address it
  // went to is noted with its time (noteMachine), kept CATCH_UP_DAYS (as far back as a read goes), at most MACHINE_MAX:
  // a visit of that address from MACHINE_BEFORE before to MACHINE_AFTER after one is the Machine's (an address is noted
  // as its navigation starts, a redirect's first one too, and Chrome dates the visit when it lands). Each note is of its
  // tab: once that tab is the person's (they took it out of the Machine's group, releaseMachine), none of its notes counts
  // for a visit after then, so theirs of the same address goes as theirs, and stays in Chrome.
  const MACHINE_BEFORE = 5000;
  const MACHINE_AFTER = 60000;
  const MACHINE_MAX = 1000;
  const machineOwn = (ours, url, time) => ours.some(o => o.url === url && time >= o.at - MACHINE_BEFORE &&
    time <= Math.min(o.at + MACHINE_AFTER, o.until === undefined ? Infinity : o.until));
  const machineUpdate = (api, change) => api.machineUpdate ? api.machineUpdate(change)
    : api.storage.get(['machineVisits']).then(got => api.storage.set({machineVisits: change(got.machineVisits || [])}));
  function noteMachine(api, url, at, tab) {
    if (typeof url !== 'string' || !/^https?:\/\//i.test(url) || url.length > URL_MAX || !Number.isFinite(at)) return Promise.resolve();
    const now = api.now();
    return machineUpdate(api, ours => [...ours.filter(o => o.at >= now - CATCH_UP_DAYS * DAY), {url, at, tab}].slice(-MACHINE_MAX));
  }
  function releaseMachine(api, tab, at) {
    return machineUpdate(api, ours => ours.map(o => o.tab === tab && o.until === undefined ? {...o, until: at} : o));
  }

  // ...and taken out of Chrome's own history too, while this may read it (Share browser history on), once Chrome wrote
  // its visits (MACHINE_AFTER after the last note of it). history.deleteUrl takes every visit of an address, so only one
  // whose every visit is the Machine's goes; one the person visited too stays in Chrome, and is still never sent for
  // the Machine's visits (take). Its notes go once Chrome has none of its visits left.
  async function purgeMachine(api, mark) {
    if (!api.history.deleteUrl) return 0;
    const ours = (await api.storage.get(['machineVisits'])).machineVisits || [];
    const until = api.now() - MACHINE_AFTER;
    const last = new Map();
    for (const o of ours) last.set(o.url, Math.max(last.get(o.url) || 0, o.at));
    const done = new Set();
    for (const [url, at] of last) {
      if (at > until || (api.halted && api.halted())) continue;
      try {
        const visits = await api.history.getVisits({url}, mark);
        if (visits.some(v => !machineOwn(ours, url, v.visitTime))) continue;
        if (visits.length) await api.history.deleteUrl(url);
        done.add(url);
      } catch (e) {
        continue;
      }
    }
    if (done.size) await machineUpdate(api, kept => kept.filter(o => !(done.has(o.url) && o.at <= until)));
    return done.size;
  }

  // The visits of these pages not seen yet, from `oldest` on, into the stream, at most `room` of them (the queue's
  // room: none is ever dropped to make way). A page whose visits can't be read is skipped alone. Returns {added, stop}:
  // stop, when the room ran out, is where the next read goes on: {page: the page's index, url, after: the time of its
  // last visit queued} (from `skip`, the stop of the read before, its visits up to then are left out: they went).
  async function take(api, state, pages, oldest, room, skip, mark, ours = []) {
    let added = 0;
    for (const [index, page] of pages.entries()) {
      try {
        if (Sanitize.clean(page.url, {exclusions: state.settings.exclusions}).drop) continue;  // never asked for its visits
        const done = skip && skip.url === page.url ? skip.after : -Infinity;
        let last = done;
        if (api.halted && api.halted()) break;  // Disconnect or Withdraw pressed: Chrome is asked nothing more
        const visits = (await api.history.getVisits({url: page.url}, mark)).slice().sort((x, y) => x.visitTime - y.visitTime);
        for (const v of visits) {
          const id = String(v.visitId);
          if (v.visitTime < oldest || v.visitTime <= done || state.seen[id]) continue;
          if (machineOwn(ours, page.url, v.visitTime)) { state.seen[id] = v.visitTime; continue; }  // the Machine's, not theirs
          if (added >= room) return {added, stop: {page: index, url: page.url, after: last}};
          state.seen[id] = v.visitTime;
          last = v.visitTime;
          const one = item(page.url, page.title, v, state);
          if (one) one.del = await deletionKey(page.url, machineHosts(state.link));
          if (!one && v.isLocal === false && !state.settings.synced) state.elsewhere = Math.max(state.elsewhere, v.visitTime);
          if (one && !isForgotten(state, one)) { state.ops.push({id: opId(state), ...one}); added++; }  // removed before: stays
        }
      } catch (e) {
        continue;
      }
    }
    return {added, stop: null};
  }

  // A read: the next URLS_PER_READ addresses of the window since the last read (the first goes back to the floor:
  // pairing's BACKFILL_DAYS, or further when the same Machine asks for it again, pair),
  // newest first. The cursor keeps where it is, so a long backfill goes on from there and never reads the same
  // addresses again. Once the window is done, every RECONCILE_EVERY: the last SEEN_DAYS - 1 days again, at most
  // RECONCILE_URLS addresses, for visits synced late with older times. Returns how many visits it queued.
  async function read(api) {
    const halted = () => api.halted && api.halted();  // Disconnect or Withdraw pressed: nothing more is read
    // This read's mark: each Chrome history call is refused at its dispatch once Disconnect, Withdraw or Share browser
    // history off came after it (background.js gate), with no wait between that check and the call
    const mark = api.mark ? api.mark() : undefined;
    const state = await load(api);
    if (halted() || !ready(state) || state.history === 'off') return 0;  // turned off: nothing is read until it is on again, from then
    // Half the queue still waiting to go: no more for now, the next read goes on from here (a long catch-up never drops)
    const queued = state.ops.filter(o => o.op === 'visit').length;
    if (queued >= QUEUE_MAX / 2) return 0;
    const room = QUEUE_MAX - queued;
    const now = api.now();
    const cursor = state.cursor || {from: state.lastRead ? state.lastRead - OVERLAP : state.floor || now - BACKFILL_DAYS * DAY, to: now, started: now};
    if (halted()) return 0;
    const found = await api.history.search({text: '', startTime: cursor.from, endTime: cursor.to, maxResults: URLS_PER_READ}, mark);
    // A visit Chrome synced late from another device keeps its own time: any not seen yet back to the floor (pairing's
    // backfill, or the end of a pause: nothing from a pause is ever read), at most SEEN_DAYS - 1 days
    const late = Math.max(state.floor || now - BACKFILL_DAYS * DAY, now - (SEEN_DAYS - 1) * DAY);
    // After a gap the window reaches back to the last read: its visits count too, at most CATCH_UP_DAYS back
    const oldest = Math.min(late, Math.max(cursor.from, state.floor || 0, now - CATCH_UP_DAYS * DAY));
    const ours = (await api.storage.get(['machineVisits'])).machineVisits || [];
    const taken = await take(api, state, found, oldest, room, cursor.skip, mark, ours);
    let added = taken.added;
    let next = null;
    if (taken.stop) {  // the queue's room ran out: on from the last visit queued, that page again (the ones after it too)
      const page = found[taken.stop.page];
      next = {...cursor, to: Math.min(cursor.to, (page.lastVisitTime || cursor.to) + 1), skip: {url: taken.stop.url, after: taken.stop.after}};
    } else if (found.length >= URLS_PER_READ) {  // more in this window: on from the oldest address it gave
      const low = Math.min(...found.map(p => p.lastVisitTime || cursor.to));
      const to = low < cursor.to ? low : cursor.to - 1;
      next = to > cursor.from ? {...cursor, to, skip: null} : null;
    }
    const change = {seen: state.seen, cursor: next, elsewhere: state.elsewhere};
    if (!next) change.lastRead = cursor.started;
    if (!next && now - state.reconciled >= RECONCILE_EVERY && !halted()) {
      const synced = await api.history.search({text: '', startTime: late, endTime: now, maxResults: RECONCILE_URLS}, mark);
      const again = await take(api, state, synced, late, room - added, null, mark, ours);
      added += again.added;
      if (!again.stop) change.reconciled = now;  // no room for all of it: again at the next read
    }
    if (halted()) return 0;  // pressed while Chrome was reading: none of it is kept
    trim(state, now, change);
    prune(state.seen, now, next ? Math.min(oldest, cursor.keep || oldest) : Infinity);
    if (next) next.keep = Math.min(oldest, cursor.keep || oldest);
    await api.storage.set({...change, ops: state.ops, seq: state.seq});
    return added;
  }

  // These visited pages ({url: cleaned, del: deletion key}), removed at `now`: their visits waiting leave the stream
  // (by deletion key: only that page's, also one an earlier version queued), a removal joins it, and they are
  // forgotten here up to now. One longer than the Machine takes was never sent: it is counted (quarantined), not sent.
  async function removeUrls(state, pages, now) {
    const fits = pages.filter(p => p && p.url && p.url.length <= URL_MAX);
    state.quarantined += pages.length - fits.length;
    const gone = new Map();
    // up to now, or the page's own latest visit time when the clock was set back since (Remove on a Recently sent row)
    for (const p of fits) {
      const del = p.del || await deletionKey(p.url);
      const had = gone.get(del);
      gone.set(del, {url: p.url, at: Math.max(now, p.at_ms || 0, had ? had.at : 0)});
    }
    const delOf = async o => o.del || await deletionKey(o.url);
    const kept = [];
    for (const o of state.ops) {
      if (!((o.op === 'visit' || o.op === 'remove' && o.del) && gone.has(await delOf(o)))) kept.push(o);
    }
    state.ops = kept;
    const recent = [];
    for (const r of state.recent) if (!gone.has(await delOf(r))) recent.push(r);
    state.recent = recent;
    for (const [del, {url, at}] of gone) {
      // Only an address this Machine may have had a visit of, by its keys alone: one it never got (read while paused or
      // off, or never sent) stays in this browser. A batch counts as sent from before it goes (an answer lost on the way
      // still lets its visits be removed); a pairing whose index isn't known whole (sentAll false), any may have gone.
      const key = await urlKey(url);
      if (state.sent[del] || !state.sentAll) state.ops.push({id: opId(state), op: 'remove', key, del, at_ms: at});
      state.forgotten.keys[del] = at;
    }
    state.forgotten = pruneForgotten(state.forgotten, now);
  }

  // A removal from background.js's journal: `src` its id (applied once: see load), `at` when it came
  const appliedWith = (state, src) => src ? {applied: [src, ...state.applied.filter(a => a !== src)].slice(0, APPLIED_MAX)} : {};

  function saveRemoved(api, state, src) {
    return api.storage.set({ops: state.ops, seq: state.seq, recent: state.recent, forgotten: state.forgotten, quarantined: state.quarantined,
      missed: state.missed,
      ...appliedWith(state, src)});
  }

  // onVisitRemoved: the Machine forgets those addresses too (or everything, when all history was cleared).
  // `device`: the pairing it came under (background.js); none for another since
  async function noteRemoved(api, removed, device, {at, src} = {}) {
    const state = await load(api);
    if (!state.link || !removed || device !== undefined && state.link.device !== device || src && state.applied.includes(src)) return;
    const now = at || api.now();
    // What this browser can't remove by itself is said, pointing to Delete shared history, while sharing was on here
    // when Chrome gave the deletion (background.js: its pairing, journaled only then) and another browser may still
    // have shared history on this Machine: asked then (othersNow); its keys stay here
    let asked;
    // (an index that let addresses go, SENT_MAX: one of them may be on this Machine, from this browser: said without asking)
    const mayStay = async () => (device !== undefined || state.history === 'on') && (state.sentCut || (asked = asked ?? await othersNow(api, state)));
    const elsewhere = () => Object.assign(state, missedWith(state, hostOf(state.link.machine), 'elsewhere'));
    if (removed.allHistory) {
      // another device's visit left out here stamped after the clear (this clock set back since)
      if (state.elsewhere > now && await mayStay()) elsewhere();
      // it covers every visit before it; a removal waiting stays ahead of it, in order (one may reach further: its own
      // page's latest visit, also another browser's)
      state.ops = [...state.ops.filter(o => o.op !== 'visit'), {id: opId(state), op: 'clear', at_ms: now}];
      state.recent = [];
      state.forgotten = {urls: {}, keys: {}, all: now};
    } else {
      const pages = [];
      let unmatched = false;
      for (const u of removed.urls || []) {
        try {
          const url = Sanitize.clean(u, {}).url;
          if (url) pages.push({url, del: await deletionKey(u)});
          if (url && state.sentAll && !state.sent[pages[pages.length - 1].del]) unmatched = true;  // no removal goes for it
        } catch (e) { state.quarantined++; }
      }
      if (unmatched && await mayStay()) elsewhere();
      await removeUrls(state, pages, now);
    }
    await saveRemoved(api, state, src);
  }

  // Whether another browser may still have shared history on this Machine, asked now with an empty upload (nothing of
  // the deletion goes): its answer's `others`, kept. No answer, or one not saying (a Machine from before): yes.
  async function othersNow(api, state) {
    if (api.halted && api.halted()) return true;  // Disconnect or Withdraw pressed: nothing more goes
    const body = {ops: [], control: controlled(api, state)};
    const data = await answer(await post(api, state.link.upload, state.link.token, body, api.mark ? api.mark() : undefined), 0);
    if (!data || typeof data.others !== 'boolean') return true;
    const now = await load(api);
    if (now.link && now.link.device === state.link.device) await api.storage.set({status: {...now.status, others: data.others}});
    return data.others;
  }

  // The popup's Remove: this address leaves the Machine (and the stream); the browser's own history stays as it is,
  // and a backfill after pairing again leaves it out
  // `del`: the row's deletion key, so only that page goes, never another one whose address shortens to the same; a
  // row kept before it had one goes by its address (each of Recently sent's entries of it)
  async function forget(api, url, del, {at, src} = {}) {
    const state = await load(api);
    if (!state.link || src && state.applied.includes(src)) return;
    const clean = Sanitize.clean(url, {}).url || String(url || '');
    const shown = state.recent.filter(r => r.url === clean).map(r => ({url: clean, del: r.del, at_ms: r.at_ms}));
    const row = typeof del === 'string' && /^[0-9a-f]{32}$/.test(del) && {url: clean, del,
      at_ms: Math.max(0, ...shown.filter(r => r.del === del).map(r => r.at_ms))};
    const pages = row ? [row] : shown.length ? shown : [{url: clean}];
    await removeUrls(state, pages, at || api.now());
    await saveRemoved(api, state, src);
  }

  // Settings changed: what waits and what was sent under the old ones follows the new ones. Visits that may no longer
  // leave leave the stream; those of an excluded site already sent are removed from the Machine too.
  async function settle(api, settings, {at, src} = {}, site) {
    const state = await load(api);
    const excluded = r => settings.exclusions.some(d => Sanitize.underDomain(hostOf(r.url), d));
    const sent = state.recent.filter(excluded).map(r => ({url: r.url, del: r.del, at_ms: r.at_ms}));
    state.ops = state.ops.filter(o => o.op !== 'visit' || allowed(o, settings));
    if (state.link && sent.length) await removeUrls(state, sent, at || api.now());
    if (state.link && site) state.ops.push({id: opId(state), op: 'remove_site', key: await urlKey(site), at_ms: at || api.now()});
    state.recent = state.recent.filter(r => !excluded(r));
    await api.storage.set({settings, ops: state.ops, seq: state.seq, recent: state.recent, forgotten: state.forgotten,
      quarantined: state.quarantined, ...appliedWith(state, src)});
  }

  // The popup's Exclude site: nothing from that domain leaves the browser again, and what was sent of it is removed
  async function exclude(api, domain, journal = {}) {
    const host = Sanitize.domainOf(domain);
    if (!host) return false;
    const state = await load(api);
    if (journal.src && state.applied.includes(journal.src)) return true;
    await settle(api, {...state.settings, exclusions: [...new Set([...state.settings.exclusions, host])].sort()}, journal, host);
    return true;
  }

  async function include(api, domain) {
    const state = await load(api);
    await api.storage.set({settings: {...state.settings, exclusions: state.settings.exclusions.filter(d => d !== domain)}});
  }

  // The synced-devices switch: turned off, the synced visits waiting to go never go
  async function setSynced(api, synced) {
    const state = await load(api);
    await settle(api, {...state.settings, synced: !!synced});
  }

  // Pause and resume: while paused nothing is read; a resume reads only from then on (floor: the one cutoff, kept
  // through every pairing after)
  async function setPaused(api, paused) {
    const state = await load(api);
    const now = api.now();
    const change = {settings: {...state.settings, paused: !!paused}};
    if (!paused) Object.assign(change, {floor: now, lastRead: now, cursor: null});
    await api.storage.set(change);
  }

  // Share browser history turned on: the last BACKFILL_DAYS the first time (read's floor, as pairing), after it was off
  // only from now (nothing from while it was off is ever read)
  async function historyOn(api) {
    const state = await load(api);
    const now = api.now();
    // On before (also mid-backfill, also before a new pairing): nothing from while it was off is read. One write: no
    // read runs between the new floor and the switch back on
    const resume = state.lastRead || state.history !== 'never' ? {floor: now, lastRead: now, cursor: null} : {};
    await api.storage.set({...resume, history: 'on'});
  }

  // Turned off: the visits still waiting never go (removals still do), and the popup's list empties
  async function historyOff(api) {
    const state = await load(api);
    await api.storage.set({ops: state.ops.filter(o => o.op !== 'visit'), recent: [], cursor: null, dropped: null, history: 'off'});
  }

  // A pairing code the Machine's Connections page showed ("ABCD-EFGH"): its 8 letters and digits, or null
  function pairCode(text) {
    const code = String(text || '').toUpperCase().replace(/[\s-]/g, '');
    return /^[A-HJ-NP-Z2-9]{8}$/.test(code) ? code : null;
  }

  // What this browser is called on the Machine's card: its name and system, never more
  function browserLabel(agent, brands) {
    const ua = String(agent || '');
    const names = (brands || []).map(b => b.brand);
    const name = names.includes('Microsoft Edge') || /Edg\//.test(ua) ? 'Edge' : names.includes('Brave') ? 'Brave'
      : /Firefox\//.test(ua) ? 'Firefox' : /OPR\//.test(ua) ? 'Opera' : /Vivaldi\//.test(ua) ? 'Vivaldi' : 'Chrome';
    const system = /Windows/.test(ua) ? 'Windows' : /Mac OS X|Macintosh/.test(ua) ? 'Mac' : /CrOS/.test(ua) ? 'ChromeOS'
      : /Linux/.test(ua) ? 'Linux' : '';
    return system ? name + ' on ' + system : name;
  }

  // Where uploads go. A hosted Machine's dashboard name can pass to another account later, so uploads never go there:
  // only to the Machine's own host its gate names (GET /_machine/upload-host over the person's sign-in), and it must
  // be another host under app.themachine.computer; any other answer (a 404 too) means no pairing. A Machine of their
  // own (never under app.themachine.computer) has no gate: its own address. {url} or {error}.
  async function uploadHost(api, machine) {
    if (!machine.hosted) return {url: machine.url};
    let response;
    try {
      response = await api.fetch(machine.origin + '/_machine/upload-host',
        {method: 'GET', credentials: 'include', cache: 'no-store', redirect: 'error'});
    } catch (e) {
      return {error: 'offline'};
    }
    if (response.status === 401 || response.status === 403) return {error: 'signed_out'};
    let data = {};
    try { data = await response.json(); } catch (e) { data = {}; }
    const host = String((data && data.host) || '').toLowerCase();
    return response.status === 200 && HOSTED.test(host) && host !== machine.host ? {url: 'https://' + host + '/'} : {error: 'machine'};
  }

  // Pairing: the code goes to the Machine, over the person's own sign-in there (the hosted account's, or Tailscale),
  // and comes back as this browser's token. A browser sends to one Machine: to switch, Disconnect first (its token
  // ends there). {link} or {error}.
  async function pair(api, address, code, label) {
    const machine = machineAddress(address);
    const clean = pairCode(code);
    if (!machine) return {error: 'address'};
    if (!clean) return {error: 'code'};
    const state = await load(api);
    if (!state.consent) return {error: 'consent'};
    if (state.link) return {error: 'paired'};
    const upload = await uploadHost(api, machine);  // first: a code is used once
    if (upload.error) return {error: upload.error};
    let response;
    try {
      response = await api.fetch(machine.url + 'api/browser/pair', {
        method: 'POST', credentials: 'include', cache: 'no-store', redirect: 'error', headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({code: clean, label: Sanitize.cut(String(label || ''), 60), control: controlled(api, state)}),
      });
    } catch (e) {
      return {error: 'offline'};
    }
    let data = {};
    try { data = await response.json(); } catch (e) { data = {}; }
    if (response.status === 403) return {error: 'signed_out'};
    if (response.status !== 200 || !KEY.test(data.token || '') || !/^br_[0-9a-f]{16}$/.test(data.id || '')) {
      return {error: data.error === 'unknown_code' ? 'code' : 'machine'};
    }
    // A yes to browsing gets browsing's own key (link.control: control.js's connection, never the history token)
    const control = controlled(api, state) && KEY.test(data.control || '') && data.control !== data.token ? data.control : null;
    const link = {machine: machine.url, upload: upload.url, device: data.id, token: data.token, control, label: String(label || ''), at: api.now()};
    const now = api.now();
    // History turned off before this pairing stays off until turned on, and the backfill never reaches back before the
    // last resume (floor: Share browser history or a pause; nothing from while it was off or paused goes, here either).
    // A new Machine has had none of this browser's visits; one paired with before keeps what it had (sentIndexFor)
    // The Machine paired with before that dropped what it kept (a change of its rules: backfill_days) gets it all
    // again, as far back as Chrome keeps it (CATCH_UP_DAYS), never before the floor (its first sharing, or a later
    // resume); any other pairing, the last BACKFILL_DAYS
    const before = state.sentFor === machineOf(upload.url) || Boolean((state.sentBy || {})[machineOf(upload.url)]);
    const days = before && Number.isInteger(data.backfill_days) ? Math.min(Math.max(data.backfill_days, BACKFILL_DAYS), CATCH_UP_DAYS) : BACKFILL_DAYS;
    const floor = Math.max(now - days * DAY, state.floor || 0);
    const index = sentIndexFor(state, machineOf(upload.url), now);
    await api.storage.set({link, floor, lastRead: 0, cursor: null, seen: {}, ops: [], ...index, sentFor: machineOf(upload.url),
      recent: [], status: {}, dropped: null, reconciled: now});
    return {link};
  }

  // Browsing turned on in a browser paired for its history only: a new code from the Machine's Connections page (the
  // owner's yes, over their sign-in there) and this browser's token give it browsing's own key; its history token
  // never could (the Machine refuses that). {link} or {error}.
  async function allowControl(api, code) {
    const clean = pairCode(code);
    if (!clean) return {error: 'code'};
    const state = await load(api);
    if (!paired(state) || !allowedLink(state.link)) return {error: 'paired'};
    if (!controlled(api, state)) return {error: 'consent'};
    let response;
    try {
      response = await api.fetch(state.link.machine + 'api/browser/pair', {
        method: 'POST', credentials: 'include', cache: 'no-store', redirect: 'error', headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({code: clean, control: true, token: state.link.token}),
      });
    } catch (e) {
      return {error: 'offline'};
    }
    let data = {};
    try { data = await response.json(); } catch (e) { data = {}; }
    if (response.status === 403) return {error: 'signed_out'};
    if (response.status !== 200 || data.id !== state.link.device || !KEY.test(data.control || '') || data.control === state.link.token) {
      return {error: data.error === 'unknown_code' ? 'code' : 'machine'};
    }
    const now = await load(api);  // as it is now: still the same pairing
    if (!now.link || now.link.device !== state.link.device) return {error: 'paired'};
    const link = {...now.link, control: data.control};
    await api.storage.set({link});
    return {link};
  }

  // One request to the Machine's upload address: the response, or null offline (or redirected: never followed)
  async function post(api, upload, token, body, mark) {
    try {
      return await api.fetch(upload + 'api/browser/history', {
        visits: body.ops.some(o => o.op === 'visit'),  // aborted when Share browser history goes off (background.js)
        mark,  // a send's own: refused at dispatch once Disconnect, Withdraw (or for visits, history off) came after it
        method: 'POST', credentials: 'omit', cache: 'no-store', redirect: 'error',  // the token is the key: no cookies
        headers: {'Content-Type': 'application/json', 'X-Browser-Token': token}, body: JSON.stringify(body),
      });
    } catch (e) {
      return null;
    }
  }

  // The Machine counted the batch: {accepted, left_out} adding up to the operations sent, and (a Machine that takes a
  // removal by its key) `removed`, the ids of the removals and clears it took. Anything else (a bare 200 from a proxy or
  // a captive portal) is not an answer, and the batch stays. The answer, or null.
  async function answer(response, sent) {
    if (!response || response.status !== 200) return null;
    let data = null;
    try { data = await response.json(); } catch (e) { return null; }
    const ok = !!data && Number.isInteger(data.accepted) && Number.isInteger(data.left_out) && data.accepted >= 0 &&
      data.left_out >= 0 && data.accepted + data.left_out === sent;
    return ok ? data : null;
  }
  // Takes a removal by its key: says so in every answer. A Machine from before doesn't, and would leave one out
  // ({accepted: 0, left_out: 1}): its removals wait here, and the settings say it needs an update.
  const keyed = data => Array.isArray(data.removed) && data.removed.every(id => typeof id === 'string');

  // The extension's Disconnect (and Withdraw): the Machine ends this browser's token (an upload saying "end", with the
  // removals not sent yet), and the extension forgets the pairing and the visits waiting (what was removed stays
  // forgotten here). Offline, or without the Machine's answer, the ending waits (revokes: one per Machine paired, never
  // overwritten) and goes again on its own until it lands; the settings page says so.
  async function unpair(api) {
    await migrate(api);
    const state = await load(api);
    const revokes = {...state.revokes};
    const link = state.link;
    if (link && link.token && link.upload && !revokes[link.device]) {
      revokes[link.device] = {upload: link.upload, token: link.token, host: hostOf(link.machine), at: api.now(),
        ops: state.ops.filter(o => o.op !== 'visit'), ...state.status.keys === true && {keys: true}};
    }
    await api.storage.set({link: null, ops: [], cursor: null, recent: [], seen: {}, status: {}, dropped: null, revokes});
    return Object.keys(revokes).length ? retryRevoke(api) : true;
  }

  // The endings still to tell a Machine: true once all landed (or a Machine no longer knew the token). Each ending
  // first sends its removals in bounded batches, saving what was counted after each, then an empty batch with end.
  async function retryRevoke(api) {
    await migrate(api);
    const state = await load(api);
    for (const [device, first] of Object.entries(state.revokes)) {
      let revoke = first;
      if (!machineAddress(revoke.upload)) { await keepRevoke(api, device, null); continue; }  // an address refused now: never again
      for (let round = 0; round < BATCHES_PER_FLUSH * 4; round++) {
        const ops = revoke.ops || [];
        // Its removals go only to a Machine that takes them by key: asked first with an empty batch. One from before
        // keeps the ending waiting, its removals with it (the settings say the Machine needs an update)
        const removals = ops.some(o => o.op === 'remove');
        const asking = removals && revoke.keys !== true;
        const body = asking ? {ops: []} : ops.length ? pack({ops, settings: {}}, BATCH_MAX) : {ops: [], end: true};
        if (!asking && ops.length && !body.ops.length) {  // one removal the Machine could never take: set aside
          revoke = await keepRevoke(api, device, {...revoke, ops: ops.slice(1)}, 1);
          continue;
        }
        const response = await post(api, revoke.upload, revoke.token, body);
        if (response && (response.status === 401 || response.status === 410)) {
          // The token ended on the Machine first: never sent again, and its removals not taken are said not to have reached it
          if (removalsIn(revoke.ops)) await noteMissed(api, revoke.host, 'failed');
          await keepRevoke(api, device, null);
          break;
        }
        const data = await answer(response, body.ops.length);
        if (!data) break;
        if (asking) {
          revoke = await keepRevoke(api, device, {...revoke, keys: keyed(data)});
          if (!keyed(data)) break;
          continue;
        }
        if (body.end) { await keepRevoke(api, device, null); break; }
        if (removals && !keyed(data)) { await keepRevoke(api, device, {...revoke, keys: false}); break; }  // not the Machine it was
        if (partialIn(data, body.ops)) await noteMissed(api, revoke.host, 'partial');
        const took = new Set(keyed(data) ? data.removed : []);
        const sent = new Set(body.ops.filter(o => o.op !== 'remove_site' || took.has(o.id)).map(o => o.id));
        const aside = body.ops.filter(o => o.op === 'remove' && !took.has(o.id)).length;
        const pendingSite = body.ops.some(o => o.op === 'remove_site' && !took.has(o.id));
        const skipSites = pendingSite && data.site_removals !== true;
        const remaining = ops.filter(o => !sent.has(o.id) && !(skipSites && o.op === 'remove_site'));
        revoke = await keepRevoke(api, device, {...revoke, ops: remaining}, aside, skipSites);
        if (pendingSite && !skipSites) break;
      }
    }
    return !Object.keys((await load(api)).revokes).length;
  }

  // Saves one ending's progress (null: it landed), leaving any other ending that came meanwhile as it is
  // A Machine removals didn't (all) reach: the site warning covers other misses too, and 'failed' stays over 'partial'
  function missedWith(state, host, kind) {
    const previous = state.missed[host];
    const keep = previous === 'site' || previous === 'failed' && kind !== 'site';
    return {missed: {...state.missed, [host]: keep ? previous : kind}};
  }
  const removalsIn = ops => (ops || []).some(o => o.op === 'remove' || o.op === 'clear' || o.op === 'remove_site');
  const partialIn = (data, ops) => Array.isArray(data.partial) && ops.some(o => o.op === 'clear' && data.partial.includes(o.id));

  async function noteMissed(api, host, kind) {
    await api.storage.set(missedWith(await load(api), host, kind));
  }

  async function clearMissed(api) {
    await api.storage.set({missed: {}});
  }

  async function keepRevoke(api, device, revoke, setAside = 0, skippedSites = false) {
    const state = await load(api);
    const revokes = {...state.revokes};
    if (revoke) revokes[device] = revoke; else delete revokes[device];
    await api.storage.set({revokes, ...setAside && {quarantined: state.quarantined + setAside},
      ...skippedSites && missedWith(state, revoke.host, 'site')});
    return revoke;
  }

  // Firefox takes no port in a permission's match pattern (it matches every port), so there a Machine on :8443 gets its
  // host's pattern; machineAddress still allows only 443 and 8443. Chrome keeps the port.
  const PORTLESS = typeof location === 'object' && location.protocol === 'moz-extension:';

  // The host permission a Machine's address needs (an origin or any URL on it): https://host[:port]/*
  function originPattern(address) {
    try {
      const url = new URL(address);
      return (PORTLESS ? url.protocol + '//' + url.hostname : url.origin) + '/*';
    } catch (e) { return null; }
  }

  // The Machine addresses this extension still needs to reach: the paired one's and each ending still to tell. Every
  // other address permission it was given (a Machine of the person's own) is given back.
  function neededOrigins(state) {
    const urls = [state.link && state.link.machine, state.link && state.link.upload, ...Object.values(state.revokes).map(r => r.upload)];
    return [...new Set(urls.filter(Boolean).map(originPattern).filter(Boolean))];
  }

  function releasable(granted, state) {
    const needed = new Set([...neededOrigins(state), ...MANIFEST_ORIGINS]);
    return (granted || []).filter(o => !needed.has(o));
  }

  function backoff(failures, retryAfter) {
    if (retryAfter > 0) return Math.min(retryAfter, 3600) * 1000;
    return Math.min(60, Math.pow(2, Math.max(0, failures - 1))) * 60 * 1000;
  }

  // The next batch: removals and clears first, in their order, then visits in theirs, at most `size` operations and
  // BATCH_BYTES of JSON (UTF-8). A visit never goes before a removal waiting: when one doesn't fit, no visit goes in
  // this batch; and each visit is checked against what was removed here once more as it is packed. Paused: no visit
  // goes, removals still do. A Machine from before key removals: they wait here, and visits still go.
  function pack(state, size, keys = true, sites = true) {
    const body = {ops: []};
    let used = bytes(JSON.stringify({...body, synced: true}));
    const add = op => {
      const more = bytes(JSON.stringify(op)) + 1;
      if (body.ops.length >= size || used + more > BATCH_BYTES) return false;
      body.ops.push(op);
      used += more;
      return true;
    };
    let held = false;
    for (const stored of state.ops) {
      if (stored.op === 'visit') continue;
      if (stored.op === 'remove' && !keys) continue;  // only to a Machine that takes them by their key: they wait
      if (stored.op === 'remove_site' && !sites) continue;
      // A removal leaves by its keys alone (migrate made every one so): never an address
      const op = stored.op !== 'remove' ? stored : stored.key
        ? {id: stored.id, op: 'remove', key: stored.key, ...stored.del && {del: stored.del}, at_ms: stored.at_ms} : null;
      if (op && !add(op)) { held = true; break; }
    }
    for (const stored of held || state.settings.paused ? [] : state.ops) {
      if (stored.op !== 'visit') continue;
      const op = recleaned(stored, state);  // as it's cleaned now
      if (!op || isForgotten(state, op)) continue;
      if (!add(op)) break;
    }
    return {ops: body.ops, synced: !!state.settings.synced};
  }

  // Whether the person said yes to browsing in this browser (the Machine lets it browse only then): consent version
  // CONTROL_CONSENT, where browsing exists (api.control; never in Firefox)
  function controlled(api, state) {
    return !!(api.control && state.consent && state.consent.version >= CONTROL_CONSENT);
  }

  // Sends what waits, BATCHES_PER_FLUSH batches at most; an empty batch once an hour says the browser is still there.
  // The settings are read again before each request, and what they no longer allow leaves the stream first.
  // Returns the status it kept.
  async function flush(api) {
    await migrate(api);
    const mark = api.mark ? api.mark() : undefined;  // this send's: see post
    let size = null;
    for (let round = 0; round < BATCHES_PER_FLUSH; round++) {
      const state = await load(api);
      if (!paired(state)) return state.status;
      const now = api.now();
      if (!allowedLink(state.link)) {
        // Paired before an address like this was refused (machineAddress): forgotten here, and nothing goes there again,
        // not even the ending (whoever answers there may not be the person's Machine)
        const status = {ended: 'address', ended_at: now};
        await api.storage.set({link: null, ops: [], cursor: null, recent: [], seen: {}, status});
        return status;
      }
      if (state.status.wait_until && state.status.wait_until > now) return state.status;
      if (api.halted && api.halted()) return state.status;  // Disconnect or Withdraw pressed: nothing more goes
      // A removal waiting behind this send to be kept (background.js removing): it goes first, this send stops here
      if (api.pending && api.pending()) return state.status;
      const sharing = !api.sharing || await api.sharing();  // Share browser history off meanwhile: no visit goes
      const ops = state.ops.map(o => o.op !== 'visit' ? o : sharing && allowed(o, state.settings) ? recleaned(o, state) : null).filter(Boolean);
      if (ops.length !== state.ops.length || ops.some((o, i) => o !== state.ops[i])) {
        state.ops = ops;
        await api.storage.set({ops});
      }
      size = size || Math.min(BATCH_MAX, state.status.batch || BATCH_MAX);
      const keys = state.status.keys === true;
      const sites = state.status.sites !== false;
      const consent = state.consent.version >= PREPARE_CONSENT ? PREPARE_CONSENT : 0;
      const body = {...pack(state, size, keys, sites), control: controlled(api, state), ...consent && {consent_version: consent}};
      const empty = !body.ops.length;
      // Removals waiting and the Machine not heard yet (or not since): an empty batch asks whether it takes them by key
      const ask = !keys && state.status.keys === undefined && state.ops.some(o => o.op === 'remove');
      // An empty batch: once an hour, or to tell the Machine a new yes or no to browsing (control)
      if (empty && !(ask && round === 0) && state.status.control === body.control &&
          (state.status.consent_version || 0) === consent &&
          (round > 0 || (state.status.last_sent && now - state.status.last_sent < HEARTBEAT))) break;
      if (api.halted && api.halted()) return state.status;  // pressed while this batch was made: it stays here
      // Counted as sent before it goes: if the answer never comes, a removal of these addresses still reaches the Machine
      const going = body.ops.filter(o => o.op === 'visit');
      if (going.length) {
        await markSent(state, going, now, api.sentMax);  // (a test's smaller cap)
        await api.storage.set({sent: state.sent, sentAll: state.sentAll, sentCut: state.sentCut});
      }
      // At dispatch: Disconnect, Withdraw or Share browser history off pressed meanwhile stops it here (and an upload
      // already on its way is aborted at the click, background.js)
      if (api.halted && api.halted()) return state.status;
      if (going.length && api.sharing && !await api.sharing()) continue;  // the next round leaves its visits out
      if (api.pending && api.pending()) return state.status;  // one came while it was packed: it goes first
      const response = await post(api, state.link.upload, state.link.token, body, mark);
      const data = await answer(response, body.ops.length);
      if (data) {
        const after = await load(api);  // as it is now: only what was sent leaves
        const takes = keyed(data);
        // A removal leaves the stream only once the Machine said it took it; one a Machine that takes them left out
        // anyway it never will (set aside, holding up nothing)
        const took = new Set(takes ? data.removed : []);
        const sent = new Set(body.ops.filter(o => !['remove', 'remove_site'].includes(o.op) || took.has(o.id)).map(o => o.id));
        // (an answer without `removed`: a Machine from before, its left_out never counts as done; they wait)
        const aside = takes ? body.ops.filter(o => o.op === 'remove' && !took.has(o.id)).map(o => o.id) : [];
        for (const id of aside) sent.add(id);
        const went = body.ops.filter(o => o.op === 'visit');
        const visits = went.filter(o => after.ops.some(a => a.id === o.id));
        await api.storage.set({
          ops: after.ops.filter(o => !sent.has(o.id)), seq: after.seq, sent: after.sent, sentAll: after.sentAll, sentCut: after.sentCut,
          recent: [...visits.reverse().map(({url, title, at_ms, del}) => ({url, title, at_ms, del})), ...after.recent].slice(0, RECENT_MAX),
          status: {last_sent: now, batch: size, control: body.control, keys: takes, sites: data.site_removals === true,
            ...consent && {consent_version: consent}, ...typeof data.others === 'boolean' && {others: data.others}},
          ...aside.length && {quarantined: after.quarantined + aside.length},
          ...partialIn(data, body.ops) && missedWith(after, hostOf(state.link.machine), 'partial'),
        });
        if (empty && !(takes && !keys && after.ops.some(o => o.op === 'remove')) &&
            !(data.site_removals && !sites && after.ops.some(o => o.op === 'remove_site'))) break;
        continue;
      }
      if (response && (response.status === 401 || response.status === 410)) {
        // The Machine doesn't know this browser any more (removed, or Browser history disconnected): forget the token
        // (its removals not taken can't go any more: the settings say they didn't reach it)
        const status = {ended: response.status === 410 ? 'turned_off' : 'unknown_browser', ended_at: now};
        const after = await load(api);
        await api.storage.set({link: null, ops: [], cursor: null, status,
          ...removalsIn(after.ops) && missedWith(after, hostOf(state.link.machine), 'failed')});
        return status;
      }
      if (response && (response.status === 413 || response.status === 400) && body.ops.length > 1) {
        size = Math.max(1, Math.floor(body.ops.length / 2));  // smaller batches, at once
        await api.storage.set({status: {...state.status, batch: size}});
        continue;
      }
      if (response && (response.status === 413 || response.status === 400) && body.ops.length === 1) {
        const one = body.ops[0].id;  // the Machine can't take this one: it never will, and it holds up none behind it
        await api.storage.set({ops: state.ops.filter(o => o.id !== one), quarantined: state.quarantined + 1});
        continue;
      }
      let retryAfter = 0;
      if (response) {
        try { retryAfter = Number((await response.json()).retry_after) || 0; } catch (e) { retryAfter = 0; }
        if (!retryAfter) retryAfter = Number(response.headers && response.headers.get && response.headers.get('Retry-After')) || 0;
      }
      const failures = (state.status.failures || 0) + 1;
      const status = {...state.status, failures, error: response ? 'http_' + response.status : 'offline',
        wait_until: now + backoff(failures, retryAfter)};
      await api.storage.set({status});
      return status;
    }
    return (await load(api)).status;
  }

  const api = {PREPARE_CONSENT, noteMachine, releaseMachine, purgeMachine, load, migrate, sentIndexFor, paired, ready, allowedLink, item, allowed, read, noteRemoved, forget, exclude, include, setSynced, setPaused, historyOn, historyOff, flush, urlKey,
    backoff, prune, pack, pair, allowControl, unpair, retryRevoke, clearMissed, noteMissed, originPattern, neededOrigins, releasable, uploadHost, pairCode, machineAddress, browserLabel,
    BATCH_MAX, BATCH_BYTES, QUEUE_MAX, URL_MAX, BACKFILL_DAYS, HEARTBEAT, SKIP_TRANSITIONS, URLS_PER_READ, RECONCILE_EVERY, RECONCILE_URLS};
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.Sync = api;
})(typeof self !== 'undefined' ? self : this);
