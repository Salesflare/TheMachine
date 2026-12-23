// tests/noon.mjs: the test and every page it opens start at noon UTC on the same day, and time runs on from there.
import './noon.mjs';
import assert from 'node:assert/strict';
import {chromium} from './browser.mjs';

const started = Date.now();
assert.equal(new Date().toISOString().slice(11, 16), '12:00');
assert.ok(new Date() instanceof Date && typeof Date() === 'string');
assert.equal(new Date('2026-12-09T10:00:00Z').getTime(), Date.UTC(2026, 11, 9, 10), 'a given time is that time');

const browser = await chromium.launch({executablePath: process.env.CHROMIUM_PATH || '/usr/bin/chromium', headless: true, args: ['--no-sandbox', '--disable-dev-shm-usage']});
try {
  const context = await browser.newContext({timezoneId: 'America/New_York'});
  for (const page of [await context.newPage(), await browser.newPage()]) {
    await page.goto('data:text/html,<p>noon</p>');
    const before = Date.now(), there = await page.evaluate(() => Date.now()), after = Date.now();
    assert.ok(there >= before - 50 && there <= after + 50, `the page's clock is the test's: ${before} ${there} ${after}`);
    await page.waitForTimeout(300);
    assert.ok(await page.evaluate(() => Date.now()) >= there + 250, 'time runs on');
  }
  assert.ok(Date.now() > started);
} finally {
  await browser.close();
}
console.log('noon ok');
