import assert from 'node:assert/strict';
import {mkdir, readFile} from 'node:fs/promises';
import {chromium} from './browser.mjs';

const here = new URL('../extension/tasks/', import.meta.url);
const files = ['pages.js', 'popover.js', 'content.js'];
const scripts = await Promise.all(files.map(file => readFile(new URL(file, here), 'utf8')));
const shots = process.env.SHOTS;
if (shots) await mkdir(shots, {recursive: true});
const card = 'c0ffee0000000001';
const strings = {hand: 'Hand to The Machine', loading: 'Loading…', edit: 'Edit', send: 'Send', do: 'Do it', snooze: 'Snooze',
  dismiss: 'Not needed', undo: 'Undo', close: 'Close', date: 'Choose date', save: 'Save time', to: 'To', from: 'From', cc: 'Cc', bcc: 'Bcc',
  subject: 'Subject', sending: 'Sending…', sent: 'Sent', retry: 'Try again', failed: 'Not sent · Retry', busy: 'Working on it', error: 'Try again.'};
const configs = [
  {name: 'todoist', url: 'https://app.todoist.com/app/today', row: '[data-item-id]', slot: '[data-testid="task-info-tags"]', before: '.task_list_item__project', title: 'Send the Q1 budget to finance',
    ids: ['6Xr7Lp2QmVw9KdTa', '6Xr7Lp2QmVw9KdTb', '6Xr7Lp2QmVw9KdTc', '6Xr7Lp2QmVw9KdTd']},
  {name: 'google_tasks', url: 'https://tasks.google.com/tasks/', row: '[role=listitem]>[data-task-id]', slot: ':is([jsname=LM4p8e], [jsname=o1L2mb])', title: 'Renew the car insurance',
    ids: ['1aBcD2eFgH3iJkLm', '1aBcD2eFgH3iJkLn', '1aBcD2eFgH3iJkLo']},
  {name: 'ms_todo', url: 'https://to-do.office.com/tasks/inbox', row: '[role=listitem][data-task-id]', slot: '.taskItem-body', before: '.importanceButton', title: 'Prepare the slides for Monday’s review',
    ids: ['AQMkExampleTaskOne+cd==', 'AQMkExampleTaskTwo+cd==', 'AQMkExampleTaskThree+cd==']},
];
const browser = await chromium.launch({executablePath: process.env.CHROMIUM_PATH || '/usr/bin/chromium', headless: true, args: ['--no-sandbox', '--disable-dev-shm-usage']});
try {
  async function open(app, width, height, theme, mode = '') {
    const page = await browser.newPage({viewport: {width, height}, colorScheme: theme});
    const errors = [];
    page.on('pageerror', error => errors.push(String(error)));
    const fixture = await readFile(new URL('tests/samples/' + app.name + '.html', here), 'utf8');
    await page.route('**/*', route => route.fulfill(route.request().url() === app.url
      ? {body: fixture, contentType: 'text/html'} : {status: 404, body: ''}));
    await page.addInitScript(({ids, title, card, strings, mode}) => {
      const shadow = Element.prototype.attachShadow;
      window.roots = new WeakMap();
      Element.prototype.attachShadow = function (options) {
        const got = shadow.call(this, options);
        window.roots.set(this, got);
        return got;
      };
      window.calls = [];
      window.reading = () => {
        const row = document.querySelector('[data-the-machine=card]');
        return row && window.roots.get(row);
      };
      const snooze = [['2h', '2 hours'], ['tomorrow', 'Tomorrow · 9:00']];
      window.data = {card, title, label: 'Draft ready', primary: 'send', revision: 'abc123abc123', dismiss: true,
        snooze, morning: '09:00',
        draft: {to: 'finance@example.test', from: 'office@example.test', subject: title,
          body: 'Hi,\n\nI’ve attached the latest figures for your review. Please let me know if you’d like a breakdown by month.\n\nThanks,\nAlex'}};
      window.reply = null;
      window.chrome = {runtime: {lastError: null, sendMessage(m, reply) {
        window.calls.push(m);
        const out = {...window.data};
        let result = {ok: true};
        if (m.op === 'look') {
          result = mode === 'unpaired' ? {state: 'unpaired'} : {strings, tasks: Object.fromEntries([
            [ids[0], {card, label: window.data.label}], [ids[1], {card: 'c0ffee0000000002', label: 'Waiting on them'}],
            [ids[2], {hand: true}],
          ])};
        }
        if (m.op === 'hand') result = {tasks: {[ids[2]]: {card: 'c0ffee0000000003', label: 'Working on it'}}};
        if (m.op === 'detail') result = out;
        if (m.op === 'shown') {
          result = {ok: true, revision: m.revision};
          if (mode === 'actions' && !window.receiptAllowed) { window.reply = () => reply(result); return; }
        }
        if (m.op === 'confirm') window.data = {...out, label: 'Prepared', notice: 'Sending…', primary: '', processing: true};
        if (m.choice === 'reject') window.data = {...out, label: 'Not needed', notice: '', undo: true, dismiss: false, primary: '', snooze: null};
        if (m.choice === 'undo') window.data = {...out, label: 'Draft ready', undo: false, dismiss: true, primary: 'send', snooze};
        if (m.choice === 'snooze') window.data = {...out, label: 'Snoozed', primary: '', draft: null, body: 'Keep for the next review.'};
        reply(result);
      }}};
    }, {ids: app.ids, title: app.title, card, strings, mode});
    await page.goto(app.url);
    if (mode === 'grid') await page.evaluate(() => { document.body.dataset.grid = ''; });
    if (mode === 'actions') await page.evaluate(() => {
      window.data.title = '<img src=x onerror="window.pwned=1">';
      window.data.draft.body = ('<script>window.pwned=1</script>\n' + 'Review this section of the proposal before sending.\n').repeat(14);
    });
    for (const script of scripts) await page.addScriptTag({content: script});
    return {page, errors};
  }
  const count = page => page.waitForFunction(() => document.querySelectorAll('[data-the-machine]').length === 3);
  async function verify(app, width, height, theme, mode = '') {
    const {page, errors} = await open(app, width, height, theme, mode);
    const band = mode === 'grid' ? '[role=row][data-task-id] [role=gridcell]' : app.row + ' ' + app.slot;
    const host = page.locator('[data-the-machine=card]').first();
    await count(page);
    assert.equal(await page.locator(band + ' > [data-the-machine]').count(), 3);
    if (app.name !== 'google_tasks') assert.equal(await page.getByText('Open in The Machine', {exact: true}).isVisible(), false);
    // In the app's own line for a row's details, centered on the control next to it, before what the app puts last
    assert.ok(await page.evaluate(({band, before}) => [...document.querySelectorAll(band + ' > [data-the-machine]')].every(host => {
      const native = host.previousElementSibling || host.nextElementSibling;
      if (!native) return true;
      const b = host.getBoundingClientRect(), a = native.getBoundingClientRect();
      return Math.abs((b.top + b.bottom) - (a.top + a.bottom)) < 1 && (!before || host.nextElementSibling?.matches(before));
    }), {band, before: mode === 'grid' ? '' : app.before}), band);
    assert.equal(await page.locator('[data-the-machine] img').count(), 0); // private shadow markup
    assert.ok(await page.evaluate(() => [...document.querySelectorAll('[data-the-machine]')].every(h => window.roots.get(h).querySelector('img').naturalWidth)));
    const filename = app.name + (mode ? '-' + mode : '') + '-' + width + 'x' + height + '-' + theme;
    if (shots) await page.screenshot({path: shots + '/' + filename + '-row.png'});
    await host.click();
    await page.waitForFunction(() => window.reading()?.querySelector('h2')?.textContent === window.data.title);
    assert.ok(await page.evaluate(() => {
      const p = window.reading().querySelector('section'), r = p.getBoundingClientRect();
      return p.matches(':popover-open') && r.left >= 0 && r.top >= 0 && r.right <= innerWidth && r.bottom <= innerHeight;
    }));
    if (shots) {
      await page.waitForFunction(() => window.reading()?.querySelector('.primary')?.disabled === false);
      await page.screenshot({path: shots + '/' + filename + '-popover.png'});
    }
    await page.keyboard.press('Escape');
    assert.equal(await page.evaluate(() => !!window.reading().querySelector('section')), false);
    if (width === 1440 && height === 900 && theme === 'light') {
      await page.evaluate(({row, id}) => {
        const el = [...document.querySelectorAll(row)].find(r => r.dataset.itemId === id || r.dataset.taskId === id);
        const clone = el.cloneNode(true);
        clone.querySelectorAll('[data-the-machine]').forEach(n => n.remove());
        el.replaceWith(clone);
      }, {row: mode === 'grid' ? '[role=row][data-task-id]' : app.row, id: app.ids[0]});
      await count(page);
      assert.equal(await page.locator(band + ' > [data-the-machine]').count(), 3);
      await host.click();
      await page.waitForFunction(() => !!window.reading()?.querySelector('section'));
      await page.mouse.click(2, 2);
      assert.equal(await page.evaluate(() => !!window.reading().querySelector('section')), false);
      assert.equal(await page.evaluate(() => window.rowClicks || 0), 0);
      if (app.name === 'google_tasks') {
        const notes = page.locator('[data-task-notes]').first();
        assert.equal(await notes.textContent(), 'Policy renews annually.');
        await notes.evaluate(note => {
          const a = document.createElement('a');
          a.href = 'https://machine.example.test/#card=c0ffee0000000001';
          a.textContent = a.href;
          note.replaceChildren('Open in The Machine: ', a, '\ntm:34028cdf-cf31-4ba5-8278-fdb9aa860510\nPolicy renews annually.');
        });
        await page.waitForFunction(() => document.querySelector('[data-task-notes]').innerText === 'Policy renews annually.');
      }
    }
    assert.deepEqual(errors, []);
    await page.close();
  }

  for (const app of configs) {
    for (const [w, h] of shots ? [[1440, 900], [1440, 700], [390, 844]] : [[390, 844]]) {
      for (const theme of ['light', 'dark']) await verify(app, w, h, theme);
    }
  }
  for (const [w, h] of shots ? [[1440, 900], [1440, 700], [390, 844]] : [[390, 844]]) {
    for (const theme of ['light', 'dark']) await verify(configs[2], w, h, theme, 'grid');
  }

  const {page, errors} = await open(configs[0], 390, 844, 'light', 'actions');
  await count(page);
  await page.locator('[data-the-machine=card]').first().click();
  await page.waitForFunction(() => !!window.reading()?.querySelector('.primary'));
  assert.deepEqual(await page.evaluate(() => {
    const root = window.reading();
    return [root.querySelector('h2').textContent, root.querySelector('.body').textContent.includes('<script>'),
      !!root.querySelector('h2 img, .body script'), root.querySelector('.primary').disabled, window.calls.some(c => c.op === 'shown')];
  }), ['<img src=x onerror="window.pwned=1">', true, false, true, false]);
  await page.waitForFunction(() => window.reading()?.querySelector('.body').scrollHeight > window.reading()?.querySelector('.body').clientHeight);
  await page.evaluate(() => {
    const body = window.reading().querySelector('.body');
    body.scrollTop = body.scrollHeight;
  });
  await page.waitForFunction(() => !!window.reply);
  assert.equal(await page.evaluate(() => window.reading().querySelector('.primary').disabled), true);
  await page.evaluate(() => { window.receiptAllowed = true; window.reply(); });
  await page.waitForFunction(() => !window.reading().querySelector('.primary').disabled);
  async function click(label) {
    await page.waitForFunction(text => [...window.reading().querySelectorAll('footer button')]
      .some(n => n.textContent === text && !n.disabled), label);
    const pos = await page.evaluate(text => {
      const b = [...window.reading().querySelectorAll('footer button')].find(n => n.textContent === text);
      const r = b.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2];
    }, label);
    await page.mouse.click(...pos);
  }
  await click('Send');
  await page.waitForFunction(() => window.reading().querySelector('.notice').textContent === 'Sending…');
  assert.deepEqual(await page.evaluate(() => window.calls.filter(m => ['shown', 'confirm'].includes(m.op)).map(m => [m.op, m.revision])),
    [['shown', 'abc123abc123'], ['confirm', 'abc123abc123']]);
  await page.evaluate(() => { window.data = {...window.data, label: 'Waiting on them', processing: false, notice: 'Sent'}; });
  await page.waitForFunction(() => window.reading().querySelector('.notice').textContent === 'Sent');
  await click('Not needed');
  await page.waitForFunction(() => window.reading().querySelector('.state').textContent === 'Not needed');
  await click('Undo');
  await page.waitForFunction(() => window.reading().querySelector('.state').textContent === 'Draft ready');
  await click('Snooze');
  await click('2 hours');
  await page.waitForFunction(() => window.reading().querySelector('.state').textContent === 'Snoozed');
  await click('Edit');
  assert.ok(await page.evaluate(() => window.calls.some(m => m.op === 'open')));
  await page.keyboard.press('Escape');
  await page.locator('[data-the-machine=hand]').click();
  await page.waitForFunction(() => document.querySelectorAll('[data-the-machine=card]').length === 3);
  assert.deepEqual(errors, []);
  await page.close();

  const unpaired = await open(configs[0], 390, 844, 'light', 'unpaired');
  await unpaired.page.waitForFunction(() => window.calls.length > 0);
  assert.equal(await unpaired.page.locator('[data-the-machine]').count(), 0);
  assert.equal(await unpaired.page.getByText('Open in The Machine', {exact: true}).count(), 1);
  assert.deepEqual(unpaired.errors, []);
  await unpaired.page.close();
} finally {
  await browser.close();
}
console.log('ok');
