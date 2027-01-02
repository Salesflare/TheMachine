"""The Admin page (dashboard/admin.js): what is on its way or can go back (admin_lines), then every purchase,
newest first, with search, and the subscriptions and contracts (subs.py). Plain code over the rows rows.py worked out; no model.

A line taken off is a correction of the owner's (rows.correct), so it stays away however the row is worked out again: one
section only ('hide_way', 'hide_back', 'hide_kept'), or the whole purchase ('not'). Undo takes that correction back."""
import datetime as dt
import json

import timeutil
from machine import chat_files, feature_flags, owner_name
from machine.admin import bills, by_hand, documents, find, late_files, lines, manuals, own, papers, rows, same, sieve, subs
from machine.routines import subscriptions
from machine.admin.checks import bare, plain
from machine.graph import core as graph
from machine.sources.reading import MAIL_SERVICES
from machine.store import first_pass, reveals

SHOWN = 30        # purchases one answer of the list has
SECTION = 200     # lines a section shows at most
FIRST = 50        # and in the page's first answer
RECENT = 600      # the newest purchases a search also reads for a part of a word or a number; whole words are found in all
FOUND = 50
TRIES = 4
FILES = 6
WARRANTY, RETURN = 'warranty_until', 'return_by'


def _day(value):
    try:
        return dt.date.fromisoformat(str(value)).isoformat()
    except ValueError:
        raise ValueError(value) from None


def _view(row_id, row):
    """What the page shows of a row: what its messages say, and which message says it."""
    keep = ('supplier', 'number', 'bought_on', 'bought_by', 'items', 'parcels', 'total', 'currency', 'paid', 'refunds', 'canceled', 'return', 'warranty',
            'side', 'side_by', 'papers', 'unconfirmed', 'odd', 'only_parcel', 'set', 'files', 'serial', 'senders', 'numbers', 'waiting', 'refunded')
    return {'id': row_id, **{k: row[k] for k in keep if row.get(k)}, **({'loose': True} if own.loose(row) else {})}


def _read(db, ids):
    held = {r['id']: json.loads(r['said']) for r in db.execute('SELECT id,said FROM admin_buys WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))}
    pairs = same.maybe(db)
    others = {r['id']: json.loads(r['said']) for r in db.execute('SELECT id,said FROM admin_buys WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(sorted({pairs[i] for i in ids if i in pairs})),))} if pairs else {}
    late = late_files.waiting(db) if any(not row.get('total') for row in held.values()) else ()
    waits = lambda row: not row.get('total') and any(p['event'] in late for p in row['papers'])  # noqa: E731
    return [{**_view(i, held[i]), **({'waits': True} if waits(held[i]) else {}), **({'same': {'id': pairs[i], **{k: others[pairs[i]][k] for k in ('supplier', 'items', 'bought_on', 'total', 'currency', 'parcels') if others[pairs[i]].get(k)}}} if pairs.get(i) in others else {})}
            for i in ids if i in held]


def section(db, kind, today, limit=SECTION):
    """{rows, n}: the lines of one section, the one that ends first on top; parcels in the order they need the owner."""
    ids = [r[0] for r in db.execute('SELECT row_id FROM admin_lines WHERE section=? AND until>=? AND until<? ORDER BY until LIMIT ?',
                                   (kind, today, lines.on(today, lines.MAYBE_DAYS) if kind == 'maybe' else '9999', SECTION + 1))]  # probably arrived: only once it left On its way
    found = _read(db, ids if kind == 'way' else ids[:limit])
    if kind == 'way':
        found = sorted(found, key=_urgent)[:limit]
    return {'rows': found, 'n': min(len(ids), SECTION), 'more': len(ids) > SECTION}


def _urgent(r):
    """To pick up, then out for delivery, then by the day it is expected."""
    parcels = lines.coming(r)
    return min(({'pickup': 0, 'out': 1}.get(i.get('state'), 2), i.get('expected') or '9999') for i in parcels) if parcels else (3, '')


def listed(db, after=None, idle=()):
    """{rows, next}: purchases, the newest first, SHOWN at a time, and among them the subscriptions without anything to pay (subs.idles). A parcel no
    purchase is known of isn't one, nor is a bill (bills.py) or what comes to nothing (lines.nothing)."""
    out, (day, row_id) = [], after or ('9999', '')
    begin = (day, row_id)
    while len(out) <= SHOWN:
        ids = [(r[0], r[1]) for r in db.execute("SELECT id,bought_on FROM admin_buys WHERE bought_on<=? AND (bought_on<? OR id<?) AND NOT EXISTS (SELECT 1 FROM admin_lines l WHERE l.row_id=admin_buys.id AND l.section IN ('bill','none')) "
                                                'ORDER BY bought_on DESC,id DESC LIMIT ?',
                                                (day, day, row_id, SHOWN + 1))]
        out += [r for r in _read(db, [i for i, _ in ids]) if not r.get('only_parcel')]
        if len(ids) <= SHOWN:
            break
        row_id, day = ids[-1]
    at = lambda r: (r['bought_on'], r['id'])  # noqa: E731
    out = sorted([*out, *(r for r in idle if at(r) < begin)], key=at, reverse=True)
    more = len(out) > SHOWN
    out = out[:SHOWN]
    return {'rows': out, 'next': [out[-1]['bought_on'], out[-1]['id']] if more else None}


def _said(row):
    return plain(' '.join((row.get('supplier') or '', row.get('number') or '', *row.get('numbers', ()), *(f"{i['name']} {i.get('is', '')} {i.get('serial', '')}" for i in row.get('items', ())),
                           *(f"{i.get('number') or ''} {i.get('carrier') or ''}" for i in row.get('parcels', ()))))).casefold()


def _blank(row, words, today):
    """Whether a found line would say nothing to a person: no thing, no amount, no term, no file and nothing on its way; only a shop and a day. Not when its own
    number or its parcel company was searched for."""
    if not own.loose(row) or any(row.get(k) for k in ('items', 'total', 'refunds', 'files', 'set', 'return', 'warranty', 'name', 'due')):
        return False
    parcels = row.get('parcels', ())
    if any(today <= lines._until(i, row, i.get('at') or row['bought_on']) for i in lines.coming(row)):
        return False
    shop = plain(row.get('supplier')).casefold()
    numbers = [bare(n) for n in (row.get('number'), *row.get('numbers', ()), *(i.get('number') for i in parcels)) if n]
    return not any(len(bare(w)) > 4 and any(c.isdigit() for c in w) and any(bare(w) in n for n in numbers) or w not in shop and any(w in plain(i.get('carrier')).casefold() for i in parcels) for w in words)


def search(db, text, idle=(), today=None):
    """{rows, more}: the purchases with every word of the search: a whole word in any of them, a part of one or a number in the
    newest RECENT."""
    words = [plain(w).casefold() for w in str(text).split()][:8]
    if not words:
        return {'rows': [], 'more': False}
    found = {}
    for r in db.execute('SELECT id,said FROM admin_buys ORDER BY bought_on DESC LIMIT ?', (RECENT,)):
        row = json.loads(r['said'])
        said = _said(row)
        if all(w in said for w in words):
            found[r['id']] = row
    held, _ = find.by_words(db, words)
    today = today or timeutil.local_day_text(timeutil.now())
    want = len({s for s in find.passages.stems(' '.join(words)) if len(s) > 1})
    found.update((r['id'], r['row']) for r in held if r['kind'] == 'purchase' and r['hits'] >= max(want, 1))
    lines_ = [r for r in idle if all(w in plain(f"{r['name']} {r.get('supplier')} {r.get('plan')}").casefold() for w in words)]
    best = sorted([*(_view(*x) for x in found.items() if not _blank(x[1], words, today)), *lines_], key=lambda r: (r['bought_on'], r['id']), reverse=True)
    return {'rows': best[:FOUND], 'more': len(best) > FOUND}


def reading(db, stamp, mail=True):
    """How far the first reading came, or None when there is nothing left of it: {'to': the day everything after is
    read, 'by': when the rest will be, 'waits': whether the plan has no room now, 'starts': it hasn't begun}. mail: whether a mailbox is connected."""
    if not papers.state(db, 'top'):
        return {'starts': True} if mail else None
    if not papers._held_left(db) or papers.spent_all(db):
        return None
    if held := papers.state(db, 'reading'):
        return json.loads(held)  # pace.note; None when only mail that waits for its file is left
    began = papers.state(db, 'began') or stamp
    days = [r[0] for sure in range(sieve.NEAR_PARCEL, -1, -1) for r in db.execute('SELECT occurred_at FROM admin_queue WHERE done_at IS NULL AND sure=? AND occurred_at<? ORDER BY occurred_at DESC LIMIT 1', (sure, began))]
    return {'to': max(days)[:10]} if days else {}


def shown(db, stamp, accounts=(), owner='', costs=None):
    """The page as it opens. Today is the owner's own day, not UTC's: the last day to return something lasts until their midnight."""
    today = timeutil.local_day_text(stamp)
    listed_subs = subs.section(db, today, SECTION, accounts, owner, costs=costs)
    return {'today': today, 'bills': bills.section(db, listed_subs, accounts, owner, today), **{kind: section(db, kind, today, FIRST) for kind in lines.KINDS}, 'subs': listed_subs, 'docs': documents.section(db, today, FIRST), 'all': listed(db, idle=subs.idles(db, today, accounts, owner)), 'reading': {'sorts': True} if papers.state(db, papers.SORTING) and rows.left(db) else reading(db, stamp, any(a.get('service') in MAIL_SERVICES for a in accounts))}


def files(db, row_id):
    """{event: [its files]} of the messages a row rests on, by name: a mail's files open in the message, which looks up where they are."""
    ids = [r[0] for r in db.execute('SELECT event_id FROM admin_uses WHERE row_id=? ORDER BY event_id DESC LIMIT 60', (row_id,))]
    out = {}
    for r in db.execute('SELECT id,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))', (json.dumps(ids),)):
        held = [{'name': str(a['name'])[:120]} for a in first_pass.meta(r).get('attachments') or () if isinstance(a, dict) and a.get('name')]
        if held:
            out[r['id']] = held[:FILES]
    return out


def again(app, refs, today):
    """Only what this correction touched is worked out now; what else waits goes on in its own time."""
    names = ['again:' + r for r in refs]
    for _ in range(TRIES):
        if rows.settle(app.store, app.config.get('accounts') or [], today, names=names):
            return


def change(app, row_id, said, stamp, kind='set'):
    """Keep a correction and work its row out again. {'undo': its id}, or {} when the row is no more. said: None (not theirs), a dict, or a
    function of the database that keeps it and gives its id."""
    kind = 'not' if said is None else kind
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        kept = said(db) if callable(said) else rows.correct(db, row_id, kind, said, stamp)
        refs = rows.refs(db, kept) if kept else []
    if kept:
        again(app, refs, timeutil.local_day_text(stamp))
    return {'undo': kept} if kept else {}


def arrived(app, ids, stamp, today):
    """The owner says these came: on the day they were expected, else today. {'undo'}. A to-do about one of them closes with it."""
    kept, refs = [], []
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        for row_id in ids:
            row = next(iter(_read(db, [row_id])), None)
            day = max((i['expected'] for i in lines.coming(row or {}) if i.get('expected') and i['expected'] <= today), default=today)
            if row and (n := rows.correct(db, row_id, 'set', {'arrived': day}, stamp)):
                kept.append(n)
                refs += rows.refs(db, n)
    again(app, refs, today)
    app.admin_late_over(today)
    return {'undo': 'all:' + ','.join(map(str, kept))} if kept else {}


def new(app, args, stamp):
    """A purchase the owner adds by hand (by_hand.py), with the file of its receipt. {'undo'}: takes it out again."""
    accounts = app.config.get('accounts') or []
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        refs, event = by_hand.add(db, args, app.admin_receipt_read(args.get('draft')), accounts, stamp)
    again(app, refs, timeutil.local_day_text(stamp))
    with app.store.connect() as db:
        held = db.execute('SELECT row_id FROM admin_uses WHERE event_id=?', (event,)).fetchone()
    if held and args.get('file'):
        change(app, held[0], lambda db: rows.correct(db, held[0], 'set', {'files': chat_files.keep(db, args.get('draft'), [str(args['file'])], own.FILES)}, stamp), stamp)
    return {'undo': f'own:{-event}', 'id': held and held[0]}


def take_out(app, event, stamp):
    """Undo of one just added."""
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        refs = [r[0] for r in db.execute("SELECT r.ref_key FROM admin_papers p JOIN admin_refs r ON r.paper_id=p.id WHERE p.event_id=? AND r.ref_key GLOB '[st]:*'", (event,))]
        for ref in refs:
            papers.state(db, 'again:' + ref, '1')
        papers.take_out(db, event)
    again(app, refs, timeutil.local_day_text(stamp))
    return bool(refs)


def choose(app, row_id, choice, stamp):
    """Keep or Cancel, or none to take it back. Cancel only hands over the way out (subscriptions.draft): nothing is sent."""
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        refs, way = subs.choose(db, row_id, choice, stamp)
    if refs:
        again(app, refs, timeutil.local_day_text(stamp))
    signature = graph.person_name(owner_name.full_name(app.config)).strip()[:80]
    return {'choice': choice, **({'draft': subscriptions.draft(way, signature)} if choice == 'cancel' else {})}


def _both(app, keep, stamp):
    """What the owner says of a line under Subscriptions, kept on each that is the same one (subs.halves). {'undo'}, or {}."""
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        kept, refs = keep(db)
    if refs:
        again(app, refs, timeutil.local_day_text(stamp))
    return {'undo': kept[0] if len(kept) == 1 else 'all:' + ','.join(map(str, kept))} if kept else {}


def act(app, args, stamp):
    """What the page asks (AdminApp.admin_action): op and its values. Reading and the owner's own corrections, nothing else."""
    op, row_id, today = args.get('op'), str(args.get('id') or '')[:80], timeutil.local_day_text(stamp)
    if op == 'undo' and str(args.get('undo')).startswith('r:'):  # the page sends back only what 'off' gave it
        row_id = str(args['undo'])[:80]
    whose = (app.config.get('accounts') or [], graph.person_name(owner_name.full_name(app.config)))
    if op in ('page', 'list', 'section', 'search', 'files'):
        with app.store.connect() as db:
            if op == 'page':
                costs = {} if feature_flags.on(app.config, reveals.FLAG) else None
                got = shown(db, stamp, *whose, costs)
                offer = app.admin_offer() if any(a.get('service') in MAIL_SERVICES for a in whose[0]) else None
                got = got if offer is None else {**got, 'reading': None, 'offer': offer}
                receipt = reveals.admin(db, got, costs) if costs else None
                return {**got, 'reveal': receipt} if receipt else got
            if op == 'list':
                after = args.get('after')
                return listed(db, (_day(after[0]), str(after[1])[:80]) if isinstance(after, list) and len(after) == 2 else None, subs.idles(db, today, *whose))
            if op == 'section' and args.get('kind') in lines.KINDS:
                return section(db, args['kind'], today)
            if op == 'section' and args.get('kind') == 'subs':
                found = subs.section(db, today, SECTION, *whose)
                bills.section(db, found, *whose)
                return found
            if op == 'section' and args.get('kind') == 'docs':
                return documents.section(db, today, SECTION)
            if op == 'search':
                return search(db, str(args.get('text') or '')[:200], subs.idles(db, today, *whose), today)
            if op == 'files':
                return {'files': files(db, row_id), 'manuals': manuals.askable(db, row_id, stamp)}
    if op == 'start':
        return app.admin_agree(stamp) or {}
    if op == 'manual':
        return app.admin_manual(row_id, args.get('n'), stamp, bool(args.get('wait')))
    if op == 'choose':
        return choose(app, row_id, args.get('choice') or None, stamp)
    if row_id.startswith('r:') and op == 'undo':
        with app.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            return {'done': subs.off(db, row_id, False)}
    if op == 'off' and (args.get('kind') == 'subs' or args.get('kind') == 'all' and row_id.startswith('c:')):
        found = _both(app, lambda db: subs.take_off(db, row_id, stamp), stamp)
        return {'done': bool(found), **found} if row_id.startswith('r:') else found
    if op == 'off' and args.get('kind') in (*lines.KINDS, 'docs', 'all'):
        return change(app, row_id, None if args['kind'] == 'all' else {'hide_' + args['kind']: True}, stamp)
    if op == 'details':
        with app.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            said = own.details(db, row_id, args, today)
        return change(app, row_id, said, stamp) if said else {}
    if op == 'receipt':
        return app.admin_receipt(args.get('draft'), args.get('file'), stamp, bool(args.get('wait')))
    if op == 'new':
        return new(app, args, stamp)
    if op == 'correct' and row_id.startswith('c:'):
        return _both(app, lambda db: subs.correct(db, row_id, args, today, stamp), stamp)
    if op == 'correct':
        return change(app, row_id, lambda db: by_hand.corrected(db, row_id, args, stamp), stamp)
    if op == 'near':
        with app.store.connect() as db:
            return {'rows': own.near(db, row_id, papers.areas(app.config.get('accounts') or []))}
    if op == 'join':
        return change(app, row_id, lambda db: own.join(db, row_id, str(args.get('with') or '')[:80], stamp), stamp)
    if op == 'apart' and isinstance(args.get('event'), int):
        return change(app, row_id, {'event': args['event']}, stamp, 'apart')
    if op == 'same':
        other = str(args.get('with') or '')[:80]
        with app.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            a, b = same.settle(db, row_id, other, args.get('yes') is True)
        if args.get('yes') is not True:
            return {'undo': f'same:{a}:{b}'}
        return change(app, row_id, lambda db: rows.correct(db, row_id, 'with', {'event': b if db.execute('SELECT 1 FROM admin_uses WHERE event_id=? AND row_id=?', (a, row_id)).fetchone() else a}, stamp), stamp)
    if op == 'arrived':
        return arrived(app, [str(i)[:80] for i in args.get('ids') or [row_id]][:SECTION], stamp, today)
    if op == 'waiting':
        return change(app, row_id, {'waiting': today}, stamp)
    if op == 'unfile':
        return change(app, row_id, lambda db: own.unfile(db, row_id, str(args.get('file')), stamp), stamp)
    if op == 'mine':
        return change(app, row_id, {'mine': True}, stamp)
    if op == 'until' and args.get('field') in (RETURN, WARRANTY):
        return change(app, row_id, {args['field']: _day(args.get('day'))}, stamp)
    if op == 'undo' and str(args.get('undo')).startswith('all:'):
        with app.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            refs = subs.take_back(db, args['undo'][4:].split(','))
        again(app, refs, today)
        return {'done': bool(refs)}
    if op == 'payer' or op == 'undo' and str(args.get('undo')).startswith('payer:'):
        with app.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            undo, refs = subs.move(db, row_id, str(args.get('payer')), whose[0], stamp, [str(i)[:80] for i in (args.get('of') or ())[:SHOWN]]) if op == 'payer' else ('', subs.move_back(db, args['undo'][6:]))
        if refs:
            again(app, refs, today)
        return {'done': True, **({'undo': undo} if undo else {})}
    if op == 'undo' and str(args.get('undo')).startswith('own:'):
        return {'done': take_out(app, -int(args['undo'][4:]), stamp)}
    if op == 'undo' and str(args.get('undo')).startswith('same:'):
        with app.store.connect() as db:
            return {'done': same.ask_again(db, *map(int, args['undo'].split(':')[1:3]))}
    if op == 'undo' and isinstance(args.get('undo'), int):
        with app.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            refs = rows.take_back(db, args['undo'])
        if refs:
            again(app, refs, today)
        return {'done': bool(refs)}
    raise ValueError(op)
