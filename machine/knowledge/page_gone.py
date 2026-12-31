"""Pages (machine/knowledge/living_pages.py) when something they show is deleted. A page keeps text of its own: the rows of a table read from messages, a page made with
queries, and what Undo brings back. When a message goes (deletion_reach.gone, which every way of deleting ends in, also a restored backup that applies what was deleted
after it), so does what a page took from it, in all of those and in pages that were removed. What is left is read again when the page is opened. Numbers read live need
nothing here. Who is deleted permanently (graph.delete_person) also goes by name."""
import json

from machine.knowledge import note_pages, page_drawn
from machine.knowledge.page_shape import keys

LONG_AGO = '2000-01-01T00:00:00+00:00'  # read again as soon as the page is opened (page_work.opened)
WORDS = ('text', 'list')  # blocks with the owner's own words


def whole(ids):
    return {i for i in ids or () if type(i) is int and i > 0}


def read_from(page):
    """Every message a page, or one state of it, took something from."""
    found = whole((page.get('made') or {}).get('read'))
    for b in page.get('blocks') or ():
        found |= whole(b.get('sources')) | whole(b.get('used')) | {i for ids in b.get('rests') or () for i in whole(ids)} | (read_from({'blocks': [b['was']]}) if b.get('was') else set())
    return found


def table(b, lost):
    """A table read from messages without the rows that rest on a lost one, also when a row rests on others too: which words came from which isn't known. Whether it changed."""
    known, rests, rows = read_from({'blocks': [b]}), b.get('rests') or [], b.get('rows') or []
    unsure = bool(rows) and 'used' not in b and ((b.get('read') or {}).get('n') or 0) > len(known)  # from before all its messages were kept with it
    if not known & lost and not unsure:
        return False
    each = len(rests) == len(rows) and not unsure and known & lost <= {i for ids in rests for i in whole(ids)}
    keep = [n for n, ids in enumerate(rests) if not whole(ids) & lost] if each else []
    b.update(rows=[rows[n] for n in keep], sources=[i for i in b.get('sources') or () if i not in lost], used=sorted(known - lost), beside=[], mark='', looked=LONG_AGO, read=None)
    if rests:
        b['rests'] = [rests[n] for n in keep]
    if b.get('fixed'):
        b['fixed'] = [f for f in b['fixed'] if f[0] in keys(b['rows'])]
    for k in ('should', 'given'):
        if b.get(k):
            b[k] = [i for i in b[k] if i not in lost]
    b.pop('was', None)
    empty(b)
    return True


def empty(b):
    """One without rows left. Its name may be from those messages too: what they asked for stands there until it is read again."""
    if not b['rows']:
        b.update(sources=[], used=[], more=0, title=str(b.get('find') or '')[:100], missing=str(b.get('find') or '')[:80])


def again(asked):
    """A page whose parts went, as page_making keeps it: it says why, and is made again when they ask."""
    return dict(job=None, asked=asked, quiet=False, why='gone')


def made(state):
    """A page made with queries, without all that was made: its totals and what it says isn't there rest on everything it read."""
    state.update(blocks=[b for b in state['blocks'] if not b.get('made')], made=None)
    if not state.get('named'):
        state['title'] = ''


def cleaned(page, lost, about=None):
    """The page without what rests on the lost messages, or on someone (about(text): whether it names them); None when it has nothing of it."""
    hit = False
    for state in (page, *(page.get('past') or ())):
        parts = [b for b in state.get('blocks') or () if b.get('made')]
        if parts and (read_from(state) & lost or about and about(json.dumps([parts, (state.get('made') or {}).get('missing')], ensure_ascii=False))):
            asked = (state.get('made') or {}).get('asked')
            made(state)
            if state is page and (page.get('making') or {}).get('job'):
                page['making'] = dict(page['making'], gone=True)  # the run under way makes it anew
            elif state is page and asked:
                page['making'] = again(asked)
            hit = True
        for b in state.get('blocks') or ():
            if b.get('made') or not b.get('find'):
                continue
            if lost:
                hit = table(b, lost) or hit
            if about and (going := [n for n, r in enumerate(b.get('rows') or ()) if any(about(str(c)) for c in r)]):
                keep = [n for n in range(len(b['rows'])) if n not in going]
                b.update({k: [b[k][n] for n in keep] for k in ('rows', 'rests') if len(b.get(k) or ()) >= len(keep) + len(going)}, mark='', looked=LONG_AGO)
                empty(b)
                hit = True
    return page if hit else None


def scrubbed(value, scrub):
    """Every text in it without someone's name: the owner's own words stay as their work, as on a to-do."""
    if isinstance(value, dict):
        return {k: scrubbed(v, scrub) for k, v in value.items()}
    return [scrubbed(v, scrub) for v in value] if isinstance(value, list) else scrub(value) if isinstance(value, str) else value


def every(db):
    """(row, page) of every page there is, also removed ones, which Undo brings back."""
    for row in note_pages.living_every(db):
        try:
            page = json.loads(row['data'] or '{}')
        except ValueError:
            continue
        if isinstance(page, dict):
            yield row, dict(page, title=row['title'])


def keep(db, row, page):
    note_pages.save_living(db, row['id'], page['title'] or '', {k: v for k, v in page.items() if k != 'title'}, row['updated_at'])


def gone(db, ids):
    """These messages are deleted: no page shows or keeps anything of them. In the caller's transaction."""
    lost = {int(i) for i in ids if str(i).isdigit()}
    if not lost:
        return
    for row, page in list(every(db)):
        if after := cleaned(page, lost):
            keep(db, row, after)
    note_pages.living_lines_gone(db, lost)


def person_gone(db, about, scrub):
    """Someone is deleted permanently: rows that name them go, and their name out of all else on a page."""
    page_drawn.everyone(db)
    for row, page in list(every(db)):
        after = scrubbed(cleaned(page, set(), about) or page, scrub)
        if after != json.loads(row['data'] or '{}') | {'title': row['title']}:
            keep(db, row, after)


def sweep(db):
    """On the routine clock: messages a page rests on that are no longer there, whichever way they went, and those deleted before pages were told."""
    ids = {i for _, page in every(db) for state in (page, *(page.get('past') or ())) for i in read_from(state)}
    if ids:
        gone(db, missing(db, ids))


def missing(db, ids):
    """Of these messages, the ones that are deleted."""
    return set(ids) - {r[0] for r in db.execute('SELECT id FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(ids)),))}
