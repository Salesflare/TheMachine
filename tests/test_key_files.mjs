// No AI run reads the files with sign-in keys (config block_key_files): every route through the plugin's own hook, with
// made-up files in a made-up home. machine/key_files.py goes through the same cases (test_key_files.py).
import {FIXTURE} from './test-env.mjs';
import assert from 'node:assert/strict';
import {mkdirSync, writeFileSync, symlinkSync, linkSync, readFileSync, rmSync} from 'node:fs';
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
const {KEY_FILE_REFUSAL} = await import('../openclaw-plugin/keep/key-files.ts');
const {default: keep} = await import('../openclaw-plugin/keep/index.ts');  // what stays with `assistant openclaw unused`
let hooks = {};
let workspace;  // the calling agent's own, as OpenClaw tells it
const api = () => { const found = {}; return {found, on(name, fn) { found[name] = fn; }, runtime: {agent: {resolveAgentWorkspaceDir: () => workspace}}}; };
const whole = api(), small = api();
registerReviewRecovery(whole, async () => ({active: true}));
keep.register(small);
assert.deepEqual(Object.keys(small.found).sort(), ['before_message_write', 'before_tool_call', 'tool_result_persist']);
const flag = on => writeFileSync(process.env.ASSISTANT_CONFIG, JSON.stringify({telegram_owner: '1000001', ...(on === undefined ? {} : {block_key_files: on})}));
const chat = {agentId: 'main', sessionKey: 'agent:main:main', runId: 'run', toolCallId: 'call'};
const doIt = {...chat, sessionKey: 'agent:main:assistant-review-preparation-' + 'a'.repeat(32)};
const review = {...chat, sessionKey: 'agent:main:assistant-review-signals-' + 'a'.repeat(32)};
const child = {...chat, agentId: 'helper', sessionKey: 'agent:helper:subagent:1'};
const said = async (toolName, params, ctx = chat, more = {}) => (await hooks.before_tool_call({toolName, params, ...more}, ctx))?.blockReason;
const cases = JSON.parse(readFileSync(new URL('./key_files_cases.json', import.meta.url), 'utf8').replaceAll('<home>', H));

for (const plugin of [whole, small]) {
hooks = plugin.found;
flag(true);
const wrong = [];
for (const [tool, params, own] of cases.refused) { workspace = own; if (await said(tool, params) !== KEY_FILE_REFUSAL) wrong.push(['not refused', tool, params]); }
for (const [tool, params, own] of cases.allowed) { workspace = own; const reason = await said(tool, params); if (reason) wrong.push(['refused', tool, params, reason]); }
assert.deepEqual(wrong, []);
workspace = undefined;

// A config that can't be read just now: the last good one counts, and no call fails over it.
for (const broken of ['{"block_key_files": tr', '', 'null', '[]', '5', undefined]) {
  if (broken === undefined) rmSync(process.env.ASSISTANT_CONFIG); else writeFileSync(process.env.ASSISTANT_CONFIG, broken);
  assert.equal(await said('read', {path: '~/.codex/auth.json'}), KEY_FILE_REFUSAL, `config ${broken}`);
  for (const ctx of [chat, doIt, review]) assert.equal(await said('read', {path: 'AGENTS.md'}, ctx), undefined, `config ${broken}`);
}
flag(true);
for (const params of [null, undefined, 'x', {}, {path: null}, {path: 5}, {path: 'a\0b'}, {path: ['x', {y: null}]}]) assert.equal(await said('read', params), undefined);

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
for (const event of [{toolName: 'tool_call', params: {path: '~/.codex/auth.json'}}, {toolName: 'wait', params: {runId: 'x'}}]) { flag(true); assert.equal(await said(event.toolName, event.params), undefined); }
}
const key = 'gh' + 'p_' + 'B'.repeat(36);
for (const hook of ['tool_result_persist', 'before_message_write']) assert.ok(!JSON.stringify(small.found[hook]({message: {role: 'toolResult', content: [{type: 'text', text: key}]}})).includes(key));
console.log(`Key files: ${cases.refused.length} ways to read them refused, ${cases.allowed.length} ordinary calls allowed.`);
