import assert from 'node:assert/strict';
import {mkdir, readFile} from 'node:fs/promises';
const {chromium} = await import('./browser.mjs');

// The Tasks extension's content script (extension/tasks/content.js, pages.js) on saved stand-ins of the task apps'
// pages (extension/tasks/tests/samples), served at the apps' own addresses, with the extension's messaging faked: it
// asks only about task ids, puts The Machine on a tied task and Hand to The Machine on an own one, opens and hands
// over through the background, never sets off the page's own row click, and a page it doesn't know (or an extension
// that went away) gets no button and no error. Made-up tasks only. SHOTS=<folder> saves the store screenshots.
const here = new URL('../extension/tasks/', import.meta.url);
const sample = name => readFile(new URL('tests/samples/' + name, here), 'utf8');
const scripts = [await readFile(new URL('pages.js', here), 'utf8'), await readFile(new URL('content.js', here), 'utf8')];
const SHOTS = process.env.SHOTS;
if (SHOTS) await mkdir(SHOTS, {recursive: true});

// The background's answers (background.js): by message, from window.answers
const fake = () => {
  window.sent = [];
  window.answers = window.answers || {};
  window.chrome = {runtime: {lastError: null, sendMessage(message, reply) {
    window.sent.push(message);
    if (window.gone) throw new Error('Extension context invalidated.');
    const answer = typeof window.answers[message.op] === 'function' ? window.answers[message.op](message) : window.answers[message.op];
    setTimeout(() => { reply(answer === undefined ? {} : answer); window.replied = (window.replied || 0) + 1; }, 10);
  }}};
};

const browser = await chromium.launch({executablePath: process.env.CHROMIUM_PATH || '/usr/bin/chromium', headless: true, args: ['--no-sandbox', '--disable-dev-shm-usage']});
try {
  const context = await browser.newContext({viewport: {width: 1280, height: 800}, colorScheme: 'light'});
  await context.route('**/*', route => route.fulfill({status: 404, body: ''}));
  // clock: the page's timers run only when the test says (page.clock.runFor), so a check that nothing happens
  // waits out every timer the content script sets without a fixed wait
  async function open(url, file, answers, extra = '', clock = false) {
    const page = await context.newPage();
    const errors = [];
    page.on('pageerror', error => errors.push(String(error)));
    if (clock) await page.clock.install();
    await page.route(url, async route => route.fulfill({status: 200, contentType: 'text/html', body: await sample(file)}));
    await page.addInitScript(`(${fake})(); window.answers = ${answers}; ${extra}`);
    await page.goto(url);
    for (const script of scripts) await page.addScriptTag({content: script});
    return {page, errors};
  }
  // A store screenshot (extension/tasks/store/): the page larger, under one line saying what it shows
  async function shot(page, file, caption) {
    if (!SHOTS) return;
    await page.evaluate(text => {
      document.body.style.zoom = '1.35';
      document.body.style.height = 'calc(100vh / 1.35 - 46px)';
      document.body.style.borderTop = '46px solid #1d1d1f';
      const band = document.createElement('div');
      band.textContent = text;
      band.style.cssText = 'position:fixed;left:0;right:0;top:0;z-index:1;height:62px;display:flex;align-items:center;justify-content:center;' +
        'zoom:0.7407;font:600 27px/1 system-ui,sans-serif;color:#fff';
      document.body.append(band);
    }, caption);
    await page.screenshot({path: SHOTS + '/' + file});
  }
  const buttons = page => page.$$eval('[data-the-machine]', hosts => hosts.map(h => [h.dataset.task, h.getAttribute('data-the-machine')]));

  // Todoist: one tied, one of the owner's own, two the Machine doesn't know
  {
    const {page, errors} = await open('https://app.todoist.com/app/today', 'todoist.html',
      `{look: {tasks: {'6Xr7Lp2QmVw9KdTa': {card: 'c0ffee0000000001'}, '6Xr7Lp2QmVw9KdTb': {hand: true}}},
        hand: {tasks: {'6Xr7Lp2QmVw9KdTb': {card: 'c0ffee0000000002'}}}}`);
    await page.waitForFunction(() => document.querySelectorAll('[data-the-machine]').length === 2);
    assert.deepEqual(await buttons(page), [['6Xr7Lp2QmVw9KdTa', 'card'], ['6Xr7Lp2QmVw9KdTb', 'hand']]);
    const looks = await page.evaluate(() => window.sent.filter(m => m.op === 'look'));
    assert.deepEqual(looks, [{op: 'look', ids: ['6Xr7Lp2QmVw9KdTa', '6Xr7Lp2QmVw9KdTb', '6Xr7Lp2QmVw9KdTc', '6Xr7Lp2QmVw9KdTd']}]);  // ids only, once
    await shot(page, '1-todoist.png', 'Open the to-do your Machine prepared, or hand it your task');
    // The page's own markup is as it was, but for the buttons in their own shadow roots, on the line under the title
    assert.equal(await page.$$eval('li.task_list_item [data-testid=task-info-tags]', lines => lines.filter(l => l.lastElementChild.hasAttribute('data-the-machine')).length), 2);
    await page.click('[data-task="6Xr7Lp2QmVw9KdTa"]');
    await page.click('[data-task="6Xr7Lp2QmVw9KdTb"]');
    await page.waitForFunction(() => document.querySelector('[data-task="6Xr7Lp2QmVw9KdTb"]')?.getAttribute('data-the-machine') === 'card');
    const acts = await page.evaluate(() => window.sent.filter(m => m.op !== 'look'));
    assert.deepEqual(acts, [{op: 'open', card: 'c0ffee0000000001'}, {op: 'hand', ids: ['6Xr7Lp2QmVw9KdTb']}]);
    assert.equal(await page.evaluate(() => window.rowClicks || 0), 0);  // the row's own click never went off
    // A task the app adds later gets asked about too
    await page.evaluate(() => document.querySelector('ul').insertAdjacentHTML('beforeend', '<li class="task_list_item" data-item-id="6Xr7Lp2QmVw9KdTe"><div>New</div></li>'));
    await page.waitForFunction(() => window.sent.some(m => m.op === 'look' && m.ids.join() === '6Xr7Lp2QmVw9KdTe'));
    // A row the app reuses for no task (its id taken away) loses its button: it never acts for the task it showed
    await page.evaluate(() => document.querySelector('[data-item-id="6Xr7Lp2QmVw9KdTa"]').removeAttribute('data-item-id'));
    await page.waitForFunction(() => !document.querySelector('[data-task="6Xr7Lp2QmVw9KdTa"]'));
    assert.deepEqual(await buttons(page), [['6Xr7Lp2QmVw9KdTb', 'card']]);
    assert.deepEqual(errors, []);
    await page.close();
  }

  // Hand to The Machine that the Machine turns down: the button says Try again, with the Machine's words as its title
  {
    const {page, errors} = await open('https://app.todoist.com/app/today', 'todoist.html',
      `{look: {tasks: {'6Xr7Lp2QmVw9KdTc': {hand: true}}}, hand: {error: 'Your Machine doesn’t have this task yet. Try again in a few minutes.'}}`);
    await page.waitForSelector('[data-the-machine]');
    await page.click('[data-task="6Xr7Lp2QmVw9KdTc"]');
    await page.waitForFunction(() => window.sent.some(m => m.op === 'hand') && window.replied === 2);
    assert.deepEqual(await buttons(page), [['6Xr7Lp2QmVw9KdTc', 'hand']]);
    assert.deepEqual(errors, []);
    await page.close();
  }

  // Google Tasks: the outer row only, though an inner element carries the same id
  {
    const {page, errors} = await open('https://tasks.google.com/tasks/', 'google_tasks.html',
      `{look: {tasks: {'1aBcD2eFgH3iJkLm': {card: 'c0ffee0000000003'}, '1aBcD2eFgH3iJkLn': {hand: true}}}}`);
    await page.waitForFunction(() => document.querySelectorAll('[data-the-machine]').length === 2);
    assert.deepEqual(await buttons(page), [['1aBcD2eFgH3iJkLm', 'card'], ['1aBcD2eFgH3iJkLn', 'hand']]);
    assert.equal(await page.$$eval('[role=listitem] > [data-task-id] > [data-the-machine]', hosts => hosts.length), 2);
    await shot(page, '2-google-tasks.png', 'In Google Tasks on the web too');
    // With a task open, the live page puts its id on the whole app too: the buttons stay on the rows
    await page.evaluate(() => {
      document.querySelector('main').setAttribute('data-task-id', '1aBcD2eFgH3iJkLm');
      document.querySelector('section').insertAdjacentHTML('beforeend', '<div role="listitem"><div class="row" data-task-id="1aBcD2eFgH3iJkLp">New</div></div>');
    });
    await page.waitForFunction(() => window.sent.some(m => m.op === 'look' && m.ids.join() === '1aBcD2eFgH3iJkLp'));  // a scan since
    assert.equal(await page.$$eval('main > [data-the-machine]', hosts => hosts.length), 0);
    assert.equal(await page.$$eval('[role=listitem] > [data-task-id] > [data-the-machine]', hosts => hosts.length), 2);
    assert.deepEqual(errors, []);
    await page.close();
  }

  // Todoist with a task open over the list (its row is on the page, under the task's view): the open task's button too
  {
    const {page, errors} = await open('https://app.todoist.com/app/task/water-the-plants-6Xr7Lp2QmVw9KdTd', 'todoist.html',
      `{look: {tasks: {'6Xr7Lp2QmVw9KdTd': {card: 'c0ffee0000000005'}}}}`);
    await page.waitForSelector('body > [data-the-machine]');
    assert.deepEqual(await buttons(page), [['6Xr7Lp2QmVw9KdTd', 'card'], ['6Xr7Lp2QmVw9KdTd', 'card open']]);
    assert.deepEqual(errors, []);
    await page.close();
  }

  // Microsoft To Do: the task open in the address, at the bottom right
  {
    const id = 'AQMkADAwATM0MDAAMS0yMDkALTFhZmEtMDACLTAwCgBGAAADxyzAB+cd==';
    const {page, errors} = await open('https://to-do.office.com/tasks/id/' + encodeURIComponent(id) + '/details', 'ms_todo.html',
      `{look: {tasks: {${JSON.stringify(id)}: {card: 'c0ffee0000000004'}}}}`);
    await page.waitForSelector('body > [data-the-machine]');
    assert.deepEqual(await buttons(page), [[id, 'card open']]);
    await shot(page, '3-microsoft-to-do.png', 'In Microsoft To Do, the open task’s to-do is one click away');
    assert.deepEqual(errors, []);
    await page.close();
  }

  // A page whose rows changed (no ids where they were), a Machine that isn't paired, an extension that went away: no
  // buttons, no errors, and the page stays as it was
  for (const [answers, extra] of [['{look: {state: "unpaired"}}', ''], ['{}', 'window.gone = true;']]) {
    const {page, errors} = await open('https://app.todoist.com/app/today', 'todoist.html', answers, extra, true);
    await page.clock.runFor(2000);
    assert.equal(await page.evaluate(() => window.sent.length), 1);
    assert.deepEqual(await buttons(page), []);
    assert.deepEqual(errors, []);
    await page.close();
  }
  {
    const {page, errors} = await open('https://app.todoist.com/app/today', 'todoist.html', '{look: {tasks: {}}}', '', true);
    await page.evaluate(() => { for (const row of document.querySelectorAll('[data-item-id]')) row.removeAttribute('data-item-id'); });
    await page.clock.runFor(2000);
    assert.deepEqual(await buttons(page), []);
    assert.deepEqual(await page.evaluate(() => window.sent.filter(m => m.op === 'look').length), 0);
    assert.deepEqual(errors, []);
    await page.close();
  }

  // Not a task app (another site, or a frame): the content script does nothing at all
  {
    const {page, errors} = await open('https://example.com/', 'todoist.html', '{look: {tasks: {}}}', '', true);
    await page.clock.runFor(2000);
    assert.deepEqual(await page.evaluate(() => window.sent.length), 0);
    assert.deepEqual(errors, []);
    await page.close();
  }
} finally {
  await browser.close();
}
console.log('ok');
