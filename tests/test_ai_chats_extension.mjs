// The AI chats extension in a real browser, on made-up pages under the two sites' names: every name resolves to a server
// in this test, nothing leaves the computer. What the person opens comes in; what the page fetches ahead does not; the
// extension asks the sites for nothing. Older chats, once turned on: the list in its own window, then one at a time behind the others. SHOTS=<folder> writes pictures of its settings page.
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {createRequire} from 'node:module';
import {cp, mkdir, mkdtemp, readFile, rm, writeFile} from 'node:fs/promises';
import https from 'node:https';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {fileURLToPath} from 'node:url';
import {chromium} from './browser.mjs';

const {ID, chatgpt, chatgptPart, claude} = createRequire(import.meta.url)('../extension/ai-chats/tests/samples.js');
const root = fileURLToPath(new URL('../extension/', import.meta.url));
const work = await mkdtemp(join(tmpdir(), 'ai-chats-'));
const ext = join(work, 'ext');
const AHEAD = ID.replace('6b1f', '7c2a');
const KEY = 'tmac1_' + 'b'.repeat(64);
const ORG = '11111111-2222-4333-8444-555555555555';

// The unpacked extension; the browser's own question can't be pressed in a test, so this copy already has both sites
await cp(join(root, 'ai-chats'), ext, {recursive: true});
for (const name of ['address.js', 'page.css', 'icons']) await cp(join(root, name), join(ext, name), {recursive: true});
const manifest = JSON.parse(await readFile(join(ext, 'manifest.json'), 'utf8'));
manifest.host_permissions.push('https://chatgpt.com/*', 'https://claude.ai/*');
await writeFile(join(ext, 'manifest.json'), JSON.stringify(manifest));

execFileSync('openssl', ['req', '-x509', '-newkey', 'rsa:2048', '-nodes', '-days', '2', '-subj', '/CN=localhost', '-keyout', join(work, 'k.pem'), '-out', join(work, 'c.pem')], {stdio: 'ignore'});
const asked = [], got = [];
let broken = false, sent = '', older = 60, missing = '', way = 'old', questions = 12;
const idOf = n => ID.slice(0, -4) + String(n).padStart(4, '0');
const page = `<!doctype html><title>Made-up site</title><h1>Made-up site</h1><script>
// How often anything but the page itself read an answer
window.copies = 0;
const clone = Response.prototype.clone;
Response.prototype.clone = function () { const copy = clone.call(this), text = copy.text; copy.text = () => { window.copies++; return text.call(copy); }; return copy; };
window.org = '${ORG}';
const api = id => location.host === 'claude.ai' ? '/api/organizations/' + window.org + '/chat_conversations/' + id + '?tree=True' : {old: '/backend-api/conversation/' + id, parts: '/backend-api/conversations/' + id + '?num_turns=10', unknown: '/backend-api/talks/' + id}['WAY'];
window.show = async (id, go = true) => { if (go) history.pushState({}, '', (location.host === 'claude.ai' ? '/chat/' : '/c/') + id); const r = await fetch(api(id)); return (await r.text()).length; };
window.remove = id => location.host === 'claude.ai' ? fetch(api(id), {method: 'DELETE'}) : 'WAY' === 'parts' ? fetch('/backend-api/conversation/id/' + id, {method: 'DELETE'}) : fetch(api(id), {method: 'PATCH', body: JSON.stringify({is_visible: false})});
// The site's own list, that loads more as it is scrolled, and the page of one conversation, that asks for it itself
if (location.pathname === '/' || location.pathname === '/recents') {
  const box = document.body.appendChild(Object.assign(document.createElement('nav'), {style: 'height:300px;overflow:auto'}));
  let shown = 0;
  const below = box.appendChild(Object.assign(document.createElement('div'), {style: 'height:137px'}));  // like ChatGPT: room below the last chat, and more only at the very end
  const more = () => { for (const end = Math.min(shown + 28, OLDER); shown < end; shown++) below.before(Object.assign(document.createElement('a'), {textContent: 'Made-up chat ' + shown, style: 'display:block;height:30px',
    href: (location.host === 'claude.ai' ? '/chat/' : '/c/') + '${ID.slice(0, -4)}' + String(shown).padStart(4, '0')})); };
  more();
  box.addEventListener('scroll', () => { if (box.scrollTop + box.clientHeight > box.scrollHeight - 60) more(); });
}
const one = /^\\/(?:c|chat)\\/(.{36})$/.exec(location.pathname);
if (one) setTimeout(() => window.show(one[1], false), 300);
// ChatGPT's newer page: more of a chat only once its top is in view, so never in a tab behind another one
if (one && 'WAY' === 'parts') {
  const main = document.body.appendChild(Object.assign(document.createElement('main'), {style: 'height:300px;overflow:auto'}));
  main.append(Object.assign(document.createElement('p'), {id: 'top', textContent: 'top'}), Object.assign(document.createElement('div'), {style: 'height:2000px'}));
  let cursor = '', busy = false;
  const first = window.show;
  window.show = async (...args) => { const r = await first(...args); cursor ||= (await (await fetch(api(args[0]) + '&include=cursor')).json()).page_info.start_cursor; main.scrollTop = 2000; return r; };
  new IntersectionObserver(async seen => {
    if (busy || !cursor || !seen.at(-1).isIntersecting) return;
    busy = true;
    const got = await (await fetch('/backend-api/conversations/' + one[1] + '/messages?before=' + cursor + '&num_turns=10')).json();
    cursor = got.page_info.has_previous_page ? got.page_info.start_cursor : '';
    main.scrollTop = 1000;
    busy = false;
  }, {root: main}).observe(main.querySelector('#top'));
}
if (location.search === '?message') document.body.append(Object.assign(document.createElement('div'), {role: 'dialog', textContent: 'A message', style: 'position:fixed;inset:80px;background:#ccc'}));
</script>`;
const server = https.createServer({key: await readFile(join(work, 'k.pem')), cert: await readFile(join(work, 'c.pem'))}, async (request, response) => {
  const host = request.headers.host;
  let body = '';
  for await (const part of request) body += part;
  const json = (value, status = 200) => { response.writeHead(status, {'content-type': 'application/json'}); response.end(typeof value === 'string' ? value : JSON.stringify(value)); };
  if (host === 'example.app.themachine.computer') {
    if (request.url === '/_machine/upload-host') return json({host: 'm-1234.app.themachine.computer'});
    const message = JSON.parse(body);
    got.push(message);
    return json(message.op === 'pair' ? {key: KEY} : message.op === 'chat' ? {outcome: 'stored'} : message.op === 'older' ? {on: true, cleared: false} : {removed: 1});
  }
  if (/\/(conversations?|chat_conversations|talks)\//.test(request.url)) {
    asked.push([request.method, host, request.url]);
    if (request.method !== 'GET') return json({});
    if (missing && request.url.includes(missing)) return json({}, 404);
    return json(broken ? {new_format: true} : host === 'claude.ai' ? claude() : request.url.includes('/conversations/') ? chatgptPart(questions, new URL(request.url, 'https://chatgpt.com').searchParams.get('before') || '') : chatgpt());
  }
  if (sent && /^\/(c|chat)\//.test(request.url)) {
    response.writeHead(sent === 'refused' ? 403 : 302, sent === 'refused' ? {'content-type': 'text/html'} : {location: sent});
    return response.end(sent === 'refused' ? '<!doctype html>No' : '');
  }
  response.writeHead(200, {'content-type': 'text/html'});
  response.end(page.replace('OLDER', older).replaceAll('WAY', way));
});
await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));

const context = await chromium.launchPersistentContext(join(work, 'profile'), {
  executablePath: process.env.CHROMIUM_PATH || '/usr/bin/chromium', headless: false, ignoreHTTPSErrors: true, viewport: {width: 1440, height: 900},
  args: ['--headless=new', '--no-sandbox', '--disable-dev-shm-usage', '--disable-extensions-except=' + ext, '--load-extension=' + ext,
    `--host-resolver-rules=MAP * 127.0.0.1:${server.address().port}`, '--ignore-certificate-errors'],
});
const until = async (what, check) => {
  for (const end = Date.now() + 120_000; Date.now() < end;) { if (await check()) return; await new Promise(r => setTimeout(r, 250)); }  // a busy test server
  assert.fail('never: ' + what);
};
try {
  const worker = context.serviceWorkers()[0] || await context.waitForEvent('serviceworker');
  const settings = await context.newPage();
  const errors = [];
  settings.on('pageerror', e => errors.push(String(e)));
  await settings.goto(worker.url().replace('background.js', 'options.html'));
  await settings.fill('#address', 'example.app.themachine.computer');
  await settings.click('#pair-form button');
  await settings.waitForSelector('#connected:not([hidden]) .site');

  const shots = process.env.SHOTS;
  if (shots) await mkdir(shots, {recursive: true});
  const shoot = async name => {
    if (!shots) return;
    for (const theme of ['light', 'dark']) for (const width of [390, 1440]) {
      await settings.emulateMedia({colorScheme: theme});
      await settings.setViewportSize({width, height: width === 390 ? 844 : 900});
      assert.ok(await settings.evaluate(() => document.documentElement.scrollWidth <= document.documentElement.clientWidth), name + ' fits ' + width);
      await settings.screenshot({path: join(shots, `switch-${name}-${width}-${theme}.png`), fullPage: true});
    }
    await settings.setViewportSize({width: 1440, height: 900});
  };
  await shoot('off');

  const site = await context.newPage();
  await site.goto('https://chatgpt.com/');
  assert.ok(await site.evaluate(id => window.show(id), ID) > 100);
  await new Promise(r => setTimeout(r, 1000));
  assert.deepEqual(got.map(m => m.op).filter(op => op !== 'older'), ['pair'], 'off: nothing comes in');

  for (const name of ['ChatGPT', 'Claude']) {
    await settings.getByRole('switch', {name: `Keep my ${name} chats`}).click();
    await until(name + ' on', () => settings.getByRole('switch', {name: `Keep my ${name} chats`}).isChecked());
  }
  await until('both scripts are placed', () => worker.evaluate(async () => (await chrome.scripting.getRegisteredContentScripts()).length === 4));
  for (const [service, address, title] of [['chatgpt', 'https://chatgpt.com/', 'Garden shed roof'], ['claude', 'https://claude.ai/', 'Bread that rises']]) {
    got.length = asked.length = 0;
    await site.goto(address);
    await site.evaluate(id => window.show(id, false), AHEAD);  // the page fetched it, the person didn't open it
    const length = await site.evaluate(id => window.show(id), ID);
    assert.ok(length > 100);  // the page has its own answer
    await until(service + ' comes in', () => got.some(m => m.op === 'chat'));
    assert.deepEqual(got.filter(m => m.op !== 'older').map(m => [m.op, m.service, m.chat.id, m.chat.title, m.chat.messages.length]), [['chat', service, ID, title, 4]]);
    assert.equal(asked.length, 2, 'only the page itself asked the site');
    await site.evaluate(id => window.remove(id), ID);
    await until(service + ' deletion', () => got.some(m => m.op === 'gone' && m.id === ID));
  }
  await settings.reload();
  await settings.waitForSelector('.site');
  await settings.waitForSelector('.older');
  await shoot('on');

  // Older chats: both switches off, the list in front after the press, then one chat at a time in the background
  const line = n => settings.locator('.older [role=status]').nth(n).innerText();
  const says = async (n, what) => {
    try { await until(String(what), async () => what.test(await line(n))); } catch (e) { assert.fail(`${e.message}, but ${await line(n)}`); }
  };
  const step = service => worker.evaluate(s => alone(() => olderStep(s)), service);
  const pages = () => context.pages().length;
  const before = pages();
  got.length = asked.length = 0;
  await settings.getByRole('switch', {name: 'Open my older ChatGPT chats by itself'}).click();
  await until('the list opens', () => pages() === before + 1);
  await says(0, /Finding your chats: [1-9]/);
  await shoot('older-finding');
  // It has a window of its own, that isn't in front of what the person does. Hidden there for long, it still waits
  const [own, there] = await worker.evaluate(async () => {
    const {tabs} = await chrome.storage.session.get('tabs');
    const {windowId} = await chrome.tabs.get(tabs.chatgpt.tab);
    const blank = await chrome.tabs.create({windowId, active: true, url: 'about:blank'});
    return [blank.id, (await chrome.tabs.query({windowId})).length];
  });
  assert.equal(there, 2, 'nothing else in that window');
  const since = () => worker.evaluate(async () => (await chrome.storage.session.get('tabs')).tabs.chatgpt?.since);
  await worker.evaluate(async () => { const {tabs} = await chrome.storage.session.get('tabs'); tabs.chatgpt.since -= 170000; await chrome.storage.session.set({tabs}); });
  await until('it says that it is still here', async () => await since() > Date.now() - 60000);
  await worker.evaluate(id => chrome.tabs.remove(id), own);
  // the one the person opened above counts as read
  await says(0, /^1 of 61 read\./);
  assert.equal(pages(), before, 'the list closes');
  assert.deepEqual(asked, [], 'no conversation asked for yet');
  assert.equal(await settings.getByRole('switch', {name: 'Open my older Claude chats by itself'}).isChecked(), false);
  await settings.bringToFront();
  for (const n of [0, 1]) {
    await step('chatgpt');
    assert.deepEqual(await worker.evaluate(async () => (await chrome.tabs.query({url: 'https://chatgpt.com/c/*'})).map(t => t.active)), [false], 'the tab stays behind');
    await until('chat ' + n, () => got.some(m => m.op === 'chat' && m.chat.id === idOf(n)));
    await says(0, new RegExp(`^${n + 2} of 61 read`));
    await until('its tab closes', () => pages() === before);
  }
  assert.deepEqual(asked.map(a => a[2]), [0, 1].map(n => '/backend-api/conversation/' + idOf(n)), 'only the page itself asked, once a chat');
  await shoot('older-reading');
  await settings.locator('.older button', {hasText: 'Pause'}).click();
  await says(0, /Paused/);
  await step('chatgpt');
  assert.equal(pages(), before, 'paused: nothing opens');
  await settings.locator('.older button', {hasText: 'Continue'}).click();
  await says(0, /to go/);

  // The first refusal, message or sign-in page ends it, and nothing opens after that
  for (const [how, what] of [['refused', /refused a page/], ['https://chatgpt.com/auth/login', /asked you to sign in/],
    ['https://auth.example.com/', /another page/], ['https://chatgpt.com/?message', /message over the page/]]) {
    sent = how;
    await step('chatgpt');
    if (how === 'https://auth.example.com/') {
      await until('the other address', () => context.pages().some(p => p.url() === how));
      await worker.evaluate(async () => { const {tabs} = await chrome.storage.session.get('tabs'); tabs.chatgpt.since -= 200000; await chrome.storage.session.set({tabs}); });
      await step('chatgpt');
    }
    if (how.endsWith('?message')) await says(0, what);
    else await until(String(what), async () => what.test(await settings.locator('.site').first().innerText()));
    await until('its tab closes', () => pages() === before);
    await step('chatgpt');
    assert.equal(pages(), before, 'nothing opens after ' + how);
    assert.equal(await worker.evaluate(async () => (await load()).older.chatgpt.on), false);
    sent = '';
    if (how.endsWith('?message')) await shoot('older-stopped');
    else {  // a refusal and a sign-in page end the ordinary reading too
      const main = settings.getByRole('switch', {name: 'Keep my ChatGPT chats'});
      assert.equal(await main.isChecked(), false);
      if (how === 'refused') await shoot('refused');
      await main.click();
      await settings.locator('.older').first().waitFor();
      await until('both parts again', () => settings.locator('.older').count().then(n => n === 2));
    }
    older = 3;  // two of them were read, and one the person opened
    await settings.getByRole('switch', {name: 'Open my older ChatGPT chats by itself'}).click();
    await until('the list opens', () => pages() === before + 1);
    await context.pages().at(-1).bringToFront();
    await says(0, /^3 of 4 read/);
    await until('the list closes', () => pages() === before);
    await settings.bringToFront();
  }
  await settings.getByRole('switch', {name: 'Open my older ChatGPT chats by itself'}).click();

  // One chat that was deleted elsewhere is skipped, and it goes on
  missing = idOf(2);
  await settings.getByRole('switch', {name: 'Open my older ChatGPT chats by itself'}).click();
  await until('the list opens', () => pages() === before + 1);
  await context.pages().at(-1).bringToFront();
  await until('the list closes', () => pages() === before);
  await step('chatgpt');
  await says(0, /^4 of 4 read/);
  await until('its tab closes', () => pages() === before);
  await step('chatgpt');
  await says(0, /^Done/);
  missing = '';
  await settings.bringToFront();

  // ChatGPT's newer pages: a long chat gets its small window, where the page loads what stands above, and comes in whole
  const again = async (total, list) => {
    older = list;
    if (await settings.getByRole('switch', {name: 'Open my older ChatGPT chats by itself'}).isChecked()) await settings.getByRole('switch', {name: 'Open my older ChatGPT chats by itself'}).click();
    await settings.getByRole('switch', {name: 'Open my older ChatGPT chats by itself'}).click();
    await until('the list opens', () => pages() === before + 1);
    await context.pages().at(-1).bringToFront();
    await says(0, new RegExp(`of ${total} read`));
    await until('the list closes', () => pages() === before);
    await settings.bringToFront();
  };
  const waiting = id => worker.evaluate(async key => (await load()).waiting[key]?.chat, 'chatgpt:' + id);
  way = 'parts';
  await again(5, 4);
  asked.length = got.length = 0;
  await step('chatgpt');
  await until('the long chat', () => got.some(m => m.op === 'chat' && m.chat.id === idOf(3)));
  assert.deepEqual(got.filter(m => m.op === 'chat').map(m => [m.chat.partial, m.chat.messages.length, m.chat.messages[0][2]]), [[undefined, 24, 'Question 1']]);
  assert.deepEqual(asked.map(a => a[2].split(idOf(3))[1]).filter(a => a.startsWith('/')), ['/messages?before=u8&num_turns=10', '/messages?before=u3&num_turns=10'], 'only the page asked, each part once');
  await until('its window closes', () => pages() === before);
  // One that goes on and on comes in without its beginning, and says so
  questions = 80;
  await again(6, 5);
  await step('chatgpt');
  await until('a very long chat', async () => (await waiting(idOf(4)))?.messages.length === 100);
  assert.equal((await waiting(idOf(4))).partial, true);
  await until('its window closes', () => pages() === before);
  await says(0, /^Done: 6 chats of the past year read, 1 without the oldest messages|^6 of 6 read, 1 without the oldest messages/);
  // The newer Delete
  got.length = 0;
  await site.goto('https://chatgpt.com/');
  await site.evaluate(id => window.remove(id), idOf(4));
  await until('its deletion', () => got.some(m => m.op === 'gone' && m.id === idOf(4)));
  // Next time it changes, it says that
  way = 'unknown';
  await again(7, 6);
  await step('chatgpt');
  await until('it asked', () => context.pages().some(p => p.url().endsWith(idOf(5))));
  await says(0, /ChatGPT changed how it loads chats/);
  await until('its tab closes', () => pages() === before);
  way = 'old';

  // Off is off at once in a page that was open already, and on again is on again
  const copies = async () => { await site.evaluate(id => window.show(id), ID); await new Promise(r => setTimeout(r, 500)); return site.evaluate(() => window.copies); };
  await site.goto('https://claude.ai/');
  assert.equal(await copies(), 1);
  const claudeSwitch = settings.getByRole('switch', {name: 'Keep my Claude chats'});
  // Nor in a page that hasn't heard it yet: here what the background says to the pages is held
  await worker.evaluate(() => { self.toPages = chrome.tabs.sendMessage; self.held = 0; chrome.tabs.sendMessage = async () => { self.held++; }; });
  got.length = 0;
  await claudeSwitch.click();
  await until('Claude is off', async () => !await claudeSwitch.isChecked() && worker.evaluate(async () => !(await load()).sites.claude.on));
  assert.equal(await copies(), 1, 'off: nothing is read any more');
  assert.ok(await worker.evaluate(() => { chrome.tabs.sendMessage = self.toPages; return self.held; }) > 0, 'the page was not told');
  assert.deepEqual([got.filter(m => m.op === 'chat'), await worker.evaluate(async () => Object.keys((await load()).waiting))], [[], []], 'and nothing is kept or sent');
  await claudeSwitch.click();
  await until('Claude is on', () => worker.evaluate(async () => (await load()).sites.claude.on));
  await until('it is read again', async () => await copies() === 2);

  // Another account in the same browser ends it
  got.length = 0;
  await site.evaluate(() => { window.org = '22222222-2222-4333-8444-555555555555'; });
  await copies();
  await until('another account', async () => /Another Claude account/.test(await settings.locator('.site').nth(1).innerText()));
  assert.deepEqual(got.filter(m => m.op === 'chat'), []);
  await shoot('other-account');
  await claudeSwitch.click();
  await until('Claude is on', () => worker.evaluate(async () => (await load()).sites.claude.on));

  // The ordinary reading ends at a sign-in page, for good
  await site.goto('https://chatgpt.com/auth/login');
  await until('a sign-in page', async () => /asked you to sign in/.test(await settings.locator('.site').first().innerText()));
  await settings.getByRole('switch', {name: 'Keep my ChatGPT chats'}).click();
  await until('ChatGPT is on', () => worker.evaluate(async () => (await load()).sites.chatgpt.on));
  await until('its scripts are placed', () => worker.evaluate(async () => (await chrome.scripting.getRegisteredContentScripts()).filter(c => c.id.startsWith('chatgpt')).length === 2));

  got.length = 0;
  broken = true;
  await site.goto('https://chatgpt.com/');
  await site.evaluate(id => window.show(id), ID);
  await until('it stops', async () => { await settings.reload(); return /changed how it loads chats/.test(await settings.locator('.site').first().innerText()); });
  broken = false;
  await site.evaluate(id => window.show(id), ID);
  await new Promise(r => setTimeout(r, 1000));
  assert.deepEqual(got.filter(m => m.op !== 'older'), [], 'nothing until it tries again');
  await shoot('stopped');

  settings.on('dialog', d => d.accept());
  await settings.getByRole('button', {name: 'Delete what was read'}).last().click();
  await until('forget', () => got.some(m => m.op === 'forget' && m.service === 'claude'));
  await settings.getByText('Deleted.').waitFor();
  await settings.getByRole('switch', {name: 'Keep my Claude chats'}).click();
  await until('Claude is off', () => worker.evaluate(async () => (await chrome.scripting.getRegisteredContentScripts()).every(s => !s.id.startsWith('claude'))));
  assert.deepEqual(errors, []);

  // An extension that was loaded again or removed leaves nothing that reads in a page that was open
  await settings.getByRole('switch', {name: 'Keep my ChatGPT chats'}).click();
  await until('off', () => worker.evaluate(async () => !(await load()).sites.chatgpt.on));
  await settings.getByRole('switch', {name: 'Keep my ChatGPT chats'}).click();
  await until('on', () => worker.evaluate(async () => (await chrome.scripting.getRegisteredContentScripts()).some(c => c.id === 'chatgpt-relay')));
  await site.goto('https://chatgpt.com/');
  assert.equal(await copies(), 1);
  await worker.evaluate(() => setTimeout(() => chrome.runtime.reload(), 100));
  await new Promise(r => setTimeout(r, 3000));
  assert.equal(await copies(), 1, 'without its extension the page is only the page');
  console.log('ai chats extension: ok');
} finally {
  await context.close();
  server.close();
  await rm(work, {recursive: true, force: true});
}
