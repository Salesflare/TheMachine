"""The equality harness for the incremental Graph build (docs/graph-incremental.md): after any change, the Graph a
store builds equals the Graph a build from scratch makes of the same rows, exactly, floats included.

    python3 tests/graph_equality.py KIND N [CASE...]   a synthetic store (h, g or p) with N history rows: run the
                                                        cases (all when none is named), print each one's differences

A case changes the store's rows, builds (the build a Machine runs after that change), then empties the Graph's
output tables of a copy and builds it from scratch at the same moment. Every case runs undone as well. Until a phase
stores totals, both builds are the full build: the harness then shows that nothing a build leaves behind changes the
next one, and it is the proof each later phase passes for the changes it handles.

The stores (KIND):
  h: history-heavy, mostly one-to-one mail, replies, Promotions, meetings, copies across mailboxes.
  g: busy group mail, 4 to 12 people a message in ~200 groups, gated list mail, cc.
  p: many distinct pairs: eight people a message from a pool of 40000."""
import datetime as dt
import itertools
import json
import os
import random
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOW = dt.datetime(2026, 12, 8, 9, tzinfo=dt.timezone.utc)
OWNER = 'sam@acme.com'
CONFIG = {'accounts': [{'id': 'work', 'email': OWNER}], 'timezone': 'Europe/Brussels'}
# What a build writes: emptied for the build from scratch, compared after both.
OUTPUTS = ('graph_nodes', 'graph_identifiers', 'graph_links', 'graph_events', 'graph_history_events', 'graph_unnamed',
           'graph_same', 'graph_probable', 'graph_state', 'mail_hidden')
CLOCK = {'graph_state': ('took_ms',), 'graph_probable': ('at',)}  # columns that measure the run itself
FIRST = ['Ann', 'Bo', 'Kim', 'Lou', 'Max', 'Noa', 'Pat', 'Rae', 'Sid', 'Tom', 'Uma', 'Vic', 'Wes', 'Yin', 'Zoe', 'Ari',
         'Bea', 'Cal', 'Dee', 'Eli', 'Fay', 'Gus', 'Hal', 'Ivy', 'Jo', 'Kai', 'Lia', 'Mo', 'Ned', 'Oli']
LAST = ['Lee', 'Park', 'Bell', 'Ray', 'Moss', 'Wu', 'Dahl', 'Ford', 'Gray', 'Hale', 'Ives', 'Kemp', 'Lund', 'Mars',
        'Nash', 'Orr', 'Pike', 'Quinn', 'Reed', 'Stone', 'Tate', 'Vale', 'West', 'York', 'Zane']
DOMAINS = [f'co{i}.example' for i in range(400)] + ['gmail.com', 'outlook.com']


def person(i):
    first, last = FIRST[i % len(FIRST)], LAST[(i // len(FIRST)) % len(LAST)]
    return f'{first} {last}', f'{first.lower()}.{last.lower()}{i}@{DOMAINS[i % len(DOMAINS)]}'


def fmt(i):
    name, address = person(i)
    return f'{name} <{address}>'


def word(rnd, least=2, most=3):
    return ''.join(rnd.choice('b br c ch d dr f fl g gr h j k kl l m n p pr r s sh st t tr v w z'.split()) + rnd.choice('a e i o u ai ea ie ou'.split())
                   + rnd.choice(('', '', 'n', 'r', 'l', 's', 'm', 'nd', 'rt')) for _ in range(rnd.randint(least, most)))


class Lifelike:
    """Made-up people with as many different names and companies as a real mailbox has: a few first names are common, most rare."""

    def __init__(self, people):
        rnd = random.Random(1)
        firsts, lasts = [word(rnd, 1, 2).title() for _ in range(1500)], [word(rnd).title() for _ in range(9000)]
        companies = [f"{word(rnd)}{rnd.choice(('', '', '', '-labs', 'works'))}.example" for _ in range(max(50, people // 4))] + ['gmail.com', 'outlook.com']
        often = list(itertools.accumulate(1 / (rank + 25) for rank in range(len(firsts))))  # the commonest one in a hundred people or so
        self.people = []
        for i in range(people):
            first, last = rnd.choices(firsts, cum_weights=often)[0], rnd.choice(lasts)
            company = companies[-1 - rnd.randrange(2)] if rnd.random() < 0.3 else companies[i // 4 % len(companies)]
            local = rnd.choice((f'{first}.{last}', first, f'{first[0]}{last}', f'{first}{i}')).lower()
            self.people.append((f'{first} {last}', f'{local}@{company}'))


class Rows:
    """Synthetic rows of one kind, the same for the same seed."""

    def __init__(self, kind, seed=7):
        self.kind, self.rnd, self.n = kind.rstrip('0123456789'), random.Random(seed), 0
        if self.kind == 'r':  # r20000: twenty thousand people
            self.life = Lifelike(int(kind[1:] or 300))

    def mail(self, at, sender, to, cc='', labels=('INBOX',), thread=None, msgid=None, **extra):
        self.n += 1
        return {'account_id': 'work', 'source_id': f'm{self.n}', 'kind': 'gmail.message', 'occurred_at': at.isoformat(),
                'title': f'Mail {self.n}', 'body': 'Hello there', 'deleted': False,
                'metadata': {'from': sender, 'to': to, 'cc': cc, 'labels': list(labels), 'message-id': msgid or f'<{self.n}@x>',
                             'thread_id': thread or f't{self.n}', **extra}}

    def meeting(self, at, guests):
        self.n += 1
        return {'account_id': 'work', 'source_id': f'c{self.n}', 'kind': 'calendar.event', 'occurred_at': at.isoformat(),
                'title': f'Call {self.n}', 'body': '', 'deleted': False,
                'metadata': {'created': (at - dt.timedelta(days=3)).isoformat(), 'updated': (at - dt.timedelta(days=2)).isoformat(),
                             'attendees': [{'email': OWNER, 'self': True}] + [{'email': person(g)[1]} for g in guests]}}

    def said(self, kind, at, account='work', **metadata):
        self.n += 1
        return {'account_id': account, 'source_id': f'{kind}{self.n}', 'kind': kind, 'occurred_at': at.isoformat(), 'title': f'{kind} {self.n}',
                'body': '', 'deleted': False, 'metadata': metadata}

    def lifelike(self, at):
        """A person's mail, chats and meetings: a few people write a lot, thousands once."""
        rnd, people = self.rnd, self.life.people
        p = min(int(rnd.paretovariate(0.35)), 10 ** 9) % len(people)
        (name, address), r = people[p], rnd.random()
        mailed, thread = f'{name} <{address}>', f'r{p}-{rnd.randrange(30)}'
        if r < 0.08 and p % 5 == 0:
            return self.said('whatsapp.message', at, 'phone', chat_id=f'3247{p:07}@s.whatsapp.net', chat_name=name, from_me=rnd.random() < 0.4)
        if r < 0.11 and p % 4 == 0:
            return self.said('linkedin.message', at, 'li', conversation_id=f'c{p}', chat_name=name, from_me=rnd.random() < 0.3)
        if r < 0.14:
            return self.said('calendar.event', at, created=(at - dt.timedelta(days=3)).isoformat(), updated=(at - dt.timedelta(days=2)).isoformat(),
                             attendees=[{'email': OWNER, 'self': True}, {'email': address, 'displayName': name}])
        if r < 0.40:
            return self.mail(at, f'Sam <{OWNER}>', mailed, labels=('SENT',), thread=thread)
        others = ', '.join('%s <%s>' % people[(p + rnd.randrange(1, 12)) % len(people)] for _ in range(rnd.randrange(1, 4))) if r < 0.55 else ''
        return self.mail(at, mailed, OWNER, cc=others, thread=thread)

    def everywhere(self, at):
        """One of a few people (so they meet again on other channels, under the same names), from any source."""
        rnd = self.rnd
        p = min(int(rnd.paretovariate(0.7)), 60)
        name, address = person(p)
        shown, mine = rnd.choice((name, name, name.split()[0], None)), rnd.random() < 0.4
        mailed, company = f'{name} <{address}>', address.rsplit('@', 1)[1]
        what = rnd.randrange(22)
        if what == 0:
            return self.said('whatsapp.message', at, 'phone', chat_id=f'32470{p:06}@s.whatsapp.net', chat_name=shown, from_me=mine)
        if what == 1:
            return self.said('whatsapp.message', at, 'phone', chat_id=f'g{p % 5}@g.us', sender_id=f'32470{p:06}@s.whatsapp.net', **{'from': shown})
        if what == 2:
            return self.said('telegram.message', at, 'phone', chat_id=str(7000 + p), from_me=mine, **{'from': shown})
        if what == 3:
            return self.said('slack.message', at, 'team', user_id='U0ME' if mine else f'U0P{p}', conversation_type='dm', channel_name=f'DM U0P{p}')
        if what == 4:
            return self.said('slack.message', at, 'team', user_id=f'U0P{p}', conversation_type='channel', channel_name='all', channel_id=f'C{p % 4}', thread_ts=str(p % 9))
        if what == 5:
            return self.said('linkedin.message', at, 'li', conversation_id=f'c{p}', chat_name=name, from_me=mine, headline=f'Director at {company.split(".")[0].title()}')
        if what == 6:
            return self.said('x.dm', at, 'x', conversation_id=f'1-{900 + p}', sender_id='1' if mine else str(900 + p), from_me=mine, screen_name=f'x{p}_{rnd.randrange(2)}', chat_name=shown)
        if what == 7:
            return self.said('x.mention', at, 'x', author_id=str(900 + p), screen_name=f'x{p}_{rnd.randrange(2)}', **{'from': shown})
        if what == 8:
            return self.said('github.notification', at, 'gh', **{'from': f'dev{p}'})
        if what == 9:
            return self.said('android.call', at, 'phone', number_e164=f'+32470{p:06}', contact_name=shown,
                             answered=rnd.random() < 0.7, direction='outgoing' if mine else 'incoming')
        if what == 10:
            return self.said('stripe.event', at, 'pay', customer_name=f'{company.split(".")[0].title()} {rnd.randrange(2)}', **{'from': address})
        if what == 11:
            return self.said('intercom.conversation', at, 'help', contact_email=address, contact_name=shown, **{'from': f'operator+x@intercom.io'})
        if what == 12:
            return self.said('salesflare.meeting', at, 'crm', host=OWNER, contacts=[{'email': address, 'name': name}],
                             crm_account={'domain': company, 'name': f'{company.split(".")[0].title()} Group {rnd.randrange(2)}'})
        if what == 13:
            return self.said('owner.card', at, 'owner', about=[{'kind': 'person', 'id': 'email:' + address, 'name': name}])
        if what == 14:
            return self.meeting(at, [p]) if rnd.random() < 0.6 else self.meeting(NOW + dt.timedelta(days=rnd.uniform(0.1, 20)), [p, p + 1])
        if what == 15:
            return self.mail(at, f'Shop {p % 6} <deals{p % 6}@shop{p % 6}.example>', OWNER, list_unsubscribe='<mailto:u@x>')
        if what == 16:
            return self.mail(at, f'Sam <{OWNER}>', mailed, cc=fmt(p % 7), labels=('SENT',), thread=f'm{p % 20}')
        if what == 17:
            return self.mail(at, f'Sam <{OWNER}>', f'deals{p % 6}@shop{p % 6}.example', labels=('SENT',))
        if what in (18, 19):  # a chat only the phone's notifications show: a person's, a group's, or a line that may be either
            title, body = rnd.choice(((name, 'Hello'), (name, f'{name}: hello'), (f'Lunch {p % 3}: {name}', 'Hello'), (f'Lunch {p % 3}', f'{name}: hi'),
                                      (name, f'{person(p + 1)[0]}: can we meet?'), (name, 'Quick question: can we meet?')))
            row = self.said('android.notification', at, 'phone', package_name=rnd.choice(('com.facebook.orca', 'com.google.android.apps.messaging')), category='msg')
            return {**row, 'title': title, 'body': body}
        return self.mail(at, mailed, OWNER, cc=fmt(rnd.randrange(12)) if rnd.random() < 0.3 else '', thread=f'm{p % 20}',
                         msgid=f'<both{rnd.randrange(40)}@x>' if rnd.random() < 0.1 else None)

    def when(self, days_from, days_to):
        return NOW - dt.timedelta(days=self.rnd.uniform(days_from, days_to), seconds=self.rnd.randrange(86400))

    def row(self, at):
        rnd = self.rnd
        if self.kind == 'm':
            return self.everywhere(at)
        if self.kind == 'r':
            return self.lifelike(at)
        if self.kind == 'h':
            r, p = rnd.random(), int(rnd.paretovariate(1.1)) % 3000
            if r < 0.30:
                return self.mail(at, f'Sam <{OWNER}>', fmt(p), labels=('SENT',), thread=f'h{p % 900}')
            if r < 0.40:
                if r < 0.36:  # a mailing in the inbox: a hidden sender (mail_hidden), never a person
                    return self.mail(at, f'Shop {p % 40} <deals{p % 40}@shop{p % 40}.example>', OWNER, list_unsubscribe='<mailto:u@x>')
                return self.mail(at, f'Deals {p % 80} <news{p % 80}@shop{p % 80}.example>', OWNER,
                                 labels=('INBOX', 'CATEGORY_PROMOTIONS'), list_unsubscribe='<mailto:u@x>')
            if r < 0.45:
                return self.meeting(at, [p, (p * 7) % 3000] if rnd.random() < 0.3 else [p])
            if r < 0.47:
                return self.mail(at, fmt(p), OWNER, thread=f'h{p % 900}', msgid=f'<dup{p % 500}@x>')
            return self.mail(at, fmt(p), OWNER, cc=fmt((p * 13) % 3000) if rnd.random() < 0.2 else '', thread=f'h{p % 900}')
        if self.kind == 'g':
            r, group = rnd.random(), rnd.randrange(200)
            members = [(group * 7 + k * 31) % 1500 for k in range(4 + group % 9)]
            sender = rnd.choice(members)
            others = ', '.join(fmt(m) for m in members if m != sender)
            thread = f'g{group}-{rnd.randrange(40)}'
            if r < 0.05:  # a list's mail in the inbox: a hidden sender (mail_hidden)
                return self.mail(at, f'Team {group} <team{group}@lists.example>', OWNER, list_id=f'<team{group}.lists.example>',
                                 list_unsubscribe='<mailto:u@x>', thread=thread)
            if r < 0.35:
                return self.mail(at, f'List {group} <list{group}@lists.example>', OWNER, cc=others, labels=('INBOX', 'CATEGORY_FORUMS'),
                                 list_id=f'<team{group}.lists.example>', list_unsubscribe='<mailto:u@x>', thread=thread)
            if r < 0.50:
                return self.mail(at, fmt(sender), OWNER, cc=others, labels=('INBOX', 'CATEGORY_PROMOTIONS'), thread=thread)
            if r < 0.65:
                return self.mail(at, f'Sam <{OWNER}>', others, labels=('SENT',), thread=thread)
            return self.mail(at, fmt(sender), OWNER, cc=others, thread=thread, msgid=f'<g{group}-{rnd.randrange(3000)}@x>')
        people = rnd.sample(range(40000), 8)
        if rnd.random() < 0.2:
            return self.mail(at, f'Sam <{OWNER}>', ', '.join(fmt(p) for p in people[:4]), cc=', '.join(fmt(p) for p in people[4:]),
                             labels=('SENT',))
        return self.mail(at, fmt(people[0]), OWNER, cc=', '.join(fmt(p) for p in people[1:]))


def put(store, checkpoint, rows, **how):
    """These rows into the store, a page per account."""
    for account in dict.fromkeys(r['account_id'] for r in rows):
        store.commit_page(account, checkpoint, [r for r in rows if r['account_id'] == account], record_sync=False, **how)


def make(folder, kind, n, live=None, seed=7):
    """A sealed store in folder with `live` signals from the last 29 days (inside the live mail window) (half of n, 50 to 500, by default) and n
    history rows before them, all history taken in. Returns (Store, Rows)."""
    import machine.main as machine_main
    from machine.store import graph_history
    rows, live = Rows(kind, seed), min(500, max(50, n // 2)) if live is None else live
    store = machine_main.Store(Path(folder) / 'events.sqlite', protect=True)
    put(store, {}, [rows.row(rows.when(0, 29)) for _ in range(live)])
    for start in range(0, n, 2000):
        put(store, None, [rows.row(rows.when(31, 395)) for _ in range(min(2000, n - start))], history=True)
    with store.connect() as db:
        graph_history.ensure(db)
        while graph_history.advance(db, (NOW - dt.timedelta(days=400)).isoformat(), NOW.isoformat(), step=10**7):
            pass
    return store, rows


def build(store, now=NOW, lists=True):
    from machine.graph import core as graph
    with store.connect() as db:
        db.commit()  # graph.build opens its own transaction
        return graph.build(db, CONFIG, now.isoformat(), history=True, lists=lists)


def outputs(store):
    """{table: sorted rows} of what a build writes."""
    out = {}
    with store.connect() as db:
        for table in OUTPUTS:
            columns = [r[1] for r in db.execute(f'PRAGMA table_info({table})') if r[1] not in CLOCK.get(table, ())]
            if columns:
                out[table] = sorted(json.dumps(list(r), default=str) for r in db.execute(f"SELECT {','.join(columns)} FROM {table}"))
    return out


def scratch(store, folder, emptied=True):
    """A copy of the store as it is now, its outputs emptied: built at NOW, the Graph from scratch of the same rows.
    Taken before the store's own build, so that build's writes never reach it. emptied=False: with the last Graph still
    there, for data where a build asks it who it knows (machine/sources/phone_chats.py)."""
    import machine.main as machine_main
    with store.connect() as db:
        db.execute('PRAGMA wal_checkpoint(TRUNCATE)')
    copy = Path(folder)
    shutil.rmtree(copy, ignore_errors=True)
    shutil.copytree(store.path.parent, copy)
    fresh = machine_main.Store(copy / store.path.name)
    with fresh.connect() as db:
        for table in OUTPUTS if emptied else ():
            if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone():
                db.execute(f'DELETE FROM {table}')
    return fresh


def compared(store, folder):
    """The store's build against a build from scratch of a copy taken just before it: their differences."""
    fresh = scratch(store, folder)
    build(store)
    build(fresh)
    return differences(outputs(store), outputs(fresh))


def differences(have, want):
    """[(table, rows only in have, rows only in want)] for the tables that differ."""
    out = []
    for table in sorted(set(have) | set(want)):
        a, b = set(have.get(table, ())), set(want.get(table, ()))
        if a != b:
            out.append((table, sorted(a - b), sorted(b - a)))
    return out


def history_ids(store, limit):
    with store.connect() as db:
        return [r[0] for r in db.execute('SELECT id FROM events WHERE history=1 AND deleted=0 ORDER BY id LIMIT ?', (limit,))]


# Cases: (name, change, undo). change(store, rows) returns what undo needs.
def _new(store, rows):
    batch = [rows.row(rows.when(31, 395)) for _ in range(20)]
    put(store, None, batch, history=True)
    return [r['source_id'] for r in batch]


def _drop(store, source_ids):
    with store.connect() as db:
        db.executemany("UPDATE events SET deleted=1 WHERE source_id=?", [(s,) for s in source_ids])


def _delete(store, rows):
    ids = history_ids(store, 20)
    with store.connect() as db:
        db.executemany('UPDATE events SET deleted=1 WHERE id=?', [(i,) for i in ids])
    return ids


def _undelete(store, ids):
    with store.connect() as db:
        db.executemany('UPDATE events SET deleted=0 WHERE id=?', [(i,) for i in ids])


def _leave(store, rows):
    ids = history_ids(store, 20)
    with store.connect() as db:
        db.executemany('UPDATE events SET history=0 WHERE id=?', [(i,) for i in ids])
    return ids


def _return(store, ids):
    with store.connect() as db:
        db.executemany('UPDATE events SET history=1 WHERE id=?', [(i,) for i in ids])


def _signal(store, rows):
    batch = [rows.row(rows.when(0, 29)) for _ in range(20)]
    put(store, {}, batch)
    return [r['source_id'] for r in batch]


def stored(store):
    """{id: what the Graph reads of a stored row}, to see that a change changed some."""
    with store.connect() as db:
        return {r[0]: tuple(r)[1:] for r in db.execute('SELECT id,kind,occurred_at,metadata,deleted,history FROM events')}


def _edit(store, rows):
    """History rows rewritten at their source: other people on them, another day. They come back in a live read, as an
    edit does: a page of history only adds the rows a store doesn't have yet."""
    with store.connect() as db:
        kept = [tuple(r) for r in db.execute("SELECT id,occurred_at,metadata,history,source_id FROM events WHERE history=1 AND deleted=0 "
                                             "AND kind='gmail.message' ORDER BY id LIMIT 20")]
    again = []
    while len(again) < len(kept):
        row = rows.row(rows.when(31, 395))
        if row['kind'] == 'gmail.message':
            again.append({**row, 'source_id': kept[len(again)][4]})
    put(store, {}, again)
    return kept


def _move(store, rows):
    """History rows that say something else and stay history: each takes the next one's day and people."""
    with store.connect() as db:
        kept = [tuple(r) for r in db.execute("SELECT id,occurred_at,metadata,history,source_id FROM events WHERE history=1 AND deleted=0 "
                                             "AND kind='gmail.message' ORDER BY id DESC LIMIT 20")]
        db.executemany('UPDATE events SET occurred_at=?,metadata=? WHERE id=?', [(b[1], b[2], a[0]) for a, b in zip(kept, kept[1:])])
    return kept


def _unedit(store, kept):
    with store.connect() as db:
        db.executemany('UPDATE events SET occurred_at=?,metadata=?,history=? WHERE id=?', [(at, meta, history, i) for i, at, meta, history, _ in kept])


def _remove(store, rows):
    """History rows deleted outright (an account's or a Work Fleet's removal): nothing to undo."""
    ids = history_ids(store, 20)
    with store.connect() as db:
        db.executemany('DELETE FROM events WHERE id=?', [(i,) for i in ids])


def _forget(store, rows):
    """The strongest person deleted permanently: never back, so nothing to undo."""
    from machine.graph import core as graph
    with store.connect() as db:
        top = db.execute("SELECT id FROM graph_nodes WHERE kind='person' ORDER BY strength DESC, id LIMIT 1").fetchone()
        if top:
            graph.delete_person(db, top[0], CONFIG, NOW.isoformat())


def _nothing(store, kept):
    pass


def _merge(store, rows):
    from machine.graph import core as graph
    with store.connect() as db:
        top = [r[0] for r in db.execute("SELECT id FROM graph_nodes WHERE kind='person' ORDER BY strength DESC, id LIMIT 2")]
        if len(top) == 2:
            graph.merge(db, top[0], top[1], True, NOW.isoformat(), source='owner')
    return top


def _unmerge(store, top):
    from machine.graph import core as graph
    if len(top) == 2:
        with store.connect() as db:
            graph.unmerge(db, top[0], top[1], NOW.isoformat())


def _split(store, top):
    from machine.graph import core as graph
    if len(top) == 2:
        with store.connect() as db:
            graph.merge(db, top[0], top[1], False, NOW.isoformat(), source='owner')


SAME_ROWS = (_forget, _merge)  # these change people, not stored rows; every other case has to change some
CASES = [
    ('new history rows', _new, _drop),
    ('history rows deleted', _delete, _undelete),
    ('history rows leaving history', _leave, _return),
    ('new signals', _signal, _drop),
    ('history rows edited at their source', _edit, _unedit),
    ('history rows edited, still history', _move, _unedit),
    ('history rows removed outright', _remove, _nothing),
    ('a person deleted permanently', _forget, _nothing),
    ('two people merged, then the merge undone', _merge, _unmerge),
    ('two people merged, then marked not the same', _merge, _split),
]


def run(folder, kind, n, names=(), report=print):
    """Every case (or the named ones) on a fresh store: {case: differences}, empty when equal."""
    folder = Path(folder)
    store, rows = make(folder / 'store', kind, n)
    build(store)
    found = {}
    if kind in ('h', 'g') and not outputs(store).get('mail_hidden'):  # the cases must reach hidden senders too
        found['hidden senders made'] = [('mail_hidden', [], ['none'])]
        report('hidden senders made: none')
    for name, change, undo in CASES:
        if names and name not in names:
            continue
        before = stored(store)
        undo_with = change(store, rows)
        if change not in SAME_ROWS and stored(store) == before:  # a case that changes nothing shows nothing
            found[name + ', rows changed'] = [('events', [], ['none'])]
            report(f'{name}: changed no stored row')
        found[name] = compared(store, folder / 'scratch')
        undo(store, undo_with)
        found[name + ', undone'] = compared(store, folder / 'scratch')
        for case in (name, name + ', undone'):
            report(f'{case}: ' + ('equal' if not found[case] else ', '.join(f'{t} -{len(a)} +{len(b)}' for t, a, b in found[case])))
    return found


if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[1] not in ('h', 'g', 'p'):
        raise SystemExit(__doc__)
    sys.path.insert(0, str(ROOT))
    os.chdir(ROOT)
    # The store's own clock is NOW too, as the rows' dates are: a signal kept today but dated weeks before NOW would be
    # mail that came in late, which a store opened again (scratch) keeps as history (machine/store/core.py)
    from machine import timeutil
    timeutil.pin(NOW)
    with tempfile.TemporaryDirectory(dir=os.environ.get('GRAPH_EQUALITY_DIR')) as folder:
        os.environ['HOME'] = folder
        result = run(folder, sys.argv[1], int(sys.argv[2]), sys.argv[3:])
    raise SystemExit(1 if any(result.values()) else 0)
