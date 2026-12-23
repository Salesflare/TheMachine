import { plainToolName } from './review-recovery.ts';
// While the owner clicks or types in the browser's live view, a run's browser call waits here, before it starts. The switch
// (machine/browser_person.py) holds what a call already sent for a few seconds and then says no, which OpenClaw's browser
// reports as a browser that timed out: a run gave up on a browser that was only in use. A handler of its own, for its own
// time limit: OpenClaw refuses a call whose handler takes longer than 15 seconds, and the other checks keep that.
const TOOLS = new Set(['browser', 'assistant_browser_step']);  // preparation_state.BROWSER_TOOLS
const LOOKS = new Set(['snapshot', 'screenshot', 'text', 'tabs', 'status', 'profiles', 'console', 'errors', 'requests', 'close']);
const RUN = /^agent:main:assistant-review-/;
const WAIT_MS = 80000, ASK_MS = 1000;  // as long as our own engine's tool waits (THEIRS)

export function registerBrowserTurn(api: any, call: (action: string, args?: any) => Promise<any>,
    pause = (ms: number) => new Promise(done => setTimeout(done, ms)), clock = () => performance.now()) {
  api.on('before_tool_call', async (event: any, ctx: any) => {
    if (!RUN.test(ctx.sessionKey || '') || !TOOLS.has(plainToolName(event.toolName))) return;
    const action = String(event.params?.action), tab = ['act', 'navigate', 'upload'].includes(action) ? event.params.targetId : undefined;  // the fast step reads first itself
    const acts = !LOOKS.has(action);  // on a desktop only this tells the app that the focus is the run's
    for (const until = clock() + WAIT_MS; ;) {
      // An older app doesn't know the question, one that restarts doesn't answer: the switch still keeps the two apart
      const said = await call('browser_turn', {acts, ...(tab ? {tab} : {})}).catch(() => undefined);
      if (ctx.signal?.aborted) return;
      if (!said?.theirs) return said?.why ? {block: true, blockReason: String(said.why)} : undefined;
      if (clock() >= until) return {block: true, blockReason: String(said.why)};
      await pause(ASK_MS);
    }
  }, {timeoutMs: WAIT_MS + 35000, priority: 10});  // first: what is checked after it is checked once the call can start
}
