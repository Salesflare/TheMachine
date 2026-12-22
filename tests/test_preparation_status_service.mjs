// preparation-status-service.mjs: status checks answered from one process with the runner's own handle(), several at
// once, each by its id, and a Do it's start; anything else, and every request once it is on its way out (too old, too big, OpenClaw
// updated), goes back to the program; it exits when its input closes, when idle, or once retired and nothing is in
// flight, saying bye first. The Gateway is stubbed.
import assert from 'node:assert/strict';
import {mkdtempSync, writeFileSync, rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {PassThrough} from 'node:stream';
import {installed, serve} from '../helpers/preparation-status-service.mjs';
import {handle} from '../helpers/preparation-run.mjs';

const id = n => String(n).repeat(32);
const wait = ms => new Promise(done => setTimeout(done, ms));

function harness({runs = {}, ...options} = {}) {
  const input = new PassThrough(), output = new PassThrough(), lines = [], calls = [];
  let exited = null;
  output.on('data', chunk => lines.push(...chunk.toString().split('\n').filter(Boolean).map(l => JSON.parse(l))));
  const runtime = async () => ({callGatewayFromCli: async (method, opts, params, scope) => {
    calls.push([method, params]);
    const run = runs[params.runId];
    if (run === 'slow') { await wait(60); return {status: 'ok', endedAt: 1}; }
    if (run === 'offline') throw new Error('connect ECONNREFUSED 127.0.0.1:18789');
    return run ?? {status: 'timeout'};
  }});
  const send = (rid, request) => input.write(JSON.stringify({id: rid, request}) + '\n');
  const by = () => Object.fromEntries(lines.filter(l => l.id).map(l => [l.id, l]));
  const started = serve({runtime, input, output, exit: code => { exited = code; }, idleMs: 60000, ...options});
  return {input, lines, calls, send, by, started, exited: () => exited};
}

// Each check gets exactly what the program's handle() gives for it, by its own id, a quick one before a slow one
{
  const runs = {[id(1)]: 'slow', [id(2)]: {status: 'ok', endedAt: 1}, [id(3)]: {status: 'error', endedAt: 1, error: 'CLI backend returned an empty response.'},
                [id(4)]: {status: 'timeout', endedAt: 1}, [id(5)]: 'offline'};
  const h = harness({runs});
  await h.started;
  assert.deepEqual(h.lines[0], {ready: true});
  const requests = {a: {action: 'status', kind: 'review', job_id: id(1)}, b: {action: 'status', job_id: id(2)},
    c: {action: 'status', kind: 'review', job_id: id(3)}, d: {action: 'status', kind: 'profile', job_id: id(4)},
    e: {action: 'status', job_id: id(5)}, f: {action: 'status', kind: 'review', job_id: id(6)}};
  for (const [rid, request] of Object.entries(requests)) h.send(rid, request);
  await wait(150);
  const got = h.by();
  for (const [rid, request] of Object.entries(requests)) {
    const direct = JSON.parse(JSON.stringify(await handle(request, async (method, opts, params) => {
      const run = runs[params.runId];
      if (run === 'slow') return {status: 'ok', endedAt: 1};
      if (run === 'offline') throw new Error('connect ECONNREFUSED 127.0.0.1:18789');
      return run ?? {status: 'timeout'};
    })));
    assert.deepEqual(got[rid], {id: rid, receipt: direct}, rid);
  }
  assert.equal(got.b.receipt.status, 'ok');
  assert.deepEqual(got.c.receipt, {run_id: id(3), status: 'error', error: 'runtime_error', error_phase: 'runtime', silent_end: true});  // a Claude sign-in's silent end
  assert.equal(got.d.receipt.status, 'timed_out');
  assert.deepEqual(got.e.receipt, {run_id: id(5), status: 'unavailable', reason: 'offline'});
  assert.equal(got.f.receipt.status, 'pending');
  const order = h.lines.map(l => l.id);
  assert.ok(order.indexOf('b') < order.indexOf('a'), 'a quick check does not wait for a slow one');
  // A review that ended is released, as by the program; a preparation's session (a to-do's chat) is not
  const released = h.calls.filter(([method]) => method === 'sessions.abort').map(([, params]) => params.key);
  assert.deepEqual(released.sort(), ['agent:main:assistant-review-profile-' + id(4), 'agent:main:assistant-review-signals-' + id(1),
    'agent:main:assistant-review-signals-' + id(3)]);
  h.input.end();
  await wait(10);
  assert.equal(h.exited(), 0, 'it exits when the service closes its input');
}

// Stops, other kinds' starts and a start with images go back to the program; an invalid check fails as the program's non-zero exit; garbage is ignored
{
  const h = harness();
  await h.started;
  h.send('s0', {action: 'start', kind: 'routine', job_id: id(1), message: 'hi'});
  h.send('s1', {action: 'start', job_id: id(1), message: 'hi', attachments: [{type: 'image'}]});
  h.send('s2', {action: 'stop', job_id: id(1)});
  h.send('s3', {action: 'status', kind: 'other', job_id: id(1)});
  h.send('s4', {action: 'status', job_id: 'not-an-id'});
  h.input.write('not json\n');
  h.input.write(JSON.stringify({id: 'has space', request: {action: 'status', job_id: id(1)}}) + '\n');
  await wait(30);
  assert.deepEqual(h.by(), {s0: {id: 's0', program: true}, s1: {id: 's1', program: true}, s2: {id: 's2', program: true}, s3: {id: 's3', failed: true}, s4: {id: 's4', failed: true}});
  assert.equal(h.calls.length, 0, 'nothing reached the Gateway');
  h.input.end();
}

// Too old: what is in flight finishes, everything after goes back to the program, then it exits
{
  let now = 0;
  const h = harness({runs: {[id(1)]: 'slow'}, clock: () => now, maxAgeMs: 1000});
  await h.started;
  h.send('a', {action: 'status', job_id: id(1)});
  await wait(5);
  now = 2000;
  h.send('b', {action: 'status', job_id: id(2)});
  await wait(20);
  assert.deepEqual(h.by().b, {id: 'b', program: true});
  assert.equal(h.exited(), null, 'not while a check is in flight');
  await wait(100);
  assert.equal(h.by().a.receipt.status, 'ok');
  assert.equal(h.exited(), 0);
}

// OpenClaw updated under it (its package.json replaced): retired the same way
{
  const root = mkdtempSync(join(tmpdir(), 'status-service-'));
  try {
    writeFileSync(join(root, 'package.json'), '{"version":"1"}');
    const first = installed(root);
    assert.ok(first);
    let version = first;
    const h = harness({version: () => version});
    await h.started;
    h.send('a', {action: 'status', job_id: id(1)});
    await wait(10);
    assert.equal(h.by().a.receipt.status, 'pending');
    rmSync(join(root, 'package.json'));
    writeFileSync(join(root, 'package.json'), '{"version":"2"}');
    version = installed(root);
    assert.notEqual(version, first);
    h.send('b', {action: 'status', job_id: id(1)});
    await wait(10);
    assert.deepEqual(h.by().b, {id: 'b', program: true});
    assert.equal(h.exited(), 0);
    assert.equal(installed(join(root, 'missing')), null);
  } finally { rmSync(root, {recursive: true, force: true}); }
}

// Over its memory cap: retired the same way, after what is in flight; the cap is never below its own start plus 50 MB
{
  const MB = 1024 * 1024;
  let rss = 150 * MB;
  const h = harness({runs: {[id(1)]: 'slow'}, rss: () => rss, maxRss: 250 * MB});
  await h.started;
  h.send('a', {action: 'status', job_id: id(1)});
  await wait(5);
  rss = 260 * MB;
  h.send('b', {action: 'status', job_id: id(2)});
  await wait(20);
  assert.deepEqual(h.by().b, {id: 'b', program: true});
  assert.equal(h.exited(), null, 'not while a check is in flight');
  await wait(100);
  assert.equal(h.by().a.receipt.status, 'ok');
  assert.equal(h.exited(), 0);
  rss = 240 * MB;  // a start already near the cap: it gets 50 MB of room, so it doesn't retire on every check
  const big = harness({rss: () => rss, maxRss: 250 * MB});
  await big.started;
  rss = 285 * MB;
  big.send('c', {action: 'status', job_id: id(1)});
  await wait(10);
  assert.equal(big.by().c.receipt.status, 'pending');
  rss = 295 * MB;
  big.send('d', {action: 'status', job_id: id(1)});
  await wait(10);
  assert.deepEqual(big.by().d, {id: 'd', program: true});
}

// Idle: it exits on its own, and every planned exit says bye first, so the service doesn't count it as a failure
{
  const h = harness({idleMs: 20});
  await h.started;
  await wait(60);
  assert.equal(h.exited(), 0);
  assert.deepEqual(h.lines.at(-1), {bye: true});
  const closed = harness();
  await closed.started;
  closed.input.end();
  await wait(10);
  assert.deepEqual(closed.lines.at(-1), {bye: true});
}
console.log('preparation-status-service ok');
