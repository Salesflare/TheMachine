// The apps connected AIs draw (ai_apps.py, apps/bridge.js) in a fake host (tests/apps-host.mjs), as Claude and
// ChatGPT load them: a sandboxed frame on its own origin with the standard's strict CSP. The page starts the standard
// bridge, draws the tool's result as text, reports its height, follows the host's theme, calls tools only through the
// host, and falls back to ChatGPT's window.openai when ui/initialize gets no answer. It never fetches anything.
import assert from 'node:assert/strict';
import {builtApps, launch, openApp} from './apps-host.mjs';

const [, page] = builtApps().todos;
const TODOS = {structuredContent: {todos: [
  {id: 'a1', title: '<untrusted source="messages">Send the <b>contract</b></untrusted>', text: '', status: 'needs you', area: 'work'},
  {id: 'a2', title: 'Book the dentist', text: '', status: 'needs you', area: 'personal'}]}, content: [{type: 'text', text: '{}'}], _meta: {}};
// what the host was told, once it has been: messages without an answer arrive a moment after the call that sent them
const until = async (page, check) => { for (let i = 0; i < 300 && !check(); i++) await page.evaluate(() => new Promise(ok => requestAnimationFrame(ok))); };
const browser = await launch();
try {
  // 1. MCP Apps' bridge
  const app = await openApp(browser, page, {host: 'mcp', result: TODOS, answer: (name, args) => ({content: [{type: 'text', text: '{}'}], structuredContent: {id: args.id, title: 'Opened'}})});
  const init = app.seen.messages.find(m => m.method === 'ui/initialize');
  assert.equal(init.params.protocolVersion, '2026-01-26');
  assert.deepEqual(init.params.appCapabilities.availableDisplayModes, ['inline', 'fullscreen']);
  await app.frame.waitForFunction(() => document.querySelectorAll('#app p').length === 2);
  assert.deepEqual(await app.frame.$$eval('#app p', ps => ps.map(p => p.textContent)), ['Send the <b>contract</b>', 'Book the dentist']);
  assert.equal(await app.frame.$$eval('#app b', bs => bs.length), 0, 'a title is text, never markup');
  // its height goes to the host, which fits the frame to it
  await app.page.waitForFunction(() => parseInt(document.querySelector('iframe').style.height) > 80);
  assert.ok(app.seen.messages.some(m => m.method === 'ui/notifications/size-changed' && m.params.height > 0));
  // the host's theme and look
  assert.equal(await app.frame.evaluate(() => document.documentElement.dataset.theme), 'light');
  await app.context({theme: 'dark', styles: {variables: {'--color-text-primary': 'rgb(1, 2, 3)', '--bad': 'url(x)', 'x;y': 'z'}}});
  await app.frame.waitForFunction(() => document.documentElement.dataset.theme === 'dark');
  assert.equal(await app.frame.evaluate(() => getComputedStyle(document.body).color), 'rgb(1, 2, 3)');
  assert.equal(await app.frame.evaluate(() => document.documentElement.style.getPropertyValue('--bad')), '', 'only plain values');
  // tools, links, the AI's context and the display mode go through the host
  const out = await app.frame.evaluate(() => kit.call('get_todo', {id: 'a2'}));
  assert.equal(out.structuredContent.title, 'Opened');
  assert.deepEqual(app.seen.calls, [{name: 'get_todo', arguments: {id: 'a2'}}]);
  await app.frame.evaluate(() => kit.context('Opened a to-do'));
  await app.frame.evaluate(() => kit.open('https://machine.example/#card=a2'));
  await app.frame.evaluate(() => kit.open('javascript:alert(1)'));
  await app.frame.evaluate(() => kit.mode('fullscreen'));
  assert.deepEqual([app.seen.said, app.seen.opened, app.seen.modes], [['Opened a to-do'], ['https://machine.example/#card=a2'], ['fullscreen']]);
  // a message from anywhere but the host is ignored
  await app.frame.evaluate(() => window.postMessage({jsonrpc: '2.0', method: 'ui/notifications/tool-result', params: {structuredContent: {todos: []}}}, '*'));
  assert.equal(await app.frame.$$eval('#app p', ps => ps.length), 2);
  assert.deepEqual([app.seen.blocked, app.seen.csp], [[], []]);
  await app.close();

  // 2. ChatGPT's window.openai, when ui/initialize gets no answer
  const gpt = await openApp(browser, page, {host: 'openai', theme: 'dark', result: TODOS,
    answer: (name, args) => ({structuredContent: {id: args.id, title: 'Opened'}})});
  await gpt.frame.waitForFunction(() => document.querySelectorAll('#app p').length === 2);
  assert.equal(await gpt.frame.evaluate(() => [kit.host.via, document.documentElement.dataset.theme].join()), 'openai,dark');
  const called = await gpt.frame.evaluate(() => kit.call('get_todo', {id: 'a1'}));
  assert.equal(called.structuredContent.title, 'Opened');
  assert.deepEqual(gpt.seen.calls, [{name: 'get_todo', arguments: {id: 'a1'}}]);
  await gpt.frame.evaluate(() => kit.open('https://machine.example/#card=a1'));
  await gpt.frame.evaluate(() => kit.context('Snoozed it'));
  await until(gpt.page, () => gpt.seen.said.length);
  assert.deepEqual([gpt.seen.opened, gpt.seen.said], [['https://machine.example/#card=a1'], ['Snoozed it']]);
  await gpt.page.waitForFunction(() => parseInt(document.querySelector('iframe').style.height) > 80);
  assert.deepEqual([gpt.seen.blocked, gpt.seen.csp], [[], []]);
  await gpt.close();
} finally {
  await browser.close();
}
console.log('ai apps host ok');
