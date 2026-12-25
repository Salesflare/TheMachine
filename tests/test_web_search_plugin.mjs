// One web search on a ChatGPT sign-in (openclaw-plugin/web-search.ts): the hosted search goes into that one request only.
import './test-env.mjs';
import assert from 'node:assert/strict';
import {createHmac} from 'node:crypto';
import {mkdtemp, readFile, readdir, writeFile, rm} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join} from 'node:path';

const folder = await mkdtemp(join(tmpdir(), 'web-search-test-'));
const config = join(folder, 'config.json');
process.env.ASSISTANT_CONFIG = config;
try {
  const {METHOD, searchBody, webSearch, registerWebSearch} = await import('../openclaw-plugin/web-search.ts');
  const cfg = {agents: {}};
  const api = {runtime: {config: {current: () => cfg}}};
  const calls = [];
  let reply = {stopReason: 'stop', content: [{type: 'thinking', thinking: 'x'}, {type: 'text', text: '{"results":'}, {type: 'text', text: '[]}'}]};
  let prepared = {model: {api: 'openai-chatgpt-responses'}, auth: {mode: 'oauth'}};
  const sdk = async () => ({
    prepareSimpleCompletionModelForAgent: async params => { calls.push(['prepare', params]); return prepared; },
    completeWithPreparedSimpleCompletionModel: async params => { calls.push(['complete', params]); return reply; },
  });
  // The app's key in its data folder (machine/signin_search._key), signing each call as the app does
  const database = join(folder, 'events.sqlite'), key = 'k'.repeat(64);
  await writeFile(join(folder, 'web-search.key'), key);
  // each call its own second, counting back from the start, as no two of the app's are the same: a repeat is refused
  const start = Math.floor(Date.now() / 1000);
  let signedCalls = 0;
  const sign = (params, at = start - signedCalls++, secret = key) =>
    ({...params, at, mac: createHmac('sha256', secret).update(`${at}\n${params.model || ''}\n${params.prompt}`).digest('hex')});
  // the same vector as tests/test_signin_search.py: what the app signs is what this checks
  assert.equal(sign({prompt: 'Search once.', model: 'openai/gpt-6.1-sol'}, 1700000000).mac, 'b7056e14985513661bcfcd978a73fe38a549641424418a7608eb496c0d9a857d');
  let lookups = true;
  const asked = [];
  const app = async (action, args) => { asked.push([action, args]); return {people: {on: lookups}}; };
  const search = params => webSearch(api, sign(params), sdk, app);
  const setConfig = extra => writeFile(config, JSON.stringify({database, ...extra}));

  // Off when the owner's config says false, or can't be read: nothing is even prepared.
  assert.deepEqual(await search({prompt: 'x'}), {ok: false, reason: 'off'});
  for (const off of [JSON.stringify({database, meeting_prep_signin_search: false}), 'null', '{']) {
    await writeFile(config, off);
    assert.deepEqual(await search({prompt: 'x'}), {ok: false, reason: 'off'});
  }
  assert.equal(calls.length, 0);
  // On by default: a config without the key (an owner who never touched it) searches.
  await setConfig({});
  for (const prompt of ['', '  ', 'x'.repeat(2001), 5, undefined]) assert.equal((await search({prompt})).reason, 'invalid');
  assert.deepEqual(await search({prompt: 'Search once.'}), {ok: true, text: '{"results":[]}'});
  assert.deepEqual(asked, [['enrich', {}]]);  // Look up work contacts, as the app decides it (enrichment.people_on)

  // Only the app's own call: any other Gateway client (a turn's shell with `openclaw gateway call`) is refused before
  // anything is prepared, whatever it sends: no signature, another key, an old or a reused one, a changed prompt.
  calls.length = 0;
  const now = Math.floor(Date.now() / 1000), good = sign({prompt: 'Search twice.'}, now);
  for (const params of [{prompt: 'Search once.'}, sign({prompt: 'x'}, now, 'z'.repeat(64)), sign({prompt: 'x'}, now - 600),
    {...good, prompt: 'Something else.'}, {...good, mac: 'nothex'}, {...good, at: 'soon'}]) {
    assert.deepEqual(await webSearch(api, params, sdk, app), {ok: false, reason: 'unsigned'});
  }
  assert.equal((await webSearch(api, good, sdk, app)).ok, true);
  assert.deepEqual(await webSearch(api, good, sdk, app), {ok: false, reason: 'unsigned'});  // once only
  await rm(join(folder, 'web-search.key'));
  assert.deepEqual(await search({prompt: 'x'}), {ok: false, reason: 'unsigned'});  // no key: nothing is the app's
  await writeFile(join(folder, 'web-search.key'), key);
  assert.equal(calls.length, 2);  // the one good call
  // Look up work contacts off, or the app can't say: no search
  lookups = false;
  assert.deepEqual(await search({prompt: 'off 1'}), {ok: false, reason: 'off'});
  assert.deepEqual(await webSearch(api, sign({prompt: 'off 2'}), sdk, async () => { throw new Error('down'); }), {ok: false, reason: 'off'});
  assert.deepEqual(await webSearch(api, sign({prompt: 'off 3'}), sdk), {ok: false, reason: 'off'});  // no way to ask the app
  assert.equal(calls.length, 2);
  lookups = true;
  calls.length = 0;
  await setConfig({meeting_prep_signin_search: true});

  // One request: the prompt alone, one tool, no session; the model asked for, or the main one.
  assert.deepEqual(await search({prompt: 'Search once.', model: 'openai/gpt-6.1-sol'}), {ok: true, text: '{"results":[]}'});
  assert.equal(calls.length, 2);
  assert.equal(calls[0][1].modelRef, 'openai/gpt-6.1-sol');
  const {context, options, cfg: passed} = calls[1][1];
  assert.equal(passed, cfg);  // never a changed copy: the setting for hosted search stays as it is
  assert.deepEqual(Object.keys(context), ['messages']);
  assert.deepEqual(context.messages.map(m => [m.role, m.content]), [['user', 'Search once.']]);
  const body = options.onPayload({model: 'm', input: [], tools: [{type: 'function', name: 'exec'}], tool_choice: 'auto'});
  assert.deepEqual(body.tools, [{type: 'web_search', external_web_access: false, search_context_size: 'low'}]);
  assert.equal(body.tool_choice, 'required');
  await search({prompt: 'Search once.', model: 'evil/../x'});
  assert.ok(!('modelRef' in calls[2][1]));

  // Only a ChatGPT sign-in, and no answer is no result.
  for (const apiName of ['openai-responses', 'azure-openai-responses', 'anthropic-messages', undefined]) {
    prepared = {model: {api: apiName}, auth: {}};
    calls.length = 0;
    assert.deepEqual(await search({prompt: 'x'}), {ok: false, reason: 'sign-in'});
    assert.equal(calls.length, 1);
  }
  prepared = {error: 'no model'};
  assert.equal((await search({prompt: 'x'})).reason, 'model');
  prepared = {model: {api: 'openai-chatgpt-responses'}, auth: {}};
  reply = {stopReason: 'error', content: [{type: 'text', text: 'half'}]};
  assert.equal((await search({prompt: 'x'})).reason, 'failed');
  reply = {stopReason: 'stop', content: []};
  assert.equal((await search({prompt: 'x'})).reason, 'empty');
  assert.deepEqual(await webSearch(api, sign({prompt: 'x'}), async () => { throw new Error('secret detail'); }, app), {ok: false, reason: 'failed'});

  // A turn can read the key (same account, no sandbox), so what it can spend is bounded on disk: a signature is taken
  // once also across a Gateway restart, and at most PER_DAY searches a day go out, whoever asks.
  reply = {stopReason: 'stop', content: [{type: 'text', text: '{"results":[]}'}]};
  const taken = sign({prompt: 'before the restart'});
  assert.equal((await webSearch(api, taken, sdk, app)).ok, true);
  const restarted = await import('../openclaw-plugin/web-search.ts?restarted');
  assert.deepEqual(await restarted.webSearch(api, taken, sdk, app), {ok: false, reason: 'unsigned'});
  // The file gone or garbled after this Gateway wrote it: the day counts as full
  const state = join(folder, 'web-search-state.json');
  await rm(state);
  assert.deepEqual(await webSearch(api, sign({prompt: 'after it went'}), sdk, app), {ok: false, reason: 'limit'});
  await writeFile(state, '{garbled');
  assert.deepEqual(await webSearch(api, sign({prompt: 'after it broke'}), sdk, app), {ok: false, reason: 'limit'});

  // A Gateway that wrote nothing yet counts from the file: PER_DAY a day, then none
  await rm(state);
  const gateway = await import('../openclaw-plugin/web-search.ts?fresh');
  const day = Date.UTC(2026, 10, 30, 12), atDay = (n, when = day) => sign({prompt: `search ${n}`}, Math.floor(when / 1000));
  calls.length = 0;
  for (let n = 0; n < gateway.PER_DAY; n++) assert.equal((await gateway.webSearch(api, atDay(n), sdk, app, day)).ok, true, `search ${n}`);
  const used = atDay('used');
  assert.deepEqual(await gateway.webSearch(api, used, sdk, app, day), {ok: false, reason: 'limit'});
  assert.deepEqual(await webSearch(api, atDay('elsewhere'), sdk, app, day), {ok: false, reason: 'limit'});  // kept on disk
  assert.equal(calls.length, 2 * gateway.PER_DAY);  // nothing prepared past the cap
  // The file alone written back lower (no count, no signatures): the memory's higher count and its signatures hold
  await writeFile(state, JSON.stringify({day: '2026-11-30', count: 0, used: {}}));
  assert.deepEqual(await gateway.webSearch(api, atDay('lowered'), sdk, app, day), {ok: false, reason: 'limit'});
  const next = day + 24 * 3600 * 1000, tomorrow = atDay('next day', next);
  assert.equal((await gateway.webSearch(api, tomorrow, sdk, app, next)).ok, true);
  await writeFile(state, JSON.stringify({day: '2026-12-01', count: 0, used: {}}));
  assert.deepEqual(await gateway.webSearch(api, tomorrow, sdk, app, next), {ok: false, reason: 'unsigned'});  // taken, in memory
  assert.equal(gateway.PER_DAY, 24);

  // Only the Gateway's own operator clients, no agent tool; an older Gateway goes without.
  const methods = [];
  registerWebSearch({...api, registerGatewayMethod: (...args) => methods.push(args)});
  assert.equal(methods.length, 1);
  assert.equal(methods[0][0], METHOD);
  assert.deepEqual(methods[0][2], {scope: 'operator.write'});
  registerWebSearch({});

  // It can't leak into another turn: nothing else of ours puts the hosted search into a request, and nothing turns on
  // OpenClaw's setting that adds it to every turn (a review, a routine, the profile, a preparation, a chat).
  const root = new URL('..', import.meta.url);
  const sources = async (path, ends) => (await readdir(new URL(path, root), {recursive: true, withFileTypes: true}))
    .filter(f => f.isFile() && ends.some(e => f.name.endsWith(e)) && !/node_modules|__pycache__/.test(f.parentPath)).map(f => join(f.parentPath, f.name));
  const files = [...await sources('openclaw-plugin', ['.ts']), ...await sources('machine', ['.py', '.mjs']),
    ...(await readdir(root)).filter(n => /\.(py|mjs)$/.test(n)).map(n => new URL(n, root).pathname)];
  for (const file of files) {
    const text = await readFile(file, 'utf8');
    if (!file.endsWith('openclaw-plugin/web-search.ts')) {
      // our own ChatGPT sign-in has it too, for a turn that asks for it (search=True): only the look on the web, and the trial of an AI
      assert.ok(!/external_web_access|type['"]?\s*:\s*['"]web_search/.test(text) || file.endsWith('machine/chatgpt_plan.py'), `${file} puts the hosted search into a request`);
      assert.ok(!/\bsearch=True/.test(text) || /machine\/(signin_search|engine\/trial)\.py$/.test(file), `${file} asks for the hosted search`);
      assert.ok(!/openaiCodex['"]?\]?\s*[:=]/.test(text), `${file} sets OpenClaw's hosted search`);
    }
    if (!/openclaw-plugin\/(web-search|index)\.ts$/.test(file)) assert.ok(!/webSearch\(api|searchBody|['"]assistant\.web_search['"]/.test(text) || file.endsWith('machine/signin_search.py'), `${file} uses the search`);
  }
  assert.equal(searchBody({a: 1}).a, 1);
  console.log('ok');
} finally { await rm(folder, {recursive: true, force: true}); }
