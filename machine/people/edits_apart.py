"""What the owner wrote on two people's pages (person_edits, crm_values), when a merge of the two is taken back.

While two people are one, a save on their page moves the field to the one id the page has (graph.person_edit), so after
"Not the same" the other one would have lost it, and their number would be on the wrong person. `apart` gives it back
from what each save replaced (machine/change_log.py). What the owner took off or corrected on the joined page stays so.

`give_back_once` is for merges from before joined pages showed the numbers and notes of both (graph.join_edits): the
page showed those of one, and saving it dropped the other's, which nobody had seen."""
import json

from machine import change_log
from machine.graph import core as graph
from machine.learning import loop as learning_loop
from machine.sources import detail_rules

ONCE = 'edits_given_back'  # learning_state: the one-time pass ran
LISTS = ('phones', 'emails')


def _ids(ids):
    return json.dumps(sorted(ids))


def _rows(db, ids):
    return {r['identifier']: json.loads(r['fields'] or '{}') for r in
            db.execute('SELECT identifier,fields FROM person_edits WHERE identifier IN (SELECT value FROM json_each(?)) ORDER BY updated_at,identifier', (_ids(ids),))}


def _before(db, ids, since):
    """What each of these ids' edits were when the two became one: as the first save after it found them."""
    out = {r['identifier']: json.loads(r['fields'] or '{}') for r in
           db.execute('SELECT identifier,fields FROM person_edits WHERE identifier IN (SELECT value FROM json_each(?)) AND datetime(updated_at)<datetime(?)',
                      (_ids(ids), since))}
    for r in db.execute("SELECT node_id,old FROM changes WHERE node_id IN (SELECT value FROM json_each(?)) AND tbl='person_edits' "
                        'AND datetime(at)>=datetime(?) ORDER BY id DESC', (_ids(ids), since)):
        out[r['node_id']] = json.loads(r['old'] or '{}')  # the first one is read last
    return out


def _keys(field, edits, how):
    return {graph.contact_key(field, v) for v in (edits.get(field) or {}).get(how, ())}


def _without(field, values, keys):
    return [v for v in values if graph.contact_key(field, v) not in keys]


def _put(kept, field, added, removed):
    kept.pop(field, None)
    if added or removed:
        kept[field] = {'added': added, 'removed': removed}


def apart(db, sides, since, now):
    """sides: {id: the ids that person had at the merge}, for both. Called when the two are said not to be the same, before a
    build makes them two again."""
    here = next((r['id'] for r in (graph.resolve(db, i) for i in sides) if r), None)  # the record the page has been
    if not here:
        return
    everyone = [i for ids in sides.values() for i in ids]
    now_rows, was = _rows(db, {*everyone, here}), _before(db, {*everyone, here}, since)
    joined, page = graph.join_edits(now_rows.values()), now_rows.get(here, {})
    mine = was.get(here, {})
    wrong = {f: {v: day for v, day in said.items() if v not in ((mine.get('not_right') or {}).get(f) or {})}
             for f, said in (page.get('not_right') or {}).items()}
    changed = {}
    for side, ids in sides.items():
        if here in ids:
            continue
        for i in ids:
            old, kept = was.get(i, {}), dict(now_rows.get(i, {}))
            for field, value in old.items():
                if field in kept or field not in joined or field in ('not_right', *LISTS):
                    continue  # still there, or taken off on the joined page
                if not (isinstance(value, str) and detail_rules.not_right(field, value, wrong.get(field) or ())):
                    kept[field] = value
            for field in LISTS:
                if field in kept:
                    continue  # no save moved it
                there = _keys(field, joined, 'added')
                added = [v for v in (old.get(field) or {}).get('added', ()) if graph.contact_key(field, v) in there]
                own = {graph.contact_key(field, v) for v in graph.found_contacts([i])[field]}
                removed = [v for v in (joined.get(field) or {}).get('removed', ()) if graph.contact_key(field, v) in own | _keys(field, old, 'removed')]
                _put(kept, field, added, removed)
                on_page = (page.get(field) or {})
                gone = {graph.contact_key(field, v) for v in added} - _keys(field, mine, 'added')
                _put(page, field, _without(field, on_page.get('added', ()), gone), list(on_page.get('removed', ())))
            if old.get('notes') and 'notes' not in now_rows.get(i, {}) and page.get('notes') and old['notes'] not in str(mine.get('notes') or ''):
                rest = f"\n\n{page.pop('notes')}\n\n".replace(f"\n\n{old['notes']}\n\n", '\n\n', 1).strip()
                page.update({'notes': rest} if rest else {})
            if i == side:  # what isn't right about the two is right about neither
                if more := {f: said for f, said in wrong.items() if said}:
                    kept['not_right'] = {**(kept.get('not_right') or {}), **{f: {**((kept.get('not_right') or {}).get(f) or {}), **said} for f, said in more.items()}}
            if kept != now_rows.get(i, {}):
                changed[i] = kept
        _values_back(db, ids, here, since)
    if changed or page != _rows(db, [here]).get(here, {}):
        graph._write_person_edits(db, {**changed, here: page}, here, now, 'owner', 'split')


def _values_back(db, ids, here, since):
    """The custom fields' values a save on the joined page replaced, unless it emptied the field."""
    back = {}
    for r in db.execute("SELECT old_row FROM changes WHERE node_id IN (SELECT value FROM json_each(?)) AND tbl='crm_values' "
                        'AND datetime(at)>=datetime(?) ORDER BY id DESC', (_ids(ids), since)):
        value = json.loads(r['old_row'])
        back[value['node_id'], value['field_id']] = value
    for value in back.values():
        if db.execute('SELECT 1 FROM crm_values WHERE node_id=? AND field_id=?', (here, value['field_id'])).fetchone():
            db.execute('INSERT OR IGNORE INTO crm_values(node_id,field_id,value,set_at) VALUES(?,?,?,?)',
                       (value['node_id'], value['field_id'], value['value'], value['set_at']))


def give_back_once(db, now):
    """Once (learning_loop.run_once), in one transaction with its mark: the ids that got something back, or None when it ran
    already or there is no Graph yet."""
    learning_loop.ensure(db)
    change_log.ensure(db)
    if db.execute('SELECT 1 FROM learning_state WHERE key=?', (ONCE,)).fetchone():
        return None
    db.execute('BEGIN IMMEDIATE')
    return learning_loop.run_once(db, ONCE, lambda db: give_back(db, now))


def give_back(db, now):
    """The numbers, addresses and notes a save on a joined page dropped although the page never showed them: those of one of
    the two were hidden by the other's, saved later. Each goes back to the id it was written on."""
    if not db.execute("SELECT 1 FROM graph_nodes WHERE kind='person' LIMIT 1").fetchone():
        return None
    saves = {}
    for r in db.execute("SELECT at,node_id,old,old_row FROM changes WHERE tbl='person_edits' AND why IN ('set','cleared') ORDER BY id"):
        if r['old']:
            saves.setdefault(r['at'], []).append((r['node_id'], json.loads(r['old']), str(json.loads(r['old_row']).get('updated_at') or '')))
    given = []
    for rows in saves.values():
        for node, old, at in rows if len(rows) > 1 else ():
            over = [kept for other, kept, later in rows if (later, other) > (at, node) and _one(db, node, other)]
            hidden = [f for f in (*LISTS, 'notes') if old.get(f) and any(kept.get(f) for kept in over)]
            if hidden and _give(db, node, old, hidden, now):
                given.append(node)
    return given


def _one(db, a, b):
    """The same person now, or two the owner has since said are not."""
    x, y = graph.resolve(db, a), graph.resolve(db, b)
    return bool(x and y and x['id'] == y['id'] or db.execute('SELECT 1 FROM graph_merges WHERE a=? AND b=?', tuple(sorted((a, b)))).fetchone())


def _give(db, node, old, hidden, now):
    who = graph.resolve(db, node)
    if not who:
        return False
    ids = {node, who['id'], *(json.loads(who['info'] or '{}').get('identifiers') or ())}
    rows = _rows(db, ids)
    shown, kept = graph.join_edits(rows.values()), dict(rows.get(node, {}))
    for field in hidden:
        if field == 'notes':
            if old['notes'] not in str(shown.get('notes') or ''):
                kept['notes'] = '\n\n'.join(filter(None, (old['notes'], kept.get('notes'))))
            continue
        said = kept.get(field) or {}
        # since then taken off, or there again: the owner's later word
        settled = _keys(field, shown, 'added') | _keys(field, shown, 'removed') | {
            graph.contact_key(field, v) for v in ((shown.get('not_right') or {}).get(field[:-1]) or ())}
        _put(kept, field, [*said.get('added', ()), *_without(field, old[field].get('added', ()), settled)],
             [*said.get('removed', ()), *_without(field, old[field].get('removed', ()), settled)])
    if kept == rows.get(node, {}):
        return False
    graph._write_person_edits(db, {node: kept}, None, now, 'owner', 'undo')
    return True
