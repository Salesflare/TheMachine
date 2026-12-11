// Bundled LinkedIn reader against a fenced, already running Chromium. Every LinkedIn response is a fixture.
import assert from 'node:assert/strict';
import {execFile} from 'node:child_process';
import {mkdir, mkdtemp, readFile, rm, writeFile} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {setTimeout as delay} from 'node:timers/promises';
import {promisify} from 'node:util';
import {chromium} from './browser.mjs';

const run = promisify(execFile);
const tmp = await mkdtemp(join(tmpdir(), 'linkedin-reply-test-'));
const profile = join(tmp, 'chromium');
const context = await chromium.launchPersistentContext(profile, {
  executablePath: process.env.CHROMIUM_PATH, headless: true,
  args: ['--remote-debugging-port=0', '--disable-background-networking'],
});
const [port] = (await readFile(join(profile, 'DevToolsActivePort'), 'utf8')).split('\n');
const origin = 'https://www.linkedin.com';
const mailbox = 'urn:li:fsd_profile:SELF';
const thread = 'urn:li:msg_conversation:(' + mailbox + ',2-THREAD==)';
await context.addCookies([{name: 'JSESSIONID', value: 'fixture-csrf', url: origin}]);
let mode, requests, tabs, posts, releaseRead;
const reading = join(tmp, 'reading');
await context.route('**/*', async route => {
  const req = route.request();
  const url = new URL(req.url());
  if (url.origin !== origin) return route.abort();
  if (url.pathname === '/robots.txt') {
    tabs++;
    return route.fulfill({status: 200, contentType: 'text/plain', body: ''});
  }
  if (url.pathname === '/voyager/api/me') {
    requests.push('identity');
    if (mode === 'reader' && releaseRead === undefined) {
      const pending = new Promise(resolve => { releaseRead = resolve; });
      await writeFile(reading, '');
      await pending;
    }
    await delay(80); // provider round-trip in this fixture; applied to both paths
    return route.fulfill({json: {data: {'*miniProfile': mode === 'wrong-mailbox' ?
      'urn:li:fs_miniProfile:OTHER' : 'urn:li:fs_miniProfile:SELF'}}});
  }
  if (url.pathname.endsWith('/graphql')) {
    requests.push('lookup');
    await delay(80);
    return route.fulfill({json: {data: {data: {messengerConversationsByCategory: {metadata: {}}}}, included: [
      {$type: 'com.linkedin.messenger.Conversation', entityUrn: thread, title: 'Fixture conversation'},
    ]}});
  }
  if (url.pathname.endsWith('voyagerMessagingDashMessengerMessages') && req.method() === 'POST') {
    requests.push('post');
    const data = JSON.parse(req.postData());
    assert.equal(data.mailboxUrn, mailbox);
    assert.equal(data.message.conversationUrn, thread);
    posts.push(data.message);
    await delay(80);
    return route.fulfill(mode === 'uncertain' ? {status: 503, body: ''} :
      {json: {entityUrn: 'urn:li:msg_message:fixture-' + posts.length}});
  }
  return route.abort();
});

const sample = async (name, expected = ['Fixture reply 1', 'Fixture reply 2']) => {
  mode = name;
  tabs = 0;
  requests = [];
  posts = [];
  const home = join(tmp, name, 'home');
  await mkdir(home, {recursive: true});
  const env = {...process.env, HOME: home, USERPROFILE: home, PYTHONPATH: process.cwd(),
    LINKEDIN_INBOX_BROWSER_CDP: 'http://127.0.0.1:' + port,
    OPENCLAW_WORKSPACE: join(tmp, name), XDG_CACHE_HOME: join(tmp, name, 'cache'),
    LINKEDIN_REPLY_TEST_CASE: name, LINKEDIN_REPLY_TEST_READING: reading};
  let read;
  if (name === 'reader') {
    read = run('python3', ['integrations/linkedin_inbox.py', 'history', '--since', '0', '--until', '1'], {env});
    read.catch(() => {}); // Python is still proving that the blocked read didn't stop its reply
  }
  let result;
  try {
    result = await run('python3', ['tests/test_linkedin_reply_speed.py', '--browser'], {env, timeout: 25000});
    assert.deepEqual(posts.map(p => p.body.text), expected);
    assert.equal(new Set(posts.map(p => p.originToken)).size, posts.length);
    if (name === 'reader') assert.equal(typeof releaseRead, 'function');
  } finally {
    releaseRead?.();
    if (read) await read;
  }
  return {...result, tabs, requests};
};

try {
  const before = await sample('before');
  assert.equal(before.tabs, 4);
  assert.equal(before.requests.filter(r => r === 'lookup').length, 12);
  const after = await sample('after');
  assert.equal(after.tabs, 1);
  assert.deepEqual(after.requests, ['identity', 'post', 'identity', 'post']);
  assert.match(after.stderr, /reused_tab=1/);
  assert.match(after.stderr, /identity_ms=\d+/);
  assert.match(after.stderr, /post_ms=\d+/);
  assert.doesNotMatch(after.stderr, /Fixture reply|THREAD|fixture-csrf/);
  const reader = await sample('reader');
  assert.equal(reader.tabs, 2, 'one read tab and one shared reply tab');
  const uncertain = await sample('uncertain', ['Fixture reply 1']);
  assert.match(uncertain.stderr, /outcome=uncertain/);
  const wrong = await sample('wrong-mailbox', []);
  assert.match(wrong.stderr, /outcome=failed/);
  assert.deepEqual(wrong.requests, ['identity']);
  for (const [name, report] of Object.entries({before, after, reader, uncertain})) {
    console.log(name, report.stdout.trim(), report.stderr.trim());
  }
} finally {
  await context.close();
  await rm(tmp, {recursive: true, force: true});
}
