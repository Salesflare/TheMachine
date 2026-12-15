"""What a connected AI reads beside the open lists (docs/ai-connections.md, "Settled promises and a person's record"):
promises that are settled, with how, and a person's or organization's kept summary and facts. No table of its own.

Nothing here widens what a connection sees. A promise, summary line or fact goes out only in the connection's area,
by the rule every other reader of it follows (ai_app.ai_promise_ok, the sides a summary line keeps, facts.area_facts),
and then only when what it rests on may:
- a settled promise says who, what and due only when its own message isn't held back (_held, as a to-do's sources);
- words written from messages (why it is settled, a summary line, a note from the owner's own messages) go out only with
  Messages on, and only when every message they rest on is there and this connection may read it (_evidence);
- nothing kept about a record marked Keep private, or on an Only you project, goes out (_private).
With Messages off that leaves who settled a promise and when, and what the owner wrote in the Graph. Messages on also
adds the ids of the messages behind something, which read_thread opens; their text never goes out here. Text written
from messages, or by an AI, goes inside <untrusted>; the owner's own as it is."""
from __future__ import annotations

import datetime as dt
import json

import ai_learnings
import doc_links
import graph
import history_untie
import knowledge
import person_summary
from machine import todo_states
from machine.store import action_outcomes, decision_rows
from machine.store import facts as fact_store
from machine.store import promises as promise_store
from timeutil import now

SETTLED_DAYS = 30  # how far back settled promises go
PERSON_SETTLED = 5  # of those, on one record
FACTS = 20  # of one record, the newest
SHOWN = 5  # messages named behind one thing
CLOSED = ('kept', 'dropped', 'answered')
OUTCOME = {'kept': 'kept', 'answered': 'kept', 'dropped': 'dropped'}  # as close_promise names them
HISTORY = 'history:'  # facts.source and decision_id of a note from the owner's own messages (facts.history_fact)


def _ids(value):
    try:
        found = json.loads(value or '[]') if isinstance(value, str) else value or []
    except ValueError:
        return []
    return [int(i) for i in found if str(i).isdigit()]


def _messages(db, ids):
    return db.execute('SELECT id,kind,account_id,occurred_at,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?)) ORDER BY occurred_at',
                      (json.dumps(sorted(ids)),)).fetchall() if ids else []


def _held(db, rules, ids):
    """Why nothing that came with these messages goes out, judged by meaning as a to-do's sources are, or None. One
    kept private stays so when it is gone since."""
    if knowledge.private_gone(db, set(ids)):
        return 'It is kept private.'
    return next((why for why in (rules.hidden(r, by_account=False) for r in _messages(db, ids)) if why), None)


def _evidence(db, rules, ids):
    """The messages some words were written from, as this connection may know them (kind, time and, with Messages on,
    the id), or None when it may not read every one of them: one held back, on another account, or gone; or there is
    none to check."""
    ids = set(ids)
    rows = _messages(db, ids)
    if not ids or len(rows) < len(ids) or _held(db, rules, ids) or any(rules.hidden(r) for r in rows):
        return None
    return [{**({'id': r['id']} if rules.messages and r['kind'] in rules.channels else {}), 'kind': r['kind'], 'at': r['occurred_at']} for r in rows]


def _private(db):
    """The records nothing is told about: kept private by the owner, and projects the team doesn't see, as a result for
    a connected AI has it (result_search._ai_gate)."""
    kept = db.execute("SELECT 1 FROM sqlite_master WHERE name='share_private'").fetchone()
    return {'project:' + str(i) for i in graph.hidden_project_ids(db)} | ({r[0] for r in db.execute('SELECT node_id FROM share_private')} if kept else set())


def _by(actor):
    actor = str(actor or '')
    return 'owner' if actor == decision_rows.OWNER else 'a connected AI' if actor.startswith(decision_rows.AI) else \
        'a teammate' if actor == decision_rows.TEAMMATE else 'The Machine'


def _proof(outcome):
    return [int(x['id']) for x in outcome['links'] if x['kind'] == 'event']


def _closed_here(db, row):
    """How a promise closed on its own (promise_log): (when, who, why(): its words and the messages that showed it)."""
    log = db.execute(f"SELECT at,detail FROM promise_log WHERE promise_id=? AND kind IN ({','.join('?' * len(CLOSED))}) ORDER BY id DESC LIMIT 1",
                     (row['id'], *CLOSED)).fetchone()
    detail = str(log['detail'] or '') if log else ''

    def why():
        how, _, ref = detail.partition(':')
        if how in ('check', 'refund') and ref.isdigit():
            return row['note'], [int(ref)]
        # an outcome of this close only: one kept earlier, then reopened, proves nothing about this one
        return row['note'], [i for o in action_outcomes.of(db, 'promise', row['id']) if log and o['at'] == log['at'] for i in _proof(o)]
    return log['at'] if log else row['updated_at'], _by(decision_rows.OWNER if detail == 'dashboard' else detail), why


def _closed_on_todo(db, row, card):
    """The same for one that had become a to-do: how that to-do closed."""
    d = db.execute('SELECT d.* FROM decisions d JOIN suggestions s ON s.closed_decision_id=d.id WHERE s.id=?', (card['id'],)).fetchone()

    def why():
        try:
            hint = json.loads(card['handled_hint'] or 'null')
        except ValueError:
            hint = None
        if isinstance(hint, dict) and hint.get('reason'):
            return hint['reason'], _ids(hint.get('event_ids'))
        return next(((o['note'], _proof(o)) for o in action_outcomes.of(db, 'todo', card['id'])
                     if d and o['note'] and str(o['id']).endswith(':' + str(d['id']))), (None, []))
    return d['created_at'] if d else row['updated_at'], _by((d['actor'] or decision_rows.named(d['source'], d['id'])[0]) if d else None), why


def settled(db, rules, visible, direction=None, event_ids=None, skip=(), days=SETTLED_DAYS, limit=PERSON_SETTLED, offset=0):
    """(promises settled in the last days, the latest first, this page of them; how many there are): what list_promises
    gives, plus outcome, settled_at, who settled it and, with Messages on, how. visible: whether this connection sees a
    promise (its area). event_ids: only the promises on these messages (one record's), without skip (someone else's on
    the same message). A double folded into another promise, or one whose message is deleted, was never settled, so it
    isn't here."""
    since = (dt.datetime.fromisoformat(now()) - dt.timedelta(days=days)).isoformat()
    rows = db.execute(
        "SELECT p.*,e.occurred_at made_at FROM promises p JOIN events e ON e.id=p.event_id AND e.deleted=0 "
        f"WHERE ((p.status IN ({','.join('?' * len(CLOSED))}) AND p.updated_at>=?) OR (p.status='carded' AND EXISTS "
        f"(SELECT 1 FROM suggestions s WHERE s.id=p.suggestion_id AND s.status IN {todo_states.sql(todo_states.CLOSED)} "
        "AND (coalesce((SELECT d.created_at FROM decisions d WHERE d.id=s.closed_decision_id),p.updated_at)>=? "
        "OR EXISTS (SELECT 1 FROM decisions m WHERE m.suggestion_id=s.id AND m.choice='merge'))))) "  # merged: the other to-do says when
        "AND NOT EXISTS (SELECT 1 FROM promise_log l WHERE l.promise_id=p.id AND l.kind='merged')"
        + ('' if event_ids is None else ' AND p.event_id IN (SELECT value FROM json_each(?))'),
        (*CLOSED, since, since, *(() if event_ids is None else (json.dumps(sorted(event_ids)),)))).fetchall()
    found = []
    for row in map(dict, rows):
        if (direction and row['direction'] != direction) or row['id'] in skip or not visible(row):
            continue
        outcome = OUTCOME.get(row['status'])
        if outcome:
            at, by, why = _closed_here(db, row)
        else:
            card = promise_store.promise_card(db, row['suggestion_id'])
            if not card or card['status'] not in todo_states.CLOSED:
                continue  # merged into a to-do that is still open
            outcome = 'kept' if card['status'] == todo_states.COMPLETED else 'dropped'
            at, by, why = _closed_on_todo(db, row, card)
        if at >= since:
            found.append((at, row['id'], row, {'id': row['id'], 'direction': row['direction'], 'outcome': outcome, 'settled_at': at, 'settled_by': by}, why))
    found.sort(key=lambda p: p[:2], reverse=True)
    return [_settled(db, rules, row, item, why) for _, _, row, item, why in found[offset:offset + limit]], len(found)


def _settled(db, rules, row, item, why):
    """One settled promise. An owner's or a teammate's words on a decision never go out (docs/ai-connections.md, Kept
    experience)."""
    held = _held(db, rules, [row['event_id']])
    if held:
        return {**item, 'withheld': held}
    item.update(together=bool(row['together']), who=promise_store.who_named(db, row['who']), what=rules.text(row['what'], 'messages'),
                due=row['due'], made_at=row['made_at'])
    if rules.messages and item['settled_by'] == 'The Machine':
        words, ids = why()
        shown = _evidence(db, rules, ids)
        if words and shown:
            item.update(how=rules.text(words, 'messages', 300), shown_by=shown[:SHOWN])
    return item


def _facts(db, rules, node_id, accounts):
    """The facts kept about a record that this connection may have, the newest first, each with its origin."""
    ids, private = person_summary.identifiers(db, node_id), _private(db)
    if private & set(ids):
        return []
    marks = ','.join('?' * len(ids))
    rows = [dict(r) for r in db.execute(
        f"SELECT f.* FROM facts f WHERE f.removed_at IS NULL AND f.kind='fact' "
        f'AND EXISTS (SELECT 1 FROM fact_about a WHERE a.fact_id=f.id AND a.removed_at IS NULL AND a.node_id IN ({marks})) '
        f'AND NOT EXISTS (SELECT 1 FROM fact_about a WHERE a.fact_id=f.id AND a.removed_at IS NOT NULL AND a.node_id IN ({marks})) '
        'ORDER BY f.created_at DESC,f.id DESC', (*ids, *ids))]
    today = now()[:10]
    rows = fact_store.area_facts(db, fact_store.with_about(db, [f for f in rows if not fact_store.fact_expired(f, today)]), rules.area, accounts)
    checked = history_untie.checked(db)
    return [f for f in rows if not private & set(f.get('about') or ()) and _fact_ok(db, rules, f, private, checked)]


def _fact_ok(db, rules, f, private, checked):
    """Whether this connection may have a fact, by where it came from. Sets its origin: a note from the owner's own
    messages is The Machine's reading of them, unless the owner kept it."""
    f['origin'] = ai_learnings.origin(f)
    key = str(f['decision_id'] or '')
    if key.startswith(HISTORY) or str(f['source'] or '').startswith(HISTORY):
        f['origin'] = f['origin'] or (None if f['kept_at'] else 'messages')
        return rules.messages and checked(f) and bool(_evidence(db, rules, _ids([key.rpartition(':')[2]])))
    if f['origin'] and not rules.messages:
        return False
    todo = db.execute('SELECT * FROM suggestions WHERE id=?', (f['suggestion_id'],)).fetchone() if f['suggestion_id'] else None
    return not todo or not (_held(db, rules, _ids(todo['event_ids'])) or private & set(doc_links.todo_records(db, todo)))


def record(db, rules, node_id, accounts, person=True):
    """What is kept about one record: (a person's summary (person_summary.py), each line with who wrote it and the
    messages it rests on; its facts, as get_learnings gives a fact; how many facts there are). A line goes out only when
    every fact it cites is still this record's and may go out itself."""
    facts = _facts(db, rules, node_id, accounts)
    lines = _summary(db, rules, node_id, {f['id'] for f in facts}) if person and not _private(db) & set(person_summary.identifiers(db, node_id)) else []
    return lines, [{**ai_learnings.item(f, rules.text), 'said_at': f.get('confirmed_at') or f['created_at']} for f in facts[:FACTS]], len(facts)


def _summary(db, rules, node_id, facts):
    out = []
    for line, sources in person_summary.area_lines(db, node_id, rules.area):
        of = lambda kind: [s['id'] for s in sources if s['type'] == kind]  # noqa: B023, E731 (used in this turn only)
        own = bool(sources) and all(s['type'] == 'owner' for s in sources)
        events, promises = of('event'), of('promise')
        if (not own and not rules.messages) or set(of('fact')) - facts:
            continue
        behind = events + [r[0] for r in db.execute('SELECT event_id FROM promises WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(promises),))]
        if behind and not _evidence(db, rules, behind):
            continue
        ai = any(s['type'] == 'ai' for s in sources) or bool(line.get('by'))
        shown = (_evidence(db, rules, events) or [])[:SHOWN]
        out.append({'text': rules.text(line['text'], None if own else 'ai' if ai else 'messages', 300),
                    'by': 'owner' if own else 'a connected AI' if ai else 'The Machine', **({'from': shown} if shown else {})})
    return out
