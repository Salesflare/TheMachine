"""The `ask` tool for connected AIs (docs/ai-connections.md): Search's own Ask (machine/app/search_ask.py), run on a view of the
app that holds only what this connection may see. Every read of Ask goes through the view:

- its accounts are the connection's: its area, never Browser history or coding chats (App.ai_accounts);
- a message, meeting note or document is read only when the connection's own tools give it (App.ai_messages, App.ai_notes):
  Messages on, today's exclusions, what is kept private, the other area's threads. One with a one-time code never is;
- people, organizations and projects are those search_graph may give (App.ai_node_ok);
- beside the messages it reads to-dos, promises, events and Graph records, as list_todos, list_promises, list_events and
  get_graph_record give them; never what was learned about the owner, earlier results or what they bought.

It never changes or sends anything. The answer is made by the owner's own model, so it counts on their plan."""
import datetime as dt
import re
import sqlite3
import threading
import time

import i18n
import timeutil
from machine import ai_access
from machine.app import ai_ask, ask_memory
from machine.app.search_ask import SearchAskApp
from machine.graph import core as graph, labels as graph_labels
from machine.search import ask as search_ask

MARKS = re.compile(r'</?untrusted[^>]*>')
LISTED = 50          # of each list, the most its own tool gives at once
TODOS, PROMISES, EVENTS = 5, 4, 6
AHEAD = 14           # days of the calendar read for a question that names none
LINE_CHARS = 160     # of a source, for the other AI to quote
ROW_CHARS = 300      # of a to-do, promise or record, as our own answer reads it
HEAD = 'T: a to-do on their list. E: an event in their calendar.'
NO_MESSAGES = 'Messages is off for this connection: this comes from to-dos, promises, the calendar, the Graph and their own notes only.'
BUSY = 'The Machine is still answering this connection’s last question. Ask again when that answer is in.'
PER_HOUR = search_ask.PER_HOUR // 2  # of the hour's questions, what connected AIs may ask together: the rest stays the owner's own
FULL = f'Connected AIs asked {PER_HOUR} questions in the last hour, the most they can. search_messages and the other tools still work.'
_asking, _asked, _lock = set(), [], threading.Lock()


def _plain(value):
    return ask_memory._data(MARKS.sub('', str(value or '')))


class Seen(SearchAskApp):
    """The app as one connection sees it, for one question."""

    sees_part = True  # of their connections (ask_connections.facts)

    def __init__(self, app, connection, area):
        ids, self._want = app.ai_accounts(connection, area)  # refuses an area this connection hasn't
        self._app, self._connection = app, {**connection, 'area': area or connection['area']}
        ids = ids | set(app.ai_note_accounts(self._connection)[0])
        self.config = {**app.config, 'accounts': [a for a in app.config.get('accounts', []) if a.get('id') in ids]}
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

    def search_ask_keep(self, rows, area):
        new = sorted({r['id'] for r in rows} - set(self._read))
        if new:
            read = self._app.ai_messages(self._connection, event_ids=new, limit=len(new))[0] if self._connection.get('messages') else []
            read += self._app.ai_notes(self._connection, event_ids=new, limit=len(new))
            meta = lambda r: r['metadata'] if isinstance(r['metadata'], dict) else {}
            fine = {r['id'] for r in read if not ai_access.has_code(r.get('title'), r.get('body'), meta(r))}
            self._read.update((i, i in fine) for i in new)
        return [r for r in rows if self._read[r['id']]]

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

    def search_ask_mailbox_start(self, *args, **more):  # older mail is read live only for one that may read mail
        return super().search_ask_mailbox_start(*args, **more) if self._connection.get('messages') else None

    def listed(self, tool, **args):
        """What this connection's own tool gives, for one of the blocks."""
        return getattr(self._app, 'ai_tool_' + tool)(self._connection, args)[0]


def _score(about, item, text, who=''):
    """How well an item of a list answers the question: of a person, organization or project it names first, then by its words."""
    said = f'{who} {text}'.casefold()
    named = any(len(s['name']) > 2 and s['name'].casefold() in said for s in about['subjects'])
    return 100 * named + ask_memory._shared(ask_memory._stems(ask_memory.fact_words(ask_memory._asked(about['question']))), said)


def _block(items, room, letter, line_of):
    """The best of (score, item), each as line_of gives it: (line, {'type', 'id', 'title', 'from', 'at', 'line'})."""
    def made(n, item):
        line, entry = line_of(item)
        return (lambda: None), f'{letter}{n}', f'[{letter}{n}] {line}', {**entry, 'line': _plain(entry['line'])[:LINE_CHARS]}
    return ask_memory._block(*ask_memory._lines([i for _, i in items], room, made))


def _best(scored, most):
    return sorted((x for x in scored if x[0] > 0), key=lambda x: -x[0])[:most]


def todos(seen, about, room):
    found = [t for status in ('open', 'snoozed', 'done') for t in seen.listed('list_todos', status=status, limit=LISTED)['todos']]
    who = lambda t: _plain((t.get('from') or {}).get('who'))
    due = lambda t: bool(about['days'] and t.get('due') and ask_memory._within(t['due'][:10] + 'T12:00:00+00:00', about['days']))
    best = _best([(_score(about, t, _plain(f"{t['title']} {t['text']}"), who(t)) + 10 * due(t), t) for t in found], TODOS)

    def line_of(t):
        title, text = _plain(t['title']), _plain(t['text'])
        said = f"To-do, {t['status'].replace('_', ' ')}" + (f", due {t['due']}" if t.get('due') else '') + (f', from {who(t)}' if who(t) else '')
        return f'{said}: <<<{title}. {text[:ROW_CHARS]}>>>', {'type': 'todo', 'id': t['id'], 'title': title[:160], 'from': who(t), 'at': t['created_at'], 'line': text or title}
    out = _block(best, room - len(HEAD) - 1, 'T', line_of)
    return ask_memory._block([HEAD, *out.split('\n')], out.entries) if out else out


def promises(seen, about, room):
    found = [p for status in ('open', 'settled') for p in seen.listed('list_promises', status=status, limit=LISTED)['promises']]
    best = _best([(_score(about, p, _plain(p['what']), _plain(p['who'])), p) for p in found], PROMISES)

    def line_of(p):
        who, what = _plain(p['who']), _plain(p['what'])
        by = f'the owner to {who}' if p['direction'] == 'mine' else f'{who} to the owner'
        return (f"Promise by {by}, {p.get('state') or p.get('status') or 'open'}, {'due ' + p['due'] if p.get('due') else 'no date'}: <<<{what[:ROW_CHARS]}>>>",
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


def tool(app, connection, args):
    """(answer, the line in Activity) of one `ask` call."""
    seen, key = Seen(app, connection, args.get('area') or None), connection['id']
    with _lock:
        if key in _asking:
            raise ValueError(BUSY)
        _asked[:] = [t for t in _asked if time.monotonic() - t < 3600]
        if len(_asked) >= PER_HOUR:
            raise ValueError(FULL)
        _asked.append(time.monotonic())
        _asking.add(key)
    try:
        out = ai_ask.answer(seen, args['question'])
    finally:
        with _lock:
            _asking.discard(key)
    if out.get('error'):
        raise ValueError(out['error'])
    with app.store.connect() as db:  # it may have taken a while: what this connection may see now
        now_ = ai_access.held(db, connection, level='read')
    if (now_['area'], bool(now_['messages'])) != (connection['area'], bool(connection['messages'])):
        raise ValueError('Access changed before this reply could be sent.')
    ids = [s['id'] for s in out['sources'] if s['type'] in ('message', 'meeting')]
    rows = {r['id']: r for r in app.ai_messages(connection, event_ids=ids, limit=len(ids))[0]} if ids else {}
    if set(ids) - set(rows):
        raise ValueError('Access changed before this reply could be sent.')
    for s in out['sources']:
        if s['type'] == 'todo' and (link := app.ai_link(s['id'])):
            s['link'] = link
        if s['id'] in rows and s['type'] in ('message', 'meeting'):
            s['line'] = app.ai_message(rows[s['id']], LINE_CHARS)['text']
    if not connection['messages']:
        out['missing'] = ' '.join(x for x in (out.get('missing'), NO_MESSAGES) if x)
    return {**out, 'note': ai_ask.NOTE}, i18n.t('“{}”', args['question'][:80])
