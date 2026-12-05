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
/* global importScripts, Sync */
if (typeof importScripts === 'function') importScripts('sanitize.js', 'address.js', 'sync.js');

const ext = typeof browser !== 'undefined' ? browser : chrome;
const READ_MINUTES = 5;
const SOON_MINUTES = 1;
const REVOKE_MINUTES = 15;

const api = {
  history: {
    search: query => ext.history.search(query),
    getVisits: details => ext.history.getVisits(details),
  },
  storage: {
    get: keys => ext.storage.local.get(keys),
    set: values => ext.storage.local.set(values),
  },
  fetch: (url, init) => fetch(url, init),
  now: () => Date.now(),
};

// One change, read or send at a time
let chain = Promise.resolve();
function serial(work) {
  const run = chain.then(work, work);
  chain = run.catch(() => undefined);
  return run;
}

const hasHistory = () => ext.permissions.contains({permissions: ['history']});

function cycle() {
  return serial(async () => {
    await Sync.retryRevoke(api);
    if (await hasHistory()) await Sync.read(api);
    await Sync.flush(api);
  });
}

function visited() {
  ext.alarms.get('read-soon').then(soon => { if (!soon) ext.alarms.create('read-soon', {delayInMinutes: SOON_MINUTES}); });
}

function removed(details) {
  serial(() => Sync.noteRemoved(api, details)).then(cycle);
}

// Address permissions nothing needs any more (Sync.neededOrigins): given back
async function release() {
  const state = await Sync.load(api);
  const extra = Sync.releasable(((await ext.permissions.getAll()) || {}).origins, state);
  if (extra.length) await ext.permissions.remove({origins: extra}).catch(() => undefined);
}

// The listeners and alarms run only while the person agreed and this browser is paired (and an ending still to tell
// the Machine keeps its own alarm until it lands)
async function arm() {
  const state = await Sync.load(api);
  const on = Sync.paired(state) && await hasHistory();
  if (on) {
    if (!await ext.alarms.get('read')) ext.alarms.create('read', {periodInMinutes: READ_MINUTES});
    if (!ext.history.onVisited.hasListener(visited)) ext.history.onVisited.addListener(visited);
    if (!ext.history.onVisitRemoved.hasListener(removed)) ext.history.onVisitRemoved.addListener(removed);
  } else {
    await ext.alarms.clear('read');
    await ext.alarms.clear('read-soon');
    if (ext.history) {
      ext.history.onVisited.removeListener(visited);
      ext.history.onVisitRemoved.removeListener(removed);
    }
  }
  if (Object.keys(state.revokes).length) {
    if (!await ext.alarms.get('revoke')) ext.alarms.create('revoke', {periodInMinutes: REVOKE_MINUTES});
  } else {
    await ext.alarms.clear('revoke');
  }
}

ext.runtime.onInstalled.addListener(details => {
  if (details.reason === 'install') ext.tabs.create({url: ext.runtime.getURL('consent.html')});
  arm();
});
ext.runtime.onStartup.addListener(arm);
ext.permissions.onAdded.addListener(arm);
ext.permissions.onRemoved.addListener(arm);
arm();

ext.alarms.onAlarm.addListener(alarm => {
  if (alarm.name === 'read' || alarm.name === 'read-soon') cycle();
  if (alarm.name === 'revoke') serial(() => Sync.retryRevoke(api)).then(arm).then(() => serial(release));
});

// What the extension's own pages ask for. Each runs here, in turn; the page reads the outcome from storage.
const OPS = {
  consent: async () => { await api.storage.set({consent: {at: Date.now(), version: 1}}); },
  pair: async args => {
    const result = await Sync.pair(api, args.address, args.code, args.label);
    await release();  // a pairing that failed needs no address
    return result;
  },
  disconnect: async () => {
    const done = await Sync.unpair(api);
    await release();
    return done;
  },
  withdraw: async () => {
    await Sync.unpair(api);
    await api.storage.set({consent: null});
    await ext.permissions.remove({permissions: ['history']});
    await release();
  },
  pause: args => Sync.setPaused(api, args.paused),
  synced: args => Sync.setSynced(api, args.synced),
  exclude: args => Sync.exclude(api, args.domain),
  include: args => Sync.include(api, args.domain),
  forget: args => Sync.forget(api, args.url),
  'sync-now': () => null,
};

ext.runtime.onMessage.addListener((message, sender, reply) => {
  const own = sender.id === ext.runtime.id && String(sender.url || '').startsWith(ext.runtime.getURL(''));
  const op = own && message && Object.prototype.hasOwnProperty.call(OPS, message.op) ? OPS[message.op] : null;
  if (!op) return false;
  serial(() => op(message.args || {}))
    .then(async result => {
      await arm();
      cycle();
      reply({ok: true, result: result === undefined ? null : result});
    }, () => reply({ok: false}));
  return true;
});
