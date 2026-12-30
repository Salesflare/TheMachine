"""A preparation's optional explanation. Store a source pointer and excerpt range, never another copy of the words."""
import hashlib
import json
import sqlite3
import unicodedata

from machine.people import fact_links
from machine.people import follow_ups
from machine.graph import core as graph
from machine.runs import preparation_state
from machine.store import events, facts, row_sides
from machine.text import unquoted

CHOICES = ('short', 'timing', 'channel', 'omit', 'format', 'recipient', 'order')
MAX_QUOTE = 100
MAX_FACTS = 80  # at most the place for an excerpt in this run's two bounded facts_for blocks

PROMPT = """
- Before saving with prepare, check: did something you learned earlier make you choose one plausible option over another, and is that reason missing from the to-do's request? If yes, and the result actually makes that choice, put the reason in the separate prepare argument explanation:{choice:"timing",quote:"<exact words>",event_id:<id>}, not in body, reply or the draft. Copy 12-100 characters verbatim from the earlier message and give its event_id; for a learned rule or fact instead, quote it and omit event_id. Use choice short, timing, channel, omit, format, recipient or order. For example, if asked to pick between two places and an earlier note says one has no elevator, cite that note only if you chose the accessible place for that reason. Usually leave explanation out: what was requested, standard practice, a guess, and private evidence never qualify."""


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=True, sort_keys=True).encode()).hexdigest()


def plain(text):
    return ' '.join((text or '').split())


def _source(db, config, area, kind, row_id, check, quote=''):
    accounts = config.get('accounts') or []

    def message(event_id):
        row = db.execute('SELECT * FROM events WHERE id=? AND deleted=0', (event_id,)).fetchone()
        if (row and row_sides.account_side(accounts, row['account_id']) == area
                and row['side'] in (None, area) and not check(row)):
            return row
        return None

    if kind == 'message':
        row = message(row_id)
        if row and row['kind'] in follow_ups.READ_CHANNELS:
            return plain(unquoted(row['body'])), row['version']
        return None
    f = db.execute('SELECT * FROM facts WHERE id=? AND kind=? AND removed_at IS NULL AND merged_into IS NULL',
                   (row_id, 'draft' if kind == 'rule' else 'fact')).fetchone()
    if not f or f['only_you'] or quote not in plain(f['text']) or facts.fact_expired(dict(f)) or f['written_side'] not in (None, area):
        return None
    about = [r[0] for r in db.execute('SELECT node_id FROM fact_about WHERE fact_id=? AND removed_at IS NULL', (row_id,))]
    told = row_sides.fact_side(db, f, accounts)
    who = fact_links.records(db, about)
    if (told not in (None, area) or any(p['side'] not in (None, area) for p in who.values())
            or not facts.in_area({**f, 'about': about}, area, who, told)):
        return None
    if any(not graph.visible_to_team(db, node) for node in about):
        return None
    # Resolve the provenance we can check. Untagged imports, chat memory and traces that cannot be placed stay out.
    decision = f['decision_id'] or ''
    if f['suggestion_id']:
        original = db.execute('SELECT event_ids FROM suggestions WHERE id=?', (f['suggestion_id'],)).fetchone()
        if not original or told != area:
            return None
        ids = json.loads(original['event_ids'] or '[]')
        if len(ids) > preparation_state.MAX_SOURCE_EVENTS or not all(message(i) for i in ids):
            return None
    elif decision.startswith('history:') and decision.rsplit(':', 1)[-1].isdigit():
        if not message(int(decision.rsplit(':', 1)[-1])):
            return None
    elif decision == 'owner:graph':
        if not about or any(n not in who or who[n]['side'] != area for n in about):
            return None
    else:
        return None
    return plain(f['text']), [f['confirmed_at'], f['created_at']]


def save(db, config, suggestion_id, job_id, given, body, action):
    """Best effort inside the result save. A bad or unauthorized citation never holds up the preparation."""
    if not job_id or not isinstance(given, dict) or given.get('choice') not in CHOICES:
        return
    quote = given.get('quote')
    if not isinstance(quote, str) or not 12 <= len(quote) <= MAX_QUOTE:
        return
    quote = plain(quote)
    if len(quote) < 12 or any(unicodedata.category(c) in ('Cc', 'Cf') for c in quote):
        return
    try:
        area = row_sides.todo_side(db, suggestion_id, config.get('accounts') or [])
        check = events.message_check(db, config, area, few=True)
        event_id = given.get('event_id')
        if event_id is not None:
            reads = preparation_state.input_evidence(db, job_id, suggestion_id)
            if type(event_id) is not int or not reads or event_id not in json.loads(reads):
                return
            refs = [('message', event_id)]
        else:
            refs = [(r[0], int(r[1])) for r in db.execute("SELECT DISTINCT kind,row_id FROM memory_use WHERE run_id=? "
                    "AND suggestion_id=? AND purpose='preparation' AND kind IN ('fact','rule') LIMIT ?",
                    (job_id, suggestion_id, MAX_FACTS + 1))]
            if len(refs) > MAX_FACTS:
                return
        found = []
        for kind, row_id in refs:
            source = _source(db, config, area, kind, row_id, check, quote)
            if source and (start := source[0].find(quote)) >= 0:
                found.append((kind, row_id, start, digest(source)))
        if len(found) == 1:
            kind, row_id, start, version = found[0]
            preparation_state.note_explanation(db, job_id, suggestion_id,
                [given['choice'], kind, row_id, start, len(quote), version, area, digest([body, json.loads(action or 'null')])])
    except (sqlite3.Error, ValueError, TypeError, OverflowError):
        return  # optional; when anything about the provenance cannot be checked, show nothing


def attach(store, cards):
    """Owner dashboard only. Recheck today's visibility and the exact saved result, outside cached status."""
    ready = {c['id']: c for c in cards if c.get('status') == 'prepared' and c.get('preparation_status') == 'done'}
    if not ready:
        return
    with store.connect() as db:
        found = db.execute("SELECT p.suggestion_id,r.explanation,s.account_ids,s.area,s.body,s.next_action FROM preparations p "
                           "JOIN preparation_runs r ON r.job_id=p.job_id JOIN suggestions s ON s.id=p.suggestion_id "
                           "WHERE p.status='done' AND s.status='prepared' AND r.explanation IS NOT NULL "
                           "AND p.suggestion_id IN (SELECT value FROM json_each(?))", (json.dumps(list(ready)),))
        checks = {}
        for row in found:
            try:
                choice, kind, row_id, start, length, version, saved_area, result = json.loads(row['explanation'])
                area = facts.suggestion_scope(row['account_ids'], store.config.get('accounts') or [], row['area'])
                card = ready[row['suggestion_id']]
                action = json.loads(row['next_action'] or 'null')
                shown = card.get('next_action')
                if isinstance(shown, str):
                    shown = json.loads(shown)
                if area != saved_area or digest([row['body'], action]) != result or card.get('body') != row['body'] or shown != action:
                    continue
                if area not in checks:
                    checks[area] = events.message_check(db, store.config, area, few=True)  # on every status poll: never every conversation
                source = _source(db, store.config, area, kind, row_id, checks[area])
                if source and digest(source) == version:
                    card['explanation'] = {'choice': choice, 'kind': kind, 'id': row_id, 'quote': source[0][start:start + length]}
            except (sqlite3.Error, ValueError, TypeError, OverflowError):
                continue
