"""What a connected AI reads beside the open lists (docs/ai-connections.md, "Settled promises and a person's record"):
promises that are settled, with how, and a person's or organization's kept summary and facts. No table of its own.

Nothing here widens what a connection sees. A promise, summary line or fact goes out only in the connection's area,
by the rule every other reader of it follows (ai_app.ai_promise_ok, the sides a summary line keeps, facts.area_facts).
On top of that, words that rest on a message held back from this connection (ai_experience.Rules.hidden: Only you,
sensitive, kept private, the owner's own life for Work only) stay out, also when that message is gone since
(knowledge.private_gone). Messages on adds only the ids of the messages behind something, which read_thread opens; their
text never goes out here. Text written from messages, or by an AI, goes inside <untrusted>; the owner's own as it is."""
from __future__ import annotations

import datetime as dt
import json

import ai_learnings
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
CLOSED = ('kept', 'dropped', 'answered')
OUTCOME = {'kept': 'kept', 'answered': 'kept', 'dropped': 'dropped'}  # as close_promise names them


def _ids(value):
    try:
        found = json.loads(value or '[]') if isinstance(value, str) else value or []
    except ValueError:
        return []
    return [int(i) for i in found if str(i).isdigit()]


def _messages(db, rules, ids):
    """(why this connection gets no words that rest on these messages, or None; the messages it may know of: kind and
    time, and with Messages on their id)."""
    ids = sorted(set(ids))
    rows = db.execute('SELECT id,kind,account_id,occurred_at,metadata,deleted FROM events WHERE id IN (SELECT value FROM json_each(?)) ORDER BY occurred_at',
                      (json.dumps(ids),)).fetchall() if ids else []
    if knowledge.private_gone(db, set(ids) - {r['id'] for r in rows}):
        return 'It is kept private.', []
    why = next((w for w in (rules.hidden(r, by_account=False) for r in rows) if w), None)
    return why, [] if why else [{**({'id': r['id']} if rules.messages and r['kind'] in rules.channels else {}), 'kind': r['kind'], 'at': r['occurred_at']}
                                for r in rows if not r['deleted']]


def _by(actor):
    actor = str(actor or '')
    return 'owner' if actor == decision_rows.OWNER else 'a connected AI' if actor.startswith(decision_rows.AI) else \
        'a teammate' if actor == decision_rows.TEAMMATE else 'The Machine'


def _closed_here(db, row):
    """How a promise closed on its own (promise_log): (when, who, in which words, the messages that showed it)."""
    log = db.execute(f"SELECT at,detail FROM promise_log WHERE promise_id=? AND kind IN ({','.join('?' * len(CLOSED))}) ORDER BY id DESC LIMIT 1",
                     (row['id'], *CLOSED)).fetchone()
    detail = str(log['detail'] or '') if log else ''
    how, _, ref = detail.partition(':')
    by = _by(decision_rows.OWNER if detail == 'dashboard' else detail)
    ids = [int(ref)] if how in ('check', 'refund') and ref.isdigit() else \
        [int(x['id']) for o in action_outcomes.of(db, 'promise', row['id']) for x in o['links'] if x['kind'] == 'event']
    return log['at'] if log else row['updated_at'], by, row['note'], ids


def _closed_on_todo(db, row, card):
    """The same for one that had become a to-do: how that to-do closed. An owner's or a teammate's words on a decision
    never go out (docs/ai-connections.md, Kept experience)."""
    full = db.execute('SELECT handled_hint,closed_decision_id FROM suggestions WHERE id=?', (card['id'],)).fetchone()
    d = db.execute('SELECT * FROM decisions WHERE id=?', (full['closed_decision_id'],)).fetchone()
    by = _by((d['actor'] or decision_rows.named(d['source'], d['id'])[0]) if d else None)
    try:
        hint = json.loads(full['handled_hint'] or 'null')
    except ValueError:
        hint = None
    hint = hint if isinstance(hint, dict) else {}
    proof = [o for o in action_outcomes.of(db, 'todo', card['id']) if d and str(o['id']).endswith(':' + str(d['id']))]
    ids = _ids(hint.get('event_ids')) + [int(x['id']) for o in proof for x in o['links'] if x['kind'] == 'event']
    words = hint.get('reason') or next((o['note'] for o in proof if o['note']), None)
    return d['created_at'] if d else row['updated_at'], by, words if by == 'The Machine' else None, ids


def settled(db, rules, visible, direction=None, event_ids=None, skip=(), days=SETTLED_DAYS):
    """Promises settled in the last days, the latest first: what list_promises gives, plus outcome, settled_at, who
    settled it and how, with the messages that showed it. visible: whether this connection sees a promise (its area).
    event_ids: only the promises on these messages (one record's), without skip (someone else's on the same message).
    A double folded into another promise, or one whose message is deleted, was never settled, so it isn't here."""
    since = (dt.datetime.fromisoformat(now()) - dt.timedelta(days=days)).isoformat()
    rows = db.execute(
        "SELECT p.*,e.occurred_at made_at FROM promises p JOIN events e ON e.id=p.event_id AND e.deleted=0 "
        f"WHERE ((p.status IN ({','.join('?' * len(CLOSED))}) AND p.updated_at>=?) OR (p.status='carded' AND EXISTS "
        f"(SELECT 1 FROM suggestions s WHERE s.id=p.suggestion_id AND s.status IN {todo_states.sql(todo_states.CLOSED)}))) "
        "AND NOT EXISTS (SELECT 1 FROM promise_log l WHERE l.promise_id=p.id AND l.kind='merged')"
        + ('' if event_ids is None else ' AND p.event_id IN (SELECT value FROM json_each(?))'),
        (*CLOSED, since, *(() if event_ids is None else (json.dumps(sorted(event_ids)),)))).fetchall()
    out = []
    for row in map(dict, rows):
        if (direction and row['direction'] != direction) or row['id'] in skip or not visible(row):
            continue
        outcome = OUTCOME.get(row['status'])
        if outcome:
            at, by, words, ids = _closed_here(db, row)
        else:
            card = promise_store.promise_card(db, row['suggestion_id'])
            if not card or card['status'] not in todo_states.CLOSED:
                continue  # merged into a to-do that is still open
            outcome = 'kept' if card['status'] == todo_states.COMPLETED else 'dropped'
            at, by, words, ids = _closed_on_todo(db, row, card)
        if at < since:
            continue
        item = {'id': row['id'], 'direction': row['direction'], 'together': bool(row['together']), 'who': promise_store.who_named(db, row['who']),
                'what': rules.text(row['what'], 'messages'), 'due': row['due'], 'made_at': row['made_at'], 'outcome': outcome, 'settled_at': at, 'settled_by': by}
        why, shown = _messages(db, rules, [*ids, row['event_id']])
        if why:
            item['withheld'] = why
        else:
            if words and by != 'owner':
                item['how'] = rules.text(words, 'ai' if by == 'a connected AI' else 'messages', 300)
            proof = _messages(db, rules, ids)[1]
            if proof:
                item['shown_by'] = proof
        out.append(item)
    return sorted(out, key=lambda p: (p['settled_at'], p['id']), reverse=True)


def _fact_messages(db, ids):
    """{fact id: the messages of the to-do it was told on}."""
    return {r['id']: _ids(r['event_ids']) for r in db.execute(
        'SELECT f.id,s.event_ids FROM facts f JOIN suggestions s ON s.id=f.suggestion_id WHERE f.id IN (SELECT value FROM json_each(?))', (json.dumps(list(ids)),))}


def summary(db, rules, node_id):
    """A person's kept summary (person_summary.py): its lines, each with who wrote it and the messages it rests on.
    Only the lines of this connection's area."""
    found = person_summary.area_lines(db, node_id, rules.area)
    out = []
    for line, sources in found:
        events = [s['id'] for s in sources if s['type'] == 'event']
        facts = [s['id'] for s in sources if s['type'] == 'fact']
        promises = [s['id'] for s in sources if s['type'] == 'promise']
        behind = [i for ids in _fact_messages(db, facts).values() for i in ids]
        behind += [r[0] for r in db.execute('SELECT event_id FROM promises WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(promises),))] if promises else []
        if _messages(db, rules, events + behind)[0]:
            continue
        own = any(s['type'] == 'owner' for s in sources)
        ai = any(s['type'] == 'ai' for s in sources) or bool(line.get('by'))
        shown = _messages(db, rules, events)[1]
        out.append({'text': rules.text(line['text'], None if own else 'ai' if ai else 'messages', 300),
                    'by': 'owner' if own else 'a connected AI' if ai else 'The Machine', **({'from': shown} if shown else {})})
    return out


def facts(db, rules, node_id, accounts):
    """The facts kept about one record, the newest first, as get_learnings gives a fact: (the first FACTS, how many)."""
    ids = person_summary.identifiers(db, node_id)
    marks = ','.join('?' * len(ids))
    rows = [dict(r) for r in db.execute(
        f"SELECT f.* FROM facts f WHERE f.removed_at IS NULL AND f.kind='fact' "
        f'AND EXISTS (SELECT 1 FROM fact_about a WHERE a.fact_id=f.id AND a.removed_at IS NULL AND a.node_id IN ({marks})) '
        f'AND NOT EXISTS (SELECT 1 FROM fact_about a WHERE a.fact_id=f.id AND a.removed_at IS NOT NULL AND a.node_id IN ({marks})) '
        'ORDER BY f.created_at DESC,f.id DESC', (*ids, *ids))]
    today = now()[:10]
    rows = fact_store.area_facts(db, fact_store.with_about(db, [f for f in rows if not fact_store.fact_expired(f, today)]), rules.area, accounts)
    behind = _fact_messages(db, [f['id'] for f in rows])
    rows = [f for f in rows if not _messages(db, rules, behind.get(f['id'], ()))[0]]
    return [{**ai_learnings.item({**f, 'origin': ai_learnings.origin(f)}, rules.text), 'said_at': f.get('confirmed_at') or f['created_at']}
            for f in rows[:FACTS]], len(rows)
