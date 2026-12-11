"""The OpenClaw Gateway's log as a source (Machine health): the journal lines it reads (GatewayJournal), how a line is
classified, one heartbeat event per half hour (gateway_event) and its sync (sync_gateway), which also brings the
service's own errors, the fixes an update set aside and the problems in the computer's own logs (machine/system_logs.py).
Moved out of assistant.py as is."""
import contextlib
import datetime as dt
import json
import re
import sqlite3
import subprocess
from pathlib import Path

import journal_scrub
from machine import system_logs
from machine.config import LOG
from machine.faults import code_version, fault_event
from machine.model_usage import telegram_account
import next_actions
import parked_fixes
from routine_imports import state_path
from sources import NO_PROGRAM, SourceError
from timeutil import local_tz, now


GATEWAY_SIGNALS = (
    # Owner-selected (October 10, 2026): agent runs that ended in an error on Telegram,
    # requests whose hand-off to another session was refused before dispatch, and
    # failed Telegram sends/edits/button answers. Restarts, model retries, memory
    # pressure and other routine Gateway noise are deliberately not collected.
    ('agent_run_failed', 'Agent run ended in an error', re.compile(r'\[telegram\] embedded run agent end: .*\bisError=true\b')),
    ('handoff_failed', 'Request hand-off failed before dispatch',
     re.compile(r'\[tools\] \S+ failed: .*(?:authority closed|authority is no longer active|before dispatch)', re.I)),
    ('telegram_send_failed', 'Telegram send failed',
     re.compile(r'\[telegram\] (?:\w+ failed[:!]|callback handler failed|spooled update \S+ failed)')),
)


GATEWAY_BUCKET = dt.timedelta(minutes=30)  # one review heartbeat
REQUEST_LEAD = dt.timedelta(minutes=5)  # a request can be running before the first logged failure
CACHE_LIMIT = 3000  # OpenClaw's bounded private Telegram message cache


def telegram_messages(config):
    """The owner and their bot's delivered messages, from OpenClaw's existing private chat cache. None if unreadable.
    Use native IDs and direction, never names or the words of a log. Telegram Chats is a separate source.
    """
    owner = str(config.get('telegram_owner') or '')
    if not owner.isdecimal():
        return None
    account = telegram_account(config)
    path = state_path(config).absolute()
    try:
        with contextlib.closing(sqlite3.connect(path.as_uri() + '?mode=ro', uri=True, timeout=.1)) as db:
            # The native key is [cache scope:]bot account:chat:message. Read fields only from this DM, not other chats.
            rows = db.execute("""SELECT entry_key, json_extract(value_json,'$.sourceMessage.message_id'),
                json_extract(value_json,'$.sourceMessage.date'), json_extract(value_json,'$.sourceMessage.from.id'),
                json_extract(value_json,'$.sourceMessage.from.is_bot'), json_extract(value_json,'$.sourceMessage.reply_to_message.message_id'),
                substr(coalesce(json_extract(value_json,'$.sourceMessage.text'),json_extract(value_json,'$.sourceMessage.caption')),1,240)
                FROM plugin_state_entries WHERE plugin_id='telegram' AND namespace='telegram.message-cache'
                AND (entry_key GLOB ? OR entry_key GLOB ?)
                AND CAST(json_extract(value_json,'$.sourceMessage.chat.id') AS TEXT)=?
                AND json_extract(value_json,'$.sourceMessage.chat.type')='private'
                AND json_extract(value_json,'$.sourceMessage.message_thread_id') IS NULL
                LIMIT ?""", (f'{account}:{owner}:*', f'*:{account}:{owner}:*', owner, CACHE_LIMIT + 1)).fetchall()
    except (sqlite3.Error, OSError):
        return None
    if len(rows) > CACHE_LIMIT:
        return None  # incomplete history cannot prove an absence
    return {mid: (stamp, bot == 1, reply, words) for key, mid, stamp, sender, bot, reply, words in rows
            if type(mid) is int and type(stamp) is int and key.rsplit(':', 3)[-3:] == [account, owner, str(mid)]
            and (bot == 1 or str(sender) == owner)}


def telegram_request(messages, occurred_at, metadata):
    """The newest owner message in this alert's window for which we have no evidence of a delivered reply.
    A later bot send after a short burst shows recovery. Telegram's default replies may have no reply-to ID, so
    an unthreaded send after the owner message also makes 'unanswered' unsafe to claim.
    """
    if not messages or not metadata.get('gateway_kind'):
        return None
    first = dt.datetime.fromisoformat(occurred_at)
    last = metadata.get('last_failure_at') or (occurred_at if metadata.get('count') == 1 else None)
    if not last:  # older multi-error buckets do not tell us when the last failure occurred
        return None
    last = dt.datetime.fromisoformat(last).timestamp()
    start = (first - REQUEST_LEAD).timestamp()
    short = last - first.timestamp() < GATEWAY_BUCKET.total_seconds()
    sends = [(mid, stamp, reply) for mid, (stamp, bot, reply, _) in messages.items() if bot]
    if short and any(stamp > last for _, stamp, _ in sends):
        return None
    unthreaded = max((mid for mid, _, reply in sends if reply is None), default=0)
    answered = {reply for mid, _, reply in sends if type(reply) is int and mid > reply}
    mid = max((mid for mid, (stamp, bot, _, words) in messages.items() if not bot and start <= stamp <= last
               and mid > unthreaded and mid not in answered and isinstance(words, str) and words.strip()), default=0)
    if not mid:
        return None
    stamp, _, _, words = messages[mid]
    return {'message_id': mid, 'at': dt.datetime.fromtimestamp(stamp, dt.timezone.utc).isoformat(), 'text': journal_scrub.text(words)}


def add_review_evidence(config, views):
    alerts = [v for v in views if v['kind'] == 'gateway.alert' and not v.get('deleted')]
    if alerts and (messages := telegram_messages(config)):
        for view in alerts:
            if request := telegram_request(messages, view['occurred_at'], view.get('metadata') or {}):
                view['unanswered_telegram_message'] = request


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
                         'last_failure_at': bucket['last_failure_at'],
                         'bucket_minutes': int(GATEWAY_BUCKET.total_seconds() // 60), 'unit': account.get('unit', 'openclaw-gateway.service'),
                         'lines_shown': len(bucket['lines']), 'truncated': more > 0, 'transport': 'journald',
                         'coverage': 'Selected OpenClaw Gateway log lines grouped per kind and half hour; journal retention limits history.'},
            'deleted': False}


def hosted(config):
    """A Machine we host: its config has the control plane's https manage address."""
    return str(config.get('manage_url') or '').startswith('https://')


def sync_gateway(store, config, account, source=None, scan_logs=None, read_failed=None):
    if source is None:
        source = GatewayJournal(account)
        if scan_logs is None:  # the real journal: the computer's own logs too
            scan_logs = lambda: system_logs.scan(watching=store.system_log_recovery_units())
            read_failed = system_logs.failed_units
    state = store.checkpoint(account['id']) or {}
    last = state.get('last_at')
    since = f'@{int(dt.datetime.fromisoformat(last).timestamp())}' if last else f"-{int(account.get('bootstrap_hours', 24))}h"
    try:
        entries = source.read(state.get('cursor'), since)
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
        bucket['last_failure_at'] = at.isoformat()
        if len(bucket['lines']) < 20:
            bucket['lines'].append({'at': at.isoformat(), 'text': gateway_line(message)})
        if source_id not in changed:
            changed.append(source_id)
    events = [gateway_event(account, source_id, buckets[source_id]) for source_id in changed]
    # The Machine's own errors come in through the first Gateway source.
    faults = []
    carries_faults = next((a['id'] for a in config.get('accounts', []) if a.get('service') == 'gateway'), None) == account['id']
    if carries_faults:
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
        if found:
            store.system_log_cards(account['id'], found)
        store.settle_system_log_cards(failed, running, succeeded)
        store.settle_faults(code_version(next_actions.app_dir(config)))
        # the Machine's own changes an update set aside come back as to-dos (parked_fixes.py)
        store.parked_fix_cards(account['id'], parked_fixes.pending(next_actions.app_dir(config)))
        # a changed bridge the nightly update could not put into OpenClaw (machine/bridge_wait.py): one to-do after
        # a few quiet nights, closed once it is in. Self-hosted only: a hosted Machine's agent installs its releases.
        if config.get('database') and not hosted(config):
            store.bridge_wait_card(account['id'], Path(config['database']).expanduser().parent)
    return {'mode': 'incremental', 'events': len(events)}
