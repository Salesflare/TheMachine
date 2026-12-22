// pi (@earendil-works/pi-coding-agent, MIT) as one long-lived host for to-do runs. JSON lines on stdin and stdout:
//   in:  {start: job, session, text, instructions, tool}   {result: call, text, error}   {stop: job}
//   out: {ready}   {call, job, name, args}                 {done: job, status, text, error, compactions, retries}
// pi keeps the session (a file per to-do), folds long ones, retries, reads the stream and its errors. It has no tool of
// its own here and no prompt of its own; every call goes back to the app, which checks, runs and journals it.
import {createInterface} from 'node:readline';
import {existsSync, mkdirSync} from 'node:fs';
import {join} from 'node:path';
const [root, folder] = process.argv.slice(2);
const {createAgentSession, DefaultResourceLoader, ModelRuntime, SessionManager, SettingsManager} = await import(join(root, 'dist/index.js'));
const say = value => process.stdout.write(JSON.stringify(value) + '\n');
const settingsManager = SettingsManager.inMemory({compaction: {enabled: true}, retry: {enabled: true, maxRetries: 2}});
const modelRuntime = await ModelRuntime.create({authPath: join(folder, 'auth.json'), modelsPath: join(folder, 'models.json')});
const model = modelRuntime.getModel('included', process.env.PI_EVAL_MODEL);
const sessions = join(folder, 'sessions'), files = new Map(), runs = new Map(), waiting = new Map();
mkdirSync(sessions, {recursive: true});

async function run(m) {
  const state = {stopped: false}; let session, compactions = 0, retries = 0, error = '';
  runs.set(m.start, state);
  try {
    const tool = {name: m.tool.name, label: m.tool.name, description: m.tool.description, parameters: m.tool.parameters, executionMode: 'sequential',
      execute: (call, args) => new Promise((done, fail) => {
        waiting.set(call, r => { waiting.delete(call); r.error ? fail(new Error(r.text)) : done({content: [{type: 'text', text: r.text}], details: {}}); });
        say({call, job: m.start, name: m.tool.name, args});
      })};
    const resourceLoader = new DefaultResourceLoader({cwd: folder, agentDir: folder, settingsManager, systemPrompt: m.instructions, noExtensions: true, noSkills: true, noPromptTemplates: true, noThemes: true, noContextFiles: true});
    await resourceLoader.reload();
    const kept = files.get(m.session);
    const sessionManager = kept && existsSync(kept) ? SessionManager.open(kept, sessions) : SessionManager.create(folder, sessions);
    ({session} = await createAgentSession({cwd: folder, agentDir: folder, model, modelRuntime, settingsManager, resourceLoader, customTools: [tool], tools: [tool.name], sessionManager}));
    files.set(m.session, sessionManager.getSessionFile());
    state.session = session;
    session.subscribe(e => { if (e.type === 'compaction_end') compactions += 1; if (e.type === 'auto_retry_start') retries += 1; });
    if (!state.stopped) await session.prompt(m.text, {expandPromptTemplates: false});
    const last = session.messages.filter(x => x.role === 'assistant').at(-1);
    if (last?.stopReason === 'error') error = 'provider_error';
    say({done: m.start, status: state.stopped ? 'aborted' : error ? 'error' : 'ok', text: session.getLastAssistantText() || '', error, compactions, retries});
  } catch (e) {
    process.stderr.write(String(e?.stack || e) + '\n');
    say({done: m.start, status: state.stopped ? 'aborted' : 'error', text: '', error: 'runtime_error', compactions, retries});
  } finally { session?.dispose(); runs.delete(m.start); }
}
say({ready: true});
for await (const line of createInterface({input: process.stdin})) {
  const m = JSON.parse(line);
  if (m.start) run(m);
  else if (m.result) waiting.get(m.result)?.(m);
  else if (m.stop) { const state = runs.get(m.stop); if (state) { state.stopped = true; state.session?.abort(); } }
}
process.exit(0);
