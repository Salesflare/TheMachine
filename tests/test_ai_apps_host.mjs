// The to-do app connected AIs draw (ai_apps.py, apps/), in a fake host (tests/apps-host.mjs) as Claude and ChatGPT
// load it: a sandboxed frame on its own origin with the standard's strict CSP. The page starts the standard bridge,
// draws the result as text (never <untrusted> or markup), fits its height, follows the host's theme and the owner's
// language, and each button calls the tool that does the same through the host, then draws what it answered. With no
// answer to ui/initialize it runs on ChatGPT's window.openai. It never fetches anything.
import assert from 'node:assert/strict';
import {builtApps, launch, openApp, todoFixtures} from './apps-host.mjs';

const [, page] = builtApps().todos;
const F = todoFixtures();
// what the host was told, once it has been: messages without an answer arrive a moment after the call that sent them
const until = async (p, check) => { for (let i = 0; i < 300 && !check(); i++) await p.evaluate(() => new Promise(ok => requestAnimationFrame(ok))); };
const answer = (name, args) => name === 'get_todo' ? F.one(args.id) : name === 'do_todo' ? F.started(args.id)
  : name === 'mark_done' ? F.changed(args.id, 'done') : name === 'dismiss_todo' ? F.changed(args.id, 'dismissed')
  : name === 'snooze_todo' ? F.changed(args.id, 'snoozed', {until: '2026-12-16T09:00:00+01:00'}) : name === 'undo_change' ? F.undone(args.id) : name === 'ask_for_changes' ? F.rewritten(args.id) : {isError: true, content: [{type: 'text', text: 'No such tool'}]};
const texts = (frame, sel) => frame.$$eval(sel, xs => xs.map(x => x.textContent.trim()));
const tap = async (frame, sel) => { await frame.click(sel); };
const browser = await launch();
try {
  // 1. MCP Apps' bridge: the list
  // wide enough that every row's three buttons fit whatever fonts the machine has; narrowed below to see them fold
  const app = await openApp(browser, page, {host: 'mcp', width: 800, result: F.list, answer});
  const init = app.seen.messages.find(m => m.method === 'ui/initialize');
  assert.equal(init.params.protocolVersion, '2026-01-26');
  await app.frame.waitForSelector('.row');
  const titles = await texts(app.frame, '.row .title');
  assert.equal(titles.length, 5, 'five inline, the rest in fullscreen');
  assert.equal(titles[0], 'Reply to Sam about the Q3 contract');
  assert.ok(!(await app.frame.content()).includes('&lt;untrusted'), 'never the marks themselves');
  assert.deepEqual(await texts(app.frame, '.head h1'), ['To-dos']);
  assert.deepEqual(await texts(app.frame, '[data-act="all"]'), ['All 6']);
  assert.deepEqual(await texts(app.frame, '.row[data-row="a1"] .btn'), ['Write reply', 'Mark done', 'Snooze'], 'its own main action first');
  assert.deepEqual(await texts(app.frame, '.row[data-row="a3"] .btn'), ['Review and send reply', 'Mark done', 'Snooze']);
  assert.deepEqual(await texts(app.frame, '.row[data-row="a2"] .btn'), ['Do it', 'Mark done', 'Snooze'], 'a to-do with nothing to write: Do it');
  assert.deepEqual(await texts(app.frame, '.head .count'), ['6']);
  await app.page.evaluate(() => { document.querySelector('iframe').style.width = '340px'; });
  await app.frame.waitForFunction(() => document.querySelectorAll('.row[data-row="a3"] .acts .btn').length === 2);
  assert.deepEqual(await texts(app.frame, '.row[data-row="a3"] .btn'), ['Review and send reply', 'More'], 'buttons that would wrap: the main action and More');
  await tap(app.frame, '.row[data-row="a3"] [data-act="more"]');
  assert.deepEqual(await texts(app.frame, '.row[data-row="a3"] .more .btn'), ['Mark done', 'Snooze']);
  await tap(app.frame, '.row[data-row="a3"] [data-act="more"]');
  await app.page.evaluate(() => { document.querySelector('iframe').style.width = ''; });
  await app.frame.waitForFunction(() => document.querySelectorAll('.row[data-row="a3"] .acts .btn').length === 3);
  assert.deepEqual(await texts(app.frame, '.row[data-row="a1"] .chip'), ['Needs you']);
  await app.page.waitForFunction(() => parseInt(document.querySelector('iframe').style.height) > 200);
  // Mark done: its tool, then the state it answered, and a line for the AI
  await tap(app.frame, '.row[data-row="a1"] [data-act="done"]');
  await app.frame.waitForFunction(() => document.querySelector('.row[data-row="a1"] .chip')?.textContent === 'Done');
  assert.deepEqual(app.seen.calls.at(-1), {name: 'mark_done', arguments: {id: 'a1', press: 'p-a1'}}, 'the press carries its token');
  assert.deepEqual(await texts(app.frame, '.row[data-row="a1"] .acts .btn'), [], 'a closed one has no buttons here');
  assert.deepEqual(await texts(app.frame, '.row[data-row="a1"] .line .btn'), ['Undo'], 'but Undo, right there');
  assert.deepEqual(await texts(app.frame, '.head .count'), ['5'], 'the count follows');
  assert.deepEqual(await texts(app.frame, '[data-act="all"]'), ['All 6'], 'All counts the rows, the done one too');
  await until(app.page, () => app.seen.said.length);
  assert.match(app.seen.said[0], /^Marked it done “Reply to Sam about the Q3 contract”/);
  // Undo: its tool, the to-do back as it was, the count too
  await tap(app.frame, '.row[data-row="a1"] [data-act="undo"]');
  await app.frame.waitForFunction(() => document.querySelector('.row[data-row="a1"] .chip')?.textContent === 'Needs you');
  assert.deepEqual(app.seen.calls.at(-1), {name: 'undo_change', arguments: {id: 'a1', press: 'p-a1'}});
  assert.deepEqual(await texts(app.frame, '.row[data-row="a1"] .acts .btn'), ['Write reply', 'Mark done', 'Snooze']);
  assert.deepEqual(await texts(app.frame, '.head .count'), ['6']);
  assert.equal(await app.frame.evaluate(() => document.activeElement.dataset.id), 'a1', 'focus back on its title');
  await until(app.page, () => app.seen.said.some(s => s.startsWith('Undid')));
  await tap(app.frame, '.row[data-row="a1"] [data-act="done"]');
  await app.frame.waitForFunction(() => document.querySelector('.row[data-row="a1"] .chip')?.textContent === 'Done');
  // Snooze: its choices as chips, then the one picked
  await tap(app.frame, '.row[data-row="a2"] [data-act="snooze"]');
  assert.deepEqual(await texts(app.frame, '.row[data-row="a2"] [data-act="snooze-at"]'), ['2 hours', 'Tomorrow · 09:00', 'Friday · 09:00', 'Next week · 09:00']);
  await tap(app.frame, '.row[data-row="a2"] [data-option="tomorrow"]');
  await app.frame.waitForFunction(() => document.querySelector('.row[data-row="a2"] .line')?.textContent.startsWith('Snoozed until'));
  assert.deepEqual(app.seen.calls.at(-1), {name: 'snooze_todo', arguments: {id: 'a2', option: 'tomorrow', press: 'p-a2'}});
  assert.deepEqual(await texts(app.frame, '.head .count'), ['4']);
  // All 6 asks for fullscreen and shows them all
  await tap(app.frame, '[data-act="all"]');
  await app.frame.waitForFunction(() => document.querySelectorAll('.row').length === 6);
  assert.deepEqual(app.seen.modes, ['fullscreen']);
  // 2. One to-do, opened from its title: its draft to read, Review and send opens it in The Machine
  await tap(app.frame, '.row[data-row="a3"] .title');
  await app.frame.waitForSelector('.one');
  assert.deepEqual(app.seen.calls.at(-1), {name: 'get_todo', arguments: {id: 'a3'}});
  assert.deepEqual(await texts(app.frame, '.draft dd'), ['priya@contoso.example', 'Re: NDA for the pilot']);
  assert.match((await texts(app.frame, '.draft p'))[0], /^Hi Priya,/);
  assert.deepEqual(await texts(app.frame, '.one .acts .btn'), ['Review and send reply', 'More', 'Open in The Machine']);
  await tap(app.frame, '[data-act="review"]');
  await until(app.page, () => app.seen.opened.length);
  assert.deepEqual(app.seen.opened, ['https://machine.example#send=a3&revision=r2']);
  await tap(app.frame, '[data-act="more"]');
  assert.deepEqual(await texts(app.frame, '.one .more .btn'), ['Ask for changes', 'Mark done', 'Snooze', 'Not needed']);
  // Ask for changes: the draft's own chips and Something else, which asks in the chat; a chip is the owner's press
  await tap(app.frame, '.one .more [data-act="change"]');
  assert.deepEqual(await texts(app.frame, '.one [data-act="change-to"], .one [data-act="change-say"]'), ['Shorter', 'More formal', 'Mention the start date', 'Something else']);
  await tap(app.frame, '.one [data-act="change-say"]');
  await until(app.page, () => app.seen.said.some(s => s.includes('call ask_for_changes with their own words')));
  assert.deepEqual(await texts(app.frame, '.one .line span'), ['Say in the chat what to change.']);
  await tap(app.frame, '[data-act="more"]');
  await tap(app.frame, '.one .more [data-act="change"]');
  await tap(app.frame, '.one [data-act="change-to"]');
  await app.frame.waitForFunction(() => document.querySelector('.one .draft p')?.textContent.includes('The signed NDA is attached.'));
  assert.deepEqual(app.seen.calls.at(-1), {name: 'ask_for_changes', arguments: {id: 'a3', change: 'Shorter', press: 'p-a3'}});
  assert.deepEqual(await texts(app.frame, '.one .line span'), ['Here is the new draft. Nothing is sent.']);
  await until(app.page, () => app.seen.said.some(s => s.startsWith('The draft of to-do a3 was rewritten')));
  await tap(app.frame, '.one .line [data-act="undo"]');
  await app.frame.waitForFunction(() => document.querySelector('.one .draft p')?.textContent.includes('Looking forward'));
  await tap(app.frame, '[data-act="more"]');
  await tap(app.frame, '.one .more [data-act="dismiss"]');
  await app.frame.waitForFunction(() => document.querySelector('.one .chip')?.textContent === 'Not needed');
  assert.deepEqual(app.seen.calls.at(-1), {name: 'dismiss_todo', arguments: {id: 'a3', press: 'p-a3'}});
  assert.deepEqual(await texts(app.frame, '.one .line .btn'), ['Undo']);
  await tap(app.frame, '[data-act="back"]');
  await app.frame.waitForSelector('.row');
  assert.equal(await app.frame.evaluate(() => document.activeElement.closest('.row')?.dataset.row), 'a3', 'back to the row it came from');
  // 3. Do it: The Machine prepares it, and the card says so
  await app.send(F.one('a1'));
  await app.frame.waitForSelector('.one [data-act="do"]');
  assert.equal(await app.frame.$eval('[data-act="do"]', b => b.title), 'Prepares it. You check it before anything is sent.');
  await tap(app.frame, '[data-act="do"]');
  await app.frame.waitForFunction(() => document.querySelector('.one .chip')?.textContent === 'Preparing');
  assert.deepEqual(app.seen.calls.at(-1), {name: 'do_todo', arguments: {id: 'a1', press: 'p-a1'}});
  assert.deepEqual(await texts(app.frame, '.one .line span'), ['The Machine is working on it. Nothing is sent until you check it.']);
  assert.deepEqual(await texts(app.frame, '.one .line .btn'), ['Undo'], 'Undo stops it while it runs');
  assert.deepEqual(await texts(app.frame, '.one .acts .btn'), ['Mark done', 'More', 'Undo', 'Open in The Machine']);
  await until(app.page, () => app.seen.said.some(s => s.startsWith('Started')));
  // Open in The Machine
  await tap(app.frame, '[data-act="open-app"]');
  await until(app.page, () => app.seen.opened.length > 1);
  assert.equal(app.seen.opened.at(-1), 'https://machine.example/#card=a1');
  // the host's theme
  await app.context({theme: 'dark'});
  await app.frame.waitForFunction(() => document.documentElement.dataset.theme === 'dark');
  // a message from anywhere but the host is ignored
  await app.frame.evaluate(() => window.postMessage({jsonrpc: '2.0', method: 'ui/notifications/tool-result', params: {structuredContent: {todos: []}}}, '*'));
  assert.equal(await app.frame.$$eval('.one', x => x.length), 1);
  assert.deepEqual([app.seen.blocked, app.seen.csp], [[], []]);
  await app.close();

  // 4. A refusal shows, as the tool said it; the owner's language
  const nl = todoFixtures({lang: 'nl', cat: {'To-dos': 'To-do’s', 'All {}': 'Alle {}'}});
  const refused = await openApp(browser, page, {host: 'mcp', result: nl.list, answer: () => ({isError: true, content: [{type: 'text', text: 'Too many calls in a minute. Wait a minute and try again.'}]})});
  await refused.frame.waitForSelector('.row');
  assert.deepEqual([await texts(refused.frame, '.head h1'), await texts(refused.frame, '[data-act="all"]')], [['To-do’s'], ['Alle 6']]);
  assert.equal(await refused.frame.evaluate(() => document.documentElement.lang), 'nl');
  await tap(refused.frame, '.row[data-row="a1"] [data-act="done"]');
  await refused.frame.waitForSelector('.row[data-row="a1"] .line.bad');
  assert.deepEqual(await texts(refused.frame, '.row[data-row="a1"] [role="alert"]'), ['Too many calls in a minute. Wait a minute and try again.']);
  assert.deepEqual(await texts(refused.frame, '.row[data-row="a1"] .chip'), ['Needs you']);
  assert.deepEqual([refused.seen.blocked, refused.seen.csp], [[], []]);
  await refused.close();

  // 5. ChatGPT's window.openai, when ui/initialize gets no answer
  const gptList = structuredClone(F.list);  // on ChatGPT a ready draft carries its Send token (ai_apps.SEND_HOSTS)
  gptList._meta['the-machine/app'].todos.a3.send = {revision: 'r2', label: 'Send reply', token: 's-a3'};
  const gpt = await openApp(browser, page, {host: 'openai', theme: 'dark', result: gptList,
    answer: (n, x) => n === 'get_todo' && x.id === 'a3' ? F.sendable(x.id) : n === 'send_draft' ? F.sending(x.id) : n === 'undo_change' && x.id === 'a3' ? F.unsent(x.id) : answer(n, x)});
  await gpt.frame.waitForSelector('.row');
  assert.equal(await gpt.frame.evaluate(() => [kit.host.via, document.documentElement.dataset.theme].join()), 'openai,dark');
  await tap(gpt.frame, '.row[data-row="a1"] [data-act="done"]');
  await gpt.frame.waitForFunction(() => document.querySelector('.row[data-row="a1"] .chip')?.textContent === 'Done');
  assert.deepEqual(gpt.seen.calls, [{name: 'mark_done', arguments: {id: 'a1', press: 'p-a1'}}]);
  await until(gpt.page, () => gpt.seen.said.length);
  await gpt.page.waitForFunction(() => parseInt(document.querySelector('iframe').style.height) > 200);
  // Send in the card, on ChatGPT only (its token in _meta): the draft's own Send, then Undo while it waits
  assert.deepEqual(await texts(gpt.frame, '.row[data-row="a3"] [data-act="get"].btn'), ['Review and send reply'], 'the row opens the draft here, where Send is');
  await tap(gpt.frame, '.row[data-row="a3"] .btn[data-act="get"]');
  await gpt.frame.waitForSelector('.one [data-act="send"]');
  assert.deepEqual(await texts(gpt.frame, '.one .acts .btn'), ['Send reply', 'More', 'Open in The Machine']);
  assert.equal(await gpt.frame.$eval('.one [data-act="send"]', b => b.disabled), false, 'Send works as soon as the draft opens');
  assert.deepEqual(await texts(gpt.frame, '.one .draft small'), ['+ your signature'], 'what goes under the text');
  assert.equal(await gpt.frame.$eval('.one .draft p', p => p.scrollHeight <= p.clientHeight + 1), true, 'all of the text it sends');
  await tap(gpt.frame, '.one [data-act="more"]');
  assert.deepEqual(await texts(gpt.frame, '.one .more .btn'), ['Ask for changes', 'Edit', 'Mark done', 'Snooze', 'Not needed'], 'Review and send is Edit in The Machine here');
  await tap(gpt.frame, '.one [data-act="send"]');
  await gpt.frame.waitForSelector('.one .line [data-act="undo"]');
  assert.deepEqual(gpt.seen.calls.at(-1), {name: 'send_draft', arguments: {id: 'a3', revision: 'r2', press: 's-a3'}});
  assert.deepEqual(await texts(gpt.frame, '.one .line span'), ['Sending…']);
  assert.deepEqual(await texts(gpt.frame, '.one [data-act="send"]'), [], 'once');
  await tap(gpt.frame, '.one [data-act="undo"]');
  await gpt.frame.waitForFunction(() => document.querySelector('.one .line')?.textContent === 'Not sent');
  assert.deepEqual(gpt.seen.calls.at(-1), {name: 'undo_change', arguments: {id: 'a3', press: 'p-a3'}});
  assert.deepEqual([gpt.seen.blocked, gpt.seen.csp], [[], []]);
  await gpt.close();
} finally {
  await browser.close();
}
console.log('ai apps host ok');
