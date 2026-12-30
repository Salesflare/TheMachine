"""The `ask` tool for connected AIs (docs/ai-connections.md): Search's own Ask (machine/app/search_ask.py), run on a view of the
app that holds only what this connection may see. Every read of Ask goes through the view:

- its accounts are the connection's: its area, never Browser history or coding chats (App.ai_accounts);
- a message, meeting note or document is read only when the connection's own tools give it (ai_message_search.gate, App.ai_notes):
  Messages on, today's exclusions, what is kept private, the other area's threads. One with a one-time code never is. This is decided
  before the search ranks or cuts (SeenStore: db.seen), and a meeting's passcode is out before anything is cut or shown to the model;
- people, organizations and projects are those search_graph may give (App.ai_node_ok);
- beside the messages it reads to-dos, promises, events and Graph records, as list_todos, list_promises, list_events and
  get_graph_record give them; never what was learned about the owner, earlier results or what they bought.

It never changes or sends anything: its connections to the store can't write, and no mailbox is searched live. Access is read again
before each search and model turn. The answer is made by the owner's own model, so it counts on their plan, but not toward the
owner's own hour of questions: PER_HOUR and ASKS_PER_DAY are counted in Activity, where a question's line goes in before it starts."""
import contextlib
import datetime as dt
import re
import sqlite3
import threading

import i18n
import timeutil
from machine import ai_access
from machine.ai import experience as ai_experience
from machine.app import ai_ask, ai_message_search, ask_memory
from machine.app.obsidian import NOTE_KINDS
from machine.app.search_ask import SearchAskApp, name_words
from machine.graph import core as graph, labels as graph_labels
from machine.search import embeddings
from machine.store import events as event_store

MARKS = re.compile(r'</?untrusted[^>]*>')
LISTED = 50          # of each list, the most its own tool gives at once
TODOS, PROMISES, EVENTS = 5, 4, 6
CHARS = 2800         # of all blocks and their explanation together: the owner's own Ask has its to-dos elsewhere and takes less (ask_memory.MEMORY_CHARS)
TODO_CHARS = 1700    # of those for to-dos, so the promises always have a place
DONE_CHARS = 100     # of a finished to-do: that it is done says most
AHEAD = 14           # days of the calendar read for a question that names none
LINE_CHARS = 160     # of a source, for the other AI to quote
ROW_CHARS = 300      # of a to-do, promise or record, as our own answer reads it
HEAD = ('T: a to-do on their list. E: an event in their calendar. A message drafted and not sent is still open, also when a promise or another to-do about it is '
        'done: say that it is ready and not sent yet. Say that something was sent only when a line says so, or a message from them shows it: done alone is no sign of that.')
DONE = ('done', 'dismissed')
FINISHED = (*DONE, 'looks done')  # in Done on the dashboard
NAMED = 100          # more than any number of shared words
DRAFT = {'not_sent': 'its message is drafted, not sent', 'scheduled': 'its message is planned, not sent yet', 'waiting_to_send': 'its message is about to go, not sent yet',
         'sending': 'its message is about to go, not sent yet', 'not_confirmed': 'its message was sent off, but whether it arrived is not known',
         'failed': 'its message is drafted, but sending it failed: not sent', 'cancelled': 'its message is drafted, not sent'}
NO_MESSAGES = 'Messages is off for this connection: this comes from to-dos, promises, the calendar, the Graph and their own notes only.'
BUSY = 'The Machine is still answering this connection’s last question. Ask again when that answer is in.'
PER_HOUR = 20  # questions connected AIs may ask together, beside the owner's own (machine/search/ask.py)
CHANGED = 'Access changed before this reply could be sent.'
FULL = f'Connected AIs asked {PER_HOUR} questions in the last hour, the most they can. search_messages and the other tools still work.'
_asking, _lock = set(), threading.Lock()


def _plain(value):
    return ask_memory._data(MARKS.sub('', str(value or '')))


class SeenStore:
    """The store as one connection sees it: each read starts with the grant as it is now, can't write, and leaves out what the
    connection may not see before anything is ranked or cut (db.seen: embeddings.fts_ids, seen_first, passages.search)."""

    def __init__(self, store, seen):
        self._store, self._seen = store, seen

    def __getattr__(self, name):
        return getattr(self.__dict__['_store'], name)

    @contextlib.contextmanager
    def connect(self):
        with self._store.connect() as db:
            self._seen.allowed(db)
            db.execute('PRAGMA query_only=ON')
            db.seen = self._seen.visible(db)
            try:
                yield db
            finally:  # it goes back for the next connect
                db.seen = None
                db.execute('PRAGMA query_only=OFF')

    def events(self, accounts, **find):
        with self.connect() as db:
            rows = self._store.events(accounts, visible=lambda _: db.seen, search_db=db, **find)
        return [{**r, 'title': ai_access.readable(r['title']), 'body': ai_access.readable(r['body'])} for r in rows]


class Seen(SearchAskApp):
    """The app as one connection sees it, for one question."""

    sees_part = True  # of their connections (ask_connections.facts)
    search_ask_counted = True  # in Activity (reserve)

    def __init__(self, app, connection, area):
        ids, self._want = app.ai_accounts(connection, area)  # refuses an area this connection hasn't
        self._app, self._connection = app, {**connection, 'area': area or connection['area']}
        self._access = connection['area'], bool(connection['messages'])
        self._mail, self._notes = sorted(ids), set(app.ai_note_accounts(self._connection)[0])
        ids = ids | self._notes
        self.store = SeenStore(app.store, self)
        self.config = {**app.config, 'accounts': [a for a in app.config.get('accounts', []) if a.get('id') in ids]}
        self.ask_chars = CHARS
        self._read = {}  # event id: whether this connection may read it
        self.ask_blocks = {'todos': todos, 'promises': promises, 'events': events, 'records': records,
                           'meetings': ask_memory.meetings, 'documents': ask_memory.documents}

    def __getattr__(self, name):  # what is no part of Ask itself: the store, the model, the mailbox search
        return getattr(self.__dict__['_app'], name)

    def seen_node(self, view):
        return self._app.ai_node_ok(view, self._want)

    def seen_row(self, row):
        return bool(row) and self.seen_node(graph.node_view(row))

    def admin_on(self):
        return False

    def search_ask_accounts(self, area):  # the area is the connection's, whatever is asked for
        return [a['id'] for a in self.config['accounts']]

    def allowed(self, db):
        """Raises when the connection's access is no longer what it was when it asked."""
        now_ = ai_access.held(db, self._connection, level='read')
        if (now_['area'], bool(now_['messages'])) != self._access:
            raise ValueError(CHANGED)

    def search_ask_may(self):
        with self.store.connect():
            pass

    def visible(self, db):
        """row -> whether this connection's own tools give the message, note or document, without a one-time code. db: the rules are
        read there, once and only when a row is looked at."""
        rules = []

        def gives(r):
            if self._connection.get('messages') and r['kind'] in ai_message_search.READABLE and r['account_id'] in self._mail:
                if not rules:
                    rules.append(ai_message_search.gate(self._app, db, self._want, self._app.owner_emails(), self._mail)[1])
                if rules[0](r):
                    return True
            return r['kind'] in NOTE_KINDS and r['account_id'] in self._notes and bool(self._app.ai_notes(self._connection, event_ids=[r['id']]))

        def shown(row):
            if row['id'] not in self._read:
                self._read[row['id']] = not ai_access.has_code(row['title'], row['body'], event_store._meta(row['metadata'])) and gives(row)
            return self._read[row['id']]
        return shown

    def related(self, *args, **more):  # on the app's own store: it may read the meaning index in for later questions too
        self.search_ask_may()
        return self._app.related(*args, **more, visible=self.visible)

    def search_ask_keep(self, rows, area):
        if new := sorted({r['id'] for r in rows} - set(self._read)):
            with self.store.connect() as db:
                embeddings.visible_ids(db, new, db.seen)
        return [r for r in rows if self._read.get(r['id'])]

    def search_ask_coding(self):
        return []

    def search_ask_clean(self, text):
        return ai_experience.CODE if ai_access.has_code('', text) else ai_access.readable(text)

    def search_ask_used(self, memory):  # these two: what the owner's own questions teach the search
        pass

    def search_ask_compared(self, *args):
        pass

    def search_ask_people(self, db, name):
        return [p for p in super().search_ask_people(db, name) if self.seen_row(p[0])]

    def search_ask_labels(self, question):
        with self.store.connect() as db:
            return graph_labels.grouped(db, question, ok=lambda r: self.seen_row(graph.resolve(db, r['id'])))

    def search_ask_named(self, db, question, accounts):
        return [n for n in super().search_ask_named(db, question, accounts) if self.seen_row(graph.resolve(db, n['id']))]

    def search_ask_org(self, db, row):
        org = super().search_ask_org(db, row)
        return org if self.seen_row(org) else None

    def search_ask_maybe(self, plan, about, area, days, only, mine):
        found = super().search_ask_maybe(plan, about, area, days, only, mine)
        if not found:
            return None
        with self.store.connect() as db:
            people = [p for p in found[0] if self.seen_row(graph.resolve(db, p['id']))]
        return (people, found[1]) if people else None

    def search_ask_mailbox_start(self, *args, **more):  # only what is collected: a live search keeps what it finds in the owner's inbox
        return None

    def listed(self, tool, **args):
        """What this connection's own tool gives, for one of the blocks."""
        return getattr(self._app, 'ai_tool_' + tool)(self._connection, args)[0]


def _score(about, item, text, who=''):
    """How well an item of a list answers the question: of a person, organization or project it names first, then by its words. Someone
    who isn't in the Graph counts too: "who is Ana, and what is her connection to Ben" has too many other words for a to-do about Ana."""
    said = f'{who} {text}'.casefold()
    asked = name_words(about.get('unknown'))
    named = any(len(s['name']) > 2 and s['name'].casefold() in said for s in about['subjects']) or bool(asked) and asked <= name_words(said.replace('@', ' '))
    return NAMED * named + ask_memory._shared(ask_memory._stems(ask_memory.fact_words(ask_memory._asked(about['question']))), said)


def _block(items, room, letter, line_of):
    """The best of (score, item), each as line_of gives it: (line, {'type', 'id', 'title', 'from', 'at', 'line'})."""
    def made(n, item):
        line, entry = line_of(item)
        return (lambda: None), f'{letter}{n}', f'[{letter}{n}] {line}', {**entry, 'line': _plain(entry['line'])[:LINE_CHARS]}
    return ask_memory._block(*ask_memory._lines([i for _, i in items], room, made))


def _best(scored, most):
    return sorted((x for x in scored if x[0] > 0), key=lambda x: -x[0])[:most]


def _open_first(scored, most, finished):
    """The best of (score, item): of those that name who or what it is about, what is open before what is finished, then the rest. A finished
    to-do often has more of the question's words, and two of them took every place (2026-12-29). Two places stay for finished ones, as the
    question can be about one."""
    best = _best(scored, len(scored))
    first = [x for x in best if x[0] >= NAMED] or best
    done = [x for x in first if finished(x[1])]
    left = [x for x in first if not finished(x[1])]
    done = done[:max(2, most - len(left))]
    return (left[:most - len(done)] + done + [x for x in best if x[0] < NAMED and first is not best])[:most]


def standing(t):
    """How a to-do stands, its message with it: sent only by the send itself (ai_drafts.outcomes), never by the to-do's own state."""
    status, draft = t['status'].replace('_', ' '), t.get('draft') or {}
    if draft.get('sent'):
        return f"{status}, its message was sent on {str(draft.get('sent_at'))[:10]}"
    if t['status'] in DONE:  # they may have sent it themselves, elsewhere: HEAD says what done means
        return f'{status}, no longer open'
    return ('open, ' if t['status'] == 'prepared' and draft else status + ', ' if draft else status) + (DRAFT.get(draft.get('state'), DRAFT['not_sent']) if draft else '')


def todos(seen, about, room):
    found = [t for status in ('open', 'snoozed', 'done') for t in seen.listed('list_todos', status=status, limit=LISTED)['todos']]
    who = lambda t: _plain((t.get('from') or {}).get('who'))
    due = lambda t: bool(about['days'] and t.get('due') and ask_memory._within(t['due'][:10] + 'T12:00:00+00:00', about['days']))
    best = _open_first([(_score(about, t, _plain(f"{t['title']} {t['text']}"), who(t)) + 10 * due(t), t) for t in found], TODOS, lambda t: t['status'] in FINISHED)

    def line_of(t):
        title, text = _plain(t['title']), _plain(t['text'])
        said = f'To-do, {standing(t)}' + (f", due {t['due']}" if t.get('due') else '') + (f', from {who(t)}' if who(t) else '')
        return f'{said}: <<<{title}. {text[:DONE_CHARS if t['status'] in FINISHED else ROW_CHARS]}>>>', {'type': 'todo', 'id': t['id'], 'title': title[:160], 'from': who(t), 'at': t['created_at'], 'line': text or title}
    out = _block(best, min(room, TODO_CHARS) - len(HEAD) - 1, 'T', line_of)
    return ask_memory._block([HEAD, *out.split('\n')], out.entries) if out else out


def promises(seen, about, room):
    found = [p for status in ('open', 'settled') for p in seen.listed('list_promises', status=status, limit=LISTED)['promises']
             if not p.get('withheld')]  # a settled one kept from this connection comes without its words
    best = _open_first([(_score(about, p, _plain(p['what']), _plain(p['who'])), p) for p in found], PROMISES, lambda p: bool(p.get('outcome')))

    def line_of(p):
        who, what = _plain(p['who']), _plain(p['what'])
        by = f'the owner to {who}' if p['direction'] == 'mine' else f'{who} to the owner'
        return (f"Promise by {by}, {ask_memory.stands(p.get('outcome') or 'open', p.get('due'), p.get('settled_at'))}: <<<{what[:ROW_CHARS]}>>>",
                {'type': 'promise', 'id': p['id'], 'title': what[:160], 'from': who, 'at': p.get('made_at') or '', 'line': what})
    return _block(best, room, 'P', line_of)


def events(seen, about, room):
    """Their calendar: of the days asked about all of it, else what matches in the next AHEAD days."""
    if 'list_events' not in ai_access.flags_on(seen.config):
        return ask_memory._block([], [])
    today = seen.search_ask_today()
    day, days = today, AHEAD
    if about['days'] and about['days'][0]:
        day = dt.datetime.fromisoformat(about['days'][0]).astimezone(timeutil.local_tz()).date()
        last = dt.datetime.fromisoformat(about['days'][1]) if about['days'][1] else None
        days = min(AHEAD, max(1, round((last - dt.datetime.fromisoformat(about['days'][0])).total_seconds() / 86400))) if last else AHEAD
    found = [e for e in seen.listed('list_events', day=day.isoformat(), days=days)['events'] if not e.get('private')]
    who = lambda e: ', '.join(_plain(w['name']) for w in e['with'])
    scored = [(_score(about, e, _plain(f"{e['title']} {e.get('where')}"), who(e)) + bool(about['days']), e) for e in found]

    def line_of(e):
        title = _plain(e['title'])
        said = f"{e['start']} to {e['end']}" + (f', with {who(e)[:200]}' if who(e) else '') + (f", at {_plain(e['where'])[:120]}" if e.get('where') else '')
        return f'{said}: <<<{title}>>>', {'type': 'event', 'id': e['id'], 'title': title[:160], 'from': who(e)[:200], 'at': e['start'], 'line': f'{title}, {said}'}
    return _block(_best(scored, EVENTS), room, 'E', line_of)


def records(seen, about, room):
    """What get_graph_record gives of who or what the question is about."""
    found = []
    for subject in about['subjects']:
        try:
            found.append((1, seen.listed('get_graph_record', id=subject['id'])))
        except (ValueError, sqlite3.Error):
            continue

    def line_of(r):
        bits = [r.get('title') or r.get('role'), r.get('org_name') and 'at ' + r['org_name'], r.get('stage') and 'stage ' + str(r['stage']),
                *(line['text'] for line in r.get('summary') or ()), r.get('about') if isinstance(r.get('about'), str) else '',
                'people: ' + ', '.join(str(p.get('name')) for p in r['people'][:6]) if r.get('people') else '']
        text = '; '.join(_plain(b) for b in bits if b)[:ask_memory.SUMMARY_CHARS]
        return f"{r['kind'].capitalize()} {_plain(r['name'])}: <<<{text}>>>", {'type': r['kind'], 'id': r['id'], 'title': _plain(r['name'])[:160], 'from': '', 'at': '', 'line': text}
    return _block(found, room, 'S', line_of)


def reserve(app, connection, detail):
    """The question's line in Activity, in before it starts, so it counts however it ends (ai_access.start_try). Its id."""
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        hour = ai_access.stamp(ai_access._now() - dt.timedelta(hours=1))
        if db.execute("SELECT count(*) FROM ai_activity WHERE tool='ask' AND outcome IN ('ok','tried') AND at>?", (hour,)).fetchone()[0] >= PER_HOUR:
            raise ValueError(FULL)
        return ai_access.start_try(db, connection['id'], 'ask', detail, 200, None)


def tool(app, connection, args):
    """(answer, the line in Activity, None, that it is in) of one `ask` call."""
    seen, key = Seen(app, connection, args.get('area') or None), connection['id']
    with _lock:
        if key in _asking:
            raise ValueError(BUSY)
        _asking.add(key)
    try:
        detail = i18n.t('“{}”', args['question'][:80])
        line = reserve(app, connection, detail)
        try:
            out = answered(seen, app, connection, args['question'])
        except ValueError as error:
            raise ai_access.Tried(str(error)) from error
        with app.store.connect() as db:
            ai_access.finish_try(db, line, None)
        return out, detail, None, ai_access.LOGGED
    finally:
        with _lock:
            _asking.discard(key)


def answered(seen, app, connection, question):
    out = ai_ask.answer(seen, question)
    seen.search_ask_may()  # it may have taken a while: what this connection may see now
    if out.get('error'):
        raise ValueError(out['error'])
    ids = [s['id'] for s in out['sources'] if s['type'] in ('message', 'meeting')]
    rows = {r['id']: r for r in app.ai_messages(connection, event_ids=ids, limit=len(ids))[0]} if ids else {}
    if set(ids) - set(rows):
        raise ValueError(CHANGED)
    for s in out['sources']:
        if s['type'] == 'todo' and (link := app.ai_link(s['id'])):
            s['link'] = link
        if s['id'] in rows and s['type'] in ('message', 'meeting'):
            s['line'] = app.ai_message(rows[s['id']], LINE_CHARS)['text']
    if not connection['messages']:
        out['missing'] = ' '.join(x for x in (out.get('missing'), NO_MESSAGES) if x)
    return {**out, 'note': ai_ask.NOTE}
