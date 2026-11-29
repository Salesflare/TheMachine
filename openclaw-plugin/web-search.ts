// One web search on the owner's ChatGPT sign-in, for the briefing before a first meeting (machine/signin_search.py calls
// it, through the Gateway). A single request of its own: the prompt that module wrote, OpenAI's hosted search as the only
// tool, no session, no other tool, nothing of the owner's in it. OpenClaw makes the request and holds the sign-in.
// OpenClaw's own setting for hosted search (tools.web.search.openaiCodex.enabled) is never used: it adds the search to
// every turn on the model. Here the tool is put into this one request's body, so no chat, review or Do it carries it.
// OpenClaw's completion keeps the reply's text only, not the search's sources or citations: the addresses are the reply's.
// Any operator client of the Gateway can call a method, a turn's shell too (`openclaw gateway call`), so only the app's
// own call is taken: signed with the key in the app's data folder, which turns can't read (review-recovery.ts
// SECRET_PATHS), fresh and used once. And only while Look up work contacts is on, as the app itself decides it.
import {createHmac, timingSafeEqual} from 'node:crypto';
import {readFileSync} from 'node:fs';
import {homedir} from 'node:os';
import {dirname, join} from 'node:path';

const CONFIG_PATH = process.env.ASSISTANT_CONFIG || `${homedir()}/.local/share/personal-assistant/config.json`;
export const METHOD = 'assistant.web_search';
const PROMPT_CHARS = 2000;
const SECONDS = 75;
const SIGNED_SECONDS = 120;  // how old a signed call may be
const CHATGPT = 'openai-chatgpt-responses';
const used = new Map<string, number>();  // signatures taken: (when), kept 2 * SIGNED_SECONDS

function config(): any {
  try { return JSON.parse(readFileSync(CONFIG_PATH, 'utf8')); } catch { return null; }
}

// On unless the owner set meeting_prep_signin_search to false (as machine/signin_search.on); a config it can't read: off
function on(): boolean {
  const found = config();
  return !!found && typeof found === 'object' && found.meeting_prep_signin_search !== false;
}

// The app's key (machine/signin_search._key): config's credentials.web-search-key, else web-search.key beside the database
function key(): string {
  const found = config() || {};
  const database = String(found.database || `${homedir()}/.local/share/personal-assistant/events.sqlite`).replace(/^~(?=\/|$)/, homedir());
  try { return readFileSync(String(found.credentials?.['web-search-key'] || join(dirname(database), 'web-search.key')), 'utf8').trim(); } catch { return ''; }
}

// Whether a call is the app's: an HMAC of (at, model, prompt) with its key, made within SIGNED_SECONDS, never seen before
export function signed(params: any, now = Date.now()): boolean {
  const at = params?.at, mac = typeof params?.mac === 'string' ? params.mac : '', secret = key();
  if (!Number.isInteger(at) || Math.abs(now / 1000 - at) > SIGNED_SECONDS || !/^[0-9a-f]{64}$/.test(mac) || secret.length < 32) return false;
  const want = createHmac('sha256', secret).update(`${at}\n${typeof params.model === 'string' ? params.model : ''}\n${params.prompt}`).digest();
  if (!timingSafeEqual(want, Buffer.from(mac, 'hex')) || used.has(mac)) return false;
  for (const [old, when] of used) if (now - when > 2 * SIGNED_SECONDS * 1000) used.delete(old);
  used.set(mac, now);
  return true;
}

// Look up work contacts, as the app decides it (enrichment.people_on, through its status action); not known: off
async function lookupsOn(app?: (action: string, args: any) => Promise<any>): Promise<boolean> {
  if (!app) return false;
  try { return (await app('enrich', {}))?.people?.on === true; } catch { return false; }
}

// The request's body with that one tool and nothing else callable. From OpenAI's index, no page is opened live
// (external_web_access). Required: an answer from memory has no source.
export function searchBody(body: any): any {
  return {...body, tools: [{type: 'web_search', external_web_access: false, search_context_size: 'low'}], tool_choice: 'required',
    parallel_tool_calls: false};
}

async function runtime(): Promise<any> { return await import('openclaw/plugin-sdk/simple-completion-runtime'); }

export async function webSearch(api: any, params: any, sdk: () => Promise<any> = runtime,
                                app?: (action: string, args: any) => Promise<any>): Promise<{ok: boolean; text?: string; reason?: string}> {
  const prompt = typeof params?.prompt === 'string' ? params.prompt.trim() : '';
  const modelRef = typeof params?.model === 'string' && /^openai\/[A-Za-z0-9._:-]{1,120}$/.test(params.model) ? params.model : undefined;
  if (!prompt || prompt.length > PROMPT_CHARS) return {ok: false, reason: 'invalid'};
  if (!on()) return {ok: false, reason: 'off'};
  if (!signed(params)) return {ok: false, reason: 'unsigned'};
  if (!await lookupsOn(app)) return {ok: false, reason: 'off'};
  try {
    const {prepareSimpleCompletionModelForAgent, completeWithPreparedSimpleCompletionModel} = await sdk();
    const cfg = api.runtime.config.current(), signal = AbortSignal.timeout(SECONDS * 1000);
    const prepared = await prepareSimpleCompletionModelForAgent({cfg, agentId: 'main', ...(modelRef ? {modelRef} : {}), signal});
    if (prepared?.error) return {ok: false, reason: 'model'};
    // Only a ChatGPT sign-in: an API key or another provider has its own search to set up
    if (prepared.model?.api !== CHATGPT) return {ok: false, reason: 'sign-in'};
    const reply = await completeWithPreparedSimpleCompletionModel({model: prepared.model, auth: prepared.auth, cfg,
      context: {messages: [{role: 'user', content: prompt, timestamp: Date.now()}]},
      options: {signal, reasoning: 'low', onPayload: searchBody}});
    if (reply?.stopReason !== 'stop') return {ok: false, reason: 'failed'};
    const text = (Array.isArray(reply.content) ? reply.content : []).filter((part: any) => part?.type === 'text').map((part: any) => String(part.text || '')).join('');
    return text.trim() ? {ok: true, text: text.slice(0, 8000)} : {ok: false, reason: 'empty'};
  } catch { return {ok: false, reason: 'failed'}; }  // also an OpenClaw without these helpers: no search, no error text
}

export function registerWebSearch(api: any, app?: (action: string, args: any) => Promise<any>) {
  if (typeof api.registerGatewayMethod !== 'function') return;
  api.registerGatewayMethod(METHOD, async ({params, respond}: any) => { respond(true, await webSearch(api, params, runtime, app), undefined); }, {scope: 'operator.write'});
}
