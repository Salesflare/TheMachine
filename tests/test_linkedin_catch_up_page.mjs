// What the reader makes of LinkedIn's Catch up pages (integrations/linkedin_inbox.py, CATCH_UP_JS): made-up pages in the shape of the
// real ones, fetched from the neutral tab in a real browser. Made-up people; nothing goes to LinkedIn.
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {dirname, resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
import {chromium} from './browser.mjs';

const root = dirname(dirname(fileURLToPath(import.meta.url)));
const {js, paths} = JSON.parse(execFileSync('python3', ['-c', `import importlib.util,json,sys
s=importlib.util.spec_from_file_location('li',sys.argv[1]);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);print(json.dumps({'js':m.CATCH_UP_JS,'paths':m.CATCH_UP}))`,
  resolve(root, 'integrations/linkedin_inbox.py')], {encoding: 'utf8'}));
assert.ok(!Object.values(paths).some(p => /all|anniversar/.test(p)));  // the pages with work anniversaries aren't asked for

const member = n => 'ACoAA' + String(n).repeat(3).padEnd(34, 'x');
const card = (n, name, says, extra = '') => `<div><div role="listitem" componentkey="k${n}"><div><div><a href="https://www.linkedin.com/in/person-${n}/" tabindex="0" componentkey="a${n}">
  <figure aria-label="${name}"></figure></a><div><p><span><strong>${name}</strong></span></p><p>${says}</p></div>${extra}
  <a href="/messaging/compose/?profileUrn=urn%3Ali%3Afsd_profile%3A${member(n)}&amp;recipient=${member(n)}" aria-label="x">Message</a></div></div></div></div><hr>`;
const page = (cards, {lang = 'en', heading = 'Catch up', main = true, tail = ''} = {}) => `<!doctype html><html lang="${lang}"><head><title>x</title></head><body>
<header><nav><a href="/in/the-owner/">Me</a></nav></header><${main ? 'main' : 'div'}><section><h2>${heading}</h2><div><div><div role="list">${cards.join('')}</div></div></div></section></${main ? 'main' : 'div'}>
<script>window.never = 1; fetch('/never-asked')</script><script>x.push("{\\"badgeSource\\":\\"BADGE_MY_NETWORK\\",\\"badgeInfo\\":{\\"count\\":4}}")</script>${tail}</body></html>`;

const browser = await chromium.launch({executablePath: process.env.CHROMIUM_PATH || '/usr/bin/chromium', args: ['--no-sandbox', '--disable-dev-shm-usage']});
const context = await browser.newContext({locale: 'en-US'});
let answer, asked = [];
await context.route('**/*', route => {
  const url = new URL(route.request().url());
  assert.equal(url.host, 'www.linkedin.com');
  if (url.pathname === '/robots.txt') return route.fulfill({status: 200, contentType: 'text/plain', body: 'made up'});
  asked.push(route.request().method() + ' ' + url.pathname);
  return route.fulfill({status: 200, contentType: 'text/html; charset=utf-8', ...answer(url.pathname)});
});
const tab = await context.newPage();
await tab.goto('https://www.linkedin.com/robots.txt');
const read = kind => tab.evaluate('(' + js.replace('__PARAMS__', JSON.stringify({kind, path: paths[kind]})) + ')()');
const gives = (body, more = {}) => { answer = () => ({body, ...more}); asked = []; };

gives(page([]));
assert.deepEqual(await read('job'), {error: 'signed-out', csrf: false});  // no cookie: nothing is asked
assert.deepEqual(asked, []);
await context.addCookies([{name: 'JSESSIONID', value: '"ajax:1"', domain: 'www.linkedin.com', path: '/'}]);

// Job changes: who, by their profile and member id. The page's own text and scripts do nothing
gives(page([card(1, 'Ada Quill', 'Started a new position as Head of Design at Hooli'), card(2, 'Bo Today', 'Started a new position at Globex', '<p>3 reactions</p>')]));
let found = await read('job');
assert.deepEqual(found.items, [{name: 'Ada Quill', slug: 'person-1', member: member(1)}, {name: 'Bo Today', slug: 'person-2', member: member(2)}]);
assert.deepEqual([found.shape.cards, found.shape.strong, found.shape.member, found.shape.compose, found.shape.skipped], [2, 2, 2, 2, 0]);
assert.deepEqual(found.badge, {my_network: 4});
assert.deepEqual(asked, ['GET /mynetwork/catch-up/job_changes/']);  // one page, once, and nothing it links or runs

// Birthdays: today and yesterday in the page's own language, else no day
for (const [lang, today, yesterday] of [['en', 'Wish them a happy birthday today', 'Their birthday was yesterday'], ['nl', 'Vandaag jarig', 'Was gisteren jarig'], ['fr', 'C’est son anniversaire aujourd’hui', 'Hier'],
  ['de', 'Hat heute Geburtstag', 'Hatte gestern Geburtstag'], ['ja', '今日は誕生日です', '昨日は誕生日でした'], ['ru', 'Сегодня день рождения', 'Вчера был день рождения']]) {
  gives(page([card(1, 'Ada Quill', today), card(2, 'Bo Tamsin', yesterday), card(3, 'Cy Marlowe', '…')], {lang}));
  assert.deepEqual((await read('birthday')).items.map(i => i.days_ago), [0, 1, undefined], lang);
}
// The day right against the button after it, or in a sentence around the name: still the day
gives(page([card(1, 'Ada Quill', 'x').replace(/<div><p>[^]*<a href="\/messaging/, "<p>Celebrate <strong>Ada Quill</strong>'s birthday today</p><a href=\"/messaging").replace(/>Message</, '>Say happy birthday<')]));
assert.equal((await read('birthday')).items[0].days_ago, 0);
// Glued to the word before it, in one piece of text or in a part of the page that isn't shown
for (const text of ["<strong>Ada Quill</strong>'s birthdaytoday", '<strong>Ada Quill</strong><code>birthday today</code>']) {
  gives(page([card(1, 'Ada Quill', 'x').replace(/<div><p>[^]*<a href="\/messaging/, `<p>${text}</p><a href="/messaging`)]));
  assert.equal((await read('birthday')).items[0].days_ago, 0, text);
}
gives(page([card(1, 'Ada Quill', 'Say happy birthday')], {heading: 'Today'}));
found = await read('birthday');
assert.deepEqual([found.items[0].days_ago, found.shape.heading_day], [0, 1]);
gives(page([card(1, 'Ada Today', 'Say happy birthday')]));
assert.equal('days_ago' in (await read('birthday')).items[0], false);  // a name is no day

// A card with two people says nothing about either
gives(page([card(1, 'Ada Quill', 'x', '<a href="/in/person-9/">Cy</a>'), card(2, 'Bo Tamsin', 'x')]));
found = await read('job');
assert.deepEqual([found.items.map(i => i.slug), found.shape.skipped], [['person-2'], 1]);

// An empty page is no fault; another form is, and says which
gives(page([]));
assert.deepEqual((await read('job')).items, []);
gives(page([card(1, 'Ada Quill', 'x')], {main: false}));
assert.deepEqual(await read('job'), {odd: 'no-main'});
gives(page([]).replace('</section>', '<div><a href="/in/person-1/">Ada</a></div></section>'));
assert.deepEqual(await read('job'), {odd: 'no-list'});
gives('{}', {contentType: 'application/json'});
assert.deepEqual(await read('job'), {odd: 'no-page'});
gives('', {status: 404});
assert.deepEqual(await read('job'), {odd: 'gone'});

// A refusal, a sign-in page and a security check are told apart; LinkedIn's list of everything is never read for one kind
gives('', {status: 429});
assert.deepEqual(await read('job'), {error: 'query-failed', status: 429});
for (const [to, said] of [['/login', {error: 'signed-out'}], ['/checkpoint/challenge/x', {error: 'security-check'}], ['/mynetwork/catch-up/all/', {odd: 'other-page'}]]) {
  await tab.evaluate(to => { window.real = window.real || fetch; window.fetch = async (...a) => { const r = await window.real(...a); Object.defineProperty(r, 'url', {value: 'https://www.linkedin.com' + to}); return r; }; }, to);
  gives(page([card(1, 'Ada Quill', 'x')]));
  assert.deepEqual(await read('job'), said, to);
}
await browser.close();
console.log('linkedin catch up page ok');
