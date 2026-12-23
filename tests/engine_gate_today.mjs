// Today's whole path of an assistant_signals call, for test_engine_gate.py: the OpenClaw plugin itself (its hooks and
// the tool's execute), with only the OpenClaw import and the way to the service replaced. Cases come in as JSON on
// stdin; for each, what reached the service, in order, and how the call ended.
import {readFileSync} from 'node:fs';
import {registerHooks} from 'node:module';

registerHooks({resolve: (name, context, next) => name.startsWith('openclaw/')
  ? {url: 'data:text/javascript,export const definePluginEntry = v => v;', shortCircuit: true} : next(name, context)});
const {cases, sessions} = JSON.parse(readFileSync(0, 'utf8'));
let sent = [], intent;
globalThis.fetch = async (_url, options) => {
  const {action, args} = JSON.parse(options.body);
  if (action !== 'review_context') sent.push([action, args]);  // asked while the prompt is made, not by a call
  if (action === 'preparation_tool_intent') {
    if (intent === 'broken') throw new Error('away');
    return {ok: true, json: async () => intent};
  }
  return args.fail ? {ok: false, status: 400, json: async () => ({error: args.fail})} : {ok: true, json: async () => ({did: action})};
};
const hooks = {}, tools = {};
const quiet = () => undefined;
const api = new Proxy({config: {}, runtime: undefined, logger: {info: quiet, warn: quiet, error: quiet},
  on(name, fn) { (hooks[name] ??= []).push(fn); }, registerTool(make, options) { tools[options?.name] = make; }}, {get: (at, key) => key in at ? at[key] : quiet});
(await import('../openclaw-plugin/index.ts')).default.register(api);

const run = async (name, event, ctx) => {
  let said;
  for (const hook of hooks[name] || []) said = await hook(event, ctx) ?? said;
  return said;
};
const answers = [];
for (const [i, one] of cases.entries()) {
  const id = i.toString(16).padStart(32, '0');
  const ctx = {agentId: 'main', sessionKey: sessions[one.kind] + id, runId: 'f' + id.slice(1), toolCallId: 'call'};
  intent = {active: true};
  await run('before_prompt_build', {prompt: one.told || ''}, ctx);
  sent = [];
  intent = one.intent || {active: true};
  const event = {toolName: 'assistant_signals', params: one.params, toolCallId: 'call'};
  const tool = tools.assistant_signals(ctx);
  let error = '', ran = false;
  try {
    const gate = await run('before_tool_call', event, ctx);
    if (gate?.block) error = gate.blockReason;
    else {
      ran = true;
      let result, failed;
      try { result = await tool.execute('call', one.params); } catch (e) { failed = e.message; }
      await run('after_tool_call', {...event, result, error: failed}, ctx);
      error = failed || '';
    }
  } catch (e) { error = 'broken'; }
  answers.push({sent, error, ran, actions: tool.parameters.properties.action.enum});
}
process.stdout.write(JSON.stringify(answers));
