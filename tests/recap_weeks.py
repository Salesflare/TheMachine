"""Five made-up weeks for the weekly recap (test_recap_week.py), and what each place shows of them."""
import datetime as dt
import json
from pathlib import Path

import machine.main as M
from machine import notify

NOW = '2027-01-15T15:05:00+00:00'  # a Friday, 16:05 in Brussels
at = dt.datetime.fromisoformat(NOW)
ago = lambda days, h=0: (at - dt.timedelta(days=days, hours=h)).isoformat()
MAIL = {'id': 'work', 'service': 'gmail', 'email': 'robin@vale.example', 'boundary': 'work:Vale Studio'}
CAL = {'id': 'cal', 'service': 'calendar', 'email': 'robin@vale.example', 'boundary': 'work:Vale Studio'}
WA = {'id': 'wa', 'service': 'whatsapp', 'display_name': 'WhatsApp', 'boundary': 'personal:Robin'}
SLACK = {'id': 'sl', 'service': 'slack', 'display_name': 'Vale Studio Slack', 'boundary': 'work:Vale Studio'}


class Week:
    def __init__(self, tmp, name):
        self.name, self.n = name, 0  # name: whose week
        self.config = {'accounts': [MAIL, CAL, WA, SLACK], 'dashboard_host': 'robin.themachine.example', 'dashboard_path': '/', 'telegram_owner': '1',
                       'weekly_recap': {'enabled': True}, 'database': str(Path(tmp) / (name + '.sqlite'))}
        self.store = M.Store(self.config['database'])
        self.store.exclusions, self.store.accounts = {}, self.config['accounts']

    def event(self, account='work', kind='gmail.message', title='Re', when=None, meta=None, source=None):
        self.n += 1
        source = source or f'e{self.n}'
        self.store.commit_page(account, {}, [{'account_id': account, 'source_id': source, 'kind': kind, 'occurred_at': when or ago(3), 'title': title, 'body': 'x',
                                              'metadata': meta or {'from': 'someone@client.example'}, 'deleted': False}])
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (source,)).fetchone()[0]

    def todo(self, title, made=3, done=None, status='pending', due=None, choice='complete', event=None, first=True):
        event = event or self.event(when=ago(made))
        sid = self.store.suggest(f's{self.n}', title, 'Body.', [event])['id']
        with self.store.connect() as db:
            did = f'd{self.n}'
            if done is not None:
                db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES(?,?,?,'','dashboard',?)", (did, sid, choice, ago(done)))
                status = 'completed' if choice != 'reject' else 'rejected'
                db.execute('UPDATE suggestions SET closed_decision_id=? WHERE id=?', (did, sid))
            db.execute('UPDATE suggestions SET created_at=?,status=?,due=? WHERE id=?', (ago(made), status, due, sid))
        return sid

    def many(self, n, made, done, no=0):
        for count, choice in ((n, 'complete'), (no, 'reject')):
            if not count:
                continue
            first = self.todo(f'Small thing {self.n}', made, done, choice=choice)
            with self.store.connect() as db:  # the rest as copies of the first: quicker than making each
                for table, key in (('suggestions', 'id'), ('decisions', 'suggestion_id')):
                    row = dict(db.execute(f'SELECT * FROM {table} WHERE {key}=?', (first,)).fetchone())
                    for i in range(1, count):
                        own = {'id': f"{row['id']}-{i}", **({'suggestion_id': f'{first}-{i}'} if table == 'decisions' else
                                                             {'dedupe_key': f"{row['dedupe_key']}-{i}", 'closed_decision_id': f"{row['closed_decision_id']}-{i}"})}
                        copy = {k: v for k, v in {**row, **own}.items() if k in row}
                        db.execute(f"INSERT INTO {table}({','.join(copy)}) VALUES({','.join('?' * len(copy))})", tuple(copy.values()))

    def promise(self, direction, who, what, due=None, made=6, card=None, status='open', check=None, kept=None):
        event = self.event(when=ago(made))
        with self.store.connect() as db:
            db.execute('INSERT INTO promises(direction,who,what,due,check_at,event_id,account_id,status,suggestion_id,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?,?,?)',
                       (direction, who, what, due, check or (due or '2027-01-29') + 'T07:30:00+00:00', event, 'work', status, card, ago(made), ago(kept if kept is not None else made)))
            if kept is not None:
                db.execute("INSERT INTO promise_log(promise_id,at,kind,detail) VALUES((SELECT max(id) FROM promises),?,'kept','dashboard')", (ago(kept),))

    def meeting(self, title, day, clock, people=1, recurring=None):
        when = dt.datetime.fromisoformat(f'2027-01-{day:02d}T{clock}:00+01:00')
        guests = [{'email': 'robin@vale.example', 'self': True, 'responseStatus': 'accepted'}] + [{'email': f'p{i}@client.example', 'responseStatus': 'accepted'} for i in range(people)]
        return self.event('cal', 'calendar.event', title, when.astimezone(dt.timezone.utc).isoformat(),
                          {'attendees': guests, 'organizer': 'robin@vale.example', 'owned': True, **({'recurring_event_id': recurring} if recurring else {})})

    def graph(self, projects=(), new=(), quiet=()):
        with self.store.connect() as db:
            db.execute("INSERT OR REPLACE INTO graph_state(id,built_at,signals,took_ms) VALUES(1,?,100,10)", (ago(0, 1),))
            for i, (name, trend) in enumerate(projects):
                db.execute("INSERT INTO graph_nodes VALUES(?,?,?,?,?,?,?,?,?,?)", (f'project:{i}', 'project', name, 9 - i, ago(0, 5), 40, None, 0, trend, json.dumps({'created_at': ago(200)})))
            for i, name in enumerate(new):
                db.execute("INSERT INTO graph_nodes VALUES(?,?,?,?,?,?,?,?,?,?)", (f'person:n{i}', 'person', name, 3 - i / 10, ago(1), 2, 2, 0, 1, json.dumps({'first': ago(3)[:10], 'first_at': ago(3), 'created_at': ago(3)})))
            for i, (name, role, gap) in enumerate(quiet):
                db.execute("INSERT INTO graph_nodes VALUES(?,?,?,?,?,?,?,?,?,?)", (f'person:q{i}', 'person', name, 6 - i / 10, ago(20), 60, gap, 1, .2, json.dumps({'role': role, 'first': ago(300)[:10]})))

    def checked(self, n, waiting=0):
        with self.store.connect() as db:
            db.execute("UPDATE events SET analyzed_version=version")
            db.execute("INSERT INTO analyses(id,started_at,finished_at,items,status) VALUES('a',?,?,?,'complete')", (ago(1), ago(1), json.dumps([{'id': i} for i in range(n)])))
            for i, (e,) in enumerate(db.execute("SELECT id FROM events WHERE account_id='work' ORDER BY id DESC LIMIT ?", (waiting,)).fetchall()):
                db.execute('UPDATE events SET analyzed_version=0 WHERE id=?', (e,))

    def noise(self, name, n, account='wa'):
        for i in range(n):
            meta = {'chat_id': name + '@g.us', 'chat_name': name, 'sender_id': f'32{i % 15}@s.whatsapp.net'} if account == 'wa' else {'from': name}
            self.event(account, 'whatsapp.message' if account == 'wa' else 'gmail.message', 'x', ago(1), meta)

    def stopped(self, account, error, days):
        with self.store.connect() as db:
            db.execute("INSERT OR REPLACE INTO checkpoints(account_id,state,last_success,error,error_at,failures) VALUES(?,'{}',?,?,?,9)", (account, ago(days), error, ago(days)))

    def visited(self, days):
        with self.store.connect() as db:
            notify.ensure(db)
            db.execute("INSERT OR REPLACE INTO notify_prefs(key,value) VALUES('_visit_last',?)", (str((at - dt.timedelta(days=days)).timestamp()),))

    def rules(self, **kinds):
        with self.store.connect() as db:
            for kind, n in kinds.items():
                for i in range(n):
                    db.execute("INSERT INTO rule_changes(at,kind,text) VALUES(?,?,?)", (ago(2), kind, f'{kind} {i}'))

    def snoozed(self, title, times=3):
        sid = self.todo(title, 6)
        for i in range(times):
            self.store.decide(sid, 'snooze', '', f'{sid}-z{i}', 'telegram')
            if i < times - 1:
                self.store.decide(sid, 'accept', '', f'{sid}-y{i}', 'telegram')
        with self.store.connect() as db:
            db.execute("UPDATE decisions SET created_at=? WHERE suggestion_id=?", (ago(1), sid))
        return sid


def busy(w):
    for weeks in range(1, 5):
        w.many(21 + weeks % 2, 7 * weeks + 2, 7 * weeks + 1, 4)
    w.many(31, 4, 2, 5)
    c1 = w.todo('Send Alex the revised quote for the lobby', 5, status='prepared', due='2027-01-12')
    c2 = w.todo('Ask Sam for the signed contract', 5)
    c3 = w.todo('Answer Noor about the opening date', 2, status='prepared', due='2027-01-15')
    c4 = w.todo('Send Mira the photos for the press kit', 4, due='2027-01-19')
    c5 = w.todo('Pay the printer’s second invoice', 4, due='2027-01-21')
    w.promise('mine', 'Alex Hart', 'send the revised quote for the lobby', '2027-01-12', 8, c1, 'carded')
    w.promise('theirs', 'Sam Lee', 'send the signed contract', '2027-01-13', 9, c2, 'carded')
    w.promise('theirs', 'Dana Holt', 'confirm the paint colors', '2027-01-11', 9)
    w.promise('theirs', 'Kim Osei', 'review the floor plan', None, 12, None, 'open', ago(1))
    w.promise('mine', 'Mira Sol', 'send the photos for the press kit', '2027-01-19', 4, c4, 'carded')
    w.promise('mine', 'Jonas Berg', 'share the cost sheet', '2027-01-22', 3)
    w.promise('theirs', 'Bo Lind', 'call back about the lamps', '2027-01-20', 3)
    for i in range(4):
        w.promise('mine', f'Client {i}', 'send it', '2027-01-12', 9, None, 'kept', None, 2)
    e = w.meeting('Northwind lobby: final design review', 18, '10:00', 5)
    w.todo('Prepare the Northwind design review', 2, status='prepared', event=e)
    w.meeting('Intro with Harbor Hotels', 19, '14:00', 2)
    w.meeting('Site visit, Juniper Bakery', 20, '09:30', 3)
    w.meeting('Lunch with Ines', 21, '12:30', 1)
    w.meeting('Budget 2027 with the accountant', 22, '11:00', 2)
    w.graph([('Northwind lobby', 2.0), ('Juniper Bakery', 1.8), ('Harbor Hotels pitch', 1.7), ('Studio website', .95), ('Trade fair 2027', .3)],
            ['Priya Nair', 'Tom Weiss', 'Lena Fox'], [('Marta Ruiz', 'supplier', 3), ('Ivo Brandt', 'customer', 7), ('Sofie Maes', None, 1)])
    w.rules(draft_rule=3, voice=1, filter=2)
    w.noise('School parents', 64)
    w.noise('alerts@builder.example', 41, 'work')
    w.snoozed('Order new business cards')
    w.checked(2184, 37)


def quiet(w):
    for weeks in range(1, 5):
        w.many(6, 7 * weeks + 2, 7 * weeks + 1, 2)
    w.many(3, 4, 2, 1)
    w.meeting('Coffee with Ines', 19, '10:00', 1)
    w.graph([('Studio website', .95), ('Trade fair 2027', .3)], [], [('Marta Ruiz', 'supplier', 3)])
    w.checked(212)


def vacation(w):
    w.visited(8)
    for weeks in range(1, 5):
        w.many(20, 7 * weeks + 2, 7 * weeks + 1, 3)
    for i, title in enumerate(['Answer Noor about the opening date', 'Approve the lamp order for Juniper Bakery', 'Reply to Harbor Hotels about a first call', 'Confirm the photographer for March',
                               'Read the new lease for the studio', 'Answer Tom about the invoice', 'Send Lena the brand files', 'Pick a date for the site visit', 'Reply to the trade fair']):
        w.todo(title, 6 - i * .6, status='prepared' if i < 3 else 'pending', due='2027-01-16' if i == 1 else None)
    w.promise('theirs', 'Sam Lee', 'send the signed contract', '2027-01-13', 12)
    w.promise('mine', 'Mira Sol', 'send the photos for the press kit', '2027-01-20', 10)
    w.meeting('Northwind lobby: final design review', 19, '10:00', 5)
    w.meeting('Catch-up with the team', 18, '09:30', 4)
    w.graph([('Northwind lobby', 1.0), ('Juniper Bakery', .3), ('Studio website', .3)], ['Priya Nair'], [('Marta Ruiz', 'supplier', 3)])
    w.noise('School parents', 48)
    w.checked(1420, 12)


def first(w):
    w.many(6, 4, 2, 3)
    w.todo('Answer Noor about the opening date', 3, status='prepared')
    w.todo('Reply to Harbor Hotels about a first call', 2, status='prepared')
    w.todo('Send Lena the brand files', 2)
    w.todo('Read the new lease for the studio', 2)
    w.todo('Pick a date for the site visit', 1)
    w.promise('mine', 'Mira Sol', 'send the photos for the press kit', '2027-01-19', 4)
    w.meeting('Northwind lobby: final design review', 18, '10:00', 5)
    w.graph([('Northwind lobby', 1.0), ('Juniper Bakery', 1.0)], ['Alex Hart', 'Noor Aziz', 'Mira Sol', 'Sam Lee', 'Dana Holt'], [])
    w.checked(3260, 0)


def trouble(w):
    for weeks in range(1, 5):
        w.many(20, 7 * weeks + 2, 7 * weeks + 1, 3)
    w.many(8, 5, 4, 6)
    c1 = w.todo('Send Alex the revised quote for the lobby', 8, status='prepared', due='2027-01-12')
    c2 = w.todo('Answer Noor about the opening date', 7, status='prepared', due='2027-01-14')
    w.promise('mine', 'Alex Hart', 'send the revised quote for the lobby', '2027-01-12', 8, c1, 'carded')
    w.promise('theirs', 'Dana Holt', 'confirm the paint colors', '2027-01-11', 9)
    w.meeting('Northwind lobby: final design review', 18, '10:00', 5)
    w.graph([('Northwind lobby', .3)], [], [('Marta Ruiz', 'supplier', 3), ('Ivo Brandt', 'customer', 7)])
    w.checked(390, 3)
    w.stopped('work', 'gmail:google_signin_expired', 3)  # last: a page that comes in clears it


WEEKS = (busy, quiet, vacation, first, trouble)
