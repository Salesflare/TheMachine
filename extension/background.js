// The extension's background: wires sync.js to the browser. Plain script, no remote code, no eval.
//  - install: opens the extension's own disclosure page (consent.html); nothing is read until the person agrees there,
//    and the history permission itself is asked for only then (optional_permissions)
//  - it owns the extension's state: every change (pairing, Disconnect, the settings, Remove, Exclude site) comes from the
//    extension's own pages as a message and runs here, one at a time with the reads and sends
//  - only while agreed and paired: history.onVisited (a read a minute later, its title settled meanwhile),
//    history.onVisitRemoved (what the person deletes in the browser is removed on the Machine too) and a read and send
//    every READ_MINUTES, so nothing depends on the worker staying awake
//  - no web page can talk to it (no externally_connectable): a browser pairs with a code the person types
//  - a Machine's address permission (one of their own) is given back once no pairing or ending still needs it
//  - browsing for the Machine (control.js, Chrome only: chrome.debugger) while paired, to a pairing address the history
//    sync takes too (Sync.allowedLink), and only once the person agreed to it (consent version 2; an agreement from
//    before, history only, keeps history going and asks for nothing new until they turn browsing on): its connection
//    opens with the pairing and is checked every CONTROL_MINUTES; history is optional (Share browser history)
//  - Stop, Browse with and the browsing state never wait behind history work; neither does giving the history
//    permission back
/* global importScripts, Sync, Control */
if (typeof importScripts === 'function') importScripts('sanitize.js', 'address.js', 'sync.js', 'cdp-schema.js', 'control.js');

const ext = typeof browser !== 'undefined' ? browser : chrome;
const READ_MINUTES = 5;
const SOON_MINUTES = 1;
const REVOKE_MINUTES = 15;
const SEND_MINUTES = 1;  // removals still waiting for the Machine while sharing is off: sent again, never a read
const CONTROL_MINUTES = 1;
// Browsing exists in this build (Chrome: Control.PERMISSIONS; Firefox: history only)
const BROWSABLE = typeof Control !== 'undefined' && Control.browsable(ext.runtime.getManifest());
// ...and Chrome lets it act: its permissions, and access to every site (the no-workers and no-clipboard rules hold
// only where the extension has it: Control.workersRule, clipboardRule). A person who limits the extension's site access in Chrome turns browsing off.
const mayBrowse = () => BROWSABLE ? ext.permissions.contains({permissions: Control.PERMISSIONS, origins: ['<all_urls>']}) : Promise.resolve(false);

// The Machine's own visits (control.js, Sync.noteMachine): their notes change one at a time, never behind a read or send.
// An address taken out of Chrome's history for being only the Machine's (Sync.purgeMachine) is no deletion of the
// person's: Chrome's event for it goes nowhere (removed), for a minute
let machineNotes = Promise.resolve();
const machineDeleted = new Map();
const ownDeletion = url => Date.now() - (machineDeleted.get(url) || 0) < 60000;

const api = {
  // Each Chrome history read is checked at its dispatch, with nothing between the check and the call (stale)
  history: {
    search: (query, mark) => stale(mark, true) ? Promise.reject(new Error('Stopped')) : ext.history.search(query),
    getVisits: (details, mark) => stale(mark, true) ? Promise.reject(new Error('Stopped')) : ext.history.getVisits(details),
    deleteUrl: url => { machineDeleted.set(url, Date.now()); return ext.history.deleteUrl({url}); },
  },
  machineUpdate: change => (machineNotes = machineNotes.then(async () => {
    const got = await ext.storage.local.get(['machineVisits']);
    await ext.storage.local.set({machineVisits: change(got.machineVisits || [])});
  }).catch(() => undefined)),
  // A read's or send's mark: what it started under (stale)
  mark: () => ({pairing, history: historyGen}),
  storage: {
    get: keys => ext.storage.local.get(keys),
    set: values => ext.storage.local.set(values),
  },
  // A send stops at Disconnect or Withdraw's click, and one with visits at Share browser history off's, mid-upload too
  // (uploads): its answer is read here whole, under the same abort, so nothing waits on a body after the click
  fetch: async (url, init) => {
    const {visits, mark, ...rest} = init || {};
    const upload = {abort: new AbortController(), visits: visits === true};
    uploads.add(upload);
    try {
      init = {...rest, signal: upload.abort.signal};
      // At its dispatch, nothing in between: a read's or flush's send never starts after a click that ends it
      if (stale(mark, upload.visits)) throw new Error('Stopped');
      const response = await fetch(url, init);
      const text = await response.text();
      return {status: response.status, headers: response.headers, json: async () => JSON.parse(text)};
    } finally {
      uploads.delete(upload);
    }
  },
  now: () => Date.now(),
  // Checked before each batch and again at its dispatch: visits stop going the moment sharing is off (its click too)
  sharing: async () => !historyOff && await hasHistory(),
  control: BROWSABLE,  // browsing exists here (Firefox: history only), so a yes to it can count
  halted: () => leaving > 0,  // Disconnect or Withdraw pressed: a read or send already running stops (Sync.read, flush)
  // A removal waiting to be applied (removing): a send stops before its next batch, so it goes first
  pending: () => pendingRemovals > 0,
};

// Every removal (Chrome's deletion, the popup's Remove, Exclude site) is kept in storage the moment it comes, in its
// own journal (incoming: written only by journalDo, never behind a send), then applied in order in the queue (drain)
// and dropped. Chrome quit while a send waits: the next start applies what the journal kept (Sync skips one it
// applied already: applied, written with what it changed). From its arrival until applied, sends hold back (pending).
let pendingRemovals = 0;
let journal = Promise.resolve();
let journalSeq = 0;
const journalResults = new Map();
function journalDo(change) {
  const run = journal.then(async () => {
    const got = await ext.storage.local.get(['incoming', 'link']);
    await ext.storage.local.set({incoming: change(got.incoming || [], got.link)});
  });
  journal = run.catch(() => undefined);
  return run;
}
const pairingOf = link => link && link.token ? {device: link.device, host: hostOf(link.machine)} : null;
const REPLAY = {
  removed: item => {
    const device = item.to ? item.to.device : item.device;  // (an entry from before `to`: its device alone)
    return device ? Sync.noteRemoved(api, item.args, device, item).then(() => true) : false;
  },
  forget: item => Sync.forget(api, item.args.url, item.args.del, item),
  exclude: item => Sync.exclude(api, item.args.domain, item),
};
// Each entry keeps the Machine it was for (to: its pairing's device and host, one snapshot as it came, never changed):
// that pairing ended before the entry is applied (a 401 or 410 meanwhile), the settings say the deletion didn't reach
// that Machine (Sync.noteMissed). None leaves without being applied or said: one that failed stays for the next drain,
// and after JOURNAL_TRIES is said too.
const JOURNAL_TRIES = 3;
async function drain() {
  const items = (await ext.storage.local.get(['incoming'])).incoming || [];
  const done = new Set();
  const failed = new Set();
  for (const item of items) {
    let result;
    try {
      const link = (await ext.storage.local.get(['link'])).link;
      // applied only to the pairing it was for (none: only while none is), never another since
      const mine = !('to' in item) || (link && link.token ? link.device : null) === (item.to ? item.to.device : null);
      if (!mine && item.to) await Sync.noteMissed(api, item.to.host, 'failed');
      result = mine && REPLAY[item.op] ? await REPLAY[item.op]({...item, src: item.id}) : undefined;
      done.add(item.id);
    } catch (e) {
      if ((item.tries || 0) + 1 < JOURNAL_TRIES) failed.add(item.id);
      else {
        if (item.to) await Sync.noteMissed(api, item.to.host, 'failed').catch(() => undefined);
        done.add(item.id);
      }
    }
    if (journalResults.has(item.id)) journalResults.set(item.id, result);  // only one a caller waits for (removing)
  }
  if (items.length) {
    await journalDo(list => list.filter(i => !done.has(i.id)).map(i => failed.has(i.id) ? {...i, tries: (i.tries || 0) + 1} : i));
  }
}
// to: for Chrome's deletion, the pairing it came under (asked at once, before any wait: removed; null: none); for the
// others the pairing as the journal write finds it. Its place in the queue is taken the moment it comes, before its
// journal write: a Disconnect clicked meanwhile runs after it (and sends it)
function removing(op, args, to) {
  pendingRemovals += 1;
  const id = 'j' + Date.now().toString(36) + '-' + (journalSeq += 1);
  const at = Date.now();
  journalResults.set(id, undefined);
  const kept = Promise.resolve(to)
    .then(t => journalDo((list, link) => [...list, {id, op, args, at, to: t === undefined ? pairingOf(link) : t}]));
  return serial(() => kept.then(drain, drain))
    .then(() => { const result = journalResults.get(id); journalResults.delete(id); return result; })
    .finally(() => { pendingRemovals -= 1; });
}

const hostOf = url => { try { return new URL(url).hostname; } catch (e) { return ''; } };

const CONTROL_CONSENT = 2;  // the agreement that covers browsing
const agreedControl = state => !!(state.consent && state.consent.version >= CONTROL_CONSENT);

// One change, read or send at a time
let chain = Promise.resolve();
function serial(work) {
  const run = chain.then(work, work);
  chain = run.catch(() => undefined);
  return run;
}

const hasHistory = () => ext.permissions.contains({permissions: ['history']});

// Disconnect or Withdraw on its way: browsing ended at the click (one shutdown, the ops wait for the same one), and
// nothing connects again while it waits its turn
let leaving = 0;
let pairing = 0;  // one more at each Disconnect or Withdraw click: a connect still on its way for the old pairing opens nothing
let historyOff = 0;
let historyGen = 0;  // one more at each Share browser history off (or its permission taken away): marks from before are stale
// A read or send started under `mark` must not go on: Disconnect or Withdraw came since (or is on its way), or for
// history (its visits, or a read of Chrome's history) Share browser history off did. Synchronous. Without a mark (the
// ending Disconnect itself sends, and a pairing) only the click's own aborts apply.
const stale = (mark, history) => !!mark && (leaving > 0 || mark.pairing !== pairing ||
  (history && (historyOff > 0 || mark.history !== historyGen)));  // Share browser history off (or its permission taken away) on its way: no visit goes from its click
const uploads = new Set();  // sends on their way (api.fetch): aborted at Disconnect or Withdraw's click, those with visits at history off's
const abortUploads = visitsOnly => { for (const upload of uploads) if (!visitsOnly || upload.visits) upload.abort.abort(); };
let ending = Promise.resolve();

// Firefox has no chrome.debugger: there the extension only sends history. In Chrome its APIs are here once the person
// gave browsing's permissions (also while this worker runs: listen again, arm)
const control = BROWSABLE ? Control.create({
  ext, storage: api.storage, now: () => Date.now(), WebSocket, setInterval: (f, ms) => setInterval(f, ms), clearInterval: id => clearInterval(id), userAgent: navigator.userAgent,
  version: ext.runtime.getManifest().version, visited: (url, at, tab) => { Sync.noteMachine(api, url, at, tab).catch(() => undefined); },
  released: (tab, at) => { Sync.releaseMachine(api, tab, at).catch(() => undefined); },
}) : null;
if (control) control.listen();

// A read and a send. An ending still to tell a Machine is its own step (the revoke alarm), never part of this one.
function cycle() {
  return serial(async () => {
    if (await hasHistory()) {
      await Sync.purgeMachine(api, api.mark()).catch(() => undefined);  // the Machine's own pages out of Chrome's history
      await Sync.read(api);
    }
    await Sync.flush(api);
  });
}

// Chrome's history events, each checking for itself that the person agreed, this browser is paired and Share browser
// history is on (historyShared): they are registered at once, at the worker's top level, whenever the history API is
// here, so a worker that a deletion wakes has its listener before Chrome hands the event out
const historyShared = async () => Sync.paired(await Sync.load(api)) && await hasHistory();
function visited() {
  historyShared().then(on => on && ext.alarms.get('read-soon').then(soon => {
    if (!soon) ext.alarms.create('read-soon', {delayInMinutes: SOON_MINUTES});
  })).catch(() => undefined);
}

// A deletion counts as Chrome gives it: whether sharing was on and which browser was paired then, asked before any
// wait (a read on its way holds the queue, and an Off click meanwhile takes the permission). It then goes to that
// pairing, by its key only, even after sharing is off; another pairing since never gets it.
function removed(details) {
  if (!details.allHistory) {  // the Machine's own pages this took out of Chrome's history: never the person's deletion
    const urls = (details.urls || []).filter(url => !ownDeletion(url));
    if (!urls.length) return;
    details = {...details, urls};
  }
  const off = historyOff > 0;
  const to = off ? Promise.resolve(null)
    : Promise.all([Sync.load(api), hasHistory()]).then(([state, on]) => on && Sync.paired(state) ? pairingOf(state.link) : null);
  removing('removed', details, to).then(on => on && cycle()).catch(() => undefined)
    .then(arm).catch(() => undefined);  // once it is kept (and tried): the alarms from what waits now, a send alone if sharing went off
}

function listenHistory() {
  if (!ext.history) return;  // Share browser history never turned on: Chrome gives the API with its permission (arm)
  if (!ext.history.onVisited.hasListener(visited)) ext.history.onVisited.addListener(visited);
  if (!ext.history.onVisitRemoved.hasListener(removed)) ext.history.onVisitRemoved.addListener(removed);
}
listenHistory();

// Address permissions nothing needs any more (Sync.neededOrigins): given back
async function release() {
  const state = await Sync.load(api);
  const extra = Sync.releasable(((await ext.permissions.getAll()) || {}).origins, state);
  if (extra.length) await ext.permissions.remove({origins: extra}).catch(() => undefined);
}

// The alarms run only while the person agreed and this browser is paired (and an ending still to tell the Machine keeps
// its own alarm until it lands); the history listeners stay, and check that themselves (historyShared)
async function arm() {
  const started = pairing;
  const state = await Sync.load(api);
  const on = Sync.paired(state) && await hasHistory();
  if (on) {
    if (!await ext.alarms.get('read')) ext.alarms.create('read', {periodInMinutes: READ_MINUTES});
    listenHistory();  // the permission given while this worker runs: its API is here only from then
  } else {
    await ext.alarms.clear('read');
    await ext.alarms.clear('read-soon');
  }
  // Sharing off with deletions made while it was on still waiting (a Machine that didn't answer): they keep going to
  // that pairing, a send alone, until it takes them. Chrome's history is never read for it.
  if (!on && Sync.paired(state) && state.ops.some(o => o.op !== 'visit')) {
    if (!await ext.alarms.get('send')) ext.alarms.create('send', {periodInMinutes: SEND_MINUTES});
  } else {
    await ext.alarms.clear('send');
  }
  const live = () => started === pairing && !leaving;
  const browse = control && await mayBrowse();
  if (browse) control.listen();
  if (browse && live() && Sync.paired(state) && agreedControl(state) && state.link.control && Sync.allowedLink(state.link)) {
    if (!await ext.alarms.get('control')) ext.alarms.create('control', {periodInMinutes: CONTROL_MINUTES});
    if (live()) control.connect(state.link, live);
  } else if (control) {
    await ext.alarms.clear('control');
    control.close();
  }
  if (Object.keys(state.revokes).length) {
    if (!await ext.alarms.get('revoke')) ext.alarms.create('revoke', {periodInMinutes: REVOKE_MINUTES});
  } else {
    await ext.alarms.clear('revoke');
  }
}

// Before anything else reads or sends: what an earlier version kept becomes what this one keeps (Sync.migrate), once
serial(() => Sync.migrate(api)).catch(() => undefined);
// then what the journal kept from before a restart, before any read or send
pendingRemovals += 1;
serial(drain).catch(() => undefined).finally(() => { pendingRemovals -= 1; }).then(() => arm()).catch(() => undefined);

ext.runtime.onInstalled.addListener(details => {
  if (details.reason === 'install') ext.tabs.create({url: ext.runtime.getURL('consent.html')});
  // An update from a version without browsing: its disclosure once, for the person to read. History goes on as it
  // was, and browsing waits for their yes there (consent version 2); nothing is asked again
  if (details.reason === 'update') serial(async () => {
    await ext.storage.local.remove('controlPrivate');  // retired; ignored even before this cleanup
    const got = await api.storage.get(['consent', 'updateNotice']);
    if (!got.consent || got.consent.version >= CONTROL_CONSENT || got.updateNotice) return;
    await api.storage.set({updateNotice: Date.now()});
    await ext.tabs.create({url: ext.runtime.getURL('consent.html?update=1')});
  }).catch(() => undefined);
  arm();
});
ext.runtime.onStartup.addListener(arm);
ext.permissions.onAdded.addListener(arm);
ext.permissions.onRemoved.addListener(removedPermissions => {
  // One of browsing's taken away, or site access limited: it stops at once, every tab of the Machine's closed (until
  // it is given again)
  if (control && ((removedPermissions.permissions || []).some(p => Control.PERMISSIONS.includes(p)) || (removedPermissions.origins || []).length)) {
    control.end().catch(() => undefined);
  }
  // Taken away in Chrome's own settings: the same as Share browser history off
  if ((removedPermissions.permissions || []).includes('history')) {
    historyOff += 1;
    historyGen += 1;
    abortUploads(true);
    serial(() => Sync.historyOff(api)).catch(() => undefined).finally(() => { historyOff -= 1; })
      .then(arm).catch(() => undefined);  // after the queue it waited behind: from fresh state (a deletion still to send)
  }
  arm();
});
arm();

ext.alarms.onAlarm.addListener(alarm => {
  if (alarm.name === 'read' || alarm.name === 'read-soon') cycle();
  if (alarm.name === 'control') arm();
  if (alarm.name === 'send') serial(() => Sync.flush(api)).catch(() => undefined).then(arm);
  if (alarm.name === 'revoke') serial(() => Sync.retryRevoke(api)).then(arm).then(() => serial(release));
});

// What the extension's own pages ask for. Each runs here, in turn; the page reads the outcome from storage.
// The settings' and popup's steps that remove what was sent: pending at once (removing)
const REMOVING = ['forget', 'exclude'];

const OPS = {
  // The yes reaches the Machine before browsing connects: it lets this browser browse only after it (Sync.flush)
  consent: async () => { await api.storage.set({consent: {at: Date.now(), version: CONTROL_CONSENT}}); await Sync.flush(api); },
  // Share browser history: the page asked the browser for the permission (on) or this gives it back (off)
  history: async args => args.on ? Sync.historyOn(api) : Sync.historyOff(api),

  pair: async args => {
    const result = await Sync.pair(api, args.address, args.code, args.label);
    await release();  // a pairing that failed needs no address
    return result;
  },
  // Browsing turned on after pairing for history only: a new code from the Machine gives browsing's own key
  'allow-browse': args => Sync.allowControl(api, args.code),
  // Removals the journal still holds are applied first: the ending sends them before it revokes (Sync.unpair)
  disconnect: async () => {
    await ending;
    await drain();
    const done = await Sync.unpair(api);
    await release();
    return done;
  },
  withdraw: async () => {
    await ending;
    await drain();
    await Sync.unpair(api);
    await api.storage.set({consent: null});
    await ext.permissions.remove({permissions: ['history']});
    await release();
  },
  pause: args => Sync.setPaused(api, args.paused),
  synced: args => Sync.setSynced(api, args.synced),
  exclude: args => Sync.exclude(api, args.domain),
  include: args => Sync.include(api, args.domain),
  forget: args => Sync.forget(api, args.url, args.del),
  'sync-now': () => null,
  'missed-done': () => Sync.clearMissed(api),
};

// At once, beside the queue: Stop must never wait for a history read or send
const NOW = {
  stop: () => control && control.stop(),
  resume: () => control && control.resume(),
  prefer: args => control && control.setPrefer(args.prefer),
  'control-status': async () => {
    if (!control) return null;
    const state = await Sync.load(api);
    return {...await control.status(), agreed: agreedControl(state), keyed: !!(state.link && state.link.control), allowed: await mayBrowse()};
  },
};

ext.runtime.onMessage.addListener((message, sender, reply) => {
  const own = sender.id === ext.runtime.id && String(sender.url || '').startsWith(ext.runtime.getURL(''));
  const now = own && message && Object.prototype.hasOwnProperty.call(NOW, message.op) ? NOW[message.op] : null;
  if (now) {
    Promise.resolve().then(() => now(message.args || {})).then(result => reply({ok: true, result: result === undefined ? null : result}),
      () => reply({ok: false}));
    return true;
  }
  const op = own && message && Object.prototype.hasOwnProperty.call(OPS, message.op) ? OPS[message.op] : null;
  if (!op) return false;
  // Share browser history off: from the click, as Disconnect: no visit goes (api.sharing), one on its way is aborted,
  // and the permission goes back now. Removals still go.
  const stopHistory = message.op === 'history' && !(message.args || {}).on;
  if (stopHistory) {
    historyOff += 1;
    historyGen += 1;
    abortUploads(true);
    ext.permissions.remove({permissions: ['history']}).catch(() => undefined);
  }
  // From the click on, nothing more is read or sent (api.halted), also by a read or send already running, and the
  // pairing's browsing ends here: a connect still on its way for it opens nothing (pairing)
  const leave = message.op === 'disconnect' || message.op === 'withdraw';
  if (leave) {
    leaving += 1;
    pairing += 1;
    abortUploads(false);
    if (control) ending = control.end().catch(() => undefined);
  }
  (REMOVING.includes(message.op) ? removing(message.op, message.args || {}, (message.args || {}).to) : serial(() => op(message.args || {})))
    .finally(() => { if (leave) leaving -= 1; if (stopHistory) historyOff -= 1; })
    .then(async result => {
      await arm().catch(() => undefined);  // the page always hears back
      cycle();
      reply({ok: true, result: result === undefined ? null : result});
    }, () => reply({ok: false}));
  return true;
});
