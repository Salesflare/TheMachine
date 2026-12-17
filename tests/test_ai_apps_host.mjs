// The to-do app connected AIs draw (ai_apps.py, apps/), in a fake host (tests/apps-host.mjs) as Claude and ChatGPT
// load it: a sandboxed frame on its own origin with the standard's strict CSP. The page starts the standard bridge,
// draws the result as text (never <untrusted> or markup), fits its height, follows the host's theme and the owner's
// language, and each button calls the tool that does the same through the host, then draws what it answered. With no
// answer to ui/initialize it runs on ChatGPT's window.openai. It never fetches anything.
import assert from 'node:assert/strict';
import {mkdir, readFile} from 'node:fs/promises';
import {join} from 'node:path';
import {builtApps, launch, openApp, todoFixtures} from './apps-host.mjs';

const [, page] = builtApps().todos;
const F = todoFixtures();
// what the host was told, once it has been: messages without an answer arrive a moment after the call that sent them
const until = async (p, check) => { for (let i = 0; i < 300 && !check(); i++) await p.evaluate(() => new Promise(ok => requestAnimationFrame(ok))); };
const answer = (name, args) => name === 'get_todo' ? F.one(args.id) : name === 'do_todo' ? F.started(args.id)
  : name === 'mark_done' ? F.changed(args.id, 'done') : name === 'dismiss_todo' ? F.changed(args.id, 'dismissed')
  : name === 'snooze_todo' ? F.changed(args.id, 'snoozed', {until: '2026-12-16T09:00:00+01:00'}) : name === 'undo_change' ? F.undone(args.id) : name === 'ask_for_changes' ? F.rewritten(args.id) : {isError: true, content: [{type: 'text', text: 'No such tool'}]};
const texts = (frame, sel) => frame.$$eval(sel, xs => xs.map(x => x.textContent.trim()));
// The host gives the card its height a moment after it's drawn. A press in that moment is lost: the button moves away
// between down and up. So a press waits until the frame is as tall as the card (a frame with a height of its own: 1 s).
const sized = frame => frame.waitForFunction(() => innerHeight === Math.ceil(document.documentElement.getBoundingClientRect().height), null, {timeout: 10000}).catch(() => {});
// On a loaded runner the browser can still send a press to where the button was: the card is a frame drawn apart from its
// host. Only a press that never reached its button is made again; one that did and changed nothing fails the test.
const tap = async (frame, sel) => {
  await frame.waitForSelector(sel);
  for (let n = 1; n <= 3; n++) {
    await sized(frame);
    await frame.evaluate(sel => {
      window.reached = null;
      addEventListener('pointerdown', e => { window.reached ??= e.target.closest?.(sel) ? 'it' : e.target.outerHTML.slice(0, 120); }, {capture: true, once: true});
    }, sel);
    await frame.click(sel);
    const reached = await frame.evaluate(() => window.reached);
    if (reached === 'it') return;
    console.log(`press ${n} on ${sel} reached ${reached || 'nothing'}`);
  }
};
const browser = await launch();
try {
  // The same result in either host stays plain and escaped; the structured tool text is unchanged.
  for (const host of ['mcp', 'openai']) {
    const result = F.one('a2');
    const literal = '<img src=x onerror="window.codeRan=1">';
    result.structuredContent.title = 'Check `DEMO_LABEL`';
    result.structuredContent.text = `Reference\n\`\`\`DEMO_REF\`\`\`\n\nLabel\n\`\`\`text\n${literal}`;
    const fixture = await openApp(browser, page, {host, result});
    await fixture.frame.waitForSelector('.one');
    assert.deepEqual(await texts(fixture.frame, '.one h1'), ['Check DEMO_LABEL']);
    const [body] = await texts(fixture.frame, '.one .text');
    assert.match(body, /DEMO_REF/);
    assert.ok(body.includes(literal));
    assert.doesNotMatch(body, /```|\btext\n/);
    assert.equal(await fixture.frame.locator('img').count(), 0);
    await fixture.close();
  }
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
  assert.deepEqual(await texts(app.frame, '.group h2'), ['For you 6']);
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
  assert.deepEqual(await texts(app.frame, '.group h2'), ['For you 5']);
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
  // The host can switch to fullscreen and back with Undo still in view.
  await app.context({displayMode: 'fullscreen'});
  await app.frame.waitForFunction(() => document.querySelectorAll('.row').length === 6);
  await app.frame.waitForFunction(() => document.documentElement.dataset.mode === 'fullscreen');
  const openThird = app.frame.locator('.row[data-row="a3"] .title');
  await sized(app.frame);
  await openThird.hover();
  await app.page.mouse.down();
  await app.context({displayMode: 'inline'});
  await app.frame.waitForFunction(() => document.documentElement.dataset.mode === 'inline');
  assert.equal(await app.frame.locator('.row').count(), 6, 'a visible list change also waits until the press ends');
  // 2. One to-do, opened from its title: its draft to read, Review and send opens it in The Machine
  await app.page.mouse.up();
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
  assert.equal(await app.frame.locator('.group .row').count(), 3, 'only three open rows after three changes');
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
  const beforeTheme = await app.frame.locator('.one').elementHandle();
  await app.context({theme: 'dark'});
  await app.frame.waitForFunction(() => document.documentElement.dataset.theme === 'dark');
  assert.equal(await beforeTheme.evaluate(card => card.isConnected), true, 'a theme-only update keeps the existing card');
  await beforeTheme.dispose();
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

  // Hold each press until the host echo actually arrives, across the full delay range seen in testing.
  const raceResult = structuredClone(F.one('a3'));
  raceResult.structuredContent.text = 'Read **the signed copy**. **<img src=x onerror=alert(1)>**';
  raceResult._meta['the-machine/app'].todos.a3.buttons.reverse();
  const race = await openApp(browser, page, {width: 390, height: 844, result: raceResult, answer});
  const f = race.frame;
  const more = '.one [data-act="more"]', dismiss = '.one .more [data-act="dismiss"]', undo = '.one [data-act="undo"]';
  await f.waitForSelector('.one');
  assert.deepEqual(await texts(f, '.one .text strong'), ['the signed copy', '<img src=x onerror=alert(1)>']);
  assert.equal(await f.locator('.one img').count(), 0);
  await tap(f, more);
  assert.deepEqual(await texts(f, '.one .more [data-act="done"], .one .more [data-act="snooze"]'), ['Mark done', 'Snooze']);
  await tap(f, dismiss);
  const heldPress = async (selector, delay, theme) => {
    const target = f.locator(selector);
    const before = await target.elementHandle();
    await sized(f);
    await target.hover();
    await race.page.mouse.down();
    await race.page.evaluate(({delay, theme}) => {
      setTimeout(() => window.send({jsonrpc: '2.0', method: 'ui/notifications/host-context-changed', params: {theme}}), delay);
    }, {delay, theme});
    await f.waitForFunction(theme => document.documentElement.dataset.theme === theme, theme);
    assert.equal(await before.evaluate(b => b.isConnected), true, 'host echo must leave the pressed button in place');
    await race.page.mouse.up();
    await before.dispose();
  };
  for (let i = 0; i < 24; i++) {
    await tap(f, undo);
    await f.waitForFunction(() => document.querySelector('.chip')?.textContent === 'Prepared');
    await heldPress(more, (i % 6) * 30, 'dark');
    assert.equal(await f.locator(more).evaluate(b => document.activeElement === b), true, 'focus stays on More');
    await heldPress(dismiss, (i % 6) * 30, 'light');
    await f.waitForFunction(() => document.querySelector('.chip')?.textContent === 'Not needed');
  }
  assert.equal(race.seen.calls.filter(c => c.name === 'dismiss_todo').length, 25);
  assert.equal(race.seen.calls.filter(c => c.name === 'undo_change').length, 24);
  assert.deepEqual([race.seen.blocked, race.seen.csp], [[], []]);
  await race.close();

  const sectioned = (forYou, waiting, {waitingTotal = waiting, forYouTotal = forYou} = {}) => {
    const r = structuredClone(F.list), d = r.structuredContent, m = r._meta['the-machine/app'];
    const template = d.todos[5];
    d.todos = d.todos.slice(0, forYou);
    for (let n = 1; n <= waiting; n++) {
      const id = `w${n}`;
      d.todos.push({...template, id, title: 'Waiting task ' + n, status: 'waiting on others', urgent: true});
      m.todos[id] = {...m.todos.a6, section: 'waiting', buttons: m.todos.a6.buttons.slice(1)};
    }
    d.total = forYouTotal + waitingTotal;
    m.sections = {foryou: forYouTotal, waiting: waitingTotal};
    return r;
  };
  const ids = (frame, sel = '.group .row') => frame.$$eval(sel, rows => rows.map(x => x.dataset.row));
  const mixed = await openApp(browser, page, {width: 375, result: sectioned(6, 2, {waitingTotal: 18}), answer});
  const fold = mixed.frame.getByRole('button', {name: 'Waiting on others 18'});
  await fold.waitFor();
  assert.deepEqual(await texts(mixed.frame, '.group h2'), ['For you 6', 'Waiting on others 18']);
  assert.deepEqual(await ids(mixed.frame), ['a1', 'a2', 'a3', 'a4', 'a5']);
  assert.equal(await fold.getAttribute('aria-expanded'), 'false');
  await sized(mixed.frame);
  const beforeFold = await mixed.frame.locator('[data-row="a3"] .acts').boundingBox();
  await fold.press('Enter');
  assert.equal(await fold.getAttribute('aria-expanded'), 'true');
  assert.equal(await fold.evaluate(b => document.activeElement === b), true);
  assert.deepEqual(await ids(mixed.frame), ['a1', 'a2', 'a3', 'a4', 'a5', 'w1', 'w2']);
  assert.equal(await mixed.frame.locator('#waiting-more .chip').count(), 0);
  assert.deepEqual(await mixed.frame.locator('[data-row="a3"] .acts').boundingBox(), beforeFold);
  await fold.press('Space');
  assert.equal(await fold.getAttribute('aria-expanded'), 'false');
  assert.deepEqual(await texts(mixed.frame, '[data-act="all"]'), ['All 24']);
  await tap(mixed.frame, '[data-row="a1"] [data-act="done"]');
  await mixed.frame.waitForSelector('[data-row="a1"] [data-act="undo"]');
  assert.deepEqual(await texts(mixed.frame, '.group h2'), ['For you 5', 'Waiting on others 18']);
  assert.deepEqual(await texts(mixed.frame, '.head .count, [data-act="all"]'), ['23', 'All 23']);
  await tap(mixed.frame, '[data-row="a1"] [data-act="undo"]');
  await mixed.frame.waitForSelector('.group [data-row="a1"]');
  assert.deepEqual(await texts(mixed.frame, '.head .count, [data-act="all"]'), ['24', 'All 24']);
  await tap(mixed.frame, '[data-act="all"]');
  await mixed.frame.waitForSelector('.group [data-row="a6"]');
  assert.deepEqual(await ids(mixed.frame), ['a1', 'a2', 'a3', 'a4', 'a5', 'a6', 'w1', 'w2']);
  assert.deepEqual(mixed.seen.modes, ['fullscreen']);
  await mixed.send(sectioned(2, 8));
  await mixed.context({displayMode: 'inline'});
  await mixed.frame.waitForSelector('#waiting-more[hidden]', {state: 'attached'});
  assert.deepEqual(await ids(mixed.frame), ['a1', 'a2', 'w1', 'w2', 'w3'], 'waiting fills spare inline rows');
  await mixed.send(sectioned(0, 6));
  await mixed.frame.waitForFunction(() => document.querySelector('h2')?.textContent.trim() === 'Waiting on others 6');
  assert.deepEqual(await ids(mixed.frame), ['w1', 'w2', 'w3', 'w4', 'w5']);
  await mixed.send(sectioned(1, 0, {waitingTotal: 18}));
  await mixed.frame.waitForSelector('.group [data-row="a1"]');
  assert.deepEqual(await texts(mixed.frame, '.group h2'), ['For you 1', 'Waiting on others 18']);
  await tap(mixed.frame, '[data-row="a1"] [data-act="done"]');
  await mixed.frame.waitForSelector('[data-row="a1"] [data-act="undo"]');
  assert.deepEqual(await texts(mixed.frame, '.group h2'), ['Waiting on others 18'], 'the emptied section disappears');
  await tap(mixed.frame, '[data-row="a1"] [data-act="undo"]');
  await mixed.frame.waitForSelector('.group [data-row="a1"]');
  assert.deepEqual(await texts(mixed.frame, '.group h2'), ['For you 1', 'Waiting on others 18']);
  for (const [section, label, status] of [['later', 'Later', 'snoozed'], ['done', 'Done', 'done']]) {
    const r = sectioned(1, 0);
    const m = r._meta['the-machine/app'];
    m.sections = {[section]: 1};
    m.todos.a1.section = section;
    r.structuredContent.todos[0].status = status;
    await mixed.send(r);
    await mixed.frame.getByRole('heading', {name: label + ' 1'}).waitFor();
    assert.deepEqual(await ids(mixed.frame), ['a1']);
  }
  const old = structuredClone(F.list);
  delete old._meta['the-machine/app'].sections;
  await mixed.send(old);
  await mixed.frame.waitForFunction(() => document.querySelectorAll('.row').length === 5);
  assert.deepEqual(await texts(mixed.frame, '.group h2'), [], 'cached results without section metadata still draw');
  await mixed.close();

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
  // A draft that changes while Send is held: the press is for the draft on screen, never the new one; then the new one shows
  const stale = {isError: true, content: [{type: 'text', text: 'This draft changed or is no longer ready. Look at it again, then press Send.'}], structuredContent: {}, _meta: {}};
  const held = await openApp(browser, page, {result: F.sendable('a3'), answer: (n, x) => n === 'send_draft' ? stale : answer(n, x)});
  await held.frame.waitForSelector('.one [data-act="send"]');
  const before = await held.frame.$eval('.one .draft', x => x.textContent);
  await sized(held.frame);
  const box = await held.frame.locator('.one [data-act="send"]').boundingBox();
  await held.page.mouse.move(box.x + box.width / 2, box.y + box.height / 2);
  await held.page.mouse.down();
  const newer = structuredClone(F.sendable('a3'));
  newer.structuredContent.draft.text = 'Another text altogether.';
  newer._meta['the-machine/app'].todos.a3.send = {revision: 'r3', label: 'Send reply', token: 's-new'};
  await held.send(newer);
  await held.frame.waitForFunction(() => S.todos.a3.send.revision === 'r3');  // the card has the new one
  assert.equal(await held.frame.$eval('.one .draft', x => x.textContent), before, 'the draft stays while Send is held');
  await held.page.mouse.up();
  await until(held.page, () => held.seen.calls.length);
  assert.deepEqual(held.seen.calls.at(-1).arguments, {id: 'a3', revision: 'r2', press: 's-a3'}, 'what was on screen');
  await held.frame.waitForFunction(() => document.querySelector('.one .draft')?.textContent.includes('Another text altogether.'));
  await held.frame.waitForSelector('.one .line');
  await tap(held.frame, '.one [data-act="send"]');
  await until(held.page, () => held.seen.calls.length > 1);
  assert.deepEqual(held.seen.calls.at(-1).arguments, {id: 'a3', revision: 'r3', press: 's-new'}, 'a fresh press sends the new one');
  await held.close();
  if (process.env.AI_APPS_SHOTS) {
    const folder = process.env.AI_APPS_SHOTS;
    await mkdir(folder, {recursive: true});
    const baseline = process.env.AI_APPS_BASE_PAGE ? await readFile(process.env.AI_APPS_BASE_PAGE, 'utf8') : null;
    const proof = async (markup, options) => {
      const shot = await openApp(browser, markup, options);
      await shot.page.addStyleTag({content: `body {background: ${options.theme === 'dark' ? '#202020' : '#fff'}}`});
      return shot;
    };
    if (process.env.AI_APPS_PROXY_FIXTURE) {
      const {page: resource, listed, detail} = JSON.parse(await readFile(process.env.AI_APPS_PROXY_FIXTURE, 'utf8'));
      for (const theme of ['light', 'dark']) {
        const shot = await proof(resource, {result: listed, width: 390, height: 844, theme});
        await shot.frame.waitForSelector('.row');
        await shot.page.waitForFunction(() => parseInt(document.querySelector('iframe').style.height) > 100);
        await shot.page.screenshot({path: join(folder, 'proxy-' + theme + '-390-inline.png')});
        await shot.send(detail);
        await shot.frame.waitForSelector('.text strong');
        await shot.page.screenshot({path: join(folder, 'proxy-' + theme + '-390-detail.png')});
        await shot.close();
      }
    }
    for (const [width, height] of [[375, 844], [390, 844], [1440, 900], [1440, 700], [1280, 650]]) {
      for (const theme of ['light', 'dark']) {
        const result = sectioned(6, 2, {waitingTotal: 18});
        const rows = result.structuredContent.todos;
        rows.forEach((row, i) => Object.assign(row, {title: ['Reply about the renewal', 'Book a bike tune-up',
          'Return the signed agreement', 'Review the onboarding guide', 'Confirm the repair appointment',
          'Renew the company domain', 'Get the printer’s proof', 'Hear back on the room booking'][i], due: null, project: null}));
        const oldResult = structuredClone(result);
        oldResult.structuredContent.todos = [rows[6], rows[0], rows[7], ...rows.slice(1, 6)];
        const shot = await proof(page, {result, answer, width, height, theme, scale: 3});
        const title = `${theme}-${width}x${height}`;
        const fit = () => shot.frame.waitForFunction(() => Math.ceil(document.documentElement.getBoundingClientRect().height) === innerHeight);
        const capture = async state => {
          const contentHeight = await shot.frame.evaluate(() => innerHeight);
          await shot.page.setViewportSize({width, height: Math.max(height, contentHeight)});
          await shot.page.mouse.move(0, 0);
          await shot.page.evaluate(() => new Promise(resolve => {window.scrollTo(0, 0); requestAnimationFrame(() => requestAnimationFrame(resolve));}));
          await shot.page.screenshot({scale: 'css', path: join(folder, `${title}-${state}.png`)});
          await shot.page.setViewportSize({width, height});
        };
        await shot.frame.getByRole('button', {name: 'Waiting on others 18'}).waitFor();
        await fit();
        await capture('inline');
        await tap(shot.frame, '[data-act="waiting"]');
        await shot.frame.waitForSelector('#waiting-more .row');
        await fit();
        await capture('unfolded');
        await tap(shot.frame, '[data-act="all"]');
        await shot.frame.waitForSelector('[data-row="a6"]');
        await fit();
        await capture('fullscreen');
        if (width === 375 || height === 900) {
          for (const row of await shot.frame.locator('.group .row').all()) {
            const id = await row.getAttribute('data-row');
            await row.screenshot({path: join(folder, `${title}-${id}-3x.png`)});
          }
        }
        await shot.close();
        if (baseline) {
          const before = await proof(baseline, {result: oldResult, answer, width, height, theme});
          await before.frame.waitForSelector('.row');
          await before.page.waitForFunction(() => parseInt(document.querySelector('iframe').style.height) > 300);
          await before.page.screenshot({path: join(folder, 'before-' + theme + '-' + width + 'x' + height + '-inline.png')});
          await before.close();
        }
      }
    }
  }
} catch (e) {
  // a wait that ran out says only what it waited for: show what each open card had, and what it asked the Machine
  for (const page of browser.contexts().flatMap(c => c.pages())) for (const frame of page.frames().slice(1))
    console.error('card:', await frame.evaluate(() => document.activeElement?.outerHTML.slice(0, 200) + '\n' + document.querySelector('main')?.outerHTML.slice(0, 3000)).catch(x => x.message));
  throw e;
} finally {
  await browser.close();
}
console.log('ai apps host ok');
