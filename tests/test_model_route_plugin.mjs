// One model call for our own engine on the ChatGPT sign-in OpenClaw keeps (openclaw-plugin/route/model-route.ts), against made-up helpers.
// With a real OpenClaw and a made-up OpenAI: tests/test_engine_through_openclaw.py.
import './test-env.mjs';
import assert from 'node:assert/strict';
import {EventEmitter} from 'node:events';
import {mkdtemp, readFile, rm, writeFile} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join} from 'node:path';

const folder = await mkdtemp(join(tmpdir(), 'model-route-test-'));
const config = join(folder, 'config.json');
process.env.ASSISTANT_CONFIG = config;
try {
  const {PATH, ours, split, filled, failure, item, modelRoute, registerModelRoute, switchedOn} = await import('../openclaw-plugin/route/model-route.ts');
  // As machine/feature_flags.py ours_by_default (tests/test_own_engine_default.py)
  const here = {database: '/x/events.sqlite', own_loop_first: true};
  assert.equal(switchedOn(here), true);
  for (const more of [{own_loop: true}, {own_loop: false}, {manage_url: 'https://x.example'}, {own_loop_through_openclaw: false}, {database: ''}])
    assert.equal(switchedOn({...here, ...more}), false, JSON.stringify(more));
  assert.equal(switchedOn({...here, own_loop_first: false}), (await readFile(new URL('../openclaw-plugin/route/model-route.ts', import.meta.url), 'utf8')).includes('const EVERYONE = true;'));
  assert.equal(switchedOn({own_loop: true, own_loop_through_openclaw: true}), true);
  assert.equal(switchedOn(null), false);
  const key = 'k'.repeat(64), database = join(folder, 'events.sqlite');
  const setConfig = extra => writeFile(config, JSON.stringify({database, ...extra}));
  await writeFile(join(folder, 'model-route.key'), key + '\n');

  const api = {runtime: {config: {current: () => ({agents: {}})}}};
  const heads = {authorization: 'Bearer ' + key};
  const request = (method, body, headers = heads, remoteAddress = '127.0.0.1') =>
    ({method, headers, socket: {remoteAddress}, async *[Symbol.asyncIterator]() { if (body !== undefined) yield Buffer.from(typeof body === 'string' ? body : JSON.stringify(body)); }});
  const response = () => Object.assign(new EventEmitter(), {headersSent: false, text: '',
    writeHead(status, given) { this.status = status; this.heads = given; this.headersSent = true; }, write(part) { this.text += part; }, end(part = '') { this.text += part; this.ended = true; }});
  let events = [], prepared = {model: {id: 'm'}, auth: {apiKey: 'token-of-openclaw'}}, asked = [];
  const sdk = async () => ({prepare: async params => { asked.push(params); return prepared; },
    stream: async function* (model, context, options) { asked.push({model, context, options}); for (const event of events) { if (event instanceof Error) throw event; yield event; } }});
  const call = async (req, use = sdk) => { const res = response(); asked = []; await modelRoute(api, req, res, use); return res; };
  const said = res => res.text.split('\n').filter(line => line.startsWith('data: ')).map(line => JSON.parse(line.slice(6)));
  const ASK = {model: 'gpt-6.1-sol', stream: true, store: false, prompt_cache_key: 'cache-1', reasoning: {effort: 'high', summary: 'auto'}, include: ['reasoning.encrypted_content'],
    tools: [{type: 'function', name: 'look', parameters: {}}],
    input: [{type: 'message', role: 'developer', content: [{type: 'input_text', text: 'Be short.'}]}, {type: 'message', role: 'user', content: [{type: 'input_text', text: 'Hi'}]}]};

  // Off, or not the app: nothing is there, whoever asks. Nothing is prepared and no token is asked for.
  for (const extra of [{own_loop: false}, {own_loop_through_openclaw: false}, {own_loop_through_openclaw: 'true'}]) {
    await setConfig(extra);
    const res = await call(request('POST', ASK));
    assert.deepEqual([res.status, asked.length], [404, 0]);
  }
  await setConfig({own_loop_through_openclaw: true});
  for (const req of [request('GET', undefined, {}), request('GET', undefined, {authorization: 'Bearer ' + 'x'.repeat(64)}), request('GET', undefined, {...heads, origin: 'https://example.com'}),
    request('GET', undefined, {...heads, 'x-forwarded-for': '1.2.3.4'}), request('GET', undefined, {...heads, 'x-real-ip': '1.2.3.4'}), request('GET', undefined, {...heads, forwarded: 'for=1.2.3.4'}),
    request('GET', undefined, heads, '10.0.0.5')]) assert.equal((await call(req)).status, 404);
  assert.equal(ours(request('GET'), {database: join(folder, 'none', 'events.sqlite')}), false);  // no key made yet

  // Whether this OpenClaw can do it
  assert.deepEqual([(await call(request('GET'))).status, asked.length], [200, 0]);
  assert.equal((await call(request('GET'), async () => null)).status, 501);
  for (const body of [undefined, 'not json', {}, {model: ''}]) assert.equal((await call(request('POST', body))).status, 400);

  // An answer, as the engine reads any Responses address: words as they come, whole items, tokens
  const thought = {type: 'reasoning', id: 'rs_1', encrypted_content: 'x', summary: []};
  events = [{type: 'text_delta', delta: 'He'}, {type: 'done', message: {stopReason: 'toolUse', usage: {input: 10, cacheRead: 90, cacheWrite: 0, output: 5}, content: [
    {type: 'thinking', thinkingSignature: JSON.stringify(thought)}, {type: 'text', text: 'Hello', textSignature: JSON.stringify({phase: 'commentary'})},
    {type: 'toolCall', id: 'call_1|fc_1', name: 'look', arguments: {a: 1}}]}}];
  let res = await call(request('POST', ASK));
  assert.equal(res.status, 200);
  assert.deepEqual(said(res).map(event => event.type), ['response.output_text.delta', 'response.output_item.done', 'response.output_item.done', 'response.output_item.done', 'response.completed']);
  assert.deepEqual(said(res)[1].item, thought);
  assert.deepEqual([said(res)[2].item.phase, said(res)[2].item.content[0].text], ['commentary', 'Hello']);
  assert.deepEqual(said(res)[3].item, {type: 'function_call', call_id: 'call_1', name: 'look', arguments: '{"a":1}'});
  assert.deepEqual(said(res)[4].response.usage, {input_tokens: 100, input_tokens_details: {cached_tokens: 90, cache_write_tokens: 0}, output_tokens: 5});
  assert.ok(!res.text.includes('token-of-openclaw'));
  assert.equal(asked[0].modelRef, 'openai/gpt-6.1-sol');
  assert.equal('signal' in asked[0], false);  // OpenClaw keeps what this is given, and a signal would keep the whole request with it
  assert.deepEqual([asked[1].context.systemPrompt, asked[1].options.sessionId, asked[1].options.reasoning, asked[1].options.apiKey], ['Be short.', 'cache-1', 'high', 'token-of-openclaw']);
  // What goes out: ours word for word, in OpenClaw's own request
  const sent = asked[1].options.onPayload({model: 'm', store: false, stream: true, input: [{role: 'developer', content: 'Be short.'}, {role: 'user', content: '.'}], text: {verbosity: 'low'}, reasoning: {effort: 'high'}});
  assert.deepEqual(sent.input, [{role: 'developer', content: 'Be short.'}, ASK.input[1]]);
  assert.deepEqual([sent.tools, sent.include, sent.reasoning, sent.text, sent.store], [ASK.tools, ASK.include, {effort: 'high', summary: 'auto'}, {verbosity: 'low'}, false]);
  assert.deepEqual(filled({instructions: 'Be short.', input: [{role: 'user', content: '.'}]}, ASK).input, [ASK.input[1]]);  // where they are a field of their own
  assert.deepEqual(split({instructions: 'A', input: ASK.input}), {instructions: 'A', input: ASK.input});

  events = [{type: 'done', message: {stopReason: 'length', content: []}}];
  assert.deepEqual(said(await call(request('POST', ASK))).at(-1).response, {status: 'incomplete', incomplete_details: {reason: 'max_output_tokens'}});

  // It thinks for a minute before its first word: the engine hears that it is there, and no line of it counts as one
  events = [{type: 'thinking_start'}, {type: 'thinking_delta', delta: 'secret thought'}, {type: 'text_delta', delta: 'Yes'}];
  res = await call(request('POST', ASK));
  assert.deepEqual([res.status, res.text.startsWith(':\n\n:\n\nevent: '), res.text.includes('secret'), said(res).length], [200, true, false, 1]);
  events = [];
  res = await call(request('POST', ASK));
  assert.equal(res.status, 502);
  const began = response(), {onResponse} = asked[1].options;
  onResponse({status: 429, headers: {}});
  assert.equal(began.headersSent, false);

  // What goes wrong: before a word the status it means, so the engine says the same as anywhere; after one, a failed answer
  events = [{type: 'error', error: {errorMessage: '429 {"error":{"type":"usage_limit_reached"}}', retryAfterMs: 90_500}}];
  res = await call(request('POST', ASK));
  assert.deepEqual([res.status, res.heads['Retry-After']], [429, '91']);
  assert.match(res.text, /usage_limit_reached/);
  events = [{type: 'error', error: {errorMessage: 'You have hit your ChatGPT usage limit (free plan). Try again in ~60 min.', errorCode: 'usage_limit_reached', errorBody: '{"status":429}'}}];
  res = await call(request('POST', ASK));
  assert.equal(res.heads['Retry-After'], '3600');  // when it lifts, which OpenClaw says in words only
  const {retry_after} = failure({errorCode: 'usage_limit_reached', errorBody: JSON.stringify({type: 'usage_limit_reached', resets_at: Math.round(Date.now() / 1000) + 5000})}).error;
  assert.ok(Math.abs(retry_after - 5000) < 3, String(retry_after));
  assert.equal(failure({errorMessage: 'Server busy. Try again in ~5 min.'}).error.retry_after, undefined);
  events = [{type: 'text_delta', delta: 'He'}, ...events];
  assert.equal(said(await call(request('POST', ASK))).at(-1).type, 'response.failed');
  events = [{type: 'text_delta', delta: 'He'}, new Error('gone')];
  res = await call(request('POST', ASK));
  assert.deepEqual([res.ended, said(res).length], [true, 1]);  // no end to it: the engine sees that it was cut short
  events = [];
  assert.equal((await call(request('POST', ASK))).status, 502);
  prepared = {error: 'Auth lookup failed for provider "openai": Your sign-in has expired. Please sign in again.'};
  assert.deepEqual([(await call(request('POST', ASK))).status, asked.length], [401, 1]);
  for (const [words, status] of [['503 overloaded', 503], ['OAuth token refresh failed: refresh token already used', 401], ['socket hang up', 502], ['OAuth token refresh failed for openai: fetch failed. Please try again or re-authenticate.', 502],
    ['OAuth token refresh failed for openai: refresh_token_reused (HTTP 400; code=invalid_grant). Please try again or re-authenticate.', 401], ['No API key found', 401], ['Auth lookup failed for provider "openai": No route-compatible authentication source is configured for openai.', 401]])
    assert.equal(failure({errorMessage: words}).status, status, words);

  // The engine stopped listening: the call stops too
  prepared = {model: {id: 'm'}, auth: {}};
  let signal;
  const waits = async () => ({prepare: async () => prepared, stream: async function* (model, context, options) { signal = options.signal; await new Promise(done => signal.addEventListener('abort', done)); }});
  res = response();
  const running = modelRoute(api, request('POST', ASK), res, waits);
  await new Promise(done => setTimeout(done, 20));
  assert.equal(signal.aborted, false);
  res.emit('close');
  await running;
  assert.equal(signal.aborted, true);
  // The answer is out: a connection that closes after it stops nothing, so nothing is left holding on to it
  events = [{type: 'done', message: {stopReason: 'stop', content: []}}];
  res = await call(request('POST', ASK));
  res.writableFinished = true;
  res.emit('close');
  assert.equal(asked[1].options.signal.aborted, false);

  assert.equal(item({type: 'image'}), null);
  const routes = [];
  registerModelRoute({registerHttpRoute: route => routes.push(route)});
  assert.deepEqual(routes.map(({path, auth, match}) => [path, auth, match]), [[PATH, 'plugin', 'exact']]);
  registerModelRoute({});  // an OpenClaw without routes: nothing there, nothing broken
} finally { await rm(folder, {recursive: true, force: true}); }
console.log('model route plugin: ok');
