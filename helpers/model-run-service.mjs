// One-shot model turns (search answers, Help and the background passes: model_service.py) from one long-running
// process instead of a new `openclaw infer model run --gateway` per turn: that CLI loads OpenClaw on every turn, seconds
// before the turn starts. This process loads it once and makes the same Gateway call the CLI makes (`agent` with
// modelRun, no prompt of its own, its own one-off session), with the same client identity and scopes, so nothing about
// access changes.
//
// The service writes requests as JSON lines on stdin: {id, prompt, model?, thinking?, timeout_ms?}, or {cancel: id} to
// stop a turn it gave up on. Just before a turn goes to the Gateway this writes {id, sent: true}; its answer is one
// JSON line on stdout: {id, ok: true, text, usage?}, or {id, error} with error one of 'timeout', 'unavailable' (the Gateway
// answered without a reply, as the CLI then fails too), 'refused' (the Gateway refused the turn's thinking level for its
// model: asked again, it refuses again), 'gateway' (the Gateway couldn't be reached: the request never
// went), 'lost' (the connection dropped after the request went: the model may still be answering it), 'cancelled',
// 'invalid' (a request this helper doesn't take) or 'stale' (OpenClaw or its settings changed since this process loaded
// them). The service runs a turn answered 'gateway', 'invalid' or 'stale' through the CLI instead, never a 'lost' one.
// Several can run at once. It exits when stdin closes (after the turns still running and their answers are written),
// after IDLE_MS without a request, or once it is stale and idle (the service starts it again when needed).
import {randomUUID} from 'node:crypto';
import {statSync} from 'node:fs';
import {homedir} from 'node:os';
import {basename, join} from 'node:path';
import {createInterface} from 'node:readline';
import {OPENCLAW, gatewayRuntime} from './openclaw-root.mjs';

export const MAX_PROMPT = 200000;
export const MAX_TIMEOUT = 300000;
export const IDLE_MS = 10 * 60 * 1000;
const REF = /^([a-z0-9-]{1,40})\/([A-Za-z0-9._:/-]{1,120})$/;
const LEVEL = /^[a-z]{2,10}$/;

// The request, checked: a prompt, an optional provider/model and thinking level, a timeout in bounds. null otherwise.
export function request(input) {
  if (!input || typeof input !== 'object' || typeof input.id !== 'string' || !/^[A-Za-z0-9-]{1,64}$/.test(input.id)) return null;
  const prompt = typeof input.prompt === 'string' ? input.prompt : '';
  if (!prompt.trim() || prompt.length > MAX_PROMPT) return null;
  const ref = input.model == null || input.model === '' ? null : REF.exec(String(input.model));
  if (input.model && !ref) return null;
  if (input.thinking && !LEVEL.test(String(input.thinking))) return null;
  const timeout = Math.max(1000, Math.min(MAX_TIMEOUT, Number.parseInt(input.timeout_ms, 10) || 60000));
  return {id: input.id, prompt, provider: ref?.[1], model: ref?.[2], thinking: input.thinking || undefined, timeout};
}

// The Gateway call `openclaw infer model run --gateway` makes for this request: [params, client options]. A model
// override goes as the backend client with the admin scope, as the CLI sends it; otherwise as the CLI.
export function call(req) {
  // Always a new session: OpenClaw derives the turn's prompt cache key from it, and the `agent` call takes no key of
  // its own; a session used again could carry an earlier turn's history into this one (model_service.run, purpose).
  const sessionId = `model-run-${randomUUID()}`;
  const params = {
    agentId: 'main', sessionId, sessionKey: `agent:main:explicit:${sessionId}`, message: req.prompt,
    provider: req.provider, model: req.model, ...(req.thinking ? {thinking: req.thinking} : {}),
    modelRun: true, promptMode: 'none', cleanupBundleMcpOnRunEnd: true, idempotencyKey: randomUUID(),
  };
  const override = Boolean(req.provider || req.model);
  const extra = {expectFinal: true, timeoutMs: req.timeout, progress: false,
                 ...(override ? {clientName: 'gateway-client', mode: 'backend', scopes: ['operator.admin']} : {})};
  return [params, extra];
}

// The reply's text, as the CLI's --json outputs join it (also '' when its texts are blank, as the CLI's); null when
// there is none, or the run ended in another status than ok (the CLI fails on those).
export function text(response) {
  const status = response?.status;
  if (status && status !== 'ok' && status !== 'completed') return null;
  const texts = (response?.result?.payloads || []).map(p => p?.text).filter(t => typeof t === 'string');
  return texts.length ? texts.join('\n').trim() : null;
}

// What the turn used, as the Gateway counted it (its agentMeta: the provider and model that answered, OpenClaw's
// normalized usage: input without cache reads (with cache writes), output, those reads): {provider?, model?, input?, output?, cached?}, or null when it says none.
// The service records it on the run that asked (batch_review.py), as a review's own session carries it.
export function usage(response) {
  const meta = response?.result?.meta?.agentMeta;
  if (!meta || typeof meta !== 'object') return null;
  const found = {};
  for (const key of ['provider', 'model']) if (typeof meta[key] === 'string' && meta[key]) found[key] = meta[key];
  for (const key of ['input', 'output']) {
    const count = meta.usage?.[key];
    if (Number.isInteger(count) && count >= 0) found[key] = count;
  }
  // OpenClaw counts what was written to the provider's cache apart from the input; the model read it, so it is input here
  const written = meta.usage?.cacheWrite;
  if (found.input !== undefined && Number.isInteger(written) && written > 0) found.input += written;
  const cached = meta.usage?.cacheRead;
  if (Number.isInteger(cached) && cached >= 0) found.cached = cached;
  return Object.keys(found).length ? found : null;
}

// What a failed call says: 'timeout'; 'gateway' when the request never reached the Gateway (not running, restarting,
// refused: OpenClaw's requestDispatched false); 'lost' when the connection dropped and the request may have gone
// (requestDispatched true, or not known), so running it again could pay for it twice; 'stale' when this process's
// OpenClaw files are gone (an update); 'unavailable' otherwise.
export function failure(error, isTransport = () => false) {
  const message = String(error?.message || '');
  const said = `${error?.code || ''} ${message}`;
  if (error?.code === 'ERR_MODULE_NOT_FOUND') return 'stale';
  if (/timeout|timed out/i.test(message)) return 'timeout';
  if (/thinking level "[^"]*" is not supported/i.test(message)) return 'refused';
  if (error?.requestDispatched === true) return 'lost';
  if (error?.requestDispatched === false || /ECONNREFUSED|ENOENT|EHOSTUNREACH|unreachable/i.test(said)) return 'gateway';
  if (isTransport(error) || /ECONNRESET|gateway closed|socket hang up/i.test(said)) return 'lost';
  return 'unavailable';
}

// The files whose change makes this process stale: OpenClaw's package (an update replaces the code it loads lazily)
// and its settings (where the Gateway listens, its token). Their change times, '' for one that is missing.
export function stamp(files = watched()) {
  return files.map(file => { try { return String(statSync(file).mtimeMs); } catch { return ''; } }).join('|');
}

function watched(env = process.env) {
  const state = env.OPENCLAW_STATE_DIR?.trim() || join(homedir(), '.openclaw');
  return [join(OPENCLAW, 'package.json'), env.OPENCLAW_CONFIG_PATH?.trim() || join(state, 'openclaw.json')];
}

// Answer requests from `input` on `output` until input closes (exit) or nothing comes for IDLE_MS. runtime: OpenClaw's
// Gateway runtime (a stub in tests); now: the stamp of what it loaded (stamp).
export async function serve({runtime = gatewayRuntime, input = process.stdin, output = process.stdout, exit = code => process.exit(code), idleMs = IDLE_MS, now = stamp} = {}) {
  const loaded = now();
  const {callGatewayFromCli, isGatewayTransportError} = await runtime();
  const isTransport = typeof isGatewayTransportError === 'function' ? isGatewayTransportError : () => false;
  const write = line => output.write(JSON.stringify(line) + '\n');
  // Exit once everything written has reached the service: on a pipe stdout may be asynchronous (macOS), and an exit
  // before then lost the last answers.
  let leaving = false;
  const leave = () => { if (leaving) return; leaving = true; clearTimeout(idle); output.write('', () => exit(0)); };
  const turns = new Map();  // id: AbortController, for {cancel: id}
  let idle, running = 0, closed = false, stale = false;
  const done = () => { if (closed && !running) leave(); };
  const rest = () => { clearTimeout(idle); idle = setTimeout(leave, idleMs); };
  rest();
  write({ready: true});
  const lines = createInterface({input});
  lines.on('line', async line => {
    rest();
    let given;
    try { given = JSON.parse(line); } catch { return; }
    if (typeof given?.cancel === 'string') { turns.get(given.cancel)?.abort(); return; }
    const req = request(given);
    if (!req) { if (typeof given?.id === 'string') write({id: given.id, error: 'invalid'}); return; }
    stale = stale || now() !== loaded;
    if (stale) { write({id: req.id, error: 'stale'}); closed = true; done(); return; }
    const [params, extra] = call(req);
    const stop = new AbortController();
    turns.set(req.id, stop);
    running += 1;
    try {
      write({id: req.id, sent: true});
      const response = await callGatewayFromCli('agent', {json: true}, params, {...extra, signal: stop.signal});
      const said = text(response), used = usage(response);
      write(said === null ? {id: req.id, error: 'unavailable'} : {id: req.id, ok: true, text: said, ...(used ? {usage: used} : {})});
    } catch (error) {
      const said = stop.signal.aborted ? 'cancelled' : failure(error, isTransport);
      if (said === 'stale') { stale = true; closed = true; }
      write({id: req.id, error: said});
    } finally {
      turns.delete(req.id);
      running -= 1;
      done();
    }
  });
  lines.on('close', () => { closed = true; clearTimeout(idle); done(); });
}

if (basename(process.argv[1] || '') === 'model-run-service.mjs') await serve();
