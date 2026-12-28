"""Reading the owner's accounts: each account's collector with its lock and waits, a connector's sync, and what an
action-only connection may do. Moved out of assistant.App as is. A mixin of assistant.App (APP_MIXINS)."""
import contextlib
import datetime as dt
from decimal import Decimal
import json
import re
import secrets
import sqlite3
import threading
import time

from machine import abilities
from machine.sources import chat_groups
from connectors import ticktick
from machine.sources import enrichment
from machine.graph import core as graph
from machine.sources import imap_mail
from machine.bot import collector as bot_collector
from machine.config import LOG, SIGNIN_ERROR
from machine.faults import db_busy, DB_BUSY_RETRY
from machine.sources.android import feed_backoff, sync_android, sync_android_preferred
from machine.sources import browser_history, imessage, obsidian, phone_app
from machine.sources.calendar import sync_calendar
from machine.sources.connectors import ABILITY_CHECK_SECONDS, BUILT_IN_SERVICES, code_fault, connector_broken, CONNECTOR_HELPERS, forget_connector, load_connector, own_connector, read_window, sync_report_service
from machine.services import PHONE_READ_KINDS
from machine.sources.gateway import sync_gateway
from machine.sources.gmail import sync_gmail
from machine.sources.rows import Skips
from machine.sources import read_gaps
from machine.sources.salesflare import salesflare_progress, sync_salesflare
from machine.sources.slack import (Slack, slack_deleted, slack_error, slack_event, slack_first_import_plan,
                                   slack_asked_turn, slack_interval, slack_next_due, slack_order, slack_page_names, slack_prune,
                                   slack_evidence_threads, slack_read_asked, slack_read_threads, slack_thread_read, slack_limits, slack_read_drop, slack_read_now, slack_read_wait, slack_refused,
                                   slack_set_aside, slack_turn_done, slack_hiccup, READ_NOW_MAX)
from machine.sources.signal_chats import sync_signal
from machine.sources.telegram import sync_telegram
from machine.sources.whatsapp import sync_whatsapp, WhatsApp
from machine.sources.reading import CALENDAR_SERVICES, gog_signed_in_since, MAIL_SERVICES, NOT_SET_UP, outage_backoff, rate_limited, signin_ended, SourceError, transient, upstream_busy
from timeutil import now
from machine.runs import preparation_state
from machine.todos import task_sync
from machine.sources import whatsapp_images
from machine.sources import whatsapp_voice
from machine.owner_error import OwnerError
from machine import peak_work, todo_states


SLACK_ABSENT_MAX = 5  # messages a page no longer had, asked for one by one in a conversation's turn: the rest is found again
SALESFLARE_RESTART_SPREAD = 180  # seconds: team Machines restarted together start their Salesflare rounds apart
RUN_READ_WAIT = 900  # seconds a to-do's run waits for the Slack reads it asked for before a blocker may stand (slack_blocker_check)
RESUME_SLACK_MAX = 7200  # seconds a run waits for those reads to land, asked for all along: then a blocker waits for Try again, an ended run carries on without them


def error_route(error):
    """ route=/accounts/{id}/feed when the source said which endpoint failed (ids masked), else nothing."""
    route = getattr(error, 'route', None)
    return f' route={route}' if route else ''


SALESFLARE_ROUND_SPREAD = 60  # seconds: and a fresh spread each round, so two whose starts landed close drift apart again
# Sources that push (transport: how often the Machine reads on its own): each upload wakes the read (collector_wake)
PUSHED = {phone_app.TRANSPORT: phone_app.READ_SECONDS, browser_history.TRANSPORT: browser_history.READ_SECONDS,
          obsidian.TRANSPORT: 3600, imessage.DESKTOP: 600}  # the desktop app sends each change itself (obsidian_notes): the read finds nothing


SYNC_LOCKS, SYNC_LOCKS_LOCK = {}, threading.Lock()


QUICK_RETRY_SECONDS = 15
FIRST_TRIES = (300, 1800, 7200)  # a new connection whose first reads fail is tried again after these, not only at its usual poll (hours)
BROWSER_BUSY_WAITS = (45, 60)
PHONE_READ_GAP = 300
PHONE_READ_SETTLE = 5
# Gmail: a read is one history.list from the stored cursor (and the identity check, getProfile): about 3 quota units,
# no message fetched when nothing changed. So it reads every minute (gmail_pace), unless the account sets its own
# poll_seconds; after failed reads in a row, and while the night pause holds the checks, every poll_seconds as before.
GMAIL_POLL_SECONDS = 60
GMAIL_SLOW_AFTER = 2  # failed reads in a row
NOT_SET_UP_RETRY = 30  # seconds: an account nobody signed in to yet is read again then (nothing is contacted)
OWN_MIN_POLL = 60  # an own connector can ask to go faster only while it has more to read
OWN_EMPTY_LIMIT = 3  # consecutive continuation rounds without a new or changed stored signal


QUICK_RETRY_MAX = 60  # a Retry-After longer than this waits in the checkpoint instead


SLACK_ROUND_DAYS = 2
SLACK_STUCK_AFTER = 5  # failed tries in a row at one conversation's read before the others get their turn


def slack_read_failed(store, config, account, state, channel, scan, params, error):
    """A conversation's history or replies read failed. True when the sync goes on without it; False when the caller
    raises the error, as for everything about the connection itself: the sign-in, a rate limit (its Retry-After and
    round stay as they are), Slack or the network down. Either way one conversation never keeps the turn for good."""
    label = slack_error(error)
    if (account.get('fair_incremental') and 'known_threads' in scan and
            scan['phase'] == 'threads' and error.category.startswith('network:')):
        # Save the failed frozen thread page, then let other conversations
        # progress. A repeated timeout cannot starve new channel messages.
        channel['deferred_thread'] = {'ts': params['ts'], 'oldest': params['oldest'], 'latest': params['latest'],
                                      'retry_at': time.time() + 600, 'error': str(error)}
        if scan.get('cursor'):
            channel['deferred_thread']['cursor'] = scan['cursor']
        channel.update(last_scan=scan['latest'], threads=scan['known_threads'],
                       next_thread_index=scan['thread_start'] + 1)
        state.pop('scan', None)
        state['index'] = (state['index'] + 1) % len(state['channels'])
        store.commit_page(account['id'], state, [], record_sync=False)
        error.retry_after = 65
    elif label == 'slack_invalid_cursor':
        scan.pop('cursor', None)
        store.commit_page(account['id'], state, [], record_sync=False)
    elif slack_refused(error) or label == 'slack_thread_not_found':
        # Slack refuses this conversation (the owner left it, or was removed): it says so and rests, and the turn
        # moves on. It used to stay the most overdue one, so every sync read it again and no other conversation was
        # read (2026-11-09). A partly read one is never marked complete: its last_scan stays where it was.
        slack_set_aside(config, channel, label)
        slack_read_drop(account['id'], channel['id'])  # a run's ask for it ends here: slack_read says it can't be read
        slack_turn_done(state)
        store.commit_page(account['id'], state, [], record_sync=False)
        LOG.warning('sync account=%s slack conversation set aside type=%s error=%s refused=%d', account['id'],
                    channel.get('type'), label, channel['refused'])
        # With none left that Slack lets it read, the connection itself says so.
        return not all(c.get('error') for c in state['channels'])
    elif slack_hiccup(error):
        # Slack or the network, as far as anyone can tell: the same page again next time. When it keeps failing at
        # this one conversation, the others get their turn and it comes back after its usual rest.
        scan['failed'] = int(scan.get('failed') or 0) + 1
        if scan['failed'] >= SLACK_STUCK_AFTER:
            channel['due'] = time.time() + slack_interval(config, channel)
            slack_read_drop(account['id'], channel['id'])
            slack_turn_done(state)
        store.commit_page(account['id'], state, [], record_sync=False)
    return False


def note_slack_gap(store, config, account, state):
    """After longer than the live window without a good read: what each conversation missed since its own last read is
    read behind the live messages, in history's slow lane (HistoryApp.history_slack). At one read a minute it takes the
    live reads up to days to get round to every conversation, hence SLACK_ROUND_DAYS inside the window."""
    stamp = dt.datetime.fromtimestamp(time.time(), dt.timezone.utc)
    earliest = time.time() - read_gaps.GAP_DAYS * 86400
    read_gaps.outage(store, config, account['id'], stamp, margin_days=SLACK_ROUND_DAYS, state={
        'from': {c['id']: max(earliest, float(c.get('last_scan') or state.get('after') or 0)) for c in state.get('channels') or [] if not c.get('error')}})


def sync_slack(store, config, account, source=None):
    source = source or Slack(config, account)
    source.profile()
    if isinstance(source, Slack):  # its channels' members, once a day each, with the sign-in's own scopes (machine/sources/chat_groups.py)
        chat_groups.refresh('slack', store, config, account, source, now())
    state = store.checkpoint(account['id']) or {}
    if not state:
        state = {'mode': 'bootstrap', 'phase': 'discover', 'channels': [],
                 'after': f'{time.time() - config.get("bootstrap_days", 7) * 86400:.6f}'}
        store.commit_page(account['id'], state, [], record_sync=False)
    note_slack_gap(store, config, account, state)
    if state['phase'] == 'discover':
        params = {'user': account['user_id'], 'types': 'public_channel,private_channel,im,mpim',
                  'exclude_archived': 'true', 'limit': 100}
        if state.get('page_token'):
            params['cursor'] = state['page_token']
        else:
            state['listed'] = []  # every id Slack lists, from the first page on: only a complete list may drop one
        try:
            page = source.get('users.conversations', params)
        except SourceError as error:
            if slack_error(error) == 'slack_invalid_cursor':
                state.pop('page_token', None)
                store.commit_page(account['id'], state, [], record_sync=False)
            raise
        channels = {c['id']: c for c in state['channels']}
        if 'listed' in state:
            state['listed'] += [c['id'] for c in page.get('channels', [])]
        for c in page.get('channels', []):
            if c.get('is_archived'):
                continue
            if bot_collector.the_bot(config, state, c.get('user')):  # the DM with The Machine's own bot
                channels.pop(c['id'], None)
                continue
            # users.conversations is scoped to actual membership. Never join or open DMs.
            kind = 'dm' if c.get('is_im') else 'group' if c.get('is_mpim') else 'channel'
            channels.setdefault(c['id'], {'id': c['id'], 'name': c.get('name') or
                ('My notes' if c.get('user') == account['user_id'] else 'DM ' + c.get('user', c['id'])),
                'type': kind, 'threads': []})
            # Slack Connect: shared with another company. Everything else is the company's own Slack, among colleagues.
            if c.get('is_ext_shared') or c.get('is_pending_ext_shared'):
                channels[c['id']]['external'] = True
            else:
                channels[c['id']].pop('external', None)
        state['channels'] = list(channels.values())
        cursor = page.get('response_metadata', {}).get('next_cursor')
        if cursor:
            state['page_token'] = cursor
        else:
            state.pop('page_token', None)
            state['next_discovery'] = time.time() + 86400
            slack_prune(state, state.pop('listed', None))
            if state['mode'] == 'bootstrap' and 'index' not in state:
                # First import: a cheap look at every conversation first, so the read order follows activity.
                state.update(phase='triage', triage=0)
            else:
                slack_order(state['channels'])
                state.update(phase='scan', index=0)
        store.commit_page(account['id'], state, [])
        return {'mode': state['mode'], 'events': 0, 'more': True}

    if (state['mode'] == 'bootstrap' and state['phase'] == 'scan' and 'step' not in state and not state.get('scan')
            and state.get('channels') and isinstance(source, Slack)):
        # A first import begun in the old name order: the rest of it follows activity. Conversations already read
        # stay read.
        state.update(phase='triage', triage=0)
        store.commit_page(account['id'], state, [], record_sync=False)

    if state['phase'] == 'triage':
        # conversations.info isn't held to Slack's one-read-a-minute limit. A direct message shows its newest
        # message; a channel or group only when you last read it, which stands in for its activity.
        for _ in range(10):
            if state['triage'] >= len(state['channels']):
                break
            channel = state['channels'][state['triage']]
            try:
                info = source.get('conversations.info', {'channel': channel['id']}).get('channel') or {}
            except SourceError as error:
                if not slack_refused(error):
                    store.commit_page(account['id'], state, [], record_sync=False)
                    raise
                info = {}  # one conversation Slack won't show: read with the quiet ones, never holding up the plan
            latest = info.get('latest') if isinstance(info.get('latest'), dict) else {}
            mark = latest.get('ts') if channel['type'] == 'dm' else info.get('last_read')
            try:
                channel['hint'] = float(mark or 0)
            except (TypeError, ValueError):
                channel['hint'] = 0.0
            state['triage'] += 1
        if state['triage'] >= len(state['channels']):
            slack_first_import_plan(config, state)
        store.commit_page(account['id'], state, [], record_sync=False)
        return {'mode': state['mode'], 'events': 0, 'more': True}

    if not state['channels']:
        state.update(mode='incremental', phase='discover')
        store.commit_page(account['id'], state, [], record_sync=False)
        return {'mode': 'incremental', 'events': 0, 'more': False}
    if state['mode'] == 'incremental':
        slack_asked_turn(account, state)
    if state['mode'] == 'incremental' and not state.get('scan') and not slack_next_due(store, config, account, source, state):
        return {'mode': 'incremental', 'events': 0, 'more': False}
    channel = state['channels'][state['index']]
    scan = state.get('scan')
    if not scan:
        # Six-hour overlap catches recent edits; daily retained-window replay catches older
        # edits and thread metadata. No timestamp advances before every page commits.
        owed = not channel.get('last_scan') or time.time() >= channel.get('next_full', 0)
        # A run waits on this read (slack_read_now): only what is new, so it takes one turn or two. The daily replay
        # (a page per turn over the whole window) and the known threads' polling stay for the conversation's own turn.
        asked = state['mode'] == 'incremental' and slack_read_asked(account['id'], channel) is not None
        quick = bool(asked and channel.get('last_scan') and not state.get('step'))
        full = owed and not quick
        # The retained window rolls forward; state['after'] (first install) only bounds it.
        retained = max(Decimal(state['after']),
                       Decimal(f'{time.time() - config.get("bootstrap_days", 7) * 86400:.6f}'))
        oldest = str(retained) if full else str(max(retained, Decimal(channel['last_scan']) - Decimal(21600)))
        latest = f'{time.time():.6f}'
        step = state.get('step')
        if step == 'recent':
            # First import, active conversations: the last day first; the rest of the window comes after.
            oldest, full = str(max(retained, Decimal(f'{time.time() - 86400:.6f}'))), False
            deepen_to = oldest if Decimal(oldest) > retained else None
        elif step == 'deepen' and channel.get('deepen'):
            oldest, latest = str(retained), channel['deepen']
        # Known threads are polled for late replies only while reasonably recent; the
        # list otherwise grows forever and is rewritten on every page commit.
        horizon = time.time() - config.get('slack_thread_retention_days', 30) * 86400
        channel['threads'] = [ts for ts in channel.get('threads', []) if float(ts) >= horizon]
        scan = {'oldest': oldest, 'latest': latest, 'phase': 'history',
                'thread_index': 0, 'threads': list(channel.get('threads', [])), 'full': full}
        if step:
            scan['step'] = step
            if step == 'recent' and deepen_to:
                scan['deepen_to'] = deepen_to
        if asked:
            # The threads its to-do comes from are read along: an answer there is on no page of the conversation
            named = slack_read_threads(account['id'], channel['id'])
            scan.update(asked=True, asked_threads={ts: str(max(retained, Decimal(t['oldest']))) for ts, t in named.items()
                                                   if not t['bare'] or owed})
        fair = account.get('fair_incremental')
        if quick:
            scan.update(known_threads=list(scan['threads']), thread_start=channel.get('next_thread_index', 0), threads=[],
                        quick=True, since=channel['last_scan'], owed=bool(owed or scan['threads'] and not fair))
        elif channel.get('threads_waiting'):
            # Threads left for later on the first pass: read them now over the whole window.
            scan.update(thread_oldest=str(retained), thread_latest=f'{time.time():.6f}')
        elif fair and channel.get('last_scan') and not step:
            # One old thread per channel turn, not its entire retained history.
            # Preserve all known threads and rotate durably on completed scans.
            scan['known_threads'] = list(scan['threads'])
            scan['thread_start'] = channel.get('next_thread_index',0)
            scan['threads'] = []
        state['scan'] = scan
        store.commit_page(account['id'], state, [], record_sync=False)
    if channel.get('absent') and not scan.get('asked'):  # what a run waits for is read first
        return slack_absent_turn(store, account, source, state, channel)
    params = {'channel': channel['id'], 'oldest': scan['oldest'], 'latest': scan['latest'],
              'inclusive': 'true', 'limit': slack_limits(account)['page']}
    if scan['phase'] == 'threads':
        params['ts'] = scan['threads'][scan['thread_index']]
        if params['ts'] in scan.get('asked_threads', ()):
            params['oldest'] = scan['asked_threads'][params['ts']]  # what came after the to-do's own message in it
        elif scan.get('thread_oldest'):
            params.update(oldest=scan['thread_oldest'],latest=scan['thread_latest'])
    if scan.get('cursor'):
        params['cursor'] = scan['cursor']
    gone_thread = False
    try:
        page = source.get('conversations.history' if scan['phase'] == 'history' else 'conversations.replies', params)
        if page.get('has_more') and not page.get('response_metadata', {}).get('next_cursor'):
            raise SourceError('slack_missing_cursor')
    except SourceError as error:
        if slack_error(error) == 'slack_thread_not_found' and scan['phase'] == 'threads':
            # The thread is gone (its first message was deleted): it leaves the list and the conversation reads on.
            # It used to fail the conversation on every turn, with the thread still in its list.
            gone_thread, page = True, {}
            channel['threads'] = [ts for ts in channel.get('threads', []) if ts != params['ts']]
            if params['ts'] in scan.get('known_threads', []):
                scan['known_threads'].remove(params['ts'])
        elif slack_read_failed(store, config, account, state, channel, scan, params, error):
            return {'mode': state['mode'], 'events': 0, 'more': True}
        else:
            raise
    scan.pop('failed', None)
    if state['mode'] == 'incremental':
        slack_note_absent(store, account, channel, scan, params, page)
    names = slack_page_names(store, channel, page.get('messages', []))
    left_out = bot_collector.skipped(store, config, source, account, state, channel, page.get('messages', []))
    skipped = Skips('slack_invalid_message')  # a message it can't take is counted, never failing the channel's page
    def one(raw):
        if raw.get('subtype') == 'message_deleted':
            return store.tombstone(account['id'], channel['id'] + ':' + slack_deleted(raw))
        e = slack_event(account, channel, raw, names)
        ts = e['metadata']['message_ts']
        channel['last_activity'] = max(float(channel.get('last_activity') or 0), float(ts))
        replied = float(raw.get('latest_reply') or scan['latest']) if e['metadata']['reply_count'] else 0
        if scan['phase'] == 'history' and ts in scan.get('asked_threads', ()) and replied <= float(scan['asked_threads'][ts]):
            scan['asked_threads'].pop(ts)  # the page shows it has no reply after the to-do's own message
            slack_thread_read(channel, ts, scan['latest'])
        if replied and ts not in scan['threads']:
            # A quick read follows only the threads with a reply since the last read
            if not scan.get('quick') or replied > float(scan['since']):
                scan['threads'].append(ts)
        if replied and 'known_threads' in scan and ts not in scan['known_threads']:
            scan['known_threads'].append(ts)
        return None if ts in left_out else e  # its thread is still followed
    events = [e for e, _ in skipped.every(page.get('messages', []), one) if e]
    events += bot_collector.came_first(store, config, account)
    cursor = page.get('response_metadata', {}).get('next_cursor')
    if cursor:
        scan['cursor'] = cursor
    else:
        scan.pop('cursor', None)
        if scan['phase'] == 'history':
            scan['phase'] = 'threads'
            if state['mode'] == 'bootstrap' and len(state['channels']) > 1 and scan['threads']:
                # First pass: every conversation's own messages before any thread replies. Slack
                # allows about one read a minute, so one busy channel's threads would otherwise
                # hold up all the others for hours. The next turn of this channel reads them.
                scan['waiting'], scan['threads'] = scan['threads'], []
            elif scan.get('asked'):
                # Its to-do's own threads first, then those the page shows a new reply in (one, when fair)
                own = list(scan.get('asked_threads', ()))
                others = [ts for ts in scan['threads'] if ts not in own]
                scan['threads'] = own + (others[:1] if scan.get('quick') and account.get('fair_incremental') else others)
            elif 'known_threads' in scan:
                known = scan['known_threads']
                selected = scan['threads'][:1]
                if not selected and known:
                    selected = [known[scan['thread_start'] % len(known)]]
                postponed = channel.get('deferred_thread')
                if postponed and time.time() < postponed['retry_at']:
                    selected = []
                if postponed and time.time() >= postponed['retry_at']:
                    scan['threads'] = [postponed['ts']]
                    scan['thread_oldest'], scan['thread_latest'] = postponed['oldest'], postponed['latest']
                    if postponed.get('cursor'):
                        scan['cursor'] = postponed['cursor']
                    selected = scan['threads']
                scan['threads'] = selected
        else:
            if params['ts'] in scan.get('asked_threads', ()):
                slack_thread_read(channel, params['ts'], scan['latest'])
            if gone_thread:
                scan['threads'].pop(scan['thread_index'])
            else:
                scan['thread_index'] += 1
            postponed = channel.get('deferred_thread')
            if postponed and params.get('ts') == postponed['ts']:
                channel.pop('deferred_thread',None)
        if scan['thread_index'] >= len(scan['threads']):
            if scan.get('step') == 'deepen' and channel.get('deepen'):
                # The older part of the window: the newest read (last_scan) stays where it was.
                channel.pop('deepen')
                channel['threads'] = list(dict.fromkeys(channel.get('threads', []) + scan['threads'] + scan.get('waiting', [])))
            else:
                # A read set aside for an asked one (slack_asked_turn) ends after a newer read: last_scan stays the newest
                channel.update(last_scan=max(scan['latest'], channel.get('last_scan') or '0', key=float),
                               threads=scan.get('known_threads', scan['threads'] + scan.get('waiting', [])))
                if scan.get('deepen_to'):
                    channel['deepen'] = scan['deepen_to']
            if scan.get('waiting'):
                channel['threads_waiting'] = True
            elif not scan.get('quick'):
                channel.pop('threads_waiting', None)
            if 'known_threads' in scan and not scan.get('quick'):
                channel['next_thread_index'] = scan['thread_start'] + 1
            channel.pop('error', None)
            channel.pop('refused', None)
            # Thread replies held back on the first pass are read on the very next round, and what seems gone is asked for.
            if not scan.get('owed'):  # a quick read that left the replay or threads: its own turn comes when it did
                channel['due'] = time.time() + (0 if scan.get('waiting') or channel.get('absent') else slack_interval(config, channel))
            if scan['full']:
                channel['next_full'] = time.time() + 86400
            slack_turn_done(state)
    if not state.get('titles_named'):  # once: titles stored before members were named in them
        store.name_slack_titles(account['id'])
        state['titles_named'] = True
    skipped.check().note(state)
    if not state.get('deleted_cleared'):  # once: deleted messages kept as an edit (Store.slack_deleted)
        events += store.slack_deleted(account['id'])
        state['deleted_cleared'] = True
    store.commit_page(account['id'], state, events)
    if isinstance(source, Slack):
        remember_slack_names(store, source, events, state.get('channels') or ())
    more = state['mode'] != 'incremental' or state['index'] != 0 or bool(state.get('scan') or state.get('set_aside')) \
        or any(slack_read_asked(account['id'], c) is not None for c in state.get('channels') or ())  # an ask (a wake) still waits
    return {'mode': state['mode'], 'events': len(events), 'more': more, 'skipped': sum(skipped.values())}


def slack_note_absent(store, account, channel, scan, params, page):
    """Slack never says that a message without replies was deleted: it is just no longer on the page. The stored ones of
    the stretch this page covers that it lacks are asked for one by one (slack_absent_turn) before they count as gone."""
    thread = params.get('ts', '')
    stamps = {str(m.get('ts')) for m in page.get('messages', []) if isinstance(m, dict)}
    of_page = sorted((ts for ts in stamps - {thread} if re.fullmatch(r'\d+\.\d+', ts)), key=float)
    first, last = not params.get('cursor'), not (page.get('response_metadata') or {}).get('next_cursor')
    if not of_page and not (first and last):
        return
    # a conversation comes newest first, a thread oldest first
    down, up = (first, last) if thread else (last, first)
    since, until = params['oldest'] if down else of_page[0], params['latest'] if up else of_page[-1]
    known = channel.get('absent', []) + channel.get('there', [])
    found = [ts for ts in store.slack_absent(account['id'], channel['id'], since, until, stamps, thread) if ts not in known]
    if found:
        channel['absent'] = (channel.get('absent', []) + found)[:SLACK_ABSENT_MAX]


def slack_absent_turn(store, account, source, state, channel):
    """One message a page no longer had, asked for by itself: deleted only when Slack says it isn't there either."""
    ts, events = channel['absent'][0], []
    try:
        source.get('conversations.replies', {'channel': channel['id'], 'ts': ts, 'limit': 1})
    except SourceError as error:
        if slack_error(error) == 'slack_thread_not_found':
            events = [e for e in [store.tombstone(account['id'], channel['id'] + ':' + ts)] if e]
        elif not slack_refused(error):
            raise
    channel['absent'].pop(0)
    if not channel['absent']:
        channel.pop('absent')
    if not events:  # there all the same: not asked again
        channel['there'] = [*channel.get('there', []), ts][-20:]
    store.commit_page(account['id'], state, events, record_sync=False)
    return {'mode': state['mode'], 'events': len(events), 'more': True}


def remember_slack_names(store, source, events, channels=(), per_page=3):
    """Names and emails for the people graph: Slack messages carry only user IDs. A few lookups per
    page (new senders, people they mention, then the people behind known DMs), each once a month; the email joins the
    person to their mail. Whether each is outside the company's own Slack (another company's member through Slack
    Connect, or a guest) is kept too (slack_members): shared_graph.visibility shares on it. Titles with a member's id
    are written again with the name once it is known. Best effort."""
    users = {e['metadata'].get('user_id') for e in events} | {
        m[0] for e in events for m in graph.SLACK_MENTION.findall(str(e.get('body') or ''))} | {
        m[1] for name in [e['metadata'].get('channel_name') for e in events] + [c.get('name') for c in channels]
        for m in [re.fullmatch(r'DM ([UW][A-Z0-9]+)', name or '')] if m}
    owner = source.account.get('user_id')
    users = {u for u in users if u}
    with store.connect() as db:
        known = graph.slack_members_known(db, users)
    wanted = sorted(set(store.names_to_check(['slack:' + u for u in users - {owner}])) | {'slack:' + u for u in users - known})
    named = []
    for identifier in wanted[:per_page]:
        member = identifier.split(':', 1)[1]
        try:
            user = source.get('users.info', {'user': member}).get('user', {})
        except SourceError as error:
            if str(error).startswith('slack_invalid_response'):
                continue  # Slack's answer for this one member made no sense: the others are still looked up
            if not str(error).startswith(('slack_user_not_found', 'slack_user_not_visible')):
                return  # away, or Slack's limit: the rest next page
            user = {'id': member, 'deleted': True}  # an account Slack no longer has
        profile = user.get('profile') or {}
        shown = (profile.get('real_name') or profile.get('display_name') or user.get('real_name')
                 or profile.get('real_name_normalized') or profile.get('display_name_normalized') or user.get('name'))
        person = not user.get('is_bot') and member != owner and not user.get('deleted')
        email = str(profile.get('email') or '').lower()[:320] or None
        if member != owner:  # a person's name and email for the people graph (an app: none, checked once a month)
            real = None if user.get('is_bot') else (profile.get('real_name') or profile.get('display_name') or user.get('real_name'))
            store.remember_name(identifier, real and str(real)[:200], None if user.get('is_bot') else email)
        # who is no person in the graph still has a name to show: an app by its name, the owner as themselves, someone
        # whose account is gone by the name it had, else "a former Slack user"
        label = None if person else (shown or (graph.FORMER_SLACK_USER if user.get('deleted') else None))
        team = source.account.get('team_id')
        outside = bool(user.get('is_stranger') or user.get('is_restricted') or user.get('is_ultra_restricted')
                       or (team and user.get('team_id') and user['team_id'] != team))
        with store.connect() as db:
            graph.remember_slack_member(db, member, outside, now(), label)
        if shown or label:
            named.append(member)
        if member == owner or (user.get('deleted') and not profile):
            continue  # the owner's own picture and facts aren't a contact's
        user = {**user, 'id': user.get('id') or member}
        offer, facts = enrichment.slack_photo(user), enrichment.slack_facts(user)
        if offer or facts:
            with store.connect() as db:
                enrichment.offer_photos(db, [offer], 'slack', now(), known_only=False, account=source.account.get('id')) if offer else None
                enrichment.offer_facts(db, [facts], 'slack', now(), account=source.account.get('id')) if facts else None
    if named and source.account.get('id'):
        store.name_slack_titles(source.account['id'], named)


def sync_source(store, config, account):
    service = account.get('service', 'gmail')
    if service in MAIL_SERVICES:
        return sync_gmail(store, config, account)
    if service in CALENDAR_SERVICES:
        return sync_calendar(store, config, account)
    if service == 'slack':
        return sync_slack(store, config, account)
    if service == 'whatsapp':
        return sync_whatsapp(store, config, account)
    if service == 'telegram':
        return sync_telegram(store, config, account)
    if service == 'signal':
        return sync_signal(store, config, account)
    if service == 'salesflare':
        return sync_salesflare(store, config, account)
    if service == 'gateway':
        return sync_gateway(store, config, account)
    if service == 'android':
        if account['transport'] == phone_app.TRANSPORT:  # The Machine's own app on the phone
            return phone_app.sync_android_app(store, config, account)
        return sync_android_preferred(store, config, account) if account['transport'] == 'openclaw-feed' else sync_android(store, config, account)
    if service == browser_history.SERVICE:  # The Machine's browser extension
        return browser_history.sync(store, config, account)
    if service == obsidian.SERVICE:  # The Machine desktop app, from an Obsidian vault
        return obsidian.sync(store, config, account)
    if account.get('replaced_by') and account['replaced_by'] != account.get('id'):  # an own connector a built-in one took over from (imessage.own_connectors)
        return {'mode': 'incremental', 'events': 0}
    if service == imessage.SERVICE and account.get('transport') in imessage.TRANSPORTS:  # Messages on a Mac
        return imessage.sync(store, config, account)
    plugin = load_connector(service)
    if plugin is None:
        raise SourceError('connector_code' if connector_broken(service) else 'unsupported_service')
    try:
        return plugin.sync(store, config, account, CONNECTOR_HELPERS)
    except ImportError as error:  # an import inside an owner's own connector: its code needs the same update
        if not own_connector(service):
            raise
        LOG.error('own connector %s does not run: %s', service, code_fault(error))
        forget_connector(service)
        raise SourceError('connector_code') from None


def failed_wait(error, row, poll):
    """Seconds until the next read after a failed one, when the source doesn't say: its usual poll. A connection that never
    read yet comes sooner (FIRST_TRIES), unless the service asked for rest. row: its checkpoint before this read."""
    tried = (row['failures'] or 0) if row else 0
    if row and row['last_success'] or tried >= len(FIRST_TRIES) or rate_limited(error) or str(error).endswith('_security_check'):
        return poll
    return min(poll, FIRST_TRIES[tried])


def read_has_more(service, state, own, result=None):
    """An unfinished read, also from just the checkpoint at startup. Some shipped imports predate `more`."""
    result = result or {}
    if result.get('stopped') or state.get('stopped'):
        return False
    if service == ticktick.SERVICE:
        # Coverage controls what a 404 proves, not whether another project slice is waiting.
        return bool(result.get('more') or state.get('project_offset') or not state.get('caught_up'))
    if result.get('more') or state.get('page_token'):
        return True
    if state.get('coverage_complete') is False and (own or not state.get('coverage_gap')):
        return True  # a known gap in Google Meet's history, unlike a pending page, can't be collected
    if own:
        return False
    if state.get('catchup') or (service in ('salesflare', 'google_meet') and state.get('window')):
        return True
    # Todoist can return 'full' for a finished read. Only the task importers save it while work is still pending.
    return state.get('coverage_complete') is not True and (state.get('mode', result.get('mode')) in ('bootstrap', 'resync')
                                                          or state.get('mode') == 'full')


# This Machine's first own activity. Of sync_activity, which grows with every check, the first of each account by its
# index: the earliest of all read the whole index, at each start. `+…>''` names the indexes analyses_newest and
# suggestions_first (machine/store/core.py), as no other query does: theirs keep their plan.
FIRST_ACTIVITY = """
    WITH RECURSIVE synced(account) AS (
        SELECT MIN(account_id) FROM sync_activity
        UNION ALL SELECT (SELECT MIN(account_id) FROM sync_activity WHERE account_id>synced.account) FROM synced WHERE synced.account IS NOT NULL)
    SELECT MIN(t) FROM (SELECT MIN(started_at) t FROM analyses WHERE +started_at>'' UNION ALL SELECT MIN(created_at) FROM suggestions WHERE +created_at>''
        UNION ALL SELECT (SELECT MIN(at) FROM sync_activity WHERE account_id=synced.account) FROM synced
        UNION ALL SELECT MIN(day) FROM sync_daily)"""


class SyncApp:
    ACTIONS = {'slack_read': 'slack_read_action'}  # its other actions are still App.action's own branches

    def run_slack_wait(self, job_id):
        """What a to-do's run asked slack_read for, kept on its run (preparation_runs, so a restart keeps it): first: when
        this run itself first asked (its own clock, never another run's ask); asks: {(account id, channel id): when
        that conversation's read was asked for, by any run: a read started since then has it}; told: when it was told
        to stop waiting; resume: when its blocker began waiting for the reads. None for a run with no row or no ask."""
        if not job_id:
            return None
        with self.store.connect() as db:
            row = db.execute('SELECT slack_wait_at,slack_read_ids,slack_told_at,slack_resume_at FROM preparation_runs WHERE job_id=?',
                             (str(job_id),)).fetchone()
        if not row or row['slack_wait_at'] is None:
            return None
        return {'first': row['slack_wait_at'], 'asks': {(a, c): at for a, c, at in json.loads(row['slack_read_ids'] or '[]')},
                'told': row['slack_told_at'], 'resume': row['slack_resume_at']}

    def note_slack_ask(self, job_id, account_id, channel_id, asked):
        """This run asked for this conversation's read (asked: when that read was asked for). Its clock starts at its own
        first ask; a later ask never moves it. Nothing for a job that isn't a to-do's run."""
        with self.store.connect() as db:
            preparation_state.note_slack_ask(db, job_id, account_id, channel_id, asked, time.time())

    def slack_run_elapsed(self, job_id):
        """Seconds since this run's own first slack_read ask; 0 before it asked."""
        wait = self.run_slack_wait(job_id)
        return max(0.0, time.time() - wait['first']) if wait else 0.0

    def run_threads(self, job_id):
        """The Slack threads a run's to-do comes from (slack_evidence_threads): its reads of their conversations have them."""
        with self.store.connect() as db:
            row = db.execute('SELECT s.event_ids FROM preparations p JOIN suggestions s ON s.id=p.suggestion_id WHERE p.job_id=?',
                             (str(job_id),)).fetchone() if job_id else None
            return slack_evidence_threads(db, json.loads(row[0] or '[]')) if row else {}

    def slack_woken(self, item):
        """Slack told the control plane of a new message in a conversation this Slack sign-in is in (fleet_woken): that
        conversation is read first at the next read Slack allows (slack_read_now), and a resting collector wakes for it.
        Only a conversation this Machine already reads: a wake never adds one. A reply in a thread names its thread,
        which is read along (an older thread's reply is on no page of the conversation's recent history)."""
        from machine.sources import slack_api
        channel_id, thread = str(item.get('conversation') or ''), str(item.get('thread') or '')
        for account in self.config.get('accounts') or ():
            if account.get('service') != 'slack' or not slack_api.key(account) or slack_api.key(account) != item.get('account'):
                continue
            channel = next((c for c in (self.store.checkpoint(account['id']) or {}).get('channels') or () if c.get('id') == channel_id), None)
            if not channel or channel.get('error'):
                continue
            if slack_read_asked(account['id'], channel) is None:
                slack_read_drop(account['id'], channel_id)  # an earlier ask that was read already: ask anew
            since = Decimal(str(channel.get('last_scan') or 0)) - 21600  # with the conversation's own six-hour overlap
            threads = {thread: {'oldest': str(max(Decimal(thread), since)), 'bare': False}} if re.fullmatch(r'\d{9,10}\.\d{6}', thread) else None
            slack_read_now(account['id'], channel_id, threads)
            self.collector_wake(account['id'])

    def slack_waiting_in(self, wait, ask=False):
        """([names], when this run first asked) of the conversations a run_slack_wait asked for that Slack hasn't read
        since. One Slack refused (cannot_read) is no wait: the run says plainly it couldn't read it. ask: ask again for
        the reads still to come (an ask lapses after READ_NOW_MAX and is gone after a restart), so they keep coming
        first while the run's blocker waits for them."""
        names = []
        for (account_id, channel_id), channel in self.slack_still_coming(wait).items():
            if ask:
                slack_read_now(account_id, channel_id)
            names.append(('#' if channel.get('type') == 'channel' else '') + str(channel.get('name') or channel_id))
        return names, (wait['first'] if names else None)

    def slack_still_coming(self, wait):
        """{(account id, channel id): its channel} of a run_slack_wait's asks that Slack hasn't read since (slack_waiting_in).
        One of a Slack connection no longer here (disconnected: its checkpoint stays) is no wait: it never comes."""
        coming = {}
        connected = {a.get('id') for a in self.config.get('accounts') or ()}
        for (account_id, channel_id), at in ((wait or {}).get('asks') or {}).items():
            if account_id not in connected:
                continue
            channel = next((c for c in (self.store.checkpoint(account_id) or {}).get('channels') or () if c.get('id') == channel_id), None)
            if channel and not channel.get('error') and float(channel.get('last_scan') or 0) < at:
                coming[(account_id, channel_id)] = channel
        return coming

    def slack_blocker_check(self, args):
        """Before a run's blocker (preparation_blocked): Slack reads it asked for that are still coming are a wait, never
        a blocker. Slack reads one conversation every few minutes, so a run that asked for two group DMs, waited one
        read's time and found both still reading stopped with "paste the update here", and the to-do showed Stuck
        (2026-11-14). Refused for RUN_READ_WAIT after its first ask: the run ends its turn and carries on by itself once
        the reads are in (slack_park); a blocker after that, or once slack_read told the run to record it
        (waited_enough), stands, and the to-do carries on by itself the same way (resume_slack_reads). Returns the reads
        still coming then."""
        if any(args.get(k) is not None for k in ('connect', 'move_to', 'use_event_ids')):
            return []
        kept = self.run_slack_wait(args.get('job_id'))
        waiting, first = self.slack_waiting_in(kept)
        if waiting and not kept['told'] and time.time() - first < RUN_READ_WAIT \
                and not self.slack_waited_out(args.get('job_id'), self.slack_still_coming(kept)):  # told: slack_read said to record it
            self.slack_park(args.get('job_id'))
            raise ValueError(f"Not recorded: Slack is still reading {', '.join(waiting)} for this run. It reads one "
                             'conversation every few minutes, asked ones first. That is a wait, not a blocker, and never a '
                             'question for the owner: end your turn now. This run carries on by itself in this session once '
                             'they are read. Only a conversation that comes back cannot_read is a blocker: then say '
                             'plainly which one you could not read.')
        return waiting

    def note_slack_blocker(self, job_id, reading, result):
        """A run's blocker stood (preparation_blocked_action): it waits for its Slack reads, kept on its run, when reads
        were still coming or the run was told to stop waiting for them (a read may land between that answer and the
        blocker: then resume_slack_reads starts it again at once)."""
        wait = self.run_slack_wait(job_id)
        if result.get('status') != 'blocked' or not wait:
            return
        with self.store.connect() as db:  # a blocker of another kind (connect, a question) never starts again by itself
            preparation_state.note_slack_resume(db, job_id, time.time() if reading or wait['told'] else None)

    def slack_waited_out(self, job_id, conversations):
        """preparation_state.slack_waited_out for a run: these conversations' reads were waited for enough."""
        if not job_id:
            return False
        with self.store.connect() as db:
            return preparation_state.slack_waited_out(db, job_id, conversations)

    def slack_park(self, job_id):
        """A to-do's run asked for Slack reads still to come: it ends its turn instead of waiting or asking again, and
        carries on by itself in its session once they are in (resume_slack_reads), its to-do Preparing meanwhile.
        Why (2026-11-30): a call that waited for the read cost a model turn every few seconds under OpenClaw's Code
        Mode, where a long call makes the model ask `wait` again and again, each turn resending the whole session."""
        if job_id:
            with self.store.connect() as db:
                preparation_state.park_slack_run(db, str(job_id), time.time())

    def resume_slack_reads(self):
        """A run that waits for its Slack reads carries on by itself once they are in: no Try again to find. One whose
        blocker waits (note_slack_blocker) is tried again, given up RESUME_SLACK_MAX after the blocker (Try again
        stays). One that ended its turn for them (slack_park) carries on in its session once it has ended (Store.
        resume_slack_run), told so, or after RESUME_SLACK_MAX told they never came. Kept on the run, so a restart
        carries on; meanwhile those reads stay asked for. Never a run whose save is held (handled_check): carried on,
        that save would end replaced and its work be done again. Returns the to-dos it started."""
        with self.store.connect() as db:
            parked = db.execute('SELECT r.job_id,r.suggestion_id,r.slack_resume_at,r.finished_at FROM preparation_runs r '
                                'WHERE r.slack_resume_at IS NOT NULL AND r.held IS NULL ORDER BY r.slack_resume_at LIMIT 50').fetchall()
        resumed = []
        for row in parked:
            job_id, suggestion_id = row['job_id'], row['suggestion_id']
            with self.store.connect() as db:
                job = db.execute('SELECT job_id,status FROM preparations WHERE suggestion_id=?', (suggestion_id,)).fetchone()
            live = job and job['job_id'] == job_id and job['status'] in ('starting', 'running')
            if live and not row['finished_at']:
                continue  # still in its turn: it may read them itself, or end it
            waiting, _ = self.slack_waiting_in(self.run_slack_wait(job_id), ask=bool(live or (job and job['job_id'] == job_id and job['status'] == 'blocked')))
            if waiting and time.time() - row['slack_resume_at'] < RESUME_SLACK_MAX and job and job['job_id'] == job_id \
                    and job['status'] in ('starting', 'running', 'blocked'):
                continue
            with self.store.connect() as db:
                preparation_state.note_slack_resume(db, job_id, None)  # ends here, either way
            if live:
                if self.store.resume_slack_run(suggestion_id, job_id, read=not waiting):
                    resumed.append(suggestion_id)
                continue
            if waiting:
                LOG.info('slack read resume given up suggestion=%s', suggestion_id)
                continue
            if not job or job['job_id'] != job_id or job['status'] != 'blocked':
                continue  # tried again, answered or closed in the meantime
            try:
                self.store.decide(suggestion_id, 'retry', '', 'slack-read:' + job_id, 'slack_read')
                resumed.append(suggestion_id)
            except ValueError as error:
                LOG.info('slack read resume skipped suggestion=%s error=%s', suggestion_id, error)
        return resumed

    def slack_read_action(self, name, args, owner_dashboard=False):
        """A to-do's run asks for a Slack conversation's newest messages (assistant_signals slack_read {channel}): through
        the Slack connection, never the browser. Slack allows about one read a minute, so the read happens in the
        collector's next turn, ahead of every other conversation. status: 'read' with the conversation's newest
        collected messages (event_ids, read with events), 'reading' (still to come: ask again), 'cannot_read' (the
        owner isn't in it, or Slack refused), 'not_found' with the conversations there are, or 'not_connected': the run
        then records its blocker with connect:'slack', so the to-do offers Connect Slack. It answers at once, never
        waiting for the read (an older plugin's _wait is ignored): a to-do's run told 'reading' ends its turn and carries
        on by itself in its session once the read is in (slack_park, resume_slack_reads). A run that read the
        conversation before gets only the messages new since then (slack_new_only). Past RUN_READ_WAIT after the run's
        own first ask, 'reading' says to record the blocker, and the to-do carries on by itself the same way.
        Read-only: nothing is joined, opened or marked read."""
        return self.slack_new_only(args, self.slack_read_once(args))

    def slack_new_only(self, args, result):
        """A 'read' for a run that read this conversation before: only the messages new since then (again:true lists
        them all). Its earlier answer is in the session already, and resending it costs the whole context again."""
        run = args.get('job_id')
        if result.get('status') != 'read' or not run:
            return result
        ids = result.get('event_ids') or []
        listed = self.run_reads.before(run, [('slack', result['account_id'], result['channel'])]
                                     + [('slack', result['account_id'], i) for i in ids])
        if ('slack', result['account_id'], result['channel']) not in listed or args.get('again') is True:
            return result
        new = [i for i in ids if ('slack', result['account_id'], i) not in listed]
        return {**result, 'event_ids': new, 'listed_before': len(ids) - len(new),
                'note': ('Nothing new since your last read of it in this run.' if not new else
                         'Only the messages new since your last read of it in this run; read them with events {account_ids:['
                         + json.dumps(result['account_id']) + '], event_ids}.') + ' again:true lists them all.'}

    def slack_read_once(self, args):
        """One look at the conversation slack_read asks for (slack_read_action)."""
        wanted = str(args.get('channel') or '').strip()
        wanted = re.sub(r'^(?:slack:)?#?', '', wanted)
        if not wanted:
            raise ValueError('Give channel: the conversation\'s id (C0…, D0…) or its name (#name)')
        accounts = [a for a in self.config.get('accounts') or [] if a.get('service') == 'slack'
                    and (not args.get('account_id') or a.get('id') == args['account_id'])]
        if not accounts:
            return {'status': 'not_connected', 'connect': 'slack',
                    'note': 'Slack is not connected. Record the blocker with connect:\'slack\': the to-do offers Connect Slack, '
                            'and carries on by itself once it is connected. Never the browser for it.'}
        names = []
        for account in accounts:
            state = self.store.checkpoint(account['id']) or {}
            channels = state.get('channels') or []
            names += ['#' + c['name'] if c.get('type') == 'channel' else c['name'] for c in channels]
            channel = next((c for c in channels if c['id'] == wanted), None) or next(
                (c for c in channels if str(c.get('name') or '').lower() == wanted.lower()), None)
            if not channel:
                continue
            if channel.get('error') and not slack_read_asked(account['id'], channel):
                slack_read_drop(account['id'], channel['id'])
                return {'status': 'cannot_read', 'account_id': account['id'], 'error': channel['error'],
                        'note': 'Slack refused this conversation to their sign-in (they may have left it). Say so plainly '
                                'and ask for what you need from it.'}
            last = float(channel.get('last_scan') or 0)
            asked = slack_read_now(account['id'], channel['id'], self.run_threads(args.get('job_id')).get((account['id'], channel['id'])))
            if last >= asked:  # its read started after the ask: a message from a minute before it is in
                slack_read_drop(account['id'], channel['id'])
                with self.store.connect() as db:
                    found = [r['id'] for r in db.execute(
                        "SELECT id FROM events WHERE account_id=? AND deleted=0 AND substr(source_id,1,?)=? "
                        'ORDER BY occurred_at DESC LIMIT 20', (account['id'], len(channel['id']) + 1, channel['id'] + ':'))]
                return {'status': 'read', 'account_id': account['id'], 'channel': channel['name'], 'event_ids': found,
                        'note': 'Read them with events {account_ids:[' + json.dumps(account['id']) + '], event_ids}; newest first.'
                        + ('' if found else ' Nothing in it in the last week.')}
            wakes = self.__dict__.get('collector_wakes') or {}
            if account['id'] in (self.__dict__.get('collector_resting') or ()) and account['id'] in wakes:
                wakes[account['id']].set()
            if args.get('job_id'):
                self.note_slack_ask(args['job_id'], account['id'], channel['id'], asked)
            waiting = sum(slack_read_asked(account['id'], c) is not None and not c.get('error') for c in channels)
            wait = slack_read_wait(self.config, account, waiting)
            if args.get('job_id') and self.slack_waited_out(args['job_id'], [(account['id'], channel['id'])]):  # never Preparing for good
                return {'status': 'reading', 'account_id': account['id'], 'channel': channel['name'], 'waited_out': True,
                        'note': "Slack hasn't read it in time for this to-do. Don't end your turn or wait for it: carry on with "
                                "what you have, and say plainly that you couldn't read this conversation. Don't ask the owner "
                                'to paste what is in it.'}
            if args.get('job_id') and self.slack_run_elapsed(args['job_id']) >= RUN_READ_WAIT:  # waited its share
                with self.store.connect() as db:  # told: its blocker waits for the reads (note_slack_blocker)
                    preparation_state.note_slack_told(db, args['job_id'], time.time())
                return {'status': 'reading', 'account_id': account['id'], 'channel': channel['name'], 'waited_enough': True,
                        'note': f'Slack has not read it yet, {RUN_READ_WAIT // 60} minutes after this run first asked. Stop '
                                'waiting: record the blocker now with preparation_blocked, saying which conversations '
                                'you wait for. The to-do carries on by itself once they are read, if that is within '
                                f'{RESUME_SLACK_MAX // 3600} hours; after that it waits for Try again. Nothing for the owner '
                                "to do now, so don't ask them for what is in it."}
            if args.get('job_id'):  # a to-do's run: no waiting, no asking again
                self.slack_park(args['job_id'])
                return {'status': 'reading', 'account_id': account['id'], 'channel': channel['name'],
                        'note': f'Slack reads one conversation every few minutes, asked ones first: {waiting} asked, this one '
                                'among them. Ask now for any other conversation you need, then end your turn: this run '
                                'carries on by itself in this session once they are read, so nothing is lost. Don\'t wait, '
                                "sleep or ask again. A read still to come is never a blocker, and don't ask the owner for what is in it."}
            return {'status': 'reading', 'account_id': account['id'], 'channel': channel['name'], 'wait_seconds': wait,
                    'note': f'Slack reads one conversation every few minutes, asked ones first: {waiting} asked, this one '
                            f'among them. Sleep {wait} with exec, then call slack_read again for it, until it is read. A read '
                            "still to come is a wait, never a blocker: don't ask the owner for what is in it."}
        if not names and args.get('job_id'):  # nothing to park on yet, and a run that slept and asked again did so to its time limit
            return {'status': 'reading',
                    'note': "Slack is still bringing in its first conversations, which can take longer than this run. Don't wait, sleep "
                            "or ask again: carry on with what you have, and tell the owner plainly that you couldn't read this conversation."}
        if not names:
            return {'status': 'reading', 'wait_seconds': 120,
                    'note': 'Slack is still bringing in its first conversations. Call slack_read again in a few minutes.'}
        return {'status': 'not_found', 'conversations': sorted(set(names))[:50],
                'note': 'No conversation by that name or id in their Slack. Pick one of these, or say plainly what you '
                        'could not find.'}

    def started_at(self):
        """When this Machine started: `started_at` in the config (a hosted machine's signup), else its first own activity."""
        given = str(self.config.get('started_at') or '')
        if given:
            return given
        if getattr(self, '_started_at', None):  # found once, it stays: the poll asked each time, two passes over big tables
            return self._started_at
        with self.store.connect() as db:
            row = db.execute(FIRST_ACTIVITY).fetchone()
        self._started_at = row[0] if row and row[0] else None
        return self._started_at

    def resume_wait(self, account):
        """Seconds until a slow source (polled every 10 minutes or less often) or an own connector is due again.
        A restart alone must not cost an extra read; catch-up and new accounts go now, except X keeps its budget.
        Salesflare too, whatever its poll: a round starts with its account lists ordered by activity, which run close
        to Salesflare's 2-minute gateway limit on a large team. A release restarts a team's Machines together, and
        each one starting that list at the same second answered 504 (HTTP gateway timeout), so after a finished
        round it waits out its gap plus a random spread. One mid-round goes now: its list is already read."""
        delay = account.get('poll_seconds', self.config.get('poll_seconds', 300))
        service = account.get('service')
        own, crm = own_connector(service), service == 'salesflare'
        if own:
            delay = max(delay, OWN_MIN_POLL)
        elif delay < 600 and not crm:
            return 0
        state = self.store.checkpoint(account['id']) or {}
        with self.store.connect() as db:
            row = db.execute('SELECT last_success FROM checkpoints WHERE account_id=?', (account['id'],)).fetchone()
        if not row or not row['last_success'] or (service != 'x' and read_has_more(service, state, own)):
            return 0
        since = (dt.datetime.fromisoformat(now()) - dt.datetime.fromisoformat(row['last_success'])).total_seconds()
        return max(0, min(delay, delay - since)) + (secrets.randbelow(SALESFLARE_RESTART_SPREAD + 1) if crm else 0)

    def gmail_pace(self, row, delay):
        """Seconds until a Gmail account's next read after one that worked: GMAIL_POLL_SECONDS, or `delay` (its
        poll_seconds) right after GMAIL_SLOW_AFTER failed reads in a row (row: its checkpoint before this read) and while
        the night pause holds the checks (night_hold): what comes in then waits for the morning's check anyway."""
        if row and (row['failures'] or 0) >= GMAIL_SLOW_AFTER:
            return delay
        try:
            with self.store.connect() as db:
                night = self.night_hold(db)
        except (sqlite3.Error, ValueError, TypeError):
            night = None
        return delay if night else GMAIL_POLL_SECONDS

    def wait_for_retry(self, account, row):
        """Wait until the checkpoint's retry time; True when stopping. An expired Google sign-in
        is retried as soon as the owner signs in again, instead of after the full hour. A source that pushes (the phone
        app) retries at its next push too (collector_wake)."""
        expired = bool(re.search(SIGNIN_ERROR, row['error'] or ''))
        pushed = account.get('transport') in PUSHED and self.__dict__.get('collector_wakes') is not None
        while True:
            if self.collector_retired(account):
                return True
            seconds = (dt.datetime.fromisoformat(row['retry_at']) - dt.datetime.fromisoformat(now())).total_seconds()
            if seconds <= 0:
                return False
            if pushed:
                wake = self.collector_wakes.setdefault(account['id'], threading.Event())
                if self.collector_pushed(account['id']) or wake.wait(min(seconds, 5)) and self.collector_pushed(account['id']):
                    LOG.info('sync account=%s pushed, retrying now', account['id'])
                    return False
                wake.clear()
                if self.stop.is_set():
                    return True
                continue
            if expired and gog_signed_in_since(self.config, account, row['error_at']):
                LOG.info('sync account=%s signed in again, retrying now', account['id'])
                with self.store.connect() as db:
                    db.execute('UPDATE checkpoints SET retry_at=NULL WHERE account_id=?', (account['id'],))
                return False
            wakes = self.__dict__.get('collector_wakes')
            if wakes is None:
                if self.stop.wait(min(seconds, 15) if expired else seconds):
                    return True
                continue
            # signed in again while it waits (WorkersApp.read_now: its wait ended): it reads now
            wake = wakes.setdefault(account['id'], threading.Event())
            if wake.wait(min(seconds, 5)):
                wake.clear()
                with self.store.connect() as db:
                    again = db.execute('SELECT retry_at FROM checkpoints WHERE account_id=?', (account['id'],)).fetchone()
                if not again or not again['retry_at']:
                    LOG.info('sync account=%s woken, retrying now', account['id'])
                    return False
                row = {**dict(row), 'retry_at': again['retry_at']}
            if self.stop.is_set():
                return True

    def read_now(self, account_id, wake=True):
        """An account signed in again (or changed while the app runs, WorkersApp.swap_accounts): its error's wait ends
        (retry_at), and its collector, resting or waiting that error out, reads now (collector_wake). wake=False: a new
        collector starts at once anyway."""
        try:
            with self.store.connect() as db:
                db.execute('UPDATE checkpoints SET retry_at=NULL WHERE account_id=?', (account_id,))
        except sqlite3.Error as error:
            LOG.warning('retry wait not cleared account=%s error=%s', account_id, type(error).__name__)
        if wake:
            self.collector_wake(account_id)

    def collector_retired(self, account):
        """Whether this account was disconnected while the app runs (WorkersApp.retire_account): its collector reads no
        more. By the object the collector was started with, so the same id connected again is a new one."""
        return any(a is account for a in self.__dict__.get('retired_accounts') or ())

    def account_live(self, account):
        """Whether work for this account may still read or keep anything: not disconnected (collector_retired) and still
        in the running config as this very object, so a step that began before a Disconnect, or before the same id was
        connected again, never counts as the new connection's."""
        return not self.collector_retired(account) and any(a is account for a in self.config.get('accounts') or ())

    @contextlib.contextmanager
    def account_fence(self, account):
        """The one fence for a write that read before it: under the account's sync lock, which a Disconnect
        (retire_account) takes too, so it either lands before the removal or sees it. Yields account_live; a False
        means write nothing, not its rows, its cursor or its state."""
        with self.sync_lock(account['id']):
            yield self.account_live(account)

    def sync_lock(self, account_id):
        """One sync of an account at a time: its collector, and a read right after a calendar change (sync_soon)."""
        with SYNC_LOCKS_LOCK:
            return SYNC_LOCKS.setdefault(account_id, threading.Lock())

    def ability_checker(self, account):
        """An action-only connection (Brings in signals off): nothing is read, but what it may do (a Docs connection's
        reads and writes, from its consent) is checked now and every ABILITY_CHECK_SECONDS, for its card."""
        plugin = load_connector(account.get('service', '')) if account.get('service') not in BUILT_IN_SERVICES else None
        refresh = getattr(plugin, 'refresh', None)
        while refresh and not self.stop.is_set() and not self.collector_retired(account):
            try:
                with self.account_fence(account) as live:  # a check under way at Disconnect never writes over the next one's
                    if not live:
                        break
                    refresh(self.store, self.config, account, CONNECTOR_HELPERS)
            except Exception as error:  # noqa: BLE001 - the card keeps what it knew
                LOG.warning('ability check account=%s error=%s', account['id'], type(error).__name__)
            if self.ability_rest(account):
                break

    def ability_rest(self, account):
        """The ability check's wait till its next look; True when it ends. On its account's wake (collector_wakes), which
        the service's stop and a Disconnect (retire_account) set, so a retired one ends now, not an hour later."""
        wakes = self.__dict__.get('collector_wakes')
        if wakes is None:  # an App made without __init__ (a test's)
            return self.stop.wait(ABILITY_CHECK_SECONDS)
        wake = wakes.setdefault(account['id'], threading.Event())
        wake.clear()
        if not (self.stop.is_set() or self.collector_retired(account)):  # after the clear: a wake past it stays set
            wake.wait(ABILITY_CHECK_SECONDS)
        return self.stop.is_set() or self.collector_retired(account)

    def not_set_up(self, account):
        """For a read that failed on a file that isn't there: a SourceError that says so when that is because the owner hasn't
        signed in or saved a key yet (never a raw FileNotFoundError on its card), else None."""
        import onboarding  # noqa: PLC0415
        try:
            why = onboarding.missing(self.config, account)
        except Exception:  # noqa: BLE001 - what went wrong stays the error
            return None
        return SourceError(account.get('service', 'gmail') + NOT_SET_UP) if why else None

    @peak_work.mark('sync')
    def read_account(self, account, source, *, completion_only=False):
        try:
            return (self.sync_retrying(account, completion_only=True) if completion_only else
                    self.sync_retrying(account, source))
        except FileNotFoundError:
            waiting = self.not_set_up(account)
            if waiting:
                raise waiting from None
            raise

    def phone_read(self, account_id):
        """Queue one collector wake per account; a burst shares it, including during the five-minute cooldown."""
        account = next((a for a in self.config.get('accounts', ()) if a['id'] == account_id), None)
        if not self.phone_readable(account):
            return
        with SYNC_LOCKS_LOCK:
            queue = self.__dict__.setdefault('_phone_reads', {})
            clock = time.monotonic()
            allowed, due = queue.get(account_id, (clock, None))
            if due is None:
                queue[account_id] = allowed, max(clock + PHONE_READ_SETTLE, allowed)

    def phone_readable(self, account):
        return (account and account.get('service') in PHONE_READ_KINDS and not account.get('shared')
                and abilities.signals_on(account) and not self.collector_retired(account))

    def queued_phone_reads(self):
        """The existing arrival watcher checks the short queue. The collector still owns the read and the retry wait."""
        if not self.__dict__.get('_phone_reads'):
            return
        accounts = {a['id']: a for a in self.config.get('accounts', ()) if self.phone_readable(a)}
        clock = time.monotonic()
        with SYNC_LOCKS_LOCK:
            queue = self._phone_reads
            ready = []
            for key, (allowed, due) in list(queue.items()):
                if key not in accounts or due is None and clock >= allowed:
                    del queue[key]
                elif due is not None and clock >= due:
                    ready.append(key)
                    queue[key] = clock + PHONE_READ_GAP, None
        for key in ready:
            if self.phone_read_allowed(accounts[key]):
                self.collector_wake(key)

    def phone_read_allowed(self, account):
        """A phone wake never clears a checkpoint or touches the browser."""
        at = now()
        if (read_window(account, at) or {}).get('reads_again_at'):
            return False
        with self.store.connect() as db:
            row = db.execute('SELECT retry_at,error FROM checkpoints WHERE account_id=?', (account['id'],)).fetchone()
        return not row or not ((row['retry_at'] and dt.datetime.fromisoformat(row['retry_at']) > dt.datetime.fromisoformat(at))
                               or str(row['error'] or '').endswith(('_signed_out', '_security_check', NOT_SET_UP)))

    def slack_source(self, account):
        """The one Slack client of a connection: its collector and its history (machine/app/history.py) share it, so
        they share its pacing too (Slack allows about one history read a minute)."""
        sources = self.__dict__.setdefault('slack_sources', {})
        found = sources.get(account['id'])
        if found is None or found.account != account:
            found = sources[account['id']] = Slack(self.config, account, self.stop)
        return found

    def answered_soon(self):
        """After a read that brought messages: a to-do the owner just answered themselves (their own message in its
        conversation, after it was made) closes now, not at the next ten-minute pass (style_step). Plain rules, no model
        (Store.answered_elsewhere); what they can't tell (no reply draft, an emoji alone) is the next review's to judge,
        with the answer in later_in_conversation. A plain read first, so a Machine with no reply to-do open takes no
        write lock. Why (2026-12): the owner's reply took a median of about five minutes to close its to-do, and up to
        ten after it was in."""
        try:
            with self.store.connect() as db:
                if not db.execute(f"SELECT 1 FROM suggestions WHERE status IN {todo_states.sql(todo_states.WAITING_ON_OWNER)} "
                                  'AND handled_hint IS NULL AND next_action IS NOT NULL LIMIT 1').fetchone():
                    return []
            return self.store.answered_elsewhere()
        except sqlite3.Error as error:  # busy: the ten-minute pass closes it
            LOG.info('answered soon error=%s', type(error).__name__)
            return []

    def collector(self, account, at_once=False):
        """at_once: changed while the app runs (WorkersApp.swap_accounts: signed in again, moved), it reads at once."""
        service = account.get('service')
        source = self.slack_source(account) if service == 'slack' else None
        if service == 'imap' and not account.get('shared') and self.__dict__.get('collector_wakes') is not None:
            threading.Thread(target=self.imap_idler, args=(account,), name='imap-idle', daemon=True).start()  # new mail at once
        report = sync_report_service(account)  # the service, never the id; own:<service> for an owner's own connector
        own = own_connector(service)
        empty_rounds, earliest = 0, 0
        completion_only, full_due = False, 0
        try:
            wait = 0 if at_once else self.resume_wait(account)
            if at_once:  # the old collector's wake (retire_accounts) is this very read: never a second one right after
                self.collector_pushed(account['id'])
        except Exception as error:  # never keep a source from starting
            LOG.warning('resume_wait account=%s error=%s', account['id'], type(error).__name__)
            wait = 0
        if wait:
            LOG.info('sync account=%s resumes in %ds (last read before the restart)', account['id'], wait)
            if account.get('service') in PHONE_READ_KINDS:
                self.collector_rest(account['id'], wait)
            elif self.stop.wait(wait):
                return
        while not self.stop.is_set() and not self.collector_retired(account):  # disconnected: it ends (retire_account)
            if own and (left := earliest - time.monotonic()) > 0 and self.stop.wait(left):
                break  # Check now may wake a collector, but cannot bring its next read inside the minute
            fast = False
            completion_rest = False
            try:
                with self.store.connect() as db:
                    row = db.execute('SELECT retry_at,error,error_at,failures,last_success FROM checkpoints WHERE account_id=?', (account['id'],)).fetchone()
                local_android_feed = account.get('service') == 'android' and account.get('transport') == 'openclaw-feed'
                if row and account.get('service') == 'imap':  # a login refused before a restart stays refused after it
                    imap_mail.seed_login_trouble(account['id'], row['error'], row['failures'])
                if row and row['retry_at'] and not local_android_feed:
                    if self.wait_for_retry(account, row) or self.collector_retired(account):
                        break
                delay = account.get('poll_seconds', self.config.get('poll_seconds', 300))
                if own:
                    delay = max(delay, OWN_MIN_POLL)
                    read_started = now()
                try:
                    result = (self.read_account(account, source, completion_only=True) if completion_only else
                              self.read_account(account, source))
                    if result.get('retired'):  # disconnected before its read began (sync_retrying): nothing read
                        break
                    if account.get('transport') in PUSHED:  # the phones and browsers push and their uploads wake it (collector_wake);
                        # a failed read keeps the short poll. Rows held to settle are read as soon as the first settles
                        delay = max(delay, PUSHED[account['transport']])
                        delay = min(delay, result.get('settles_in') or delay)
                    LOG.info('sync account=%s mode=%s read=%d filtered=%d skipped=%d', account['id'], result['mode'], result['events'], result.get('filtered', 0), result.get('skipped', 0))
                    if result['events']:
                        if service in task_sync.SERVICES:
                            self.store.follow_tasks(service, accounts={account['id']})
                        else:
                            self.answered_soon()
                    if result.get('waiting'):  # Outlook messages Graph failed to serve: read again next round, never dropped
                        LOG.info('sync account=%s waiting=%d since=%s', account['id'], result['waiting'], result.get('waiting_since'))
                    state = self.store.checkpoint(account['id']) or {}  # none yet: a first read outside its hours wrote nothing
                    more = read_has_more(service, state, own, result)
                    if own:
                        if more:
                            with self.store.connect() as db:
                                new = db.execute('SELECT 1 FROM sync_activity WHERE account_id=? AND at>=? AND signals>0 LIMIT 1',
                                                 (account['id'], read_started)).fetchone()
                            # A repeated page may report events but commit no new or changed signals.
                            empty_rounds = 0 if new else min(empty_rounds + 1, OWN_EMPTY_LIMIT)
                        else:
                            empty_rounds = 0
                        more = more and empty_rounds < OWN_EMPTY_LIMIT
                    if more:
                        fast = True
                        delay = account.get('poll_seconds', 3600) if service == 'x' else 30 if service == 'linkedin' else \
                            self.slack_lane_turn(account, source, state) if source else 5
                    elif service == ticktick.SERVICE:
                        if not completion_only:
                            full_due = time.monotonic() + delay
                        delay = max(0, full_due - time.monotonic())
                        completion_rest = delay > ticktick.COMPLETION_POLL
                        delay = min(delay, ticktick.COMPLETION_POLL)
                    elif service == 'salesflare':
                        # A finished round: the next one opens with the slow account lists. Rounds of teammates' Machines
                        # take about as long, so two that started close stay together for hours (both answered 504 in a
                        # regular round, 41 minutes after a shared restart). A fresh spread each round breaks that up.
                        delay += secrets.randbelow(SALESFLARE_ROUND_SPREAD + 1)
                    elif service in ('ms_todo', 'google_tasks') and not result['events']:
                        delay = max(delay, 600)  # no task changes: read again in ten minutes, or sooner on Check now
                    if service == 'gmail' and 'poll_seconds' not in account and delay > GMAIL_POLL_SECONDS:
                        delay = self.gmail_pace(row, delay)
                except SourceError as error:
                    if self.stop.is_set():
                        break
                    if str(error).endswith(NOT_SET_UP):  # looked at again soon, to read once it is; said on its card the first time
                        delay = NOT_SET_UP_RETRY
                        if not row or row['error'] != str(error):
                            if not self.collector_failed(account, error, report):
                                break
                            LOG.info('sync account=%s waits: not set up yet', account['id'])
                    else:
                        delay = failed_wait(error, row, delay)
                        delay = outage_backoff(error, error.retry_after or delay, row['failures'] if row else 0, delay)
                        if own:
                            delay = max(delay, OWN_MIN_POLL)
                        if local_android_feed:
                            # The local queue is read again with a growing wait while the bridge stays down, not every
                            # poll (feed_backoff). Phone fallback attempts keep their own durable cap.
                            delay = feed_backoff(account, row['failures'] if row else 0)
                        error.retry_after = delay
                        if not self.collector_failed(account, error, report):
                            break
                        if not signin_ended(error):
                            LOG.warning('sync account=%s error=%s%s', account['id'], error, error_route(error))
                        elif not row or row['error'] != str(error):
                            LOG.info('sync account=%s waits: its sign-in ended (%s)', account['id'], error)
                        # Enter the checkpoint wait directly so renewed sign-ins are watched.
                        # Ordinary failures and rate limits retain their normal backoff.
                        if re.search(SIGNIN_ERROR, str(error)):
                            if own:
                                earliest = time.monotonic() + OWN_MIN_POLL
                            continue
                except sqlite3.OperationalError as error:
                    if not db_busy(error):
                        safe = SourceError(type(error).__name__, retry_after=delay)
                        if not self.collector_failed(account, safe, report):
                            break
                        LOG.error('sync account=%s error=%s', account['id'], safe)
                    else:  # another writer held the database past the busy timeout: transient, read again soon
                        LOG.info('sync account=%s waits: database busy', account['id'])
                        delay = DB_BUSY_RETRY
                except Exception as error:
                    delay = failed_wait(error, row, delay)
                    safe = SourceError(type(error).__name__, retry_after=delay)
                    if not self.collector_failed(account, safe, report):
                        break
                    LOG.error('sync account=%s error=%s', account['id'], safe)
            except Exception as error:
                # A database error here (locked, disk full) must never end this
                # account's thread silently while /health stays green.
                LOG.error('collector account=%s internal_error=%s', account['id'], type(error).__name__)
                delay = 60
            self.__dict__.setdefault('collector_reads', {})[account['id']] = time.time()  # a read ended (Check now waits for it)
            if self.collector_retired(account):  # disconnected as it read: it never rests, so no wait or wake of the
                break  # same id connected again is its own (collector_rest keys them by id)
            if own:
                earliest = 0 if fast else time.monotonic() + OWN_MIN_POLL
                if not fast:
                    delay = max(delay, OWN_MIN_POLL)
            woken = self.collector_rest(account['id'], delay)
            completion_only = completion_rest and not woken and time.monotonic() < full_due

    def collector_failed(self, account, error, report):
        """A collector's failed read, kept on its card and in the error feed (Store.failed); False, keeping nothing,
        when a Disconnect came first: under the account's sync lock, which retire_account takes too, so a read that
        failed as its account was disconnected never writes after it."""
        with self.sync_lock(account['id']):
            if self.collector_retired(account):
                return False
            self.store.failed(account['id'], error, report)
            return True

    def connector_sync(self, args):
        """Stop, Start or Restart on a Salesflare card. Stop: nothing is read until Start, which goes on where it was.
        Restart: the round of accounts it was on is dropped, with its errors and wait, and a new one reads the last
        week again now (a round stuck on slow or failing accounts). What it brought in stays either way.
        Try now, on any connection whose last read failed (now): it reads at once instead of at its next try."""
        account = next((a for a in self.config['accounts'] if a['id'] == args.get('account')), None)
        if account and args.get('do') == 'now':
            with self.store.connect() as db:
                row = db.execute('SELECT error FROM checkpoints WHERE account_id=?', (account['id'],)).fetchone()
            if row and re.search(r'429|rate_?limit', row['error'] or ''):
                raise OwnerError('It asked for a pause. It tries again by itself')
            LOG.info('connector_sync account=%s do=now', account['id'])
            self.read_now(account['id'])
            return {'ok': True, 'do': 'now'}
        if not account or account.get('service') != 'salesflare':
            raise OwnerError('Only a Salesflare connection can be stopped or restarted here')
        do = args.get('do')
        if do not in ('stop', 'start', 'restart'):
            raise OwnerError('Choose stop, start or restart')
        lock = self.sync_lock(account['id'])
        if not lock.acquire(timeout=20):
            raise OwnerError('It is reading a batch of accounts. Try again in a minute')
        try:
            if self.collector_retired(account):  # disconnected while it waited for the lock: nothing kept for it
                raise OwnerError('That account is not connected here')
            with self.store.connect() as db:
                row = db.execute('SELECT state FROM checkpoints WHERE account_id=?', (account['id'],)).fetchone()
                state = json.loads(row['state'] or '{}') if row else {}
                if do == 'stop':
                    state['stopped'] = now()
                else:
                    state.pop('stopped', None)
                if do == 'restart':
                    state.pop('window', None)
                    state['next_full'] = 0
                db.execute('INSERT INTO checkpoints(account_id,state) VALUES(?,?) ON CONFLICT(account_id) DO UPDATE SET state=excluded.state'
                           + ('' if do == 'stop' else ',error=NULL,retry_at=NULL,failures=0'), (account['id'], json.dumps(state)))
        finally:
            lock.release()
        LOG.info('connector_sync account=%s do=%s', account['id'], do)
        if do != 'stop':
            self.sync_soon(account['id'])
        return {'ok': True, 'do': do, 'salesflare': salesflare_progress(account, state)}

    def connector_contact_sync(self, args):
        """Update contact details on a Salesforce card (connectors/salesforce.py, machine/people/crm_sync.py): preview reads what it
        would change now and writes nothing; on needs a preview from the last half hour (the owner saw it first); off
        stops it. Kept in the connection's checkpoint, like Stop."""
        from machine.people import crm_sync
        account = next((a for a in self.config['accounts'] if a['id'] == args.get('account')), None)
        if not account or account.get('service') != 'salesforce':
            raise OwnerError('Only a Salesforce connection updates contact details')
        if account.get('shared'):
            raise OwnerError('A connection your Fleet shares only reads')
        do = args.get('do')
        if do not in ('preview', 'on', 'off'):
            raise OwnerError('Choose preview, on or off')
        plugin = load_connector('salesforce')
        if do == 'preview':
            try:
                shown, _ = plugin.preview(self.store, self.config, account, CONNECTOR_HELPERS)
            except SourceError as error:
                raise OwnerError(f'Salesforce did not answer ({error.category}). Try again in a minute') from None
        lock = self.sync_lock(account['id'])
        if not lock.acquire(timeout=20):
            raise OwnerError('It is reading Salesforce. Try again in a minute')
        try:
            if self.collector_retired(account):  # disconnected during its preview: nothing kept for it
                raise OwnerError('That account is not connected here')
            with self.store.connect() as db:
                row = db.execute('SELECT state FROM checkpoints WHERE account_id=?', (account['id'],)).fetchone()
                state = json.loads(row['state'] or '{}') if row else {}
                if do == 'preview':
                    state['contact_preview_at'] = now()
                elif do == 'on':
                    if not crm_sync.preview_fresh(state, now()):
                        raise OwnerError('Look at what would change first')
                    state.update(contact_sync=now())
                    state.pop('contact_sync_at', None)  # the first round goes now
                else:
                    state.pop('contact_sync', None)
                db.execute('INSERT INTO checkpoints(account_id,state) VALUES(?,?) ON CONFLICT(account_id) DO UPDATE SET state=excluded.state',
                           (account['id'], json.dumps(state)))
        finally:
            lock.release()
        LOG.info('connector_contact_sync account=%s do=%s', account['id'], do)
        if do == 'on':
            self.sync_soon(account['id'])
        return {'ok': True, 'do': do, **({'changes': shown} if do == 'preview' else {}), 'crm': plugin.card(account, state)}

    def sync_retrying(self, account, source=None, *, completion_only=False):
        """One sync of the account; when the service answers 429 or a transient 5xx, one more try shortly after (its
        Retry-After when that is short, else QUICK_RETRY_SECONDS). A second failure goes to the caller. Not for Slack's
        rate limit: its reads keep their own round (Slack.read_went), and a quick extra read would spend the next one.
        Own connectors retry at the collector's pace. A 400 on a quick retry is still the service's hiccup (Graph
        answered one after its own 504, then read fine from the same checkpoint): marked after_busy, so it is only
        reported when it keeps happening."""
        for attempt in range(1 + len(BROWSER_BUSY_WAITS)):
            try:
                with self.sync_lock(account['id']):
                    if self.collector_retired(account):  # Disconnect took the lock first (retire_account): no read, no rows
                        return {'mode': 'retired', 'events': 0, 'retired': True}
                    if completion_only:
                        return ticktick.sync_completions(self.store, self.config, account, CONNECTOR_HELPERS)
                    return sync_slack(self.store, self.config, account, source) if source else sync_source(self.store, self.config, account)
            except SourceError as error:
                if error.category in ('linkedin_browser_busy', 'x_browser_busy'):
                    if attempt < len(BROWSER_BUSY_WAITS) and not self.stop.wait(BROWSER_BUSY_WAITS[attempt]):
                        continue
                    error.retry_after = account.get('poll_seconds', self.config.get('poll_seconds', 300))
                    raise
                if attempt and error.status == 400:
                    error.after_busy = True
                wait = error.retry_after or QUICK_RETRY_SECONDS
                if attempt or completion_only or not upstream_busy(error) or ((source or account.get('service') == ticktick.SERVICE)
                                                                               and rate_limited(error)) or wait > QUICK_RETRY_MAX \
                        or self.stop.is_set() or own_connector(account.get('service', 'gmail')):
                    raise
                LOG.info('sync account=%s service busy (%s%s), retrying in %ds', account['id'], error, error_route(error), wait)
                if self.stop.wait(wait):
                    raise

    def sync_soon(self, account_id):
        """Read this calendar again now instead of at its next poll, so a change shows in the Calendar in seconds."""
        account = next((a for a in self.config.get('accounts', []) if a.get('id') == account_id), None)
        if not account:
            return

        def read():
            try:
                with self.sync_lock(account_id):
                    if not self.collector_retired(account):  # disconnected meanwhile: nothing read
                        sync_source(self.store, self.config, account)
            except Exception as error:  # noqa: BLE001 - the next poll reads it anyway
                LOG.warning('sync_soon account=%s error=%s', account_id, type(error).__name__)
        threading.Thread(target=read, name='sync-soon', daemon=True).start()

    def whatsapp_source(self, account):
        """The WhatsApp source of one of the owner's connections (machine.app.whatsapp_images fetches photos through it)."""
        return WhatsApp(self.config, account)

    def whatsapp_media_event(self, account, row, kind, media, write=None):
        """A message whose photo (kind 'photo') was kept or read, or whose voice note ('voice') was written down, stored
        with it joined in (whatsapp_images.with_photo, whatsapp_voice.with_voice), the way its next sync builds it: a
        new version, so the review reads what it says. row: the photo's or voice note's row as the worker had it (its
        status then, and the message's version it was checked on); media: the row as it is to be joined. In the page's
        own write transaction (commit_page guard), the message must still be stored, not deleted, on that version, and
        not left out, with the row still as the worker had it (whatsapp_media_live); only then write(db) keeps what the
        worker got (read_done, heard) and the message is stored. Else nothing is kept: a revocation or a sync in
        between always wins. Left out by what it says now (a text rule of the owner's that matches the description or
        what was said): the message goes, its photo and voice note with it, marked left out under the rules it was
        judged by (whatsapp_media_left), in that same transaction. Returns 'stored', 'left' (stored, then left out by
        what it says), or None (nothing kept)."""
        account_id, source_id, version = row['account_id'], row['source_id'], row.get('version')
        with self.store.connect() as db:
            stored = db.execute('SELECT kind,occurred_at,title,body,metadata,deleted,version FROM events WHERE account_id=? AND source_id=?',
                                (account_id, source_id)).fetchone()
        if not stored or stored['kind'] != 'whatsapp.message' or stored['deleted'] or version is None or stored['version'] != version:
            return None
        base, join = (whatsapp_images.base_body, whatsapp_images.with_photo) if kind == 'photo' else (whatsapp_voice.base_body, whatsapp_voice.with_voice)
        event = {'account_id': account_id, 'source_id': source_id, 'kind': stored['kind'], 'occurred_at': stored['occurred_at'],
                 'title': stored['title'], 'body': base(stored['body']), 'metadata': json.loads(stored['metadata']), 'deleted': False}
        passed, gone = [], []

        def guard(db):
            if not self.whatsapp_media_live(db, account, row, kind, version):
                return False
            if write is not None:
                write(db)
            passed.append(True)
            return True

        def after(db, rules, left):
            if source_id in left:
                self.whatsapp_media_left(db, account_id, [source_id], rules)
                gone.append(source_id)

        self.store.commit_page(account_id, None, [join(event, media)], record_sync=False, guard=guard, after=after)
        return ('left' if gone else 'stored') if passed else None

    def whatsapp_media_left(self, db, account_id, source_ids, rules):
        """Messages left out once what their photo or voice note says was joined in (a text rule of the owner's that
        matches the description or what was said), in the transaction that left them out: their photo and voice note go,
        and each is marked left out under rules, the exclusions that left it out (whatsapp_images.suppress): no sync
        queues it again until they change."""
        whatsapp_images.media_gone(db, self.config, account_id, source_ids)
        whatsapp_voice.media_gone(db, account_id, source_ids)
        for source_id in set(source_ids):
            whatsapp_images.suppress(db, account_id, source_id, rules, now())
