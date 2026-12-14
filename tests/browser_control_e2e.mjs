// tests/test_browser_control.py EndToEnd: Playwright's connectOverCDP (as OpenClaw's browser tool) through the
// Machine's switch (SWITCH_URL), with a stand-in for The Machine for Chrome connected to the Machine (CONTROL_URL) that
// runs each command in a real headless Chromium the way chrome.debugger does: only in tabs it opened itself. The page
// is the test's own .example name mapped to loopback (PAGE_URL). Prints one JSON line; exit 77 if the browser is missing.
import {mkdtempSync, readFileSync, rmSync, existsSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';

let chromium;
try { ({chromium} = await import('./browser.mjs')); } catch (error) { console.log('no Playwright: ' + error.message); process.exit(77); }

const {CONTROL_URL, SWITCH_URL, PAGE_URL} = process.env;
const TOKEN = 'tmbr1_' + 'A'.repeat(43);
const dir = mkdtempSync(join(tmpdir(), 'control-e2e-'));
let real;
try {
  real = await chromium.launchPersistentContext(dir, {executablePath: process.env.CHROMIUM_PATH || '/usr/bin/chromium', headless: true,
                                                      args: ['--no-sandbox', '--disable-dev-shm-usage', '--remote-debugging-port=0',
                                                        '--host-resolver-rules=MAP form.example 127.0.0.1, MAP * ~NOTFOUND, EXCLUDE 127.0.0.1']});
} catch (error) {
  rmSync(dir, {recursive: true, force: true});
  console.log('no Chromium: ' + error.message.split('\n')[0]);
  process.exit(77);
}
const done = async (code) => { try { await real.close(); } catch {} rmSync(dir, {recursive: true, force: true}); process.exit(code); };
setTimeout(() => { console.error('timed out'); done(1); }, 90000).unref();

try {
  const file = join(dir, 'DevToolsActivePort');
  for (let i = 0; i < 100 && !existsSync(file); i++) await new Promise((r) => setTimeout(r, 50));
  const [port, path] = readFileSync(file, 'utf8').split('\n');
  // the real browser's DevTools, as chrome.debugger reaches it
  const browserSocket = new WebSocket(`ws://127.0.0.1:${port}${path}`);
  await new Promise((resolve, reject) => { browserSocket.onopen = resolve; browserSocket.onerror = reject; });
  let id = 0;
  const waiting = new Map();
  const sessions = new Map(); // sessionId -> tab
  const tabs = new Map(); // tab -> {targetId, sessionId}
  const cdp = (method, params = {}, sessionId) => new Promise((resolve, reject) => {
    waiting.set(++id, {resolve, reject});
    browserSocket.send(JSON.stringify({id, method, params, ...(sessionId ? {sessionId} : {})}));
  });
  let control;
  browserSocket.onmessage = ({data}) => {
    const message = JSON.parse(data);
    if (message.id) {
      const w = waiting.get(message.id);
      waiting.delete(message.id);
      if (message.error) w.reject(new Error(message.error.message)); else w.resolve(message.result);
    } else if (message.sessionId && sessions.has(message.sessionId) && control) {
      control.send(JSON.stringify({type: 'event', tab: sessions.get(message.sessionId), method: message.method, params: message.params}));
    }
  };
  const version = await cdp('Browser.getVersion');

  // the extension's connection to its Machine, its token as the second subprotocol
  control = new WebSocket(CONTROL_URL, ['tm-browser-control.1', TOKEN]);
  await new Promise((resolve, reject) => { control.onopen = resolve; control.onerror = reject; });
  let next = 0;
  control.onmessage = async ({data}) => {
    const message = JSON.parse(data);
    if (message.type !== 'call') return;
    const {op, args} = message;
    try {
      let result = {};
      if (op === 'open') {
        const {targetId} = await cdp('Target.createTarget', {url: args.url});
        const {sessionId} = await cdp('Target.attachToTarget', {targetId, flatten: true});
        const tab = ++next;
        tabs.set(tab, {targetId, sessionId});
        sessions.set(sessionId, tab);
        result = {tab, info: {targetId, url: args.url, title: ''}};
      } else if (op === 'cdp') {
        result = await cdp(args.method, args.params, tabs.get(args.tab).sessionId);
      } else if (op === 'close') {
        await cdp('Target.closeTarget', {targetId: tabs.get(args.tab).targetId});
        control.send(JSON.stringify({type: 'gone', tab: args.tab}));
      } else if (op === 'activate') {
        await cdp('Target.activateTarget', {targetId: tabs.get(args.tab).targetId});
      }
      control.send(JSON.stringify({type: 'reply', id: message.id, result}));
    } catch (error) {
      control.send(JSON.stringify({type: 'reply', id: message.id, error: String(error.message || error)}));
    }
  };
  control.send(JSON.stringify({type: 'hello', prefer: 'computer', stopped: false, product: version.product, ua: version.userAgent,
                               label: 'Test', version: '0.2.0', tabs: []}));
  await new Promise((r) => setTimeout(r, 300));

  // OpenClaw's browser tool, as it connects
  const browser = await chromium.connectOverCDP(SWITCH_URL, {timeout: 15000});
  const context = browser.contexts()[0];
  const page = await context.newPage();
  page.setDefaultTimeout(15000);
  await page.goto(PAGE_URL);
  await page.fill('#name', 'typed by the Machine');
  await page.click('button');
  await page.waitForFunction(() => document.title === 'typed by the Machine');
  const title = await page.title();
  const shot = await page.screenshot();
  const pages = context.pages().map((p) => p.url());
  let cookies = 'allowed';
  try { await context.cookies(); } catch { cookies = 'refused'; }
  console.log(JSON.stringify({title, pages, cookies, shot: shot.length > 100}));
  await done(0);
} catch (error) {
  console.error(error.stack || String(error));
  await done(1);
}
