// What stays of ours in an OpenClaw that is the owner's alone (`assistant openclaw unused`): keys that a tool printed are
// blanked in its chats, and with `block_key_files` on, no run of theirs reads the files with sign-in keys. The same code as
// in the whole plugin (the folder above), which goes out then; `assistant openclaw back` swaps the two again.
import { readFileSync } from 'node:fs';
import { homedir } from 'node:os';
import { KEY_FILE_REFUSAL, readsKeyFile } from './key-files.ts';
import { registerSecretRedaction } from './secret-redaction.ts';

const CONFIG = process.env.ASSISTANT_CONFIG || `${homedir()}/.local/share/personal-assistant/config.json`;
const WORKSPACE = process.env.OPENCLAW_WORKSPACE || `${homedir()}/.openclaw/workspace`;
let last: any = {};  // one that can't be read just now leaves the last good one in place
function ours(): any {
  try {
    const found = JSON.parse(readFileSync(CONFIG, 'utf8'));
    if (found && typeof found === 'object' && !Array.isArray(found)) last = found;
  } catch {}
  return last;
}

// As toolRunner in openclaw-plugin/review-recovery.ts: these only start a tool, and that one comes by here itself.
const plain = (name: string) => String(name || '').replace(/^openclaw_*/, '');
const RUNNERS = new Set(['tool_search', 'tool_describe', 'tool_call', 'dispatch_action']);
const runner = (event: any, ctx: any) => event.toolKind === 'code_mode_exec' || ctx.toolKind === 'code_mode_exec' || RUNNERS.has(plain(event.toolName)) ||
  (plain(event.toolName) === 'wait' && Object.keys(event.params || {}).join() === 'runId' && typeof event.params.runId === 'string');

export default {
  id: 'the-machine-keep',
  name: 'The Machine: keys stay private',
  description: 'Blanks keys in saved chats and keeps AI runs off the files with sign-in keys; no tools, chats or runs.',
  register(api: any) {
    registerSecretRedaction(api);
    const workspace = (ctx: any) => {
      try { return String(ctx.agentId && api.runtime?.agent?.resolveAgentWorkspaceDir?.(api.runtime.config?.current?.() ?? api.config ?? {}, ctx.agentId) || WORKSPACE); } catch { return WORKSPACE; }
    };
    api.on('before_tool_call', async (event: any, ctx: any) => {
      const config = ours();
      if (config.block_key_files === true && !runner(event, ctx) && await readsKeyFile(plain(event.toolName), event.params, workspace(ctx), config))
        return { block: true, blockReason: KEY_FILE_REFUSAL };
    });
  },
};
