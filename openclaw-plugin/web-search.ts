// One web search on the owner's ChatGPT sign-in, for the briefing before a first meeting (machine/signin_search.py calls
// it, through the Gateway). A single request of its own: the prompt that module wrote, OpenAI's hosted search as the only
// tool, no session, no other tool, nothing of the owner's in it. OpenClaw makes the request and holds the sign-in.
// OpenClaw's own setting for hosted search (tools.web.search.openaiCodex.enabled) is never used: it adds the search to
// every turn on the model. Here the tool is put into this one request's body, so no chat, review or Do it carries it.
// OpenClaw's completion keeps the reply's text only, not the search's sources or citations: the addresses are the reply's.
// Any operator client of the Gateway can call a method, a turn's shell too (`openclaw gateway call`). Only a signed call
// is taken (the key in the app's data folder), fresh and used once, and only while Look up work contacts is on, as the
// app itself decides it. A turn runs as the same account and could still read the key: turns are not sandboxed, by
// design. So searches are bounded here, in memory and on disk (web-search-state.json beside the key): at most PER_DAY
// a day, and a signature is never taken twice. That bounds the app's own calls and runaway loops. A turn that reads the
// key and also restarts the Gateway can get more, which grants nothing beyond the internet access turns already have.
import {createHmac, timingSafeEqual} from 'node:crypto';
import {readFileSync, renameSync, writeFileSync} from 'node:fs';
import {homedir} from 'node:os';
import {dirname, join} from 'node:path';

const CONFIG_PATH = process.env.ASSISTANT_CONFIG || `${homedir()}/.local/share/personal-assistant/config.json`;
export const METHOD = 'assistant.web_search';
const PROMPT_CHARS = 2000;
const SECONDS = 75;
const SIGNED_SECONDS = 120;  // how old a signed call may be
const CHATGPT = 'openai-chatgpt-responses';
export const PER_DAY = 24;   // searches a day, at most: meeting_prep.PER_DAY turns x 4 searches each
const USED_MAX = 500;        // signatures kept, at most (each for 2 x SIGNED_SECONDS)

function config(): any {
  try { return JSON.parse(readFileSync(CONFIG_PATH, 'utf8')); } catch { return null; }
}

function dataFolder(found: any = config() || {}): string {
  return dirname(String(found.database || `${homedir()}/.local/share/personal-assistant/events.sqlite`).replace(/^~(?=\/|$)/, homedir()));
}

// {day (UTC), count: searches that day, used: {signature: when taken}}, on disk and in this Gateway's memory: the higher
// count and both sets of signatures hold, so deleting or rewriting the file alone resets nothing. A file missing or
// unreadable after this Gateway wrote it counts as a full day.
type State = {day: string; count: number; used: Record<string, number>};
const statePath = () => join(dataFolder(), 'web-search-state.json');
const memory: State = {day: '', count: 0, used: {}};
let wrote = false;
const today = (now: number) => new Date(now).toISOString().slice(0, 10);
function readFile(): State | null {
  try {
    const found = JSON.parse(readFileSync(statePath(), 'utf8'));
    if (typeof found?.day === 'string' && Number.isInteger(found.count) && found.used && typeof found.used === 'object') return found;
  } catch {}
  return null;
}
function readState(now: number): State {
  const day = today(now), file = readFile() || (wrote ? {day, count: PER_DAY, used: {}} : {day: '', count: 0, used: {}});
  const count = Math.max(file.day === day ? file.count : 0, memory.day === day ? memory.count : 0);
  return {day, count, used: {...file.used, ...memory.used}};
}
// Kept in memory, then written whole and renamed into place; false when the file can't be kept (then nothing goes out)
function writeState(state: State): boolean {
  Object.assign(memory, {day: state.day, count: state.count, used: {...state.used}});
  try {
    writeFileSync(statePath() + '.tmp', JSON.stringify(state), {mode: 0o600});
    renameSync(statePath() + '.tmp', statePath());
    wrote = true;
    return true;
  } catch { return false; }
}

// On unless the owner set meeting_prep_signin_search to false (as machine/signin_search.on); a config it can't read: off
function on(): boolean {
  const found = config();
  return !!found && typeof found === 'object' && found.meeting_prep_signin_search !== false;
}

// The app's key (machine/signin_search._key): config's credentials.web-search-key, else web-search.key beside the database
function key(): string {
  const found = config() || {};
  try { return readFileSync(String(found.credentials?.['web-search-key'] || join(dataFolder(found), 'web-search.key')), 'utf8').trim(); } catch { return ''; }
}

// Whether a call is the app's: an HMAC of (at, model, prompt) with its key, made within SIGNED_SECONDS, never taken
// before (kept on disk, so a restart doesn't forget it)
export function signed(params: any, now = Date.now()): boolean {
  const at = params?.at, mac = typeof params?.mac === 'string' ? params.mac : '', secret = key();
  if (!Number.isInteger(at) || Math.abs(now / 1000 - at) > SIGNED_SECONDS || !/^[0-9a-f]{64}$/.test(mac) || secret.length < 32) return false;
  const want = createHmac('sha256', secret).update(`${at}\n${typeof params.model === 'string' ? params.model : ''}\n${params.prompt}`).digest();
  const state = readState(now);
  if (!timingSafeEqual(want, Buffer.from(mac, 'hex')) || mac in state.used) return false;
  const kept = Object.entries(state.used).filter(([, when]) => Number.isFinite(when) && Math.abs(now - when) <= 2 * SIGNED_SECONDS * 1000);
  state.used = Object.fromEntries([...kept.slice(-(USED_MAX - 1)), [mac, now]]);
  return writeState(state);
}

// One search of today's PER_DAY taken, or false when they are spent (or the count can't be kept)
function spend(now = Date.now()): boolean {
  const state = readState(now);  // today's count only
  if (state.count >= PER_DAY) return false;
  state.count += 1;
  return writeState(state);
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
                                app?: (action: string, args: any) => Promise<any>, now = Date.now()): Promise<{ok: boolean; text?: string; reason?: string}> {
  const prompt = typeof params?.prompt === 'string' ? params.prompt.trim() : '';
  const modelRef = typeof params?.model === 'string' && /^openai\/[A-Za-z0-9._:-]{1,120}$/.test(params.model) ? params.model : undefined;
  if (!prompt || prompt.length > PROMPT_CHARS) return {ok: false, reason: 'invalid'};
  if (!on()) return {ok: false, reason: 'off'};
  if (!signed(params, now)) return {ok: false, reason: 'unsigned'};
  if (!await lookupsOn(app)) return {ok: false, reason: 'off'};
  if (!spend(now)) return {ok: false, reason: 'limit'};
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
