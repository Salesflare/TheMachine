"""Two facts about one person that contradict each other, as the sorting pass read them (machine/people/fact_sort.py). The page shows the
owner's own or the newest, with the other under it until one press settles it (settle); no prompt gets the other
meanwhile (hidden). Kept as pairs of ids in learning_state: {'open': [[shown, other]], 'settled': [[id, id]]}, so a
pair the owner said are both right is not asked again."""
import json
import re
import sqlite3

from machine.learning import loop as learning_loop
from machine.owner_error import OwnerError
from timeutil import local_day_text

KEY = 'facts_differ'


def _state(db):
    try:
        row = db.execute('SELECT value FROM learning_state WHERE key=?', (KEY,)).fetchone()
    except sqlite3.OperationalError:
        row = None  # a store that never learned
    return json.loads(row[0]) if row else {'open': [], 'settled': []}


def _current(db, state):
    """The open pairs of which both facts are still there."""
    ids = json.dumps([i for pair in state['open'] for i in pair])
    there = {r[0] for r in db.execute('SELECT id FROM facts WHERE removed_at IS NULL AND id IN (SELECT value FROM json_each(?))', (ids,))} if state['open'] else set()
    return [pair for pair in state['open'] if there.issuperset(pair)]


def pairs(db):
    """{the other fact's id: the shown one's}."""
    return {other: shown for shown, other in _current(db, _state(db))}


def add(db, found):
    """Keep these pairs ([shown, other]), but none the owner settled. The ones kept."""
    state = _state(db)
    state['open'] = _current(db, state)
    seen = {frozenset(p) for p in state['open'] + state['settled']}
    new = [list(p) for p in found if frozenset(p) not in seen]
    if new:
        state['open'] += new
        learning_loop.state_set(db, KEY, json.dumps(state))
    return new


def drop(db, found):
    """Undo of add."""
    state = _state(db)
    state['open'] = [p for p in state['open'] if p not in found]
    learning_loop.state_set(db, KEY, json.dumps(state))


def settle(db, shown, other, keep):
    """The owner's press on a pair. keep: 'shown', 'other' or 'both'. The one that isn't right is set aside behind the one that
    is, which is the owner's own from now on (kept_at); Undo is under Learning, Changes."""
    from machine.store.facts import own_fact, same_into  # it imports this module's callers
    state, pair = _state(db), [int(shown), int(other)]
    if pair not in _current(db, state) or keep not in ('shown', 'other', 'both'):
        raise OwnerError('That changed since. Reload the page.')
    state['open'].remove(pair)
    state['settled'].append(pair)
    learning_loop.state_set(db, KEY, json.dumps(state))
    if keep != 'both':
        kept, gone = pair if keep == 'shown' else pair[::-1]
        before = db.execute('SELECT confirmed_at FROM facts WHERE id=?', (kept,)).fetchone()[0]
        same_into(db, kept, [gone])
        own_fact(db, kept)
        learning_loop.record(db, KEY, 'joined', json.dumps([{'into': kept, 'ids': [gone], 'confirmed_at': before, 'said': before}]), None, '1', '')
    return {'settled': True}


def edited_on(db, facts):
    """Each of these facts the owner rewrote says the day they last did ('edited_on', their own day), from what every edit keeps first (change_log)."""
    facts = list(facts)
    if not db.execute("SELECT 1 FROM sqlite_master WHERE name='changes'").fetchone():  # a bare graph
        return facts
    at = dict(db.execute("SELECT node_id,max(at) FROM changes WHERE node_id IN (SELECT value FROM json_each(?)) AND tbl='facts' AND field='text' AND actor='owner' GROUP BY node_id",
                         (json.dumps([f"fact:{f['id']}" for f in facts]),)).fetchall())
    return [{**f, 'edited_on': local_day_text(at[key])} if (key := f"fact:{f['id']}") in at else f for f in facts]


def said_in(row):
    """Where a fact read in the owner's own message comes from (decision_id 'history:<day>:<event id>'): that message and its day."""
    m = re.fullmatch(r'history:(\d{4}-\d\d-\d\d):(\d+)', str(row['decision_id'] or ''))
    return {'said_on': m[1], 'event_id': int(m[2])} if m else {}


def all_sources(db, known):
    """also: the other sources of a fact that says what facts set aside behind it said ('same:<id>')."""
    by = {f['id']: f for f in known}
    try:
        for r in db.execute("WITH RECURSIVE behind(id,into_id) AS (SELECT f.id,j.value FROM json_each(?) j JOIN facts f ON f.merged_into='same:'||j.value UNION "
                            "SELECT f.id,b.into_id FROM behind b JOIN facts f ON f.merged_into='same:'||b.id) "
                            'SELECT f.source,f.quote,f.decision_id,b.into_id FROM behind b JOIN facts f ON f.id=b.id ORDER BY f.id DESC', (json.dumps(list(by)),)):
            shown = by[r['into_id']]
            if (r['quote'] or r['source']) and (r['quote'], r['source']) != (shown.get('quote'), shown.get('source')):
                shown.setdefault('also', []).append({**{k: r[k] for k in ('source', 'quote') if r[k]}, **said_in(r)})
    except sqlite3.OperationalError:
        pass  # a store from before facts had a source
