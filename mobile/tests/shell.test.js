// The app's own JavaScript: which addresses count as the owner's Machine, the start page's words, and what runs in
// the Machine's page (www/inject.js). Run: cd mobile && npm test (tests/test_mobile_shell.py runs it too).
'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const MachineUrl = require('../www/machine-url.js');

const www = path.join(__dirname, '..', 'www');

test('a hosted Machine is reached through sign-in, whatever was typed', () => {
  for (const t of ['app.themachine.computer', 'https://app.themachine.computer/x', 'sam.app.themachine.computer']) {
    assert.deepEqual(MachineUrl.parse(t), {url: 'https://app.themachine.computer/', kind: 'hosted'});
  }
});

test('a Machine of their own is a Tailscale or its own https address', () => {
  assert.deepEqual(MachineUrl.parse('machine.tail1234.ts.net'), {url: 'https://machine.tail1234.ts.net/', kind: 'own'});
  assert.deepEqual(MachineUrl.parse(' https://Machine.tail1234.ts.net/dash '), {url: 'https://machine.tail1234.ts.net/dash/', kind: 'own'});
  // 443 and 8443 (a self-hosted Machine's default port) only
  assert.deepEqual(MachineUrl.parse('machine.tail1234.ts.net:8443'), {url: 'https://machine.tail1234.ts.net:8443/', kind: 'own'});
  assert.deepEqual(MachineUrl.parse('https://machine.tail1234.ts.net:443/'), {url: 'https://machine.tail1234.ts.net/', kind: 'own'});
  // A dashboard on its own https domain, on 443 or 8443
  assert.deepEqual(MachineUrl.parse('example.com'), {url: 'https://example.com/', kind: 'own'});
  assert.deepEqual(MachineUrl.parse('https://Desk.Example.co.uk:8443/assistant'), {url: 'https://desk.example.co.uk:8443/assistant/', kind: 'own'});
  assert.deepEqual(MachineUrl.parse('localhost'), {error: 'address'});
  assert.deepEqual(MachineUrl.parse(''), {error: 'address'});
  for (const bad of ['http://machine.tail1234.ts.net', 'https://machine.tail1234.ts.net:8080', 'https://machine.tail1234.ts.net:444',
    'https://alex.app.themachine.computer:8443',
    'https://u:p@machine.tail1234.ts.net', 'https://tail1234.ts.net', 'javascript:alert(1)',
    'https://machine.tail1234.ts.net/a%2f..',
    // no plain http, user, other port, IP address, bare name or hosted name on its own
    'http://my.example.com', 'https://u@my.example.com', 'https://my.example.com:8080', 'https://my.example.com:444',
    'https://192.168.1.10', 'https://10.0.0.1:8443', 'https://[fd7a::1]', 'https://100.64.0.1', 'https://desk', 'https://desk.local1',
    'https://a.b.sam.app.themachine.computer', 'https://-x.example.com', 'https://x_y.example.com', 'https://my.example.com/a b']) {
    assert.ok(MachineUrl.parse(bad).error, bad);
  }
});

test('only a Machine\'s own manifest (or its refusal) counts as a Machine', () => {
  const manifest = JSON.stringify({name: 'The Machine', start_url: '.', icons: []});
  assert.ok(MachineUrl.isMachine(200, manifest));
  assert.ok(MachineUrl.isMachine(403, JSON.stringify({error: 'Use the owner-authenticated Tailscale dashboard'})));
  for (const [status, body] of [[200, '<html>Welcome</html>'], [200, JSON.stringify({name: 'Other app', start_url: '.', icons: []})],
    [200, JSON.stringify({name: 'The Machine'})], [200, 'null'], [200, ''], [404, manifest], [403, JSON.stringify({error: 'Forbidden'})],
    [302, manifest], [500, manifest]]) {
    assert.ok(!MachineUrl.isMachine(status, body), `${status} ${body}`);
  }
});

// Deeper under themachine.computer only a hosted dashboard is a Machine's: <name>.mcp.themachine.computer ends TLS on
// that tenant's own Machine, so a look-alike there would get the owner's sign-in. Right under it, the names the cloud
// serves itself are no Machine's. The same addresses as extension/tests/sync.test.js.
const TENANT_OR_CLOUD = ['https://sam.mcp.themachine.computer/', 'Sam.MCP.TheMachine.Computer:8443/assistant',
  'https://x.mcp.themachine.computer/', 'https://my.mcp.themachine.computer/', 'https://a.b.mcp.themachine.computer/',
  'https://mcp.themachine.computer/', 'https://www.themachine.computer/',
  'https://api.themachine.computer/', 'https://network.themachine.computer/', 'https://network2.themachine.computer/',
  'https://relay.themachine.computer/', 'https://mail.themachine.computer/', 'https://themachine.computer/',
  'https://a.b.themachine.computer/', 'https://my.x.themachine.computer/', 'https://sam.mcp.themachine.computer./',
  'https://my.themachine.computer./', 'https://a.b.app.themachine.computer/', 'https://app.themachine.computer:8443/'];

test('under themachine.computer: a hosted dashboard, or a self-hosted name right under it that is not the cloud\'s', () => {
  for (const bad of TENANT_OR_CLOUD) {
    assert.deepEqual(MachineUrl.parse(bad), {error: 'address'}, bad);
    assert.ok(!MachineUrl.valid(bad), bad);  // one saved before no longer opens
  }
  assert.ok(!MachineUrl.ownHost('sam.mcp.themachine.computer'));
  assert.ok(!MachineUrl.ownHost('app.themachine.computer'));
  assert.ok(MachineUrl.valid('https://sam.app.themachine.computer/'));
  assert.deepEqual(MachineUrl.parse('https://sam.app.themachine.computer/'), {url: 'https://app.themachine.computer/', kind: 'hosted'});
  assert.deepEqual(MachineUrl.parse('https://my.themachine.computer/'), {url: 'https://my.themachine.computer/', kind: 'own'});
  assert.deepEqual(MachineUrl.parse('My.TheMachine.Computer:8443/assistant'), {url: 'https://my.themachine.computer:8443/assistant/', kind: 'own'});
  assert.ok(MachineUrl.valid('https://my.themachine.computer/'));
  assert.ok(MachineUrl.ownHost('my.themachine.computer'));
  assert.deepEqual(MachineUrl.parse('themachine.computer.example.net'), {url: 'https://themachine.computer.example.net/', kind: 'own'});
});

test('only a normal saved address opens', () => {
  assert.ok(MachineUrl.valid('https://my.example.com:8443/assistant/'));
  assert.ok(!MachineUrl.valid('https://my.example.com'));
  assert.ok(MachineUrl.valid('https://sam.app.themachine.computer/'));
  assert.ok(MachineUrl.valid('https://machine.tail1234.ts.net/'));
  assert.ok(MachineUrl.valid('https://machine.tail1234.ts.net:8443/'));
  assert.ok(!MachineUrl.valid('https://machine.tail1234.ts.net:8080/'));
  assert.ok(!MachineUrl.valid('https://sam.app.themachine.computer/x'));
  assert.ok(!MachineUrl.valid('https://app.themachine.computer/'));
  assert.ok(!MachineUrl.valid('https://machine.tail1234.ts.net'));
  assert.ok(!MachineUrl.valid('https://a.b.sam.app.themachine.computer/'));
  assert.ok(!MachineUrl.valid(null));
});

test('a sign-in only comes back to a hosted Machine\'s own handoff', () => {
  const t = 'A'.repeat(32);
  assert.deepEqual(MachineUrl.signinTarget(`https://sam.app.themachine.computer/_machine/auth?t=${t}&to=app`),
    {auth: `https://sam.app.themachine.computer/_machine/auth?t=${t}&to=app`, machine: 'https://sam.app.themachine.computer/'});
  for (const bad of [`https://evil.com/_machine/auth?t=${t}`, `https://sam.app.themachine.computer/other?t=${t}`,
    'https://sam.app.themachine.computer/_machine/auth?t=short', `http://sam.app.themachine.computer/_machine/auth?t=${t}`]) {
    assert.equal(MachineUrl.signinTarget(bad), null, bad);
  }
});

test('a connection\'s sign-in opens in the sign-in sheet, the account\'s other pages do not', () => {
  const t = 'A'.repeat(43), link = 'B'.repeat(32);
  assert.equal(MachineUrl.connectionStart(`https://app.themachine.computer/hop?t=${t}&app=1`), `https://app.themachine.computer/hop?t=${t}&app=1`);
  assert.equal(MachineUrl.connectionStart(`https://app.themachine.computer/connect/start/${link}`), `https://app.themachine.computer/connect/start/${link}?app=1`);
  for (const bad of [`https://app.themachine.computer/hop?t=${t}`, `https://app.themachine.computer/hop?t=${t}&app=1&x=1`,
    `https://evil.com/hop?t=${t}&app=1`, `http://app.themachine.computer/hop?t=${t}&app=1`, `https://app.themachine.computer:8443/hop?t=${t}&app=1`,
    `https://sam.app.themachine.computer/connect/start/${link}`, `https://app.themachine.computer/connect/start/${link}?x=1`,
    'https://app.themachine.computer/connect/start/short', 'https://app.themachine.computer/account', 'https://app.themachine.computer/open', '']) {
    assert.equal(MachineUrl.connectionStart(bad), null, bad);
  }
});

test('a connection\'s sign-in comes back only to a part of the dashboard', () => {
  for (const ok of ['connect=shortcut/c_0123456789abcdef', 'connect=zoom/f_0123456789abcdef', 'connect=stripe/stopped', 'connect=notion', 'connect=search_console', 'connect=chatgpt',
    'signed-in=shortcut', 'signed-in=microsoft_docs/again']) {
    assert.equal(MachineUrl.connectedPart(ok), ok);
  }
  for (const bad of ['connect=shortcut/c_0123', 'connect=x/https://evil.com', 'signed-in=Shortcut', 'chat=1', 'connect=a#b', '', null,
    'signed-in=x/again\njavascript:1']) {
    assert.equal(MachineUrl.connectedPart(bad), null, String(bad));
  }
});

test('every start page word is in every language, and the pages use only known words', () => {
  const ctx = {};
  vm.runInNewContext(fs.readFileSync(path.join(www, 'strings.js'), 'utf8'), ctx);
  const {S, pick} = ctx.MachineStrings;
  assert.deepEqual(Object.keys(S).sort(), ['de', 'en', 'es', 'fr', 'it', 'ja', 'ko', 'nl', 'pt-BR', 'ru', 'zh-CN']);
  const keys = Object.keys(S.en).sort();
  for (const [lang, words] of Object.entries(S)) {
    assert.deepEqual(Object.keys(words).sort(), keys, lang);
    for (const [k, v] of Object.entries(words)) {
      assert.ok(v.trim(), `${lang}.${k}`);
      assert.ok(!v.includes('—'), `${lang}.${k} has an em dash`);
    }
  }
  for (const page of ['index.html', 'offline.html']) {
    for (const [, k] of fs.readFileSync(path.join(www, page), 'utf8').matchAll(/data-t="([^"]+)"/g)) assert.ok(k in S.en, `${page}: ${k}`);
  }
  for (const k of fs.readFileSync(path.join(www, 'app.js'), 'utf8').matchAll(/\bT\.(\w+)/g)) assert.ok(k[1] in S.en, k[1]);
  assert.equal(pick(['pt-PT']), 'pt-BR');
  assert.equal(pick(['nl-BE', 'en']), 'nl');
  assert.equal(pick(['ja-JP']), 'ja');
  assert.equal(pick(['zh-TW']), 'zh-CN');
  assert.equal(pick(['tr']), 'en');
});

test('no sign-up, plans or prices on the start pages (accounts are made and paid for on the web)', () => {
  const ctx = {};
  vm.runInNewContext(fs.readFileSync(path.join(www, 'strings.js'), 'utf8'), ctx);
  const all = JSON.stringify(ctx.MachineStrings.S.en).toLowerCase() + fs.readFileSync(path.join(www, 'index.html'), 'utf8').toLowerCase();
  for (const word of ['sign up', 'subscribe', 'price', 'trial', 'upgrade', 'buy', '€', '$']) assert.ok(!all.includes(word), word);
  assert.ok(!/href="https?:/.test(fs.readFileSync(path.join(www, 'index.html'), 'utf8')), 'no links out of the start page');
});

test('the start page\'s mascot blinks with the dashboard\'s frames, never with reduced motion', async () => {
  const brand = path.join(__dirname, '..', '..', 'brand');
  assert.ok(fs.readFileSync(path.join(www, 'img', 'machine.png')).equals(fs.readFileSync(path.join(brand, 'app-icon-192.png'))));
  assert.ok(fs.readFileSync(path.join(www, 'img', 'machine-blink.png')).equals(fs.readFileSync(path.join(brand, 'avatar-blink.png'))));
  for (const page of ['index.html', 'offline.html']) {
    const html = fs.readFileSync(path.join(www, page), 'utf8');
    assert.ok(html.includes('<script src="blink.js"></script>'), page);
    for (const [img] of html.matchAll(/<img class="avatar[^>]*>/g)) assert.match(img, /data-blink="img\/machine-blink\.png"/, page);
  }
  const run = async reduced => {
    const timers = [], srcs = [];
    const img = {dataset: {blink: 'img/machine-blink.png'}, isConnected: true, attrs: {src: 'img/machine.png'},
      getAttribute(k) { return this.attrs[k]; }, setAttribute(k, v) { this.attrs[k] = v; srcs.push(v); },
      getBoundingClientRect: () => ({width: 132}), closest: () => null};
    const ctx = {window: {matchMedia: true}, matchMedia: () => ({matches: reduced, addEventListener() {}}), Math, Promise, Map,
      document: {hidden: false, querySelectorAll: () => [img], addEventListener() {}},
      Image: class { decode() { return Promise.resolve(); } }, setTimeout: (f, ms) => { timers.push([f, ms]); return timers.length; }, clearTimeout() {}};
    vm.runInNewContext(fs.readFileSync(path.join(www, 'blink.js'), 'utf8'), ctx);
    await new Promise(r => setTimeout(r, 0));
    for (let i = 0; i < 4 && timers.length; i++) timers.shift()[0]();
    return srcs;
  };
  const blinked = await run(false);
  assert.deepEqual(blinked.slice(0, 2), ['img/machine-blink.png', 'img/machine.png']);
  assert.deepEqual(await run(true), []);
});

// www/inject.js in a fake Machine page
function page(href, {sessionOk = true, share = false, files = false} = {}) {
  const calls = [];
  const store = new Map();
  const clicks = [], posted = [], toasts = [];
  const win = {
    location: {href, hash: ''},
    localStorage: {getItem: k => store.get(k) ?? null, setItem: (k, v) => store.set(k, v)},
    fetch: async (url, opts = {}) => {
      calls.push({url, method: opts.method || 'GET', headers: opts.headers || {}, body: opts.body && JSON.parse(opts.body)});
      if (url.endsWith('api/session')) return {ok: sessionOk, status: sessionOk ? 200 : 401, json: async () => ({csrf: 'c1'})};
      if (url.includes('/api/action')) return {ok: true, status: 200, json: async () => ({ok: true, registered: true, id: 'dev_1'})};
      if (url.includes('missing')) return {ok: false, status: 404};
      const sent = url.includes('chat-file') ? 'attachment; filename="notes.txt"' : '';
      return {ok: true, status: 200, headers: {get: k => k === 'Content-Disposition' ? sent : null}, blob: async () => ({size: 2, type: 'text/plain', b64: 'aGk='})};
    },
    setTimeout, atob: s => Buffer.from(s, 'base64').toString('binary'), File: class { constructor(parts, name, o) { Object.assign(this, {parts, name, type: o.type}); } },
    Uint8Array, JSON, Date, URL, String, Error, Promise, Array,
  };
  if (share) win.machineShare = d => { win.shared = d; return true; };
  if (files) Object.assign(win, {
    MachineFiles: {postMessage: m => posted.push(JSON.parse(m))},
    document: {addEventListener: (type, f) => { if (type === 'click') clicks.push(f); }},
    HTMLAnchorElement: class { click() {} },
    FileReader: class { readAsDataURL(b) { this.result = 'data:text/plain;base64,' + b.b64; this.onload(); } },
    toast: (text, bad) => toasts.push([text, bad]),
    decodeURIComponent,
  });
  const run = vm.runInNewContext('(' + fs.readFileSync(path.join(www, 'inject.js'), 'utf8') + ')', Object.assign(win, {window: win}));
  // a tap on a link, as the page's own click listener sees it
  const tap = async attrs => {
    const a = {href: attrs.href, target: attrs.target || '', textContent: attrs.text || '', title: '', isConnected: true,
      hasAttribute: n => n in attrs, getAttribute: n => (n in attrs ? attrs[n] : null), closest: () => a};
    const e = {target: a, defaultPrevented: false, preventDefault() { this.defaultPrevented = true; }};
    clicks.forEach(f => f(e));
    await new Promise(r => setTimeout(r, 0));
    return e.defaultPrevented;
  };
  return {win, calls, store, run, posted, toasts, tap};
}

test('inject: does nothing outside the saved Machine', async () => {
  const p = page('https://evil.com/');
  assert.equal(Object.keys(await p.run({base: 'https://sam.app.themachine.computer/', push: {platform: 'fcm', token: 'x'.repeat(30)}})).length, 0);
  assert.equal(p.calls.length, 0);
});

test('inject: registers the push token once a week, with the page\'s own sign-in', async () => {
  const p = page('https://sam.app.themachine.computer/');
  const payload = {base: 'https://sam.app.themachine.computer/', push: {platform: 'fcm', token: 'x'.repeat(30), label: 'Pixel'}};
  assert.equal((await p.run(payload)).push, 'registered');
  const post = p.calls.find(c => c.method === 'POST');
  assert.equal(post.url, 'https://sam.app.themachine.computer/api/action');
  assert.equal(post.headers['X-CSRF-Token'], 'c1');
  assert.deepEqual(post.body, {action: 'app_push_register', args: {platform: 'fcm', token: 'x'.repeat(30), sandbox: false, label: 'Pixel', fetch: false}});
  p.calls.length = 0;
  assert.equal((await p.run(payload)).push, undefined);
  assert.equal(p.calls.length, 0);
});

test('inject: the Machine\'s browser on its own gets a floating close back to the dashboard', async () => {
  const made = [];
  const fake = href => { const p = page(href); Object.assign(p.win, {
    history: {length: 1, back() { p.win.wentBack = true; }},
    document: {referrer: '', body: {appendChild: el => made.push(el)}, documentElement: {}, getElementById: id => made.find(el => el.id === id) || null,
      addEventListener() {},
      createElement: () => { const el = {style: {}, attrs: {}, on: {}, setAttribute(k, v) { this.attrs[k] = v; }, addEventListener(k, f) { this.on[k] = f; }}; return el; }},
  }); p.win.location.replace = u => { p.win.replaced = u; }; return p; };
  const base = 'https://sam.app.themachine.computer/';
  const v = fake(base + 'browser/?autoconnect=1');
  await v.run({base});
  assert.equal(made.length, 1);
  assert.equal(made[0].attrs['aria-label'], 'Close the browser');
  assert.match(made[0].style.cssText, /width:44px;height:44px/);
  assert.match(made[0].style.cssText, /safe-area-inset-top/);
  made[0].on.click();
  assert.equal(v.win.replaced, base);
  await v.run({base});
  assert.equal(made.length, 1, 'once');
  made.length = 0;
  await fake(base).run({base});
  assert.equal(made.length, 0, 'not on the dashboard');
});

test('inject: a failed sign-in leaves the token for next time', async () => {
  const p = page('https://sam.app.themachine.computer/', {sessionOk: false});
  assert.equal((await p.run({base: 'https://sam.app.themachine.computer/', push: {platform: 'fcm', token: 'y'.repeat(30)}})).push, 'failed');
  assert.equal(p.store.size, 0);
});

test('inject: a share opens New to-do filled in, or adds the text as a to-do on an older dashboard', async () => {
  const share = {text: 'Look at this https://example.com', files: [{name: 'a.txt', type: 'text/plain', data: Buffer.from('hi').toString('base64')}]};
  const p = page('https://sam.app.themachine.computer/', {share: true});
  assert.equal((await p.run({base: 'https://sam.app.themachine.computer/', share})).share, 'opened');
  assert.equal(p.win.shared.text, share.text);
  assert.equal(p.win.shared.files[0].name, 'a.txt');
  const old = page('https://sam.app.themachine.computer/');
  assert.equal((await old.run({base: 'https://sam.app.themachine.computer/', share})).share, 'added');
  assert.equal(old.calls.find(c => c.method === 'POST').body.action, 'card_new');
});

test('a share is handed over only to a signed-in dashboard, not to a page that says the Machine is starting', () => {
  const java = fs.readFileSync(path.join(__dirname, '..', 'android/app/src/main/java/computer/themachine/app/MachineShellPlugin.java'), 'utf8');
  const probe = /TAKES_SHARE = "(.*?)";/.exec(java)[1];
  const takes = script => { const c = vm.createContext({}); vm.runInContext('var window=globalThis;' + script, c); return vm.runInContext(probe, c); };
  assert.equal(takes(''), false, 'the note while the Machine starts');
  assert.equal(takes('window.machineShare=()=>true;let csrfLive=""'), false, 'signed out: it reloads after the sign-in');
  assert.equal(takes('window.machineShare=()=>true;let csrfLive="c1"'), true);
  assert.equal(takes('window.machineShare=()=>true'), true, 'a dashboard without that name');
});

test('inject: a tapped notification opens its to-do in the list, not its chat, and only a plain id', async () => {
  const base = 'https://sam.app.themachine.computer/', id = '0123456789abcdef';
  const tapped = async extra => { const p = page(base); await p.run({base, ...extra}); return p.win.location.hash; };
  // a to-do: in the list, in view and highlighted; its chat only when it isn't in the list (done, snoozed, gone)
  assert.equal(await tapped({tag: id}), 'card=' + id + '&or=chat');
  // Open draft: the to-do in the list, where its draft shows in full
  assert.equal(await tapped({tag: id, card: true}), 'card=' + id);
  // a tag that is no to-do (the morning, a Fleet question): the dashboard sends it to its own view (pushRoute)
  assert.equal(await tapped({tag: 'digest'}), 'chat=digest');
  assert.equal(await tapped({tag: 'fleet-brief'}), 'chat=fleet-brief');
  assert.equal(await tapped({tag: 'x"><script>'}), '');
});

test('inject: an app that shows the notification itself says so, and registers again at once after the update', async () => {
  const p = page('https://sam.app.themachine.computer/');
  const base = 'https://sam.app.themachine.computer/', token = 'x'.repeat(30);
  assert.equal((await p.run({base, push: {platform: 'fcm', token}})).push, 'registered');
  p.calls.length = 0;
  // The same token, now with fetch (the new app): not "fresh", so the Machine hears it within the week
  assert.equal((await p.run({base, push: {platform: 'fcm', token, fetch: true}})).push, 'registered');
  assert.equal(p.calls.find(c => c.method === 'POST').body.args.fetch, true);
  p.calls.length = 0;
  assert.equal((await p.run({base, push: {platform: 'fcm', token, fetch: true}})).push, undefined);
  assert.equal(p.calls.length, 0);
});

test('inject: keeps the phone\'s id with the token, for Settings to tell this phone', async () => {
  const p = page('https://sam.app.themachine.computer/');
  await p.run({base: 'https://sam.app.themachine.computer/', push: {platform: 'fcm', token: 'z'.repeat(30)}});
  assert.equal(JSON.parse(p.store.get('machine-app-push')).id, 'dev_1');
});

test('inject: a download on the Machine goes to the app; a linked file opens there; another site\'s is left alone', async () => {
  const base = 'https://sam.app.themachine.computer/';
  const p = page(base, {files: true});
  await p.run({base});
  assert.equal(await p.tap({href: base + 'api/chat-file?id=1', download: 'list.csv'}), true);
  assert.equal(await p.tap({href: base + 'api/chat-file?id=2', target: '_blank', text: 'shown name'}), true);
  assert.equal(await p.tap({href: 'https://example.com/a.pdf', download: 'a.pdf'}), false);
  assert.equal(await p.tap({href: base + '#settings', target: '_blank'}), false);
  await new Promise(r => setTimeout(r, 5));
  assert.deepEqual(p.posted.map(x => [x.name, x.open, x.data]), [['list.csv', false, 'aGk='], ['notes.txt', true, 'aGk=']]);
});

test('inject: an image the page made goes to the phone\'s share sheet, a download to the phone', async () => {
  const base = 'https://sam.app.themachine.computer/';
  const p = page(base, {files: true});
  await p.run({base});
  assert.equal(await p.win.__machineShareFile({size: 2, type: 'image/png', b64: 'aGk='}, 'the-machine-500-todos.png'), true);
  // the dashboard's Download image: a blob: link of the Machine's own page
  assert.equal(await p.tap({href: 'blob:https://sam.app.themachine.computer/1b2c', download: 'the-machine-500-todos.png'}), true);
  assert.equal(await p.tap({href: 'blob:https://example.com/1b2c', download: 'x.png'}), false);
  await new Promise(r => setTimeout(r, 5));
  assert.deepEqual(p.posted.map(x => [x.name, x.share, x.open]), [['the-machine-500-todos.png', true, false], ['the-machine-500-todos.png', false, false]]);
  assert.equal(await p.win.__machineShareFile({size: 30 * 1024 * 1024, type: 'image/png', b64: ''}, 'big.png'), false);  // too big: the page says so
});

test('inject: a file that can\'t be fetched says so', async () => {
  const base = 'https://sam.app.themachine.computer/';
  const p = page(base, {files: true});
  await p.run({base});
  await p.tap({href: base + 'api/agent-file?path=missing.md', target: '_blank'});
  await new Promise(r => setTimeout(r, 5));
  assert.equal(p.posted.length, 0);
  assert.deepEqual(p.toasts, [['That file couldn’t be read.', true]]);
});

test('inject: no file hook without the app\'s own bridge', async () => {
  const p = page('https://sam.app.themachine.computer/');
  await p.run({base: 'https://sam.app.themachine.computer/'});
  assert.equal(p.win.__machineFiles, undefined);
});

// the app's MachinePhone in a fake Machine page: the phone's answers, as Android gives them
function phone(p, answers) {
  const asked = [];
  p.win.MachinePhone = {postMessage: m => {
    const q = JSON.parse(m);
    asked.push(q.ask);
    setTimeout(() => p.win.MachinePhone.onmessage({data: JSON.stringify({id: q.id, ...answers[q.ask]})}), 0);
  }};
  return asked;
}

test('inject: the phone asks about the microphone and notifications; Open settings only once it won\'t ask again', async () => {
  const base = 'https://sam.app.themachine.computer/', device = {platform: 'fcm', label: 'Pixel'};
  const p = page(base), asked = phone(p, {mic: {state: 'blocked'}, push: {state: 'blocked'}, pushOn: {state: 'blocked'},
    settings: {state: 'ok'}, tailscale: {state: 'off'}, recordMeeting: {state: 'ok'},
    canSay: {state: 'on'}, say: {state: 'ok'}, sayStop: {state: 'ok'}});
  await p.run({base, device});
  assert.equal(await p.win.machinePhone.state('mic'), 'blocked');
  assert.equal(await p.win.machinePhone.state('push'), 'blocked');
  assert.equal(await p.win.machinePhone.pushOn(), 'blocked');
  await p.win.machinePhone.settings();
  // The offline bar's Open Tailscale: the app opens Tailscale itself, or says it isn't on the phone
  assert.equal((await p.win.machinePhone.tailscale()).state, 'off');
  assert.deepEqual(asked, ['notes', 'mic', 'push', 'pushOn', 'settings', 'tailscale']);  // notes: on load, quietly
  assert.equal((await p.win.machinePhone.recordMeeting()).state, 'ok');
  assert.equal(asked.at(-1), 'recordMeeting');
  // The morning story's Listen: the phone's own voice, where it has one for the language
  assert.equal(await p.win.machinePhone.canSay('nl'), true);
  assert.equal((await p.win.machinePhone.say('Goedemorgen', 'nl')).state, 'ok');
  await p.win.machinePhone.sayStop();
  assert.deepEqual(asked.slice(-3), ['canSay', 'say', 'sayStop']);
  assert.equal(p.calls.length, 0);

  const q = page(base);
  phone(q, {pushOn: {state: 'on', token: 'f'.repeat(40)}});
  await q.run({base, device});
  assert.equal(await q.win.machinePhone.pushOn(), 'on');
  const post = q.calls.find(c => c.method === 'POST');
  assert.deepEqual(post.body, {action: 'app_push_register', args: {platform: 'fcm', token: 'f'.repeat(40), sandbox: false, label: 'Pixel', fetch: false}});
  assert.equal(JSON.parse(q.store.get('machine-app-push')).id, 'dev_1');

  const old = page(base);
  await old.run({base, device});
  assert.equal(old.win.machinePhone, undefined);  // no app bridge on this address: nothing to ask with

  const ios = page(base);
  ios.win.webkit = {messageHandlers: {machinePhone: {postMessage: async () => ({state: 'ok'})}}};
  await ios.run({base, device: {platform: 'apns', label: 'iPhone'}});
  assert.equal(typeof ios.win.machinePhone.settings, 'function');
  assert.equal(ios.win.machinePhone.recordMeeting, undefined);
});

test('inject: notification access asks the Machine for the phone\'s token with the page\'s sign-in and hands it to the app', async () => {
  const base = 'https://sam.app.themachine.computer/', device = {platform: 'fcm', label: 'Moto G'};
  const sent = [];
  const p = page(base);
  p.win.MachinePhone = {postMessage: m => {
    const q = JSON.parse(m);
    sent.push(q);
    const answer = q.ask === 'notes' ? (q.show ? {state: 'token', replaces: 'ph_00000000000000aa'} : {state: 'off'}) : {state: 'on'};
    setTimeout(() => p.win.MachinePhone.onmessage({data: JSON.stringify({id: q.id, ...answer})}), 0);
  }};
  const real = p.win.fetch;
  p.win.fetch = async (url, opts = {}) => url.includes('/api/action')
    ? (p.calls.push({url, method: 'POST', headers: opts.headers, body: JSON.parse(opts.body)}),
       {ok: true, status: 200, json: async () => ({id: 'ph_00000000000000bb', token: 'tmph1_' + 'a'.repeat(43)})})
    : real(url, opts);
  await p.run({base, device});
  await new Promise(r => setTimeout(r, 5));
  assert.equal(p.calls.length, 0);  // on load: access is off, nothing asked of the Machine
  assert.equal((await p.win.machinePhone.notificationAccess()).state, 'on');
  const post = p.calls.find(c => c.method === 'POST');
  assert.equal(post.headers['X-CSRF-Token'], 'c1');
  // the earlier token stays good during the register, and ends as replaced only once the app kept the new one
  assert.deepEqual(post.body, {action: 'phone_notifications_register', args: {label: 'Moto G', replaces: null, notes: true}});
  const handed = sent.find(q => q.ask === 'notesToken');
  assert.deepEqual([handed.token, handed.device], ['tmph1_' + 'a'.repeat(43), 'ph_00000000000000bb']);
  assert.deepEqual(p.calls.filter(c => c.method === 'POST').map(c => c.body.action), ['phone_notifications_register', 'phone_notifications_remove']);
  assert.deepEqual(p.calls.filter(c => c.method === 'POST')[1].body.args, {id: 'ph_00000000000000aa', replaced: true});
  assert.equal(sent.find(q => q.ask === 'notes' && q.show).show, true);

  // a Machine that can't give one (an older Machine, signed out): off, and nothing handed to the app
  const old = page(base);
  phone(old, {notes: {state: 'token'}});
  old.win.fetch = async url => url.includes('/api/action') ? {ok: false, status: 404} : {ok: true, status: 200, json: async () => ({csrf: 'c1'})};
  await old.run({base, device});
  assert.equal((await old.win.machinePhone.notificationAccess()).state, 'off');
});

// A form's submit as the page sees it: the window's capture hooks, then the document's, then the form goes unless one
// prevented it. requestSubmit submits again with the hooks; submit() goes without them, as in a browser.
function submitting(p, extra = {}) {
  const hooks = {window: [], document: []};
  p.win.addEventListener = (type, f, capture) => { if (type === 'submit' && capture) hooks.window.push(f); };
  p.win.document = {addEventListener: (type, f, capture) => { if (type === 'submit' && capture) hooks.document.push(f); }};
  const form = sel => {
    const f = {dataset: {}, matches: s => s === sel, sent: 0, submit() { this.sent++; }, requestSubmit() { dispatch(this); }};
    return f;
  };
  const dispatch = f => {
    let stopped = false, prevented = false;
    const e = {target: f, preventDefault: () => { prevented = true; }, stopImmediatePropagation: () => { stopped = true; }};
    for (const h of hooks.window) { if (!stopped) h(e); }
    for (const h of hooks.document) { if (!stopped) h(e); }
    if (!prevented) f.sent++;
  };
  // the dashboard's own Sign out hook, as it is (dashboard/shell-start.js): this device's cache goes first
  const line = fs.readFileSync(path.join(__dirname, '..', '..', 'dashboard', 'shell-start.js'), 'utf8').split('\n')
    .find(l => l.startsWith('document.addEventListener(\'submit\'') && l.includes('/_machine/logout'));
  const wiped = [];
  const localCache = {wipe: () => new Promise(resolve => wiped.push(resolve))};
  vm.runInNewContext(line, {document: p.win.document, localCache, ...extra});
  return {hooks, form, dispatch, wiped};
}

test('inject: Sign out in the app is one path: the app drops the pairing, then the dashboard wipes and signs out', async () => {
  const base = 'https://sam.app.themachine.computer/', device = {platform: 'fcm', label: 'Moto G'};
  const p = page(base), s = submitting(p);
  const asked = [], held = [];
  p.win.MachinePhone = {postMessage: m => {
    const q = JSON.parse(m);
    asked.push(q.ask);
    const answer = q.ask === 'notes' ? {state: 'on', replaces: 'ph_00000000000000aa'} : {state: 'ok'};
    const reply = () => p.win.MachinePhone.onmessage({data: JSON.stringify({id: q.id, ...answer})});
    if (q.ask === 'signedOut') held.push(reply); else setTimeout(reply, 0);
  }};
  // the push register never answers: the hook is there before this script waits on the network
  p.win.fetch = () => new Promise(() => {});
  p.run({base, device, push: {platform: 'fcm', token: 'f'.repeat(40), label: 'Moto G'}});
  await new Promise(r => setTimeout(r, 0));
  assert.deepEqual([s.hooks.window.length, s.hooks.document.length], [1, 1]);
  const other = s.form('form[action$="/_machine/search"]');
  s.dispatch(other);
  assert.deepEqual([asked, other.sent, s.wiped.length], [['notes'], 1, 0]);  // another form: left alone
  const out = s.form('form[action$="/_machine/logout"]');
  s.dispatch(out);
  s.dispatch(out);  // tapped twice meanwhile: still one path
  assert.deepEqual([asked, out.sent, s.wiped.length], [['notes', 'signedOut'], 0, 0]);  // the dashboard's hook never ran alongside
  held.forEach(reply => reply());
  await new Promise(r => setTimeout(r, 0));
  assert.deepEqual([out.sent, s.wiped.length], [0, 1]);  // the app dropped the pairing: now the dashboard's wipe
  s.wiped[0]();
  await new Promise(r => setTimeout(r, 0));
  assert.equal(out.sent, 1);  // then the sign-out, once
  assert.equal(asked.filter(a => a === 'signedOut').length, 1);
});

test('inject: Sign out with an app that doesn\'t answer removes the phone on the Machine first', async () => {
  const base = 'https://sam.app.themachine.computer/', device = {platform: 'fcm', label: 'Moto G'};
  const p = page(base), s = submitting(p);
  p.win.setTimeout = (f, ms, ...a) => setTimeout(f, ms === 5000 ? 1 : ms, ...a);  // the 5 s wait, short
  p.win.MachinePhone = {postMessage: m => {
    const q = JSON.parse(m);
    if (q.ask === 'notes') setTimeout(() => p.win.MachinePhone.onmessage({data: JSON.stringify({id: q.id, state: 'on', replaces: 'ph_00000000000000aa'})}), 0);
  }};  // signedOut: never answered
  await p.run({base, device});
  await new Promise(r => setTimeout(r, 5));
  const out = s.form('form[action$="/_machine/logout"]');
  s.dispatch(out);
  await new Promise(r => setTimeout(r, 20));
  const removed = p.calls.find(c => c.method === 'POST' && c.body.action === 'phone_notifications_remove');
  assert.deepEqual(removed.body.args, {id: 'ph_00000000000000aa'});
  assert.equal(s.wiped.length, 1);
  s.wiped[0]();
  await new Promise(r => setTimeout(r, 0));
  assert.equal(out.sent, 1);
});

test('Sign out in a computer\'s browser: the dashboard\'s own hook alone, no phone touched', async () => {
  const p = page('https://sam.app.themachine.computer/'), s = submitting(p);
  const out = s.form('form[action$="/_machine/logout"]');
  s.dispatch(out);
  assert.deepEqual([s.hooks.window.length, s.wiped.length, out.sent], [0, 1, 0]);
  s.wiped[0]();
  await new Promise(r => setTimeout(r, 0));
  assert.deepEqual([out.sent, p.calls.length], [1, 0]);
});

test('inject: a hosted Machine\'s token goes to the app with its slug only when the cloud named the same one before and after', async () => {
  const base = 'https://sam.app.themachine.computer/', device = {platform: 'fcm', label: 'Moto G'};
  const run = async hosts => {
    const p = page(base), handed = [];
    p.win.MachinePhone = {postMessage: m => {
      const q = JSON.parse(m);
      if (q.ask === 'notesToken') handed.push(q);
      // the app keeps a hosted Machine's token only with a slug
      const answer = q.ask === 'notes' ? (q.show ? {state: 'token', replaces: null} : {state: 'off'}) : {state: q.host ? 'on' : 'off'};
      setTimeout(() => p.win.MachinePhone.onmessage({data: JSON.stringify({id: q.id, ...answer})}), 0);
    }};
    const real = p.win.fetch, order = [];
    p.win.fetch = async (url, opts = {}) => {
      if (url.endsWith('/_machine/upload-host')) {
        order.push('host');
        assert.equal(opts.credentials, 'same-origin');
        const host = hosts.shift();
        return host ? {ok: true, status: 200, json: async () => ({host})} : {ok: false, status: 404};
      }
      if (url.includes('/api/action')) {
        const body = JSON.parse(opts.body);
        order.push(body.action);
        p.calls.push({url, method: 'POST', body});
        return {ok: true, status: 200, json: async () => ({id: 'ph_00000000000000bb', token: 'tmph1_' + 'a'.repeat(43)})};
      }
      return real(url, opts);
    };
    await p.run({base, device});
    const said = (await p.win.machinePhone.notificationAccess()).state;
    return {said, handed, order};
  };
  const slug = 'm7k2q9x4.app.themachine.computer';
  const same = await run([slug, slug]);
  assert.deepEqual([same.said, same.handed[0].host], ['on', slug]);
  assert.deepEqual(same.order, ['host', 'phone_notifications_register', 'host']);
  // the name moved to another Machine during the register: no slug, the app refuses, the token is taken back
  const moved = await run([slug, 'q4w8e2r6.app.themachine.computer']);
  assert.deepEqual([moved.said, moved.handed[0].host], ['off', null]);
  assert.deepEqual(moved.order, ['host', 'phone_notifications_register', 'host', 'phone_notifications_remove']);
  // a cloud without the route (or a Machine of the owner's own): no slug
  const none = await run([null, null]);
  assert.equal(none.handed[0].host, null);
});

test('inject: calls are their own connection: their own ask, the same token path, and blocked passed on', async () => {
  const base = 'https://sam.app.themachine.computer/', device = {platform: 'fcm', label: 'Moto G'};
  const sent = [];
  const p = page(base);
  p.win.MachinePhone = {postMessage: m => {
    const q = JSON.parse(m);
    sent.push(q);
    const answer = q.ask === 'calls' ? (q.show ? {state: 'token', replaces: 'ph_00000000000000aa'} : {state: 'off'})
      : q.ask === 'notes' ? {state: 'off'} : {state: 'on'};
    setTimeout(() => p.win.MachinePhone.onmessage({data: JSON.stringify({id: q.id, ...answer})}), 0);
  }};
  const real = p.win.fetch;
  p.win.fetch = async (url, opts = {}) => url.includes('/api/action')
    ? (p.calls.push({url, method: 'POST', body: JSON.parse(opts.body)}),
       {ok: true, status: 200, json: async () => ({id: 'ph_00000000000000bb', token: 'tmph1_' + 'a'.repeat(43)})})
    : real(url, opts);
  await p.run({base, device});
  assert.equal(await p.win.machinePhone.callState(), 'off');
  assert.equal(await p.win.machinePhone.noteState(), 'off');  // from the phone: no yes to notifications here
  assert.equal(p.calls.length, 0);
  assert.equal((await p.win.machinePhone.callAccess()).state, 'on');
  // registered for its calls alone: the Machine shows its notifications as off from the start
  assert.deepEqual(p.calls.find(c => c.method === 'POST').body, {action: 'phone_notifications_register', args: {label: 'Moto G', replaces: null, notes: false}});
  assert.ok(sent.find(q => q.ask === 'notesToken'));
  assert.equal(await p.win.machinePhone.noteState(), 'off');  // calls on never makes notifications on
  // asking for calls never asks for notification access, nor the other way round
  assert.deepEqual(sent.filter(q => q.show).map(q => q.ask), ['calls']);

  const q = page(base);
  phone(q, {calls: {state: 'blocked'}, notes: {state: 'off'}});
  await q.run({base, device});
  assert.equal((await q.win.machinePhone.callAccess()).state, 'blocked');
  assert.equal(q.calls.length, 0);
});

test('inject: the load\'s register and the page\'s arriving together make one phone, not two', async () => {
  const base = 'https://sam.app.themachine.computer/', device = {platform: 'fcm', label: 'Moto G'};
  const p = page(base);
  let linked = false;
  p.win.MachinePhone = {postMessage: m => {
    const q = JSON.parse(m);
    if (q.ask === 'notesToken') linked = true;
    const answer = q.ask === 'notes' ? (linked ? {state: 'on'} : {state: 'token', replaces: null}) : {state: 'on'};
    setTimeout(() => p.win.MachinePhone.onmessage({data: JSON.stringify({id: q.id, ...answer})}), 0);
  }};
  const real = p.win.fetch;
  p.win.fetch = async (url, opts = {}) => url.includes('/api/action')
    ? (p.calls.push({url, method: 'POST', body: JSON.parse(opts.body)}), await new Promise(r => setTimeout(r, 20)),
       {ok: true, status: 200, json: async () => ({id: 'ph_00000000000000bb', token: 'tmph1_' + 'a'.repeat(43)})})
    : real(url, opts);
  await p.run({base, device});  // its own quiet ask on load starts a register
  assert.equal(await p.win.machinePhone.noteState(), 'on');  // the page's, meanwhile
  await new Promise(r => setTimeout(r, 50));
  assert.equal(p.calls.filter(c => c.method === 'POST').length, 1);
});

test('the offline page tries the Machine again by itself once online or in front again, never in a loop', async () => {
  const listeners = {}, docListeners = {}, replaced = [];
  const el = () => ({hidden: false, dataset: {}, textContent: '', querySelector: () => null, onclick: null});
  const els = {retry: el(), other: el()};
  const doc = {hidden: false, documentElement: {}, body: {dataset: {page: 'offline'}},
    getElementById: id => els[id] || null, querySelectorAll: () => [], querySelector: () => null,
    addEventListener: (k, f) => { (docListeners[k] = docListeners[k] || []).push(f); }};
  const nav = {languages: ['en'], onLine: true};
  const shell = {get: async () => ({machine: 'https://sam.app.themachine.computer/'}), info: async () => ({platform: 'ios'})};
  const intervals = [];
  const ctx = {document: doc, navigator: nav, URL, Promise, Date, setTimeout, clearTimeout,
    setInterval: (f, ms) => intervals.push([f, ms]), location: {replace: u => replaced.push(u)}};
  ctx.window = Object.assign(ctx, {Capacitor: {Plugins: {MachineShell: shell}},
    addEventListener: (k, f) => { (listeners[k] = listeners[k] || []).push(f); }});
  for (const f of ['strings.js', 'machine-url.js', 'app.js']) vm.runInNewContext(fs.readFileSync(path.join(www, f), 'utf8'), ctx);
  const settle = () => new Promise(r => setTimeout(r, 0));
  await settle();
  assert.deepEqual(replaced, [], 'the offline page stays until something changed');
  nav.onLine = false;
  for (const f of docListeners.visibilitychange) f();
  await settle();
  assert.deepEqual(replaced, [], 'not while the device is offline');
  nav.onLine = true;
  for (const f of listeners.online) f();
  await settle();
  assert.deepEqual(replaced, ['https://sam.app.themachine.computer/'], 'online again: the Machine');
  for (const f of docListeners.visibilitychange) f();
  await settle();
  assert.equal(replaced.length, 1, 'at most every few seconds');
  // every half minute while in front: a Machine that was restarting is back without a click
  assert.deepEqual(intervals.map(([, ms]) => ms), [30000]);
  const realNow = Date.now;
  try {
    Date.now = () => realNow() + 6000;
    doc.hidden = true;
    intervals[0][0]();
    await settle();
    assert.equal(replaced.length, 1, 'not while the app is away');
    doc.hidden = false;
    intervals[0][0]();
    await settle();
    assert.equal(replaced.length, 2, 'in front: tried again');
  } finally { Date.now = realNow; }
});

test('the start page never asks the phone about notifications: not at sign-in, not opening a Machine of their own', async () => {
  // The phone asks about once, so its question waits for a Turn on in the dashboard (its own short dialog first).
  // Already allowed (a reinstall): the token is still handed over.
  for (const allowed of [false, true]) {
    const el = () => ({hidden: false, dataset: {}, textContent: '', value: '', focus() {}, querySelector: () => null, onclick: null, onsubmit: null});
    const els = {signin: el(), own: el(), 'own-back': el(), 'own-connect': el(), address: el(), 'own-error': el(),
      'busy-text': el(), 'signin-error': el(), 'confirm-host': el(), 'confirm-yes': el(), 'confirm-no': el()};
    const doc = {hidden: false, documentElement: {}, body: {dataset: {}}, getElementById: id => els[id] || null,
      querySelectorAll: () => [], querySelector: () => null, addEventListener() {}};
    const calls = [], replaced = [];
    const push = {checkPermissions: async () => (calls.push('check'), {receive: allowed ? 'granted' : 'prompt'}),
      requestPermissions: async () => (calls.push('request'), {receive: 'granted'}),
      addListener: (k, f) => { if (k === 'registration') setTimeout(() => f({value: 'a'.repeat(64)}), 0); }, register: () => calls.push('register')};
    const shell = {get: async () => ({connect: 'https://machine.example.ts.net/'}), info: async () => ({pushReady: true, platform: 'android'}),
      check: async () => ({machine: true}), setMachine: async () => {}, signIn: async () => calls.push('signIn'),
      pushToken: async () => calls.push('token'), clearConnect() {}};
    const ctx = {document: doc, navigator: {languages: ['en'], onLine: true}, URL, Promise, Date, setTimeout, clearTimeout,
      setInterval() {}, location: {replace: u => replaced.push(u)}};
    ctx.window = Object.assign(ctx, {Capacitor: {Plugins: {MachineShell: shell, PushNotifications: push}}, addEventListener() {}});
    for (const f of ['strings.js', 'machine-url.js', 'app.js']) vm.runInNewContext(fs.readFileSync(path.join(www, f), 'utf8'), ctx);
    const settle = () => new Promise(r => setTimeout(r, 20));
    await settle();
    await els.signin.onclick();
    await els['confirm-yes'].onclick();
    await settle();
    assert.ok(!calls.includes('request'), 'never the phone\'s question: ' + calls);
    assert.ok(calls.includes('signIn') && replaced.length === 1, String(calls));
    assert.equal(calls.includes('token'), allowed, String(calls));
  }
});

test('Android keeps the keyboard\'s own suggestions and autocorrect', () => {
  // captureInput swaps the WebView's input for a bare one, which turns off the keyboard's suggestions in every field
  const config = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'capacitor.config.json'), 'utf8'));
  assert.notEqual(config.android && config.android.captureInput, true);
});

test('Gemini\'s app metadata has instructions (also under their old name) and a description in every language (Play refuses a bundle without)', () => {
  const res = path.join(__dirname, '..', 'android', 'app', 'src', 'main', 'res');
  const meta = fs.readFileSync(path.join(res, 'xml', 'app_metadata.xml'), 'utf8');
  assert.match(meta, /appfn:instructions="[^"]{40,}"/);
  const instructions = meta.match(/appfn:instructions="([^"]*)"/)[1];
  assert.equal(meta.match(/appfn:description="([^"]*)"/)?.[1], instructions, 'Play reads the old name');
  assert.match(meta, /appfn:displayDescription="@string\/assistant_functions_description"/);
  const dirs = fs.readdirSync(res).filter((d) => /^values(-[a-z]{2}(-r[A-Z]{2})?)?$/.test(d));
  assert.ok(dirs.length >= 11, dirs.join());
  for (const d of dirs) {
    const xml = fs.readFileSync(path.join(res, d, 'strings.xml'), 'utf8');
    assert.match(xml, /<string name="assistant_functions_description">[^<]{20,}<\/string>/, d);
  }
});

test('Android decides the microphone itself, never through Capacitor\'s allowNavigation check', () => {
  // Capacitor 8.7.1 also checks server.allowNavigation, whose "*.ts.net" matches one label and which lists no custom
  // domain: handing the request on refused Talk and dictation on Tailscale and custom-domain Machines
  const java = fs.readFileSync(path.join(__dirname, '..', 'android', 'app', 'src', 'main', 'java', 'computer', 'themachine', 'app', 'MachineShellPlugin.java'), 'utf8');
  const ask = java.slice(java.indexOf('public void onPermissionRequest('), java.indexOf('private void micAnswered('));
  assert.ok(ask.length > 100, 'MachineChrome.onPermissionRequest');
  assert.match(ask, /shell\.micGate\.request\(request, request\.getResources\(\),\s+shell\.machineOrigin\(\)/);
  assert.match(ask, /micPermission\.launch\(Manifest\.permission\.RECORD_AUDIO\)/);
  assert.doesNotMatch(ask, /super\.onPermissionRequest\(/);
});

test('inject: on Android the main frame tells the app before each microphone or camera request, and never for the two together', async () => {
  const base = 'https://desk.tail1234.ts.net/';
  const p = page(base), asked = phone(p, {micIntent: {state: 'ok'}, cameraIntent: {state: 'ok'}}), opened = [];
  p.win.navigator = {mediaDevices: {getUserMedia: async c => { opened.push([asked.filter(a => a === 'micIntent').length, c]); return 'stream'; }}};
  await p.run({base, device: {platform: 'fcm'}});
  assert.equal(await p.win.navigator.mediaDevices.getUserMedia({audio: true}), 'stream');
  assert.equal(await p.win.navigator.mediaDevices.getUserMedia({audio: {echoCancellation: true}}), 'stream');
  await p.win.navigator.mediaDevices.getUserMedia({audio: true, video: true}); // the app denies these anyway: no word for them
  assert.deepEqual(opened.map(([n]) => n), [1, 2, 2], 'one word each, before the request');
  assert.ok(!asked.includes('cameraIntent'), 'nor for the camera with sound');
  await p.win.navigator.mediaDevices.getUserMedia({video: {facingMode: {ideal: 'environment'}}});
  assert.deepEqual([asked.at(-1), asked.filter(a => a === 'micIntent').length, p.win.machinePhone.camera], ['cameraIntent', 2, true], 'the camera: a word of its own');
  // iOS judges the frame itself (MediaGate): nothing wrapped there
  const q = page(base), mine = async () => 'stream';
  q.win.webkit = {messageHandlers: {machinePhone: {postMessage: async () => ({state: 'ok'})}}};
  q.win.navigator = {mediaDevices: {getUserMedia: mine}};
  await q.run({base, device: {platform: 'apns'}});
  assert.equal(q.win.navigator.mediaDevices.getUserMedia, mine);
});
