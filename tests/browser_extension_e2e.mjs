// tests/test_browser_extension.py Browsing: The Machine for Chrome, unpacked in a throwaway profile of a fenced headless
// Chromium, paired with a fake Machine on 127.0.0.1 (https and its control WebSocket, a certificate made here). The
// fake Machine opens a tab, runs commands in it, is refused the person's own tab and cookies, and Stop ends it. Nothing
// leaves the loopback interface (host-resolver-rules). Prints one JSON line; exit 77 when Playwright or Chromium is missing.
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {mkdtempSync, readFileSync, rmSync} from 'node:fs';
import {createServer as createHttps} from 'node:https';
import {createServer as createHttp} from 'node:http';
import {tmpdir} from 'node:os';
import {join, resolve} from 'node:path';

let chromium;
try { ({chromium} = await import('./browser.mjs')); } catch (error) { console.log('no Playwright: ' + error.message); process.exit(77); }

const EXTENSION = resolve(import.meta.dirname, '..', 'extension');  // as it ships: its own manifest
const TOKEN = 'tmbr1_' + 'A'.repeat(43);
const KEY = 'tmbr1_' + 'C'.repeat(43);  // browsing's own key, never the history token
const dir = mkdtempSync(join(tmpdir(), 'extension-e2e-'));
const fail = message => { throw new Error(message); };
const wait = async (check, what, ms = 15000) => {
  for (const until = Date.now() + ms; Date.now() < until; await new Promise(r => setTimeout(r, 50))) {
    const got = await check();
    if (got) return got;
  }
  fail('timed out: ' + what);
};

// A page the Machine opens
const popupHits = [];
const cachedHits = [];  // the intranet page asked of the network (not of its site's own service worker)
const servePage = (req, res) => {
  if (req.url.startsWith('/popup-hit')) popupHits.push(req.url);
  // An intranet page its site's service worker keeps (a name of the person's own network that Chrome's rules can't name)
  if (req.url === '/sw.js') {
    res.writeHead(200, {'Content-Type': 'text/javascript'});
    return res.end("self.addEventListener('install', e => e.waitUntil(caches.open('c').then(c => c.add('/cached'))));" +
      "self.addEventListener('activate', e => e.waitUntil(clients.claim()));" +
      "self.addEventListener('fetch', e => e.respondWith(caches.match(e.request).then(r => r || fetch(e.request))));");
  }
  // Workers that open a WebSocket to the site (the socket probe): a dedicated, a shared and a service worker
  const probeWorker = {'/probe/dedicated.js': "new WebSocket(self.location.origin.replace('http', 'ws') + '/socket-dedicated')",
    '/probe/shared.js': "onconnect = () => { new WebSocket(self.location.origin.replace('http', 'ws') + '/socket-shared'); }",
    '/probe/service.js': "self.addEventListener('message', () => { new WebSocket(self.location.origin.replace('http', 'ws') + '/socket-service'); });" +
      "self.addEventListener('activate', e => e.waitUntil(clients.claim()));"}[req.url.split('?')[0]];
  if (probeWorker) {
    res.writeHead(200, {'Content-Type': 'text/javascript'});
    return res.end(probeWorker);
  }
  // A site's own Permissions-Policy in the older syntax (Feature-Policy's): with the extension's policy appended, the
  // header as a whole is invalid and Chrome holds to neither
  if (req.url === '/old-policy') {
    res.writeHead(200, {'Content-Type': 'text/html', 'Permissions-Policy': "geolocation 'none'"});
    return res.end('<title>Old policy</title><p>OLD-POLICY</p>');
  }
  if (req.url === '/lan-image.svg') {  // an image from an address of the person's own network
    frameHits.push(req.url);
    res.writeHead(200, {'Content-Type': 'image/svg+xml'});
    return res.end('<svg xmlns="http://www.w3.org/2000/svg" width="200" height="40"><text y="30">LAN-IMAGE-MARKER</text></svg>');
  }
  if (req.url === '/cached') {
    cachedHits.push(req.headers['user-agent'] || '');
    res.writeHead(200, {'Content-Type': 'text/html'});
    return res.end("<title>Intranet</title><p>INTRANET-MARKER</p><script>navigator.serviceWorker.register('/sw.js')</script>");
  }
  // The person's own visit signs them in: a cookie in the jar their other tabs share
  res.writeHead(200, {'Content-Type': 'text/html', ...(req.url === '/mine' ? {'Set-Cookie': 'session=person; Path=/'} : {})});
  res.end('<title>Form</title><input id=name><a id=opener href="/popup-hit/opener" target=_blank>a</a>' +
    '<a id=noopener href="/popup-hit/noopener" target=_blank rel=noopener>b</a>' +
    '<a id=window href="/popup-hit/window" onclick="window.open(this.href, \'w\', \'popup,width=300,height=300\'); return false">c</a>');
};
const site = createHttp(servePage).listen(0, '127.0.0.1');
const socketHits = [];  // WebSockets that reached a site of the person's own network from a Machine's tab
site.on('upgrade', (req, sock) => { socketHits.push(req.url); sock.destroy(); });

// Two public sites (TEST-NET-3, addresses of this test's own network namespace: tests/test_browser_extension.py): a
// page with a frame of the other, whose page shows an image from an address on the person's own network. None when
// the addresses aren't there
const PUBLIC = ['203.0.113.10', '203.0.113.11'];
const frameHits = [];
const serve = (address, handler) => new Promise(resolve => {
  const server = createHttp(handler);
  server.once('error', () => resolve(null));
  server.listen(0, address, () => resolve(server));
});
const publicFrame = await serve(PUBLIC[1], (req, res) => {
  res.writeHead(200, {'Content-Type': 'text/html'});
  res.end(`<p>FRAME</p><img src="http://lan-image.example:${site.address().port}/lan-image.svg">`);
});
const publicSite = publicFrame && await serve(PUBLIC[0], (req, res) => {
  if (req.url !== '/') return servePage(req, res);
  res.writeHead(200, {'Content-Type': 'text/html'});
  res.end(`<title>Public</title><p>PUBLIC-PAGE</p><iframe src="http://public-frame.example:${publicFrame.address().port}/"></iframe>`);
});
const publicOrigin = publicSite && `http://public.example:${publicSite.address().port}`;

// The fake Machine: its upload address answers, its control address takes the extension's WebSocket
execFileSync('openssl', ['req', '-x509', '-newkey', 'ec', '-pkeyopt', 'ec_paramgen_curve:prime256v1', '-nodes', '-subj', '/CN=127.0.0.1',
  '-days', '1', '-keyout', join(dir, 'key.pem'), '-out', join(dir, 'cert.pem')], {stdio: 'ignore'});
const frames = [];
let socket = null;
let upgrade = null;
const machine = createHttps({key: readFileSync(join(dir, 'key.pem')), cert: readFileSync(join(dir, 'cert.pem'))}, (req, res) => {
  res.writeHead(404, {'Content-Type': 'application/json'});
  res.end('{}');
});
machine.on('upgrade', (req, conn) => {
  if (req.url !== '/api/browser/control') return conn.destroy();
  upgrade = {protocol: req.headers['sec-websocket-protocol'], origin: req.headers.origin};
  const accept = createHash('sha1').update(req.headers['sec-websocket-key'] + '258EAFA5-E914-47DA-95CA-C5AB0DC85B11').digest('base64');
  conn.write('HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Accept: ' + accept +
    '\r\nSec-WebSocket-Protocol: tm-browser-control.1\r\n\r\n');
  socket = conn;
  let data = Buffer.alloc(0);
  conn.on('data', chunk => {
    data = Buffer.concat([data, chunk]);
    for (;;) {
      if (data.length < 2) return;
      let n = data[1] & 0x7f, at = 2;
      if (n === 126) { n = data.readUInt16BE(2); at = 4; } else if (n === 127) { n = Number(data.readBigUInt64BE(2)); at = 10; }
      if (data.length < at + 4 + n) return;
      const mask = data.subarray(at, at + 4);
      const body = Buffer.from(data.subarray(at + 4, at + 4 + n).map((b, i) => b ^ mask[i % 4]));
      if ((data[0] & 0x0f) === 1) frames.push(JSON.parse(body.toString()));
      if ((data[0] & 0x0f) === 8) frames.push({type: 'closed'});  // the extension closed its connection
      data = data.subarray(at + 4 + n);
    }
  });
});
await new Promise(resolve => {
  machine.once('error', () => { console.log('127.0.0.1:8443 is taken'); rmSync(dir, {recursive: true, force: true}); process.exit(77); });
  machine.listen(8443, '127.0.0.1', resolve);
});
const send = message => {
  const body = Buffer.from(JSON.stringify(message));
  const head = body.length < 126 ? Buffer.from([0x81, body.length]) : Buffer.from([0x81, 126, body.length >> 8, body.length & 0xff]);
  socket.write(Buffer.concat([head, body]));
};
let ids = 0;
const call = async (op, args) => {
  const id = ++ids;
  send({type: 'call', id, op, args});
  return wait(() => frames.find(f => f.type === 'reply' && f.id === id), op + ' ' + ((args && args.method) || '') + ' ' + JSON.stringify(((args || {}).params || {}).expression || ''));
};

async function checkPublicTab(context, sw, tab) {
  const typedReply = await call('cdp', {tab, method: 'Runtime.evaluate',
    params: {expression: "document.querySelector('#name').value = 'typed'; document.title + ':' + document.querySelector('#name').value", returnByValue: true}});
  const typed = typedReply.result ? typedReply.result.result.value : 'error: ' + JSON.stringify(typedReply.error);
  // The clipboard (this headless Chrome's own, a made-up marker in it): a task's key events never paste it, by a
  // shortcut or an editor command; sent straight to the tab, without the filter, the same paste reads it
  const direct = (method, params) => sw(([id, method, params]) => chrome.debugger.sendCommand({tabId: id}, method, params), [tab, method, params]);
  const field = (value = '') => direct('Runtime.evaluate', {expression: `(() => { const f = document.querySelector('#name'); f.value = ${JSON.stringify(value)}; f.focus(); return document.activeElement === f; })()`, returnByValue: true});
  const fieldValue = async () => (await direct('Runtime.evaluate', {expression: "document.querySelector('#name').value", returnByValue: true})).result.value;
  await context.grantPermissions(['clipboard-read', 'clipboard-write'], {origin: publicOrigin});
  // (written in the person's own tab of the site: the Machine's has no clipboard)
  const own = await context.newPage();
  await own.goto(publicOrigin + '/mine');
  await own.bringToFront();
  const marked = await own.evaluate(() => navigator.clipboard.writeText('CLIPBOARD-MARKER').then(() => 'ok', e => String(e)));
  const pastes = {
    shortcut: {type: 'keyDown', modifiers: 2, key: 'v', code: 'KeyV', windowsVirtualKeyCode: 86},
    command: {type: 'keyDown', key: 'a', code: 'KeyA', commands: ['paste']},
    shiftInsert: {type: 'rawKeyDown', modifiers: 8, key: 'Insert', code: 'Insert', windowsVirtualKeyCode: 45},
  };
  const clipboard = {marked};
  for (const [way, params] of Object.entries(pastes)) {
    await field();
    const error = (await call('cdp', {tab, method: 'Input.dispatchKeyEvent', params})).error || null;
    clipboard[way] = {refused: !!error, value: await fieldValue()};
  }
  await field();
  await direct('Input.dispatchKeyEvent', pastes.command);  // the threat itself, without the filter
  clipboard.withoutTheFilter = await fieldValue();
  // ...nor from a script the Machine runs there, on a site allowed to read it (granted above): the Machine's tab
  // can't; the person's own tab of the same site can
  const readIt = "navigator.clipboard.readText().then(t => t, e => 'refused: ' + e.name)";
  const machineRead = await call('cdp', {tab, method: 'Runtime.evaluate', params: {expression: readIt, awaitPromise: true, userGesture: true, returnByValue: true}});
  clipboard.machineScript = machineRead.error || (machineRead.result && machineRead.result.result && machineRead.result.result.value);
  await own.bringToFront();
  clipboard.personsTab = await own.evaluate(readIt);
  await own.close();
  // ...also where the public site's own service worker keeps the page and the person allowed the clipboard:
  // the Machine's tab asks the network, where the policy reaches the page, and its script reads nothing
  const cachedPage = publicOrigin + '/cached';
  const keeper = await context.newPage();
  await keeper.goto(cachedPage);
  const keptByWorker = await keeper.evaluate(async () => {
    await navigator.serviceWorker.ready;
    for (let i = 0; i < 50; i++) {
      if (navigator.serviceWorker.controller && await caches.match('/cached')) return true;
      await new Promise(r => setTimeout(r, 100));
    }
    return false;
  });
  let hits = cachedHits.length;
  await keeper.reload();  // the person's own tab: from the worker, not the network
  const personFromItsWorker = cachedHits.length === hits;
  hits = cachedHits.length;
  // a command answered Busy (a frame or worker of the tab still being set up, which takes longer on a busy computer)
  // is asked again, as the Machine does
  const settled = async args => {
    for (const until = Date.now() + 30000; ;) {
      const got = await call('cdp', args);
      if (got.error !== 'Busy' || Date.now() > until) return got;
      await new Promise(resolve => setTimeout(resolve, 200));
    }
  };
  const workerOpen = await call('open', {url: cachedPage});
  const workerTab = workerOpen.result && workerOpen.result.tab;
  if (workerTab) await sw(id => chrome.tabs.update(id, {active: true}), workerTab);
  const workerRead = workerTab ? await settled({tab: workerTab, method: 'Runtime.evaluate', params: {expression: readIt, awaitPromise: true, userGesture: true, returnByValue: true}}) : workerOpen;
  clipboard.cachedByWorker = {keptByWorker, personFromWorker: personFromItsWorker, askedTheNetwork: cachedHits.length > hits,
    read: workerRead.error || (workerRead.result && workerRead.result.result && workerRead.result.result.value)};
  await keeper.close();
  // ...also on a site whose own policy is in the older syntax: the extension's takes its place, and Chrome holds to it
  const oldPolicy = publicOrigin + '/old-policy';
  const oldOpen = await call('open', {url: oldPolicy});
  const oldTab = oldOpen.result && oldOpen.result.tab;
  if (oldTab) await sw(id => chrome.tabs.update(id, {active: true}), oldTab);
  const oldRead = oldTab ? await call('cdp', {tab: oldTab, method: 'Runtime.evaluate', params: {expression: readIt, awaitPromise: true, userGesture: true, returnByValue: true}}) : oldOpen;
  clipboard.oldSyntax = {read: oldRead.error || (oldRead.result && oldRead.result.result && oldRead.result.result.value)};
  // the same page with the policy appended instead (the rule changed here only): the header is invalid, Chrome lets
  // the clipboard through, and the check in the page closes the tab before the Machine's command goes
  await sw(([id, tab]) => chrome.declarativeNetRequest.updateSessionRules({removeRuleIds: [id], addRules: [(rule => ({...rule,
    action: {...rule.action, responseHeaders: rule.action.responseHeaders.map(h => ({...h, operation: 'append'}))}}))(Control.clipboardRule([tab]))]}),
    [await sw(() => Control.clipboardRule([]).id), oldTab]);
  await sw(id => chrome.debugger.sendCommand({tabId: id}, 'Page.reload', {}), oldTab);
  await new Promise(resolve => setTimeout(resolve, 1500));
  const appendedAllows = await sw(id => chrome.debugger.sendCommand({tabId: id}, 'Runtime.evaluate',
    {expression: "document.featurePolicy.allowsFeature('clipboard-read')", returnByValue: true}).then(r => r.result.value, e => e.message), oldTab);
  const appendedRead = await call('cdp', {tab: oldTab, method: 'Runtime.evaluate', params: {expression: readIt, awaitPromise: true, userGesture: true, returnByValue: true}});
  clipboard.oldSyntax.appended = {allows: appendedAllows, read: appendedRead.error || 'read',
    tabLeft: await sw(id => chrome.tabs.get(id).then(() => true, () => false), oldTab)};
  // ...and a page of the Machine's whose policy can't be confirmed (the clipboard rule taken away here only) closes
  // its tab before the Machine reads anything of it (fails closed)
  // (a page that didn't open above has no tab here: its open's answer stands in, so the check names what went wrong)
  await sw(id => chrome.declarativeNetRequest.updateSessionRules({removeRuleIds: [id]}), await sw(() => Control.clipboardRule([]).id));
  if (workerTab) {
    await sw(id => chrome.debugger.sendCommand({tabId: id}, 'Page.reload', {}), workerTab);
    await new Promise(resolve => setTimeout(resolve, 1500));
  }
  const unconfirmed = workerTab ? await settled({tab: workerTab, method: 'Runtime.evaluate', params: {expression: readIt, awaitPromise: true, userGesture: true, returnByValue: true}}) : workerOpen;
  clipboard.withoutTheRule = {read: unconfirmed.error || 'read', tabLeft: workerTab ? await sw(id => chrome.tabs.get(id).then(() => true, () => false), workerTab) : 'never opened'};
  await field('typed');
  // A new tab its page opens (with or without an opener) loads nothing and is closed
  const tabsBefore = await sw(() => chrome.tabs.query({}).then(ts => ts.length));
  await sw(() => { self.made = []; chrome.tabs.onCreated.addListener(t => self.made.push(t.windowId)); });
  // (and a popup window of its own, outside the Machine's window, and a tab someone else puts in that window)
  for (const link of ['opener', 'noopener', 'window']) {
    // (clicked after the answer: a page's window.open holds its script until Chrome made the window)
    await call('cdp', {tab, method: 'Runtime.evaluate', params: {expression: `setTimeout(() => document.getElementById('${link}').click()), 1`, userGesture: true}});
  }
  await sw(near => chrome.tabs.get(near).then(t => chrome.tabs.create({windowId: t.windowId, url: 'about:blank#stray', active: false})), tab);
  await new Promise(resolve => setTimeout(resolve, 2000));
  const popups = {made: await sw(() => self.made.length), hits: popupHits.length, which: popupHits, left: (await sw(() => chrome.tabs.query({}).then(ts => ts.length))) - tabsBefore};

  // Its own answer to a request would set cookies in the shared jar: only letting the request go on is allowed
  const jar = async () => JSON.stringify((await context.cookies()).map(c => [c.name, c.value, c.domain]).sort());
  const jarBefore = await jar();
  const fetchEnabled = (await call('cdp', {tab, method: 'Fetch.enable', params: {patterns: [{urlPattern: '*/again*'}]}})).error || null;
  const going = call('cdp', {tab, method: 'Page.navigate', params: {url: publicOrigin + '/again'}});
  const paused = await wait(() => frames.find(f => f.type === 'event' && f.method === 'Fetch.requestPaused'), 'a paused request');
  const fulfill = (await call('cdp', {tab, method: 'Fetch.fulfillRequest', params: {requestId: paused.params.requestId, responseCode: 200,
    responseHeaders: [{name: 'Set-Cookie', value: 'session=machine; Path=/'}, {name: 'Content-Type', value: 'text/html'}], body: ''}})).error;
  const continueResponse = (await call('cdp', {tab, method: 'Fetch.continueResponse', params: {requestId: paused.params.requestId,
    responseHeaders: [{name: 'Set-Cookie', value: 'session=machine; Path=/'}]}})).error;
  const continued = (await call('cdp', {tab, method: 'Fetch.continueRequest', params: {requestId: paused.params.requestId}})).error || null;
  await going;
  await call('cdp', {tab, method: 'Fetch.disable'});
  const jarAfter = await jar();
  const cookieJar = {fetchEnabled, fulfill, continueResponse, continued, unchanged: jarBefore === jarAfter, person: jarBefore.includes('person')};
  return {typed, clipboard, popups, cookieJar};
}

let context;
try {
  context = await chromium.launchPersistentContext(join(dir, 'profile'), {
    executablePath: process.env.CHROMIUM_PATH || '/usr/bin/chromium', headless: true, ignoreDefaultArgs: ['--disable-extensions'],
    args: ['--no-sandbox', '--disable-dev-shm-usage', `--disable-extensions-except=${EXTENSION}`, `--load-extension=${EXTENSION}`,
      // (Chrome's own block of a public page's requests into a private network off: the case where it lets one go)
      '--site-per-process', '--disable-features=BlockInsecurePrivateNetworkRequests,PrivateNetworkAccessForNavigations,PrivateNetworkAccessForIframes,LocalNetworkAccessChecks',
      '--ignore-certificate-errors', `--host-resolver-rules=MAP machine.example 127.0.0.1, MAP intranet.example 127.0.0.1, MAP probe.example 127.0.0.1, MAP lan-image.example 127.0.0.1, MAP public.example ${PUBLIC[0]}, MAP public-frame.example ${PUBLIC[1]}, MAP * ~NOTFOUND, EXCLUDE 127.0.0.1`,
      '--unsafely-treat-insecure-origin-as-secure=' + [`http://intranet.example:${site.address().port}`, `http://probe.example:${site.address().port}`, publicOrigin].filter(Boolean).join(',')],
  });
} catch (error) {
  rmSync(dir, {recursive: true, force: true});
  console.log('no Chromium: ' + error.message.split('\n')[0]);
  process.exit(77);
}
const done = async code => {
  try { await context.close(); } catch {}
  site.close();
  for (const server of [publicSite, publicFrame]) if (server) server.close();
  machine.close();
  rmSync(dir, {recursive: true, force: true});
  process.exit(code);
};
setTimeout(() => { console.error('timed out'); done(1); }, 90000).unref();

try {
  const worker = context.serviceWorkers()[0] || await context.waitForEvent('serviceworker');
  const id = new URL(worker.url()).host;
  const sw = (f, arg) => worker.evaluate(f, arg);
  const granted = await sw(() => chrome.permissions.getAll());
  const optional = await sw(() => chrome.runtime.getManifest().optional_permissions);
  const consentOpened = await wait(() => context.pages().some(p => p.url().endsWith('/consent.html')), 'the disclosure page');

  // Agreed and paired with the fake Machine (its upload address is the control address's host)
  // A Machine of the person's own on 8443 (address.js takes no other port), the name mapped to 127.0.0.1
  // first as someone who agreed before to history only (consent version 1): no browsing until they turn it on
  await sw(link => chrome.storage.local.set({consent: {at: Date.now(), version: 1}, link, controlPrivate: true}),
    {machine: 'https://machine.example:8443/', upload: 'https://machine.example:8443/', device: 'br_0123456789abcdef', token: TOKEN, label: 'Test'});
  const person = await context.newPage();  // the person's own tab
  await person.goto(`http://127.0.0.1:${site.address().port}/mine`);
  const settings = await context.newPage();
  await settings.goto(`chrome-extension://${id}/options.html`);
  await settings.evaluate(() => chrome.runtime.sendMessage({op: 'sync-now'}));
  await new Promise(resolve => setTimeout(resolve, 3000));
  const beforeAgreeing = frames.filter(f => f.type === 'hello').length;
  const offered = await settings.evaluate(() => !document.getElementById('agree-browse').hidden);
  await sw(() => chrome.storage.local.set({consent: {at: Date.now(), version: 2}}));
  await settings.evaluate(() => chrome.runtime.sendMessage({op: 'sync-now'}));
  // agreed, but paired for history only: its token never browses, a new code gives browsing its own key first
  await new Promise(resolve => setTimeout(resolve, 3000));
  const beforeKey = frames.filter(f => f.type === 'hello').length;
  const keyAsked = await settings.evaluate(() => !document.getElementById('browse-form').hidden);
  await sw(control => chrome.storage.local.get(['link']).then(({link}) => chrome.storage.local.set({link: {...link, control}})), KEY);
  await settings.evaluate(() => chrome.runtime.sendMessage({op: 'sync-now'}));
  const hello = await wait(() => frames.find(f => f.type === 'hello'), 'hello');

  // Chrome takes the rule that keeps private addresses out of the Machine's tabs (RE2 has its own limits)
  const fenceRule = await sw(() => {
    const ids = Control.PRIVATE_FILTERS.map((_, i) => 90 + i);
    const condition = {tabIds: [123456], resourceTypes: ['main_frame']};
    return chrome.declarativeNetRequest.updateSessionRules({removeRuleIds: [...ids, 99], addRules: [
      ...Control.PRIVATE_FILTERS.map((regexFilter, i) => ({id: ids[i], priority: 1, action: {type: 'block'}, condition: {...condition, regexFilter, isUrlFilterCaseSensitive: true}})),
      {id: 99, priority: 1, action: {type: 'block'}, condition: {...condition, requestDomains: Control.PRIVATE_NAMES}}]})
      .then(() => chrome.declarativeNetRequest.updateSessionRules({removeRuleIds: [...ids, 99]})).then(() => 'ok', e => e.message);
  });
  // The old stored opt-in is ignored, and the old options message can no longer turn it on.
  const retired = await settings.evaluate(async () => ({
    present: !!document.querySelector('#private-box, #private-note, #private'),
    savedOn: (await chrome.storage.local.get('controlPrivate')).controlPrivate === true,
    accepted: !!await chrome.runtime.sendMessage({op: 'private', args: {allow: true}}).catch(() => null),
  }));
  const privateRefused = (await call('open', {url: `http://127.0.0.1:${site.address().port}/form`})).error || null;
  const opened = await call('open', {url: publicOrigin ? publicOrigin + '/form' : 'about:blank'});
  const tab = opened.result.tab;
  const groups = await sw(() => chrome.tabGroups.query({}).then(gs => gs.map(g => g.title)));
  const badge = await sw(() => chrome.action.getBadgeText({}));
  const personTab = await sw(url => chrome.tabs.query({url}).then(ts => ts[0].id), person.url());
  const refused = {
    cookies: (await call('cdp', {tab, method: 'Network.getAllCookies'})).error,
    files: (await call('cdp', {tab, method: 'DOM.setFileInputFiles', params: {files: ['/etc/hostname'], nodeId: 1}})).error,
    persons_tab: (await call('cdp', {tab: personTab, method: 'Runtime.evaluate', params: {expression: '1'}})).error,
    close_persons_tab: (await call('close', {tab: personTab})).error,
    file_page: (await call('open', {url: 'file:///etc/hostname'})).error,
  };
  const personsTabStill = await sw(id => chrome.tabs.get(id).then(() => true, () => false), personTab);

  const publicChecks = publicOrigin ? await checkPublicTab(context, sw, tab) : {};

  // Stop, from the extension's button
  // (opened in the person's window: Playwright's own new page would go to the last window, the Machine's)
  const [popup] = await Promise.all([context.waitForEvent('page'),
    sw(([url, near]) => chrome.tabs.get(near).then(t => chrome.tabs.create({url, windowId: t.windowId})), [`chrome-extension://${id}/popup.html`, personTab])]);
  await popup.waitForLoadState();
  await popup.click('#stop');
  const stopped = await wait(() => frames.find(f => f.type === 'state' && f.stopped), 'Stop');
  // (getTargets' attached counts Playwright's own connection too: ask the extension's)
  const attachedAfter = await sw(id => chrome.debugger.sendCommand({tabId: id}, 'Runtime.evaluate', {expression: '1'}).then(() => true, () => false), tab);
  const badgeAfter = await sw(() => chrome.action.getBadgeText({}));
  const afterStop = (await call('open', {url: 'about:blank'})).error;
  const tabAfterStop = await sw(id => chrome.tabs.get(id).then(() => true, () => false), tab);

  // A page of the person's own network that its site's service worker already keeps: the
  // Machine's tab asks the network (where its address shows), and nothing of the page reaches the Machine
  const hellosBefore = frames.filter(f => f.type === 'hello').length;
  await settings.evaluate(() => chrome.runtime.sendMessage({op: 'resume'}));
  await wait(() => frames.filter(f => f.type === 'hello').length > hellosBefore, 'a new connection after Resume');
  const intranet = `http://intranet.example:${site.address().port}/cached`;
  await person.goto(intranet);
  const cachedByWorker = await person.evaluate(async () => {
    await navigator.serviceWorker.ready;
    for (let i = 0; i < 50; i++) {
      if (navigator.serviceWorker.controller && await caches.match('/cached')) return true;
      await new Promise(r => setTimeout(r, 100));
    }
    return false;
  });
  await person.reload();  // the person's own tab now gets it from the worker
  const personFromWorker = cachedHits.length;
  const framesBefore = frames.length;
  const machineOpen = await call('open', {url: intranet});
  await new Promise(resolve => setTimeout(resolve, 1500));
  const machineTab = machineOpen.result && machineOpen.result.tab;
  const read = machineTab ? await call('cdp', {tab: machineTab, method: 'Runtime.evaluate', params: {expression: 'document.body.innerText', returnByValue: true}}) : machineOpen;
  const cachedIntranet = {cachedByWorker, read: read.error || 'read', leaked: JSON.stringify(frames.slice(framesBefore)).includes('INTRANET-MARKER'),
    askedTheNetwork: cachedHits.length > personFromWorker,
    tabLeft: machineTab ? await sw(id => chrome.tabs.get(id).then(() => true, () => false), machineTab) : false};

  // A public page with a frame of another site (a process of its own) whose address is on the
  // person's own network: the frame's own session (auto-attach) sees it, and the tab closes before anything of it,
  // a screenshot included, reaches the Machine
  let lanFrame = 'no public address';
  if (publicSite) {
    const framesBefore2 = frames.length;
    const framedOpen = await call('open', {url: publicOrigin + '/'});
    const framedTab = framedOpen.result && framedOpen.result.tab;
    await new Promise(resolve => setTimeout(resolve, 2000));
    const shot = framedTab ? await call('cdp', {tab: framedTab, method: 'Page.captureScreenshot', params: {}}) : framedOpen;
    lanFrame = {opened: !!framedTab, imageAsked: frameHits.length > 0, screenshot: shot.error || 'taken',
      leaked: JSON.stringify(frames.slice(framesBefore2)).includes('LAN-IMAGE-MARKER'),
      tabLeft: framedTab ? await sw(id => chrome.tabs.get(id).then(() => true, () => false), framedTab) : false};
  }

  // The rule that keeps every WebSocket out of the Machine's tabs (Control.socketsRule, the one
  // the extension sets), as Chrome holds to it in a loaded page; without it the same socket goes
  // (a host of its own: intranet.example's service worker above would answer its pages, as never in the Machine's tabs)
  const page = await context.newPage();
  await page.goto(`http://probe.example:${site.address().port}/form`);
  const pageTab = await sw(url => chrome.tabs.query({}).then(tabs => tabs.find(t => t.url === url).id), page.url());
  // the rules the extension sets for its tabs (Control.socketsRule, workersRule), on this tab;
  // the page loaded again under them (a page's policy comes with it)
  const rule = async on => {
    await sw(([tab, on]) => chrome.declarativeNetRequest.updateSessionRules({removeRuleIds: [Control.socketsRule([]).id, Control.workersRule([]).id],
      addRules: on ? [Control.socketsRule([tab]), Control.workersRule([tab])] : []}), [pageTab, on]);
    await page.reload();
  };
  const port = site.address().port;
  // each way a page can open a socket: its own, a dedicated, a shared and a service worker's
  const ways = {
    page: () => page.evaluate(port => { new WebSocket(`ws://probe.example:${port}/socket-page`); }, port),
    dedicated: () => page.evaluate(() => { new Worker('/probe/dedicated.js'); }),
    shared: () => page.evaluate(() => { window.probeShared = new SharedWorker('/probe/shared.js?' + Math.random()); window.probeShared.port.start(); }),
    // from a fresh frame's own JavaScript (an about:blank one inherits its page's policy)
    frame: () => page.evaluate(() => {
      const frame = document.body.appendChild(document.createElement('iframe'));
      window.probeFrame = new frame.contentWindow.SharedWorker('/probe/shared.js?frame' + Math.random());
      window.probeFrame.port.start();
    }),
    // from an isolated world of the debugger's (as the Machine's commands may make)
    isolated: () => sw(async tab => {
      await chrome.debugger.attach({tabId: tab}, '1.3').catch(() => undefined);
      const {frameTree} = await chrome.debugger.sendCommand({tabId: tab}, 'Page.getFrameTree');
      const {executionContextId} = await chrome.debugger.sendCommand({tabId: tab}, 'Page.createIsolatedWorld', {frameId: frameTree.frame.id, worldName: 'probe'});
      await chrome.debugger.sendCommand({tabId: tab}, 'Runtime.evaluate', {contextId: executionContextId,
        expression: "self.probeWorld = new SharedWorker('/probe/shared.js?world' + Math.random()); self.probeWorld.port.start(); 1"});
      await chrome.debugger.detach({tabId: tab});
    }, pageTab),
    service: () => page.evaluate(async () => {
      const reg = await navigator.serviceWorker.register('/probe/service.js', {scope: '/probe/'});
      const worker = reg.active || await new Promise(resolve => {
        const w = reg.installing || reg.waiting;
        w.addEventListener('statechange', () => w.state === 'activated' && resolve(w));
      });
      worker.postMessage('go');
    }),
  };
  const probe = async (ruled, way) => {
    await rule(ruled);
    const before = socketHits.length;
    const error = await ways[way]().then(() => null, e => e.message);
    await new Promise(resolve => setTimeout(resolve, 1500));
    const reached = socketHits.slice(before).some(u => u.startsWith('/socket-'));
    if (!ruled && !reached) fail(way + ' never opened its socket: ' + error);  // the probe itself works
    return reached;
  };
  const sockets = {};
  for (const way of Object.keys(ways)) sockets[way] = {blocked: !await probe(true, way), withoutTheRule: await probe(false, way)};
  // WebTransport (HTTP/3, which nothing here serves): whether Chrome has it, and what the page gets with and without
  const transport = async ruled => {
    await rule(ruled);
    return page.evaluate(async port => {
      if (typeof WebTransport === 'undefined') return 'none';
      try { const t = new WebTransport(`https://probe.example:${port}/wt`); await t.ready; return 'open'; } catch (e) { return String(e.message || e).slice(0, 120); }
    }, port);
  };
  sockets.webtransport = {ruled: await transport(true), withoutTheRule: await transport(false)};
  await page.close();

  // Chrome's per-site access limited (as on the extension's page, on click or some sites): browsing turns off at once,
  // its connection closes, and so does every tab of the Machine's
  const lastTab = (await call('open', {url: 'about:blank'})).result;
  const closes = frames.filter(f => f.type === 'closed').length;  // (Resume's own: a new connection after Stop)
  const live = () => !!socket && !socket.destroyed && frames.filter(f => f.type === 'closed').length === closes;
  const access = {before: await sw(() => chrome.permissions.contains({origins: ['<all_urls>']})), connected: live()};
  // (as the person does it: Site access on Chrome's extensions page, through that page's own API)
  const extensions = await context.newPage();
  await extensions.goto('chrome://extensions/?id=' + id);
  access.limited = await extensions.evaluate(id => new Promise(resolve => chrome.developerPrivate.updateExtensionConfiguration(
    {extensionId: id, hostAccess: 'ON_CLICK'}, () => resolve(chrome.runtime.lastError ? chrome.runtime.lastError.message : 'on click'))), id);
  await extensions.close();
  access.after = await sw(() => chrome.permissions.contains({origins: ['<all_urls>']}));
  await wait(() => !live(), 'the connection closing', 10000).catch(() => undefined);
  access.closed = !live();
  access.tabOpen = lastTab && lastTab.tab ? await sw(id => chrome.tabs.get(id).then(() => true, () => false), lastTab.tab) : 'no tab: ' + JSON.stringify(lastTab);

  console.log(JSON.stringify({
    permissions: granted.permissions.sort(), optional, consentOpened, beforeAgreeing, offered, protocol: upgrade.protocol, origin: upgrade.origin,
    hello: {prefer: hello.prefer, stopped: hello.stopped, version: hello.version, label: hello.label},
    ...publicChecks, groups, badge, refused, personsTabStill, stopped: stopped.stopped, attachedAfter,
    badgeAfter, afterStop, tabAfterStop, privateRefused, retired, fenceRule, beforeKey, keyAsked, cachedIntranet, lanFrame, sockets, access,
  }));
  await done(0);
} catch (error) {
  console.error(error.stack || String(error));
  await done(1);
}
