"""Reviewing new signals in the service (refactor PR 23b): the review step that starts a review run, checks it and
saves what it found, its queue, tick and worker, the live view while it runs and the preview on a new install, with
their timing constants and step names. Moved out of assistant.App as is. A mixin of assistant.App (APP_MIXINS)."""
import collections
import datetime as dt
import json
import math
import re
import sqlite3
import threading
import time
import uuid
from pathlib import Path

from machine.search import attachment_passages, embeddings
from machine.sources import enrichment
from machine.fleet import core as fleet
from machine.fleet import reviews as fleet_reviews
from machine.graph import core as graph
from machine.graph import board_reviews as graph_board_reviews
from machine.projects import next as project_next
from machine.projects import org_checks as project_org_checks
import i18n
from machine.briefings import prep as meeting_prep
from machine.briefings import titles as meeting_titles
from machine.learning import memory_use
import model_check
from machine.runs import run_stamp
from machine.app import claim_reply, start_message
from machine.app.batch_review import AGENT_PARTS, batch_fits, batched_run
from machine.app.first_look import (
    FIRST_DIG_HOURS,
    first_day_waits,
    first_look_batch,
    FIRST_LOOK_NEXT_SIGNALS,
    look_reasons,
    FIRST_LOOK_RETRY_SECONDS,
    QUICK_LOOK_HOURS,
    QUICK_LOOK_SIGNALS,
    review_max_wait,
    SYSTEM_SERVICES,
)
from machine.app.graph_actions import account_services
from machine.app.obsidian import marked, notes_out_of_run
from machine.app.preparation import PROMPT_LIMIT
from machine.runs.preparation_state import NAMED_REASONS, REVIEW_FAILURE_PHASES, REVIEW_FAILURES, REVIEW_REASONS, SIGNIN_REASONS
from machine.app.prep_reads import ALREADY_READ, QUERY_NOT_APPLIED, RunReads, read_once
from machine.app.recall import recall
from machine.sources import browser_history, coding_chats, doc_shared
from machine.app.senders import REPLY_CUT, REPLY_RESERVE
from machine.browser import AGENT_DB, STEP_NAMES, transcript_tool_calls
from machine.config import LOG, RULE_FILES, WORKSPACE
from machine.faults import loop_failed
from machine.prompts.profile import VOICE_TEXT
from machine.prompts.review import FACT_KIND_HINT, FACT_QUOTE_HINT, review_prompt, source_notes
from machine.sources.connectors import companies_prompt
from machine.store import ahead_budget, review_backoff, review_pause, review_split, review_wait, whose_matter
from machine.store.events import RUN_SIGNAL_BUDGET, SET_ASIDE_AFTER
from machine.store.decisions import owner_area_open
from machine.store.facts import suggestion_scope
from machine.store.first_look import FIRST_ACTIONS, FIRST_FINDING, first_action, first_look_phase, first_useful, first_value
from machine.store.review import (BOARDS_CHARS, PREVIEW_DAYS, REVIEW_PAGE_CHARS, REVIEW_PREVIEW_CHARS, REVIEW_SESSION_PREFIX, REVIEW_TERMINAL, review_view,
                                  service_review_ended, service_run)
from machine.text import clamp, encoded, fold_previews
from models import background_model, has_model, openclaw_model
import next_actions
from machine import notify
from machine.shared_graph import core as shared_graph
from machine import answer_size
from machine import feature_flags
from machine import night_pause
from machine import speed_days
from machine import todo_states
from machine.app import review_loop, review_status, words_rest
from timeutil import now
from machine.owner_error import OwnerError
from machine.timing import StepCpu, round_connections
import timeutil


# The review worker looks at its run every REVIEW_TICK_SECONDS, and every FIRST_LOOK_TICK_SECONDS while the first look
# runs or digs, starting its next batch as soon as one ended: a turn's end was noticed 8 to 39 s late and the next
# batch started 15 s after that, about a minute idle per batch while the owner watched (2026-11-04)
REVIEW_TICK_SECONDS, FIRST_LOOK_TICK_SECONDS = 15, 4


REVIEW_PROBE_SECONDS = 120  # the same for a review: old enough to be past the Gateway's queue


# How long a review run gone from its session (a Gateway restart) waits for OpenClaw's restart recovery to resume the
# session before it is stopped as lost: recovery marks and resumes it within about a minute of the Gateway's start.
RESTART_RECOVERY_SECONDS = 180


# About how long a first look's batch and the waits before it take, for "First to-dos in about N min."
# Live measurement (2026-12-15): 20 messages took 30 s and 40 took 34 s (~1 s a signal, ~30 s a batch).
FIRST_LOOK_SIGNAL_SECONDS = 1
FIRST_LOOK_BATCH_SECONDS = 30
FIRST_LOOK_CHECK_SECONDS, FIRST_LOOK_GATEWAY_SECONDS = 45, 60
REGULAR_FIRST_SIGNAL_SECONDS = 12


def first_batch_seconds(db):
    """Average seconds this Machine's last five finished review batches took, or None before one saved a batch."""
    times = []
    for started, finished in db.execute(
        "SELECT r.started_at, r.finished_at FROM review_runs r "
        "WHERE r.finished_at IS NOT NULL AND EXISTS (SELECT 1 FROM analyses a WHERE a.owner_run=r.run_id "
        "AND a.status='complete' AND a.items NOT IN ('', '[]')) ORDER BY r.started_at DESC LIMIT 5"
    ):
        try:
            seconds = (dt.datetime.fromisoformat(finished) - dt.datetime.fromisoformat(started)).total_seconds()
        except (TypeError, ValueError):
            continue
        if seconds > 0:
            times.append(min(seconds, 1800))
    return round(sum(times) / len(times)) if times else None


def _iso_seconds(value, current):
    """Seconds from `current` to ISO timestamp `value` (negative when past), or None when missing or invalid."""
    try:
        return (dt.datetime.fromisoformat(value) - current).total_seconds() if value else None
    except (TypeError, ValueError):
        return None


def first_eta_minutes(run=None, look=None, queue=None, current=None, batch_seconds=None, *, db=None):
    """About how many minutes until the first to-dos, for the setup page (first_cards_report), get_started and the
    empty state (App.review_live), so all three say the same. Uses `batch_seconds` (this Machine's finished batches,
    first_batch_seconds) once any exist, else the quick look's size at a realistic batch time, plus the real waits.
    Counts down from `started_at`, `retry_at` and `starts_at`, and never jumps up when a run starts."""
    current = current or dt.datetime.fromisoformat(now())
    if db is not None and (look or run and not run.get('regular')):
        batch_seconds = first_batch_seconds(db)
    batch_time = lambda count: batch_seconds if batch_seconds and batch_seconds > 0 else max(FIRST_LOOK_BATCH_SECONDS, count * FIRST_LOOK_SIGNAL_SECONDS)
    if run:
        planned = max(0, run.get('planned') or 0)
        done = min(max(0, run.get('done') or 0), planned)
        delta = _iso_seconds(run.get('started_at'), current)
        if run.get('regular'):
            return max(1, math.ceil((max(planned - done, 1) * REGULAR_FIRST_SIGNAL_SECONDS + min(0, delta or 0)) / 60))
        total = batch_time(planned or QUICK_LOOK_SIGNALS)
        left = total * max(planned - done, 1) / planned if planned and done else total
        if delta is not None:
            left = min(left, total - max(0.0, -delta))
        return max(1, math.ceil(left / 60))
    if look:
        if 'error' in look or look.get('failed'):
            return None
        why = look.get('why')
        if look.get('state') == 'due':
            wait = REVIEW_TICK_SECONDS
        elif why == 'model' and look.get('starting'):
            wait = FIRST_LOOK_GATEWAY_SECONDS + FIRST_LOOK_CHECK_SECONDS
        elif why in ('model_check', 'mail'):
            wait = FIRST_LOOK_CHECK_SECONDS
        elif why == 'settling':
            wait = max(0, _iso_seconds(look.get('starts_at'), current) or 0)
        elif why == 'retry':
            wait = max(0, _iso_seconds(look.get('retry_at'), current) or 0)
        else:
            return None
        if db is not None and why not in ('settling', 'retry'):
            note = db.execute("SELECT at,detail FROM milestones WHERE name='first_look_state'").fetchone()
            if note and first_look_phase(json.loads(note[1] or 'null')) == first_look_phase(look):
                wait = max(0, wait + min(0, _iso_seconds(note[0], current) or 0))
        size = look.get('batch') or min(look.get('waiting') or QUICK_LOOK_SIGNALS, QUICK_LOOK_SIGNALS)
        return max(1, math.ceil((wait + batch_time(size)) / 60))
    if queue and queue.get('first') and queue.get('planned'):
        wait = max(0.0, _iso_seconds(queue.get('starts_at'), current) or 0)
        return max(1, math.ceil((wait + queue['planned'] * REGULAR_FIRST_SIGNAL_SECONDS) / 60))
    return None


REVIEW_ASKED_SECONDS = 600  # the owner's Review now holds this long for the next review step


# What a review's own tool calls say it is doing, in the owner's words. Only names and card titles (what a card already
# shows) come from the call itself; never message text or search words.
REVIEW_STEPS = {'begin_analysis': 'Taking the next signals to check', 'analysis_page': 'Reading the signals',
                'events': 'Looking through earlier messages', 'finish_analysis': 'Saving what it found',
                'promise': 'Noting a promise', 'promise_close': 'Closing a promise that was kept',
                'remember_fact': 'Remembering something about you', 'status': 'Checking open to-dos',
                'preferences': 'Checking what you liked before', 'feedback': 'Checking what you liked before'}


def review_step_title(name, arguments, names=None):
    if name != 'assistant_signals':
        return STEP_NAMES.get(name, 'Working')
    action = arguments.get('action') if isinstance(arguments.get('action'), str) else ''
    args = arguments.get('args') if isinstance(arguments.get('args'), dict) else {}
    if action == 'suggest' and isinstance(args.get('title'), str) and args['title'].strip():
        return 'Suggesting: ' + clamp(' '.join(args['title'].replace('**', '').split()), 90)
    if action == 'graph':
        node = (names or {}).get(str(args.get('node_id') or ''))
        return 'Looking up ' + clamp(node, 60) if node else 'Checking who is who'
    if action == 'analysis_page' and isinstance(args.get('page'), int):
        return f"Reading the signals, part {args['page'] + 1}"
    return REVIEW_STEPS.get(action, 'Working')


def claim_run(db):
    """The write lock for a new review run, held until review_step's connection closes: False when another run was
    claimed since review_step read that none was (its reads ran outside the lock)."""
    db.execute('BEGIN IMMEDIATE')
    return not db.execute("SELECT 1 FROM review_runs WHERE status IN ('starting','running','recovering') LIMIT 1").fetchone()


def review_steps(db, run, agent_db=None, limit=8):
    """The latest steps of a running review, newest first: what it took to review (how many, from which
    accounts), its own tool calls, and how many cards it made so far."""
    steps = []
    labels = {}
    for claim in db.execute('SELECT started_at,items FROM analyses WHERE owner_run=? AND owner_session=?',
                            (run['run_id'], REVIEW_SESSION_PREFIX + run['run_id'])):
        ids = [i['id'] for i in json.loads(claim['items'])]
        kinds = collections.Counter()
        for n in range(0, len(ids), 500):
            chunk = ids[n:n + 500]
            kinds.update(r[0] for r in db.execute(f"SELECT kind FROM events WHERE id IN ({','.join('?' * len(chunk))})", chunk))
        what = ', '.join(f'{count} {KIND_WORDS.get(kind, ("signal", "signals"))[count != 1]}' for kind, count in kinds.most_common(3))
        if what:
            steps.append({'at': claim['started_at'], 'title': 'Reading ' + what})
    calls = transcript_tool_calls(REVIEW_SESSION_PREFIX + run['run_id'], agent_db, limit=limit, scan=120)
    wanted = [str((c[2].get('args') or {}).get('node_id')) for c in calls if isinstance(c[2].get('args'), dict) and (c[2]['args'].get('node_id'))]
    if wanted:
        labels = {r['id']: r['name'] for r in db.execute('SELECT id,name FROM graph_nodes WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(wanted),))}
    steps += [{'at': at, 'title': review_step_title(name, arguments, labels)} for at, name, arguments in calls]
    steps.sort(key=lambda x: x['at'], reverse=True)
    cards = db.execute('SELECT count(*) FROM suggestions WHERE created_at>=?', (run['started_at'],)).fetchone()[0]
    if cards:
        steps.insert(0, {'at': now(), 'title': f"{cards} suggestion{'s' if cards != 1 else ''} so far", 'count': True})
    return steps[:limit]


KIND_WORDS = {'gmail.message': ('email', 'emails'), 'calendar.event': ('meeting', 'meetings'), 'slack.message': ('Slack message', 'Slack messages'), 'teams.message': ('Teams message', 'Teams messages'),
              'whatsapp.message': ('WhatsApp message', 'WhatsApp messages'), 'telegram.message': ('Telegram message', 'Telegram messages'), 'signal.message': ('Signal message', 'Signal messages'), 'imessage.message': ('iMessage', 'iMessages'), 'linkedin.message': ('LinkedIn message', 'LinkedIn messages'),
              'android.notification': ('Android notification', 'Android notifications'), 'x.message': ('X message', 'X messages')}


FIRST_LOOK_RESUME_SECONDS = 5  # a first look's batch that ended unfinished goes again this soon, once


REVIEW_LOOK_SECONDS = 300  # how long App.review_look keeps an answer


# Room the review prompt keeps for the blocks added after it (drafts to learn from, condensing, teammates).
PROMPT_RESERVE = 4000


# Context a review can do without, left out in this order (only while the prompt is still over its limit) instead of
# failing every review with prompt_too_long: the facts picked for this batch, the card notes not learned from yet (shown
# again next time), the facts the owner told, the open promises, what the owner did with recent to-dos, the reading
# notes per source (by far the longest). In our own engine there is room for all of them (App.start_limit). The
# instructions, the batch and the blocks a review must answer (sorting, fits) always stay.
REVIEW_TRIM = {'batch_facts': ('batch_facts', 'retained'), 'notes': (), 'facts': ('facts',),
               'promises': ('promises',), 'preferences': ('history',), 'sources': ()}


# A new board's look through the history (backfill) is built after the rest, in the room left: it marks what it asks as
# asked of this run, so it is never left out once built. While a board looks, the other context keeps this much room
# for it, so the look goes on in smaller rounds instead of waiting behind a full prompt (2026-11: a new board's first
# round pushed every review over the limit, and no signal became a to-do until it was done, which needed a review).
BACKFILL_MIN_ROOM = 4000


# After a run the runner or the model refused for its size, the next ones fit a smaller prompt: 3/4 each time, down to
# half the limit; the first run that ends well goes back to the whole limit.
SQUEEZE_STEP, SQUEEZE_MIN = 0.75, 0.5


def fit_review_parts(build, parts, limit, memory=None, left=None):
    """parts with the REVIEW_TRIM blocks emptied, one at a time, until build(parts) fits limit characters (or none is
    left to empty); then what still fits is put back, last left out first. A block left out is dropped from memory too, so
    it isn't logged as read. left (a dict) gets {key: chars} of each block left out, for one log line per run, never their text."""
    whole, gone = parts, []
    for key in REVIEW_TRIM:
        if len(build(parts)) <= limit:
            break
        if parts.get(key):
            gone.append(key)
            parts = {**parts, key: ''}
    for key in gone[-2::-1]:  # a longer block after it made room for it too
        if len(build({**parts, key: whole[key]})) <= limit:
            parts = {**parts, key: whole[key]}
            gone.remove(key)
    for key in gone:
        if left is not None:
            left[key] = len(whole[key])
        for block in REVIEW_TRIM[key] if memory is not None else ():
            memory.drop(block)
    return parts


def block_room(build, parts, key, limit, cap):
    """The characters block key can take so build(parts) stays within limit, after its own heading (at most cap)."""
    heading = len(build({**parts, key: 'x'})) - len(build({**parts, key: ''})) - 1
    return min(cap, limit - len(build(parts)) - heading)


# A hosting layer's note while the owner signs in to an AI (a hosted Machine's ChatGPT or Claude sign-in): the dashboard
# says "Connecting ChatGPT…" instead of "Pick your AI" meanwhile. A sign-in gives up after 15 minutes; once it is
# done, the model takes a minute more to be set and reviews to turn on, so the note holds for a while after it too.
AI_CONNECTING_MINUTES = 16


AI_CONNECTED_MINUTES = 5


AI_CONNECTING_NAME = re.compile(r'[A-Za-z][A-Za-z0-9 .-]{0,29}')


def ai_connecting(config, current=None):
    """The AI the owner is signing in to right now, from the `needs_you_file` note with `ai_connecting` (no text: a
    release from before shows nothing for it): {'name', 'since'}, or None when no sign-in is going on, it stopped (the
    hosting layer takes the note away when it fails) or the note is older than a sign-in can take."""
    path = config.get('needs_you_file')
    if not path:
        return None
    try:
        notes = json.loads(Path(path).expanduser().read_text())
    except (OSError, ValueError):
        return None
    current = current or timeutil.clock()
    for note in notes if isinstance(notes, list) else []:
        if not isinstance(note, dict) or not isinstance(note.get('ai_connecting'), str) or not AI_CONNECTING_NAME.fullmatch(note['ai_connecting']):
            continue
        try:
            since = dt.datetime.fromisoformat(str(note.get('since')))
            done = dt.datetime.fromisoformat(str(note['done'])) if note.get('done') else None
        except ValueError:
            continue
        if since.tzinfo is None or (done and done.tzinfo is None):
            continue
        if (done and current - done > dt.timedelta(minutes=AI_CONNECTED_MINUTES)) or current - since > dt.timedelta(minutes=AI_CONNECTING_MINUTES):
            continue
        return {'name': note['ai_connecting'], 'since': since.isoformat()}
    return None


# A search by words alone when no message has every word: messages it shows, how much of them, and how many it finds (words_rest names the others)
WORDS_MOST, WORDS_CHARS, WORDS_FOUND = 12, 24_000, 40


def fit_events(rows, offset=0, budget=None, starts=None, owner_ids=()):
    """Full text where it fits; otherwise shorten bodies evenly and say how to read the rest. starts: {event_id: where
    a search matched in its body} (embeddings.starts): a body that is shortened shows that part. owner_ids: the
    owner's Slack user ids (review_view's owner_wrote)."""
    budget = answer_size.room(REVIEW_PAGE_CHARS) if budget is None else budget
    preview, starts = 40000, starts or {}
    views = [review_view(r, preview, offset, passage=starts.get(r['id']), owner_ids=owner_ids) for r in rows]
    while answer_size.size(views) > budget and preview > 0:
        preview = int(preview * 0.7)
        views = [review_view(r, preview, offset, passage=starts.get(r['id']), owner_ids=owner_ids) for r in rows]
    if answer_size.size(views) > budget:
        raise ValueError('Read fewer event_ids; metadata needs another page')
    return views


def event_page(rows, offset=0, row_offset=0, starts=None, owner_ids=(), piece=0, most=REVIEW_PAGE_CHARS, beside=0):
    """An explicit continuation, never a silently incomplete list of evidence. piece: how much of its text each message
    gets at least (or all that is left of it); what then doesn't fit is on the next page. Without it, 48 long messages asked
    for together came 9 characters at a time, and a review read on and on until its context was full, and started over (2026-12-23).
    beside: how much of the page something else in the answer takes."""
    budget, inner = min(most, answer_size.room(REVIEW_PAGE_CHARS)) - beside, min(most - 4000, answer_size.room(REVIEW_PAGE_CHARS - 4000)) - beside
    if offset < 0 or row_offset < 0 or row_offset > len(rows):
        raise ValueError('Use a valid body_offset and row_offset')
    remaining = rows[row_offset:]
    # Metadata needs space too. Select a row page first, then give its bodies all
    # the remaining room. Continuation IDs freeze selection across new syncs.
    count = 0
    for least in dict.fromkeys((piece, 0)):  # 0: not even one message with its piece fits
        for count in range(1, len(remaining) + 1):
            skeleton = [review_view(r, least, offset) for r in remaining[:count]]
            if answer_size.size(skeleton) > inner:
                count -= 1
                break
        if count:
            break
    selected = remaining[:count]
    result = {'events': fit_events(selected, offset, inner, starts, owner_ids),
              'total': len(rows), 'row_offset': row_offset,
              'remaining_event_ids': [r['id'] for r in remaining[count:]],
              'next_row_offset': row_offset + count if count < len(remaining) else None}
    # All returned payloads, including JSON escaping and continuation, are bounded.
    if answer_size.size(result) > budget:
        raise ValueError('Request a smaller list of event_ids')
    return result


def metadata_page(row, offset):
    """Original metadata is evidence too; expose a bounded, lossless text continuation. A note's worded values (a doc's
    title, a folder) come inside <untrusted>, as in its view (machine/store/review.py untrusted_note)."""
    from machine.store.review import note_source, untrusted_note
    metadata = row['metadata'] if isinstance(row['metadata'], dict) else json.loads(row['metadata'] or '{}')
    metadata = {k: v for k, v in metadata.items() if k != doc_shared.DOCUMENTS}  # for the owner's pages only (review.REVIEW_METADATA_SKIP)
    if note_source(row['kind']):
        metadata = untrusted_note({'title': '', 'body': ''}, metadata, note_source(row['kind']))[1]
    if row['kind'] == 'linkedin.message' and metadata.get('attachments'):
        from machine import ai_access
        metadata = {**metadata, 'attachments': [{**a, 'name': ai_access.untrusted(a['name'], 'linkedin')} if 'name' in a else a
                                                for a in metadata['attachments']]}
    text = encoded(metadata)
    if offset < 0 or offset > len(text):
        raise ValueError('Use a valid metadata_offset')
    length = min(20000, len(text) - offset)
    while True:
        result = {'id': row['id'], 'version': row['version'], 'metadata_text': text[offset:offset + length],
                  'metadata_chars': len(text), 'metadata_offset': offset,
                  'metadata_next_offset': offset + length if offset + length < len(text) else None}
        if answer_size.size(result) <= answer_size.room(REVIEW_PAGE_CHARS):
            return result
        length = int(length * 0.7)


# Told back to the agent (model-facing, like READ_IDS), never shown on the dashboard
READ_IDS = 'event_ids is a list of event ids, as numbers: [123, 456]'
READ_QUERY = 'query is words to search for, as text'
READ_OFFSET = 'body_offset and metadata_offset are one number, for one event id at a time: event_ids:[123], body_offset:1500'


def read_args(args):
    """events and related args as an agent sends them, in the shape they are read in: an optional argument sent as null
    is left out (a model's strict tool call sends every one; limit:null was a TypeError), one event id is a list of it,
    and ids given as digits are numbers. ids or a query of another shape are told back in words (ValueError)."""
    args = {k: v for k, v in args.items() if v is not None}
    ids = args.get('event_ids')
    if ids is not None:
        ids = [ids] if not isinstance(ids, list) else ids
        if not all(type(i) is int or isinstance(i, float) and i.is_integer() or isinstance(i, str) and i.strip().isdigit() for i in ids):
            raise ValueError(READ_IDS)
        args['event_ids'] = [int(i) for i in ids]
    query = args.get('query')
    if isinstance(query, list) and all(isinstance(q, str) for q in query):
        args['query'] = ' '.join(query)
    elif query is not None and not isinstance(query, str):
        raise ValueError(READ_QUERY)
    for name in ('body_offset', 'metadata_offset', 'row_offset'):
        given = args.get(name)
        if isinstance(given, dict) and len(given) == 1 and [str(i) for i in args.get('event_ids') or []] == [str(k) for k in given]:
            given = args[name] = next(iter(given.values()))  # {"126": 1500} for the one message asked: a review sent it so
        if given is not None and not (type(given) is int or isinstance(given, str) and given.strip().isdigit()):
            raise ValueError(READ_OFFSET)
    return args


def first_cards_report(db, accounts=(), current=None):
    """How fast a new install got to its first useful card, for the hosted health report: per source when its first
    import was in, each first-look pass (start, end, status, reason, cards), when the first card was shown on the
    dashboard, when the owner first acted on one (and how) and when the first to-do they approved showed up
    (first_useful_at). Timestamps, counts and codes only, never content. None
    on an install from before this was recorded. `db`: a plain sqlite3 connection to the events database."""
    rows = lambda sql, args=(): db.execute(sql, args).fetchall()
    if not rows("SELECT 1 FROM sqlite_master WHERE type='table' AND name='milestones'"):
        return None
    marks = {name: (at, detail) for name, at, detail in rows('SELECT name,at,detail FROM milestones')}
    since = (marks.get('tracking_since') or ('',))[0]
    current = current or dt.datetime.fromisoformat(now())
    out = {'since': since, 'sources': []}
    for account in accounts:
        if account.get('service') in SYSTEM_SERVICES:
            continue
        page, done = marks.get('first_page:' + account['id']), marks.get('first_import:' + account['id'])
        out['sources'].append({'service': str(account.get('service', 'gmail'))[:40], 'first_page_at': page and page[0], 'first_import_at': done and done[0]})
    # The first look: with reviews off, the auto previews; with reviews on, the quick first review and the regular
    # reviews up to the first that finished well (all from when this was recorded on)
    columns = 'run_id,status,started_at,finished_at,error,window_hours,planned,preview,promising'
    looks = rows(f"SELECT {columns} FROM review_runs WHERE preview=1 AND auto=1 "
                 "OR window_hours IS NOT NULL OR promising=1 ORDER BY started_at")
    regular = []
    for run in rows(f'SELECT {columns} FROM review_runs WHERE preview=0 AND window_hours IS NULL AND promising=0 '
                    'AND started_at>=? ORDER BY started_at', (since,)):
        regular.append(run)
        if run[1] == 'ok':
            break
    runs = sorted(looks + regular, key=lambda r: r[2])
    for name, part in (('quick', [r for r in runs if r[5]]), ('full', [r for r in runs if not r[5]])):
        if not part:
            continue
        cards = sum(rows('SELECT count(*) FROM suggestions WHERE created_at>=? AND created_at<=?', (r[2], r[3] or current.isoformat()))[0][0] for r in part)
        out[name] = {'started_at': part[0][2], 'finished_at': part[-1][3], 'status': part[-1][1], 'reason': part[-1][4],
                     'tries': len(part), 'planned': part[-1][6], 'cards': cards}
    ids = [r[0] for r in runs]
    unfinished = rows(f"SELECT count(*) FROM analyses WHERE last_error=? AND owner_run IN ({','.join('?' * len(ids))})", (review_loop.UNFINISHED, *ids))[0][0]
    if reasons := look_reasons(marks, [r[4] for r in runs], unfinished):
        out['batch_reasons'] = reasons
    if marks.get('first_dig_done'):
        out['dig'] = marks['first_dig_done'][1]  # why the first review stopped digging: cards, covered or usage (App.first_dig)
    first = rows('SELECT min(created_at),count(*) FROM suggestions')[0]
    out['cards'] = first[1]
    out['first_card_at'] = first[0] if first[0] and first[0] >= since else None
    shown = marks.get('first_card_shown')
    out['first_card_shown_at'] = shown and shown[0]
    acted = first_action(db, since)
    out['first_action_at'], out['first_action'] = (acted[1], FIRST_ACTIONS[acted[0]]) if acted else (None, None)
    out['first_finding_at'], out['first_finding_minutes'] = (found[0], found[1] and int(found[1])) if (found := marks.get(FIRST_FINDING)) else (None, None)  # out of older messages
    # The first approved one (Do it, Send, Mark done): a Not needed before it doesn't count as getting something done
    acted = first_action(db, since, tuple(c for c, a in FIRST_ACTIONS.items() if a != 'dismiss'))
    out['first_approved_at'], out['first_approved'] = (acted[1], FIRST_ACTIONS[acted[0]]) if acted else (None, None)
    # When the first to-do the owner went on to approve showed up (first_useful): the "time to the first useful to-do"
    out['first_useful_at'] = first_useful(db, since) if out['first_approved_at'] else None
    out.update(first_value(db, marks, since))
    # The AI's real check (model_check.py), for the setup page's AI step: whether it answered, and the provider's own
    # error (short, anything like a key taken out) when it didn't
    try:
        check = json.loads((marks.get('model_check') or (None, 'null'))[1] or 'null')
    except ValueError:
        check = None
    if isinstance(check, dict):
        out['model_check'] = {k: check.get(k) for k in ('model', 'ok', 'at', 'error', 'limit', 'failed', 'fallback', 'key_refused', 'no_model', 'resting', 'trying', 'signed_out') if check.get(k) is not None}
    # Where the first look is now, and about when the first cards come
    try:
        state = json.loads((marks.get('first_look_state') or (None, 'null'))[1] or 'null')
    except ValueError:
        state = None
    active = next((r for r in reversed(runs) if r[1] in ('starting', 'running', 'recovering')), None)
    eta = None
    if active:
        done = sum(len(json.loads(items)) for (items,) in rows("SELECT items FROM analyses WHERE owner_run=? AND status='complete'", (active[0],)))
        out['look'] = {'state': 'running', 'quick': bool(active[5]), 'done': done, 'planned': active[6] or 0}
        if not out['cards']:
            eta = first_eta_minutes({'planned': active[6] or 0, 'done': done, 'started_at': active[2],
                                     'regular': not (active[5] or active[7] or active[8])}, current=current, db=db)
    elif state and not marks.get('first_dig_done'):
        out['look'] = {k: state.get(k) for k in ('state', 'why', 'quick', 'waiting', 'retry_at')}
        if not out['cards']:
            eta = first_eta_minutes(look=state, current=current, db=db)
    if eta and not out['cards']:
        out['eta_minutes'] = eta
    return out


class ReviewApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {**dict.fromkeys(('events', 'related', 'begin_analysis'), 'events_action'), 'preview_review': 'preview_review_action', 'review_now': 'review_now_action',
               'review_context': 'review_context_action', 'review_failed': 'review_failed_action', 'answers_cut': 'answers_cut_action',
               'analysis_page': 'analysis_page_action', 'finish_analysis': 'finish_analysis_action',
               'enrich': 'enrich_action', 'looks_handled': 'looks_handled_action',
               'handoff_on_it': 'handoff_on_it_action'}

    def review_subject(self, card_id):
        """What Ask to review shows of an open to-do (machine/fleet/reviews.py): its ready draft (to, subject, text, revision) when
        it has one, else its result or plan (the to-do's text); and whether it is Work or Personal."""
        with self.store.connect() as db:
            row = db.execute('SELECT * FROM suggestions WHERE id=?', (str(card_id),)).fetchone()
            unplaced = bool(owner_area_open(db, str(card_id)))
        if not row:
            raise OwnerError('No such to-do')
        if row['status'] not in fleet.OPEN_CARD or str(row['dedupe_key']).startswith('fleet-review:'):
            raise OwnerError(i18n.t('This to-do can’t be reviewed'))
        scope = suggestion_scope(row['account_ids'], self.config.get('accounts', []), row['area'])
        found = {'scope': scope, 'unplaced': unplaced, 'title': row['title'], 'owner_only': meeting_prep.is_briefing(row['dedupe_key']), 'what': 'result', 'body': fleet_reviews._text(row['body'], fleet_reviews.BODY, True)}
        try:
            value = json.loads(row['next_action'] or 'null')
        except ValueError:
            value = None
        actions = value.get('actions') if isinstance(value, dict) and value.get('kind') == 'menu' else [value]
        draft = next((a for a in actions or [] if isinstance(a, dict) and a.get('kind') in fleet_reviews.DRAFT_KINDS and a.get('revision')), None)
        if row['status'] == 'prepared' and draft:
            to = draft.get('to') if isinstance(draft.get('to'), list) else [draft.get('to_name') or draft.get('to_email') or '']
            found.update(what='draft', body=fleet_reviews._text(next_actions.draft_text(draft), fleet_reviews.BODY, True),
                         subject=' '.join(str(draft.get('subject') or '').split()), to=', '.join(str(x) for x in to if x),
                         revision=draft['revision'])
        return found

    def review_write(self, card_id, what, subject, body, revision):
        """Changes the owner accepted from a review: into their draft (revise_draft, a new revision they read before Send)
        or into the to-do's text. Nothing is sent."""
        if what == 'draft':
            return self.store.revise_draft(str(card_id), revision, 'fleet-review', subject=subject, body=body)
        return self.store.review_body(str(card_id), body)

    def review_look(self, what, last, read):
        """read(), its answer kept for REVIEW_LOOK_SECONDS or until the next review ends (last: the newest ended one). Whether a
        project's next step waits reads what belongs to every project on a board, and a board looking back reads the whole
        Graph: up to a second each, and the worker asks twice a minute, all day. Only a review changes much about them."""
        kept, at, after = self.__dict__.setdefault('_review_looks', {}), dt.datetime.fromisoformat(now()), last and last['finished_at']
        held = kept.get(what)
        if not held or held[0] != after or not 0 <= (at - held[1]).total_seconds() < REVIEW_LOOK_SECONDS:
            held = kept[what] = (after, at, read())
        return held[2]

    def review_step(self, runner=None):
        """Start one isolated review turn when a batch of reviewable signals waits, independent of the
        heartbeat and the main chat session. One run at a time, with a gap between runs."""
        settings = self.config.get('review_worker') or {}
        enabled = settings.get('enabled')
        look = None
        if enabled:  # reviews just turned on: the first look's cards that want a draft get one
            self.store.prepare_first_look(ahead_budget.cap(self.ahead_per_day()[0]))  # as for a kind with no history yet
            # Keep the first look's waiting state up to date for the setup page until its first run starts or it ends;
            # drop 'sources' so an empty inbox never leaves a stale pending state in first_cards_report.
            with self.store.connect() as db:
                if not db.execute("SELECT 1 FROM review_runs WHERE status IN ('starting','running','recovering') LIMIT 1").fetchone():
                    look = self.first_look(db, wait=False)
                    self.store.note_first_look(db, None if (look or {}).get('why') in ('sources', 'quiet') else look)
        if not enabled:
            # Reviews off: only a preview starts here: the owner's, or the first look The Machine starts by itself once a
            # model and a source are there. A review still open from when they were on is followed to its end: left alone,
            # one that was cut off would count as running for good.
            with self.store.connect() as db:
                running = db.execute("SELECT 1 FROM review_runs WHERE status IN ('starting','running','recovering') LIMIT 1").fetchone()
                look = None if running else self.first_look(db, wait=False)
                due = (look or {}).get('state') == 'due'
                if not running:
                    self.store.note_first_look(db, look)
            # One usage check before every background turn (model_budget); the quick look, the first magic, may go further
            due = due and not self.background_pause(first=True, job='first_look')  # the whole first look: the first magic
            if not running and not due:
                return None
            if due:
                try:
                    self.start_preview(auto=True, quick=bool(look.get('quick')))
                except ValueError:  # nothing from the last week after all, or another review just started
                    return None
        runner = runner or self.preparation_gateway
        stamp = dt.datetime.fromisoformat(now())
        if enabled:
            self.look_back_step(stamp, look)
        with self.store.connect() as db:
            # What decides whether a run goes is read outside a write transaction, each read and note on its own: under the
            # write lock its reads held a press on a to-do past its busy timeout on a large, busy database. The lock is
            # taken only to claim the run (claim_run) or count its attempt, and what they depend on is read again under it.
            db.isolation_level = None
            run = db.execute("SELECT * FROM review_runs WHERE status IN ('starting','running','recovering') ORDER BY started_at LIMIT 1").fetchone()
            if run:
                run = dict(run)
                if run['retry_at'] and run['retry_at'] > now():
                    return None
                if run['status'] == 'starting' and run['updated_at'] > (stamp - dt.timedelta(minutes=1)).isoformat() and run['attempts']:
                    return None  # wait a minute before retrying an unconfirmed admission
            elif not enabled:
                return None
            else:
                settings = first_day_waits(db, settings, stamp)
                active = db.execute("SELECT * FROM analyses WHERE status IN ('running','retryable') ORDER BY started_at LIMIT 1").fetchone()
                recovery = active and service_review_ended(db, active)
                last = db.execute('SELECT status,finished_at,window_hours FROM review_runs WHERE finished_at IS NOT NULL ORDER BY finished_at DESC LIMIT 1').fetchone()
                # After failed runs, back off: 1, 2, 4… minutes up to 30, so a persistent
                # model or account failure can't start a new review every minute. A run that met the plan's usage
                # limit is no failure: the limit holds the next one until its reset (background_pause), then it goes.
                failed = self.store.reviews_failing(db)
                retry = min(settings.get('retry_seconds', 60) * 2 ** max(failed - 1, 0), settings.get('max_retry_seconds', 1800))
                # A batch being split while the AI answers goes on after the first gap (review_split.retry_soon); once the
                # AI failed its check and answers again (a sign-in back, an outage over) the next review goes at once,
                # not up to half an hour later (model_check.recovered_since: once per comeback)
                if failed and review_split.retry_soon(db):
                    retry = min(retry, settings.get('retry_seconds', 60))
                if failed and last and model_check.recovered_since(db, last['finished_at']):
                    retry = 0
                # The same claim resumed again after runs that ended ok without finishing it backs off by its attempts
                # (machine/app/review_loop.py): a minute apart, it was resumed about 35 times an hour
                if recovery and not failed:
                    retry = review_loop.resume_gap(active['attempts'], settings)
                    if active['attempts'] <= 1 and self.store.first_look_run(active['owner_run'], db):
                        retry = FIRST_LOOK_RESUME_SECONDS  # a new owner is waiting; once, then it backs off
                # The first review digs on (first_dig): its next batch right away, after a failure within the backoff above
                dig = None if recovery else self.first_dig(db, stamp)
                dig = dig if dig and 'left' in dig else None
                # A first look still ahead or digging comes back within minutes, not the regular half hour: a new owner
                # waits for their first to-do
                if dig or not db.execute("SELECT 1 FROM review_runs WHERE status='ok' LIMIT 1").fetchone():
                    retry = min(retry, FIRST_LOOK_RETRY_SECONDS)
                # Projects the owner just put on a board are sorted within minutes, with or without new signals
                # A next step to check gets no review of its own while signals come in: whichever review runs next gets it
                # (project_next.claim). Every message about a project on a board makes one due, so each used to start a
                # review within minutes. Alone, it goes once no review ended for steps_gap_seconds
                quiet = not last or (stamp - dt.datetime.fromisoformat(last['finished_at'])).total_seconds() >= settings.get('steps_gap_seconds', 3600)
                sort_due = bool(graph_board_reviews.unsorted_projects(db, 1)) or graph_board_reviews.fit_due(db, now()) or \
                    quiet and self.review_look('next steps', last, lambda: bool(project_next.pending(db, now(), 1)))
                # A new board looks through the history in rounds a few minutes apart, while the model's limits have room
                backfill_due = not sort_due and self.model_room() and not self.history_paced() and \
                    self.review_look('boards', last, lambda: graph_board_reviews.backfill_due(db, now()))
                asked = getattr(self, 'review_asked', 0) > time.time() - REVIEW_ASKED_SECONDS  # the owner's Review now
                gap = retry if recovery or failed else settings.get('sort_gap_seconds', 60) if sort_due else \
                    settings.get('backfill_gap_seconds', 180) if backfill_due else settings.get('gap_seconds', 600)
                sort_due = sort_due or backfill_due
                if last and last['status'] == 'ok' and last['window_hours'] and not recovery:
                    gap = min(gap, 60)  # after the quick first review, the rest follows right away
                if dig and not failed:
                    gap = 0
                # ok runs that never claimed a batch back off the same way (machine/store/review_backoff.py)
                gap = review_backoff.empty_gap(review_backoff.empty_in_a_row(db), gap, settings)
                if last and (stamp - dt.datetime.fromisoformat(last['finished_at'])).total_seconds() < gap and not asked:
                    return None
                # Leave a review claimed elsewhere (a manual run) alone until it ends or expires.
                if not recovery and db.execute("SELECT 1 FROM analyses WHERE status IN ('running','retryable') AND coalesce(resumed_at,started_at)>?",
                              ((stamp - dt.timedelta(hours=1)).isoformat(),)).fetchone():
                    return None
                # Reviews just turned on and nothing reviewed yet: first a quick look at the newest mail, at once (no
                # waiting for a batch or for the rest of the import); the regular reviews take the rest after it.
                quick = 0 if recovery else self.quick_first_review(db)
                if quick and not last and not asked and self.first_mail_pending(db, self.mail_backfill(db)):
                    return None
                # Claude signed out (Needs you says it): every review would fail the same way, so none starts until the
                # AI's check answers again (first_look.claude_signed_out_hold); the owner's Check now still goes
                if not asked and self.claude_signed_out_hold(db):
                    review_pause.note(db, {'window': 'signin', 'until': None})
                    return None
                # The quick look waits for the AI's real check (model_check.py), as the first look with reviews off
                # does: reviews turned on by the hosted setup seconds after a Claude sign-in started it before the new
                # sign-in answered, and its one call failed (2026-12-13). The check runs from the review worker.
                if quick and not asked and not has_model(self.config, wait=False, answered=db):
                    return None
                # One usage check before every background turn (model_budget). New signals are not paced per day, only
                # at the week's WEEK_CAP and the 5-hour window; the owner's Review now goes like their own chat.
                # The night pause (machine/night_pause.py): new signals wait for the catch-up before morning. Never a run
                # to recover, the first look or its digging, or the owner's Check now.
                night =None if recovery or quick or dig or asked else self.night_hold(db, stamp)
                if night:
                    review_pause.note(db, {'window': 'night', 'until': night.timestamp()})
                    return None
                if self.switch_hold():
                    return None  # the AI is being switched: the next round, seconds later, is on the new one
                self.review_paused = self.background_pause(first=bool(quick or dig), owner=asked, job='review', db=db, signals=True)
                review_pause.note(db, self.review_paused)  # for a hosted Machine's stall alert
                if self.review_paused:
                    return None
                # A ceiling on regular runs an hour, whatever made them run (review_loop.py): an ERROR once an hour
                if not quick and not dig and not asked and review_loop.over_cap(db, stamp, settings):
                    if time.time() - getattr(self, 'review_cap_noted', 0) >= 3600:
                        self.review_cap_noted = time.time()
                        review_loop.report(db, 'cap', 'reviews an hour reached the cap, next review waits', 'review_step', self.store.code_version)
                    return None
                if quick:
                    run = {'run_id': uuid.uuid4().hex, 'status': 'starting', 'started_at': now(), 'attempts': 0}
                    if not claim_run(db):
                        return None
                    db.execute('INSERT INTO review_runs(run_id,status,started_at,updated_at,planned,auto,window_hours,budget) VALUES(?,?,?,?,?,1,?,?)',
                               (run['run_id'], 'starting', run['started_at'], run['started_at'], quick, QUICK_LOOK_HOURS, QUICK_LOOK_SIGNALS))
                    self.note_dig_start(db)
                else:
                    # Each run has a fixed cost (instructions, status, context), so wait for a batch: enough signals, or
                    # the oldest one from a person has waited long enough; newsletters, notifications and receipts wait
                    # longer (machine/store/review_wait.py) and join the next review
                    waiting, sources = self.review_waiting(db)
                    young = bool(waiting) and review_wait.hold(db, settings, review_max_wait(settings), sources, settings.get('min_signals', 40)) > stamp
                    # A new mailbox: its first review starts as soon as its first import is in, as one review, not one
                    # halfway through the import and another after it (never past the usual longest wait).
                    mail = self.mail_backfill(db) if not recovery else {'filling': [], 'fresh': []}
                    # While the first review digs, its next batch goes at once: no waiting for a batch or for the rest of the import
                    nxt = bool(dig and dig['left'])
                    if mail['filling'] and young and not sort_due and not nxt:
                        return None
                    if not recovery and not mail['fresh'] and not sort_due and not nxt and (not waiting or (waiting < settings.get('min_signals', 40) and young and not asked)):
                        return None
                    if not waiting and not recovery and not sort_due:
                        return None
                    run = {'run_id': uuid.uuid4().hex, 'status': 'starting', 'started_at': now(), 'attempts': 0}
                    budget = first_look_batch(dig['left']) if nxt else RUN_SIGNAL_BUDGET
                    if not claim_run(db):
                        return None
                    db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at,planned,budget,promising) VALUES(?,?,?,?,?,?,?)",
                               (run['run_id'], 'starting', run['started_at'], run['started_at'], min(dig['left'] if nxt else waiting, budget), budget if nxt else None, int(nxt)))
                    self.review_asked = 0
            if run['status'] == 'starting':
                if not db.in_transaction:
                    db.execute('BEGIN IMMEDIATE')
                if not db.execute("UPDATE review_runs SET attempts=attempts+1,updated_at=? WHERE run_id=? AND status='starting'", (now(), run['run_id'])).rowcount:
                    return None  # it moved on since it was read
        self.store.first_look_wake = None  # a run owns the work now; later mail uses the normal cadence
        expired = (stamp - dt.datetime.fromisoformat(run['started_at'])).total_seconds() > (
            settings.get('timeout_seconds', 1500) + settings.get('outage_grace_seconds', 600))
        # Gone from its session (absent, below) for longer than restart recovery takes to resume it: stop it, which ends it
        # as lost once the Gateway confirms nothing of it runs.
        absent = run.get('error') == 'run_absent' and run.get('error_at') and \
            (stamp - dt.datetime.fromisoformat(run['error_at'])).total_seconds() >= RESTART_RECOVERY_SECONDS
        # Stop/reconcile only this worker's exact run, never the main chat. Don't
        # release custody merely because a network request timed out.
        unwanted = run['status'] == 'starting' and not enabled and not run['preview']  # reviews went off before it began
        action = 'stop' if expired or absent or unwanted or run['status'] == 'recovering' else 'start' if run['status'] == 'starting' else 'status'
        request = {'kind': 'review', 'job_id': run['run_id'], 'action': action}
        if action == 'status' and (stamp - dt.datetime.fromisoformat(run['started_at'])).total_seconds() >= REVIEW_PROBE_SECONDS:
            # A Gateway restart ends a run without a terminal state for its id: the runner also checks the run is still
            # in its session, so a lost one ends now instead of after the timeout (a first look sat still for 35 minutes)
            request['probe'] = True
        whys = []  # why it isn't batched (review_loop.WHY)
        most = self.start_limit(self.on_fallback(request)) if request['action'] == 'start' else PROMPT_LIMIT
        offered_edits, batch = [], None  # batch: the extra lines a batched review gets (batch_review.py), when it goes that way
        if request['action'] == 'start':
            # A first look's run while the main model fails: on another AI the owner signed in that answered (model_check.py)
            with self.store.connect() as db:
                other = self.first_look_model(run['run_id'], db)
            if other:
                request['provider'], request['model'] = other.split('/', 1)
                LOG.info('first look on fallback provider=%s', request['provider'])
            self.store.note_rule_files(RULE_FILES)
            self.store.note_notes_files(self.config.get('openclaw_workspace') or WORKSPACE, self.config)  # USER.md as this review gets it (machine/runs/note_history.py)
            memory = recall(self, 'review', {'run': run['run_id']}, PROMPT_LIMIT)  # what was learned, as one list of what it read
            parts = dict(preferences=memory.text('history'), facts=memory.text('facts'), slipped=self.store.slipped(run['run_id']),
                         promises=memory.text('promises'), unnamed=self.store.unnamed_text(run['run_id']), roles=self.store.role_text(run['run_id']),
                         notes=self.store.notes_to_learn(), handoffs=self.waiting_handoffs_text(),
                         sorting=self.store.sort_text(run['run_id']), sources=source_notes(
                             [*account_services(self.config), *(a['service'] for a in coding_chats.accounts(self.config, self.store))]) + companies_prompt(self.config),
                         fitting=self.store.fit_text(run['run_id']), backfill='', boards='', first_look=self.store.first_look_run(run['run_id']),
                         batch_facts='\n\n'.join(filter(None, (memory.text('batch_facts'), memory.text('retained')))),  # both differ per batch
                         orgs=self.store.org_check_text(run['run_id']), look_back=self.look_back_ids())
            with self.store.connect() as db:
                steps = project_next.claim(db, run['run_id'], now())
            parts['next_steps'] = encoded(steps) if steps else ''
            who_next = feature_flags.on(self.config, 'review_who_next')
            build = lambda parts: review_prompt(run['run_id'], self.review_accounts(), who_next=who_next, **parts)
            # Every block within one budget (smaller after a run refused for its size): what can go goes first, then a
            # board's look through the history and the once-a-day board check take the room left, as they record what
            # they ask of this run once built
            limit = int((most - PROMPT_RESERVE) * getattr(self, 'review_squeeze', 1.0))
            with self.store.connect() as db:
                looking = db.execute("SELECT 1 FROM board_backfills WHERE state='running' LIMIT 1").fetchone()
            left = {}
            # A batched run's calls have their own, larger budget (batch_review.PROMPT_CHARS): they get these blocks
            # whole, and what they read of what was learned, whatever the agent prompt leaves out for its limit
            whole, whole_rows = {key: parts.get(key) for key in REVIEW_TRIM}, memory.rows()
            parts = fit_review_parts(build, parts, limit - (BACKFILL_MIN_ROOM if looking else 0), memory, left)
            room = block_room(build, parts, 'backfill', limit, graph_board_reviews.BACKFILL_CHARS)
            parts['backfill'] = self.backfill_text(run['run_id'], chars=room) if looking and room >= BACKFILL_MIN_ROOM // 2 else ''
            parts = fit_review_parts(build, parts, limit, memory, left)  # a first counterpart bigger than its room
            room = block_room(build, parts, 'boards', limit, BOARDS_CHARS)
            parts['boards'] = self.store.boards_text(run['run_id'], chars=room) if room > 0 else ''
            request['message'] = build(parts)
            try:  # drafts the owner rewrote, or answered themselves instead: lasting habits go into that channel's voice
                lines = self.store.edits_to_learn()
                if lines:
                    voices = self.store.voices_text()
                    block = ("\n\nDrafts the owner rewrote before sending, or answered themselves instead, shown once. Compare each draft with what they wrote. "
                             "When the difference shows how they write on that channel beyond that one message (length, tone, greeting, sign-off, language, "
                             "capitals, punctuation, emoji, formality), update that channel's voice: remember_fact kind=voice, channel, " + VOICE_TEXT + ", "
                             "edit_id. Skip differences in content or facts.\n"
                             + (f"Current voices:\n{voices}\n" if voices else '') + lines)
                    if len(request['message']) + len(block) < most - 2000:
                        request['message'] += block
                        offered_edits += re.findall(r'\(edit_id ([^)]+)\)', lines)
            except Exception as error:
                LOG.error('edits to learn error=%s', type(error).__name__)
            try:  # style notes no voice or rule came from yet (older ones, or ones a preparation didn't keep)
                lines = self.store.style_notes_to_learn()
                if lines:
                    voices = self.store.voices_text()
                    block = ("\n\nNotes where the owner said how a draft should have been written, not learned from yet, shown once. When one holds beyond "
                             "its card, work it into that channel's voice: remember_fact kind=voice, channel, " + VOICE_TEXT + ", "
                             "decision_id; how a kind of task is done is kind=draft, with decision_id and " + FACT_QUOTE_HINT + ". Skip notes that only fit that one message.\n"
                             + (f"Current voices:\n{voices}\n" if voices else '') + lines)
                    if len(request['message']) + len(block) < most - 2000:
                        request['message'] += block
                        offered_edits += ['note:' + value for value in re.findall(r'\(decision_id ([^)]+)\)', lines)]
            except Exception as error:
                LOG.error('style notes error=%s', type(error).__name__)
            try:  # condense what was learned, now and then, so it stays short and doesn't contradict itself
                lines = self.store.condense_text()
                if lines:
                    voices = self.store.voices_text()
                    block = ("\n\nCondense what you've learned, conservatively. Everything current, with ids:\n" + lines
                             + (f"\nVoices (how the owner writes per channel):\n{voices}" if voices else '') +
                             "\nOnly merge notes that say the same thing, overlap, or contradict each other: remember_fact replaces=[their ids], "
                             "text=<one sentence that keeps everything still true>, kind=draft for rules, else " + FACT_KIND_HINT + ". Where they contradict, the newer one (higher id) wins. "
                             "A note about how the owner writes on one channel goes into that channel's voice: remember_fact kind=voice, channel, "
                             + VOICE_TEXT + ", replaces=[ids]. A note a newer one made outdated merges into the newer one. "
                             "Notes marked likely the same are close in meaning: check those first, and merge them unless they really differ. "
                             "Never drop something nothing else still says, and leave a note alone when unsure. The originals stay as history and the owner can undo a merge. "
                             "A fact (not a draft rule) about one specific person, organization or project, with no about yet: tie it once with remember_fact id=<its id>, "
                             "about=[their graph node_ids], found with graph. One about the owner themselves or about the world stays without.")
                    block += self.skills_from_notes_prompt()
                    if len(request['message']) + len(block) < most - 2000:
                        request['message'] += block
                        offered_edits.append('condense:' + now()[:10])
            except Exception as error:
                LOG.error('condense error=%s', type(error).__name__)
            extra = []  # the same lines for a batched review
            try:  # "There's a skill for this": installed skills that aren't ready here, while there is room this week
                hint = self.skills.hint_prompt() if getattr(self, 'skills', None) else ''
                if hint and len(request['message']) + len(hint) < most - 1500:
                    request['message'] += '\n\n' + hint
                    extra.append(hint)
            except Exception as error:
                LOG.error('skill hint error=%s', type(error).__name__)
            if getattr(self, 'fleet', None):
                try:  # who a task can go to through The Machine (Hand it off)
                    people = sorted(self.fleet.handoff_people().items(), key=lambda p: p[1])[:20]
                    block = ("\n\nTeammates in the owner's Work Fleet, each with their own Machine: "
                             + '; '.join(f'{n} <{e}>' for e, n in people)
                             + ". A task that is one of theirs is offered as a handoff to their Machine (Hand it off): add "
                             "handoff_to (their email above) to suggest, so the to-do's Hand off starts with them. Name "
                             "a teammate as the one to hand it to only with handoff_to.")
                    if people and len(request['message']) + len(block) <= most:
                        request['message'] += block
                        extra.append(block.strip())
                except Exception as error:
                    LOG.error('fleet teammates error=%s', type(error).__name__)
            # Batched calls instead of an agent turn: every run with nothing to look up (batch_fits)
            batched = self.batch_review_on()  # its calls get every block whole (batch_review.PROMPT_CHARS)
            if batched and batch_fits(parts, offered_edits, self.batch_owner_md()):
                batch = '\n\n'.join(extra)
            else:
                whys = [*([] if batched else ['failed']), *(key for key in AGENT_PARTS if parts.get(key)), *(['learning'] if offered_edits else [])] or ['no_room']
        # Offering learning context is not delivery: a Gateway outage must leave it eligible on retry.
        if len(request.get('message') or '') > most:  # the runner would refuse it on every retry: say so and end the run
            if getattr(self, 'review_squeeze', 1.0) == 1.0:  # once, not on every smaller retry after it
                LOG.error('review prompt too long chars=%s limit=%s', len(request['message']), most)
            receipt = {'status': 'error', 'error': 'prompt_too_long', 'error_phase': 'runtime'}
        elif batch is not None:
            # its own calls, ended here: a final receipt like the runner's (batch_review.py); None when the claim is
            # one only an agent turn takes: that turn starts below, in this run, and resumes the claim
            receipt = self.batch_review(run, request, whole_rows, {**parts, **whole}, batch)
            if receipt is None:
                batch, whys = None, [self.__dict__.pop('_batch_handed', 'no_room')]
        else:
            receipt = None
        if receipt is None:
            if request['action'] == 'start' and left and getattr(self, 'review_left_out', None) != run['run_id']:  # each run once, not every retry of its start
                self.review_left_out = run['run_id']
                LOG.warning('review prompt over limit=%s: left out %s', most, start_message.sizes(left))
            if request['action'] == 'start':  # what this start offers; a retry resends the first start's, with its own list
                request['_offered'] = offered_edits
                request['_memory'] = memory.rows()
                self.review_begun(run['run_id'], whys, request)
            receipt = runner(request)
            offered_edits = request.get('_offered', offered_edits)
        result = receipt.get('status', 'unavailable')
        if result == 'admitted' and request.get('_memory'):  # what the admitted start read of what was learned
            memory_use.record(self.store, 'review', request['_memory'], run['run_id'])
        # The run's record, log lines and error reports of its end (notes): after its state is saved and its claim given
        # back, so none of them can leave the run starting or the claim running. One that fails is reported by its
        # type and place only.
        notes = []
        result = self.review_end(run, result, receipt, batch, offered_edits, expired, action, stamp, notes)
        for note in notes:  # only once the run's end is saved: review_end raising runs none of them
            try:
                note()
            except Exception as error:  # noqa: BLE001 (best effort: the run's end is saved already)
                self.review_note_failed(error)
        return result

    def review_sized(self, run):
        """How many messages this run's finished batches held, as a size class, and why it ran long if it did, for the daily numbers (speed_days.py)."""
        with self.store.connect() as db:
            messages = db.execute("SELECT coalesce(sum(json_array_length(items)),0) FROM analyses WHERE owner_session=? AND status='complete'",
                                  (REVIEW_SESSION_PREFIX + run['run_id'],)).fetchone()[0]
            why = db.execute('SELECT agent_why FROM review_runs WHERE run_id=?', (run['run_id'],)).fetchone()
        speed_days.review(messages, (dt.datetime.fromisoformat(now()) - dt.datetime.fromisoformat(run['started_at'])).total_seconds(),
                          review_loop.reason(why and why[0]))

    def review_note_failed(self, error):
        """A failure in what a run's end only notes or reads: its type and a fixed place, never its words."""
        self.store.record_error('review', type(error).__name__, 'review end note failed', 'machine/app/review.py', 'review_step')

    def review_begun(self, run_id, whys, request):
        """Why this run is an agent turn and on which kind of AI, kept for its report (review_loop.cause); never in its way."""
        try:
            ref = f"{request['provider']}/{request['model']}" if request.get('model') else '/'.join(background_model(self.config) or ()) or openclaw_model(self.config)
            why = review_loop.begun(whys, review_loop.ai(self.config, ref))
            with self.store.connect() as db:
                db.execute('UPDATE review_runs SET agent_why=? WHERE run_id=?', (why, run_id))
        except Exception as error:  # noqa: BLE001 (only a report hangs on it)
            self.review_note_failed(error)

    def review_loop_noted(self, kind, message, function):
        with self.store.connect() as db:
            review_loop.report(db, kind, message, function, self.store.code_version)

    def review_read(self, read, default, notes):
        """What a run's end reads to decide (the AI's health, a split, a count), or `default` when the read fails: a
        read never keeps the run's end from being saved. Its failure is noted (review_note_failed)."""
        try:
            return read()
        except Exception as error:  # noqa: BLE001
            notes.append(lambda failed=error: self.review_note_failed(failed))  # `error` is gone after the except
            return default

    def review_agent_progress(self, db, run_id):
        """An agent turn's end: batching comes back only when it made progress on a claim (finished one) or no claim is
        left unfinished; a claim done is no longer counted as failing batched (batch_review_on)."""
        done = {r[0] for r in db.execute("SELECT id FROM analyses WHERE owner_run=? AND status='complete'", (run_id,))}
        open_ = {r[0] for r in db.execute("SELECT id FROM analyses WHERE status IN ('running','retryable')")}
        fails = self.__dict__.get('_batch_fails', {})
        for claim in [c for c in fails if c not in open_]:
            fails.pop(claim)
        if done or not open_:
            self.__dict__.pop('_batch_agent_next', None)
            self.__dict__.pop('_batch_no_answer', None)

    def review_stamp(self, run_id, error):
        with self.store.connect() as db:
            run_stamp.models(db, run_id, REVIEW_SESSION_PREFIX + run_id, self.config.get('agent_db') or AGENT_DB, now())
            run_stamp.failed(db, run_id, error)

    def review_recheck(self):
        with self.store.connect() as db:
            model_check.ask_recheck(db)

    def review_end(self, run, result, receipt, batch, offered_edits, expired, action, stamp, notes):
        """review_step's end: the run's state as the receipt says, saved in one transaction; what to log and report
        goes into notes, which review_step runs after it."""
        with self.store.connect() as db:
            if result == 'admitted':
                self.background_started()
                db.executemany('INSERT OR IGNORE INTO edits_offered(edit_id,run_id,offered_at) VALUES(?,?,?)',
                               [(value, run['run_id'], now()) for value in offered_edits])
                db.execute("UPDATE review_runs SET status='running',updated_at=?,error=NULL,error_phase=NULL,retry_at=NULL,unavailable_since=NULL WHERE run_id=?", (now(), run['run_id']))
            elif result in REVIEW_TERMINAL:
                getattr(self, 'model_usage_wake', threading.Event()).set()  # read the limits again after a run
                if batch is None and result != 'ok' and self.review_read(lambda: batched_run(db, run['run_id']), True, notes):
                    self._batch_agent_next = True  # a batched run lost mid-run (the service stopped): next, an agent turn
                elif batch is None:  # an agent turn ended: the next run may be batched again once it made progress
                    self.review_read(lambda: self.review_agent_progress(db, run['run_id']), None, notes)
                # A review that still ends with NO_REPLY (older instructions, or a model that says it anyway): on a CLI
                # runtime (Claude Code) OpenClaw fails that silent ending as an empty response, after the work: a run
                # whose batch finish_analysis saved is a finished review.
                if result == 'error' and receipt.get('silent_end') and self.review_read(lambda: db.execute(
                        "SELECT 1 FROM analyses WHERE owner_run=? AND owner_session=? AND status='complete' LIMIT 1",
                        (run['run_id'], REVIEW_SESSION_PREFIX + run['run_id'])).fetchone(), None, notes):
                    result = 'ok'
                fallback = {'error':'runtime_error','timed_out':'runtime_timeout','aborted':'runtime_aborted','lost':'runtime_lost'}
                error = (receipt.get('error') if receipt.get('error') in REVIEW_FAILURES else fallback.get(result)) if result!='ok' else None
                phase = (receipt.get('error_phase') if receipt.get('error_phase') in REVIEW_FAILURE_PHASES else 'runtime') if error else None
                reason = receipt.get('reason') if receipt.get('reason') in REVIEW_REASONS else None
                named = reason if error == 'runtime_error' and reason in NAMED_REASONS else error  # what it keeps: a sign-in that ended, never just "runtime_error"
                # A first look's pass whose batch was saved is finished, whatever the runtime said after it (2026-10-27:
                # a 9-hour first look). Its error code still goes to the error reports and the log.
                status = 'ok' if error and self.review_read(lambda: self.store.first_look_run(run['run_id'], db) and self.store.review_batch_saved(db, run['run_id']), False, notes) else result
                # A run lost in a Gateway restart whose review OpenClaw's restart recovery then finished in the same session
                # (service_run): every batch it claimed is saved. The review didn't die: no failure, no error report.
                resumed = result == 'lost' and self.review_read(lambda: self.store.review_batch_saved(db, run['run_id']), False, notes)
                status = 'ok' if resumed else status
                # Refused for its size (here or by the model's context): the next run, a minute or so later, is smaller
                if error == 'prompt_too_long' or receipt.get('reason') == 'context_overflow':
                    self.review_squeeze = max(SQUEEZE_MIN, getattr(self, 'review_squeeze', 1.0) * SQUEEZE_STEP)
                elif status == 'ok':
                    self.review_squeeze = 1.0
                db.execute('UPDATE review_runs SET status=?,error=?,error_phase=?,last_error=coalesce(?,last_error),last_error_phase=coalesce(?,last_error_phase),error_at=CASE WHEN ? IS NOT NULL THEN ? ELSE error_at END,finished_at=?,updated_at=?,retry_at=NULL,unavailable_since=NULL WHERE run_id=?',
                           (status,None if status == 'ok' else named,None if status == 'ok' else phase,named,phase,error,now(),now(),now(),run['run_id']))
                # its run's record (machine/runs/run_stamp.py): the model of each try as OpenClaw kept them, then why the last one
                # failed; after the run's end is saved, like the reports below
                notes.append(lambda: self.review_stamp(run['run_id'], error))
                notes.append(lambda: self.review_sized(run))
                # Terminal runtime proof makes its unfinished claim immediately
                # transferable. No event is marked reviewed by this recovery. A failure that may be the batch's own
                # counts on it: from review_split.SPLIT_AFTER on, the next run takes half of it (machine/store/review_split.py).
                # Only while the AI answers its check: a failure while it doesn't (a sign-in gone) is the AI's, not the batch's.
                on_batch = status != 'ok' and review_split.batch_failure(error, reason) and self.review_read(lambda: model_check.answering(db), False, notes)
                # A run that ended ok with its claim unfinished (an agent turn that never got to finish_analysis): the same
                # batch would be reviewed again. A failure on the batch, marked so its next batched run defers what only an
                # agent turn could read (batch_read), and an ERROR (review_loop.py)
                unfinished = status == 'ok' and bool(self.review_read(lambda: review_loop.unfinished_claim(db, run['run_id']), None, notes))
                cause = self.review_read(lambda: review_loop.cause(db, run['run_id']), '', notes) if unfinished or error == review_loop.UNFINISHED else ''
                db.execute("UPDATE analyses SET status='retryable',last_error=CASE WHEN ? THEN ? ELSE coalesce(last_error,'run_interrupted') END,error_at=?,failures=failures+? WHERE owner_session=? AND owner_run=? AND status IN ('running','retryable')",
                           (int(unfinished or error == review_loop.UNFINISHED), review_loop.UNFINISHED, now(), int(on_batch or unfinished), REVIEW_SESSION_PREFIX + run['run_id'], run['run_id']))
                if unfinished:
                    notes.append(lambda: self.review_loop_noted('unfinished', f'review end ok, not closed: {cause}', 'review_end'))
                if status == 'error' and (error == 'usage_limited' or self.plan_waits() or self.ai_away(db)):
                    # Tried again now and then until the plan has room, or its provider is back: the last row says so, not one for each try
                    db.execute("""DELETE FROM review_runs WHERE status='error' AND error=? AND run_id!=? AND finished_at>
                                  coalesce((SELECT max(finished_at) FROM review_runs WHERE status!='error' OR error!=?),'')""", (named, run['run_id'], named))
                if resumed:
                    notes.append(lambda: LOG.info('review runtime outcome=lost resumed=ok'))
                elif error == 'usage_limited':
                    # The plan's usage limit: an expected state, not an error. Its batch goes back (above) and the next
                    # review waits for the reset (note_usage_limit, background_pause), like the rest of the background work.
                    notes.append(lambda: LOG.info('review paused for the usage limit'))
                elif error:
                    # The error reports: its error code with its reason, and its phase with what follows, all from fixed
                    # lists (machine/error_feed.py), as a preparation's (machine/app/preparation.py); a bare "runtime" told nothing
                    # ("retry chunk": its next run takes half the batch; words error_words.py keeps, like the cloud's copy)
                    # A sign-in the AI can't use is the owner's to fix (SIGNIN_REASONS): left out, like the usage limit above.
                    after = 'retry chunk' if on_batch and self.review_read(lambda: review_split.splitting(db.execute(
                        'SELECT failures FROM analyses WHERE owner_run=? AND status=? LIMIT 1', (run['run_id'], 'retryable')).fetchone()), False, notes) else 'retry'
                    if reason not in SIGNIN_REASONS:
                        kind = error + ('.' + reason if reason else '')
                        notes.append(lambda: self.store.record_error('review', kind, f'{phase or "runtime"} {after}' + (f': {cause}' if cause else ''), 'assistant.py', 'review_step'))
                    # A generic runtime error may be a sign-in that lapsed since the AI's last check passed: checked again,
                    # so it shows with the provider's words, and its comeback restarts the reviews (model_check.py). A
                    # limit or a dropped connection says what it is already. A failure on the batch itself is checked too:
                    # only an AI that answers lets review_split set a signal aside.
                    if error == 'runtime_error' or on_batch:
                        notes.append(self.review_recheck)
                    saved = self.review_read(lambda: db.execute("SELECT count(*) FROM analyses WHERE owner_run=? AND owner_session=? AND status='complete'",
                                                                (run['run_id'], REVIEW_SESSION_PREFIX + run['run_id'])).fetchone()[0], None, notes)
                    line = ('review runtime outcome=%s error=%s phase=%s saved_claims=%s' + (' reason=%s' if reason else '') + (' counted=ok' if status == 'ok' else ''),
                            result, error, phase, saved, *([reason] if reason else []))
                    notes.append(lambda: LOG.warning(*line))
                result = status
            elif result == 'absent':
                # Its turn is gone from its session and nothing else runs there: a Gateway restart. OpenClaw's restart
                # recovery resumes the session under a new run id within seconds of the Gateway's start, and that turn
                # carries on this review (service_run). Wait for it, from the first time it was seen gone; the action
                # above stops the run once RESTART_RECOVERY_SECONDS passed without it (2026-11: runtime_lost on hosted
                # Machines came right after Gateway restarts, while recovery was about to resume the session).
                db.execute("UPDATE review_runs SET error='run_absent',error_phase=NULL,error_at=CASE WHEN error='run_absent' AND error_at IS NOT NULL THEN error_at ELSE ? END,retry_at=NULL,unavailable_since=NULL,updated_at=? WHERE run_id=?",
                           (now(), now(), run['run_id']))
            elif result == 'unavailable':
                db.execute("UPDATE review_runs SET status=CASE WHEN ? THEN 'recovering' ELSE status END,error='openclaw_unavailable',error_phase='connection',last_error='connection_error',last_error_phase='connection',error_at=?,unavailable_since=coalesce(unavailable_since,?),retry_at=?,updated_at=? WHERE run_id=?",
                           (int(expired), now(), now(), (stamp + dt.timedelta(seconds=60)).isoformat(), now(), run['run_id']))
            else:
                db.execute("UPDATE review_runs SET status=CASE WHEN ? THEN 'recovering' ELSE status END,error=?,error_phase=NULL,retry_at=NULL,unavailable_since=NULL,updated_at=? WHERE run_id=?",
                           (int(action == 'stop'), 'completion_unconfirmed' if action == 'stop' else None, now(), run['run_id']))
        return result

    def review_waiting(self, db):
        """How many signals wait for a review, and the sources whose signals count (review_wait.connected)."""
        sources = review_wait.connected(self.config.get('accounts'))
        return db.execute(f'SELECT count(*) FROM events WHERE analyzed_version<version AND deferrals<? AND {review_wait.CONNECTED}',
                          (SET_ASIDE_AFTER, sources)).fetchone()[0], sources

    def review_queue(self, db, current=None):
        """With reviews on and none running: how many signals wait for the next review and about when it starts."""
        settings = self.config.get('review_worker') or {}
        if not settings.get('enabled') or db.execute("SELECT 1 FROM review_runs WHERE status IN ('starting','running','recovering')").fetchone():
            return None
        waiting, sources = self.review_waiting(db)
        current = current or dt.datetime.fromisoformat(now())
        settings = first_day_waits(db, settings, current)
        mail = self.mail_backfill(db)
        first = not db.execute("SELECT 1 FROM review_runs WHERE status='ok'").fetchone()
        hold = review_wait.hold(db, settings, review_max_wait(settings), sources, settings.get('min_signals', 40)) if waiting else None
        if mail['filling'] and (not hold or hold > current):
            # The first import of a mailbox is still coming in: the review starts when it is in (at the latest at hold)
            return {'waiting': waiting, 'planned': min(waiting, RUN_SIGNAL_BUDGET), 'starts_at': hold and hold.isoformat(),
                    'why': 'mail', 'first': first}
        if not waiting:
            return None
        night = self.night_hold(db, current)
        if night:  # paused for the night: they wait for the catch-up
            return {'waiting': waiting, 'planned': min(waiting, RUN_SIGNAL_BUDGET), 'starts_at': night.isoformat(), 'why': 'night', 'first': first}
        last = db.execute('SELECT finished_at FROM review_runs WHERE finished_at IS NOT NULL ORDER BY finished_at DESC LIMIT 1').fetchone()
        after_gap = dt.datetime.fromisoformat(last[0]) + dt.timedelta(seconds=settings.get('gap_seconds', 600)) if last else current
        full = waiting >= settings.get('min_signals', 40) or bool(mail['fresh'])
        batch = current if full else hold
        return {'waiting': waiting, 'planned': min(waiting, RUN_SIGNAL_BUDGET), 'starts_at': max(after_gap, batch, current).isoformat(),
                'why': 'mail_in' if mail['fresh'] and after_gap <= current else 'batch' if batch >= after_gap and not full else 'gap',
                'first': first}

    def night_hold(self, db, current=None):
        """While the night pause holds the reviews of new signals (machine/night_pause.py): when it ends, the catch-up
        (an aware UTC datetime); else None. Never before the first review finished, on a new install's first day, with
        review_worker night_pause false, or within night_pause.IDLE_SECONDS of the owner's last use."""
        if (self.config.get('review_worker') or {}).get('night_pause') is False:
            return None
        current = current or timeutil.clock()
        hours = timeutil.WORK_HOURS
        summary = notify.digest_time(self.config.get('digest_at', '08:30'), hours['morning'], hours['start'], hours['end'])
        until = night_pause.held_until(current.astimezone(timeutil.local_tz()), timeutil.quiet_hours(), summary, hours)
        if not until or not db.execute("SELECT 1 FROM review_runs WHERE status='ok' LIMIT 1").fetchone():
            return None
        since = (db.execute("SELECT at FROM milestones WHERE name='tracking_since'").fetchone() or [''])[0]
        if since and since > (current - dt.timedelta(hours=night_pause.NEW_INSTALL_HOURS)).isoformat():
            return None  # setup and the first look's day go on
        if night_pause.used_lately(self.owner_last_use(db), current.timestamp()):
            return None
        return until.astimezone(dt.timezone.utc)

    def owner_last_use(self, db):
        """When the owner last used The Machine (epoch seconds, 0 when unknown): a dashboard or the app in use (notify's
        presence and its kept visit), a message in their own chat or on Telegram (owner_wrote_at), a tap on a to-do
        (a decision from the dashboard, Telegram, chat or voice)."""
        times = [notify.last_seen(), getattr(self, 'owner_wrote_at', 0) or 0]
        try:
            row = db.execute("SELECT value FROM notify_prefs WHERE key='_visit_last'").fetchone()
            times.append(float(row[0] or 0) if row else 0)
        except (sqlite3.Error, ValueError, TypeError):
            pass  # no notify_prefs yet
        try:  # the newest first: it stops at the owner's last decision
            row = db.execute('SELECT created_at FROM decisions WHERE source IN (' + ','.join('?' * len(notify.OWNER_SOURCES))
                             + ') ORDER BY rowid DESC LIMIT 1', notify.OWNER_SOURCES).fetchone()
            times.append(dt.datetime.fromisoformat(row[0]).timestamp() if row else 0)
        except (sqlite3.Error, ValueError, TypeError):
            pass
        return max(times)

    def review_tick(self):
        """Seconds until the review worker looks again: FIRST_LOOK_TICK_SECONDS while a first look's batch runs or it
        digs on between batches (the owner watches it), and on a new install that has not reviewed yet while its first
        mail comes in or a new source's first page is due (first_page_due; the first look starts within seconds of the AI
        sign-in or the first page, not a tick later), else
        REVIEW_TICK_SECONDS. Never an error."""
        try:
            with self.store.connect() as db:
                current = dt.datetime.fromisoformat(now())
                live = db.execute("SELECT 1 FROM review_runs WHERE status IN ('starting','running','recovering') AND "
                                  "((preview=1 AND auto=1) OR window_hours IS NOT NULL OR promising=1) LIMIT 1").fetchone() or (
                    db.execute("SELECT 1 FROM milestones WHERE name='first_dig' AND at>?",
                               ((current - dt.timedelta(hours=FIRST_DIG_HOURS)).isoformat(),)).fetchone()
                    and not db.execute("SELECT 1 FROM milestones WHERE name='first_dig_done'").fetchone()) or (
                    (self.config.get('review_worker') or {}).get('first_look') is not False
                    and not db.execute('SELECT 1 FROM review_runs LIMIT 1').fetchone()
                    and (db.execute('SELECT 1 FROM events WHERE ingested_at>? AND history=0 LIMIT 1', ((current - dt.timedelta(hours=1)).isoformat(),)).fetchone()
                         or self.first_page_due(db, current)))
        except (sqlite3.Error, ValueError):
            return REVIEW_TICK_SECONDS
        return FIRST_LOOK_TICK_SECONDS if live else REVIEW_TICK_SECONDS

    def first_page_due(self, db, current):
        """On an install new today, a source whose first page is not in yet: it is about to land (the Machine restarts
        right after a source is connected), so the review worker already looks every few seconds. A 15 s tick set
        before the first page landed held a new owner's first look up to 15 s (agent users, 2026-11-08)."""
        since = (db.execute("SELECT at FROM milestones WHERE name='tracking_since'").fetchone() or [''])[0]
        if not since or since < (current - dt.timedelta(days=1)).isoformat():
            return False
        sources = [a['id'] for a in self.config.get('accounts', []) if a.get('id') and a.get('service') not in SYSTEM_SERVICES]
        landed = {r[0][len('first_page:'):] for r in db.execute("SELECT name FROM milestones WHERE name LIKE 'first_page:%'")}
        return any(s not in landed for s in sources)

    def review_live(self):
        """What the dashboard shows of reviews while they happen: runs in progress, the next one, the first look."""
        with self.store.connect() as db:
            runs = [self.store.review_run_view(db, dict(r)) for r in
                    db.execute("SELECT * FROM review_runs WHERE status IN ('starting','running','recovering') ORDER BY started_at DESC")]
            for run in runs:
                run['steps'] = review_steps(db, run, self.config.get('agent_db'))
            # The newest card: the dashboard shows a card as soon as a running review saves it, not after the review
            newest = db.execute('SELECT count(*),max(created_at) FROM suggestions').fetchone()
            queue, look = self.review_queue(db), self.first_look(db, wait=False)  # polled every 5 s: never on `models status`
            # Before the first to-do ever: about when the first ones come (first_eta_minutes), for the empty state
            eta = None if newest[0] else first_eta_minutes(
                {'planned': runs[0].get('planned') or runs[0].get('claimed_count') or 0, 'done': runs[0].get('done_count') or 0,
                 'started_at': runs[0]['started_at'],
                 'regular': not (runs[0]['window_hours'] or runs[0]['preview'] or runs[0]['promising'])} if runs else None, look, queue, db=db)
            dig = self.first_dig_live(db)
            ending = None if dig else self.first_look_ending(db)
            return {'runs': runs, 'queue': queue, 'first_look': look, 'first_dig': dig,
                    'first_look_end': ending['at'] if ending else None,
                    'cards': {'count': newest[0], 'newest': newest[1]}, 'ai_connecting': ai_connecting(self.config), 'first_eta': eta}

    def start_preview(self, auto=False, quick=False):
        """`assistant preview`: one regular review run (same session, prompt and tool) over the last
        week's signals, for a new install with reviews still off. Its cards are shown on the dashboard
        only (see Store.suggest); review_step monitors the run. Config stays as it is."""
        if (self.config.get('review_worker') or {}).get('enabled'):
            raise OwnerError('Checks are already on: new to-dos arrive by themselves. See assistant tasks or the dashboard.')
        accounts = [a['id'] for a in self.config['accounts']]
        hours = QUICK_LOOK_HOURS if quick else PREVIEW_DAYS * 24
        # The first look by itself: after the quick one, it digs on with the most promising FIRST_LOOK_NEXT_SIGNALS of the week
        nxt = auto and not quick
        budget = QUICK_LOOK_SIGNALS if quick else FIRST_LOOK_NEXT_SIGNALS if nxt else RUN_SIGNAL_BUDGET
        since = (dt.datetime.fromisoformat(now()) - dt.timedelta(hours=hours)).isoformat()
        with self.store.connect() as db:
            waiting = db.execute('SELECT count(*) FROM events WHERE analyzed_version<version AND deferrals<? AND occurred_at>=? AND account_id IN ('
                                 + ','.join('?' for _ in accounts) + ')', (SET_ASIDE_AFTER, since, *accounts)).fetchone()[0] if accounts else 0  # before the write lock
            db.execute('BEGIN IMMEDIATE')
            run = db.execute("SELECT run_id,started_at,preview FROM review_runs WHERE status IN ('starting','running','recovering') LIMIT 1").fetchone()
            if run and run['preview']:
                return {'run_id': run['run_id'], 'started_at': run['started_at'], 'attached': True}  # follow the running preview
            if run or db.execute("SELECT 1 FROM analyses WHERE status='running' AND coalesce(resumed_at,started_at)>?",
                                 ((dt.datetime.fromisoformat(now()) - dt.timedelta(hours=1)).isoformat(),)).fetchone():
                raise OwnerError('Another check is running. Try again when it has finished (assistant reviews).')
            if not waiting:
                raise OwnerError(f'No unchecked signals from the last {PREVIEW_DAYS} days yet. Check assistant sources; the first import can take a few minutes.')
            run_id, started = uuid.uuid4().hex, now()
            db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at,preview,auto,planned,window_hours,budget,promising) VALUES(?,'starting',?,?,1,?,?,?,?,?)",
                       (run_id, started, started, int(auto), min(waiting, budget), QUICK_LOOK_HOURS if quick else None, budget if quick or nxt else None, int(nxt)))
            if quick:
                self.note_dig_start(db)
        return {'run_id': run_id, 'started_at': started, 'waiting': waiting, 'signals': min(waiting, budget)}

    def watch_first_look(self):
        """Set up the worker's early wake before the first collectors start."""
        if (self.config.get('review_worker') or {}).get('first_look') is not False:
            with self.store.connect() as db:
                if not db.execute('SELECT 1 FROM review_runs LIMIT 1').fetchone():
                    self.store.first_look_wake = self.review_wake = threading.Event()

    def review_wait(self, seconds):
        wake = getattr(self.store, 'first_look_wake', None)
        if wake is None:
            return self.stop.wait(seconds)
        wake.wait(seconds)
        wake.clear()  # anything saved by now is visible to the checks below
        return self.stop.is_set()

    def review_rounds(self):
        """The review worker's rounds, each on its own round_connections, with the look at when the next one is due."""
        seconds = self.review_tick()
        while not self.review_wait(seconds):
            with round_connections():
                yield
                seconds = self.review_tick()

    def review_worker(self):
        others, cpu = 0.0, StepCpu('review')
        for _ in self.review_rounds():
            cpu.begin()
            try:
                with cpu.step('follow_config'):self.follow_config()
            except Exception as error:LOG.error('config follow error=%s',type(error).__name__)
            try:  # the AI's real check when one is due (model_check.py), in a thread of its own
                with cpu.step('model_check_kick'):self.model_check_kick()
            except Exception as error:LOG.error('model check error=%s',type(error).__name__)
            try:  # no good review for days while messages wait: the team hears it once a day (ai_silent.py)
                with cpu.step('reviews_silent'):self.reviews_silent_note()
            except Exception as error:LOG.error('reviews silent error=%s',type(error).__name__)
            try:  # automated signals sorted by a small model before a review reads them (first_pass.py)
                with cpu.step('first_pass'):self.first_pass_step()
            except Exception as error:LOG.error('first pass error=%s',type(error).__name__)
            try:
                # The first look's next batch as soon as one ended, not a tick later (review_tick)
                with cpu.step('review'):ended = self.review_step() in REVIEW_TERMINAL
                if ended and self.review_tick() < REVIEW_TICK_SECONDS:
                    self.fresh_usage()  # by what the batch that just ended used (ModelPacingApp.fresh_usage)
                    with cpu.step('review'):self.review_step()
            except Exception as error:loop_failed(LOG,'review worker',error)
            if time.monotonic() - others < REVIEW_TICK_SECONDS:
                continue  # the rest keeps its own pace while the first look is checked more often
            others = time.monotonic()
            try:
                with cpu.step('profile'):self.profile_step()
            except Exception as error:LOG.error('profile worker error=%s',type(error).__name__)
            try:
                with cpu.step('first_profile'):self.first_profile_step()
            except Exception as error:LOG.error('first profile error=%s',type(error).__name__)
            try:
                with cpu.step('orgs_backfill'):self.orgs_backfill_step()
            except Exception as error:LOG.error('orgs backfill error=%s',type(error).__name__)
            try:
                with cpu.step('share_history'):self.share_history_step()
            except Exception as error:LOG.error('share history error=%s',type(error).__name__)
            try:  # after the other background profile turns, which go first when due
                with cpu.step('roles_backlog'):self.roles_backlog_step()
            except Exception as error:LOG.error('roles backlog error=%s',type(error).__name__)
            try:
                with cpu.step('recap'):self.recap_step()
            except Exception as error:LOG.error('recap error=%s',type(error).__name__)
            try:
                with cpu.step('still_needed'):self.still_needed_step()
            except Exception as error:LOG.error('still needed error=%s',type(error).__name__)
            try:
                with cpu.step('blockers'):self.blockers_step()
            except Exception as error:LOG.error('daily blockers error=%s',type(error).__name__)

    def blockers_step(self):
        """Projects' blockers once a day without a review (ReviewStore.daily_blockers), only once reviews are on: like
        the reviews' own to-dos, none before."""
        if (self.config.get('review_worker') or {}).get('enabled'):
            return self.store.daily_blockers()
        return False

    def preview_review_action(self, name, args, owner_dashboard=False):
        return self.start_preview()

    def review_now_action(self, name, args, owner_dashboard=False):
        # the dashboard's Review now while reviews wait for the budget: the owner's own, like a preview
        if not owner_dashboard:
            raise OwnerError('Only the owner can do this, on the dashboard')
        if not (self.config.get('review_worker') or {}).get('enabled'):
            return self.start_preview()
        self.review_asked, self.review_paused = time.time(), None
        LOG.info('review now asked')
        return {'asked': True}

    def review_context_action(self, name, args, owner_dashboard=False):
        return self.store.review_context(args['owner_session'], args.get('owner_run'))

    def review_failed_action(self, name, args, owner_dashboard=False):
        return self.store.review_failed(args['owner_session'], args['owner_run'], args['reason'], args.get('terminal', False))

    def answers_cut_action(self, name, args, owner_dashboard=False):
        return self.store.answers_cut(args['owner_session'], args['owner_run'], args['kept'])

    def analysis_page_action(self, name, args, owner_dashboard=False):
        result = self.store.analysis_page(args['analysis_id'], args.get('page', 1), args.get('row_offset', 0))
        self.store.review_given(args['analysis_id'], result)
        return result

    def finish_analysis_action(self, name, args, owner_dashboard=False):
        if args.get('_review_session'):  # a turn restart recovery resumed answers for its session's run (service_run)
            args = {**args, '_review_run': service_run(args['_review_session'], args.get('_review_run'))}
        try:
            return self.finish_analysis_now(args)
        except Exception as error:
            if args.get('_review_run'):  # why, for the report when the run stops after it (review_loop.cause)
                said = f"{args['_review_run']} {review_loop.refusal(error)}"
                try:
                    with self.store.connect() as db:
                        db.execute('UPDATE analyses SET refused=? WHERE id=? AND owner_run=?', (said, args.get('analysis_id'), args['_review_run']))
                except sqlite3.Error as failed:
                    LOG.warning('review refusal not kept error=%s', type(failed).__name__)
            raise

    def finish_analysis_now(self, args):
        if args.get('_review_run'):  # a review that got "Boards to suggest" or "Boards to sort" answers them before it finishes
            with self.store.connect() as db:
                graph.board_check_answer(db, args['_review_run'], args.get('boards'))
                graph_board_reviews.sort_answer(db, args['_review_run'], args.get('sorted'))
                graph_board_reviews.fit_answer(db, args['_review_run'], args.get('fits'))
                graph_board_reviews.backfill_answer(db, args['_review_run'], args.get('fits'))
                project_org_checks.org_check_answer(db, args['_review_run'], args.get('orgs'))  # "Project organizations to check"
        return self.store.finish_analysis(args['analysis_id'], args.get('summary', ''), args.get('_review_session'), args.get('_review_run'), args.get('reviewed_ids'), args.get('projects'),
                                         args.get('stages'), args.get('team'), args.get('replies'), args.get('read'), args.get('no_todo'),
                                         args.get('_released_ids'), args.get('next_steps'))

    def enrich_action(self, name, args, owner_dashboard=False):
        # the CLI: status, or one domain now
        if args.get('domain'):
            try:
                found = enrichment.lookup(self.store.connect, self.config, args['domain'], now())
            except enrichment.EnrichmentError as error:
                raise ValueError(str(error)) from None
            self.graph_dirty.set()
            return found
        with self.store.connect() as db:
            return {**enrichment.status(db, self.config), 'people': enrichment.people_status(db)}

    def looks_handled_action(self, name, args, owner_dashboard=False):
        ids = args.get('event_ids') or []
        if self.store.only_trouble(ids):  # "handled: the final retry failed", said a review of the to-do that watched the payment
            raise ValueError(f'Not handled: a failed payment or a new dispute settles nothing. Call suggest with card_id {args["suggestion_id"]}, '
                             'these event_ids, and a title and body with what happened and what to do now, or leave the to-do as it is')
        with self.store.connect() as db:
            private = coding_chats.private_evidence(db, ids)
        if private:
            if not any(coding_chats.owner_quote(json.loads(r['metadata']), args.get('owner_quote')) for r in private):
                raise ValueError('A coding session needs an exact quote in an Owner turn that confirms completion')
            # Never copy a private session quote or link into a to-do with other readers.
            return self.store.looks_handled(args['suggestion_id'], 'The owner reported finishing the work', ids, private_reason=True)
        self.same_matter(args['suggestion_id'], ids)
        if args.get('plan_changed') is True:  # a newer message overturned its plan: it closes by itself (Store.plan_changed)
            return self.store.plan_changed(args['suggestion_id'], args.get('reason'), args.get('event_ids') or [])
        if args.get('paid') is True:  # a newer message shows a bill to-do paid: it closes by itself (Store.bill_paid)
            return self.store.bill_paid(args['suggestion_id'], args.get('reason'), args.get('event_ids') or [])
        return self.store.looks_handled(args['suggestion_id'], args.get('reason'), args.get('event_ids') or [])

    def same_matter(self, suggestion_id, event_ids):
        """Refuses messages about someone else as proof that a to-do is done (machine/store/whose_matter.py)."""
        with self.store.connect() as db:
            card = db.execute('SELECT * FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
            if card and event_ids and whose_matter.someone_else(db, card, event_ids, self.config):
                raise ValueError(f'Not handled: these messages are about someone else than to-do {suggestion_id}. Leave it as it is, or name '
                                 'the message about its own person or organization that shows it done. What they settle for someone else needs no new to-do')

    def handoff_on_it_action(self, name, args, owner_dashboard=False):
        # the review: a message the owner sent or a call they joined shows they took a waiting handoff on
        if not getattr(self, 'fleet', None):
            raise OwnerError('This Machine is not on the Network')
        return self.fleet.handoff_on_it(str(args.get('ask_id') or ''), args.get('event_id'))

    @property
    def run_reads(self):
        """What each to-do's run read whole already (prep_reads.RunReads), for this service's life."""
        return self.__dict__.setdefault('_run_reads', RunReads())

    def read_marked(self, args, result, known):
        """An events or related result in a to-do's run: what it shows now is read, what it left out says so."""
        self.run_reads.mark(args.get('_prep_run'), result.get('events') or ())
        if known:
            result = {**result, 'already_read': known, 'note': ALREADY_READ}
        return result

    def review_accounts(self):
        return [a['id'] for a in self.config['accounts']] + coding_chats.account_ids(self.config, getattr(self, 'store', None))

    def meetings_for_run(self, rows, args):
        """What a search found, for a Work to-do's run: a meeting its start wouldn't name is only a time (meeting_titles.private_rows).
        Any other reader's, and a Personal to-do's, stay as they are."""
        run = args.get('_prep_run')
        if not run or not any(r['kind'] == 'calendar.event' for r in rows):
            return rows
        with self.store.connect() as db:
            todo = db.execute('SELECT suggestion_id FROM preparations WHERE job_id=? UNION SELECT suggestion_id FROM preparation_runs WHERE job_id=?', (str(run), str(run))).fetchone()
        return self.meetings_for_todo(rows, todo[0]) if todo else rows

    def meetings_for_todo(self, rows, suggestion_id):
        """meetings_for_run, by the to-do: also for its start's own list (related_lines)."""
        side = self.lookup_side(suggestion_id) if any(r['kind'] == 'calendar.event' for r in rows) else None
        if not side or side[2] != 'work':
            return rows
        with self.store.connect() as db:
            own = db.execute('SELECT event_ids FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()[0]
            return meeting_titles.private_rows(db, rows, side, set(json.loads(own or '[]')))

    def events_action(self, name, args, owner_dashboard=False):
        """signals_action, and with a to-do run's search by words the parts of email files that answer it (attachment_passages.for_search)."""
        result = self.signals_action(name, args, owner_dashboard)
        asked = str(args.get('query') or '').strip()
        if asked and name in ('events', 'related') and args.get('_prep_run') and isinstance(result, dict) and not args.get('mailbox') \
                and (name == 'related' or args.get('event_ids') is None) and not args.get('kinds') and not (args.get('body_offset') or args.get('row_offset')):
            wanted = args.get('account_ids')
            files = attachment_passages.for_search(self, args['_prep_run'], browser_history.readable(self.config['accounts']) if wanted in ('all', ['all']) else wanted or [], asked)
            if files:
                result = {**result, 'email_files': files}
        return result

    def signals_action(self, name, args, owner_dashboard=False):
        # reading signals (events, related) and starting a review (begin_analysis), on explicit accounts only; never
        # Browser history stays out of the general events and related tools (browser_history.readable).
        if name == 'events' and args.get('skill_reads') is not None and not owner_dashboard:
            return self.skill_reads_action(args)  # a skill's one-call reads, each made through this same path (machine/skills/reads.py)
        if name in ('events', 'related'):
            args = read_args(args)
        by_id = args.get('event_ids') is not None
        by_id_only = name == 'events' and bool(args.get('event_ids') and args.get('query')) and not args.get('mailbox')
        if by_id_only:
            args = {**args, 'query': ''}  # ids are read as they are: words on top hid messages that are there and called them unavailable
        accounts = browser_history.readable(self.config['accounts'])
        if not any(args.get(k) for k in ('_prep_run', '_routine_session')):
            chats = coding_chats.account_ids(self.config, getattr(self, 'store', None))
            accounts += self.in_run_accounts(args, chats) if args.get('_in_run') else chats
        selected = args.get('account_ids', [])
        scope = self.routine_read_scope(args) if name in ('events', 'related') and args.get('_routine_session') else None
        if scope is not None:  # a routine's run a message started: that message's area only, never "all"
            accounts = [a for a in accounts if a in scope]
            if selected in ('all', ['all']):
                raise ValueError('This run reads only the accounts of the messages that started it: ' + json.dumps(accounts))
        if name in ('events', 'related') and (piece := self.takeover_scope(args)) is not None:  # a prepared piece of work that comes back: Work connections only
            accounts = [a for a in accounts if a in piece]
        if name in ('events', 'related') and selected in ('all', ['all']):
            selected = accounts  # search everything, asked for explicitly
        elif isinstance(selected, list):  # every account named, Browser history's left out (Talk and the CLI name them all)
            selected = [a for a in selected if a in accounts or a not in {x['id'] for x in self.config['accounts']}]
        if name in ('events', 'related') and isinstance(selected, list):
            selected = notes_out_of_run(self.config, args, selected)
        if name in ['events', 'begin_analysis', 'related'] and (not selected or not set(selected) <= set(accounts)):
            raise ValueError('Choose explicit configured account_ids (' + json.dumps(accounts) + ', or ["all"] to search every account with events '
                             'or related); cross-account reads must be intentional. A to-do\'s own accounts are its account_ids in status.')
        if name == 'related':
            if not args.get('event_ids') and not str(args.get('query') or '').strip():
                raise ValueError('Give event_ids, a query or both')
            query = str(args.get('query') or '')
            if not embeddings.settings(self.config) and not query.strip():  # no meaning search here: the given signals' own words
                query = ' '.join(r['title'] for r in self.store.events(selected, event_ids=[int(i) for i in args['event_ids']]))
            found, semantic = self.related(selected, args.get('event_ids') or (), query,
                                           min(int(args.get('limit') or 8), embeddings.MAX_LIMIT), args.get('exclude_event_ids') or ())
            score = dict(found)
            rows = marked(sorted(self.store.events(selected, event_ids=list(score)), key=lambda r: list(score).index(r['id'])), args.get('_prep_run'), owner=owner_dashboard)
            rows = self.for_a_finding(self.for_a_page(self.meetings_for_run(rows, args), args), args)
            rows = coding_chats.reviewable(rows) if args.get('_review_read') else rows  # a review never reads an uploaded note
            rows, known = read_once(self.run_reads, args, rows, embeddings.starts(found))  # a to-do's run: what it read whole already is a note
            result = event_page(rows, int(args.get('body_offset') or 0), int(args.get('row_offset') or 0), starts=embeddings.starts(found),
                                owner_ids=self.store.owner_user_ids)
            for view in result['events']:
                view['similarity'] = score.get(view['id'])
            return {**self.read_marked(args, result, known), 'semantic': semantic}
        if name == 'events' and args.get('mailbox') is True:
            # Older than what is collected: the mailboxes' own search, live and read-only; what it finds is kept to link
            ids, failed = self.mailbox_lookup(selected, args.get('query'), args.get('limit') or 5)
            rows = sorted(self.store.events(selected, event_ids=ids), key=lambda r: ids.index(r['id'])) if ids else []
            result = event_page(rows, int(args.get('body_offset') or 0), int(args.get('row_offset') or 0),
                                owner_ids=self.store.owner_user_ids if rows else ())
            if failed:
                result['mailbox_errors'] = failed
            if not ids:
                result['note'] = 'Nothing in those mailboxes matches. Try other words (the person\'s address, part of the subject).'
            return result
        held, most_rows = None, None  # all that a search by words found, and how many of them are shown
        starts, most = {}, REVIEW_PAGE_CHARS  # where a search matched in a long body, and how much one answer may hold
        asked, close = str(args.get('query') or ''), {}  # what was searched, and how close in meaning each message is to it
        if name == 'events' and args.get('semantic') and str(args.get('query') or '').strip() and args.get('event_ids') is None and embeddings.settings(self.config):
            # Meaning and keywords fused, best first; the plain keyword search stays the default.
            # The dashboard waits for it: a slow embedding server falls back to keywords in seconds, not minutes.
            # words: those keywords alone, at once (the dashboard shows them while meaning is still on its way).
            if args.get('words'):
                with self.store.connect() as db:  # a title with every word asked leads, as below
                    found = embeddings.words_lead(embeddings.fts_ids(db, selected, str(args['query']), min(int(args.get('limit') or 40), 40)),
                                                  embeddings.best_word_hits(db, selected, str(args['query']), 1), 3)
                    found, semantic = [(i, None) for i in found], False
            else:
                found, semantic = self.related(selected, (), str(args['query']), min(int(args.get('limit') or 40), 40), timeout=8 if args.get('full') else 30, page=bool(args.get('full') and owner_dashboard))
            order, starts, close = [i for i, _ in found], embeddings.starts(found), dict(found)
            if semantic:  # the best match by words stays in the first three: a name or place asked is never buried
                with self.store.connect() as db:
                    order = embeddings.words_lead(order, embeddings.best_word_hits(db, selected, str(args['query']), 1), 3)
            args = {**args, 'event_ids': order, 'query': ''}
        elif name == 'events' and args.get('semantic') and str(args.get('query') or '').strip() and args.get('event_ids') is None:
            # No search by meaning on this Machine. Messages with every word come as they always did; when there is none (a
            # question rarely is one message's words), the ones with most of the words, each shown where they are.
            # held: all that is found, for the ones not shown to be named (words_rest). most_rows: how many are shown
            query, most_rows = ' '.join(embeddings.search_words(str(args['query']))), max(int(args.get('limit') or 40), 1)
            held = self.store.events(selected, query, most_rows + words_rest.LISTED, kinds=args.get('kinds'))
            starts = {event_id: at for event_id, at in embeddings.word_passages(held, query) if at}
            # The only message with every word can be the question itself, read already: then the ones with most of them too
            if not held or not read_once(self.run_reads, args, held, starts)[0]:
                with self.store.connect() as db:
                    order = embeddings.fts_ids(db, selected, query, WORDS_FOUND, kinds=args.get('kinds'))
                there = {r['id']: r for r in self.store.events(selected, event_ids=order)} if order else {}
                found = embeddings.word_passages([there[i] for i in order if i in there], query)
                starts, held = {event_id: at for event_id, at in found if at}, [there[event_id] for event_id, _ in found]
                args, most, most_rows = {**args, 'event_ids': [r['id'] for r in held]}, WORDS_CHARS, min(most_rows, WORDS_MOST)
            args = {**args, 'query': ''}
        if name == 'events':
            kinds = args.get('kinds')
            if kinds is not None and not (isinstance(kinds, list) and all(isinstance(k, str) and re.fullmatch(r'[a-z_]+\.[a-z_]+', k) for k in kinds)):
                raise ValueError('kinds is a list of event kinds')
            plain = held is None and bool(asked.strip()) and args.get('event_ids') is None and not args.get('full')  # one more than asked: whether more match
            rows = held if held is not None else self.store.events(selected, args.get('query', ''), int(args.get('limit', 40)) + plain, event_ids=args.get('event_ids'), kinds=kinds)

            def readable(rows):
                rows = self.for_a_finding(self.for_a_page(self.meetings_for_run(marked(rows, args.get('_prep_run'), owner=owner_dashboard), args), args), args)
                return coding_chats.reviewable(rows) if args.get('_review_read') else rows  # a review never reads an uploaded note
            rows = readable(rows)
            if args.get('semantic') and args.get('event_ids') is not None:
                rows.sort(key=lambda r: args['event_ids'].index(r['id']) if r['id'] in args['event_ids'] else 0)
                rows = fold_previews(rows)  # a phone's preview of a message found in full shows once, as the message
            # The CLI reads whole rows; agent tool results must stay under OpenClaw's size cut.
            if args.get('full'):
                rows = rows[:most_rows]
                if args.get('weigh') and asked.strip():  # the owner's own search: which of them hardly have to do with it
                    with self.store.connect() as db:
                        far = embeddings.weak(db, asked, rows, close)
                    rows = [{**r, 'weak': True} if r['id'] in far else r for r in rows if not (r['id'] in far and embeddings.few_words(asked))]
                return marked(rows, whole=True, owner=owner_dashboard)
            if args.get('metadata_offset') is not None:
                if len(args.get('event_ids') or []) != 1 or len(rows) != 1:
                    raise ValueError('Read metadata with one explicit, available event_id')
                return metadata_page(rows[0], int(args['metadata_offset']))
            more = plain and len(rows) > max(int(args.get('limit', 40)), 1)
            rows = rows[:max(int(args.get('limit', 40)), 1)] if more else rows
            shown, known = read_once(self.run_reads, args, rows, starts)  # a to-do's run: what it read whole already is a note
            left, rest, first = [], {}, not (int(args.get('body_offset') or 0) or int(args.get('row_offset') or 0))
            if held is not None:  # what the run read already takes no place among the ones shown
                total, shown, left = len(shown), shown[:most_rows], shown[most_rows:]
            words = query if held is not None else asked if plain and not more else ''  # a plain search that found more than asked says so instead
            if rows and words and first:
                near = []
                if args.get('event_ids') is None and len(left) < words_rest.LISTED:  # every word was found: the nearest without them all
                    with self.store.connect() as db:
                        ids = words_rest.weaker(db, selected, words, rows, kinds)
                        near = self.store.events(selected, event_ids=ids, search_db=db) if ids else []
                    near = read_once(self.run_reads, args, readable(near), starts)[0] if near else []
                out = {r['id'] for r in left}
                rest = words_rest.named(left, [r for r in rows if r['id'] not in out], self.store.owner_user_ids, min(most, answer_size.room(REVIEW_PAGE_CHARS)), near)
            result = event_page(shown, int(args.get('body_offset') or 0), int(args.get('row_offset') or 0), starts=starts,
                                owner_ids=self.store.owner_user_ids, piece=REVIEW_PREVIEW_CHARS if by_id else 0, most=most, beside=answer_size.size(rest) if rest else 0)
            if held is not None:
                result['total'] = total  # what the run read already is under already_read
            result |= rest
            if more:
                result['more_match'] = words_rest.MORE
            if by_id:  # not for a search: that would name ids this reader can't see
                result['unavailable_event_ids'] = sorted(set(args['event_ids']) - {r['id'] for r in rows})
            if by_id_only:
                result['query_not_applied'] = QUERY_NOT_APPLIED
            if answer_size.size(result) > answer_size.room(REVIEW_PAGE_CHARS):
                raise ValueError('Request a smaller list of event_ids')
            if args.get('_review_read'):
                self.store.review_given(None, result)
            return self.read_marked(args, result, known)
        if name == 'begin_analysis':
            result = self.store.begin_analysis(selected, answer_size.batch(int(args.get('limit', 40))), args.get('_review_session'), args.get('_review_run'))
            if isinstance(result, dict) and result.get('analysis_id'):
                with self.store.connect() as db:
                    result['projects'] = graph.active_projects(db)  # reuse these names in finish_analysis and suggest
                    if args.get('_review_run'):
                        steps = project_next.claimed(db, args['_review_run'], now())
                        if steps:
                            result['next_steps'] = steps
                    mine = claim_reply.claimed_projects(db, claim_reply.claim_ids(db, result['analysis_id']), self.config)
                    result['boards'] = claim_reply.boards(db, result['analysis_id'], self.config, mine)  # the boards, and where this claim's projects stand
                    off_board = claim_reply.done_when(db, mine)  # this claim's projects on no board with a done when
                    if off_board:
                        result['done_when'] = off_board
                team = self.team_accounts()
                if team:  # Work messages the Shared Graph needs a call on (finish_analysis team)
                    with self.store.connect() as db:
                        row = db.execute('SELECT items FROM analyses WHERE id=?', (result['analysis_id'],)).fetchone()
                        ids = [i['id'] for i in json.loads(row['items']) if not i.get('excluded')] if row else []
                        result['team'] = [r[0] for r in db.execute('SELECT id FROM events WHERE id IN (SELECT value FROM json_each(?)) AND account_id IN (SELECT value FROM json_each(?)) '
                                                                   'ORDER BY id', (json.dumps(ids), json.dumps(list(team))))] if ids else []
                        if result['team']:  # the groups unsure threads already have: reuse a name for the same kind of thread
                            shared_graph.ensure(db)
                            result['share_groups'] = shared_graph.groups(db)
                claim_reply.fit(result)  # never past the cut: the signals first, what was left out said plainly; the senders below fit after it
                try:  # the open to-dos on this batch's threads, chats and senders, whole: the review's status has them in short
                    with self.store.connect() as db:
                        here = review_status.here(db, claim_reply.claim_ids(db, result['analysis_id']), todo_states.OPEN)
                    if here and answer_size.size(result) + answer_size.size(here) <= answer_size.room(REPLY_CUT) - REPLY_RESERVE:
                        result['open_todos_here'] = here
                except (sqlite3.Error, ValueError) as error:  # a review never fails over this context
                    LOG.error('review open to-dos error=%s', type(error).__name__)
                try:  # who wrote the batch, as far as the Graph knows them: only while the reply has room for it
                    memory = recall(self, 'review', {'run': args.get('_review_run'), 'analysis': result['analysis_id']}, answer_size.room(REPLY_CUT))
                    senders = memory.fit('sender', answer_size.size(result), REPLY_RESERVE)
                    if senders:
                        result['senders'] = senders
                        memory_use.record(self.store, 'review', memory.rows(), args.get('_review_run') or '')
                except Exception as error:  # a review never fails over this context
                    LOG.error('review senders error=%s', type(error).__name__)
                self.store.review_given(result['analysis_id'], result)
            return result
