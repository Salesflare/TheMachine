// Bundled LinkedIn reader against a fenced, already running Chromium. Every LinkedIn response is a fixture.
import assert from 'node:assert/strict';
import {execFile, spawn} from 'node:child_process';
import {createHash, X509Certificate} from 'node:crypto';
import {once} from 'node:events';
import {mkdir, mkdtemp, readdir, readFile, rm, writeFile} from 'node:fs/promises';
import {createServer} from 'node:https';
import {tmpdir} from 'node:os';
import {delimiter, join} from 'node:path';
import {createInterface} from 'node:readline';
import {setTimeout as delay} from 'node:timers/promises';
import {promisify} from 'node:util';
import {chromium, fencedEnv} from './browser.mjs';

const run = promisify(execFile);
const tmp = await mkdtemp(join(tmpdir(), 'linkedin-reply-test-'));
let site, chrome, chromeClosed, cdp, port, initialPages;
const pages = async () => (await (await fetch(cdp + '/json/list')).json()).filter(page => page.type === 'page');
const pageIds = async () => (await pages()).map(page => page.id);
await writeFile(join(tmp, 'sitecustomize.py'), `import os, sys

# A sample that runs out of time: every Python process of it (the reader the transport starts too, not only the
# runner) writes where its threads wait, for the failure to show
if 'LINKEDIN_REPLY_TEST_STACKS' in os.environ:
    import faulthandler
    _stacks = open(os.path.join(os.environ['LINKEDIN_REPLY_TEST_STACKS'], str(os.getpid())), 'w')
    _stacks.write(' '.join(getattr(sys, 'argv', [])) + '\\n')
    _stacks.flush()
    faulthandler.dump_traceback_later(10, exit=False, file=_stacks)  # a sample takes 1 to 2 s; the runner is stopped at 25

def trace_inventory(event, args):
    if event == 'urllib.Request' and args[0].endswith('/json/list'):
        with open(os.environ['LINKEDIN_REPLY_TEST_CLI_TRACE'], 'a') as trace:
            print('CDP list', file=trace)

if 'LINKEDIN_REPLY_TEST_CLI_TRACE' in os.environ:
    sys.addaudithook(trace_inventory)
`);
await writeFile(join(tmp, 'openclaw'), `#!/usr/bin/env python3
import json, os, sys
from integrations import browser_cdp

args = sys.argv[4:]
with open(os.environ['LINKEDIN_REPLY_TEST_CLI_TRACE'], 'a') as trace:
    print(' '.join(args[:2]) if args[0] == '--json' else args[0], file=trace)
cdp = os.environ['LINKEDIN_REPLY_TEST_CDP']
if args[0] == 'evaluate':
    out = browser_cdp.evaluate(cdp, args[2], args[-1], int(args[4]))
    if os.environ['LINKEDIN_REPLY_TEST_CASE'] == 'gateway-crash' and out.get('messageUrn') == 'urn:li:msg_message:fixture-1':
        print('Error: page.evaluate: Page crashed', file=sys.stderr)
        sys.exit(1)
    print(json.dumps(out))
    sys.exit()
if args[0] == 'navigate':
    browser_cdp.navigate(cdp, args[2], args[3])
    print('navigated')
    sys.exit()
if args[0] == 'close':
    browser_cdp.close_tab(cdp, args[1])
    sys.exit()
if args[:2] == ['--json', 'tabs']:
    print(json.dumps({'tabs': [{'targetId': i, 'tabId': 't' + str(n), 'url': url}
                               for n, (i, url) in enumerate(browser_cdp.pages(cdp), 1)]}))
    sys.exit()
assert args[:2] == ['--json', 'open'], args[:2]
target = browser_cdp.open_background_tab(cdp, 'about:blank')
browser_cdp.navigate(cdp, target, args[-1], timeout=15, wait_for_commit=True)
print(json.dumps({'targetId': target, 'tabId': 't1', 'url': args[-1]}))
`, {mode: 0o700});
const mailbox = 'urn:li:fsd_profile:SELF';
const thread = 'urn:li:msg_conversation:(' + mailbox + ',2-THREAD==)';
let mode, requests, tabs, posts, releaseRead, releaseLoad;
const reading = join(tmp, 'reading');
const setCsrf = (res, value) => res.setHeader('Set-Cookie', `JSESSIONID=${value}; Secure; Path=/`);
async function provider(req, res) {
  const path = req.url.split('?', 1)[0];
  const json = data => res.writeHead(200, {'Content-Type': 'application/json'}).end(JSON.stringify(data));
  if (path === '/robots.txt') {
    tabs++;
    // As LinkedIn itself: this page never sets the cookie. The other samples start with it, these three without.
    if (!mode.startsWith('cookie-gone')) setCsrf(res, 'fixture-csrf');
    res.setHeader('Cache-Control', 'no-store');
    if (mode === 'loading') {
      return res.writeHead(200, {'Content-Type': 'text/html'}).end('<script src="/hold-document.js"></script>');
    }
    return res.writeHead(200, {'Content-Type': 'text/plain'}).end();
  }
  if (path === '/feed/') {
    requests.push('feed');
    setCsrf(res, 'feed-csrf');
    const to = {'cookie-gone-sign-in': '/uas/login', 'cookie-gone-checkpoint': '/checkpoint/challenge/fixture'}[mode];
    return to ? res.writeHead(302, {Location: to}).end() :
      res.writeHead(200, {'Content-Type': 'text/html'}).end('<title>Feed</title><iframe srcdoc="part of the feed"></iframe>');
  }
  if (path === '/uas/login' || path.startsWith('/checkpoint/')) return res.writeHead(200, {'Content-Type': 'text/html'}).end('<form></form>');
  if (mode === 'loading' && path === '/hold-document.js') {
    await new Promise(resolve => { releaseLoad = resolve; });
    return res.writeHead(200, {'Content-Type': 'text/javascript'}).end();
  }
  if (mode === 'cookie-rotation' && path.startsWith('/voyager/api/')) {
    assert.equal(req.headers['csrf-token'], posts.length ? 'rotated-csrf' : 'fixture-csrf');
  }
  if (path === '/voyager/api/me') {
    requests.push('identity');
    if (mode === 'reader' && releaseRead === undefined) {
      const pending = new Promise(resolve => { releaseRead = resolve; });
      await writeFile(reading, '');
      await pending;
    }
    await delay(80); // provider round-trip in this fixture; applied to both paths
    return json({data: {'*miniProfile': mode === 'wrong-mailbox' || (mode === 'warm-account-switch' && posts.length) ?
      'urn:li:fs_miniProfile:OTHER' : 'urn:li:fs_miniProfile:SELF'}});
  }
  if (path.endsWith('/graphql')) {
    requests.push('lookup');
    await delay(80);
    return json({data: {data: {messengerConversationsByCategory: {metadata: {}}}}, included: [
      {$type: 'com.linkedin.messenger.Conversation', entityUrn: thread, title: 'Fixture conversation'},
    ]});
  }
  if (path.endsWith('voyagerMessagingDashMessengerMessages') && req.method === 'POST') {
    requests.push('post');
    req.setEncoding('utf8');
    let body = '';
    for await (const chunk of req) body += chunk;
    const data = JSON.parse(body);
    assert.equal(data.mailboxUrn, mailbox);
    assert.equal(data.message.conversationUrn, thread);
    posts.push(data.message);
    if (mode === 'cookie-rotation' && posts.length === 1) setCsrf(res, 'rotated-csrf');
    await delay(80);
    return mode === 'uncertain' ? res.writeHead(503).end() :
      json(mode === 'missing-receipt' ? {} : {entityUrn: 'urn:li:msg_message:fixture-' + posts.length});
  }
  return res.writeHead(404).end();
}

async function startBrowser() {
  // The routed fixture sometimes crashed a fresh renderer while Playwright and the reader both
  // drove the same tab. Keep the exact origin and serve it over HTTPS without a second CDP client.
  const key = join(tmp, 'key.pem'), cert = join(tmp, 'cert.pem');
  await run('openssl', ['req', '-x509', '-newkey', 'ec', '-pkeyopt', 'ec_paramgen_curve:prime256v1', '-nodes',
    '-subj', '/CN=www.linkedin.com', '-days', '1', '-keyout', key, '-out', cert]);
  const certificate = await readFile(cert);
  const spki = new X509Certificate(certificate).publicKey.export({type: 'spki', format: 'der'});
  const pin = createHash('sha256').update(spki).digest('base64');
  site = createServer({key: await readFile(key), cert: certificate}, (req, res) => {
    provider(req, res).catch(error => {
      res.destroy();
      process.nextTick(() => { throw error; });
    });
  }).listen(0, '127.0.0.1');
  await once(site, 'listening');
  chrome = spawn(process.env.CHROMIUM_PATH || chromium.executablePath(), [
    // This direct launch needs the same mock macOS keychain as the other Chromium tests. A clean profile's
    // first page can otherwise wait for cookie encryption while Chrome tries to unlock the login keychain.
    '--headless', '--no-sandbox', '--disable-dev-shm-usage', '--disable-background-networking', '--use-mock-keychain',
    '--remote-debugging-port=0', '--no-proxy-server', '--ignore-certificate-errors-spki-list=' + pin,
    `--host-resolver-rules=MAP www.linkedin.com 127.0.0.1:${site.address().port}, MAP * ~NOTFOUND`,
    '--user-data-dir=' + join(tmp, 'chromium'), 'about:blank',
  ], {env: fencedEnv(), stdio: ['ignore', 'ignore', 'pipe']});
  chromeClosed = new Promise(resolve => chrome.once('close', resolve));
  let launchError;
  chrome.once('error', error => { launchError = error; });
  const lines = createInterface({input: chrome.stderr});
  const deadline = setTimeout(() => lines.close(), 30000);
  try {
    for await (const line of lines) {
      const ready = line.match(/^DevTools listening on ws:\/\/127\.0\.0\.1:(\d+)\//);
      if (ready) {
        port = ready[1];
        cdp = 'http://127.0.0.1:' + port;
        initialPages = new Set(await pageIds());
        return;
      }
    }
    throw launchError || new Error('Chromium did not start its local DevTools endpoint');
  } finally {
    clearTimeout(deadline);
    lines.close();
    chrome.stderr.resume();
  }
}

// The fixture browser's own cookies (a throwaway profile), as a restart ends the ones without an end date
const forgetCookies = async () => {
  const {webSocketDebuggerUrl} = await (await fetch(cdp + '/json/version')).json();
  const socket = new WebSocket(webSocketDebuggerUrl);
  await once(socket, 'open');
  socket.send(JSON.stringify({id: 1, method: 'Storage.clearCookies'}));
  await once(socket, 'message');
  socket.close();
};

const sample = async (name, expected = ['Fixture reply 1', 'Fixture reply 2']) => {
  mode = name;
  tabs = 0;
  requests = [];
  posts = [];
  const home = join(tmp, name, 'home');
  await mkdir(home, {recursive: true});
  const cliTrace = join(tmp, name, 'cli');
  const useGateway = ['managed', 'gateway', 'gateway-crash', 'loading', 'cookie-gone-gateway'].includes(name);
  const stacks = join(tmp, name, 'stacks');
  await mkdir(stacks, {recursive: true});
  const env = {...process.env, HOME: home, USERPROFILE: home, PYTHONPATH: tmp + delimiter + process.cwd(), LINKEDIN_REPLY_TEST_STACKS: stacks,
    LINKEDIN_INBOX_BROWSER_PROFILE: 'openclaw', LINKEDIN_INBOX_BROWSER_CDP: useGateway ? '' : cdp,
    OPENCLAW_WORKSPACE: join(tmp, name), XDG_CACHE_HOME: join(tmp, name, 'cache'),
    LINKEDIN_REPLY_TEST_CASE: name, LINKEDIN_REPLY_TEST_READING: reading};
  if (useGateway) {
    const config = join(home, 'openclaw.json');
    await writeFile(config, JSON.stringify({browser: {defaultProfile: 'openclaw',
      profiles: {openclaw: {cdpPort: Number(port), attachOnly: name.includes('gateway')}}}}));
    Object.assign(env, {PATH: tmp + delimiter + env.PATH,
      OPENCLAW_CONFIG_PATH: config, LINKEDIN_REPLY_TEST_CDP: cdp, LINKEDIN_REPLY_TEST_CLI_TRACE: cliTrace});
  }
  let read;
  if (name === 'reader') {
    read = run('python3', ['integrations/linkedin_inbox.py', 'history', '--since', '0', '--until', '1'], {env});
    read.catch(() => {}); // Python is still proving that the blocked read didn't stop its reply
  }
  let result;
  try {
    result = await run('python3', ['tests/test_linkedin_reply_speed.py', '--browser'], {env, timeout: 25000}).catch(async error => {
      const waits = await Promise.all((await readdir(stacks)).map(file => readFile(join(stacks, file), 'utf8')));
      error.message = name + ': ' + error.message + ' tabs=' + tabs + ' requests=' + requests.join(',') +
        waits.filter(text => text.includes('most recent call first')).map(text => '\n--- ' + text).join('');
      throw error;
    });
    const trace = name + ': ' + result.stderr + 'tabs=' + tabs + ' requests=' + requests.join(',');
    assert.deepEqual(posts.map(p => p.body.text), expected, trace);
    assert.equal(new Set(posts.map(p => p.originToken)).size, posts.length);
    if (name === 'reader') assert.equal(typeof releaseRead, 'function');
    if (name === 'loading') {
      assert.equal(typeof releaseLoad, 'function');
      const page = (await pages()).find(p => p.url === 'https://www.linkedin.com/robots.txt');
      assert.ok(page, 'the fixture tab is still open');
      const {stdout} = await run('python3', ['-c',
        'import sys; from integrations import browser_cdp; print(browser_cdp.evaluate(*sys.argv[1:]))',
        cdp, page.id, '() => document.readyState'], {env, timeout: 5000});
      assert.equal(stdout.trim(), 'loading');
    }
  } finally {
    releaseRead?.();
    releaseLoad?.();
    try {
      if (read) await read;
    } finally {
      // Each sample owns its tabs. Retire them before starting another fixture.
      await Promise.all((await pageIds()).filter(id => !initialPages.has(id)).map(async id => {
        const closed = await fetch(cdp + '/json/close/' + id);
        assert.ok(closed.ok, 'close the fixture tab');
        await closed.text();
      }));
    }
  }
  const trace = useGateway ? (await readFile(cliTrace, 'utf8')).trim().split('\n') : [];
  return {...result, tabs, requests, trace};
};

const timingLine = (report, prefix, index = -1) => {
  const {job_id} = JSON.parse(report.stdout).at(index);
  assert.match(job_id, /^[0-9a-f]+$/);
  const lines = report.stderr.split('\n').filter(line => line.startsWith(prefix + ' send job=' + job_id + ' '));
  assert.equal(lines.length, 1, report.stderr);
  return lines[0];
};

try {
  await startBrowser();
  const before = await sample('before');
  assert.equal(before.tabs, 4);
  assert.equal(before.requests.filter(r => r === 'lookup').length, 12);
  assert.deepEqual(JSON.parse(before.stdout).map(r => r.outcome), ['sent', 'sent']);
  const after = await sample('after');
  assert.equal(after.tabs, 1);
  assert.deepEqual(after.requests, ['identity', 'post', 'identity', 'post']);
  const warm = timingLine(after, 'browser');
  assert.match(warm, /reused_tab=1\b/);
  for (const field of ['write_lock_ms', 'lease_ms', 'tab_ms', 'intent_ms', 'evaluate_ms',
    'identity_ms', 'post_ms', 'receipt_ms', 'release_ms']) {
    assert.match(warm, new RegExp(field + '=\\d+'));
  }
  assert.doesNotMatch(after.stderr, /Fixture reply|THREAD|fixture-csrf/);
  const managed = await sample('managed');
  assert.equal(managed.tabs, 1);
  assert.deepEqual(managed.requests, ['identity', 'post', 'identity', 'post']);
  const coldEnd = managed.trace.indexOf('reply finished');
  assert.ok(coldEnd > 0 && managed.trace.slice(0, coldEnd).every(call => call === 'CDP list'), 'cold send uses DevTools');
  assert.deepEqual(managed.trace.slice(coldEnd + 1), ['reply finished'], 'warm send makes no inventory or gateway calls');
  assert.match(timingLine(managed, 'browser'), /reused_tab=1\b/);
  assert.match(timingLine(managed, 'chat'), /send_ms=\d+ mirror_wait_ms=0 .*outcome=sent$/);
  const loading = await sample('loading', ['Fixture reply 1']);
  assert.deepEqual(loading.requests, ['identity', 'post']);
  const gateway = await sample('gateway');
  assert.equal(gateway.tabs, 1);
  assert.deepEqual(gateway.requests, ['identity', 'post', 'identity', 'post']);
  assert.deepEqual(gateway.trace, ['--json open', 'CDP list', 'evaluate', '--json tabs', 'CDP list', 'evaluate']);
  assert.match(timingLine(gateway, 'browser'), /reused_tab=1\b/);
  assert.match(timingLine(gateway, 'chat'), /send_ms=\d+ mirror_wait_ms=0 .*outcome=sent$/);
  const crash = await sample('gateway-crash');
  assert.equal(crash.tabs, 3, 'two reply tabs and one read-only receipt check');
  assert.deepEqual(crash.trace.slice(0, 7), ['--json open', 'CDP list', 'evaluate', 'close', '--json open', 'CDP list', 'evaluate']);
  assert.deepEqual(JSON.parse(crash.stdout).map(r => r.outcome), ['uncertain', 'sent']);
  const reader = await sample('reader');
  assert.equal(reader.tabs, 2, 'one read tab and one shared reply tab');
  const uncertain = await sample('uncertain', ['Fixture reply 1']);
  assert.match(timingLine(uncertain, 'chat'), /outcome=uncertain$/);
  const missing = await sample('missing-receipt', ['Fixture reply 1']);
  assert.match(timingLine(missing, 'chat'), /outcome=uncertain$/);
  const wrong = await sample('wrong-mailbox', []);
  assert.match(timingLine(wrong, 'chat'), /outcome=failed$/);
  assert.deepEqual(wrong.requests, ['identity']);
  const switched = await sample('warm-account-switch', ['Fixture reply 1']);
  assert.match(timingLine(switched, 'browser'), /reused_tab=1\b/);
  assert.match(timingLine(switched, 'chat'), /outcome=failed$/);
  assert.deepEqual(switched.requests, ['identity', 'post', 'identity']);
  const rotated = await sample('cookie-rotation');
  assert.deepEqual(rotated.requests, ['identity', 'post', 'identity', 'post']);
  // The browser restarted: LinkedIn's session cookie is gone. Each sample leaves one behind, so it is cleared first.
  for (const [name, expected, outcome] of [['cookie-gone', ['Fixture reply 1'], 'sent'],
    ['cookie-gone-gateway', ['Fixture reply 1'], 'sent'], ['cookie-gone-sign-in', [], 'failed'], ['cookie-gone-checkpoint', [], 'failed']]) {
    await forgetCookies();
    const gone = await sample(name, expected);
    assert.deepEqual(gone.requests, expected.length ? ['feed', 'identity', 'post'] : ['feed'], name);
    assert.match(timingLine(gone, 'chat'), new RegExp('outcome=' + outcome + '$'), name);
  }
  for (const [name, report] of Object.entries({before, after, managed, gateway, crash, reader, uncertain})) {
    console.log(name, report.stdout.trim(), report.stderr.trim());
  }
} finally {
  chrome?.kill();
  await chromeClosed;
  site?.close();
  await rm(tmp, {recursive: true, force: true});
}
