import { realpathSync } from 'node:fs';
import { isAbsolute, join, relative, resolve } from 'node:path';
import { DatabaseSync } from 'node:sqlite';

const UUID = /^[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}$/;

function read<T>(path: string, get: (db: DatabaseSync) => T): T {
  const db = new DatabaseSync(path, { readOnly: true });
  try { return get(db); } finally { db.close(); }
}

export function registerGatewayReplyLink(api: any, settings: () => Promise<any>) {
  api.on('reply_payload_sending', async (event: any, ctx: any) => {
    const {runId, sessionKey} = event;
    const agent = typeof sessionKey === 'string' && /^agent:([a-z0-9_-]+):/.exec(sessionKey)?.[1];
    const mid = String(ctx.messageId ?? '');
    if (event.kind !== 'final' || ctx.channelId !== 'telegram' || !agent || typeof runId !== 'string'
        || !UUID.test(runId) || !/^[1-9]\d*$/.test(mid)) return;
    try {
      const config = await settings();
      const owner = String(config.telegram_owner ?? ''), chat = `telegram:${owner}`;
      const account = String(config.telegram_account || 'default');
      if (String(ctx.senderId) !== owner || ctx.conversationId !== chat || ctx.accountId !== account
          || !config.accounts?.some((entry: any) => entry.service === 'gateway')) return;

      // OpenClaw 2026.11.10 has assigned the final queue ID by this hook. Once the send is terminal,
      // it removes the transcript reference from the queue and does not record the run ID for Telegram DMs.
      const root = realpathSync(api.runtime.state.resolveStateDir());
      const paths = read(join(root, 'state/openclaw.sqlite'), db =>
        db.prepare('SELECT path FROM agent_databases WHERE agent_id=? LIMIT 2').all(agent));
      if (paths.length !== 1 || typeof paths[0].path !== 'string') return;
      const path = realpathSync(resolve(root, paths[0].path)), rel = relative(root, path);
      if (!rel || rel.startsWith('..') || isAbsolute(rel)) return;

      const link = read(path, db => db.prepare(`
        SELECT json_extract(n.entry_json,'$.pendingFinalDelivery.deliveries[0].id') AS queue,
               t.session_id AS session, i.event_id AS entry
        FROM session_nodes n JOIN transcript_events t ON t.session_id=n.current_session_id
        JOIN transcript_event_identities i ON i.session_id=t.session_id AND i.seq=t.seq
        WHERE n.session_key=? AND json_extract(n.entry_json,'$.activeWriterRunId')=?
        AND json_extract(n.entry_json,'$.lastRunId')=?
        AND json_extract(n.entry_json,'$.pendingFinalDelivery.createdAt')>=json_extract(n.entry_json,'$.startedAt')
        AND json_extract(n.entry_json,'$.pendingFinalDelivery.context.channel')='telegram'
        AND json_extract(n.entry_json,'$.pendingFinalDelivery.context.accountId')=?
        AND json_extract(n.entry_json,'$.pendingFinalDelivery.context.to')=?
        AND json_extract(n.entry_json,'$.pendingFinalDelivery.context.threadId') IS NULL
        AND json_array_length(n.entry_json,'$.pendingFinalDelivery.deliveries')=1
        AND json_extract(n.entry_json,'$.pendingFinalDelivery.deliveries[0].state')='prepared'
        AND t.seq > (SELECT seq - 120 FROM transcript_events WHERE session_id=n.current_session_id ORDER BY seq DESC LIMIT 1)
        AND t.message_role='assistant' AND json_extract(t.event_json,'$.message.__openclaw.runId')=?
        AND json_extract(t.event_json,'$.message.openclawDelivery.sourceMessageId')=? LIMIT 2
      `).all(sessionKey, runId, runId, account, chat, runId, mid));
      if (link.length !== 1) return;
      const {queue, session, entry} = link[0];
      if (typeof queue !== 'string' || !UUID.test(queue) || !session || !entry) return;
      const links = api.runtime.state.openKeyedStore({namespace:'gateway.telegram-reply', maxEntries:120, defaultTtlMs:86400000});
      await links.registerIfAbsent(queue, [agent, session, entry]);
    } catch { /* Health collection must not change reply delivery. */ }
  });
}
