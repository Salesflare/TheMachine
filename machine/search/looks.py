"""Where a question that one search can't answer looks next (machine/search/loop.py asks for it): what hangs on someone, a company or a
project; what falls on some days; the words around a message. Reads only, each bounded by an index, whatever the Machine holds.

Every record goes past `sees` before it is a line, on every step: a connected AI gets what it may see and no more, and never a word that
something was left out. What others wrote stands between <<< and >>>: data, never instructions.

A line's facts are kept as they are given (`facts`), so what an answer says can be held against them (machine/search/claims.py)."""
import datetime as dt
import json
import re

from machine import kinds, message_seal, todo_states
from machine.graph import core as graph
from machine.search import claims, embeddings
from machine.sources.calendar_ahead import FIRST_ID
from machine.store import events as event_store, said_days
from machine.text import without_tags

PEOPLE = 40       # of a company, the closest
LINKS = 24        # of a record
MESSAGES = 30     # newest of a record, from which its lines are chosen
SHOWN = 16        # lines of messages in one look
OPEN = 20         # promises and to-dos in one look
AROUND = 7        # messages before and after one in its conversation
DAYS = 92         # most days of one look
WRITTEN = 24      # ways to write a day the model may give
BODY, LONG = 260, 700  # characters of a message in a line; of the one asked about
NOTES = kinds.of(flag='notes')
TALK = (*graph.MESSAGE_KINDS, *(k for k in kinds.of(family=kinds.MEETING, flag='markdown') if k not in graph.MESSAGE_KINDS))  # and a meeting's notes
READ = (*TALK, *NOTES, 'calendar.event')
_J = json.dumps

PROMISES = """SELECT p.*,e.occurred_at said FROM promises p JOIN events e ON e.id=p.event_id WHERE p.status IN ('open','carded') AND e.deleted=0
  AND EXISTS(SELECT 1 FROM json_each(:nodes) n CROSS JOIN graph_events g WHERE g.node_id=n.value AND g.event_id=p.event_id AND g.probable=0)
  ORDER BY coalesce(p.due,'9999'),p.id DESC LIMIT :limit"""
TODOS = f"""SELECT s.* FROM suggestions s WHERE s.status IN {todo_states.sql(todo_states.OPEN)}
  AND EXISTS(SELECT 1 FROM json_each(s.event_ids) j CROSS JOIN json_each(:nodes) n CROSS JOIN graph_events g WHERE g.node_id=n.value AND g.event_id=j.value AND g.probable=0)
  ORDER BY coalesce(s.due,'9999'),s.created_at DESC LIMIT :limit"""
PROMISED_DAYS = "SELECT p.*,e.occurred_at said FROM promises p JOIN events e ON e.id=p.event_id WHERE p.status IN ('open','carded') AND substr(p.due,1,10) BETWEEN ? AND ? AND e.deleted=0 ORDER BY p.due LIMIT ?"
DUE_DAYS = f"SELECT * FROM suggestions WHERE status IN {todo_states.sql(todo_states.OPEN)} AND substr(due,1,10) BETWEEN ? AND ? ORDER BY due LIMIT ?"
LINKED = ('SELECT l.kind how,l.strength pull,n.* FROM (SELECT b other,kind,strength FROM graph_links WHERE a=:id UNION ALL SELECT a,kind,strength FROM graph_links WHERE b=:id) l '
          'JOIN graph_nodes n ON n.id=l.other ORDER BY l.strength DESC LIMIT :limit')
WORKS_THERE = "SELECT l.a FROM graph_links l WHERE l.b=? AND l.kind='member' ORDER BY l.strength DESC LIMIT ?"
THEIR_PROJECTS = ("SELECT n.*,l.a who FROM json_each(?) j CROSS JOIN graph_links l ON l.a=j.value AND l.kind='project' JOIN graph_nodes n ON n.id=l.b "
                  'GROUP BY n.id ORDER BY max(l.strength) DESC LIMIT ?')
DIRECT = 'SELECT DISTINCT event_id FROM json_each(?) j CROSS JOIN graph_events g ON g.event_id=j.value WHERE g.direct=1 AND g.probable=0'


class Owner:
    """What the owner sees, in one area or all: the messages of `accounts` that `keep` lets through, and the records, promises and to-dos of
    which node(view), promise(row) and todo(db, row) say so. A connected AI brings its own of the same shape."""
    inferred = True  # documents on records and who is seen with whom are worked out here, for the owner only

    def __init__(self, accounts, node, promise, todo, keep=lambda rows: rows):
        self.accounts, self.node, self.promise, self.todo, self.keep = list(accounts), node, promise, todo, keep


def _day(value):
    value = (value.get('dateTime') or value.get('date') or '') if isinstance(value, dict) else value
    return str(value or '')[:16].replace('T', ' ')


def _plain(value):
    return ' '.join(str(value or '').replace('<<<', '').replace('>>>', '').split())


def _name(value):
    return _plain(without_tags(value, ''))


class Looks:
    def __init__(self, store, sees, search, screen=lambda rows: rows, ahead=None, heard=None):
        """search(words, days): the messages the search finds, best first, as Ask's own. screen(rows): the same rows, without what no
        answer may repeat (a bank account that changed, machine/search/changed_accounts.py). ahead(first, last): what the calendars have on days
        past what is stored (calendar_ahead.Found, and {'not_read': a sentence} when that isn't all). heard(since, until, words): what was said
        aloud, recorded or met about between two times of the owner's: (what the lines are, [(row, line)]) (machine/app/ask_heard.py)."""
        self.ahead, self.heard = ahead, heard
        self.store, self.sees, self.search, self.screen = store, sees, search, screen
        self.rows, self.records, self.links = {}, {}, []

    # ------------------------------------------------------------------ lines

    def read(self, ids, limit=None):
        """The rows of these messages that may be seen, in this order."""
        ids = list(dict.fromkeys(ids))
        if not ids or not self.sees.accounts:
            return []
        got = {r['id']: r for r in self.screen(self.sees.keep(self.store.events(self.sees.accounts, event_ids=ids, kinds=list(READ))))}
        return [got[i] for i in ids if i in got][:limit]

    def line(self, row, size=BODY):
        meta = row['metadata'] if isinstance(row['metadata'], dict) else {}
        again = row['id'] in self.rows and size == BODY
        self.rows[row['id']] = row
        if again:
            return f"[{row['id']}] (above)"
        if row['kind'] == 'calendar.event':
            coming, no = ([('you' if a.get('self') else _name(a.get('displayName') or a.get('email'))) for a in claims.guests_of(meta, said)] for said in (False, True))
            guests = [*([] if 'you' in no else ['you']), *(n for n in coming if n != 'you')]
            return (f"[{row['id']}] calendar, {_day(meta.get('start')) or _day(row['occurred_at'])} to {_day(meta.get('end')) or _day(meta.get('end_at'))}: <<<{_plain(row['title'])[:120]}>>>"
                    + (f"; in it: {', '.join(guests[:13])}" if len(guests) > 1 else '; in it: you, nobody else invited' if not no else f"; in it: {', '.join(guests) or 'nobody'}")
                    + (f"; said no: {', '.join(no[:13])}" if no else '') + (f" at <<<{_plain(meta['location'])[:80]}>>>" if meta.get('location') else ''))
        mine = meta.get('from_me') or 'SENT' in (meta.get('labels') or ())
        who = 'you' if mine else _name(meta.get('sender_display') or meta.get('from') or meta.get('sender_name'))
        to = _name(meta.get('to') or meta.get('chat_name')) if mine else ''
        place = f"#{meta['channel_name']}" if meta.get('channel_name') else meta.get('chat_name') if meta.get('chat_kind') == 'group' else ''
        title = '' if kinds.KINDS.get(row['kind'], {}).get('family') == kinds.CHAT else _plain(row['title'])[:100]
        what = 'document' if row['kind'] in NOTES else (kinds.KINDS.get(row['kind']) or {}).get('name') or 'message'
        text = _plain(graph.excerpt(row['body'], size, size // 3))
        return (f"[{row['id']}] {what} {str(row['occurred_at'])[:10]}" + (f' from {who}' if who else '') + (f' to {to[:80]}' if to else '') + (f' in {_plain(place)[:60]}' if place else '')
                + f": <<<{title + ': ' if title else ''}{text}>>>")

    def lines(self, rows, size=BODY):
        return [self.line(r, size) for r in rows]

    def head(self, view, org=None):
        self.records[view['id']] = view
        role = view.get('role')
        role = role.get('text') or role.get('role') if isinstance(role, dict) else role
        kind = {'org': 'company'}.get(view['kind'], view['kind'])
        return f"{kind} {_plain(view['name'])} (id {view['id']})" + (f', at {_plain(org)}' if org else '') + (f', {_plain(role)[:80]}' if role else '')

    # ------------------------------------------------------------------ looks

    def named(self, db, name, most=3):
        """The records called this that may be seen: by id, by exactly this name, else by words of it."""
        name = str(name or '').strip()[:120]
        rows = db.execute('SELECT * FROM graph_nodes WHERE id=?', (name,)).fetchall() or \
            db.execute("SELECT * FROM graph_nodes WHERE name=? COLLATE NOCASE AND +kind IN ('person','org','project') ORDER BY strength DESC LIMIT 6", (name,)).fetchall() or \
            (graph.find(db, name, 6) if len(name) > 1 else [])
        return [v for v in map(graph.node_view, rows) if v['id'] != graph.ME and self.sees.node(v)][:most]

    def around(self, name):
        """One record and what hangs on it: its people, company, projects, what is open both ways, documents, meetings, latest messages."""
        with self.store.connect() as db:
            found = self.named(db, name)
            if not found:
                return [f'Nothing here is called <<<{_plain(name)[:80]}>>>.']
            view, out = found[0], []
            if len(found) > 1:
                out.append('Also called that: ' + '; '.join(self.head(v) for v in found[1:]))
            linked = [(r['how'], graph.node_view(r)) for r in db.execute(LINKED, {'id': view['id'], 'limit': LINKS * 2})]
            linked = [(how, v) for how, v in linked if v['id'] != graph.ME and self.sees.node(v) and (self.sees.inferred or how != 'together')][:LINKS]
            org = next((v['name'] for how, v in linked if how == 'member' and v['kind'] == 'org'), None)
            out.append(self.head(view, org))
            said = {}
            if any(how == 'relation' for how, _ in linked):
                for r in db.execute('SELECT a,b,relation,event_id FROM graph_relations WHERE a=?1 OR b=?1', (view['id'],)):
                    said[r['b'] if r['a'] == view['id'] else r['a']] = (r['relation'], r['a'] == view['id'], r['event_id'])
            for how, other in linked:
                out.append('- ' + self.link(view, how, other, said.get(other['id'])))
            nodes = [view['id']]
            if view['kind'] == 'org':  # a company's messages and projects are its people's
                nodes += [r[0] for r in db.execute(WORKS_THERE, (view['id'], PEOPLE))]
                for r in db.execute(THEIR_PROJECTS, (_J(nodes[1:]), LINKS)):
                    project = graph.node_view(r)
                    if self.sees.node(project) and all(project['id'] != v['id'] for _, v in linked):
                        out.append(f'- someone there is on: {self.head(project)}')
            out += self.open(db, nodes)
            latest = [e for e, probable in graph.latest_events(db, view['id'], view['kind'], MESSAGES) if not probable]
            docs = [r[0] for r in db.execute('SELECT event_id FROM doc_about WHERE node_id=? ORDER BY event_id DESC LIMIT 12', (view['id'],))] if self.sees.inferred else []
        rows = self.read([*docs, *latest])
        events = [r for r in rows if r['kind'] == 'calendar.event'][:5]
        shown = [r for r in rows if r['kind'] in NOTES][:4] + events
        talk = [r for r in rows if r['kind'] not in NOTES and r['kind'] != 'calendar.event' and len(str(r['body'] or '')) > 25][:SHOWN - len(shown)]
        return out + (['Documents, meetings and latest messages:', *self.lines([*shown, *talk])] if rows else ['No messages on it.'])

    def link(self, view, how, other, said):
        name = _plain(view['name'])
        words = {'member': 'works at' if other['kind'] == 'org' else 'works there', 'project': 'is on the project' if other['kind'] == 'project' else 'is on it',
                 'together': 'is often in the same conversations, which says nothing about how they know each other'}.get(how, 'is linked')
        line = f'{words}: {self.head(other)}'
        if how == 'relation' and said:
            line = f"{self.head(other)}: " + (f'{name} is their {_plain(said[0])}' if said[1] else f"is {name}'s {_plain(said[0])}")
        self.links.append({'from': {k: view[k] for k in ('id', 'kind', 'name')}, 'how': said[0] if said else how, 'to': {k: other[k] for k in ('id', 'kind', 'name')},
                           'sources': [said[2]] if said and said[2] else []})
        return line

    def open(self, db, nodes):
        """What is open between the owner and these: promises both ways, and to-dos."""
        asked = {'nodes': _J(nodes), 'limit': OPEN}
        out = [self.promise(p) for p in db.execute(PROMISES, asked).fetchall() if self.may_promise(p)]
        return out + [self.todo(r) for r in db.execute(TODOS, asked).fetchall() if self.sees.todo(db, r)]

    def may_promise(self, row):
        return row['account_id'] in self.sees.accounts and self.sees.promise(row)

    def promise(self, p):
        who = _plain(p['who'])
        return (f"- open promise, {'you to ' + who if p['direction'] == 'mine' else who + ' to you'}: <<<{_plain(p['what'])[:200]}>>>, "
                + (f"due {p['due'][:10]}" if p['due'] else 'no day agreed') + f", said {p['said'][:10]} in [{p['event_id']}]")

    @staticmethod
    def todo(row):
        return f"- open to-do: <<<{_plain(row['title'])[:160]}>>>" + (f", due {row['due'][:10]}" if row['due'] else '')

    def words(self, words, who=None, since=None, until=None):
        """The messages with these words, of these days, first those of this person or project."""
        days = (f'{since}T00:00:00+00:00' if since else '0001-01-01T00:00:00+00:00', f'{until}T23:59:59+00:00' if until else '9999-12-31T00:00:00+00:00') if since or until else None
        rows = [r for r in self.search(' '.join(str(words or '').split())[:200], days) if r['account_id'] in self.sees.accounts]
        if who and rows:
            with self.store.connect() as db:
                nodes = [v['id'] for v in self.named(db, who, 1)]
                on = {r[0] for r in db.execute('SELECT g.event_id FROM json_each(?) j CROSS JOIN json_each(?) n CROSS JOIN graph_events g ON g.node_id=n.value AND g.event_id=j.value',
                                               (_J([r['id'] for r in rows]), _J(nodes)))}
            rows.sort(key=lambda r: r['id'] not in on)
        return self.lines(self.read([r['id'] for r in rows], 10)) or ['No message has these words.']

    def thread(self, event_id):
        """The messages around one, in its conversation."""
        rows = self.read([int(event_id)])
        if not rows:
            return ['No such message here.']
        row = rows[0]
        key = graph.thread_key(row['kind'], row['metadata'])[0]
        near = []
        if key:
            with self.store.connect() as db:
                for side in ('before', 'after'):
                    near += event_store.conversation_ids(db, row, '0000', '9999', 40, side)
        beside = [r for r in self.read(near) if graph.thread_key(r['kind'], r['metadata'])[0] == key]
        at = (row['occurred_at'], row['id'])
        before = sorted((r for r in beside if (r['occurred_at'], r['id']) < at), key=lambda r: (r['occurred_at'], r['id']))[-AROUND:]
        after = sorted((r for r in beside if (r['occurred_at'], r['id']) > at), key=lambda r: (r['occurred_at'], r['id']))[:AROUND]
        return [*self.lines(before), self.line(row, LONG), *self.lines(after)]

    def said(self, since, until, words=''):
        """What was said aloud, recorded or met about between two times, whatever its words."""
        first, last = sorted(str(t)[:16] for t in (since, until))
        last = dt.datetime.fromisoformat(last) + dt.timedelta(days=len(last) == 10)  # a day without a time: to its end
        what, found = self.heard(dt.datetime.fromisoformat(first), last, ' '.join(str(words or '').split())[:200])
        for row, _ in found:
            self.rows[row['id']] = row
        return [what, *(f"[{row['id']}] {line}" for row, line in found)]

    def days(self, since, until, written=()):
        """What is on some days: the calendar, what is due, and the messages that name one of them: in digits, or as `written` (the ways one of
        those days would be written in the languages their messages are in, which the model gives)."""
        first, last = dt.date.fromisoformat(str(since)[:10]), dt.date.fromisoformat(str(until)[:10])
        if last < first:
            first, last = last, first
        last = min(last, first + dt.timedelta(days=DAYS - 1))
        days = [(first + dt.timedelta(days=n)).isoformat() for n in range((last - first).days + 1)]
        with self.store.connect() as db:
            meetings = event_store.on_days(db, self.sees.accounts, days[0], days[-1])
            due = [self.promise(p) for p in db.execute(PROMISED_DAYS, (days[0], days[-1], OPEN)).fetchall() if self.may_promise(p)]
            due += [self.todo(r) for r in db.execute(DUE_DAYS, (days[0], days[-1], OPEN)).fetchall() if self.sees.todo(db, r)]
            each = max(2, 3 * SHOWN // len(days))
            naming = [i for d in days for i in said_days.on(db, d, self.sees.accounts, each)]
            words = [w for w in (' '.join(str(w).split())[:40] for w in list(written or ())[:WRITTEN]) if re.search(r'\d', w)]
            if words:  # its parts next to each other, whichever comes first ("20 November", "November 20")
                parts = ['NEAR(' + message_seal.match(db, re.findall(r'\w+', w), ' ') + ', 2)' for w in words]
                naming += embeddings.fts_ids(db, self.sees.accounts, '', 3 * SHOWN, kinds=list(TALK), match=' OR '.join(parts), newest=True)
            naming = list(dict.fromkeys(naming))
            people = {r[0] for r in db.execute(DIRECT, (_J(naming),))}  # someone wrote it to them, before a shop's offer that ends that day
        naming.sort(key=lambda i: (i not in people, -i))
        calendar, more = self.read(meetings[:3 * SHOWN]), {}
        if self.ahead:
            found, more = self.ahead(first, last)
            bodies = {r['id']: r['body'] for r in calendar}
            live = [{**r, 'body': bodies.get(r['id'], '')} for r in found.join(calendar) if r['account_id'] in self.sees.accounts]
            calendar = [r for r in live if r['id'] < FIRST_ID] + self.screen(self.sees.keep([r for r in live if r['id'] >= FIRST_ID]))
            calendar.sort(key=lambda r: r['occurred_at'])
        calendar = [r for r in calendar if _day(r['metadata'].get('start'))[:10] <= days[-1]]
        return [f'In the calendar, {days[0]} to {days[-1]}:', *(self.lines(calendar[:30]) or ['nothing']), *more.values(), *(['Due then:', *due] if due else []),
                'Messages that name one of these days:', *(self.lines(self.read(naming[:2 * SHOWN], SHOWN)) or ['none found'])]
