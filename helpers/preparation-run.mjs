// One service-started turn in the existing main agent, through the installed Gateway:
// a preparation for an accepted suggestion, a signal review, a profile draft (assistant profile), Find my skills or a routine's run. Each runs in its own
// isolated session with message delivery off. No model/client credentials here.
// Run as a program, it takes one request on stdin and writes its receipt on stdout. handle() is the same call for
// preparation-status-service.mjs, which answers status checks from one long-running process.
import {basename} from 'node:path';
import {gatewayRuntime} from './openclaw-root.mjs';
const scope={scopes:['operator.admin','operator.read','operator.write']};
const USAGE_LIMIT=/usage limit|(?:reached|hit) (?:your|the) [a-z0-9 -]*limit|limit (?:reached|exceeded)|insufficient_quota|quota exceeded|in cooldown|out of (?:credits|usage)/i;
// When a usage limit lifts, from the provider's own words: an epoch (Claude: "limit reached|1761500000"), "in 2h 5m" or
// "try again in 30 minutes" (ChatGPT: "in ~2580 min"), or a clock time "11:12 PM UTC" (the next one). A clock time wins
// over a rounded span next to it ("Next reset in 3 days, Nov 25 at 8:33 AM UTC": 3 days from now was 7 hours late). Only the time is kept, never the text.
function resetAt(text, now=Date.now()){
  const epoch=text.match(/\|(\d{10})\b/);
  if(epoch)return Number(epoch[1]);
  const clock=text.match(/reset(?:[^0-9|]|\d+\s*(?:days?|hours?|hrs?|minutes?|mins?)\b){0,40}?(?:([A-Z][a-z]{2,8}\.? \d{1,2}),?\s+(?:at\s+)?)?(\d{1,2}):(\d{2})\s*(AM|PM)?\s*(UTC|GMT)?/i);
  if(clock)return clockAt(clock, now);
  const span=text.match(/\b(?:in|after)\s+~?((?:\d+\s*(?:days?|d|hours?|hrs?|h|minutes?|mins?|m|seconds?|secs?|s)\b[\s,]*(?:and\s+)?)+)/i);
  if(span){
    let seconds=0;
    for(const [,n,unit] of span[1].matchAll(/(\d+)\s*([a-z]+)/gi)){
      const u=unit.toLowerCase();
      seconds+=Number(n)*(u.startsWith('d')?86400:u.startsWith('h')?3600:u.startsWith('m')?60:1);
    }
    if(seconds>0)return Math.round(now/1000)+seconds;
  }
  return null;
}
function clockAt(clock, now){
  let hours=Number(clock[2])%12+(/pm/i.test(clock[4]||'')?12:0);
  if(!clock[4])hours=Number(clock[2]);
  const at=new Date(now);at.setUTCHours(hours,Number(clock[3]),0,0);
  if(clock[1]){const year=new Date(now).getUTCFullYear(),away=d=>Math.abs(d.getTime()-now);  // the year that puts it nearest: "Jan 2" read on December 30 is next year's
    const day=[year,year+1,year-1].map(y=>new Date(`${clock[1]} ${y} 00:00 UTC`)).reduce((a,b)=>away(b)<away(a)?b:a);
    if(!Number.isNaN(day.getTime()))at.setUTCFullYear(day.getUTCFullYear(),day.getUTCMonth(),day.getUTCDate());}
  while(at.getTime()<=now)at.setUTCDate(at.getUTCDate()+1);
  return Math.round(at.getTime()/1000);
}
// Retain useful failure categories, never raw provider text, endpoints or parameters.
function failure(result,status){
  const effective=result?.terminalReceipt?.effective;
  const route=typeof effective?.provider==='string' && /^[a-z0-9-]{1,40}$/.test(effective.provider) &&
    typeof effective.model==='string' && /^[a-z0-9._:/-]{1,120}$/i.test(effective.model)?{served_model:effective.provider+'/'+effective.model}:{};
  if(status==='ok')return route;
  if(status==='admitted'||status==='pending'||status==='absent')return {};
  // 2026.11.10 projects the lifecycle error as "failed", dropping errorObservation. The terminal error reply
  // carries the Gateway's rendered provider failure. Only classify it on an error, never a successful model reply.
  const reply=status==='error' && result?.error==='failed' && result?.terminalReply?.disposition==='visible'?result.terminalReply.text:null;
  const text=[result?.error?.message,result?.error,result?.errorMessage,result?.summary,reply].filter(v=>typeof v==='string').join(' ');
  let error=status==='timed_out'?'runtime_timeout':status==='aborted'?'runtime_aborted':status==='lost'?'runtime_lost':'runtime_error';
  let phase='runtime';
  if(USAGE_LIMIT.test(text)){
    // The sign-in's usage limit (ChatGPT, Claude), not a short rate limit: the service waits until the reset it names.
    const retryAt=resetAt(text);
    return {error:'usage_limited',error_phase:'model',...(retryAt?{retry_at:retryAt}:{})};
  }
  if(/LLM idle timeout/i.test(text)){error='model_idle_timeout';phase='model';}
  else if(/before_tool_call|PluginInstanceUnavailable|failurePhase[^a-z]*bridge/i.test(text)){error='bridge_error';phase='bridge';}
  // OpenClaw's own words for a limit hide which one it was ("needs a short break", also for ChatGPT's "The usage limit
  // has been reached"): the service reads the plan's usage to tell (model_pacing.note_usage_limit).
  else if(/rate.?limit|\b429\b|needs a short break|asking us to slow down|usage-limit error/i.test(text)){error='rate_limited';phase='model';}
  else if(/ECONNRESET|ECONNREFUSED|ENOTFOUND|EAI_AGAIN|connection (?:reset|closed)|network/i.test(text)){error='connection_error';phase='connection';}
  else if(/timeout|timed out/i.test(text)){error='runtime_timeout';}
  else if(/abort|cancel/i.test(text)){error='runtime_aborted';}
  if(['queue','provider','model','tool','gateway_draining'].includes(result?.timeoutPhase))phase=result.timeoutPhase;
  // A CLI runtime (Claude Code) fails a turn whose final answer is only NO_REPLY this way, after its tool calls ran.
  // Background turns end exactly so: the service judges from what the turn saved (assistant.py review_step).
  const silentEnd=status==='error'&&/^CLI backend returned an empty response\.?$/.test(String(result?.error??'').trim());
  // A generic runtime error keeps a short reason from a fixed list, for the service log (never the text itself).
  // Its words first; else OpenClaw's own failover class for the turn (its wait result's errorObservation), which it
  // keeps also when the words are only "LLM request failed." (2026-11-27: every review on two Machines whose Claude
  // sign-in had lapsed reported "unclassified", and nothing said it was the sign-in).
  const failover=result?.errorObservation?.failoverReason??result?.failoverReason;
  const reason=error==='runtime_error'&&!silentEnd?(REASONS.find(([pattern])=>pattern.test(text))?.[1]||
    (typeof failover==='string'&&Object.hasOwn(FAILOVER,failover)?FAILOVER[failover]:'unclassified')):null;
  return {error,error_phase:phase,...(silentEnd?{silent_end:true}:{}),...(reason?{reason}:{}),
    ...(['provider_overloaded','provider_error'].includes(reason)?route:{})};
}
// OpenClaw's failover classes (FAILOVER_REASONS) that name a reason of ours; the others stay unclassified.
const FAILOVER={auth:'auth_failed',auth_permanent:'auth_failed',session_expired:'auth_failed',billing:'billing',
  overloaded:'provider_overloaded',server_error:'provider_error',route_unavailable:'provider_error',
  context_overflow:'context_overflow',model_not_found:'model_unavailable'};
// Kept in sync with REVIEW_REASONS in machine/runs/preparation_state.py.
const REASONS=[
  [/live runtime limit|runtime limit \(\d+\) reached/i,'mcp_runtime_limit'],
  [/context (?:window|length|overflow)|maximum context|too many tokens|prompt is too long/i,'context_overflow'],
  [/unknown model|model[^.]{0,40}not (?:found|available|allowed|supported)/i,'model_unavailable'],
  // Claude Code signed out ("Not logged in · Please run /login", "Failed to authenticate: OAuth session expired and
  // could not be refreshed", an expired OAuth token: SIGNED_OUT in machine/claude_signin.py, held to the same texts by
  // tests/test_claude_signin.py) and OpenClaw's own words for a sign-in it can't use ("Re-authenticate with: …",
  // "could not materialize selected auth profile")
  [/unauthori[sz]ed|\b40[13]\b|forbidden|invalid api key|authentication|failed to authenticate|sign in again|not signed in|not logged in|run \/login|re-?authenticate|selected auth profile|(?:oauth|access) (?:token|session) (?:has )?(?:expired|been revoked)|expired and could not be refreshed|sign in to chatgpt again|\btoken_expired\b/i,'auth_failed'],
  [/credit balance|billing|payment required|\b402\b/i,'billing'],
  [/no (?:api key|credentials|auth profile)|missing (?:api key|credentials)/i,'auth_missing'],
  [/server_is_overloaded|overloaded_error|servers are (?:currently )?overloaded|AI service is (?:temporarily )?overloaded|\bis overloaded right now\.|\boverloaded\. Please try again later\.|AI service is busy\. Please try again in a moment, or choose another model\./i,'provider_overloaded'],
  [/\b(?:HTTP|status)[ :=]*(?:code[ :=]*)?5\d\d\b|\b529\b|internal server error|bad gateway|service unavailable|\bis having issues right now\. Please wait a moment before trying again\.|AI service is having trouble\. Please try again in a moment\./i,'provider_error'],
  [/consecutive identical tool failures|openclaw_repeated_tool_error/i,'repeated_tool_error'],
];
// Every Gateway session keeps its own MCP connections until it is stopped or reset, and the Gateway holds at most 256
// (2026-10-30: past that every new turn failed, reviews stalled for hours). A review, profile, skills or routine session is
// used for exactly one run, so once that run is over its connections are released. A preparation's session is a
// to-do's chat and is used again; it is left alone. Best effort: a failed release only means the Gateway keeps it.
const TERMINAL=['ok','error','aborted','timed_out','lost'];
// OpenClaw archives a conversation left alone past its retention (session.maintenance.pruneAfter, 30 days by default) and
// then refuses new work in it until it is restored. A to-do's chat is used again when a new signal reopens the to-do weeks
// later: its turn restores the chat (its history is kept) and starts once more. Before, every start was refused, retried
// each minute until the deadline, while the to-do said it waited for the AI (2026-11-20). A chat that can't be restored
// fails this start (error session_archived: the refusal comes before admission, so nothing runs under its key) instead.
// The Gateway takes a restore (a lifecycle patch) only with the session's current sessionId as expectedSessionId, so a
// chat reset or replaced in the meantime is never restored by mistake: the runner reads it from the session's row first.
// A start that can never succeed, named (start_message.REFUSED): the service ends it instead of retrying it.
const refused=code=>Object.assign(new Error('Start refused: '+code),{refused:code});
// Why a call is unavailable, from a fixed list (start_message.UNAVAILABLE), for the service log: never the text.
const why=error=>OFFLINE.test(String(error?.message || ''))?'offline':error?.name==='GatewayClientRequestError'?'refused':
  error?.unconfirmed?'unconfirmed':/timeout|timed out/i.test(String(error?.message || ''))?'timeout':'other';
const OFFLINE=/ECONNREFUSED|closed|socket/i, ARCHIVED=/is archived\. Restore it/i;
const refusedArchived=error=>error?.name==='GatewayClientRequestError' && ARCHIVED.test(error?.message || '');
// A review reads and reports only through the bridge plugin's assistant_signals. A Gateway that started without the
// bridge (OpenClaw refuses to load a plugin whose files are hard links) still ran every review: the turn had no
// assistant_signals, ended "Done." with nothing claimed, and the next review started the same way, minutes later.
// So a review starts only while the Gateway's own health lists its loaded plugins with the bridge in them; without it
// the start fails as bridge_missing, and the service backs off. Health not answering, or no list, proves nothing:
// the start goes as before.
const BRIDGE='personal-assistant-bridge';
async function bridgeMissing(callGatewayFromCli){
  try {
    const loaded=(await callGatewayFromCli('health',{timeout:'10000'},{},{scopes:['operator.read']}))?.plugins?.loaded;
    return Array.isArray(loaded) && loaded.length>0 && !loaded.includes(BRIDGE);
  } catch { return false; }
}
// One request ({action, kind, job_id, ...}) through callGatewayFromCli: its receipt. Throws on an invalid request, as the
// program always did (it exits non-zero: the service's runner_failed). Nothing outside the request is kept between calls.
export async function handle(request, callGatewayFromCli){
const kind=request.kind || 'preparation';
if (!/^[a-f0-9]{32}$/.test(request.job_id || '') || !['start','status','stop'].includes(request.action) || !['preparation','review','profile','skills','routine'].includes(kind)) {
  throw new Error('Invalid request');
}
const session={preparation:'agent:main:assistant-review-preparation-', review:'agent:main:assistant-review-signals-', profile:'agent:main:assistant-review-profile-', skills:'agent:main:assistant-review-skills-', routine:'agent:main:assistant-review-routine-'}[kind];
const sessionId=request.session_job_id || request.job_id;
if (!/^[a-f0-9]{32}$/.test(sessionId) || (kind!=='preparation' && sessionId!==request.job_id)) throw new Error('Invalid session');
// Do it turns make and test real changes (2026-10-13), so they get as long as a review.
const runSeconds={preparation:1200, review:1200, profile:900, skills:900, routine:900}[kind];
async function release(status){
  if (kind==='preparation' || !TERMINAL.includes(status)) return;
  try { await callGatewayFromCli('sessions.abort',{timeout:'15000'},{key:session+sessionId,agentId:'main',clearQueued:true},scope); } catch {}
}
async function restore(){
  const row=await callGatewayFromCli('sessions.describe',{timeout:'15000'},{key:session+sessionId,agentId:'main'},scope);
  const current=(row?.session ?? row)?.sessionId;
  if (typeof current!=='string' || !current) throw new Error('Archived session not found');
  await callGatewayFromCli('sessions.patch',{timeout:'15000'},{key:session+sessionId,archived:false,expectedSessionId:current},scope);
}
async function unarchived(call){
  try { return await call(); }
  catch (error) {
    if (!refusedArchived(error)) throw error;
    try { await restore(); }
    catch (failed) { if (!OFFLINE.test(String(failed?.message || ''))) failed.archived=true; throw failed; }
    try { return await call(); }
    catch (again) { if (refusedArchived(again)) again.archived=true; throw again; }  // any other failure: as before
  }
}
try {
  let result;
  if (request.action==='start') {
    // Refused before any Gateway call, the same on every retry: nothing ran, so this start is over as what it is.
    // In characters, as PROMPT_LIMIT (machine/app/preparation.py) counts them: an emoji is one, not two.
    if (typeof request.message!=='string' || !request.message.trim()) throw refused('invalid_request');
    if (Array.from(request.message).length>60000) throw refused('prompt_too_long');
    // Images the owner added to their chat message (machine/chat_files.py): sent to the model as images. Other files are in
    // the run's attachments folder, named in the message.
    const IMAGE=/^image\/(?:png|jpeg|gif|webp)$/;
    const attachments=Array.isArray(request.attachments)?request.attachments:[];
    if (attachments.length>5 || attachments.some(a=>a?.type!=='image' || !IMAGE.test(a.mimeType||'') || typeof a.fileName!=='string' ||
        a.fileName.length>200 || typeof a.content!=='string' || a.content.length>7*1024*1024 || !/^[A-Za-z0-9+/]*={0,2}$/.test(a.content)) ||
        attachments.reduce((n,a)=>n+a.content.length,0)>20*1024*1024) throw refused('invalid_attachments');
    if (kind==='review' && await bridgeMissing(callGatewayFromCli)) throw refused('bridge_missing');
    // Fast (assistant.py chat_turn_fast, chat_model.py): the session's speed, set just before the turn. true for a turn
    // the person waits on in a to-do chat with Fast on; false sets a session that ran fast back to standard, and when
    // that can't be done the turn doesn't start (unavailable: tried again in a minute), so background work never runs
    // fast. OpenClaw sends each provider's own fast option (OpenAI service_tier priority, Codex fast, Anthropic speed fast).
    let speed;
    if (kind==='preparation' && typeof request.fast==='boolean') {
      try {
        await unarchived(()=>callGatewayFromCli('sessions.patch',{timeout:'15000'},{key:session+sessionId,fastMode:request.fast},scope));
        speed=request.fast?'fast':'standard';
      } catch (error) {
        if (!request.fast) throw error;
        speed='unavailable';  // this turn runs at standard speed
      }
    }
    // Tool servers this run goes without (machine/app/tool_servers.py): the session's own switch, set just before the turn.
    // The list is the whole of it; an empty one puts every server back. A Gateway that refuses the switch runs the turn
    // with every server; one that doesn't answer is tried again like any start, so a run never misses one it asked for.
    let servers;
    if (kind==='preparation' && Array.isArray(request.servers_off)) {
      const off=request.servers_off.filter(n=>typeof n==='string' && n && n.length<=200).slice(0,50);
      try {
        await unarchived(()=>callGatewayFromCli('sessions.patch',{timeout:'15000'},{key:session+sessionId,agentId:'main',
          toolOverrides:off.length?{mcpServers:Object.fromEntries(off.map(n=>[n,false]))}:null},scope));
        servers=off.length;
      } catch (error) {
        if (error?.name!=='GatewayClientRequestError' || error.archived) throw error;
        // The Machine itself is among them (machine/own_address.py): a run never has it as a tool server
        if (Array.isArray(request.servers_never) && request.servers_never.length) throw refused('own_server');
        servers='refused';
      }
    }
    result=await unarchived(()=>callGatewayFromCli('agent',{timeout:'20000'}, {
      agentId:'main', sessionKey:session+sessionId,
      message:request.message, idempotencyKey:request.job_id, timeout:runSeconds,
      ...(kind==='preparation' && request.background===true ?
          {inputProvenance:{kind:'internal_system',sourceTool:'machine-background'}} : {}),
      ...(kind==='preparation' && typeof request.browsing_context==='string' &&
          Array.from(request.message + request.browsing_context).length<=60000 ? {extraSystemPrompt:request.browsing_context}:{}),
      deliver:false, disableMessageTool:true,
      // Every Machine run, a preparation and the to-do chat that shares its session included, gets OpenClaw's smaller
      // prompt (the one for sub-agents: no memory, messaging or reply sections) and none of the workspace's own files
      // (AGENTS.md, SOUL.md, IDENTITY.md, USER.md, BOOTSTRAP.md): the plugin gives it USER.md and its instructions itself
      // (review-recovery.ts; PREPARATION.md for a preparation). The owner's own rules on how drafts come out belong in
      // USER.md or in what they tell a to-do's chat, which every run gets; the owner's own OpenClaw chat keeps the rest.
      promptMode:'minimal', bootstrapContextMode:'lightweight',
      ...(attachments.length?{attachments:attachments.map(a=>({type:'image', mimeType:a.mimeType, fileName:a.fileName, content:a.content}))}:{}),
      // Background work never runs on the costliest model: the service names the one to use instead (assistant.py
      // background_model), only one the owner's model allowlist allows.
      // An owner's chat turn gets the model and thinking level picked for it (assistant.py chat_turn_args, chat_model.py).
      ...(typeof request.provider==='string' && typeof request.model==='string' &&
          /^[a-z0-9][a-z0-9._-]{0,39}$/.test(request.provider) && /^[a-z0-9._:/-]{1,120}$/i.test(request.model) ? {provider:request.provider, model:request.model}:{}),
      ...(typeof request.thinking==='string' && /^(off|minimal|low|medium|high|xhigh|adaptive|max|ultra)$/.test(request.thinking) ? {thinking:request.thinking}:{}),
    },scope));
    if (result?.runId!==request.job_id) throw Object.assign(new Error('Unconfirmed admission'),{unconfirmed:true});
    return {run_id:request.job_id,status:'admitted',...(speed?{fast:speed}:{}),...(servers===undefined?{}:{servers_off:servers})};
  } else if (request.action==='stop') {
    // After the normal runtime plus an outage grace period, stop only our exact
    // isolated turn. A successful no-active-run receipt also reconciles a run
    // lost in a Gateway restart. Unknown/failed responses never release custody.
    result=await callGatewayFromCli('sessions.abort',{timeout:'15000'}, {
      key:session+sessionId, agentId:'main', runId:request.job_id, clearQueued:true,
    },scope);
    const stopped=result?.ok===true && !result?.warning && result?.status==='aborted' && result?.abortedRunId===request.job_id;
    const absent=result?.ok===true && !result?.warning && result?.status==='no-active-run' && !result?.abortedRunId;
    let status=absent?'lost':'unavailable', outcome;
    if (stopped) {
      outcome=await callGatewayFromCli('agent.wait',{timeout:'15000'}, {runId:request.job_id,timeoutMs:0},scope);
      // Cancellation was admitted, but don't claim the old runtime has finished
      // until its terminal outcome (or the next exact no-active-run receipt).
      // A preparation is stopped only when it is no longer wanted or ran past its time; recorded as aborted, not as the
      // model timing out. Reviews keep timed_out: their tries and back-off count it.
      status=outcome?.endedAt && ['ok','error','aborted','timeout'].includes(outcome?.status) ? (kind==='preparation'?'aborted':'timed_out'):'pending';
    }
    await release(status);
    return {run_id:request.job_id,status,...failure(outcome,status)};
  } else {
    result=await callGatewayFromCli('agent.wait',{timeout:'15000'}, {runId:request.job_id,timeoutMs:0},scope);
    let status=['ok','error','aborted'].includes(result?.status)?result.status:
        result?.status==='timeout' && result?.endedAt ? 'timed_out':'pending';
    // A Gateway crash or restart ends a run without a terminal state for its id (restart recovery resumes the
    // session under a new run id). Once the run is past the queue, an exact session row whose complete set of
    // active runs doesn't hold ours proves it is gone. Omitted or null ids prove nothing: keep waiting.
    // A review's session is its own (one run each): another run active in it is restart recovery carrying on this
    // review (the service binds it to this run), so it is still pending. Gone with nothing running there is "absent",
    // not lost yet: recovery resumes the session within about a minute of the Gateway's start, and the service waits
    // for that before it stops the run (machine/app/review.py review_step, RESTART_RECOVERY_SECONDS). Nothing is released then.
    if (status==='pending' && request.probe===true) {
      try {
        const row=await callGatewayFromCli('sessions.describe',{timeout:'15000'},{key:session+sessionId,agentId:'main'},scope);
        const ids=(row?.session ?? row)?.activeRunIds;
        if (Array.isArray(ids) && !ids.includes(request.job_id)) {
          if (kind==='review') status=ids.length?'pending':'absent';
          else { status='lost'; result={error:'run not active in its session (Gateway restart?)'}; }
        }
      } catch {}  // unknown: stay pending
    }
    await release(status);
    return {run_id:request.job_id,status,...failure(result,status)};
  }
} catch (error) {
  // An admission timeout is ambiguous. A "submit a new turn" reply means this
  // key can't be admitted again, but it isn't proof the old execution ended.
  // Reconcile that exact run before allowing a fresh key or external work.
  // The same for "idempotency key conflicts with the accepted input" (OpenClaw 2026.11.2): this key was accepted with other
  // content, refused for good, so retrying it only waits out the deadline (2026-11-09: a to-do sat 44 minutes in starting).
  // The service sends the same content under one key (preparation_state.same_start); this is the backstop.
  let ended=false;
  if (request.action==='start' && error?.name==='GatewayClientRequestError' &&
      /submit a new turn|idempotency key conflicts with the accepted input/i.test(error?.message || '')) {
    try {
      const prior=await callGatewayFromCli('agent.wait',{timeout:'15000'},{runId:request.job_id,timeoutMs:0},scope);
      ended=!!prior?.endedAt && ['ok','error','aborted','timeout'].includes(prior?.status);
      if (!ended) {
        const stopped=await callGatewayFromCli('sessions.abort',{timeout:'15000'},
          {key:session+sessionId,agentId:'main',runId:request.job_id,clearQueued:true},scope);
        ended=stopped?.ok===true && !stopped?.warning && stopped?.status==='no-active-run' && !stopped?.abortedRunId;
        if (!ended && stopped?.ok===true && !stopped?.warning && stopped?.status==='aborted' && stopped?.abortedRunId===request.job_id) {
          const outcome=await callGatewayFromCli('agent.wait',{timeout:'15000'},{runId:request.job_id,timeoutMs:0},scope);
          ended=!!outcome?.endedAt && ['ok','error','aborted','timeout'].includes(outcome?.status);
        }
      }
    } catch {}  // keep the same key/custody when the status check is unavailable
  }
  // offline: the Gateway itself can't be reached (down after a reboot, mid-restart), the same test as chat-history-run.mjs.
  // A start that gets this waits for it to come back, up to a whole run's deadline (preparation.py preparation_run_step).
  return ended?{run_id:request.job_id,status:'lost',error:'runtime_lost',error_phase:'runtime'}:
    error?.archived?{run_id:request.job_id,status:'error',error:'session_archived',error_phase:'session'}:
    error?.refused?{run_id:request.job_id,status:'error',error:error.refused,error_phase:error.refused==='bridge_missing'?'bridge':'runtime'}:
    {run_id:request.job_id,status:'unavailable',reason:why(error)};
}
}

// Run as the program (not imported): by its file name, which stays true through symlinks and spaces in the path.
if (basename(process.argv[1] || '')==='preparation-run.mjs') {
  const {callGatewayFromCli}=await gatewayRuntime();
  let input=''; for await (const chunk of process.stdin) input+=chunk;
  process.stdout.write(JSON.stringify(await handle(JSON.parse(input),callGatewayFromCli)));
}
