"""The Store's views (refactor PR 18): what the dashboard shows of the Store. The snapshot, a to-do's card view with
its sources and what it's based on, a run's result and documents, task pages and the done page. A mixin of Store
(assistant.py), like App's mixins. Moved out of assistant.py as is."""
import datetime as dt
import copy
import hashlib
import json
import re
import sqlite3
import time
import urllib.request

from machine.agents import jobs as agent_jobs
import linkedin_sequences
from machine.people import bounces
from machine.setup import browser_login
from machine.meetings import calendar_clashes
from machine.busy_threads import part
from machine import chat_files
from machine.todos import clear_pace
from machine.sending import doc_writes, unclear_send
from machine.people import fact_links, fact_pairs
from machine.people import follow_ups
from machine.people import linkedin_catch_up
from machine.todos import gap_note
from machine.graph import card_lead, core as graph
import i18n
from machine.people import lookalike
from machine.learning import loop as learning_loop
from machine import locale_prefs
from machine import mail_senders
from machine.runs import preparation_state
from machine.browser import (
    browser_link,
    browser_view_link,
    browser_wait,
    safe_link,
    same_site,
    signin_link,
    TAB_LOOK,
    same_browser,
    task_page,
)
from machine.cards import (
    NUDGE,
    back_to_chase,
    blocker_questions,
    action_busy,
    card_recipients,
    group_sender,
    hiding_shown,
    looks_done,
    looks_done_at,
    needs_owner,
    SOURCE_DM,
    source_kind_shown,
    source_line_shown,
    SOURCE_RAW,
)
from machine.chat import chat_result_files
from machine.config import WORKSPACE
from machine.faults import FAULT_WHERE
from machine.sources.connectors import crm_sync_health, docs_health, read_window, silent_failure, UNNAMED, whatsapp_history
from machine.sources import browser_history, groups, slack_emoji
from machine.store import event_counts, findings, message_delivery, open_drafts, own_cards
from machine.sources.android import android_app_shown
from machine.sources.salesflare import salesflare_progress
from machine.sources.slack import slack_first_import_progress, SLACK_ID, slack_name_table, slack_named
from machine.store import outcomes
from machine.store import history as history_store
from machine.store import graph_identifiers
from machine import names, stamps
from machine import emoji_names, reactions, reply_target
from machine.store.cards import source_kind, source_lead, use_view
from machine.store.conversation import ConversationStore
from machine.store.decisions import checking_in, delivery_rows, delivery_state, handoff_wait, handoffs_of, owner_area_open, skill_update_view, UNDO_MERGE
from machine.store.events import SET_ASIDE_AFTER
from machine.store.facts import suggestion_scope
from machine.store import main_chat as main_chat_lines, message_view, sent_echo
from machine.store import action_effects, browsing_refs, proposals, review_last_look, review_wait, send_later
from machine.store.review import intercom_admin_ids, own_message, owner_wrote, REVIEW_SESSION_PREFIX
from machine.text import _address
from machine.briefings import prep as meeting_prep
from machine.learning import bring_in
from machine.learning import kept_lessons
from machine.learning import missed_work
import next_actions
from machine import feature_flags, linkedin_profile
from machine import own_addresses
from machine.todos import priority
from machine.todos import recurring
from machine.routines import defaults as routine_defaults
from machine.runs import result_files
from machine.routines import changes as routine_changes
from machine.routines import asked as routine_asks
from machine.routines import lookups_again, offers as routine_offers
from machine.fleet import shared_connectors
from machine.skills import core as skills
from machine.sources.reading import CALENDAR_SERVICES, short_outage
from machine.todos import still_needed
from timeutil import local_tz, now
from machine.todos import task_sync
from machine import todo_areas
from machine.todos import org as todo_org
from machine.sources import whatsapp_hd
from machine.sources import whatsapp_images
from machine.sources import whatsapp_voice
from machine import todo_kinds, todo_states
from machine.owner_error import OwnerError
import timeutil

# What card_views adds to the to-dos, kept between status polls (each 30 s) while none of the tables it reads changed (on
# a quiet Machine, between polls only Connections' sync tables do), the to-dos' own rows, the accounts and the config are the same and within
# CARD_KEEP_S (what it works out from the clock: Older, Still needed?; then only that is worked out again: own_cards.py). CARD_TABLES: all it reads (a test checks
# that). Kept as deep copies: the status changes what it is handed, never the kept copy.
CARD_TABLES = ('action_jobs', 'agent_jobs', 'calendar_clashes', 'chat_files', 'decision_annotations', 'decision_asks', 'decisions', 'digest_items', 'draft_edits', 'email_bounces',
               'events', 'experiment_steps', 'experiments', 'facebook_birthdays', 'facts', 'feedback_prompts', 'finding_parts', 'finding_state', 'findings', 'fleet_meta', 'fleet_out', 'goal_evidence', 'goals', 'graph_events', 'graph_identifiers', 'graph_nodes',
               'identity_names', 'mail_cleanup_items', 'main_chat', 'person_facts', 'preparation_calls', 'preparation_runs', 'preparations', 'projects',
               'promises', 'recap_items', 'recurring_cards', 'recurring_series', 'reorder_todos', 'result_files', 'routine_changes', 'routines', 'scheduled_sends', 'secondhand_todos', 'skill_clusters', 'skill_task_decided', 'skills',
               'slack_members', 'subs_items', 'suggestions', 'task_pages', 'thread_snoozes', 'todo_moves', 'whatsapp_photos', 'work_kind_items', 'work_kinds')
CARD_KEEP_S = 120
# Of those, what changes all day, with nearly every message or round of the Fleet (fleet_meta: when it last asked, what it
# sent): when nothing else did, the to-dos' own reads of it are made again and compared (stamps.Reads), and their views
# stay when none found anything new.
CARD_READS = ('events', 'graph_events', 'fleet_meta', 'main_chat')  # main_chat: the owner's line in Chat a to-do's latest feedback came from
CARDS = stamps.Kept(4, word='cards')


def copied(value):
    """A to-do's view, or part of it, as a copy of its own: what copy.deepcopy gives for plain JSON values, at a fifth of
    its cost (every status build copies every to-do three times). Anything else in it goes to deepcopy."""
    kind = type(value)
    if kind is dict:
        return {k: copied(v) for k, v in value.items()}
    if kind is list:
        return [copied(v) for v in value]
    return value if value is None or kind in (str, int, float, bool) else copy.deepcopy(value)


# The status is kept between polls by the change counters of every table but these (StatusApp.status_kept): tables it
# never reads that are written all day in the background (meaning search, logs, the Network's transport, runs; not
# ai_writes: Learning's waiting rules are read from it; not proposal_revisions: each to-do's `rev` is read from it). A
# test checks a status build reads none of them; a table not listed is counted, so a new one never leaves it stale.
STATUS_QUIET = ('activity_accounts', 'activity_blocks', 'agent_result_receipts', 'ai_activity', 'ai_folded', 'ai_tokens',
                'android_inbox', 'android_receipts', 'browser_inbox', 'chat_fast_sessions', 'digest_spend', 'draft_seen', 'email_bounce_cc_scan',
                'email_bounce_scan', 'error_feed', 'event_passages', 'event_vector_changes', 'event_vector_skips', 'event_vectors',
                'fact_vectors', 'forgotten_vectors', 'todo_vectors', 'fleet_learn_vectors',
                'gateway_starts', 'load_speed', 'speed_days', 'kinds_held', 'event_days', 'event_counts_saved', 'mail_met', 'mail_met_left', 'meet_log', 'network_aliases', 'network_looked', 'network_outbox', 'network_pins', 'network_replies',
                'network_sealed', 'network_taken', 'network_twins', 'person_summary_runs', 'plain_key_pass', 'proposal_evidence', 'record_changes',
                'action_states', 'outcomes', 'outcome_links', 'outcome_reply_scan', 'done_elsewhere_judged', 'done_elsewhere_turns', 'action_effects',
                'recall_files', 'recall_passages', 'recall_vectors', 'retention_runs', 'routine_runs', 'store_fixes', 'sync_daily', 'coverage_spans', 'coverage_span_counts', 'talk_lines', 'main_chat',
                'team_blobs', 'team_files', 'team_mail')
# What only the connections' cards read (connector_views): a sync round writes these, and only the cards are made again.
SYNC_TABLES = ('android_feed_health', 'checkpoints', 'history_backfill', 'phone_devices', 'browser_devices', 'sync_activity')
# Tables the status reads only a part of, kept by that part's own counter (stamps): activity_seen's opens of a to-do
# (stamps.activity_opened). Its other rows come from the page's own load and poll, which made each next status build again.
STATUS_NARROW = {'activity_seen': 'activity_opened'}


def status_tables(db):
    """The tables the status is kept by: all but STATUS_QUIET, SQLite's own, data_stamps (the counters themselves) and
    virtual tables with their shadow tables (full-text search, which the status never reads). A table in STATUS_NARROW
    is there by the name of its part's counter."""
    rows = db.execute("SELECT name,sql FROM sqlite_master WHERE type='table'").fetchall()
    virtual = tuple(r[0] + '_' for r in rows if str(r[1] or '').upper().startswith('CREATE VIRTUAL'))
    return sorted(STATUS_NARROW.get(r[0], r[0]) for r in rows if r[0] not in STATUS_QUIET and r[0] != 'data_stamps'
                  and not r[0].startswith('sqlite_') and not str(r[1] or '').upper().startswith('CREATE VIRTUAL')
                  and not r[0].startswith(virtual))
DELIVERIES_SHOWN = 30  # the deliveries the dashboard's status gets, and each older page of them (deliveries_page)
DONE_FIRST = 30  # the done to-dos the dashboard's status gets: its Done list's first page (dashboard donePager)


def shown_job(job):
    """A preparation row as the to-do shows it (agent_jobs.shown_preparation): once a handed-off job took over from a
    stuck run, that run's error and reason are not the to-do's any more (the row keeps them)."""
    shown = job.pop('shown', None) or job['status']
    if shown != job['status']:
        job.update(status=shown, error=None, reason=None)
    return job



def source_group(service):
    """A connected source's group, worked out as + Add's catalog does (onboarding.catalog): the dashboard picks its tab by it."""
    import onboarding  # here: onboarding loads the connectors, which the store's other users don't need
    return groups.group_of(service, onboarding.setup_of(service).get('group'))


def covered_name(accounts, account):
    """The name of the owner's own connection that reads what this Fleet share reads, so the share rests; else None."""
    own = shared_connectors.covered_by(accounts, account)
    found = next((a for a in accounts if a.get('id') == own), None) if own else None
    return names.account_name(found, accounts) if found else None


def skill_labels(cluster):
    return {'accept': 'Update ' + cluster['target_name'] if cluster['target_id'] else 'Create skill', 'reject': 'Not now'}


# A routine draft's step (machine.app.routines.DRAFT_ACTS): its to-do's lead button says what it does, get it ready to go out.
# Posting or sending is the button on the result.
ROUTINE_ACT = {'post': 'Prepare post', 'send': 'Prepare message'}
ROUTINE_ID = re.compile(r'[a-f0-9]{32}')


def routine_view(db, metas):
    """The routine a to-do came from, when its evidence is a routine's draft (machine.app.routines.routine_draft_todo): {'id',
    'name', 'live', 'act'}. live: the routine is still on the Routines page (on or paused), so its source line links to
    it there; its name is its name now (a rename shows), else the one it had. act: post or send, or None. None for any
    other to-do. metas: the to-do's evidence metadata, as stored."""
    for meta in metas:
        try:
            m = meta if isinstance(meta, dict) else json.loads(meta or '{}')
        except (ValueError, TypeError):
            continue
        rid = m.get('routine') if isinstance(m, dict) else None
        if not isinstance(rid, str) or not ROUTINE_ID.fullmatch(rid):
            continue
        try:
            row = db.execute('SELECT name,state FROM routines WHERE id=?', (rid,)).fetchone()
        except sqlite3.Error:
            row = None
        live = bool(row) and row['state'] in ('on', 'paused')
        name = ' '.join(str((row['name'] if live else None) or m.get('sender_display') or '').split())
        return {'id': rid, 'name': name, 'live': live, 'act': m.get('act') if m.get('act') in ROUTINE_ACT else None}
    return None


def area_hint(db, suggestion, accounts, here, areas=None):
    """The area a to-do's people point to (todo_areas.pointed), from the Graph: their side, the accounts they were heard
    on and their organization's domain. None when there are not several areas to pick from or nothing points anywhere.
    areas: todo_areas.areas(accounts), worked out once for a list of cards."""
    if sum(a['id'] != here for a in areas or todo_areas.areas(accounts)) < 2:
        return None  # one other area: More moves straight to it, no picker
    try:
        ids = [int(i) for i in json.loads(suggestion.get('event_ids') or '[]')]
        if not ids:
            return None
        marks = ','.join('?' for _ in ids)
        rows = db.execute(f"SELECT DISTINCT n.id,n.info,o.info org_info FROM graph_events g JOIN graph_nodes n ON n.id=g.node_id LEFT JOIN graph_nodes o "
                          f"ON o.id=json_extract(n.info,'$.org') WHERE g.direct=1 AND n.kind='person' AND g.event_id IN ({marks})", ids).fetchall()
        away = card_lead.apart(db, ids, suggestion)[0] if rows else ()  # only background to it
        people = []
        for r in rows:
            if r['id'] in away:
                continue
            info, org = json.loads(r['info'] or '{}'), json.loads(r['org_info'] or '{}')
            people.append({'side': info.get('side'), 'accounts': info.get('accounts') or [], 'org_domain': org.get('domain')})
    except (sqlite3.Error, ValueError, TypeError):
        return None
    free = lambda value: (lambda d: '' if d in graph.FREEMAIL else d)(own_addresses.email_domain(value))
    return todo_areas.pointed(people, accounts, here, free)


# Chats read as one thread on the dashboard (events-email.js chatThreadHTML): the conversation named once, then turns.
CHAT_KINDS = {'slack.message', 'teams.message', 'whatsapp.message', 'whatsapp.call', 'telegram.message', 'signal.message', 'imessage.message', 'linkedin.message', 'x.dm', 'fleet.message',
              'intercom.conversation', 'fleet.intercom'}


INTERCOM_PART = message_view.INTERCOM_PART


def chat_view(kind, m, body, occurred_at):
    """For a chat message: the conversation's name ("#support", a Slack DM's other person with dm, a WhatsApp chat) and,
    for an Intercom conversation, its messages as turns (message_view.intercom_turns: who wrote each, customer, team
    or bot, and only the parts that say something). Nothing for other kinds."""
    if kind not in CHAT_KINDS:
        return {}
    out = {'chat': ''}
    if kind == 'slack.message':
        name = str(m.get('channel_name') or '')
        dm = m.get('conversation_type') == 'dm' or name.startswith('DM ')
        out.update(chat=name[3:].strip() if dm and name.startswith('DM ') else ('#' + name if name else ''), dm=dm)
        ts, thread = str(m.get('message_ts') or ''), str(m.get('thread_ts') or '')
        # its own stamp, and a thread reply's first message by its stamp: replies show under it (chatThreadHTML)
        # also sent to the channel (Slack's thread_broadcast); how many replies Slack says it has; deleted in Slack while
        # its thread stayed (tombstone)
        out.update({'slack_ts': ts} if ts else {}, **({'slack_thread': thread} if thread and thread != ts else {}),
                   **({'slack_both': True} if m.get('subtype') == 'thread_broadcast' else {}),
                   **({'slack_count': m['reply_count']} if m.get('reply_count') else {}), **({'slack_gone': True} if m.get('subtype') == 'tombstone' else {}))
    elif kind in ('intercom.conversation', 'fleet.intercom'):
        out['chat'] = message_view.intercom_customer(m) or m.get('from_name') or m.get('from') or ''
        turns = message_view.intercom_turns(m, body, occurred_at)
        if turns:
            out['turns'] = turns
    else:
        out['chat'] = mail_senders.chat_said(m.get('chat_name'))
    out['chat'] = out['chat'][:200]
    return out


def call_view(kind, m):
    """A WhatsApp call in its chat's thread (machine/sources/whatsapp.call_events): voice or video, answered, missed
    or no answer, and how many seconds. Nothing for other kinds."""
    if kind != 'whatsapp.call':
        return {}
    secs = m.get('duration_s')
    return {'call': {'media': 'video' if m.get('media') == 'video' else 'audio',
                     'outcome': m.get('outcome') if m.get('outcome') in ('answered', 'missed', 'no_answer') else 'missed',
                     'secs': secs if isinstance(secs, int) and secs > 0 else 0}}


LEGACY_REACTION_LOOKBACK = 2000  # earlier messages of its chat an older reaction is matched against, newest first


def legacy_reaction_targets(db, rows):
    """{event id: the message id it reacts to} for WhatsApp reactions stored before reactions were marked: wacli's text
    ("Reacted 👍 to <words>", reactions.WACLI) names its message only by its words. The latest earlier message of the
    same chat that starts with those words, as written or as reactions.words_key reads them, so the viewer puts the
    reaction on it as a badge too."""
    found = {}
    for r in rows:
        old = reactions.WACLI.match(r['body'] or '') if r['kind'] == 'whatsapp.message' else None
        m = json.loads(r['metadata']) if old else {}
        words = r['body'][old.end():].strip().removesuffix('…').removesuffix('...').rstrip() if old else ''
        if not words or reactions.KEY in m or m.get('media_type') or not m.get('chat_id'):
            continue
        said = reactions.words_key(words)
        # bodies may be sealed (machine/message_seal.py): compared once read, never in SQL
        for o in db.execute("SELECT body,metadata FROM events WHERE account_id=? AND kind='whatsapp.message' AND deleted=0 AND id!=? "
                            "AND json_extract(metadata,'$.chat_id')=? AND occurred_at<=? ORDER BY occurred_at DESC LIMIT ?",
                            (r['account_id'], r['id'], m['chat_id'], r['occurred_at'], LEGACY_REACTION_LOOKBACK)):
            body = str(o['body'] or '')
            if reactions.WACLI.match(body) or not (body.startswith(words) or said and reactions.words_key(body).startswith(said)):
                continue
            if key := reactions.key_of(json.loads(o['metadata'])):
                found[r['id']] = key
                break
    return found


def sender_first_name(metadata):
    """The first name of who sent a message, as the message names them ("Sam Lee <sam@…>" is Sam), or '' when it
    carries only an address, a number or a chat handle."""
    m = metadata or {}
    raw = str(m.get('sender_display') or m.get('from') or m.get('chat_name') or '')
    who = re.sub(r'\s*<[^>]*>?', '', raw).strip().strip('"').strip()
    who = re.sub(r'\s+via\s.*$', '', str(group_sender(who))).strip().strip("'").strip()  # "'Sam Lee' via Sales": Sam
    if not who or '@' in who or SLACK_ID.search(who) or SOURCE_RAW.search(who):
        return ''
    # A mail tool that shows the mailbox as the name ("frontdesk <frontdesk@…>", "billing <billing@…>"): not a name
    local = (_address(raw) or _address(m.get('from'))).split('@')[0]
    if local and not who[:1].isupper() and re.sub(r'[._+-]', '', who.casefold()) == re.sub(r'[._+-]', '', local.split('+')[0]):
        return ''
    if ',' in who:  # "Lee, Sam"
        who = who.split(',', 1)[1].strip() or who
    first = (who.split() or [''])[0]
    return first if re.fullmatch(r"[^\W\d_][\w'’-]*", first) else ''


def slack_people_names(db, ids):
    """{Slack member id: name} as the people graph shows them (the name from their mail over a lower-case Slack
    handle, or the owner's own), else as users.info gave it. Kept until a name, a person or a member changes: the to-do
    list names the same few members on every status poll, and each time was a pass over every person."""
    ids = tuple(sorted({i for i in ids if isinstance(i, str) and re.fullmatch(r'[UW][A-Z0-9]{8,11}', i)}))
    return dict(SLACK_PEOPLE.get(ids, stamps.stamp(db, ('identity_names', 'graph_nodes', 'slack_members')), lambda: _slack_people_names(db, ids)))


# Preparations as the to-dos show them (agent_jobs.shown_preparation): (with coding agents' jobs or not, a few to-dos' or all)
_PREPARED = {(handing, few): f'SELECT p.*,{agent_jobs.shown_sql(handing)} shown,d.choice cause FROM preparations p LEFT JOIN decisions d ON d.id=p.decision_id'
             + (' WHERE p.suggestion_id IN (SELECT value FROM json_each(?))' if few else '') for handing in (True, False) for few in (True, False)}
SLACK_PEOPLE = stamps.Kept(16, word='slack_people')  # slack_people_names, by stamp


def _slack_people_names(db, ids):
    names = slack_name_table(db, ids)
    if not ids:
        return names
    try:
        rows = graph_identifiers.rows(db, 'n.name,n.info', ['slack:' + i for i in ids],
                                      "SELECT name,info FROM graph_nodes WHERE kind='person' AND EXISTS(SELECT 1 FROM json_each(?) l WHERE info LIKE l.value)",
                                      (json.dumps(['%"slack:' + i + '"%' for i in ids]),))
    except sqlite3.OperationalError:
        return names  # no graph yet
    for name, info in rows:
        try:
            found = set(json.loads(info or '{}').get('identifiers') or ())
        except ValueError:
            continue
        names.update({i: name for i in ids if 'slack:' + i in found and name and name not in graph.SOURCE_NAMES})  # not "Slack", a node no name was known for
    return names


def address_names(db, addresses):
    """message_view.address_names: never a source's own name ("Slack", "Stripe") as a person's name."""
    return message_view.address_names(db, addresses)


# The who of a stored source line ("email from ann@client.com · Sun 8 Nov")
SOURCE_WHO = re.compile(r'^(?:Source: )?.+? (?:from|to) (.+?)(?: · [^·]+?)?(?: \(\+\d+ more\))?$')


def source_lines_shown(db, cards):
    """The cards' source lines as source_line_shown writes them, Slack members by their names (slack_people_names),
    and a sender stored by address by the name the graph knows for it (address_names). One saved before kinds nothing
    names lost their line (cards.shown_source) says "signal": none."""
    for c in cards:
        if re.match(r'Source: signal\b', str(c.get('source_line') or '')):
            c['source_line'] = None
    unlisted(db, cards)
    lines = [c.get('source_line') for c in cards if c.get('source_line')]
    names = slack_people_names(db, {m[1] for line in lines for m in SLACK_ID.finditer(str(line))})
    for c in cards:
        if c.get('source_line'):
            c['source_line'] = source_line_shown(c['source_line'], names)
    who = {n: m for n, c in enumerate(cards) if (m := SOURCE_WHO.match(str(c.get('source_line') or '')))}
    people = address_names(db, {a for m in who.values() for a in message_view.bare_addresses(m[1])})
    for n, c in enumerate(cards):
        if people and (m := who.get(n)):  # one sender, or everyone a message went to
            said = ', '.join(people.get(w.strip('<>').lower(), w) for w in m[1].strip().split(', '))
            c['source_line'] = m.string[:m.start(1)] + said + m.string[m.end(1):]


def unlisted(db, cards):
    """A source line stored while a list of recipients was written as text ("Teams to ['ann@x.example']") says who the
    message went to as a new one does (message_view.went_to), read from the message it names."""
    for c in cards:
        found = SOURCE_WHO.match(str(c['source_line'])) if '[' in str(c.get('source_line') or '') else None
        if not found or not mail_senders.LISTED.match(found[1]):
            continue
        ids = [i for i in json.loads(c.get('event_ids') or '[]') if isinstance(i, int)]
        rows = [dict(r) for r in db.execute('SELECT id,kind,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))]
        address = _address(mail_senders.recipients(found[1]))
        own = next((r for r in sorted(rows, key=lambda r: ids.index(r['id'])) if own_message(r)
                    and _address(json.loads(r['metadata']).get('to')) == address), None) if address else None
        who = own and message_view.went_to(own['kind'], json.loads(own['metadata']), message_view.row_names(rows))
        if who:
            c['source_line'] = c['source_line'][:found.start(1)] + who + c['source_line'][found.end(1):]


def source_marks(db, cards, timely=None):
    """Each source line's icon from the event the line names (cards.source_lead): its kind, account and, for a phone
    notification, its app (todos-logos.js sourceMark), so "WhatsApp to Sam (+2 more)" never wears the mark of an
    email among the other messages. None when no event fits; the dashboard then reads the line's words. timely: a set to put
    each to-do in whose line needed the clock (a meeting's notes: whether it has ended)."""
    held = {c['id']: [i for i in json.loads(c.get('event_ids') or '[]') if isinstance(i, int)] for c in cards if c.get('source_line')}
    ids = sorted({i for v in held.values() for i in v})
    rows = {r['id']: dict(r) for r in db.execute('SELECT id,account_id,kind,occurred_at,title,metadata FROM events WHERE id IN '
                                                   '(SELECT value FROM json_each(?))', (json.dumps(ids),))} if ids else {}
    for card in cards:
        if card['id'] not in held:
            continue
        looks = timeutil.looked()
        try:  # only a meeting's notes need the meeting looked up (meeting_mail.lead); any other line names its lead's kind
            meeting = str(card['source_line']).startswith('Source: notes from ')
            lead = source_lead([rows[i] for i in held[card['id']] if i in rows], card['source_line'], db if meeting else None)
        except (sqlite3.Error, ValueError, TypeError):
            lead = None
        if timely is not None and timeutil.looked() != looks:
            timely.add(card['id'])
        if lead:
            m = json.loads(lead['metadata'] or '{}')
            card['source_mark'] = {'kind': lead['kind'], 'account_id': lead['account_id'],
                                   'app': (m.get('package_name') if isinstance(m, dict) else None) or None}


def based_on_views(db, cards):
    """Each to-do's based_on (Store.mark_based_on) as the to-do shows it: who wrote it by name (a Slack member by
    their name, never their id), the Slack channel it is in, when, and a link to it. One gone since is left out."""
    ids = {c['based_on'] for c in cards if isinstance(c.get('based_on'), int)}
    rows = {r['id']: r for r in slack_named(db, [dict(r) for r in db.execute(
        'SELECT id,account_id,kind,occurred_at,title,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(ids)),))])} if ids else {}
    leads = source_leads(db, [c for c in cards if c.get('based_on') in rows])
    for card in cards:
        row = rows.get(card.get('based_on'))
        if not row or leads.get(card['id']) == row['id']:  # the source line already names it: one line per message, never two
            card['based_on'] = None
            continue
        m = row['metadata'] if isinstance(row['metadata'], dict) else json.loads(row['metadata'] or '{}')
        channel = str(m.get('channel_name') or '') if row['kind'] == 'slack.message' else ''
        url = m.get('source_url')
        card['based_on'] = {'event_id': row['id'], 'who': sender_first_name(m) or None, 'kind': source_kind(row['kind']),
                            'where': '#' + channel.lstrip('#') if channel and not SOURCE_DM.fullmatch(channel) and not SLACK_ID.search(channel) else None,
                            'at': row['occurred_at'], 'url': url if isinstance(url, str) and urllib.parse.urlsplit(url).scheme == 'https' else None}


def source_leads(db, cards):
    """{card id: the event its source line names} (source_line: the first of its evidence that isn't the owner's own
    to-do or an update's note), so a based_on that is that same message isn't shown a second time."""
    held = {c['id']: [i for i in json.loads(c.get('event_ids') or '[]') if isinstance(i, int)] for c in cards}
    ids = sorted({i for v in held.values() for i in v})
    kinds = {r['id']: r['kind'] for r in db.execute('SELECT id,kind FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(list(ids)),))} if ids else {}
    return {cid: next((i for i in v if i in kinds and kinds[i] not in ('owner.card', 'machine.parked_fix')), None) for cid, v in held.items()}


def stopped_step(db, suggestion, pre=None):
    """One true line for a card whose confirmed step stopped without going through (paused: its run was blocked, timed
    out, or a snooze or close canceled it). It replaces the card's earlier result text, which still reads as if the step
    were ready or done: what didn't happen, why in a few words, and when it carries on. None otherwise.
    A final step that new work replaced before its result was saved (finish_uncertain, see queue_preparation) counts too
    while that work has no result yet: the card still shows the step's preview. One that was paused then is not done;
    one without that record may have gone through, so it is not confirmed. pre: card_reads for a list of cards."""
    prep = pre['preparations'].get(suggestion['id']) if pre else \
        db.execute('SELECT status,reason,error FROM preparations WHERE suggestion_id=?', (suggestion['id'],)).fetchone()
    step, prefix = None, ''
    for row in (db.execute("SELECT status,payload FROM action_jobs WHERE suggestion_id=? AND status IN ('paused','finish_uncertain') ORDER BY updated_at DESC", (suggestion['id'],))
                if not pre or suggestion['id'] in pre['jobs'] else ()):
        payload = json.loads(row['payload'])
        if row['status'] == 'paused':
            step, prefix = payload, 'Not done yet: ' if payload.get('kind') == 'finish' else 'Not prepared yet: '
            break
        result = payload.get('finish_result') or {}
        # Its own uncertain result is the card's text then, or newer work saved a result: the card says what is true.
        if result.get('body') == suggestion.get('body') or not prep or prep['status'] == 'done':
            break
        step, prefix = payload, 'Not done yet: ' if result.get('was') == 'paused' else 'Not confirmed yet: '
        break
    if not step:
        return None
    label = ' '.join(str(step.get('label') or '').split())[:80] or 'The next step'
    why = ''
    if prep and prep['error'] in ('completion_unconfirmed', 'ai_run_timed_out'):
        why = 'it ran too long'
    elif prep and prep['error']:
        why = 'the run failed'
    elif prep and prep['reason']:
        why = re.split(r'[.;:!?]|,? so |,? but | because ', str(prep['reason']).strip(), maxsplit=1)[0].strip()
        why = why[:1].lower() + why[1:] if why[1:2] and why[1:2].islower() else why
        why = why if len(why) <= 70 else ''
    line = prefix + label + (f' ({why}).' if why else '.')
    if suggestion.get('status') == 'snoozed' and suggestion.get('snoozed_until'):
        back = dt.datetime.fromisoformat(suggestion['snoozed_until']).astimezone(local_tz())
        today = timeutil.clock(local_tz()).date()
        at = locale_prefs.clock_text(back) if back.date() == today else locale_prefs.clock_text(back) + ' tomorrow' if (back.date() - today).days == 1 else locale_prefs.at_text(back)
        line += f' It carries on when the to-do comes back, {at}.'
    elif prep and prep['status'] == 'blocked':
        line += ' Try again carries it on.'
    return line


def chat_linked_files(db, suggestion_id):
    """The result files each of this card's saved results linked (what its chat shows as chips)."""
    files = []
    for r in db.execute("SELECT c.params FROM preparation_calls c JOIN preparation_runs p ON p.job_id=c.job_id "
                        "WHERE p.suggestion_id=? AND c.tool='assistant_signals' AND (c.error IS NULL OR c.error='')", (suggestion_id,)):
        try:
            params = json.loads(r['params'])
        except (ValueError, TypeError):
            continue
        args = params.get('args') if isinstance(params, dict) and isinstance(params.get('args'), dict) else {}
        if params.get('action') == 'prepare' and args.get('suggestion_id') == suggestion_id:
            files += chat_result_files(args.get('body'))[1]
    return files


def review_run_view(db, run):
    """A review run with how far it got: what it claimed, saved (done_count of planned) and from which accounts."""
    claims = db.execute('SELECT status,items FROM analyses WHERE owner_run=? AND owner_session=?',
                        (run['run_id'],REVIEW_SESSION_PREFIX+run['run_id'])).fetchall()
    run['review_saved'] = bool(claims) and all(c['status']=='complete' for c in claims)
    run['checked_count'] = sum(sum(not i.get('excluded') and not i.get('deferred') for i in json.loads(c['items']))
                               for c in claims if c['status']=='complete')
    run['done_count'] = sum(len(json.loads(c['items'])) for c in claims if c['status']=='complete')
    items = [i for c in claims for i in json.loads(c['items'])]
    ids = list({i['id'] for i in items})
    versions, accounts = {}, set()
    for n in range(0, len(ids), 500):
        chunk = ids[n:n+500]
        for r in db.execute(f"SELECT id,analyzed_version,account_id FROM events WHERE id IN ({','.join('?'*len(chunk))})", chunk):
            versions[r['id']] = r['analyzed_version']
            accounts.add(r['account_id'])
    run['account_ids'] = sorted(accounts)
    run['pending_count'] = sum(i['id'] in versions and versions[i['id']] < i['version'] for i in items)
    run['claimed_count'] = sum(len(json.loads(c['items'])) for c in claims)
    run['duration_seconds'] = max(0,int((dt.datetime.fromisoformat(run['finished_at'] or now())-
                                         dt.datetime.fromisoformat(run['started_at'])).total_seconds()))
    return run


def card_reads(db, cards):
    """What suggestion_result reads for each card, read once for all of them (the status payload read it per card,
    some 750 reads for 127 cards): their messages' links, their preparations, and which cards have a skill proposal,
    a proposed or decided skill, or action jobs at all (only those are looked up one by one, as before)."""
    ids = json.dumps([c['id'] for c in cards])
    events = set()
    for card in cards:
        try:
            events.update(json.loads(card['event_ids'] or '[]'))
        except (ValueError, TypeError):
            pass
    pre = {'events': {r['id']: r['metadata'] for r in db.execute('SELECT id,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(browsing_refs.kept(db, sorted(events, key=str))),))},  # never the owner's browsing
           'clusters': {r[0] for r in db.execute('SELECT DISTINCT suggestion_id FROM skill_clusters WHERE suggestion_id IN (SELECT value FROM json_each(?))', (ids,))},
           'turned_on': routine_defaults.first_todos(db),
           'jobs': {r[0] for r in db.execute('SELECT DISTINCT suggestion_id FROM action_jobs WHERE suggestion_id IN (SELECT value FROM json_each(?))', (ids,))},
           'later': {r[0] for r in db.execute("SELECT DISTINCT suggestion_id FROM scheduled_sends WHERE state IN ('waiting','queued') AND suggestion_id IN (SELECT value FROM json_each(?))", (ids,))},
           'preparations': {r['suggestion_id']: r for r in db.execute('SELECT suggestion_id,job_id,status,reason,error FROM preparations WHERE suggestion_id IN (SELECT value FROM json_each(?))', (ids,))}}
    try:  # skills.for_task reads these two; before their columns exist it looks per card as before
        pre['skills'] = {r[0] for r in db.execute("SELECT task FROM skills WHERE task IN (SELECT value FROM json_each(?)) AND status='proposed' AND origin='proposed' "
                                                  "UNION SELECT task FROM skill_task_decided WHERE task IN (SELECT value FROM json_each(?))", (ids, ids))}
    except sqlite3.OperationalError:
        pass
    # A kind's items (todo_kinds.reads: a mail cleanup's, a digest's), and the newest handoff of each (handoff_wait):
    # before their tables exist (a Machine without them yet, or without a Fleet) each card looks as before
    pre.update(todo_kinds.reads(db, ids))
    try:
        pre['handoffs'] = handoffs_of(db, [c['id'] for c in cards])
    except sqlite3.OperationalError:
        pass
    return pre


# The latest 100 reviews, from an index of their start: every list read each review there ever was, with all it held, to
# sort them. `+started_at>''` names that index (analyses_newest), as no other query does: theirs keep their plan.
NEWEST_REVIEWS = "SELECT * FROM analyses WHERE +started_at>'' ORDER BY started_at DESC,rowid LIMIT 100"


def signal_counts(db, everything, connected):
    """The review's health: {'total', 'pending', 'first_review', 'set_aside'} of the new signals. Left out: what a removed or
    paused source left unchecked (connected: review_wait.connected; everything: without accounts, a tool's own store).
    Only the unchecked ones are looked at (events_unchecked), the rest are counted on: every message moves these numbers,
    and a pass over all of them on each status build cost more than the to-dos."""
    total = sum(event_counts.by_account(db)[1].values())
    ours = db.execute('SELECT count(*) unchecked,'
                      f'coalesce(sum(? OR {review_wait.CONNECTED}),0) pending,'
                      f'coalesce(sum(analyzed_version=0 AND (? OR {review_wait.CONNECTED})),0) first_review,'
                      f'coalesce(sum(deferrals>=? AND (? OR {review_wait.CONNECTED})),0) set_aside '
                      'FROM events INDEXED BY events_unchecked WHERE history=0 AND analyzed_version<version',
                      (everything, connected, everything, connected, SET_ASIDE_AFTER, everything, connected)).fetchone()
    total -= ours['unchecked'] - ours['pending']
    return {'total': total, 'pending': ours['pending'] if total else None, 'first_review': ours['first_review'] if total else None,
            'set_aside': ours['set_aside']}


class ViewsStore(ConversationStore):
    """Store methods for what the dashboard shows, with a source message's conversation (ConversationStore)."""

    def event_views(self, ids):
        """Collected messages, in the given order, for reading on the dashboard. reply: 'reply', or 'follow_up' on the
        owner's own message, when the reply window can answer it (machine/reply_target.py: its kind's send, from an
        account still here, to someone it names)."""
        from machine import reaction_send
        ids = [int(i) for i in ids]
        with self.connect() as db:
            # never what Delete shared history took, while its purge is still to reach it (browser_history.SHOWN)
            rows = [dict(r) for r in db.execute('SELECT id,account_id,source_id,kind,occurred_at,title,body,metadata,deleted FROM events WHERE id IN ('
                                                + ','.join('?' for _ in ids) + ') AND ' + browser_history.SHOWN.format(e='events'), ids)] if ids else []
            rows, aliases = sent_echo.present(db, rows, self.owner_user_ids)
            ids = [aliases[i]['id'] if i in aliases else i for i in ids]
            own = own_addresses.yours(db, self.config) if rows else set()
            photos = {r['id']: whatsapp_images.shown(db, {'database': str(self.path)}, json.loads(r['metadata']))
                      for r in rows if r['kind'] == 'whatsapp.message'}  # a WhatsApp photo the Machine kept (machine/sources/whatsapp_images.py)
            for i, compare in whatsapp_hd.comparable(db, rows).items():  # neighbors that may be one HD photo (events-photos-same.js)
                if photos.get(i):
                    photos[i]['compare'] = compare
            # a chat sender's own photo beside their name, as the Inbox and their page show it (a group message links its
            # sender alone: message_view.event_people)
            senders = message_view.event_people(db, [r['id'] for r in rows if r['kind'] in CHAT_KINDS])
            mentions = message_view.slack_mentions(db, {match[1] for r in rows if r['kind'] == 'slack.message'
                                                       for match in graph.SLACK_MENTION.finditer(r['body'][:20000])}
                                                  - set(self.owner_user_ids or ()))
            rows = slack_named(db, rows, lambda r, names: message_view.mention_view(r['body'], names, mentions))
            wa_nodes = message_view.whatsapp_mention_nodes(db, [json.loads(r['metadata']) for r in rows if r['kind'] == 'whatsapp.message'])
            delivery = message_delivery.for_messages(db, self.accounts, rows)
            legacy_rx = legacy_reaction_targets(db, rows)
            quoted = message_view.quoted_messages(db, [r for r in rows if r['kind'] in CHAT_KINDS])  # a reply's quote on top of it
            accounts = {a['id']: a for a in self.accounts}
            rx_targets = {}
            for r in rows:
                if not r.get('deleted') and (target := reaction_send.target(r, json.loads(r['metadata']), accounts.get(r['account_id']))):
                    rx_targets[r['id']] = target['mode'], reaction_send.history(db, r['account_id'], r['id'])
        primary = own_addresses.mail_primaries(self.accounts)
        own |= primary
        intercom_ids = intercom_admin_ids(self.accounts)
        rows.sort(key=lambda r: ids.index(r['id']))
        result = []
        team_rows = []
        for r in rows:
            m = json.loads(r['metadata'])
            url = m.get('source_url')
            mine = owner_wrote(r['kind'], m, self.owner_user_ids, own, intercom_ids, primary=primary)
            if r['kind'] == 'salesflare.email':
                team_rows.append({**r, 'metadata': m, 'mine': mine})
            if r['kind'] == 'android.notification':
                m['app_name'] = android_app_shown(m.get('package_name'), m.get('app_name'))  # its app by name, never the package
            # A chat message is said by a person, never by its channel or chat (an unnamed Slack sender stays blank)
            chat = r['kind'] in CHAT_KINDS
            # an email's From as it is (the viewer mutes the address); any other message's sender by name, never a relay address
            sent_by = m.get('from') if message_view.view_of(r['kind']) == 'email' else message_view.sender_name(r['kind'], m)
            who = 'You' if mine else (m.get('sender_display') or sent_by or ('' if chat else m.get('chat_name') or m.get('app_name')
                   or (('#' + m['channel_name']) if m.get('channel_name') else '')) or '')
            body, details = r['body'], None
            if r['kind'] == 'machine.fault' and '\n' + FAULT_WHERE in body:  # code locations go under Details
                body, details = body.split('\n' + FAULT_WHERE, 1)
                body, details = body.strip(), FAULT_WHERE + details.rstrip()
            if r['kind'] == 'machine.fault':
                who = 'The Machine'
            photo = photos.get(r['id'])
            if photo:  # the photo shows; what it said stays with the message for the Machine (alt text: what it shows)
                said = body.split('\n\n' + whatsapp_images.MARK, 1)
                body = re.sub(r'^Sent image(?:\n|$)', '', said[0])  # the photo itself says that
                shows = re.search(r'(?m)^Shows: (.+)$', said[1]) if len(said) > 1 else None
                photo['alt'] = shows[1][:300] if shows else ''
            text, heard = whatsapp_voice.said(body, m) if r['kind'] == 'whatsapp.message' else (body, None)
            if heard is not None:  # a voice note written down (machine/sources/whatsapp_voice.py): its chip, then what was said
                body = (text + '\n\n' if text else '') + heard
            media = {} if photo else {'media': 'voice', 'media_seconds': m['voice'].get('seconds') or 0} if heard is not None else message_view.media_shown(r['kind'], m, body)  # a photo not kept, a video: its chip
            if r['kind'] == 'whatsapp.message' and m.get('mentions'):  # "@Name" shown as a mention
                r.update(message_view.whatsapp_mention_view(body, m['mentions'], wa_nodes))
            person = message_view.chat_person(r['kind'], m) if chat and not mine else {}
            known = senders.get(r['id'], {}) if chat and not mine else {}
            if known:
                person['node'] = known['node']
            result.append(message_view.shape(r['kind'], {'kind': source_kind(r['kind']), 'from': str(who)[:300], 'to': mail_senders.to_text(m)[:500],
                           'cc': ', '.join(mail_senders.recipients(m.get('cc')))[:500], 'title': r['title'][:500], 'occurred_at': r['occurred_at'],
                           **{key: ', '.join(mail_senders.recipients(m[head]))[:500] for key, head in (('reply_to', 'reply-to'), ('bcc', 'bcc'), ('sender', 'sender'))
                              if m.get(head) and message_view.view_of(r['kind']) == 'email'},
                           'body': body[:20000], 'clipped': len(body) > 20000 or bool(m.get('truncated')),
                           **({'details': details[:4000]} if details else {}),
                           'url': url if isinstance(url, str) and urllib.parse.urlsplit(url).scheme == 'https' else None,
                           'event_id': r['id'], 'gmail': {'account_id': r['account_id'], 'message_id': r['source_id']} if r['kind'] == 'gmail.message' else None,
                           **({'photo': photo} if photo else {}), **media,
                           **({'pic': known['pic']} if known.get('pic') else {}), **({'person': person} if person else {}),
                           **({'mention_body': r['mention_body'], 'mentions': r['mentions']} if r.get('mentions') else {}),
                           **({'delivery': delivery[r['id']]} if r['id'] in delivery else {}),
                           **({'delivery_pic': senders[r['id']]['pic']} if r['kind'] == 'linkedin.message' and mine
                              and not m.get('group') and senders.get(r['id'], {}).get('pic') else {}),
                           **({'send_refs': refs, 'send_ref': refs[-1]}
                              if mine and (refs := sent_echo.refs(r['kind'], m, r['source_id'])) else {}),
                           **({'send_local': True} if m.get('sent_echo') else {}),
                           **({'reply': 'follow_up' if mine else 'reply'} if reply_target.target(r['kind'], r['account_id'], m, r['title'], mine, self.accounts) else {}),
                           **chat_view(r['kind'], m, body, r['occurred_at']), **call_view(r['kind'], m)}, m))
            if result[-1].get('react') and r['id'] in legacy_rx:
                result[-1]['react']['to'] = legacy_rx[r['id']]
            if r['id'] in quoted and not r.get('deleted'):
                result[-1]['quote'] = quoted[r['id']]
            if result[-1].get('key') or result[-1].get('react'):
                # Provider IDs can repeat in another account or Telegram chat. Never cross-attach reactions.
                group = m.get('chat_id') or m.get('channel_id') or ''
                result[-1]['rxScope'] = hashlib.sha256(json.dumps([r['account_id'], r['kind'], group]).encode()).hexdigest()[:24]
            if result[-1].get('react'):
                result[-1]['rxActor'] = 'owner' if mine else str(m.get('sender_id') or m.get('user_id') or sent_by or '')
            if m.get('reaction_counts'):
                result[-1]['rxCounts'] = [[emoji_names.shown(r[0]), *r[1:]] for r in m['reaction_counts']] if r['kind'] == 'slack.message' else m['reaction_counts']
            if r['kind'] == 'slack.message' and (own_emoji := slack_emoji.of_event(self.config, accounts.get(r['account_id']), body, m)):
                result[-1]['emoji'] = own_emoji
            if m.get('reaction_observed_at'):
                result[-1]['rxObservedAt'] = m['reaction_observed_at']
            if r['id'] in rx_targets:
                mode, kept = rx_targets[r['id']]
                if reaction_send.allowed(self.config, accounts[r['account_id']]):
                    result[-1]['reactMode'] = mode
                if kept:
                    result[-1]['rxSent'] = [{k: emoji_names.shown(v) if k in ('emoji', 'previous') else v for k, v in x.items() if k in ('outcome', 'at', 'emoji', 'previous')} for x in kept]
                    result[-1]['rxSentMode'] = mode
        mail = [o for o in result if o.get('view') == 'email']
        rest = [o for o in result if o.get('view') != 'email']
        # outside email a sender is only a name: a chat's, its turns' and a payment's by the graph's name for the address
        said = [o.get(k) for o in rest for k in ('from', 'to', 'chat')] + [t.get('from') for o in rest for t in o.get('turns') or ()]
        bare = message_view.bare_addresses(*(o.get(k) for o in mail for k in ('from', 'to', 'cc', 'bcc', 'reply_to')), *said)
        if bare or mail or any(r['kind'] in message_view.INTERCOM_KINDS for r in rows):
            with self.connect() as db:
                names = address_names(db, bare)
                message_view.mail_people(db, mail, own)
                message_view.intercom_people(db, result, rows, own, intercom_ids)
                crm_people = message_view.salesflare_people(db, team_rows, self.accounts, own)
                for o in mail:
                    if (person := crm_people.get(o['event_id'])) and person['name']:
                        o['conversation_person'] = person
        if bare:
            for o in mail:
                for key in ('from', 'to', 'cc', 'bcc', 'reply_to'):
                    o[key] = message_view.named(o.get(key), names)
            for o in rest:
                o['to'] = message_view.named(o.get('to'), names)
                for key in ('from', 'chat'):
                    if o.get(key):
                        o[key] = message_view.name_only(o[key], names)
                for t in o.get('turns') or ():
                    t['from'] = message_view.name_only(t.get('from'), names)
        return result

    def suggestion_result(self, suggestion, db, pre=None):
        """Only owner-workspace reports explicitly linked by this task are served. pre: card_reads for a list of cards."""
        files=[]
        for match in re.findall(r'memory/assistant/[^\s<>"\)]+', suggestion['body']):
            timeutil.look()  # whether it is there
            relative=match.rstrip('.,;]')
            candidate=(WORKSPACE/relative).resolve()
            if candidate.is_relative_to((WORKSPACE/'memory/assistant').resolve()) and candidate.is_file() and candidate.suffix.lower() in ('.md','.txt','.pdf'):
                files.append({'name':candidate.name,'path':relative})
            elif result_files.missing(WORKSPACE,relative) and candidate.suffix.lower() in ('.md','.txt') and result_files.has(db,suggestion['id'],relative):
                files.append({'name':candidate.name,'path':relative})  # gone from the workspace: its kept version (machine/runs/result_files.py)
        ids=json.loads(suggestion['event_ids'])
        ids=ids if pre else browsing_refs.kept(db,ids)  # never the owner's browsing (pre: left out when read)
        originals=[]
        rows=[{'id':i,'metadata':pre['events'][i]} for i in dict.fromkeys(ids) if i in pre['events']] if pre else \
            sorted(db.execute('SELECT id,metadata FROM events WHERE id IN ('+','.join('?' for _ in ids)+')',ids).fetchall() if ids else [],key=lambda r:ids.index(r['id']))
        for row in rows:
            url=json.loads(row['metadata']).get('source_url')
            if isinstance(url,str) and urllib.parse.urlsplit(url).scheme in ('https','http') and url not in originals:
                originals.append(url)
        extra={'result_files':files,'original_urls':originals[:5]}
        routine=routine_view(db,[row['metadata'] for row in rows])
        if routine:  # "From your routine X", X a link to it; its step names the lead button (Prepare post) while it waits on the owner
            act=routine.pop('act')
            extra['routine']=routine
            if act and suggestion.get('status')=='pending':extra['labels']={'accept':ROUTINE_ACT[act]}
        if (not pre or suggestion['id'] in pre['turned_on']) and (on:=routine_defaults.turned_on(db,suggestion['id'])):extra['turned_on']=on  # the first to-do of a routine that was turned on for them: Turn off
        if back_to_chase(suggestion):
            extra['labels']={'accept':NUDGE}  # it came back for that: the run drafts it (preparation.py), they send it
        # its kind's part (todo_kinds.py): a cleanup's or Subscriptions' picks per item, the digest's pieces, Facebook's import
        extra.update(todo_kinds.views(db,suggestion['id'],[row['metadata'] for row in rows],pre))
        if meeting_prep.is_briefing(suggestion.get('dedupe_key')):extra['briefing']=True  # a meeting briefing: only for reading (machine/briefings/prep.py)
        proposal = (not pre or suggestion['id'] in pre['clusters']) and db.execute("SELECT * FROM skill_clusters WHERE suggestion_id=?", (suggestion['id'],)).fetchone()
        if proposal:
            extra['skill_proposal'] = {'name': proposal['name'], 'body': proposal['body'],
                                      'notes': [r[0] for r in db.execute('SELECT text FROM facts WHERE id IN (' + ','.join('?' for _ in json.loads(proposal['fact_ids'])) + ') ORDER BY id', json.loads(proposal['fact_ids']))]}
            if proposal['target_id']:
                extra['skill_proposal']['update'] = skill_update_view(db, proposal)
            elif proposal['related_name']:
                extra['skill_proposal']['related'] = {'name': proposal['related_name'], 'relation': proposal['relation'] or ''}
            if proposal['status'] in ('pending', 'declined', 'failed'):
                extra['labels'] = skill_labels(proposal)
        # A skill this to-do's run proposed (skills-propose --job): the card shows it and offers Create skill or Update skill
        proposed = skills.for_task(db, suggestion['id']) if not pre or 'skills' not in pre or suggestion['id'] in pre['skills'] else None
        if proposed:
            extra['proposed_skill'] = proposed
        # A routine's to-do whose note holds for its next runs too: Also change the routine (machine/routines/changes.py). Read only
        # for a routine's to-do, so other cards cost no query.
        if suggestion.get('status') not in todo_states.CLOSED and any(json.loads(r['metadata'] or '{}').get('routine') for r in rows):
            change=routine_changes.view(db,suggestion['id'])
            if change:extra['routine_change']=change
        action=suggestion.get('next_action');action=json.loads(action) if isinstance(action,str) else action
        if action:
            states={r['revision']:{**{k:r[k] for k in ('error','message_id','snooze_until','snooze_error') if r[k] is not None or k in ('error','message_id')},
                                   **(state:=delivery_state(r,json.loads(r['payload']).get('kind'),self.accounts)),
                                   **({'snooze_error':i18n.t('Outlook couldn’t confirm the reply. The thread wasn’t snoozed. Check Outlook before sending again.')}
                                      if r['snooze_status']=='send_unconfirmed' else {}),
                                   # A follow-up stopped before it went (Stop sending, or by hand): a draft to review again, not a failed send
                                   **({'error':None} if state['status']=='cancelled' and r['error']==follow_ups.STOPPED else {}),
                                   **({'auto':True} if r['approval_id'].startswith('auto-merge:') else {}),
                                   **send_later.cancel_option(r,json.loads(r['payload']).get('kind')),
                                   **({'owner_cancelled':True} if send_later.owner_cancelled(db,r) else {}),
                                   # Held for a new message in the thread: which one, so the to-do shows it and offers a redo
                                   **({'held_by':held} if r['status']=='blocked' and (r['error']==follow_ups.HELD or send_later.is_replied_line(r['error'])) and (held:=follow_ups.held_message(db,r['id'])) else {}),
                                   **({'url':link} if r['status']=='sent' and (link:=doc_writes.link_of(r['message_id'],*map(json.loads(r['payload'] or '{}').get,('provider','file_kind')))) else {}),  # a doc made, or a Sheet or Slides file edited: its link
                                   # Checked long enough without a trace: the owner may try again, and the card says so.
                                   **({'error':'I found no sign of that change in the calendar. Try again.' if json.loads(r['payload']).get('kind')=='calendar' else unclear_send.MAYBE if unclear_send.asked(r) else
                                       'Last attempt unconfirmed: I found no sign of it going out. Check the conversation; if it isn’t there, try again.'}
                                      if state.get('retry_ok') else {}),
                                   # A merged fix can be undone for a day.
                                   **({'undo_until':(dt.datetime.fromisoformat(r['updated_at'])+UNDO_MERGE).isoformat()} if r['status']=='sent' and str(r['message_id']).startswith('merge:') else {})}
                    for r in (delivery_rows(db,{suggestion['id']:None})
                              if not pre or suggestion['id'] in pre['jobs'] else ())}
            extra['next_actions']=[{**hiding_shown({'due':None,'due_at':None,**suggestion},bounces.mark_draft(db,item)),
                                    **({'state':states[item['revision']]} if item['revision'] in states else {}),
                                    **(action_effects.reply_note(db, suggestion['id'], item) if suggestion.get('status') == 'prepared'
                                       and not action_busy(states.get(item['revision'], {})) else {}),
                                    **({'profile_link':link} if (link := linkedin_profile.draft_link(item)) else {})}
                                   for item in next_actions.visible_actions(action)]
            if action['kind']!='menu' and action['revision'] in states:extra['action_status']=states[action['revision']]
            if suggestion.get('status') in (todo_states.SNOOZED,todo_states.PREPARED) and (not pre or suggestion['id'] in pre['later']):
                later=send_later.view(db,suggestion['id'])  # Send later: when it goes, with Send now, Change time and Cancel
                if later:extra['send_later']=later
        verb = next_actions.do_label(next_actions.todo_visible(extra.get('next_actions', ())))
        if verb != 'Do it':
            extra['do_label'] = verb
        if suggestion.get('status') not in todo_states.CLOSED:
            stopped=stopped_step(db,suggestion,pre)
            if stopped:extra['step_stopped']=stopped
        prompt=suggestion.get('feedback_request_id') and db.execute('SELECT status,error FROM feedback_prompts WHERE request_id=?',(suggestion['feedback_request_id'],)).fetchone()
        if prompt:extra['change_prompt']=dict(prompt)
        job=pre['preparations'].get(suggestion['id']) if pre else db.execute('SELECT job_id,status,reason FROM preparations WHERE suggestion_id=?',(suggestion['id'],)).fetchone()
        waiting=browser_wait(db,job['job_id'],job['status'],reason=job['reason']) if job else None
        if waiting:
            extra['preparation_browser']={**waiting,'link':browser_link(self.config)}
            if waiting.get('sign_in'):extra['preparation_browser']['signin_url']=signin_link(self.config,suggestion['id'])
        if suggestion.get('status') in todo_states.TAKEN_ON:self.browser_view(db,suggestion,extra)
        if self.accounts and suggestion.get('account_ids') is not None:
            # the To-dos filter: one only about the Machine itself is neither Work nor Personal, under All only (todo_areas.machine_own).
            # Nor is one the owner added without an area that nothing placed yet (owner_area_open: the review places it by
            # what it is about, minutes later): the area it starts in is a stand-in, not a word on it
            unplaced=suggestion.get('origin')=='owner' and not suggestion.get('area') and bool(owner_area_open(db,suggestion['id']))
            extra['scope']=None if unplaced or todo_areas.machine_own(suggestion['account_ids'], self.accounts, suggestion.get('area')) else suggestion_scope(suggestion['account_ids'], self.accounts, suggestion.get('area'))
            extra['area']=todo_areas.current(suggestion['account_ids'], self.accounts, suggestion.get('area'))  # More, Move to: the other areas
            if unplaced:extra['area_open']=True  # Details: Not placed yet
            elif extra['area'] and suggestion.get('status') in gap_note.OPEN_STATUSES:
                hint=area_hint(db,suggestion,self.accounts,extra['area'],pre and pre.get('areas'))  # Change area starts on where its people point
                if hint:extra['area_hint']=hint
        handoffs={'handoffs':pre['handoffs']} if pre and 'handoffs' in pre else {}
        wait=handoff_wait(db,suggestion,**handoffs)
        if wait:extra['handoff_wait']=wait
        still=handoff_wait(db,suggestion,awake=True,**handoffs)
        if still:extra['handoff_still']=still  # back on the list, still with them: the card says so, not "Needs you"
        if still and checking_in(db,suggestion):extra['handoff_checkin']=True  # Check in now: its nudge is drafted like any Do it
        # Prepared with nothing ready, only a need of the owner's: Needs you, and why, wherever its state shows (needs_owner)
        needs=needs_owner({'preparation_status':job['status'] if job else None,**suggestion,**extra})
        if needs:extra['needs_owner']=needs
        return extra

    def browser_view(self, db, suggestion, extra):
        """A ready card whose own run worked in the Machine's browser links to that page there, not in the owner's own
        browser (where the run's sign-in and filled-in form are missing): its link-out to that site becomes View in
        browser's (browser:true, the dashboard's #browser-for address), and with none, a run that changed a page there
        (typed, clicked) gets one. Other links lose token-like query values. Read from the run's own browser steps.

        Only while that page is still open there (browser_open, also for the card's chat on an open card): a run that
        closed its tab, or a tab that is gone since, gets no View in browser, and its links stay plain links. Reopening
        the address would show a fresh page, not what the run left."""
        actions=extra.get('next_actions') or []
        for item in actions:
            if item.get('kind')=='open':item['url']=safe_link(item.get('url')) or ''
        page=self.task_pages(db,suggestion['id'])
        if not page or not self.page_open(page):return
        extra['browser_open']=True
        if suggestion.get('status')!='prepared':return
        link=browser_view_link(self.config,suggestion['id'])
        site=browser_login.site(urllib.parse.urlsplit(page['url']).hostname)
        mine=[a for a in actions if a.get('kind')=='open' and same_site(urllib.parse.urlsplit(a.get('url') or '').hostname,page['url'])]
        for item in mine:
            item.update(browser=True,site=site)
            if link:item['url']=link
        if not mine and page['worked']:
            extra['browser_view']={'label':'View in browser','site':site}
            if link:extra['next_actions']=[*actions,{'kind':'open','label':'View in browser','url':link,'browser':True,'site':site,'revision':'browser-view'}]

    def page_open(self, page):
        """Whether a task's page (task_page) is open in the Machine's browser now: its own tab (by DevTools ID, while the
        run did not close it), else a tab on that same address. The open tabs are read at most every TAB_LOOK seconds,
        for all cards at once; a browser that can't be reached has none open."""
        timeutil.look()
        base=(browser_login.endpoints(self.config) or [None])[0]
        if not base:return False
        look=self.__dict__.setdefault('tab_look',{'at':None,'base':None,'tabs':[]})
        if look['at'] is None or look['base']!=base or time.monotonic()-look['at']>=TAB_LOOK:
            try:
                tabs=[{'id':t.get('id'),'url':t.get('url') or ''} for t in browser_login.browser_cdp._http(base,'/json/list',timeout=2) if t.get('type')=='page']
            except (browser_login.browser_cdp.CdpError,OSError,TypeError,AttributeError,ValueError):
                tabs=[]
            look.update(at=time.monotonic(),base=base,tabs=tabs)
        mine=page.get('target') and same_browser(base,page.get('port'))
        return any(mine and t['id']==page['target'] or t['url']==page['url'] for t in look['tabs'])

    def task_pages(self, db, suggestion_id):
        """task_page, kept per run, its state and number of steps and answers: a finished run's steps don't change, and every card refresh asks."""
        try:
            key=db.execute("SELECT p.job_id,(SELECT status||coalesce(finished_at,'') FROM preparation_runs r WHERE r.job_id=p.job_id),(SELECT count(*) FROM preparation_calls c WHERE c.job_id=p.job_id),(SELECT count(finished_at) FROM preparation_calls c WHERE c.job_id=p.job_id),(SELECT count(*) FROM preparation_runs r WHERE r.suggestion_id=p.suggestion_id) "
                           "FROM preparations p WHERE p.suggestion_id=?",(suggestion_id,)).fetchone()
        except sqlite3.OperationalError:
            return None
        key=(suggestion_id,*tuple(key or ()))
        cache=self.__dict__.setdefault('task_page_cache',{})
        if key not in cache:
            if len(cache)>500:cache.clear()
            cache[key]=task_page(db,suggestion_id)
        return cache[key]

    def chat_linked_files(self, db, suggestion_id):
        return chat_linked_files(db, suggestion_id)

    def keep_result_files(self, suggestion_id, job_id, how, config, texts=(), workspace=None):
        """Keeps the result files a to-do links as records (machine/runs/result_files.py), from the workspace the dashboard serves
        them from. Never fails the run it is called for. Returns how many versions were kept."""
        return result_files.keep(self.connect, workspace or WORKSPACE, suggestion_id, job_id, now(), how, config, texts)

    def result_document(self, suggestion_id, relative):
        with self.connect() as db:
            suggestion=db.execute('SELECT * FROM suggestions WHERE id=?',(suggestion_id,)).fetchone()
            linked = [f['path'] for f in self.suggestion_result(dict(suggestion),db)['result_files']] if suggestion else []
            if suggestion and relative not in linked:
                linked += [f['path'] for f in self.chat_linked_files(db, suggestion_id)]
            if not suggestion or relative not in linked:
                raise OwnerError('This result is not linked to that task')
            kept=result_files.missing(WORKSPACE,relative) and result_files.kept(db,suggestion_id,relative)
        if kept:  # the workspace no longer has it (replaced, moved, deleted): the version kept of it (machine/runs/result_files.py)
            return result_files.Kept(relative,kept['text'])
        candidate=(WORKSPACE/relative).resolve()
        if not candidate.is_relative_to((WORKSPACE/'memory/assistant').resolve()):
            raise OwnerError('Result is outside the assistant folder')
        if candidate.stat().st_size>5*1024*1024:
            raise OwnerError('This result is too large to preview')
        return candidate

    def review_run_view(self, db, run):
        return review_run_view(db, run)

    def card_views(self, db, cards, jobs=True, listed=False):
        """What the dashboard shows on cards beyond their row: the status payload and the Done pages alike. jobs=False
        does the first half (labels, people, feedback); jobs=True the rest (preparations, results). Kept by CARDS. listed:
        this is the status's whole list, which the kept views are checked on (own_cards.py)."""
        own_cards.OWN_CARDS.asked += 1  # somebody asks: a check on the side stops
        # in one row: there are hundreds of tables, and each row read lets the background work go first
        have = set(json.loads(db.execute("SELECT json_group_array(name) FROM sqlite_master WHERE type='table' AND name IN (SELECT value FROM json_each(?))",
                                         (json.dumps([*CARD_TABLES, 'activity_seen']),)).fetchone()[0]))
        # the opens of a to-do by their own counter: the rest of activity_seen changes with each poll and is not read here
        tables = tuple(STATUS_NARROW.get(t, t) for t in sorted(have))
        at = stamps.stamp(db, tables) if cards else None
        if at is None:
            return self._card_views(db, cards, jobs)
        inputs = [jobs, cards, sorted(self.owner_user_ids or ()), getattr(self, 'accounts', None) or [], getattr(self, 'config', None),
                  getattr(self, 'preparation_holds', None) if jobs else None, str(self.path), own_cards.OWN_CARDS.since, int(time.time() // CARD_KEEP_S)]
        def digest(value):
            return hashlib.blake2b(json.dumps(value, sort_keys=True, default=str).encode(), digest_size=16).digest()
        key, counters = digest(inputs), dict(zip(sorted(tables), at[1]))
        built, read_again = [], []

        def build():
            built.append(1)
            # what every to-do's view is made from beside its own rows, for the ones made again alone (own_cards.py)
            rest = digest([v for n, v in enumerate(inputs[:-1]) if n not in (1, 5)] + [tables, at[0]])
            return own_cards.OWN_CARDS.make(self, db, cards, jobs, rest, inputs[-1], counters, copied, CARD_READS, again=bool(read_again), listed=listed)

        def holds(before, value):
            (had, (path, counts)), (now_path, now_counts) = before, at
            moved = {t for t, a, b in zip(sorted(tables), counts, now_counts) if a != b} if (had, path) == (tables, now_path) else None
            if moved is None or moved - set(CARD_READS):
                return False
            if value[1].same(db):
                return True
            read_again.append(1)
            return False
        kept, _ = CARDS.get(key, (tables, at), build, holds)
        if not built:
            for card, added in zip(cards, copied(kept)):
                card.update(added)

    def _card_views(self, db, cards, jobs, timely=None):
        """timely: a set to put each to-do in whose view read the clock, a file or an open tab (timeutil.look). With it the
        first half leaves out _card_clock, which its caller runs over the whole list."""
        looks = timeutil.looked()
        if not jobs:
            source_lines_shown(db, cards)  # a Slack DM by the person's name, never a raw chat handle
            before = timeutil.looked()
            source_marks(db, cards, timely)  # the line's icon is the named message's own
            looks += timeutil.looked() - before  # noted there, by to-do
            based_on_views(db, cards)  # "Based on Sam in #ops": the teammate's input the draft follows, with its link
            self.machine_fix_views(db, cards)  # a to-do from the computer's logs with a safe fix offers Do it
            labels = {r['suggestion_id']: skill_labels(r) for r in db.execute("SELECT suggestion_id,target_id,target_name FROM skill_clusters WHERE status IN ('pending','declined')")}
            for card in cards:
                if card['id'] in labels:
                    card['labels'] = labels[card['id']]
            # Written requests belong on the card too, even after preparation
            # or a later button click, and beyond the recent-feedback limit.
            # Which cards have any: one read for all, then only theirs are looked up (was one read per card)
            with_feedback = {r[0] for r in db.execute(
                "SELECT DISTINCT suggestion_id FROM decisions WHERE suggestion_id IN (SELECT value FROM json_each(?)) AND trim(feedback)<>'' "
                "AND source IN ('telegram','dashboard') AND id NOT IN (SELECT decision_id FROM decision_annotations)", (json.dumps([c['id'] for c in cards]),))}
            # A closed to-do a new signal reopened (update_card) says when it came back, not when it first came in weeks
            # before: the time on the to-do is reopened_at then, else created_at
            back = priority.reopened(db, cards)
            for card in cards:
                if card['id'] in back:
                    card['reopened_at'] = back[card['id']]
            projects = {}  # a project's chip, read once per name
            resting = set()
            for c in cards:
                try:
                    ids = json.loads(c.get('event_ids') or '[]')
                except ValueError:
                    continue
                if isinstance(ids, list):
                    resting.update(i for i in ids[:card_lead.EVIDENCE] if isinstance(i, int))
            rows = card_lead.evidence(db, resting) if resting else {}  # what each one rests on, read once
            for suggestion in cards:
                if looks_done(suggestion):  # where it sits in Done, among the closed ones (dashboard doneAt)
                    suggestion['looks_done_at'] = looks_done_at(db, suggestion)
                try:  # who it's about (its chip, also on a done to-do), and their weight to rank open cards by
                    suggestion['people'], weight = graph.card_people(db, json.loads(suggestion['event_ids'] or '[]'),
                                                                     unlinked=True, card=suggestion, rows=rows)
                    suggestion['source_line'] = lookalike.source_line(suggestion.get('source_line'), suggestion['people'])  # never the borrowed name
                    if suggestion['status'] not in todo_states.CLOSED:
                        suggestion['weight'] = weight
                except (sqlite3.Error, ValueError, TypeError):
                    pass
                suggestion['source_line'] = source_kind_shown(suggestion.get('source_line'))  # last: its icon and lookalike read the stored word
                if suggestion.get('project'):  # its project's page, for the chip on the to-do
                    try:
                        if suggestion['project'] not in projects:
                            projects[suggestion['project']] = graph.card_project_view(db, suggestion['project'])
                        suggestion['project_node'] = projects[suggestion['project']]
                        org = todo_org.project_org_view(db, suggestion['project_node'])  # one the owner or a review set
                        if org:
                            suggestion['project_node'] = {**suggestion['project_node'], 'org': org}
                    except sqlite3.Error:
                        pass
                # The organization it is about, in the review's word (CardsStore.suggest org), for its chip; org_said: a review
                # gave that word, also "none". Else the project's organization the owner or a review set (project_node org); never a
                # person's employer.
                suggestion['org_said'] = suggestion.get('org') is not None
                if suggestion.get('org'):
                    try:
                        found = todo_org.card_org_view(db, suggestion['org'])
                        if found:
                            suggestion['org_node'] = found
                    except sqlite3.Error:
                        pass
                if suggestion.get('next_action'):
                    suggestion['next_action']=json.loads(suggestion['next_action'])
                prompt=suggestion.get('feedback_request_id') and db.execute('SELECT status,error FROM feedback_prompts WHERE request_id=?',(suggestion['feedback_request_id'],)).fetchone()
                if prompt:suggestion['change_prompt']=dict(prompt)
                feedback = suggestion['id'] in with_feedback and db.execute("SELECT id,feedback,choice,created_at,source FROM decisions WHERE suggestion_id=? AND trim(feedback)<>'' AND source IN ('telegram','dashboard') AND id NOT IN (SELECT decision_id FROM decision_annotations) ORDER BY created_at DESC,rowid DESC LIMIT 1", (suggestion['id'],)).fetchone()
                suggestion['latest_feedback'] = dict(feedback) if feedback else None
                asked = feedback and db.execute('SELECT questions FROM decision_asks WHERE decision_id=?', (feedback['id'],)).fetchone()
                if feedback and (meant := main_chat_lines.meant(db, feedback['id'])):
                    suggestion['latest_feedback']['meant'] = meant  # in The Machine's words, from Chat: no words of the owner's
                if asked:  # it answers the to-do's question(s): `asked` says which, `feedback` is the answer alone
                    suggestion['latest_feedback']['asked'] = json.loads(asked['questions'])
            for sid, files in chat_files.of_cards(db, [c['id'] for c in cards if c.get('origin') == 'owner']).items():
                next(c for c in cards if c['id'] == sid)['files'] = files  # what the owner made it with (New to-do)
            for sid, photos in whatsapp_images.of_cards(db, {'database': str(self.path)}, cards).items():
                next(c for c in cards if c['id'] == sid)['photos'] = photos  # a WhatsApp photo it came from (machine/sources/whatsapp_images.py)
            routine_asks.annotate(db, cards)  # a routine asked for on it: "Repeats weekly", with a link to it (machine/routines/asked.py)
            todo_kinds.annotate(db, cards)  # what ran into a plan of theirs on the other side, for the owner only
            calendar_clashes.annotate(db, cards)  # the other side of a calendar clash, for the owner only (machine/meetings/calendar_clashes.py)
            outcomes.result_summaries(cards)  # closed because its result came: it says the result, not the wait (outcomes.py)
            if timely is None:
                self._card_clock(db, cards)
            elif timeutil.looked() != looks:
                timely.update(c['id'] for c in cards)
            return
        few = len(cards) <= 200  # a Done page: only its own; the status payload: all at once
        # shown: its status as every view shows it, a stuck run that a Claude Code or Codex job took over after it is not
        # Stuck any more (agent_jobs.shown_preparation)
        found={r['suggestion_id']:shown_job(dict(r)) for r in db.execute(_PREPARED[agent_jobs.handing_off(db),few],
                                                                                         (json.dumps([c['id'] for c in cards]),) if few else ())} if cards else {}
        pre=self.card_reads(db,cards)
        pre['areas']=todo_areas.areas(getattr(self,'accounts',None) or [])
        replies = sent_echo.todo_replies(db, [c['id'] for c in cards if c['status'] in todo_states.OPEN])
        checking, slack = {r['job_id'] for r in preparation_state.checking(db)}, preparation_state.waiting_for_slack(db)
        if timely is not None and timeutil.looked() != looks:
            timely.update(c['id'] for c in cards)
        for suggestion in cards:
            looks = timeutil.looked()
            job=found.get(suggestion['id'])
            if job and job['status']=='starting' and getattr(self,'preparation_holds',{}).get(suggestion['id'],{}).get('why','after')!='after':
                job['status']='queued'  # what comes after its doc waits for a place or the usage limit, and says so
            if job and job['job_id'] in checking and suggestion['status'] == 'prepared':  # its draft shows before Slack is read (draft_first.py)
                suggestion['checking'] = i18n.t('Still checking Slack')
            if reply := replies.get(suggestion['id']):
                if reply['todo_state'] == 'checking':
                    suggestion['conversation_reply'] = {**reply, 'text': i18n.t('Sent. Checking if this is done…')}
                elif reply.get('todo_reason'):
                    suggestion['conversation_reply'] = {**reply, 'text': i18n.t('Sent. Kept open. {}', reply['todo_reason'])}
            # A run's questions are the to-do's only while that run waits on them (blocked, by its own word). Once a newer
            # message updated the to-do (update_card), the owner answered or the run went on, they are an older run's and
            # no view shows them: the row keeps them, the to-do doesn't ask them.
            asks=bool(job) and job['status']=='blocked' and not job['error']
            wait=preparation_state.provider_wait_note(job['status'],job['error'],job['provider_wait']) if job else None
            if job: suggestion.update(preparation_status=job['status'],preparation_reason=job['reason'],preparation_error=job['error'],
                                      preparation_details=job['details'],preparation_started_at=None if job['job_id'] in slack else preparation_state.chain_start(db,suggestion['id'],job['decision_id']) or job['started_at'],preparation_retried=job['auto_retries']>0,
                                      preparation_ran_long=job['status'] in ('queued','starting','running') and preparation_state.ran_long(db,job),
                                      preparation_questions=blocker_questions(job.get('questions')) if asks else [],
                                      preparation_no_questions=asks and job.get('questions')=='[]',
                                      preparation_cause=job.get('cause'),preparation_signed_in=str(job['decision_id']).startswith('signed-in:'),
                                      preparation_opened=open_drafts.mine(job['decision_id']) and job['status'] in ('queued','starting','running'),
                                      preparation_move_to=job.get('move_to') if job['status']=='blocked' else None,
                                      preparation_use=use_view(db,job.get('use_events')) if job['status']=='blocked' else None,
                                      preparation_connect=job.get('connect') if job['status']=='blocked' and not job['error'] else None,
                                      preparation_hold={'why':'ai','note':wait} if wait else {'why':'slack'} if job['job_id'] in slack else getattr(self,'preparation_holds',{}).get(suggestion['id']) if job['status']=='queued' else None)
            suggestion.update(self.suggestion_result(suggestion, db, pre))
            if 'next_actions' in suggestion:
                suggestion['next_actions'] = next_actions.todo_visible(suggestion['next_actions'])
            if timely is not None and timeutil.looked() != looks:
                timely.add(suggestion['id'])

    def _card_clock(self, db, cards):
        """What a view shows from the clock, after its first half: made for the whole list each time, so the rest of a view can
        stay as long as its data does (own_cards.py). Sets values of its own on each to-do, changes none in place."""
        stamp = now()
        gaps = gap_note.Lines(db, [a.get('service', 'gmail') for a in getattr(self, 'accounts', None) or []],
                              lambda e: own_message(e, self.owner_user_ids), stamp)
        found = findings.made(db, [c['id'] for c in cards])
        for suggestion in cards:
            if suggestion['status'] in gap_note.OPEN_STATUSES and suggestion.get('people'):
                try:  # one short line on what isn't known about them, only where it helps (gap_note.card_gap)
                    gap = gaps.of(suggestion['people'])
                    if gap and (suggestion['id'] not in found or gap.get('unsynced')):  # a found one says itself how long it was quiet
                        suggestion['gap'] = gap
                except (sqlite3.Error, ValueError, TypeError, KeyError):
                    pass
        recurring.annotate(db, cards, timeutil.clock(local_tz()).date())  # "Repeats monthly" (machine/todos/recurring.py)
        still_needed.annotate(db, cards, stamp, local_tz())  # "Still needed?" on a to-do untouched for a week (machine/todos/still_needed.py)
        known = priority.annotate(db, cards, stamp, local_tz())  # which open ones come ahead (machine/todos/priority.py), after their weight above
        still_needed.older(db, cards, stamp, local_tz(), known)  # Older: nothing new on it for a week (machine/todos/still_needed.py)

    def card_reads(self, db, cards):
        return card_reads(db, cards)

    def done_rows(self, db, titles=False, only=None):
        """Every done or dismissed card, the latest closed first, with its scope: light rows to count, filter and page.
        titles: also each one's title and who its messages went to (card_recipients), for a search. only: of these to-dos."""
        if titles:
            rows = db.execute("SELECT s.id,s.title,s.next_action,s.account_ids,s.area,coalesce((SELECT max(d.created_at) FROM decisions d WHERE d.suggestion_id=s.id AND d.choice IN ('complete','reject')),"
                              "s.created_at) closed_at FROM suggestions s WHERE s.status IN (SELECT value FROM json_each(?1)) AND (?2 IS NULL OR s.id IN (SELECT value FROM json_each(?2))) "
                              'ORDER BY closed_at DESC,s.id', (json.dumps(todo_states.CLOSED), None if only is None else json.dumps(only))).fetchall()
        else:  # in one row: the to-do list asks for all of them, and each row lets the background work go first
            rows = [dict(zip(('id', 'account_ids', 'area', 'closed_at'), r)) for r in json.loads(db.execute(
                "SELECT json_group_array(json_array(id,account_ids,area,closed_at)) FROM (SELECT s.id,s.account_ids,s.area,coalesce((SELECT max(d.created_at) FROM decisions d "
                "WHERE d.suggestion_id=s.id AND d.choice IN ('complete','reject')),s.created_at) closed_at FROM suggestions s WHERE s.status IN (SELECT value FROM json_each(?1)) "
                "AND (?2 IS NULL OR s.id IN (SELECT value FROM json_each(?2))) ORDER BY closed_at DESC,s.id)",
                (json.dumps(todo_states.CLOSED), None if only is None else json.dumps(only))).fetchone()[0])]
        accounts, scopes = getattr(self, 'accounts', None), {}  # hundreds of done to-dos, a handful of accounts and areas: each worked out once

        def scope(ids, area):
            if (ids, area) not in scopes:
                scopes[ids, area] = suggestion_scope(ids, accounts, area) if accounts and ids is not None and not todo_areas.machine_own(ids, accounts, area) else None
            return scopes[ids, area]
        return [{'id': r['id'], 'title': (r['title'] or '') if titles else '', 'who': card_recipients(r['next_action']) if titles else '', 'closed_at': r['closed_at'],
                 'scope': scope(r['account_ids'], r['area'])} for r in rows]

    def done_counts(self, db, rows=None):
        rows = self.done_rows(db) if rows is None else rows  # rows: done_rows already read (the status reads them once)
        return {'all': len(rows), 'work': sum(r['scope'] == 'work' for r in rows), 'personal': sum(r['scope'] == 'personal' for r in rows)}

    def done_page(self, cursor=0, limit=30, query='', scope='', only=''):
        """A page of the Done list, the latest closed first, for the main pane and the sidebar; query matches card titles
        and who its messages went to (every done card, not only the ones loaded), scope is work or personal; only: that one
        card (a link from Activity)."""
        offset, limit = max(0, int(cursor or 0)), max(1, min(int(limit), 50))
        words = [w for w in str(query or '').casefold().split() if w]
        with self.connect() as db:
            rows = [r for r in self.done_rows(db, titles=bool(words)) if (scope not in ('work', 'personal') or r['scope'] == scope)
                    and all(w in (r['title'] + ' ' + r['who']).casefold() for w in words) and (not only or r['id'] == only)]
            ids = [r['id'] for r in rows[offset:offset + limit]]
            by_id = {r['id']: dict(r) for r in db.execute('SELECT * FROM suggestions WHERE id IN (' + ','.join('?' for _ in ids) + ')', ids)} if ids else {}
            cards = [by_id[i] for i in ids if i in by_id]
            closed = {r['id']: r for r in rows[offset:offset + limit]}
            self.card_views(db, cards, jobs=False)
            self.card_views(db, cards, jobs=True)
            following = follow_ups.cards_view(db, ids)  # sent and skipped follow-ups fold into one row per board and day
            for card in cards:
                card['closed_at'] = closed[card['id']]['closed_at']
                if card['id'] in following:
                    card['follow_up'] = following[card['id']]
                if closed[card['id']]['scope']:
                    card['scope'] = closed[card['id']]['scope']
        return {'cards': cards, 'next': str(offset + limit) if len(rows) > offset + limit else None, 'total': len(rows)}

    def learned(self):
        """What was learned, by itself: what Learning asks for when it opens (api/learned)."""
        with self.connect() as db:
            return self._learned(db, self._merged_notes(db))

    @staticmethod
    def _merged_notes(db):
        """{'fact:<id>', 'voice:<channel>', 'skill:<id>': how many notes were condensed into it}"""
        return {r['merged_into']: r['n'] for r in db.execute('SELECT merged_into,count(*) n FROM facts WHERE merged_into IS NOT NULL GROUP BY 1')}

    @staticmethod
    def _learned(db, merged):
        """What was learned, newest first; a condensed one says how many notes it stands for (the owner can undo that)."""
        about = {}  # who each is about (fact_about), for About <name> with Not about them
        tied = db.execute('SELECT fact_id,node_id FROM fact_about WHERE removed_at IS NULL ORDER BY created_at,node_id').fetchall()
        now_ids = fact_links.now_ids(db, {r['node_id'] for r in tied})  # one merged since, as who they are now
        names = dict(db.execute('SELECT id,name FROM graph_nodes WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(set(now_ids.values()))),)).fetchall())
        for r in tied:
            node, them = now_ids.get(r['node_id']), about.setdefault(r['fact_id'], [])
            if node in names and node not in [t['id'] for t in them]:
                them.append({'id': node, 'name': names[node]})
        return fact_pairs.edited_on(db, [{**dict(r), 'merged': merged.get('fact:' + str(r['id']), 0), 'about': about.get(r['id'], [])} for r in
                db.execute("SELECT id,text,suggestion_id,created_at,kind,fact_kind,valid_until,source,quote,kept_at,"
                           "CASE WHEN source LIKE 'history:%' THEN substr(decision_id,9,10) END said_on FROM facts WHERE removed_at IS NULL "
                           'ORDER BY created_at DESC,id DESC')])

    def card_snapshot(self, suggestion_id):
        """What a to-do's own status reads (card_status): that card as the status shows it and its decisions, newest
        first, without the rest of the Machine's (snapshot). None for no such to-do."""
        with self.connect() as db:
            row = db.execute('SELECT * FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
            if not row:
                return None
            card = dict(row)
            decisions = [dict(r) for r in db.execute(
                'SELECT d.id,d.suggestion_id,d.choice,CASE WHEN a.decision_id IS NULL THEN d.feedback ELSE \'\' END feedback,d.source,d.created_at '
                'FROM decisions d LEFT JOIN decision_annotations a ON a.decision_id=d.id WHERE d.suggestion_id=? '
                'ORDER BY d.created_at DESC,d.rowid DESC LIMIT 30', (suggestion_id,))]
            if card['status'] in todo_states.CLOSED:
                card['closed_at'] = db.execute("SELECT max(created_at) FROM decisions WHERE suggestion_id=? AND choice IN ('complete','reject')",
                                               (suggestion_id,)).fetchone()[0] or card['created_at']
            for jobs in (False, True):
                self.card_views(db, [card], jobs=jobs)
            return {'suggestions': [card], 'decisions': decisions}

    def snapshot(self, accounts, done=100, lean=False, connectors=True, newest=False):
        """The status. lean: without the dashboard's heaviest parts (promises, recent review runs, the quality report,
        the missed-work audit), for an agent's compact status (compact_status), which never reads them: a review asks
        for it on a busy Machine, where the whole status took longer than the tool's 30 seconds. connectors=False: an
        empty list for them and no quality report (the dashboard's status makes both apart: connector_views, quality_later).
        newest: press_parts'."""
        part('promises')
        promises = [] if lean else self.promises()
        part('decisions')
        with self.connect() as db:
            result = {'suggestions': [],  # filled below, in its place
                      'decisions': [dict(r) for r in db.execute('SELECT id,suggestion_id,choice,feedback,source,created_at FROM decisions ORDER BY created_at DESC LIMIT 100')],
                      'analyses': [dict(r) for r in db.execute(NEWEST_REVIEWS)]}
            result['promises'] = promises
            annotations={r['decision_id']:r for r in db.execute('SELECT decision_id,status,reason,superseded_by FROM decision_annotations WHERE decision_id IN (SELECT value FROM json_each(?))',
                                                                 (json.dumps([d['id'] for d in result['decisions']]),))}  # one read, not one per decision
            for decision in result['decisions']:
                annotation=annotations.get(decision['id'])
                if annotation:
                    decision.update(annotation={k:annotation[k] for k in ('status','reason','superseded_by')},feedback='')
            # Each decision carries its to-do's title: an older done to-do is past the suggestions list below, and
            # Learning, Decisions showed its id instead.
            ids = sorted({d['suggestion_id'] for d in result['decisions'] if d.get('suggestion_id')})
            titles = {r['id']: r['title'] for r in db.execute('SELECT id,title FROM suggestions WHERE id IN (' + ','.join('?' for _ in ids) + ')', ids)} if ids else {}
            for decision in result['decisions']:
                decision['title'] = titles.get(decision['suggestion_id']) or ''
            part('learned')
            merged = self._merged_notes(db)
            result['facts'] = self._learned(db, merged)
            # Facts that ended (past their end day) in the last 30 days, each the owner can bring back.
            month = (dt.datetime.fromisoformat(now()) - dt.timedelta(days=30)).isoformat()
            result['facts_ended'] = [dict(r) for r in db.execute(
                "SELECT id,text,fact_kind,valid_until,removed_at,quote FROM facts WHERE merged_into='expired:'||id AND removed_at>=? ORDER BY removed_at DESC LIMIT 20", (month,))]
            result['voices'] = [{**v, 'merged': merged.get('voice:' + v['channel'], 0)} for v in self.voices(db)]
            result['learning_changes'] = learning_loop.recent(db)  # the learning loop's changes, each with Undo
            result['moved'] = [dict(r) for r in db.execute("SELECT substr(f.merged_into,7) skill_id,coalesce(k.name,'a skill') name,count(*) notes FROM facts f "
                                                           "LEFT JOIN skills k ON k.id=substr(f.merged_into,7) WHERE f.merged_into LIKE 'skill:%' GROUP BY 1,2")] \
                if db.execute("SELECT 1 FROM sqlite_master WHERE name='skills'").fetchone() else []
            last = db.execute("SELECT at FROM rule_changes WHERE kind='condense' AND text LIKE 'Condensed%' ORDER BY at DESC LIMIT 1").fetchone()
            if last:  # the latest pass: every note merged that day
                day = last['at'][:10]
                result['condensed'] = {'at': last['at'], 'notes': db.execute("SELECT count(*) FROM facts WHERE merged_into IS NOT NULL AND merged_into NOT LIKE 'private:%' AND substr(removed_at,1,10)=?", (day,)).fetchone()[0]}
            # Keep outstanding items visible even after a long completed history.
            # The done ones: the `done` closed last (a to-do made weeks ago and sent just now is the newest done), each with
            # when it was closed, so Done starts with the one just finished; also every one closed in the last day (its
            # done report, Undo), up to 100. The dashboard asks for its Done list's first page (DONE_FIRST) and loads the
            # rest a page at a time (api/cards/done), an older one a link points to by itself: each done card is ~4 KB.
            part('cards_read')
            closed = self.done_rows(db)  # read once: the Done lists' counts below too
            recent = self.done_shown([(r['id'], r['closed_at']) for r in closed], done)
            result['suggestions'] = [dict(r) for r in db.execute(f"SELECT * FROM suggestions WHERE status NOT IN {todo_states.sql(todo_states.CLOSED)} OR id IN (SELECT value FROM json_each(?)) ORDER BY created_at DESC", (json.dumps(list(recent)),))]
            part('cards')
            self.listed_cards(db, result['suggestions'], recent, self.card_views)
            part('press_parts')
            result.update(self.press_parts(db, closed, newest))
            result['clear_pace'] = clear_pace.seconds(db)  # seconds per action, the owner's own: To-dos' time to clear
            result['areas'] = todo_areas.areas(accounts)  # where a to-do can move (More, Move to)
            try:  # Connections, Disconnected lately (machine/sources/mail_grants.py receipts) and whose data is still here (connections_left.py)
                from machine.sources import mail_grants
                from machine.store import connections_left
                result['disconnected'] = connections_left.rows(db, self.config, mail_grants.receipts(self.config)) if self.config.get('database') else []
            except Exception:  # noqa: BLE001 - never costs the status
                result['disconnected'] = []
            part('connections')
            result['connectors'] = self.connector_views(db, accounts) if connectors else []
            part('reviews')
            counts = signal_counts(db, not self.accounts, review_wait.connected(self.accounts))
            result['review_health'] = {**counts, 'last_completed': db.execute("SELECT max(finished_at) FROM analyses WHERE status='complete'").fetchone()[0]}
            if counts['set_aside'] and not lean:  # the list under the count: what each is waiting for (review_last_look.py)
                result['review_health']['set_aside_list'] = review_last_look.listing(self, db)
            result['review_runs'] = []
            for row in db.execute('SELECT * FROM review_runs ORDER BY started_at DESC LIMIT ?', (1 if lean else 20,)):
                result['review_runs'].append(self.review_run_view(db, dict(row)))
            result['review_health']['worker'] = result['review_runs'][0] if result['review_runs'] else None
            listed = {review['id']: json.loads(review['items']) for review in result['analyses']}
            # The review state of each listed signal that still waits, in one read. Which wait is in an index; the rest (nearly
            # all, thousands over the last 100 reviews) are done up to the version listed or a later one, and their rows,
            # spread over the whole table, aren't read: an item's version is never above its message's.
            # One row of all their ids: reading a row each, tens of thousands, waits for the other work in the process at every one
            waiting = set(json.loads(db.execute('SELECT json_group_array(id) FROM events INDEXED BY events_pending_account WHERE analyzed_version<version').fetchone()[0]))
            waiting &= {i['id'] for items in listed.values() for i in items}
            analyzed = {r[0]: r[1] for r in db.execute('SELECT id,analyzed_version FROM events WHERE id IN (SELECT value FROM json_each(?))',
                                                       (json.dumps(sorted(waiting)),))}
            for review in result['analyses']:
                items = listed[review['id']]
                review['checked_count'] = sum(not i.get('excluded') and not i.get('deferred') for i in items) if review['status']=='complete' else 0
                outstanding = sum(1 for item in items if item['id'] in analyzed and analyzed[item['id']] < item['version'])
                review['remaining_count'] = outstanding
                review['recovered_count'] = sum(not i.get('excluded') for i in items) - outstanding if review['status']!='complete' else None
        if lean:
            return result
        if connectors:
            result['quality'] = self.quality_report()
        part('notes')
        result['missed_work'] = missed_work.status(self.connect)  # the weekly missed-work audit (machine/learning/missed_work.py)
        notes = bring_in.status(self.connect)  # lines of the owner's OpenClaw notes worth keeping (machine/learning/bring_in.py)
        if notes:  # nothing to bring in: nothing in the status, so nothing on the page
            result['bring_in'] = notes
        left = kept_lessons.status(self.connect)  # the owner's own lessons that wait after leaving a Work Fleet (machine/learning/kept_lessons.py)
        if left:
            result['kept_lessons'] = left
        return result

    def listed_cards(self, db, cards, closed, views):
        """What the status's to-do rows show beyond their row, for the whole list (snapshot) or a few of it (cards_since).
        closed: {to-do: when it was closed}; views: card_views, or _card_views without what it keeps."""
        revisions = proposals.newest(db, [card['id'] for card in cards])
        for card in cards:
            if card['id'] in closed:
                card['closed_at'] = closed[card['id']]
            if revisions.get(card['id']):  # the version on screen, sent back with a tap (machine/store/decision_rows.py)
                card['rev'] = revisions[card['id']]
        whole = {'listed': True} if views == self.card_views else {}
        views(db, cards, jobs=False, **whole)
        views(db, cards, jobs=True, **whole)
        # Automated follow-ups: which one a to-do is, and the board's grouped to-do it goes in (machine/people/follow_ups.py)
        following = follow_ups.cards_view(db, [x['id'] for x in cards])
        for x in cards:
            if x['id'] in following:
                x['follow_up'] = following[x['id']]

    def deliveries_page(self, cursor):
        """The deliveries older than the ones a page has: cursor is the deliveries_next it got them with."""
        with self.connect() as db:
            return self._deliveries(db, cursor)

    @staticmethod
    def _deliveries(db, cursor=''):
        """DELIVERIES_SHOWN deliveries, the newest or those after a cursor, with their to-do's title; how many there are;
        and where the next ones start (None: these are the last). By time and row, not by count: one sent meanwhile
        moves none out of sight."""
        if cursor:
            at, _, row = str(cursor).rpartition('|')
            found = db.execute('SELECT d.rowid row,d.suggestion_id,d.status,d.updated_at,d.error,d.needs_edit,s.title FROM deliveries d '
                               'LEFT JOIN suggestions s ON s.id=d.suggestion_id WHERE (d.updated_at,d.rowid)<(?,?) '
                               'ORDER BY d.updated_at DESC,d.rowid DESC LIMIT ?', (at, int(row), DELIVERIES_SHOWN + 1))
        else:
            found = db.execute('SELECT d.rowid row,d.suggestion_id,d.status,d.updated_at,d.error,d.needs_edit,s.title FROM deliveries d '
                               'LEFT JOIN suggestions s ON s.id=d.suggestion_id ORDER BY d.updated_at DESC,d.rowid DESC LIMIT ?', (DELIVERIES_SHOWN + 1,))
        rows = [dict(r) for r in found]
        more, rows = len(rows) > DELIVERIES_SHOWN, rows[:DELIVERIES_SHOWN]
        ends = [f"{r['updated_at']}|{r.pop('row')}" for r in rows]
        return {'deliveries': rows, 'deliveries_count': db.execute('SELECT count(*) FROM deliveries').fetchone()[0], 'deliveries_next': ends[-1] if more else None}

    def press_parts(self, db, closed=None, newest=False):
        """The status's parts beside the to-dos that say what a press on one did. closed: done_rows, when already read.
        newest: the dashboard's: of the deliveries, which are one per to-do ever made, the first page (deliveries_page)."""
        return {
            # How many cards are done or dismissed, per scope: the Done lists' counts; they load the rest a page at a time
            'done_counts': self.done_counts(db, closed),
            'suggestion_counts': {r['status']: r['count'] for r in db.execute('SELECT status,count(*) count FROM suggestions GROUP BY status')},
            # Newest first: the dashboard shows the top few and says when each happened.
            **(self._deliveries(db) if newest else {'deliveries': [dict(r) for r in db.execute('SELECT * FROM deliveries ORDER BY updated_at DESC,rowid DESC')]}),
            # Follow-ups going out spaced, per board: "Sending 3 of 8…", then "Sent 8" (follow_ups.progress)
            'follow_up_progress': follow_ups.progress(db, now()),
            'recurring_offer': recurring.offer_view(db),  # "Make this a recurring to-do?", once (machine/todos/recurring.py)
            'routine_offer': routine_offers.view(db, self.config) or lookups_again.offer(db)}  # "Turn on Newsletter cleanup?", once (machine/routines/offers.py)

    def open_cards(self):
        """({open to-do: a fingerprint of its row}, the last decision's row): which ones changed or were decided on since a
        status was built (cards_since)."""
        with self.connect() as db:
            decided = db.execute('SELECT max(rowid) FROM decisions').fetchone()[0] or 0
            return self._open_cards(db), decided

    def _open_cards(self, db):
        return {r['id']: hashlib.blake2b(repr(tuple(r)).encode(), digest_size=16).digest()
                for r in db.execute(f'SELECT * FROM suggestions WHERE status NOT IN {todo_states.sql(todo_states.CLOSED)}')}

    def cards_since(self, db, shown, before, touched, done=None):
        """(the to-dos of a kept status made again as snapshot has them, the ids to take off it). shown: its to-dos;
        before: open_cards as its build began; touched: to-dos to make again whatever their row says; done: how many
        done ones the list has."""
        listed, current = {c['id'] for c in shown}, self._open_cards(db)
        changed = touched | {i for i, row in current.items() if before.get(i) != row or i not in listed} | (before.keys() - current.keys())
        cards = [dict(r) for r in db.execute('SELECT * FROM suggestions WHERE id IN (SELECT value FROM json_each(?)) ORDER BY created_at DESC',
                                             (json.dumps(sorted(changed)),))]
        there = {r[0] for r in db.execute('SELECT id FROM suggestions WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(listed)),))}
        gone = listed - there  # merged into another, or removed: a done one too
        # an old done one that isn't on the list stays off it: the page reads those by themselves (done_page)
        cards = [c for c in cards if c['id'] in current or c['id'] in listed or c['id'] in before]
        closed = {r['id']: r['closed_at'] for r in self.done_rows(db, only=[c['id'] for c in cards])}
        self.listed_cards(db, cards, closed, self._card_views)
        # one more is done: the oldest one past the list's length goes, as snapshot counts them
        ended = {c['id']: c.get('closed_at') for c in shown if c['id'] not in changed | gone and c['status'] in todo_states.CLOSED} | closed
        latest = sorted(sorted(ended.items()), key=lambda c: c[1] or '', reverse=True)  # done_rows' order: two closed at once by id
        kept = self.done_shown(latest, 100 if done is None else done)
        return [c for c in cards if c['id'] in current or c['id'] in kept], gone | (ended.keys() - kept.keys())

    @staticmethod
    def done_shown(closed, done):
        """{to-do: when it was closed} of the done ones a list of `done` has: that many, the latest closed first, and up
        to 100 closed in the last day. closed: (to-do, when), the latest first."""
        day = dt.datetime.fromisoformat(now()) - dt.timedelta(days=1)

        def today(at):
            try:
                return dt.datetime.fromisoformat(at) >= day
            except (TypeError, ValueError):
                return True  # unreadable: kept, as before
        return {i: at for n, (i, at) in enumerate(closed[:100]) if n < done or today(at)}

    def connector_views(self, db, accounts):
        """Each connection's card on Connections: its sync state, reads and counts. Apart from the rest of the snapshot,
        as these change with each sync round and the rest mostly doesn't (StatusApp.status_kept)."""
        out, chosen = [], history_store.choices(db)
        everything, signals = event_counts.by_account(db) if accounts else ({}, {})
        for account in accounts:
            row = db.execute('SELECT * FROM checkpoints WHERE account_id=?', (account['id'],)).fetchone()
            cutoff = (dt.datetime.fromisoformat(now()) - dt.timedelta(hours=24)).isoformat()
            # The card's total is everything kept from this source, history included (docs/help/history.md), from
            # event_counts; last 24h and not checked stay new signals only, each from the few rows it counts
            # (events_signal_counts from the cutoff on, events_unchecked). Both None for a source without new signals.
            counts = {'total': everything[account['id']], 'pending': None, 'signals_24h': None}
            if signals[account['id']]:
                counts.update(db.execute('SELECT (SELECT count(*) FROM events INDEXED BY events_unchecked WHERE account_id=?1 AND history=0 AND analyzed_version<version) pending,'
                                         '(SELECT count(*) FROM events WHERE account_id=?1 AND history=0 AND ingested_at>=?2) signals_24h',
                                         (account['id'], cutoff)).fetchone())
            state = json.loads(row['state']) if row else {}
            channel_health = {}
            if account.get('service') == 'android':
                feed = db.execute('SELECT last_checked,last_recorded,error FROM android_feed_health WHERE id=1').fetchone()
                channel_health = {'transport':account.get('transport'), 'feed_health':dict(feed) if feed else None}
                if account.get('transport') == 'app-feed':  # The Machine app's phones, each with Remove (phone_app.phones)
                    from machine.sources import phone_app, phone_calls
                    live, calls = phone_app.phones(db, account['id']), phone_calls.received(db, account['id'])
                    # its calls (phone_calls.py) on this same card, counted apart from its notifications
                    channel_health = {'transport':'app-feed', 'app':'The Machine', 'phones':[{k: p[k] for k in ('id', 'label', 'last_seen', 'access_off', 'declined', 'calls', 'away')}
                                                                                            for p in live],
                                      **({'phone_waiting': True} if phone_app.waiting(live) else {}), **({'calls': calls} if calls else {})}
            if account.get('transport') == 'extension':  # the extension's browsers, each with Remove (browser_history.browsers)
                from machine import browser_control
                from machine.sources import browser_history
                live = browser_history.browsers(db, account['id'])
                control = browser_control.status()  # Browse with (its words) and the other choice, on the browser whose Chrome is connected
                prefer = control['prefer']
                live = [{**b, 'browse': browser_control.BROWSE_WITH[prefer], 'other': next(p for p in browser_control.PREFER if p != prefer)}
                        if control['connected'] and b['id'] == control['device'] else b for b in live]
                channel_health = {'transport': 'extension', 'browsers': live, 'browser_prepare': browser_history.prepare_on(self.config),
                                  **({'browser_waiting': True} if browser_history.waiting(live) else {})}
            if account.get('service') == 'whatsapp' and not account.get('shared'):  # Read photos (machine/sources/whatsapp_images.py)
                channel_health = {'photos': whatsapp_images.view(db, account), 'history': whatsapp_history(account)}
            if account.get('service') == 'slack':
                from machine import reaction_send
                channels = state.get('channels', [])
                channel_health = {'conversations': len(channels),
                                  'conversations_collected': sum(bool(c.get('last_scan')) for c in channels),
                                  'deferred_threads': sum(bool(c.get('deferred_thread')) for c in channels),
                                  'conversation_errors': sum(bool(c.get('error')) for c in channels),
                                  'first_import': slack_first_import_progress(state),
                                  **({'reconnect': i18n.t('Reconnect to add reactions.')} if reaction_send.slack_reconnect(account) else
                                     {'reconnect': i18n.t('Your workspace’s own emojis show as text.'), 'reconnect_label': i18n.t('Allow emojis'), 'reconnect_emoji': True}
                                     if slack_emoji.ask(account) else {})}
            if account.get('service') == 'salesflare':  # its round of accounts, what it set aside, Stop and Restart
                channel_health = {'salesflare': salesflare_progress(account, state)}
            if account.get('service') == 'salesforce':  # Update contact details: on or off, and what it updated last
                channel_health = {'crm_sync': crm_sync_health(account, state)}
            if account.get('service') == 'linkedin' and not account.get('shared') and (
                    feature_flags.on(self.config, 'linkedin_sequences') or feature_flags.linkedin_welcome_on(self.config)):
                channel_health = {'li_welcome': True, 'li_paused': linkedin_sequences.paused(db, account['id'], self.config)}  # the welcome's card (machine/people/linkedin_welcome.py), or its sequences while that flag is on
            if account.get('service') == 'linkedin' and feature_flags.on(self.config, 'linkedin_catch_up') and (off := linkedin_catch_up.stopped(db, account)):
                channel_health['catch_up_off'] = i18n.t('LinkedIn refused three times in a row, so job changes and birthdays are no longer read.') if off == 'refused' else i18n.t(
                    'LinkedIn asked to sign in or for a check, so job changes and birthdays aren’t read. Sign in to LinkedIn again.')
            if account.get('service') == 'leaddelta':  # no messages: the connections it lists, and the people they are (machine/people/leaddelta.py)
                from machine.people import leaddelta as leaddelta_people
                found = leaddelta_people.counts(db, account['id'])
                channel_health = {'figures': [[found['connections'], 'connections'], [found['people'], 'people you know']]}
            if account.get('service') == 'intercom':  # who a reply goes out as, after the owner's Send; none: it only reads
                channel_health = {'replies_as': (account.get('reply_admin_name') or 'you') if next_actions.intercom_replies_on(account) else ''}
            if account.get('service') == 'teams':  # what it can't read yet and why: admin, license or blocked (connectors/teams.py)
                missing = dict(state.get('missing') or {})
                channel_health = {'teams_missing': missing, **({'reconnect': i18n.t('Reconnect to send replies.')} if missing.get('replies') else {})}
            if account.get('service') == 'docs':  # Google or Microsoft, and whether an approved reply can be posted
                channel_health = docs_health(self.config, account, state)
            if account.get('service') in CALENDAR_SERVICES:  # its card counts events coming up, not mail (Next 7 days)
                # status is counted in SQL (a plain key, message_seal.ROUTING_KEYS). A row sealed before it was one shows
                # no status beside its sealed member until machine/store/plain_keys.py has been over it: those are read
                week = (account['id'], now(), (dt.datetime.fromisoformat(now()) + dt.timedelta(days=7)).isoformat())
                coming = 'FROM events WHERE account_id=? AND deleted=0 AND occurred_at>=? AND occurred_at<? AND '
                unseen = "json_extract(metadata,'$.status') IS NULL AND json_extract(metadata,'$.mc1_sealed') IS NOT NULL"
                channel_health = {'upcoming_7d': db.execute(
                    f"SELECT count(*) {coming} COALESCE(json_extract(metadata,'$.status'),'')!='cancelled' AND NOT ({unseen})", week).fetchone()[0] + sum(
                    (json.loads(m or '{}').get('status') or '') != 'cancelled' for (m,) in db.execute(f'SELECT metadata {coming} {unseen}', week))}
            # a source that pushes (The Machine app's phones): only the reads that brought something or failed, also
            # the empty ones a Machine from before kept every 15 seconds (commit_page empty_receipt). Gmail too, read every
            # minute: its last check is last_success
            pushed = (" AND NOT (status='success' AND signals=0)" if account.get('transport') in ('app-feed', 'extension')
                      or account.get('service') == 'gmail' else '')
            activity = [dict(r) for r in db.execute(f'SELECT at,status,signals,error,retry_at FROM sync_activity WHERE account_id=?{pushed} ORDER BY at DESC,rowid DESC LIMIT 12',(account['id'],))]
            last_failure = db.execute("SELECT at,error FROM sync_activity WHERE account_id=? AND status='failed' ORDER BY at DESC,rowid DESC LIMIT 1",(account['id'],)).fetchone()
            failures_24h = db.execute("SELECT count(*) FROM sync_activity WHERE account_id=? AND status='failed' AND at>=?",(account['id'],cutoff)).fetchone()[0]
            out.append({'sync_activity':activity,'last_failure':dict(last_failure) if last_failure else None,
                        'failures_24h':failures_24h,'id': account['id'], 'email': account.get('email', ''), 'boundary': account['boundary'],
                        'boundary_by': account.get('boundary_by'),
                        **({'both': True} if account.get('service') in task_sync.SERVICES else {}),  # Work and Personal alike
                        'service': account.get('service', 'gmail'),
                        **({'last': True} if groups.last(account.get('service', 'gmail')) else {}),  # a catch-all: after the others
                        'group': source_group(account.get('service', 'gmail')),  # its + Add group, which picks its tab
                        'poll_seconds':account.get('poll_seconds',300),
                        'read_window': read_window(account),
                        'display_name': names.account_name(account, accounts, UNNAMED.get(account.get('service'))),
                        # a Fleet share the owner also connected themselves rests (shared_connectors.covered_by)
                        'covered_by': covered_name(accounts, account),
                        **(dict(row) if row else {}), **dict(counts), **channel_health,
                        **({'error': None} if row and row['last_success'] and short_outage(row['error'], row['failures']) else {}),
                        **(silent_failure(db, account, row) or {}), 'backfill': history_store.progress(db, [account['id']]).get(account['id']),
                        'history_depth': history_store.card(self.config, account, chosen.get(account['id']))})
        return out
