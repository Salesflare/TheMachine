// Each model call on Included AI says what kind of work it is for (openclaw-plugin/purpose.ts); elsewhere nothing changes.
import assert from 'node:assert/strict';
import {registerPurpose} from '../openclaw-plugin/purpose.ts';

const id = 'abcd'.repeat(8);
const session = kind => `agent:main:assistant-review-${kind}-${id}`;
function plugin(config, answer = async () => ({})) {
  const hooks = {}, providers = [], asked = [];
  registerPurpose({config, on: (name, fn) => { hooks[name] = fn; }, registerProvider: p => providers.push(p)},
    async (action, args) => { asked.push([action, args]); return answer(action, args); });
  return {hooks, provider: providers[0], asked};
}
const included = {models: {providers: {included: {baseUrl: 'https://x.example/ai/v1'}}}};

for (const config of [{}, undefined, {models: {providers: {openai: {}}}}]) {
  const none = plugin(config);
  assert.deepEqual([none.hooks, none.provider], [{}, undefined]);  // without Included AI nothing is registered
}

const word = async (sessionKey, answer) => {
  const {hooks, provider, asked} = plugin(included, answer);
  assert.equal(await hooks.before_model_resolve({}, {sessionKey, sessionId: 's1', runId: id}), undefined);  // decides nothing about the model
  return [provider.resolveTransportTurnState({sessionId: 's1'})?.headers['X-Machine-Purpose'], asked.length];
};
for (const [key, said] of [[session('signals'), 'review'], [session('routine'), 'routine'], [session('profile'), 'other'],
  [session('skills'), 'other'], ['agent:main:main', 'chat'], ['agent:main:explicit:model-run-1', undefined], ['agent:main:subagent:1', undefined], ['', undefined]])
  assert.deepEqual(await word(key), [said, 0], key);
for (const said of ['draft', 'do_it', 'change', 'chat']) assert.deepEqual(await word(session('preparation'), async () => ({purpose: said})), [said, 1]);
// What the app can't say, or says too late: no header, so the control plane counts it as unknown, and the run goes on
for (const answer of [async () => ({}), async () => ({purpose: null}), async () => ({purpose: 'private words'}), async () => { throw new Error('busy'); }, () => new Promise(() => {})])
  assert.deepEqual(await word(session('preparation'), answer), [undefined, 1]);

// A session's next run never takes the word of the one before, and another load of the plugin has the same words
const first = plugin(included, async () => ({purpose: 'draft'})), second = plugin(included, async () => ({}));
await first.hooks.before_model_resolve({}, {sessionKey: session('preparation'), sessionId: 's2', runId: id});
assert.equal(second.provider.resolveTransportTurnState({sessionId: 's2'}).headers['X-Machine-Purpose'], 'draft');
await second.hooks.before_model_resolve({}, {sessionKey: session('preparation'), sessionId: 's2', runId: id});
assert.equal(first.provider.resolveTransportTurnState({sessionId: 's2'}), undefined);
assert.equal(first.provider.resolveTransportTurnState({}), undefined);
console.log('ok');
