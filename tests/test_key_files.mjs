// No AI run reads the files with sign-in keys (config block_key_files): every route through the plugin's own hook, with
// made-up files in a made-up home. machine/key_files.py goes through the same cases (test_key_files.py).
import {FIXTURE} from './test-env.mjs';
import assert from 'node:assert/strict';
import {mkdirSync, writeFileSync, symlinkSync, linkSync, readFileSync} from 'node:fs';
import {join} from 'node:path';

const H = join(FIXTURE, 'home');
Object.assign(process.env, {HOME: H, OPENCLAW_WORKSPACE: join(H, '.openclaw/workspace'), CODEX_HOME: join(H, 'other-codex'),
  OPENCLAW_STATE_DIR: '', OPENCLAW_CONFIG_PATH: join(H, 'settings/claw.json')});
const put = (path, text = 'made-up') => { mkdirSync(join(H, path, '..'), {recursive: true}); writeFileSync(join(H, path), text); };
for (const path of ['.openclaw/openclaw.json', '.openclaw/openclaw.json.bak', '.openclaw/openclaw.json.bak.2', '.openclaw/logs/gateway.log',
  '.openclaw/workspace/AGENTS.md', '.codex/auth.json', '.codex/auth.json~', '.codex/config.toml', '.aws/credentials', '.aws/config',
  'other-codex/auth.json', 'settings/claw.json', 'project/auth.json', 'project/.codex/auth.json', 'project/openclaw.json']) put(path);
symlinkSync(join(H, '.codex/auth.json'), join(H, '.openclaw/workspace/alias.json'));
symlinkSync(join(H, '.codex'), join(H, '.openclaw/workspace/Codex-link'));
linkSync(join(H, '.aws/credentials'), join(H, '.openclaw/workspace/hard.json'));

const {registerReviewRecovery} = await import('../openclaw-plugin/review-recovery.ts');
const {KEY_FILE_REFUSAL} = await import('../openclaw-plugin/key-files.ts');
const hooks = {};
registerReviewRecovery({on(name, fn) { hooks[name] = fn; }}, async () => ({active: true}));
const flag = on => writeFileSync(process.env.ASSISTANT_CONFIG, JSON.stringify({telegram_owner: '1000001', ...(on === undefined ? {} : {block_key_files: on})}));
const chat = {agentId: 'main', sessionKey: 'agent:main:main', runId: 'run', toolCallId: 'call'};
const doIt = {...chat, sessionKey: 'agent:main:assistant-review-preparation-' + 'a'.repeat(32)};
const review = {...chat, sessionKey: 'agent:main:assistant-review-signals-' + 'a'.repeat(32)};
const child = {...chat, agentId: 'helper', sessionKey: 'agent:helper:subagent:1'};
const said = async (toolName, params, ctx = chat, more = {}) => (await hooks.before_tool_call({toolName, params, ...more}, ctx))?.blockReason;
const cases = JSON.parse(readFileSync(new URL('./key_files_cases.json', import.meta.url), 'utf8').replaceAll('<home>', H));

flag(true);
const wrong = [];
for (const [tool, params] of cases.refused) if (await said(tool, params) !== KEY_FILE_REFUSAL) wrong.push(['not refused', tool, params]);
for (const [tool, params] of cases.allowed) { const reason = await said(tool, params); if (reason) wrong.push(['refused', tool, params, reason]); }
assert.deepEqual(wrong, []);

// The same words in every kind of run, a helper agent's included, and through the names Code Mode uses.
for (const ctx of [doIt, review, child]) assert.equal(await said('read', {path: '~/.codex/auth.json'}, ctx), KEY_FILE_REFUSAL);
assert.equal(await said('openclaw__read', {path: '~/.codex/auth.json'}), KEY_FILE_REFUSAL);
// Code Mode's script is not read here: the tool it calls is.
assert.equal(await said('exec', {command: 'await tools.read({path: "~/.codex/auth.json"})'}, chat, {toolKind: 'code_mode_exec'}), undefined);

// Off, and with anything but true: as before.
for (const value of [undefined, false, 'true']) {
  flag(value);
  assert.equal(await said('read', {path: '~/.codex/auth.json'}), undefined);
  assert.equal(await said('exec', {command: 'cat ~/.aws/credentials'}), undefined);
}
console.log(`Key files: ${cases.refused.length} ways to read them refused, ${cases.allowed.length} ordinary calls allowed.`);
