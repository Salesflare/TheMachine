import {FIXTURE, OWNER} from './test-env.mjs';
import assert from 'node:assert/strict';
import {mkdirSync, readFileSync} from 'node:fs';
import {join} from 'node:path';
import {DatabaseSync} from 'node:sqlite';
import {registerGatewayReplyLink} from '../openclaw-plugin/gateway-reply-link.ts';

const pinned = JSON.parse(readFileSync(new URL('./fixtures/openclaw-telegram-delivery.json', import.meta.url)));
const run = pinned.audit[0].run_id;
const source = pinned.transcript[0];
const queue = pinned.queue.id;
const mid = source.event_json.message.openclawDelivery.sourceMessageId;
const sessionKey = 'agent:main:main', chat = `telegram:${OWNER}`;
const path = 'agents/main/agent/openclaw-agent.sqlite';
mkdirSync(join(FIXTURE, 'state'));
mkdirSync(join(FIXTURE, 'agents/main/agent'), {recursive:true});
const state = new DatabaseSync(join(FIXTURE, 'state/openclaw.sqlite'));
state.exec('CREATE TABLE agent_databases(agent_id,path)');
state.prepare('INSERT INTO agent_databases VALUES(?,?)').run('main', path);
state.close();
const db = new DatabaseSync(join(FIXTURE,path));
db.exec(`CREATE TABLE session_nodes(session_key,current_session_id,entry_json);
  CREATE TABLE transcript_events(session_id,seq,message_role,event_json);
  CREATE TABLE transcript_event_identities(session_id,seq,event_id)`);
const entry = {activeWriterRunId:run,lastRunId:run,startedAt:10,
  pendingFinalDelivery:{createdAt:11,context:{channel:'telegram',to:chat,accountId:'default'},deliveries:[{id:queue,state:'prepared'}]}};
db.prepare('INSERT INTO session_nodes VALUES(?,?,?)').run(sessionKey, source.session_id, JSON.stringify(entry));
db.prepare('INSERT INTO transcript_events VALUES(?,?,?,?)').run(source.session_id, source.seq, source.message_role, JSON.stringify(source.event_json));
db.prepare('INSERT INTO transcript_event_identities VALUES(?,?,?)').run(source.session_id, source.seq, source.event_id);

const links = new Map();
let hook;
registerGatewayReplyLink({on(name, handler){assert.equal(name,'reply_payload_sending');hook=handler;},
  runtime:{state:{resolveStateDir:()=>FIXTURE, openKeyedStore:()=>({registerIfAbsent:async (id,ref)=>links.set(id,ref)})}}},
  async ()=>({telegram_owner:OWNER, accounts:[{service:'gateway'}]}));

const event = {kind:'final',runId:run,sessionKey}, ctx = {channelId:'telegram',accountId:'default',conversationId:chat,messageId:mid,senderId:OWNER};
await hook(event, {...ctx, accountId:'another-bot'});
await hook(event, {...ctx, senderId:'1000002'});
await hook(event, {...ctx, messageId:'51'});
await hook(event, {...ctx, conversationId:chat+':topic:1'});
await hook({...event,runId:pinned.transcript[1].event_json.message.__openclaw.runId}, ctx);
assert.equal(links.size,0,'a different bot, message, thread or run cannot bind a send');
await hook(event, ctx);
assert.deepEqual([...links], [[queue,['main',source.session_id,source.event_id]]]);
db.close();
