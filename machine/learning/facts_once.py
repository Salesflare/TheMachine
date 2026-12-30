"""One time: facts saved more than once from the same words of the owner's are one (docs/intelligence.md, Notes from your
own messages).

machine/learning/history_notes.py now knows words it kept a note from already (said_again). Before, a sentence the owner
sent to several people, or that a later pass read again, gave a note each time, in slightly other words. This joins those:
current notes from the owner's messages with the same quote, for the same people and area, that say the same. The oldest
stays, or the one the owner kept; the rest are set aside as 'same:<its id>', never deleted, and it holds from the day the
newest was said. Plain code, no model. One entry under Learning, Changes puts them all back."""
from __future__ import annotations

import json
import re

from machine.learning import history_notes
from machine.learning import loop as learning_loop
from machine.store.facts import said_again_at, same_back, same_into

DONE = 'facts_joined'  # learning_state: the pass ran


def run(db):
    """Once, in one transaction with its mark (learning_loop.run_once)."""
    learning_loop.ensure(db)
    if db.execute('SELECT 1 FROM learning_state WHERE key=?', (DONE,)).fetchone():
        return None
    db.execute('BEGIN IMMEDIATE')
    return learning_loop.run_once(db, DONE, join)


def join(db):
    """Joins what is there more than once now: [{'into', 'ids', 'confirmed_at': before, 'said': now}], each a kept fact."""
    rows = [dict(r) for r in db.execute("SELECT id,text,kind,side,scope,quote,decision_id,created_at,confirmed_at,kept_at FROM facts WHERE removed_at IS NULL "
                                        "AND source LIKE 'history:%' AND only_you IS NULL AND coalesce(quote,'')!='' ORDER BY kept_at IS NULL,created_at,id")]
    about = {}
    for fact_id, node in db.execute('SELECT fact_id,node_id FROM fact_about WHERE removed_at IS NULL'):
        about.setdefault(fact_id, set()).add(node)
    kept, joined = {}, {}
    for f in rows:
        same = kept.setdefault((f['kind'], f['side'], f['scope'], ' '.join(re.findall(r'[^\W_]+', f['quote'].casefold()))), [])
        first = next((k for k in same if not f['kept_at'] and about.get(f['id'], set()) <= about.get(k['id'], set()) and history_notes.said_again(k, f)), None)
        if first:
            joined.setdefault(first['id'], (first, []))[1].append(f)
        else:
            same.append(f)
    out = []
    for first, doubles in joined.values():
        for f in history_notes.source_times(db, doubles):
            event = re.match(r'history:[\d-]+:(\d+)$', str(f['decision_id'] or ''))
            if event and f.get('source_at'):
                history_notes.say_again(db, history_notes.source_times(db, [first])[0], int(event.group(1)), f['source_at'])
        said = max(learning_loop.said_at(f) for f in [first, *doubles])
        said_again_at(db, first['id'], said)
        same_into(db, first['id'], [f['id'] for f in doubles])
        out.append({'into': first['id'], 'ids': [f['id'] for f in doubles], 'confirmed_at': first['confirmed_at'], 'said': said})
    if out:
        learning_loop.record(db, DONE, 'joined', json.dumps(out), None, str(sum(len(j['ids']) for j in out)), '')
    return out


def undo(db, joined):
    """Learning, Changes, Undo: the facts it set aside are current again, where they are still as it left them."""
    for j in joined:
        same_back(db, j['into'], j['ids'], j['said'], j['confirmed_at'])
