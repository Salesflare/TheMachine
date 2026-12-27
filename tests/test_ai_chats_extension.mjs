// The AI chats extension in a real browser, on made-up pages under the two sites' names: every name resolves to a server
// in this test, nothing leaves the computer. What the person opens comes in; what the page fetches ahead does not; the
// extension asks the sites for nothing. SHOTS=<folder> writes pictures of its settings page.
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {createRequire} from 'node:module';
import {cp, mkdir, mkdtemp, readFile, rm, writeFile} from 'node:fs/promises';
import https from 'node:https';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {fileURLToPath} from 'node:url';
import {chromium} from './browser.mjs';

const {ID, chatgpt, claude} = createRequire(import.meta.url)('../extension/ai-chats/tests/samples.js');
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
let broken = false;
const page = `<!doctype html><title>Made-up site</title><h1>Made-up site</h1><script>
const api = id => location.host === 'claude.ai' ? '/api/organizations/${ORG}/chat_conversations/' + id + '?tree=True' : '/backend-api/conversation/' + id;
window.show = async (id, go = true) => { if (go) history.pushState({}, '', (location.host === 'claude.ai' ? '/chat/' : '/c/') + id); const r = await fetch(api(id)); return (await r.text()).length; };
window.remove = id => location.host === 'claude.ai' ? fetch(api(id), {method: 'DELETE'}) : fetch(api(id), {method: 'PATCH', body: JSON.stringify({is_visible: false})});
</script>`;
const server = https.createServer({key: await readFile(join(work, 'k.pem')), cert: await readFile(join(work, 'c.pem'))}, async (request, response) => {
  const host = request.headers.host;
  let body = '';
  for await (const part of request) body += part;
  const json = (value, status = 200) => { response.writeHead(status, {'content-type': 'application/json'}); response.end(typeof value === 'string' ? value : JSON.stringify(value)); };
  if (host === 'example.app.themachine.computer') {
    const message = JSON.parse(body);
    got.push(message);
    return json(message.op === 'pair' ? {key: KEY} : message.op === 'chat' ? {outcome: 'stored'} : {removed: 1});
  }
  if (/\/(conversation|chat_conversations)\//.test(request.url)) {
    asked.push([request.method, host, request.url]);
    if (request.method !== 'GET') return json({});
    return json(broken ? {new_format: true} : host === 'claude.ai' ? claude() : chatgpt());
  }
  response.writeHead(200, {'content-type': 'text/html'});
  response.end(page);
});
await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));

const context = await chromium.launchPersistentContext(join(work, 'profile'), {
  executablePath: process.env.CHROMIUM_PATH || '/usr/bin/chromium', headless: false, ignoreHTTPSErrors: true, viewport: {width: 1440, height: 900},
  args: ['--headless=new', '--no-sandbox', '--disable-dev-shm-usage', '--disable-extensions-except=' + ext, '--load-extension=' + ext,
    `--host-resolver-rules=MAP * 127.0.0.1:${server.address().port}`, '--ignore-certificate-errors'],
});
const until = async (what, check) => {
  for (let n = 0; n < 60; n++) { if (await check()) return; await new Promise(r => setTimeout(r, 250)); }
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
      await settings.screenshot({path: join(shots, `switch-${name}-${width}-${theme}.png`)});
    }
    await settings.setViewportSize({width: 1440, height: 900});
  };
  await shoot('off');

  const site = await context.newPage();
  await site.goto('https://chatgpt.com/');
  assert.ok(await site.evaluate(id => window.show(id), ID) > 100);
  await new Promise(r => setTimeout(r, 1000));
  assert.deepEqual(got.map(m => m.op), ['pair'], 'off: nothing comes in');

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
    assert.deepEqual(got.map(m => [m.op, m.service, m.chat.id, m.chat.title, m.chat.messages.length]), [['chat', service, ID, title, 4]]);
    assert.equal(asked.length, 2, 'only the page itself asked the site');
    await site.evaluate(id => window.remove(id), ID);
    await until(service + ' deletion', () => got.some(m => m.op === 'gone' && m.id === ID));
  }
  await settings.reload();
  await settings.waitForSelector('.site');
  await shoot('on');

  got.length = 0;
  broken = true;
  await site.goto('https://chatgpt.com/');
  await site.evaluate(id => window.show(id), ID);
  await until('it stops', async () => { await settings.reload(); return /changed its pages/.test(await settings.locator('.site').first().innerText()); });
  broken = false;
  await site.evaluate(id => window.show(id), ID);
  await new Promise(r => setTimeout(r, 1000));
  assert.deepEqual(got, [], 'nothing until it tries again');
  await shoot('stopped');

  await settings.getByRole('button', {name: 'Forget what came in'}).last().click();
  await until('forget', () => got.some(m => m.op === 'forget' && m.service === 'claude'));
  await settings.getByText('Forgotten.').waitFor();
  await settings.getByRole('switch', {name: 'Keep my Claude chats'}).click();
  await until('Claude is off', () => worker.evaluate(async () => (await chrome.scripting.getRegisteredContentScripts()).every(s => !s.id.startsWith('claude'))));
  assert.deepEqual(errors, []);
  console.log('ai chats extension: ok');
} finally {
  await context.close();
  server.close();
  await rm(work, {recursive: true, force: true});
}
