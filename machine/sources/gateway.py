"""The OpenClaw Gateway's log as a source (Machine health): the journal lines it reads (GatewayJournal), how a line is
classified, one heartbeat event per half hour (gateway_event) and its sync (sync_gateway), which also brings the
service's own errors, the fixes an update set aside and the problems in the computer's own logs (machine/system_logs.py).
Moved out of assistant.py as is."""
import datetime as dt
import hashlib
import hmac
import json
import re
import sqlite3
import subprocess
from pathlib import Path

from machine import openclaw_off, system_logs
from machine.config import LOG
from machine.faults import code_version, fault_event
from machine.model_usage import telegram_account
from machine.telegram_cache import owner_dm, read_cache, transcript_refs
import next_actions
from machine.setup import parked_fixes
from machine.sources.reading import NO_PROGRAM, SourceError
from machine.timeutil import local_tz, now


GATEWAY_SIGNALS = (
    # Owner-selected (October 10, 2026): agent runs that ended in an error on Telegram,
    # requests whose hand-off to another session was refused before dispatch, and
    # failed Telegram sends/edits/button answers. Restarts, model retries, memory
    # pressure and other routine Gateway noise are deliberately not collected.
    ('agent_run_failed', 'Agent run ended in an error', re.compile(r'\[telegram\] embedded run agent end: .*\bisError=true\b')),
    ('handoff_failed', 'Request hand-off failed before dispatch',
     re.compile(r'\[tools\] \S+ failed: .*(?:authority closed|authority is no longer active|before dispatch)', re.I)),
    ('telegram_send_failed', 'Telegram send failed',
     re.compile(r'\[telegram\] (?:\w+ failed[:!]|telegram final reply failed:|callback handler failed|spooled update \S+ failed)')),
)


GATEWAY_BUCKET = dt.timedelta(minutes=30)  # one review heartbeat
BUCKET_LINES = 20
REPLY_LOOKBACK = dt.timedelta(hours=24)
REPLY_LIMIT = 120
FAILED_RUN = re.compile(r'^(?:\d{4}-\d\d-\d\dT\S+\s+)?\[telegram\] embedded run agent end: '
                        r'runId=([0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}) isError=true(?:\s|$)')


def audit_ref(key_id, key, kind, account, chat, value):
    """OpenClaw's pinned audit ledger stores pseudonyms, not Telegram identities."""
    payload = json.dumps(['openclaw.audit.identity.v1', kind, 'telegram', account, chat, value],
                         separators=(',', ':'), ensure_ascii=False)
    return f"hmac-sha256:v1:{key_id}:{hmac.digest(key, payload.encode(), 'sha256').hex()}"


def telegram_request_key(config, mid):
    key = f"{telegram_account(config)}:{config['telegram_owner']}:{mid}"
    return 'gateway:telegram:' + hashlib.sha256(key.encode()).hexdigest()[:24]


def pending_reply_refs(db, config, since):
    """Keep the exact final-reply reference before OpenClaw replaces the queue row with a tombstone."""
    return db.execute("""
        SELECT id, enqueued_at, json_extract(entry_json,'$.deliveryCompletion.agentId'),
               json_extract(entry_json,'$.deliveryCompletion.sessionId'),
               json_extract(entry_json,'$.preparedBatch.entries[0].payload.channelData.telegram.promptContextSource.transcriptMessageId')
        FROM delivery_queue_entries
        WHERE queue_name='outbound-prepared-v1' AND status='pending' AND channel='telegram'
        AND target=? AND account_id=? AND enqueued_at>=?
        AND json_extract(entry_json,'$.deliveryCompletion.kind')='pending-final'
        AND json_extract(entry_json,'$.session.conversationKind')='direct'
        AND json_extract(entry_json,'$.preparedBatch.sourcePayloadCount')=1
        ORDER BY enqueued_at DESC LIMIT ?
        """, (f"telegram:{config.get('telegram_owner')}", telegram_account(config), since, REPLY_LIMIT)).fetchall()


def terminal_queue_failure(db, queue_id, account_ref, target_ref):
    """A retryable failure or a terminal failure with unknown delivery is not proof."""
    return db.execute("""
        SELECT a.occurred_at FROM delivery_queue_entries q JOIN audit_events a ON a.source_id=?
        WHERE q.queue_name='outbound-prepared-v1' AND q.id=? AND q.status='failed'
        AND a.action='message.outbound.finished' AND a.kind='message' AND a.direction='outbound'
        AND a.channel='telegram' AND a.conversation_kind='direct' AND a.account_ref=? AND a.target_ref=?
        AND a.message_outcome='failed' AND a.status='failed' AND a.result_count=0 AND a.error_code='message_delivery_failed'
        """, (f'message:outbound:queue:{queue_id}:payload:0', queue_id, account_ref, target_ref)).fetchone()


def delivery_candidates(config, account, state):
    """Use the bridge's durable links, or the prior checkpoint for already queued and older-bridge replies."""
    if not config.get('telegram_owner'):
        return []
    at_ms = int(dt.datetime.fromisoformat(now()).timestamp() * 1000)
    since = at_ms - int(REPLY_LOOKBACK.total_seconds() * 1000)
    refs = {key: ref for key, ref in state.get('telegram_reply_refs', {}).items() if ref[0] >= since}
    candidates = {}
    try:
        with read_cache(config) as db:
            rows = db.execute("""
                SELECT q.id,q.failed_at,p.value_json FROM plugin_state_entries p JOIN delivery_queue_entries q ON q.id=p.entry_key
                WHERE p.plugin_id='personal-assistant-bridge' AND p.namespace='gateway.telegram-reply'
                AND p.expires_at>? AND q.queue_name='outbound-prepared-v1' AND q.status='failed' AND q.failed_at>=?
                ORDER BY q.failed_at DESC LIMIT ?
                """, (at_ms, since, REPLY_LIMIT)).fetchall()
            for key, at, raw in rows:
                ref = json.loads(raw)
                if isinstance(ref, list) and len(ref) == 3 and all(isinstance(v, str) and v for v in ref):
                    candidates[key] = (at, ref)
            refs.update({key: ref for key, *ref in pending_reply_refs(db, config, since) if all(ref)})
            refs = dict(sorted(refs.items(), key=lambda pair: pair[1][0], reverse=True)[:REPLY_LIMIT])
            if refs:
                rows = db.execute(
                    "SELECT id,status,failed_at FROM delivery_queue_entries WHERE queue_name='outbound-prepared-v1' "
                    "AND status IN ('pending','failed') AND id IN (SELECT value FROM json_each(?))", (json.dumps(list(refs)),)).fetchall()
                refs = {key: refs[key] for key, _, _ in rows}
                for key, status, at in rows:
                    if status == 'failed' and at is not None:
                        candidates.setdefault(key, (at, refs[key][1:]))
    except (sqlite3.Error, OSError, ValueError):
        pass  # Keep the last references if the native database could not be read.
    state['telegram_reply_refs'] = refs
    recent = sorted(candidates.items(), key=lambda pair: pair[1][0], reverse=True)[:REPLY_LIMIT]
    return [{'account_id': account['id'], 'source_id': 'telegram-reply:' + hashlib.sha256(queue_id.encode()).hexdigest()[:24],
             'kind': 'gateway.alert',
             'occurred_at': dt.datetime.fromtimestamp(at / 1000, dt.timezone.utc).isoformat(),
             'title': 'Telegram reply failed to send', 'body': '',
             'metadata': {'gateway_kind': 'telegram_send_failed', 'failed_delivery': [queue_id, *ref]},
             'deleted': False} for queue_id, (at, ref) in recent]


def linked_inbound(db, run, actor_ref, conversation_ref, account_ref):
    rows = db.execute("""
        SELECT message_ref, MIN(result_count)=0 AND MAX(result_count)=0 AND COUNT(result_count)=COUNT(*)
        FROM audit_events WHERE run_id=? AND action='message.inbound.processed'
        AND kind='message' AND direction='inbound' AND channel='telegram' AND conversation_kind='direct'
        AND actor_type='channel_sender' AND actor_id=? AND conversation_ref=? AND account_ref=?
        GROUP BY message_ref LIMIT 2
        """, (run, actor_ref, conversation_ref, account_ref)).fetchall()
    return rows[0] if len(rows) == 1 else (None, False)


def pending_owner_delivery(db, account, chat):
    # Direct Telegram final replies in this OpenClaw version may have no run ID on the queue row.
    return db.execute("""
        SELECT 1 FROM delivery_queue_entries WHERE status='pending' AND channel='telegram'
        AND account_id=? AND target IN (?, ?) LIMIT 1
        """, (account, chat, chat.removeprefix('telegram:'))).fetchone() is not None


def run_deliveries(db, run, account_ref, target_ref):
    return db.execute("""
        SELECT message_outcome,status,result_count,error_code
        FROM audit_events WHERE run_id=? AND action='message.outbound.finished'
        AND kind='message' AND direction='outbound' AND channel='telegram' AND conversation_kind='direct'
        AND account_ref=? AND target_ref=? LIMIT ?
        """, (run, account_ref, target_ref, BUCKET_LINES + 1)).fetchall()


def all_failed(rows):
    return len(rows) <= BUCKET_LINES and all(
        row == ('failed', 'failed', 0, 'message_delivery_failed') for row in rows)


def reply_evidence(config, rows, *, delivered=False):
    """Exact owner messages behind each alert: verified unanswered for review, positively answered for closure."""
    alerts = {}
    for row in rows:
        if row['kind'] != 'gateway.alert' or row['deleted']:
            continue
        meta = row['metadata']
        meta = meta if isinstance(meta, dict) else json.loads(meta)
        if meta.get('failed_runs') or meta.get('failed_delivery'):
            alerts[row['id']] = meta
    if not alerts or not config.get('telegram_owner'):
        return {}
    owner, account = str(config.get('telegram_owner') or ''), telegram_account(config)
    chat = f'telegram:{owner}'
    try:
        with read_cache(config) as db:
            db.execute('BEGIN')
            identity = db.execute('SELECT key_id,key FROM audit_identity_keys WHERE id=1').fetchone()
            if not identity:
                return {}
            account_ref = audit_ref(*identity, 'account', None, None, account)
            actor_ref = audit_ref(*identity, 'actor', account, None, owner)
            conversation_ref = audit_ref(*identity, 'conversation', account, None, chat)
            target_ref = audit_ref(*identity, 'target', account, None, chat)
            messages = owner_dm(db, config)
            inbound = {audit_ref(*identity, 'message', account, chat, str(mid)): (mid, stamp)
                       for mid, stamp, bot, _, _ in messages if not bot}
            flat = sorted({entry for _, _, bot, reply, entry in messages if bot and reply is None and entry})
            projections = {}
            result = {}
            for eid, meta in alerts.items():
                candidates = []
                delivery = meta.get('failed_delivery')
                if isinstance(delivery, list) and len(delivery) == 4:
                    queue_id, agent, session, entry = delivery
                    projected = transcript_refs(db, config, agent, session, [entry])
                    if (linked := projected.get(entry)) and all(linked) and (
                            delivered or terminal_queue_failure(db, queue_id, account_ref, target_ref)):
                        candidates.append((linked[0], linked[1], agent, session, None))
                for run in meta.get('failed_runs', ())[:BUCKET_LINES]:
                    finished = db.execute("SELECT agent_id,session_id,status FROM audit_events WHERE run_id=? "
                                          "AND action='agent.run.finished' LIMIT 2", (run,)).fetchall()
                    if len(finished) == 1:
                        candidates.append((run, None, *finished[0]))
                matched = set()
                for run, source, agent, session, status in candidates:
                    receipts = run_deliveries(db, run, account_ref, target_ref)
                    if not delivered and not all_failed(receipts):
                        continue
                    message_ref, no_dispatch = linked_inbound(db, run, actor_ref, conversation_ref, account_ref)
                    if (not delivered and not receipts and source is None and not (
                            status in ('failed', 'timed_out') and no_dispatch
                            and not pending_owner_delivery(db, account, chat))):
                        continue
                    message = inbound.get(message_ref)
                    if not message or (source is not None and source != str(message[0])):
                        continue
                    if (agent, session) not in projections:
                        projections[agent, session] = transcript_refs(db, config, agent, session, flat)
                    answered = reply_state(run, message[0], messages, projections[agent, session], receipts)
                    if answered is delivered:
                        matched.add(message)
                if matched:
                    result[eid] = [{'message_id': mid, 'at': dt.datetime.fromtimestamp(stamp, dt.timezone.utc).isoformat()}
                                   for mid, stamp in sorted(matched)]
            return result
    except (sqlite3.Error, OSError, ValueError):
        return {}


def verified_requests(config, rows):
    return reply_evidence(config, rows)


def reply_state(run, mid, messages, refs, receipts):
    """True with delivery proof, None with an ambiguous later post, False with no matching receipt."""
    if any(outcome == 'sent' and status == 'succeeded' and count and count > 0
           for outcome, status, count, _ in receipts):
        return True
    later = [(reply, entry) for other, _, bot, reply, entry in messages if bot and other > mid]
    if any(reply == mid for reply, _ in later):
        return True
    ambiguous = False
    for reply, entry in later:
        if reply is not None:
            continue
        linked = refs.get(entry)
        if not linked or not all(linked):
            ambiguous = True
        elif linked[0] == run or linked[1] == str(mid):
            return True
    return None if ambiguous else False


def add_review_evidence(config, rows, views):
    requests = verified_requests(config, rows)
    for view in views:
        if missed := requests.get(view['id']):
            view['unanswered_telegram_messages'] = missed


def gateway_classify(message):
    for kind, title, pattern in GATEWAY_SIGNALS:
        if pattern.search(message):
            return kind, title
    return None


def gateway_line(message):
    text = re.sub(r'^\d{4}-\d\d-\d\dT\S+\s+', '', message)
    text = re.sub(r'bot\d+:[A-Za-z0-9_-]{20,}', 'bot<redacted>', text)
    text = re.sub(r'(?i)\b(token|secret|password|api[_-]?key|authorization)(["\']?\s*[:=]\s*)\S+', r'\1\2<redacted>', text)
    text = re.sub(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}', '<id>', text)
    return text[:1500]


class GatewayJournal:
    """Read-only journald reader for the OpenClaw Gateway unit."""
    def __init__(self, account):
        self.unit = account.get('unit', 'openclaw-gateway.service')

    def read(self, cursor=None, since=None):
        args = ['journalctl', '--user', '-u', self.unit, '-o', 'json', '--output-fields=MESSAGE', '--no-pager']
        args += ['--after-cursor', cursor] if cursor else ['--since', since]
        try:
            result = subprocess.run(args, capture_output=True, text=True, timeout=120)
        except NO_PROGRAM:
            raise SourceError('gateway:not_installed') from None
        except (OSError, subprocess.TimeoutExpired) as error:
            raise SourceError('journal_unavailable:' + type(error).__name__) from None
        if result.returncode:
            raise SourceError('journal_read_failed')
        entries = []
        for line in result.stdout.splitlines():
            try:
                row = json.loads(line)
                message = row.get('MESSAGE') or ''
                if isinstance(message, list):  # journald encodes non-UTF-8 text as bytes
                    message = bytes(message).decode('utf-8', 'replace')
                at = dt.datetime.fromtimestamp(int(row['__REALTIME_TIMESTAMP']) / 1e6, dt.timezone.utc)
                entries.append((row['__CURSOR'], at, message))
            except (ValueError, KeyError, TypeError):
                raise SourceError('journal_invalid_entry') from None
        return entries


def gateway_event(account, source_id, bucket):
    local = lambda value: dt.datetime.fromisoformat(value).astimezone(local_tz()).strftime('%H:%M:%S')
    lines = [f"{local(line['at'])} {line['text']}" for line in bucket['lines']]
    more = bucket['count'] - len(bucket['lines'])
    if more > 0:
        lines.append(f'… and {more} more like this in the same half hour.')
    title = bucket['title'] + (f" ({bucket['count']}×)" if bucket['count'] > 1 else '')
    return {'account_id': account['id'], 'source_id': source_id, 'kind': 'gateway.alert',
            'occurred_at': bucket['lines'][0]['at'], 'title': title, 'body': '\n'.join(lines),
            'metadata': {'gateway_kind': bucket['kind'], 'count': bucket['count'], 'bucket_start': bucket['start'],
                         'failed_runs': bucket.get('failed_runs', []),
                         'bucket_minutes': int(GATEWAY_BUCKET.total_seconds() // 60), 'unit': account.get('unit', 'openclaw-gateway.service'),
                         'lines_shown': len(bucket['lines']), 'truncated': more > 0, 'transport': 'journald',
                         'coverage': 'Selected OpenClaw Gateway log lines grouped per kind and half hour; journal retention limits history.'},
            'deleted': False}


def hosted(config):
    """A Machine we host: its config has the control plane's https manage address."""
    return str(config.get('manage_url') or '').startswith('https://')


def sync_gateway(store, config, account, source=None, scan_logs=None, read_failed=None):
    apart = openclaw_off.on(config) and not openclaw_off.lean(config)  # its log says nothing about The Machine
    if source is None:
        source = GatewayJournal(account)
        if scan_logs is None:  # the real journal: the computer's own logs too
            scan_logs = lambda: system_logs.scan(watching=store.system_log_recovery_units())
            read_failed = system_logs.failed_units
    state = store.checkpoint(account['id']) or {}
    last = state.get('last_at')
    since = f'@{int(dt.datetime.fromisoformat(last).timestamp())}' if last else f"-{int(account.get('bootstrap_hours', 24))}h"
    if apart:  # and what it wrote meanwhile isn't read when it is used again
        state.update(cursor=None, last_at=now())
    try:
        entries = [] if apart else source.read(state.get('cursor'), since)
    except SourceError:
        if not state.get('cursor'):
            raise
        # A rotated/vacuumed journal invalidates the cursor; resume from the last seen time.
        entries = source.read(None, since)
    buckets = state.get('open_buckets', {})
    changed = []
    for _, at, message in entries:
        found = gateway_classify(message)
        if not found:
            continue
        kind, title = found
        epoch = dt.datetime(1970, 1, 1, tzinfo=dt.timezone.utc)
        start = (epoch + ((at - epoch) // GATEWAY_BUCKET) * GATEWAY_BUCKET).isoformat()
        source_id = f'{kind}:{start}'
        bucket = buckets.setdefault(source_id, {'kind': kind, 'title': title, 'start': start, 'count': 0, 'lines': []})
        bucket['count'] += 1
        if len(bucket['lines']) < BUCKET_LINES:
            bucket['lines'].append({'at': at.isoformat(), 'text': gateway_line(message)})
        if kind == 'agent_run_failed' and (run := FAILED_RUN.match(message)):
            runs = bucket.setdefault('failed_runs', [])
            if len(runs) < BUCKET_LINES and run[1] not in runs:
                runs.append(run[1])
        if source_id not in changed:
            changed.append(source_id)
    events = [gateway_event(account, source_id, buckets[source_id]) for source_id in changed]
    # The Machine's own errors come in through the first Gateway source.
    faults = []
    carries_faults = next((a['id'] for a in config.get('accounts', []) if a.get('service') == 'gateway'), None) == account['id']
    if carries_faults:
        deliveries = [] if apart else delivery_candidates(config, account, state)
        if deliveries:
            with store.connect() as db:
                existing = {r[0] for r in db.execute(
                    'SELECT source_id FROM events WHERE account_id=? AND source_id IN (SELECT value FROM json_each(?))',
                    (account['id'], json.dumps([d['source_id'] for d in deliveries])))}
            new = [d for d in deliveries if d['source_id'] not in existing]
            # The inbound audit can land after the send failed. Keep the journal alert in health until the
            # proof is complete, so an early review cannot consume the only chance to surface the missed reply.
            verified = verified_requests(config, ({**d, 'id': d['source_id']} for d in new))
            events += [d for d in new if d['source_id'] in verified]
            for d in deliveries:
                if d['source_id'] in existing or d['source_id'] in verified:
                    state['telegram_reply_refs'].pop(d['metadata']['failed_delivery'][0], None)
        faults = store.unreported_faults()
        events += [fault_event(account, row, config) for row in faults]
    # The computer's own logs (machine/system_logs.py): read at most every half hour, quietly, through the first Gateway
    # source as with the service's own errors; off with "computer_logs": false. Not on a hosted Machine: its server and
    # every service on it are The Machine team's to keep running, and its own agent reports their trouble to the team
    # (2026-11-10: a Gateway out of memory brought its owner two to-dos about a service they cannot reach).
    found, failed, running, succeeded = [], None, None, None
    last_scan = state.get('computer_logs_at')
    if scan_logs and carries_faults and config.get('computer_logs', True) is not False and not hosted(config):
        try:
            if not last_scan or dt.datetime.fromisoformat(now()) - dt.datetime.fromisoformat(last_scan) >= system_logs.EVERY:
                state['computer_logs_at'] = now()
                scanned = scan_logs()
                failed = scanned.get('failed')
                running, succeeded = scanned.get('running'), scanned.get('succeeded')
                found = system_logs.named(scanned['findings'], config)
            elif read_failed and system_logs.supported()[0]:
                # Reconcile down to-dos on intervening syncs too, without reading the journal again.
                failed = read_failed(unknown=None)
        except Exception as error:  # a bug here never stops the Gateway's own log; it becomes a fault to fix
            LOG.error('computer logs error=%s', type(error).__name__, exc_info=True)
    # Only the last two windows can still grow; older ones are final.
    cutoff = (dt.datetime.fromisoformat(now()) - 2 * GATEWAY_BUCKET).isoformat()
    state.update(mode='incremental', cursor=entries[-1][0] if entries else state.get('cursor'),
                 last_at=entries[-1][1].isoformat() if entries else state.get('last_at'),
                 open_buckets={k: v for k, v in buckets.items() if v['start'] >= cutoff},
                 coverage='OpenClaw Gateway journal from the saved cursor; selected failure kinds only.')
    store.commit_page(account['id'], state, events)
    store.faults_reported(faults)
    if carries_faults:
        store.settle_gateway_reply_cards(config, account['id'])
        if found:
            store.system_log_cards(account['id'], found)
        store.settle_system_log_cards(failed, running, succeeded)
        store.settle_faults(code_version(next_actions.app_dir(config)))
        # the Machine's own changes an update set aside come back as to-dos (machine/setup/parked_fixes.py)
        store.parked_fix_cards(account['id'], parked_fixes.pending(next_actions.app_dir(config)))
        # a changed bridge the nightly update could not put into OpenClaw (machine/bridge_wait.py): one to-do after
        # a few quiet nights, closed once it is in. Self-hosted only: a hosted Machine's agent installs its releases.
        if config.get('database') and not hosted(config):
            store.bridge_wait_card(account['id'], Path(config['database']).expanduser().parent)
    return {'mode': 'incremental', 'events': len(events)}
