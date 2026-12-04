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
  const RECENT_MAX = 50;
  const BACKFILL_DAYS = 7;
  const OVERLAP = 15 * 60 * 1000;
  const HEARTBEAT = 3600 * 1000;
  const BATCHES_PER_FLUSH = 10;
  // Frames inside a page and reloads are not visits of their own
  const SKIP_TRANSITIONS = ['auto_subframe', 'manual_subframe', 'reload'];
  const DEFAULTS = {paused: false, synced: true, exclusions: []};
  const KEYS = ['consent', 'link', 'settings', 'seen', 'ops', 'seq', 'forgotten', 'cursor', 'lastRead', 'floor', 'recent',
    'status', 'dropped', 'revokes', 'reconciled', 'quarantined'];
  const MANIFEST_ORIGINS = ['https://*.app.themachine.computer/*'];
  const HOSTED = /^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.app\.themachine\.computer$/;
  // Under themachine.computer a deeper name is a tenant's or the cloud's: <name>.mcp.themachine.computer ends TLS on
  // that tenant's own Machine (docs/ai-connections.md, "Where it runs"), so only a hosted dashboard (HOSTED) is taken
  // there. A name right under it (my.themachine.computer) is a DNS record the cloud's operators make by hand (no
  // wildcard, no tenant makes one): a self-hosted Machine's, unless it is one the cloud serves itself (CLOUD_NAMES).
  const ZONE = 'themachine.computer';
  const CLOUD_NAMES = ['www', 'app', 'mcp', 'api', 'network', 'network2', 'relay', 'mail'];
  const bytes = text => new TextEncoder().encode(text).length;

  async function load(api) {
    const got = await api.storage.get(KEYS);
    return {
      floor: got.floor || 0, cursor: got.cursor || null,
      consent: got.consent || null, link: got.link || null, settings: {...DEFAULTS, ...(got.settings || {})},
      seen: got.seen || {}, ops: got.ops || [], seq: got.seq || 0, forgotten: got.forgotten || {urls: {}, all: 0},
      lastRead: got.lastRead || 0, recent: got.recent || [], status: got.status || {},
      dropped: got.dropped || null, revokes: got.revokes || {}, reconciled: got.reconciled || 0, quarantined: got.quarantined || 0,
    };
  }

  // A new operation's id: stable from here until the Machine counts it, never the same twice in this browser
  function opId(state) {
    state.seq += 1;
    return 'o' + state.seq.toString(36);
  }

  function isForgotten(state, url, at) {
    return at <= Math.max(state.forgotten.all || 0, state.forgotten.urls[url] || 0);
  }

  // Removals a backfill must respect for SEEN_DAYS (older visits are never read again), the newest FORGOTTEN_MAX
  function pruneForgotten(forgotten, now) {
    const urls = Object.entries(forgotten.urls).filter(([, at]) => at >= now - SEEN_DAYS * DAY)
      .sort((a, b) => b[1] - a[1]).slice(0, FORGOTTEN_MAX);
    return {urls: Object.fromEntries(urls), all: forgotten.all >= now - SEEN_DAYS * DAY ? forgotten.all : 0};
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

  // One visit as it leaves the browser (its id comes when it joins the stream), or null when it stays: left out by
  // the rules, too long for the Machine, or removed before
  function item(rawUrl, rawTitle, visit, state) {
    if (SKIP_TRANSITIONS.includes(visit.transition)) return null;
    if (visit.isLocal === false && !state.settings.synced) return null;
    const clean = Sanitize.clean(rawUrl, {exclusions: state.settings.exclusions, machineHosts: machineHosts(state.link)});
    if (clean.drop || clean.url.length > URL_MAX) return null;
    const at = Math.round(visit.visitTime);
    if (isForgotten(state, clean.url, at)) return null;
    return {op: 'visit', url: clean.url, title: Sanitize.title(rawTitle, clean), at_ms: at,
      transition: String(visit.transition || '').slice(0, 40), synced: visit.isLocal === false};
  }

  // Whether a stored visit may still leave under the settings as they are now (the synced switch, excluded sites)
  function allowed(entry, settings) {
    if (entry.synced && !settings.synced) return false;
    const host = hostOf(entry.url);
    return !settings.exclusions.some(d => Sanitize.underDomain(host, d));
  }

  function prune(seen, now) {
    const keys = Object.keys(seen);
    for (const k of keys) if (seen[k] < now - SEEN_DAYS * DAY) delete seen[k];
    const left = Object.keys(seen);
    if (left.length > SEEN_MAX) left.sort((a, b) => seen[a] - seen[b]).slice(0, left.length - SEEN_MAX).forEach(k => delete seen[k]);
  }

  // The visits of these pages not seen yet, from `oldest` on, into the stream. A page whose visits can't be read is
  // skipped alone. Returns how many joined.
  async function take(api, state, pages, oldest) {
    let added = 0;
    for (const page of pages) {
      try {
        if (Sanitize.clean(page.url, {exclusions: state.settings.exclusions}).drop) continue;  // never asked for its visits
        const visits = await api.history.getVisits({url: page.url});
        for (const v of visits) {
          const id = String(v.visitId);
          if (v.visitTime < oldest || state.seen[id]) continue;
          state.seen[id] = v.visitTime;
          const one = item(page.url, page.title, v, state);
          if (one) { state.ops.push({id: opId(state), ...one}); added++; }
        }
      } catch (e) {
        continue;
      }
    }
    return added;
  }

  // A read: the next URLS_PER_READ addresses of the window since the last read (the first goes back BACKFILL_DAYS),
  // newest first. The cursor keeps where it is, so a long backfill goes on from there and never reads the same
  // addresses again. Once the window is done, every RECONCILE_EVERY: the last SEEN_DAYS - 1 days again, at most
  // RECONCILE_URLS addresses, for visits synced late with older times. Returns how many visits it queued.
  async function read(api) {
    const state = await load(api);
    if (!ready(state)) return 0;
    const now = api.now();
    const cursor = state.cursor || {from: state.lastRead ? state.lastRead - OVERLAP : now - BACKFILL_DAYS * DAY, to: now, started: now};
    const found = await api.history.search({text: '', startTime: cursor.from, endTime: cursor.to, maxResults: URLS_PER_READ});
    // A visit Chrome synced late from another device keeps its own time: any not seen yet back to the floor (pairing's
    // backfill, or the end of a pause: nothing from a pause is ever read), at most SEEN_DAYS - 1 days
    const oldest = Math.max(state.floor || now - BACKFILL_DAYS * DAY, now - (SEEN_DAYS - 1) * DAY);
    let added = await take(api, state, found, oldest);
    let next = null;
    if (found.length >= URLS_PER_READ) {  // more in this window: on from the oldest address it gave
      const low = Math.min(...found.map(p => p.lastVisitTime || cursor.to));
      const to = low < cursor.to ? low : cursor.to - 1;
      next = to > cursor.from ? {...cursor, to} : null;
    }
    const change = {seen: state.seen, cursor: next};
    if (!next) change.lastRead = cursor.started;
    if (!next && now - state.reconciled >= RECONCILE_EVERY) {
      const late = await api.history.search({text: '', startTime: oldest, endTime: now, maxResults: RECONCILE_URLS});
      added += await take(api, state, late, oldest);
      change.reconciled = now;
    }
    trim(state, now, change);
    prune(state.seen, now);
    await api.storage.set({...change, ops: state.ops, seq: state.seq});
    return added;
  }

  // These cleaned addresses, removed at `now`: their visits waiting leave the stream, a removal joins it, and they are
  // forgotten here up to now. One longer than the Machine takes was never sent: it is counted (quarantined), not sent.
  function removeUrls(state, urls, now) {
    const fits = urls.filter(u => u && u.length <= URL_MAX);
    state.quarantined += urls.length - fits.length;
    const gone = new Set(fits);
    state.ops = state.ops.filter(o => !((o.op === 'visit' || o.op === 'remove') && gone.has(o.url)));
    state.recent = state.recent.filter(r => !gone.has(r.url));
    for (const url of gone) {
      state.ops.push({id: opId(state), op: 'remove', url, at_ms: now});
      state.forgotten.urls[url] = now;
    }
    state.forgotten = pruneForgotten(state.forgotten, now);
  }

  function saveRemoved(api, state) {
    return api.storage.set({ops: state.ops, seq: state.seq, recent: state.recent, forgotten: state.forgotten, quarantined: state.quarantined});
  }

  // onVisitRemoved: the Machine forgets those addresses too (or everything, when all history was cleared)
  async function noteRemoved(api, removed) {
    const state = await load(api);
    if (!state.link || !removed) return;
    const now = api.now();
    if (removed.allHistory) {
      state.ops = [{id: opId(state), op: 'clear', at_ms: now}];  // it covers every operation before it
      state.recent = [];
      state.forgotten = {urls: {}, all: now};
    } else {
      const urls = [];
      for (const u of removed.urls || []) {
        try { urls.push(Sanitize.clean(u, {}).url); } catch (e) { state.quarantined++; }
      }
      removeUrls(state, urls.filter(Boolean), now);
    }
    await saveRemoved(api, state);
  }

  // The popup's Remove: this address leaves the Machine (and the stream); the browser's own history stays as it is,
  // and a backfill after pairing again leaves it out
  async function forget(api, url) {
    const state = await load(api);
    if (!state.link) return;
    removeUrls(state, [Sanitize.clean(url, {}).url || String(url || '')], api.now());
    await saveRemoved(api, state);
  }

  // Settings changed: what waits and what was sent under the old ones follows the new ones. Visits that may no longer
  // leave leave the stream; those of an excluded site already sent are removed from the Machine too.
  async function settle(api, settings) {
    const state = await load(api);
    const excluded = r => settings.exclusions.some(d => Sanitize.underDomain(hostOf(r.url), d));
    const sent = state.recent.filter(excluded).map(r => r.url);
    state.ops = state.ops.filter(o => o.op !== 'visit' || allowed(o, settings));
    if (state.link && sent.length) removeUrls(state, sent, api.now());
    state.recent = state.recent.filter(r => !excluded(r));
    await api.storage.set({settings, ops: state.ops, seq: state.seq, recent: state.recent, forgotten: state.forgotten,
      quarantined: state.quarantined});
  }

  // The popup's Exclude site: nothing from that domain leaves the browser again, and what was sent of it is removed
  async function exclude(api, domain) {
    const host = Sanitize.domainOf(domain);
    if (!host) return false;
    const state = await load(api);
    await settle(api, {...state.settings, exclusions: [...new Set([...state.settings.exclusions, host])].sort()});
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

  // Pause and resume: while paused nothing is read; a resume reads only from then on
  async function setPaused(api, paused) {
    const state = await load(api);
    const now = api.now();
    const change = {settings: {...state.settings, paused: !!paused}};
    if (!paused) Object.assign(change, {floor: now, lastRead: now, cursor: null});
    await api.storage.set(change);
  }

  // The Machine's address the person typed (as mobile/www/machine-url.js reads one): a hosted Machine
  // (https://<name>.app.themachine.computer/) or their own https address on 443 or 8443, with its path (under
  // themachine.computer only one label deep and not the cloud's: ZONE). {url, origin, hosted} or null.
  function machineAddress(input) {
    let text = String(input || '').trim();
    if (!text) return null;
    if (!/^[a-z][a-z0-9+.-]*:\/\//i.test(text)) text = 'https://' + text;
    let url;
    try { url = new URL(text); } catch (e) { return null; }
    if (url.protocol !== 'https:' || url.username || url.password || (url.port && url.port !== '8443')) return null;
    const host = url.hostname.toLowerCase();
    const labels = host.split('.');
    if (HOSTED.test(host)) return url.port ? null : {url: 'https://' + host + '/', origin: 'https://' + host, host, hosted: true};
    const zoned = host === ZONE || host.endsWith('.' + ZONE);
    if (zoned && (labels.length !== 3 || CLOUD_NAMES.includes(labels[0]))) return null;
    if (labels.length < 2 ||
        !labels.every(l => /^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?$/.test(l)) || !/^[a-z]{2,63}$/.test(labels[labels.length - 1])) return null;
    let path = url.pathname || '/';
    if (!path.endsWith('/')) path += '/';
    if (!/^\/(?:[A-Za-z0-9._~-]+\/)*$/.test(path)) return null;
    const origin = 'https://' + host + (url.port ? ':' + url.port : '');
    return {url: origin + path, origin, host, hosted: false};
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
        body: JSON.stringify({code: clean, label: Sanitize.cut(String(label || ''), 60)}),
      });
    } catch (e) {
      return {error: 'offline'};
    }
    let data = {};
    try { data = await response.json(); } catch (e) { data = {}; }
    if (response.status === 403) return {error: 'signed_out'};
    if (response.status !== 200 || !/^tmbr1_[A-Za-z0-9_-]{43}$/.test(data.token || '') || !/^br_[0-9a-f]{16}$/.test(data.id || '')) {
      return {error: data.error === 'unknown_code' ? 'code' : 'machine'};
    }
    const link = {machine: machine.url, upload: upload.url, device: data.id, token: data.token, label: String(label || ''), at: api.now()};
    const now = api.now();
    await api.storage.set({link, floor: now - BACKFILL_DAYS * DAY, lastRead: 0, cursor: null, seen: {}, ops: [],
      recent: [], status: {}, dropped: null, reconciled: now});
    return {link};
  }

  // One request to the Machine's upload address: the response, or null offline (or redirected: never followed)
  async function post(api, upload, token, body) {
    try {
      return await api.fetch(upload + 'api/browser/history', {
        method: 'POST', credentials: 'omit', cache: 'no-store', redirect: 'error',  // the token is the key: no cookies
        headers: {'Content-Type': 'application/json', 'X-Browser-Token': token}, body: JSON.stringify(body),
      });
    } catch (e) {
      return null;
    }
  }

  // The Machine counted the batch: {accepted, left_out} adding up to the visits sent. Anything else (a bare 200 from a
  // proxy or a captive portal) is not an answer, and the batch stays.
  async function counted(response, sent) {
    if (!response || response.status !== 200) return false;
    let data = null;
    try { data = await response.json(); } catch (e) { return false; }
    return !!data && Number.isInteger(data.accepted) && Number.isInteger(data.left_out) && data.accepted >= 0 &&
      data.left_out >= 0 && data.accepted + data.left_out === sent;
  }

  // The extension's Disconnect (and Withdraw): the Machine ends this browser's token (an upload saying "end", with the
  // removals not sent yet), and the extension forgets the pairing and the visits waiting (what was removed stays
  // forgotten here). Offline, or without the Machine's answer, the ending waits (revokes: one per Machine paired, never
  // overwritten) and goes again on its own until it lands; the settings page says so.
  async function unpair(api) {
    const state = await load(api);
    const revokes = {...state.revokes};
    const link = state.link;
    if (link && link.token && link.upload && !revokes[link.device]) {
      revokes[link.device] = {upload: link.upload, token: link.token, host: hostOf(link.machine), at: api.now(),
        ops: state.ops.filter(o => o.op !== 'visit')};
    }
    await api.storage.set({link: null, ops: [], cursor: null, recent: [], seen: {}, status: {}, dropped: null, revokes});
    return Object.keys(revokes).length ? retryRevoke(api) : true;
  }

  // The endings still to tell a Machine: true once all landed (or a Machine no longer knew the token). Each ending
  // first sends its removals in bounded batches, saving what was counted after each, then an empty batch with end.
  async function retryRevoke(api) {
    const state = await load(api);
    for (const [device, first] of Object.entries(state.revokes)) {
      let revoke = first;
      if (!machineAddress(revoke.upload)) { await keepRevoke(api, device, null); continue; }  // an address refused now: never again
      for (let round = 0; round < BATCHES_PER_FLUSH * 4; round++) {
        const ops = revoke.ops || [];
        const body = ops.length ? pack({ops, settings: {}}, BATCH_MAX) : {ops: [], end: true};
        if (ops.length && !body.ops.length) {  // one removal the Machine could never take: set aside
          revoke = await keepRevoke(api, device, {...revoke, ops: ops.slice(1)}, 1);
          continue;
        }
        const response = await post(api, revoke.upload, revoke.token, body);
        if (response && (response.status === 401 || response.status === 410)) { await keepRevoke(api, device, null); break; }
        if (!await counted(response, body.ops.length)) break;
        if (body.end) { await keepRevoke(api, device, null); break; }
        const sent = new Set(body.ops.map(o => o.id));
        revoke = await keepRevoke(api, device, {...revoke, ops: ops.filter(o => !sent.has(o.id))});
      }
    }
    return !Object.keys((await load(api)).revokes).length;
  }

  // Saves one ending's progress (null: it landed), leaving any other ending that came meanwhile as it is
  async function keepRevoke(api, device, revoke, setAside = 0) {
    const state = await load(api);
    const revokes = {...state.revokes};
    if (revoke) revokes[device] = revoke; else delete revokes[device];
    await api.storage.set({revokes, ...setAside && {quarantined: state.quarantined + setAside}});
    return revoke;
  }

  // Firefox takes no port in a permission's match pattern (it matches every port), so there a Machine on :8443 gets its
  // host's pattern; machineAddress still allows only 443 and 8443. Chrome keeps the port.
  const PORTLESS = typeof location === 'object' && location.protocol === 'moz-extension:';

  // The host permission a Machine's address needs (an origin or any URL on it): https://host[:port]/*
  function originPattern(address, portless = PORTLESS) {
    try {
      const url = new URL(address);
      return (portless ? url.protocol + '//' + url.hostname : url.origin) + '/*';
    } catch (e) { return null; }
  }

  // The Machine addresses this extension still needs to reach: the paired one's and each ending still to tell. Every
  // other address permission it was given (a Machine of the person's own) is given back.
  function neededOrigins(state, portless = PORTLESS) {
    const urls = [state.link && state.link.machine, state.link && state.link.upload, ...Object.values(state.revokes).map(r => r.upload)];
    return [...new Set(urls.filter(Boolean).map(u => originPattern(u, portless)).filter(Boolean))];
  }

  function releasable(granted, state, portless = PORTLESS) {
    const needed = new Set([...neededOrigins(state, portless), ...MANIFEST_ORIGINS]);
    return (granted || []).filter(o => !needed.has(o));
  }

  function backoff(failures, retryAfter) {
    if (retryAfter > 0) return Math.min(retryAfter, 3600) * 1000;
    return Math.min(60, Math.pow(2, Math.max(0, failures - 1))) * 60 * 1000;
  }

  // The next batch: the stream in its order, at most `size` operations and BATCH_BYTES of JSON (UTF-8). Paused: no
  // visit goes, removals still do.
  function pack(state, size) {
    const body = {ops: [], synced: !!state.settings.synced};
    let used = bytes(JSON.stringify(body));
    for (const op of state.ops) {
      if (body.ops.length >= size) break;
      if (op.op === 'visit' && state.settings.paused) continue;
      const more = bytes(JSON.stringify(op)) + 1;
      if (used + more > BATCH_BYTES) break;
      body.ops.push(op);
      used += more;
    }
    return body;
  }

  // Sends what waits, BATCHES_PER_FLUSH batches at most; an empty batch once an hour says the browser is still there.
  // The settings are read again before each request, and what they no longer allow leaves the stream first.
  // Returns the status it kept.
  async function flush(api) {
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
      const ops = state.ops.filter(o => o.op !== 'visit' || allowed(o, state.settings));
      if (ops.length !== state.ops.length) {
        state.ops = ops;
        await api.storage.set({ops});
      }
      size = size || Math.min(BATCH_MAX, state.status.batch || BATCH_MAX);
      const body = pack(state, size);
      const empty = !body.ops.length;
      if (empty && (round > 0 || (state.status.last_sent && now - state.status.last_sent < HEARTBEAT))) break;
      const response = await post(api, state.link.upload, state.link.token, body);
      if (await counted(response, body.ops.length)) {
        const after = await load(api);  // as it is now: only what was sent leaves
        const sent = new Set(body.ops.map(o => o.id));
        const visits = body.ops.filter(o => o.op === 'visit' && after.ops.some(a => a.id === o.id));
        await api.storage.set({
          ops: after.ops.filter(o => !sent.has(o.id)),
          recent: [...visits.reverse().map(({url, title, at_ms}) => ({url, title, at_ms})), ...after.recent].slice(0, RECENT_MAX),
          status: {last_sent: now, batch: size},
        });
        if (empty) break;
        continue;
      }
      if (response && (response.status === 401 || response.status === 410)) {
        // The Machine doesn't know this browser any more (removed, or Browser history disconnected): forget the token
        const status = {ended: response.status === 410 ? 'turned_off' : 'unknown_browser', ended_at: now};
        await api.storage.set({link: null, ops: [], cursor: null, status});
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

  const api = {load, paired, ready, item, allowed, read, noteRemoved, forget, exclude, include, setSynced, setPaused, flush,
    backoff, prune, pack, pair, unpair, retryRevoke, originPattern, neededOrigins, releasable, uploadHost, pairCode, machineAddress, browserLabel,
    BATCH_MAX, BATCH_BYTES, QUEUE_MAX, URL_MAX, BACKFILL_DAYS, HEARTBEAT, SKIP_TRANSITIONS, URLS_PER_READ, RECONCILE_EVERY, RECONCILE_URLS};
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.Sync = api;
})(typeof self !== 'undefined' ? self : this);
