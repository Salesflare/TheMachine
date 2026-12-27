// One model call for The Machine's own engine on the sign-in OpenClaw keeps (docs/models.md, "Through OpenClaw"). The engine
// does the whole run: its prompt, tools, permissions and saving. OpenClaw makes the call, as itself, and keeps and renews the
// sign-in as it always did: no token ever leaves it. It starts no agent, session or tool, and adds no prompt.
// The engine sends what it sends any Responses address (engine/src/providers/responses.rs) and gets its answer in the same
// shape, streamed. machine/engine/route.py asks GET first, so without these helpers of OpenClaw's, or with this off, a run
// starts on OpenClaw's own path.
// Only from this computer, with the app's own key (model-route.key beside the database), while config.json's
// `own_loop_through_openclaw` is true, or is the default (switchedOn). A turn runs as the same account and could read that key: it gets nothing beyond the
// model calls it already has.
import {createHash, timingSafeEqual} from 'node:crypto';
import {readFileSync} from 'node:fs';
import {homedir} from 'node:os';
import {dirname, join} from 'node:path';

const CONFIG_PATH = process.env.ASSISTANT_CONFIG || `${homedir()}/.local/share/personal-assistant/config.json`;
export const PATH = '/assistant/model/responses';
const BODY_BYTES = 40_000_000;
const LOCAL = new Set(['127.0.0.1', '::1', '::ffff:127.0.0.1']);

type Sdk = {prepare: any; stream: any};

function config(): any {
  try { return JSON.parse(readFileSync(CONFIG_PATH, 'utf8')); } catch { return null; }
}

// As machine/feature_flags.py has it: our own engine is the default on a self-hosted Machine whose config.json has no `own_loop`
const EVERYONE = false;
export function switchedOn(found: any): boolean {
  const byDefault = Boolean(found?.database) && !('own_loop' in found) && !found.manage_url && (EVERYONE || found.own_loop_first === true);
  return (found?.own_loop_through_openclaw ?? byDefault) === true;
}

function key(found: any): string {
  const database = String(found?.database || `${homedir()}/.local/share/personal-assistant/events.sqlite`).replace(/^~(?=\/|$)/, homedir());
  try { return readFileSync(join(dirname(database), 'model-route.key'), 'utf8').trim(); } catch { return ''; }
}

/** Whether a request is the app's: from this computer itself (nothing passed it on, no page of a browser sent it), with its key. */
export function ours(req: any, found: any): boolean {
  const heads = req.headers || {}, secret = key(found);
  if (!LOCAL.has(req.socket?.remoteAddress) || heads.origin || heads.forwarded || Object.keys(heads).some(name => /^x-(forwarded|real-ip)/.test(name))) return false;
  const given = String(heads.authorization || '').replace(/^Bearer /, ''), digest = (text: string) => createHash('sha256').update(text).digest();
  return secret.length >= 32 && timingSafeEqual(digest(given), digest(secret));
}

async function helpers(): Promise<Sdk | null> {
  try {
    const [simple, llm]: any[] = await Promise.all([import('openclaw/plugin-sdk/simple-completion-runtime'), import('openclaw/plugin-sdk/llm')]);
    const found = {prepare: simple.prepareSimpleCompletionModelForAgent, stream: llm.streamSimple};
    return typeof found.prepare === 'function' && typeof found.stream === 'function' ? found : null;
  } catch { return null; }
}

async function read(req: any): Promise<any> {
  const parts: Buffer[] = [];
  let size = 0;
  for await (const part of req) {
    size += part.length;
    if (size > BODY_BYTES) return null;
    parts.push(part);
  }
  try { return JSON.parse(Buffer.concat(parts).toString('utf8')); } catch { return null; }
}

const words = (item: any) => typeof item?.content === 'string' ? item.content : (item?.content || []).map((part: any) => part?.text || '').join('');
const host = (item: any) => item?.type === 'message' && ['developer', 'system'].includes(item.role);

/** The engine's instructions: a field of their own, or its first message (newer models are billed better that way). */
export function split(ask: any): {instructions: string; input: any[]} {
  const input = Array.isArray(ask.input) ? ask.input : [];
  return !ask.instructions && host(input[0]) ? {instructions: words(input[0]), input: input.slice(1)} : {instructions: String(ask.instructions || ''), input};
}

/** OpenClaw's request with the engine's own messages and tools as they are, so nothing is lost on the way: thoughts, pictures
 *  and the phase of a message. Where the instructions go, the cache key, the store and the headers stay OpenClaw's. */
export function filled(body: any, ask: any): any {
  const kept = (Array.isArray(body.input) ? body.input : []).filter((item: any, at: number) => at === 0 && (host(item) || ['developer', 'system'].includes(item?.role)));
  return {...body, input: [...kept, ...split(ask).input],
    ...(ask.tools ? {tools: ask.tools, tool_choice: ask.tool_choice || 'auto', parallel_tool_calls: ask.parallel_tool_calls === true} : {}),
    ...(ask.include ? {include: ask.include} : {}), ...(ask.reasoning ? {reasoning: {...body.reasoning, ...ask.reasoning}} : {}),
    ...(ask.text ? {text: {...body.text, ...ask.text}} : {})};
}

/** What went wrong, for the engine: OpenAI's own words and the status they mean. The engine turns them into one of its codes
 *  and never keeps the words. */
export function failure(message: any): {status: number; error: any} {
  const text = [message?.errorCode, message?.errorType, message?.errorMessage, message?.errorBody].filter(Boolean).map(String).join(' ').slice(0, 2000);
  const said = Number(/\b(4\d\d|5\d\d)\b/.exec(text)?.[1]);
  // A sign-in that is over: OpenClaw gives one up for good when a renewal fails, and from the next call on says there is no source.
  // Only the clear signs: OpenClaw adds "or re-authenticate" to any renewal that failed, a network that was away too.
  const over = /invalid_grant|refresh_token_(reused|expired|invalidated|revoked)|unauthori[sz]ed|\b(token|sign-in|session)\b[^.\n]{0,40}\b(expired|revoked|invalidated|already (been )?used)|no (api key|credential|route-compatible authentication source)/i.test(text);
  const status = over ? 401 : said || 502;
  // When a used-up ChatGPT plan is over: the moment OpenAI gave, else OpenClaw's own words ("Try again in ~60 min")
  const at = /usage.limit/i.test(text) ? Number(/"resets_at":\s*(\d{10})\b/.exec(text)?.[1]) * 1000 - Date.now() : 0;
  const wait = Number(message?.retryAfterMs) || at || Number(/usage limit\b.*\btry again in ~?(\d+) min\b/i.exec(text)?.[1]) * 60_000;
  return {status, error: {code: status, message: text, ...(wait > 0 ? {retry_after: Math.ceil(wait / 1000)} : {})}};
}

/** One part of OpenClaw's finished answer as the Responses item it was. */
export function item(part: any): any {
  if (part?.type === 'toolCall') return {type: 'function_call', call_id: String(part.id).split('|')[0], name: part.name, arguments: part.argumentsSignature?.raw ?? JSON.stringify(part.arguments ?? {})};
  let own: any;
  try { own = JSON.parse(part?.thinkingSignature || part?.textSignature || ''); } catch { own = null; }
  if (part?.type === 'thinking') return own?.type === 'reasoning' ? own : null;
  if (part?.type === 'text') return {type: 'message', role: 'assistant', ...(own?.phase ? {phase: own.phase} : {}), content: [{type: 'output_text', text: part.text}]};
  return null;
}

export async function modelRoute(api: any, req: any, res: any, sdk: () => Promise<Sdk | null> = helpers): Promise<boolean> {
  const answer = (status: number, body: any, heads: any = {}) => {
    if (!res.headersSent) { res.writeHead(status, {'Content-Type': 'application/json', ...heads}); res.end(JSON.stringify(body)); }
    return true;
  };
  const found = config();
  if (!switchedOn(found) || !ours(req, found)) return answer(404, {error: {message: 'Not found'}});
  const use = await sdk();
  if (!use) return answer(501, {error: {message: 'route_not_supported'}});
  if (req.method === 'GET') return answer(200, {ok: true});
  const ask = req.method === 'POST' ? await read(req) : null;
  if (!ask || typeof ask.model !== 'string' || !ask.model) return answer(400, {error: {message: 'Not a request'}});
  const stop = new AbortController();
  res.on('close', () => { if (!res.writableFinished) stop.abort(); });  // the engine stopped: the call stops too
  try {
    const cfg = api.runtime.config.current();
    // Each time anew: OpenClaw renews the sign-in here when it is due. Without our signal: OpenClaw keeps what this is given
    // until its Gateway stops, and an aborted signal holds on to the whole request it belongs to
    const prepared = await use.prepare({cfg, agentId: 'main', modelRef: ask.model.includes('/') ? ask.model : `openai/${ask.model}`});
    if (stop.signal.aborted) return true;
    if (!prepared || prepared.error) { const {status, error} = failure({errorMessage: prepared?.error || 'no api key'}); return answer(status, {error}); }
    // Nothing to say yet, but it is thinking: the engine takes a silent address for one that is gone
    const alive = () => {
      if (!res.headersSent) res.writeHead(200, {'Content-Type': 'text/event-stream', 'Cache-Control': 'no-store'});
      res.write(':\n\n');
    };
    const {instructions} = split(ask);
    const events = use.stream(prepared.model, {...(instructions ? {systemPrompt: instructions} : {}), messages: [{role: 'user', content: '.', timestamp: Date.now()}]}, {
      apiKey: prepared.auth?.apiKey, signal: stop.signal, transport: 'sse', reasoning: ask.reasoning?.effort === 'none' ? 'off' : ask.reasoning?.effort,
      ...(ask.prompt_cache_key ? {sessionId: String(ask.prompt_cache_key)} : {}), onPayload: (body: any) => filled(body, ask),
      onResponse: (got: any) => { if (got?.status === 200) alive(); }});
    const send = (event: any) => {
      if (!res.headersSent) res.writeHead(200, {'Content-Type': 'text/event-stream', 'Cache-Control': 'no-store'});
      res.write(`event: ${event.type}\ndata: ${JSON.stringify(event)}\n\n`);
    };
    for await (const event of events) {
      if (/^(thinking|toolcall)_/.test(event.type)) alive();
      if (event.type === 'text_delta') send({type: 'response.output_text.delta', delta: event.delta});
      if (event.type === 'error') {
        const {status, error} = failure(event.error);
        if (!res.headersSent) return answer(status, {error}, error.retry_after ? {'Retry-After': String(error.retry_after)} : {});
        send({type: 'response.failed', response: {error}});
      }
      if (event.type === 'done') {
        const {content, usage, stopReason} = event.message;
        for (const part of content || []) { const one = item(part); if (one) send({type: 'response.output_item.done', item: one}); }
        const cut = stopReason === 'length';
        send({type: cut ? 'response.incomplete' : 'response.completed', response: {status: cut ? 'incomplete' : 'completed',
          ...(cut ? {incomplete_details: {reason: 'max_output_tokens'}} : {}),
          ...(usage && usage.usageReport?.state !== 'unavailable' ? {usage: {input_tokens: (usage.input || 0) + (usage.cacheRead || 0) + (usage.cacheWrite || 0),
            input_tokens_details: {cached_tokens: usage.cacheRead || 0, cache_write_tokens: usage.cacheWrite || 0}, output_tokens: usage.output || 0}} : {})}});
      }
    }
    if (!res.headersSent) return answer(502, {error: {code: 502, message: 'no answer'}});
    res.end();
  } catch (problem: any) {
    const {status, error} = failure({errorMessage: problem?.message, errorCode: problem?.code});
    if (!res.headersSent) return answer(status, {error});
    res.end();  // cut short: the engine sees an answer without an end
  }
  return true;
}

export function registerModelRoute(api: any) {
  if (typeof api.registerHttpRoute !== 'function') return;
  api.registerHttpRoute({path: PATH, auth: 'plugin', match: 'exact', handler: (req: any, res: any) => modelRoute(api, req, res)});
}
