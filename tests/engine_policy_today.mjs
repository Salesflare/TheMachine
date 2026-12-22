// Today's answer to each call: the OpenClaw plugin's own hook (openclaw-plugin/review-recovery.ts), for
// test_engine_policy.py, which puts the same calls through machine/engine/tools/policy.py. Cases come in as JSON on
// stdin, answers go out as JSON. HOME, OPENCLAW_WORKSPACE and ASSISTANT_CONFIG point at the test's own folder.
import {readFileSync} from 'node:fs';
import {registerReviewRecovery} from '../openclaw-plugin/review-recovery.ts';

const {cases, sessions, webSearch} = JSON.parse(readFileSync(0, 'utf8'));
const hooks = {};
let told, ahead;
registerReviewRecovery({on(name, fn) { hooks[name] = fn; }, config: webSearch ? {tools: {web: {search: {provider: 'x'}}}} : {}}, async (action, args) => {
  if (action === 'preparation_tool_intent') told = args;
  return {active: true, ahead};
});
const answers = [];
for (const [i, one] of cases.entries()) {
  const ctx = {agentId: 'main', sessionKey: sessions[one.kind] + i.toString(16).padStart(32, '0'), runId: 'run-' + i, toolCallId: 'call'};
  told = undefined;
  ahead = one.ahead === true;
  if (one.told) await hooks.before_prompt_build({prompt: one.told}, ctx);
  for (const [toolName, params, result] of one.results || []) await hooks.after_tool_call({toolName, params, result}, ctx);
  told = undefined;
  let said;
  try { said = await hooks.before_tool_call({toolName: one.tool, params: one.params}, ctx); }
  catch (error) { said = {block: true, blockReason: 'broke: ' + error.message}; }
  const marks = {};
  for (const key of ['read_only', 'sends', 'unread_address', 'web_search', 'awaited']) if (told && key in told) marks[key] = told[key];
  answers.push({refused: said?.block ? said.blockReason : '', marks: said?.block ? {} : marks, seconds: said?.params?.timeoutSeconds ?? null});
}
process.stdout.write(JSON.stringify(answers));
