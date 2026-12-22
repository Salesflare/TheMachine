// On Included AI each model call says what kind of work it is for, one word in a header, so the control plane can count
// what reviews, drafts and Do its cost (its cloud/included_ai.py PURPOSES). A word it doesn't get counts as unknown;
// nothing else hangs on it. Only where OpenClaw has the `included` provider: elsewhere nothing is registered.
const HEADER = 'X-Machine-Purpose';
const KINDS: Record<string, string> = {signals: 'review', routine: 'routine', profile: 'other', skills: 'other'};
const PREPARED = new Set(['draft', 'do_it', 'change', 'chat']);
const ASK_MS = 1000;
// Session id -> word. OpenClaw loads a plugin more than once, and the provider's hook may run in another load than the run's
const words: Map<string, string> = (globalThis as any).__machineRunPurpose ||= new Map();

export async function purposeOf(ctx: any, call: (action: string, args?: any) => Promise<any>): Promise<string | undefined> {
  const key = String(ctx.sessionKey || '');
  if (key === 'agent:main:main') return 'chat';
  const kind = /^agent:main:assistant-review-(signals|routine|profile|skills|preparation)-/.exec(key)?.[1];
  if (kind !== 'preparation') return kind && KINDS[kind];  // any other session: no word, never a guess
  // A draft made ahead, a Do it, a change and a chat turn share one kind of session: the app knows which this run is
  let timer: any;
  const late = new Promise<any>(done => { timer = setTimeout(() => done({}), ASK_MS); });
  const said = await Promise.race([call('run_purpose', {job_id: ctx.runId}).catch(() => ({})), late]).finally(() => clearTimeout(timer));
  return PREPARED.has(said?.purpose) ? said.purpose : undefined;
}

export function registerPurpose(api: any, call: (action: string, args?: any) => Promise<any>) {
  if (!(api.runtime?.config?.current?.() ?? api.config)?.models?.providers?.included || typeof api.registerProvider !== 'function') return;
  api.on('before_model_resolve', async (_event: any, ctx: any) => {
    if (!ctx.sessionId) return;
    words.delete(ctx.sessionId);  // never the word of the session's earlier run
    const word = await purposeOf(ctx, call);
    if (word) words.set(ctx.sessionId, word);
    if (words.size > 200) words.delete(words.keys().next().value!);
  });
  api.registerProvider({id: 'included', label: 'Included AI', auth: [],
    resolveTransportTurnState: (ctx: any) => {
      const word = words.get(ctx.sessionId);
      return word ? {headers: {[HEADER]: word}} : undefined;
    }});
}
