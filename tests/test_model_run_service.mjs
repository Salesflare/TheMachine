// model-run-service.mjs: the same Gateway call `openclaw infer model run --gateway` makes (agent, modelRun, no prompt of
// its own, a one-off session; the admin scope only with a model override, as the CLI), checked requests, several turns
// at once over one process, and an exit when its input closes or it sits idle. The Gateway is stubbed.
import assert from 'node:assert/strict';
import {PassThrough} from 'node:stream';
import {call, failure, request, serve, stamp, text, usage} from '../helpers/model-run-service.mjs';

// Requests: a prompt, an optional provider/model and level; anything else is nothing
assert.equal(request({id: 'a1', prompt: '  '}), null);
assert.equal(request({id: 'a b', prompt: 'Hi'}), null);
assert.equal(request({id: 'a1', prompt: 'Hi', model: 'not a model'}), null);
assert.equal(request({id: 'a1', prompt: 'Hi', thinking: 'very high!'}), null);
assert.equal(request({id: 'a1', prompt: 'x'.repeat(200001)}), null);
assert.deepEqual(request({id: 'a1', prompt: 'Hi', model: 'openai/gpt-5.5', thinking: 'low', timeout_ms: 5}),
  {id: 'a1', prompt: 'Hi', provider: 'openai', model: 'gpt-5.5', thinking: 'low', timeout: 1000});
assert.equal(request({id: 'a1', prompt: 'Hi', timeout_ms: 10 ** 9}).timeout, 300000);

// The call: as the CLI's, a new session each time
const [plain, plainExtra] = call(request({id: 'a1', prompt: 'Hi'}));
assert.equal(plain.agentId, 'main');
assert.match(plain.sessionId, /^model-run-[0-9a-f-]{36}$/);
assert.equal(plain.sessionKey, `agent:main:explicit:${plain.sessionId}`);
assert.equal(plain.message, 'Hi');
assert.equal(plain.modelRun, true);
assert.equal(plain.promptMode, 'none');
assert.equal(plain.cleanupBundleMcpOnRunEnd, true);
assert.equal(plain.provider, undefined);
assert.equal('thinking' in plain, false);
assert.deepEqual(plainExtra, {expectFinal: true, timeoutMs: 60000, progress: false});  // the CLI's own client and scopes
const [picked, pickedExtra] = call(request({id: 'a2', prompt: 'Hi', model: 'openai/gpt-5.5', thinking: 'low'}));
assert.equal(picked.provider, 'openai');
assert.equal(picked.model, 'gpt-5.5');
assert.equal(picked.thinking, 'low');
assert.notEqual(picked.sessionId, plain.sessionId);
assert.deepEqual(pickedExtra, {expectFinal: true, timeoutMs: 60000, progress: false, clientName: 'gateway-client', mode: 'backend', scopes: ['operator.admin']});

// The reply's text, as the CLI joins it: blank texts are '' (the CLI's too), none or a failed run is nothing
assert.equal(text({result: {payloads: [{text: 'One'}, {mediaUrl: 'x'}, {text: 'two '}]}}), 'One\ntwo');
assert.equal(text({result: {payloads: []}}), null);
assert.equal(text({result: {payloads: [{text: '  '}]}}), '');
assert.equal(text({status: 'ok', result: {payloads: [{text: 'Hi'}]}}), 'Hi');
assert.equal(text({status: 'completed', result: {payloads: [{text: 'Hi'}]}}), 'Hi');
assert.equal(text({status: 'error', result: {payloads: [{text: 'Agent failed: secret detail'}]}}), null);  // the CLI fails on it

// What the turn used, as the Gateway counted it: the model that answered and its tokens (no text)
// What was written to the provider's cache was read by the model: it is input
assert.deepEqual(usage({result: {meta: {agentMeta: {provider: 'included', model: 'gpt-6-luna', usage: {input: 3, output: 109, cacheWrite: 2877, total: 2989}}}}}),
  {provider: 'included', model: 'gpt-6-luna', input: 2880, output: 109});
const meta = {sessionId: 'x', provider: 'openai', model: 'gpt-5.5', usage: {input: 1200, output: 80, cacheRead: 9000, total: 10280}};
assert.deepEqual(usage({result: {meta: {agentMeta: meta}}}), {provider: 'openai', model: 'gpt-5.5', input: 1200, output: 80, cached: 9000});
assert.deepEqual(usage({result: {meta: {agentMeta: {usage: {input: 5, output: -1}}}}}), {input: 5});
assert.deepEqual(usage({result: {meta: {agentMeta: {provider: 'openai', usage: {input: '7', output: 1.5}}}}}), {provider: 'openai'});
assert.equal(usage({result: {payloads: [{text: 'Hi'}]}}), null);
assert.equal(usage({result: {meta: {agentMeta: {}}}}), null);
assert.equal(usage(null), null);

// Failures: a timeout, a Gateway it couldn't reach (never sent: the service then asks the CLI), a connection that
// dropped after the request went or may have (lost: never run again, it may be paid already), the model's own failure
assert.equal(failure(new Error('gateway timeout after 1000ms')), 'timeout');
assert.equal(failure(Object.assign(new Error('gateway timeout after 1000ms'), {requestDispatched: true})), 'timeout');
assert.equal(failure(Object.assign(new Error('connect failed'), {code: 'ECONNREFUSED'})), 'gateway');
assert.equal(failure(Object.assign(new Error('gateway closed (1006)'), {name: 'GatewayTransportError', kind: 'closed', requestDispatched: false}), () => true), 'gateway');
assert.equal(failure(Object.assign(new Error('gateway closed (1006)'), {name: 'GatewayTransportError', kind: 'closed', requestDispatched: true}), () => true), 'lost');
assert.equal(failure(Object.assign(new Error('closed'), {name: 'GatewayTransportError'}), () => true), 'lost');  // not known whether it went
assert.equal(failure(new Error('gateway closed (1006): abnormal closure')), 'lost');
assert.equal(failure(Object.assign(new Error('socket hang up'), {code: 'ECONNRESET'})), 'lost');
assert.equal(failure(Object.assign(new Error('Cannot find module ./call-x.mjs'), {code: 'ERR_MODULE_NOT_FOUND'})), 'stale');
assert.equal(failure(new Error('All models failed: 500 provider error')), 'unavailable');
// A thinking level the model doesn't take: the Gateway refuses it every time it is asked
assert.equal(failure(Object.assign(new Error('Thinking level "low" is not supported for included/gpt-6-luna. Use one of: off, ultra.'), {requestDispatched: true})), 'refused');

// One process, several turns at once, each answered by its id; a failure or timeout is said, never its text
const input = new PassThrough(), output = new PassThrough();
const calls = [];
let exited = null;
const runtime = async () => ({callGatewayFromCli: async (method, opts, params, extra) => {
  calls.push([method, opts, params, extra]);
  if (params.message === 'slow') await new Promise(done => setTimeout(done, 50));
  if (params.message === 'closed') throw Object.assign(new Error('gateway closed (1006) secret detail'), {requestDispatched: true});
  if (params.message === 'refused') throw Object.assign(new Error('gateway closed (1006) secret detail'), {requestDispatched: false});
  if (params.message === 'hang') return await new Promise((_, fail) => extra.signal.addEventListener('abort', () => fail(new Error('This operation was aborted'))));
  if (params.message === 'fail') throw new Error('All models failed: secret detail');
  if (params.message === 'late') throw new Error('gateway timeout after 1000ms');
  if (params.message === 'error') return {status: 'error', result: {payloads: [{text: 'secret detail'}]}};
  if (params.message === 'counted') return {result: {payloads: [{text: 'Said: counted'}], meta: {agentMeta: {provider: 'openai', model: 'gpt-5.5', usage: {input: 40, output: 3}}}}};
  return {result: {payloads: [{text: 'Said: ' + params.message}]}};
}});
const lines = [];
output.on('data', chunk => lines.push(...chunk.toString().split('\n').filter(Boolean).map(l => JSON.parse(l))));
await serve({runtime, input, output, exit: code => { exited = code; }, idleMs: 60000, now: () => 'same'});
for (const [id, prompt] of [['s1', 'slow'], ['s2', 'quick'], ['s3', 'fail'], ['s4', 'late'], ['s6', 'closed'], ['s7', 'error'], ['s8', 'refused'], ['s9', 'counted']]) input.write(JSON.stringify({id, prompt}) + '\n');
input.write('not json\n');
input.write(JSON.stringify({id: 's5', prompt: ''}) + '\n');
await new Promise(done => setTimeout(done, 150));
assert.deepEqual(lines[0], {ready: true});
const answers = lines.slice(1).filter(l => !l.sent);
const by = Object.fromEntries(answers.map(l => [l.id, l]));
assert.deepEqual(by.s1, {id: 's1', ok: true, text: 'Said: slow'});
assert.deepEqual(by.s2, {id: 's2', ok: true, text: 'Said: quick'});
assert.deepEqual(by.s3, {id: 's3', error: 'unavailable'});
assert.deepEqual(by.s4, {id: 's4', error: 'timeout'});
assert.deepEqual(by.s5, {id: 's5', error: 'invalid'});  // not one it takes: the service asks the CLI
assert.deepEqual(by.s6, {id: 's6', error: 'lost'});  // it went: the service never runs it again
assert.deepEqual(by.s7, {id: 's7', error: 'unavailable'});
assert.deepEqual(by.s8, {id: 's8', error: 'gateway'});  // it never went: the service asks the CLI
assert.deepEqual(by.s9, {id: 's9', ok: true, text: 'Said: counted', usage: {provider: 'openai', model: 'gpt-5.5', input: 40, output: 3}});
assert.ok(answers.findIndex(l => l.id === 's2') < answers.findIndex(l => l.id === 's1'), 'a quick turn does not wait for a slow one');
// Each turn says it is going to the Gateway before it does, and its answer comes after; a refused request says nothing
const sent = lines.filter(l => l.sent).map(l => l.id);
assert.deepEqual(sent.toSorted(), ['s1', 's2', 's3', 's4', 's6', 's7', 's8', 's9']);
for (const id of sent) assert.ok(lines.findIndex(l => l.id === id && l.sent) < lines.findIndex(l => l.id === id && !l.sent), id);
assert.equal(calls.length, 8);
assert.ok(calls.every(([method, opts]) => method === 'agent' && opts.json === true));
assert.ok(calls.every(([, , , extra]) => extra.signal instanceof AbortSignal));
// A turn the service gave up on is stopped alone: it says so, and the others go on
input.write(JSON.stringify({id: 'h1', prompt: 'hang'}) + '\n');
input.write(JSON.stringify({id: 'h2', prompt: 'slow'}) + '\n');
await new Promise(done => setTimeout(done, 10));
input.write(JSON.stringify({cancel: 'h1'}) + '\n');
input.write(JSON.stringify({cancel: 'nobody'}) + '\n');
await new Promise(done => setTimeout(done, 100));
assert.deepEqual(lines.filter(l => !l.sent && l.id?.startsWith('h')), [{id: 'h1', error: 'cancelled'}, {id: 'h2', ok: true, text: 'Said: slow'}]);
assert.equal(exited, null);
input.end();
await new Promise(done => setTimeout(done, 20));
assert.equal(exited, 0, 'it exits when the service closes its input');

// Input closed while a turn runs: that turn still gets its answer, then it exits
{
  const inp = new PassThrough(), out = new PassThrough(), got = [];
  let exit = null;
  out.on('data', chunk => got.push(...chunk.toString().split('\n').filter(Boolean).map(l => JSON.parse(l))));
  await serve({runtime, input: inp, output: out, exit: code => { exit = code; }, idleMs: 60000, now: () => 'same'});
  inp.write(JSON.stringify({id: 'r1', prompt: 'slow'}) + '\n');
  await new Promise(done => setTimeout(done, 10));
  inp.end();
  await new Promise(done => setTimeout(done, 10));
  assert.equal(exit, null, 'not before its turn is answered');
  await new Promise(done => setTimeout(done, 80));
  assert.deepEqual(got.at(-1), {id: 'r1', ok: true, text: 'Said: slow'});
  assert.equal(exit, 0);
}

// OpenClaw updated or re-set since it loaded: no Gateway call, 'stale' (the service asks the CLI and starts a fresh
// one), and it exits once its turns are done
{
  const inp = new PassThrough(), out = new PassThrough(), got = [];
  let exit = null, version = 'one';
  const before = calls.length;
  out.on('data', chunk => got.push(...chunk.toString().split('\n').filter(Boolean).map(l => JSON.parse(l))));
  await serve({runtime, input: inp, output: out, exit: code => { exit = code; }, idleMs: 60000, now: () => version});
  inp.write(JSON.stringify({id: 'v1', prompt: 'quick'}) + '\n');
  await new Promise(done => setTimeout(done, 20));
  version = 'two';
  inp.write(JSON.stringify({id: 'v2', prompt: 'quick'}) + '\n');
  await new Promise(done => setTimeout(done, 20));
  assert.deepEqual(got.slice(1).filter(l => !l.sent), [{id: 'v1', ok: true, text: 'Said: quick'}, {id: 'v2', error: 'stale'}]);
  assert.equal(calls.length, before + 1);
  assert.equal(exit, 0);
}

// What makes it stale: OpenClaw's package.json and openclaw.json, by change time
{
  const {mkdtempSync, writeFileSync, utimesSync} = await import('node:fs');
  const {tmpdir} = await import('node:os');
  const {join} = await import('node:path');
  const dir = mkdtempSync(join(tmpdir(), 'mrs-'));
  const file = join(dir, 'openclaw.json');
  writeFileSync(file, '{}');
  const first = stamp([file, join(dir, 'missing')]);
  utimesSync(file, new Date(), new Date(Date.now() + 5000));
  assert.notEqual(stamp([file, join(dir, 'missing')]), first);
  assert.ok(first.endsWith('|'), 'a missing file counts as empty');
}

// An output that takes its time (a pipe on macOS is asynchronous): it exits only once its last answer is written
{
  const {Writable} = await import('node:stream');
  const inp = new PassThrough(), written = [];
  let exit = null;
  const slowOut = new Writable({write(chunk, encoding, finish) { setTimeout(() => { written.push(chunk.toString()); finish(); }, 30); }});
  await serve({runtime, input: inp, output: slowOut, exit: code => { exit = code; }, idleMs: 60000, now: () => 'same'});
  inp.write(JSON.stringify({id: 'w1', prompt: 'quick'}) + '\n');
  await new Promise(done => setTimeout(done, 5));
  inp.end();
  await new Promise(done => setTimeout(done, 10));
  assert.equal(exit, null, 'not while its answer is still on the way');
  await new Promise(done => setTimeout(done, 200));
  assert.equal(exit, 0);
  assert.ok(written.join('').includes('"id":"w1","ok":true'), 'its last answer reached the service');
}

// Idle: it exits on its own
let idleExit = null;
await serve({runtime, input: new PassThrough(), output: new PassThrough(), exit: code => { idleExit = code; }, idleMs: 20});
await new Promise(done => setTimeout(done, 60));
assert.equal(idleExit, 0);
console.log('model-run-service ok');
