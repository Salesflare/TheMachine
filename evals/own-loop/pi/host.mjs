// pi (@earendil-works/pi-coding-agent, MIT) behind the engine's own line protocol (engine/src/main.rs), so the app's half
// (machine/engine) drives either. pi keeps the session (a file per to-do), folds long ones, retries, reads the stream and
// its errors. It has no tool of its own here and no prompt of its own; every call goes to the app, which decides.
import {createInterface} from 'node:readline';
import {existsSync, mkdirSync, writeFileSync} from 'node:fs';
import {join} from 'node:path';
const [root, folder] = process.argv.slice(2);
const {createAgentSession, DefaultResourceLoader, ModelRuntime, SessionManager, SettingsManager} = await import(join(root, 'dist/index.js'));
const say = value => process.stdout.write(JSON.stringify(value) + '\n');
const settingsManager = SettingsManager.inMemory({compaction: {enabled: true}, retry: {enabled: true, maxRetries: 2}});
const sessions = join(folder, 'sessions'), files = new Map(), runs = new Map(), waiting = new Map();
mkdirSync(sessions, {recursive: true});
let models;
// Its provider list is a file with the key in it; a real one would keep the key in memory (its own credential store).
async function modelOf(route) {
  models ??= (async () => {
    writeFileSync(join(folder, 'models.json'), JSON.stringify({providers: {route: {baseUrl: route.base_url, api: 'openai-responses', apiKey: route.key,
      models: [{id: route.model, contextWindow: route.window, maxTokens: 16000}]}}}), {mode: 0o600});
    return ModelRuntime.create({authPath: join(folder, 'auth.json'), modelsPath: join(folder, 'models.json')});
  })();
  const modelRuntime = await models;
  return {modelRuntime, model: modelRuntime.getModel('route', route.model)};
}

async function run(m) {
  const state = {stopped: false}, tokens = [0, 0, 0];
  let session, folds = 0, retries = 0, rounds = 0, late = false, clock;
  runs.set(m.run, state);
  const done = (status, text = '', error = '') => say({type: 'done', run: m.run, status: state.stopped ? late ? 'timed_out' : 'aborted' : status, text, error, rounds, folds, retries,
    tokens_in: tokens[0], tokens_cached: tokens[1], tokens_out: tokens[2]});
  try {
    const [given] = m.tools;
    const tool = {name: given.name, label: given.name, description: given.description, parameters: given.parameters, executionMode: 'sequential',
      execute: (call, args) => new Promise(answer => {
        waiting.set(m.run + call, output => { waiting.delete(m.run + call); answer({content: [{type: 'text', text: output}], details: {}}); });
        say({type: 'call', run: m.run, call, name: given.name, arguments: JSON.stringify(args)});
      })};
    const {model, modelRuntime} = await modelOf(m.route);
    const resourceLoader = new DefaultResourceLoader({cwd: folder, agentDir: folder, settingsManager, systemPrompt: m.instructions, noExtensions: true, noSkills: true, noPromptTemplates: true, noThemes: true, noContextFiles: true});
    await resourceLoader.reload();
    const kept = files.get(m.session);
    const sessionManager = kept && existsSync(kept) ? SessionManager.open(kept, sessions) : SessionManager.create(folder, sessions);
    ({session} = await createAgentSession({cwd: folder, agentDir: folder, model, modelRuntime, settingsManager, resourceLoader, customTools: [tool], tools: [tool.name], sessionManager}));
    files.set(m.session, sessionManager.getSessionFile());
    state.session = session;
    session.subscribe(e => {
      if (e.type === 'compaction_end') folds += 1;
      if (e.type === 'auto_retry_start') retries += 1;
      if (e.type === 'message_end' && e.message.role === 'assistant') {
        const u = e.message.usage || {};
        say({type: 'asked', run: m.run, usage: {input: (u.input || 0) + (u.cacheRead || 0), output: u.output || 0}});
        rounds += 1; tokens[0] += (u.input || 0) + (u.cacheRead || 0); tokens[1] += u.cacheRead || 0; tokens[2] += u.output || 0;
      }
    });
    clock = setTimeout(() => { late = state.stopped = true; session.abort(); }, m.seconds * 1000);
    if (!state.stopped) await session.prompt(m.message, {expandPromptTemplates: false});
    const failed = session.messages.filter(x => x.role === 'assistant').at(-1)?.stopReason === 'error';
    done(failed ? 'error' : 'ok', session.getLastAssistantText() || '', failed ? 'provider_error' : '');
  } catch (e) {
    process.stderr.write(String(e?.stack || e) + '\n');
    done('error', '', 'runtime_error');
  } finally { clearTimeout(clock); session?.dispose(); runs.delete(m.run); }
}
say({type: 'ready', protocol: 1});
for await (const line of createInterface({input: process.stdin})) {
  const m = JSON.parse(line);
  if (m.type === 'start') run(m);
  else if (m.type === 'result') waiting.get(m.run + m.call)?.(m.output);
  else if (m.type === 'stop') { const state = runs.get(m.run); if (state) { state.stopped = true; state.session?.abort(); } }
}
process.exit(0);
