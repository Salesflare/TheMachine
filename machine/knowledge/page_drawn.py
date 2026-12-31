"""A page as it was last drawn, shown at once when it is opened (living_pages.first); the numbers are read again right after (living_pages.act, `read`) and change in place.

Kept in note_pages.drawn, sealed like the page itself: only the parts whose numbers come from elsewhere (boards, people, the calendar, a connected service). The
owner's own words, a page made with queries and the tables read from messages are in the page already. Nothing that is gone or hidden since is shown from here:
- every record, to-do, message and board in a part is looked up again before it is shown, by its id. One that isn't there any more leaves its whole part waiting;
- a part that names something without its id (WAITS) is never kept;
- another account, or someone deleted permanently since: nothing kept is used;
- what is deleted goes from here in the same transaction (gone, everyone), so its words don't stay in the database either."""
import datetime as dt
import hashlib
import json

import timeutil
from machine import forgotten_people, names
from machine.knowledge import note_pages
from machine.knowledge import page_figures as figures

LIVE = ('chart', 'numbers', 'table')
WAITS = ('own/promises', 'own/goals', 'own/routines')  # their words stand in a table without the id of what they are from
EVERY = 600  # seconds after which the same parts are kept again, for the time they are from


def live(block):
    """Whether a block's numbers are read when the page is shown (page_shape.view)."""
    return block['type'] in LIVE and not block.get('made') and 'columns' not in block


def ids(block):
    """The metrics and tables a block shows."""
    return [i for i in (block.get('metric'), block.get('table'), *(block.get('metrics') or ())) if i]


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]


def stamp(app, db):
    """What has to be the same for anything kept to be shown: the accounts, and who was deleted permanently."""
    return digest([sorted([a['id'], names.account_service(a), a.get('signals') is not False] for a in app.config['accounts']), forgotten_people.people_now(db)])


def links(value):
    """Every record ('project:3') and message (its number) a drawn part opens."""
    found = set()
    if isinstance(value, dict):
        found |= {value['to']} if value.get('to') else {value['event']} if value.get('event') else set()
        value = list(value.values())
    for v in value if isinstance(value, list) else ():
        found |= links(v)
    return found


def there(app, db, wanted):
    """Of these records and messages, the ones that are still there."""
    out, asked = set(), {'project': set(), 'card': set(), 'board': set()}
    nodes = set()
    for w in wanted:
        kind, _, number = str(w).partition(':')
        if kind in asked and number.isdigit():
            asked[kind].add(int(number))
        elif isinstance(w, str):
            nodes.add(w)
    listed = lambda values: json.dumps(sorted(values))  # noqa: E731
    out |= {f'project:{r[0]}' for r in db.execute('SELECT id FROM projects WHERE merged_into IS NULL AND id IN (SELECT value FROM json_each(?))', (listed(asked['project']),))}
    out |= {f'card:{r[0]}' for r in db.execute('SELECT id FROM suggestions WHERE id IN (SELECT value FROM json_each(?))', (listed(asked['card']),))}
    out |= {f'board:{r[0]}' for r in db.execute('SELECT id FROM boards WHERE id IN (SELECT value FROM json_each(?))', (listed(asked['board']),))}
    out |= {r[0] for r in db.execute('SELECT id FROM graph_nodes WHERE id IN (SELECT value FROM json_each(?))', (listed(nodes),))}
    messages = [w for w in wanted if type(w) is int]
    accounts = [a['id'] for a in app.config['accounts']]
    return out | {r['id'] for r in (app.store.events(accounts, event_ids=messages, search_db=db) if messages and accounts else ())}


def rests(block, drawn):
    """What a drawn part names and has to be there still, its boards too."""
    return links(drawn) | {'board:' + i.split('/')[1] for i in ids(block) if i.startswith('board/')}


def keeps(block, drawn):
    """Whether a part can be kept: nothing in it is named without its id, also not in an answer worked out from rows that aren't in it."""
    return not (any(i.startswith(WAITS) for i in ids(block)) or block.get('by') == 'organization' or drawn.get('answers') and drawn.get('more'))


def of(page, block):
    return digest([{k: v for k, v in block.items() if k != 'key'}, block.get('days') or page['days']])


def keep(app, node, page, out, mark):
    """The page as it was just drawn (page_shape.view). mark: stamp() from before it was read, so nothing deleted meanwhile is kept."""
    drawn = {b['key']: b for b in out['blocks']}
    parts = {b['key']: dict(of=of(page, b), block=drawn[b['key']]) for b in page['blocks'] if live(b) and b['key'] in drawn and keeps(b, drawn[b['key']])}
    head = {k: out[k] for k in ('services', 'boards', 'lost', 'gone', 'timed')}
    new = json.dumps(dict(at=timeutil.now(), mark=mark, head=head, parts=parts)) if parts else None
    with app.store.connect() as db:
        row = note_pages.drawn(db, note_pages.parse_id(node))
        was = loaded(row)
        if row is None or not (new or was) or new and same(was, json.loads(new)):
            return
        db.execute('BEGIN IMMEDIATE')
        if new:
            named = {w for b in page['blocks'] if b['key'] in parts for w in rests(b, drawn[b['key']])}
            if stamp(app, db) != mark or named - there(app, db, named):
                return  # deleted while it was read: the next time it is drawn
        note_pages.save_drawn(db, row['id'], new)


def same(was, new):
    """Whether this is kept already, from just now."""
    recent = was and dt.datetime.fromisoformat(new['at']) - dt.datetime.fromisoformat(was['at']) < dt.timedelta(seconds=EVERY)
    return bool(recent) and dict(was, at='') == dict(new, at='')


def loaded(row):
    try:
        found = json.loads(row['drawn'] or 'null') if row else None
    except ValueError:
        return None
    return found if isinstance(found, dict) and {'at', 'mark', 'head', 'parts'} <= set(found) else None


def last(app, db, page):
    """(when, what stands above the page, {key: the part as it was drawn}) of the parts that are still right to show; None when nothing is kept."""
    kept = loaded(note_pages.drawn(db, note_pages.parse_id(page['id'])))
    if not kept or kept['mark'] != stamp(app, db):
        return None
    parts = {b['key']: (b, kept['parts'][b['key']]['block']) for b in page['blocks'] if b['key'] in kept['parts'] and live(b) and kept['parts'][b['key']]['of'] == of(page, b)}
    named = {key: rests(*part) for key, part in parts.items()}
    still = there(app, db, set().union(*named.values())) if named else set()
    return kept['at'], kept['head'], {key: drawn for key, (_, drawn) in parts.items() if named[key] <= still}


def gone(db, kind, values):
    """What is deleted goes from what is kept, in the caller's transaction (deletion_reach.gone)."""
    if kind == 'account':
        return everyone(db)
    lost = {str(v) for v in values}
    for row in note_pages.all_drawn(db):
        kept = loaded(row)
        if not kept or kind == 'message' and reference(db, kept, lost) or {str(w) for w in links(kept['parts'])} & (lost | {f'card:{v}' for v in lost} if kind == 'todo' else lost):
            note_pages.save_drawn(db, row['id'], None)
    return None


def sweep(app, db):
    """On the routine clock: what names something that went whichever way, on a page nobody opened since."""
    for row in note_pages.all_drawn(db):
        named = links((loaded(row) or {}).get('parts') or {})
        if named - there(app, db, named):
            note_pages.save_drawn(db, row['id'], None)


def reference(db, kept, lost):
    """Whether a connected service's numbers are kept and one of these messages may be such numbers: by then the message can be gone, and then nothing says it wasn't."""
    if not any(s['service'] in figures.SERVICES for s in kept['head']['services']):
        return False
    known = {str(r['id']): r['kind'] for r in db.execute('SELECT id,kind FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps([int(v) for v in lost if v.isdigit()]),))}
    return any(known.get(v) in figures.SUMMARY or v not in known for v in lost)


def everyone(db):
    """Nothing is kept any more: someone was deleted permanently, or what a connection brought in."""
    for row in note_pages.all_drawn(db):
        note_pages.save_drawn(db, row['id'], None)
