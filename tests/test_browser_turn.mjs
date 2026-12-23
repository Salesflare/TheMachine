// A run's browser call in OpenClaw waits while the owner clicks or types in the live view (openclaw-plugin/browser-turn.ts).
import './test-env.mjs';
import assert from 'node:assert/strict';
import {registerBrowserTurn} from '../openclaw-plugin/browser-turn.ts';

let acts, now = 0, asked = 0, theirs = () => false, options;
const hooks = {}, run = {sessionKey: 'agent:main:assistant-review-preparation-' + 'a'.repeat(32)};
registerBrowserTurn({on(name, fn, given) { hooks[name] = fn; options = given; }}, async (action, args) => {
  assert.equal(action, 'browser_turn');
  acts = args.acts;
  asked++;
  return theirs() ? {theirs: true, why: 'The owner is using it.'} : {theirs: false};
}, async ms => { now += ms; }, () => now);
const before = (toolName, ctx = run, params = {}) => { now = asked = 0; return hooks.before_tool_call({toolName, params}, ctx); };

// Nobody in the view: asked once, no wait.
assert.equal(await before('browser'), undefined);
assert.deepEqual([asked, now], [1, 0]);
assert.equal(acts, true);
await before('browser', run, {action: 'act'});
assert.equal(acts, true);
await before('browser', run, {action: 'snapshot'});
assert.equal(acts, false);
// They type for a while: the call starts when they are done.
theirs = () => now < 42000;
for (const tool of ['browser', 'openclaw__browser', 'assistant_browser_step']) {
  assert.equal(await before(tool), undefined);
  assert.equal(now, 42000);
}
// They go on: refused with the app's words, inside the handler's own time.
theirs = () => true;
assert.deepEqual(await before('browser'), {block: true, blockReason: 'The owner is using it.'});
assert.ok(now >= 80000 && now + 30000 < options.timeoutMs);
// They are done, and the run has not read that tab since: told at once, not after the browser's own 8 seconds of trying.
let given;
registerBrowserTurn({on(name, fn) { hooks[name] = fn; }}, async (action, args) => { given = args; return args.tab === 'T1' ? {theirs: false, why: 'Read it again.'} : {theirs: false}; });
assert.deepEqual(await before('browser', run, {action: 'act', targetId: 'T1'}), {block: true, blockReason: 'Read it again.'});
assert.equal(await before('browser', run, {action: 'act', targetId: 'T2'}), undefined);
assert.equal(await before('browser', run, {action: 'snapshot', targetId: 'T1'}), undefined);
assert.deepEqual(given, {acts: false});
registerBrowserTurn({on(name, fn) { hooks[name] = fn; }}, async () => ({theirs: true, why: 'The owner is using it.'}), async ms => { now += ms; }, () => now);
// A stopped run waits no longer.
assert.equal(await before('browser', {...run, signal: {aborted: true}}), undefined);
assert.equal(now, 0);
// Other tools and the owner's own chat don't ask.
await before('exec');
assert.equal(asked, 0);
await before('browser', {sessionKey: 'agent:main:main'});
assert.equal(asked, 0);
// An app that doesn't know the question: the call goes on.
registerBrowserTurn({on(name, fn) { hooks[name] = fn; }}, async () => { throw new Error('Unknown operation'); });
assert.equal(await hooks.before_tool_call({toolName: 'browser', params: {}}, run), undefined);
