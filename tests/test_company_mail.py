"""A team brief's line on a to-do: the mail with its company is kept and brought up to date (machine/fleet/company_mail.py)
with the same answer as reading every mail, also after a start, and the to-do list never waits for the line's Details.
Made-up mail."""
import contextlib
import datetime as dt
import json
import random
import re
import threading
import time
import unittest
from unittest import mock

from test_fleet import NOW, mail  # noqa: I001 - first: it puts the repository on the path
import test_fleet_brief_todos as fixture
from machine import stamps
from machine.app.status import StatusApp
from machine.fleet import brief_todos, company_mail
from machine.shared_graph import core as shared_graph

# what company_mail replaced, word for word
NEWEST = ("SELECT id FROM events WHERE kind='gmail.message' AND deleted=0 AND account_id IN ({marks}) "
          "AND (instr(lower(json_extract(metadata,'$.from')),?)>0 OR instr(lower(json_extract(metadata,'$.to')),?)>0) ORDER BY occurred_at DESC,id DESC LIMIT 30")
DAYS = ("SELECT DISTINCT substr(occurred_at,1,10) FROM events WHERE kind='gmail.message' AND deleted=0 AND account_id IN ({marks}) "
        "AND occurred_at>? AND (instr(lower(json_extract(metadata,'$.from')),?)>0 OR instr(lower(json_extract(metadata,'$.to')),?)>0) ORDER BY 1")


def started_again():
    """What the process kept is gone, as after a start."""
    company_mail._KEPT.clear()
    company_mail._WRITTEN.clear()


class CompanyMail(unittest.TestCase):
    def setUp(self):
        fixture.BriefTodos.setUp(self)
        with self.store.connect() as db:
            shared_graph.ensure(db)
        started_again()
        self.rnd, self.n = random.Random(3), 0

    facts = fixture.BriefTodos.facts

    def row(self):
        """One made-up mail: with one of three companies or none, from any time, mostly on the work account."""
        self.n += 1
        other = self.rnd.choice(['Lou <lou@one.example>', 'Kim <KIM@One.Example>', 'ann@two.example', 'bo@notone.example', 'x@elsewhere.example'])
        sender, to = (other, 'owner@acme.example') if self.rnd.random() < .6 else ('owner@acme.example', other)
        return {'account_id': self.rnd.choice(['work', 'work', 'home']), 'source_id': f'c{self.n}', 'kind': self.rnd.choice(['gmail.message'] * 5 + ['slack.message']),
                'occurred_at': (NOW - dt.timedelta(hours=self.rnd.randrange(1, 9000))).isoformat(), 'title': f'Mail {self.n}', 'body': 'Hello', 'deleted': False,
                'metadata': {'from': sender, 'to': to, 'labels': ['INBOX'], 'thread_id': f't{self.n}'}}

    def add(self, count):
        for _ in range(count):
            row = self.row()
            self.store.commit_page(row['account_id'], {}, [row])

    def same(self):
        since = (NOW - dt.timedelta(days=200)).isoformat()
        with self.store.connect() as db:
            for accounts in (['work'], ['work', 'home']):
                marks = ','.join('?' * len(accounts))
                for domain in ('one.example', 'two.example', 'nobody.example'):
                    match = ('@' + domain, '@' + domain)
                    self.assertEqual(company_mail.newest(db, accounts, domain, 30), [r[0] for r in db.execute(NEWEST.format(marks=marks), (*accounts, *match))])
                    self.assertEqual(company_mail.days(db, accounts, domain, since), [r[0] for r in db.execute(DAYS.format(marks=marks), (*accounts, since, *match))])

    def test_the_same_answer_as_reading_every_mail_after_any_change(self):
        self.add(90)
        self.same()
        changes = ["UPDATE events SET deleted=1 WHERE id=?", "UPDATE events SET deleted=0 WHERE id=?", "DELETE FROM events WHERE id=?",
                   "UPDATE events SET metadata=json_set(metadata,'$.from','Lou <lou@one.example>') WHERE id=?",
                   "UPDATE events SET metadata=json_set(metadata,'$.to','someone@else.example') WHERE id=?",
                   "UPDATE events SET metadata=json_set(metadata,'$.from','a@b.example','$.labels',json('[]')) WHERE id=?",
                   "UPDATE events SET occurred_at='" + NOW.isoformat() + "' WHERE id=?", "UPDATE events SET account_id='home' WHERE id=?",
                   "UPDATE events SET account_id='work' WHERE id=?", "UPDATE events SET kind='gmail.message' WHERE id=?", "UPDATE events SET kind='slack.message' WHERE id=?"]
        for _ in range(25):
            with self.store.connect() as db:
                ids = [r[0] for r in db.execute('SELECT id FROM events')]
                for change in self.rnd.sample(changes, 3):
                    db.execute(change, (self.rnd.choice(ids),))
            self.add(self.rnd.randrange(3))
            if self.rnd.random() < .4:
                with self.store.connect() as db:
                    company_mail.save(db, [((*accounts,), d) for accounts in (['work'], ['work', 'home']) for d in ('one.example', 'two.example')])
            if self.rnd.random() < .4:
                started_again()
            self.same()

    def saved(self):
        with self.store.connect() as db:
            return {r[0]: r[1] for r in db.execute("SELECT key,value FROM fleet_meta WHERE key LIKE 'company_mail:%'")}

    def test_a_start_goes_on_from_what_was_saved(self):
        self.add(60)
        one, two = (('work',), 'one.example'), (('work',), 'two.example')
        with self.store.connect() as db:
            for accounts, domain in (one, two):
                company_mail.newest(db, accounts, domain, 30)
            company_mail.save(db, [one, two])
            last = db.execute('SELECT max(id) FROM events').fetchone()[0]
        saved = self.saved()
        self.assertEqual(len(saved), 2)
        self.assertNotIn('example', str(saved))  # ids and times: no company, no address
        self.add(3)
        started_again()
        looks, plain = [], company_mail._found
        with mock.patch.object(company_mail, '_found', lambda db, a, d, after=None, top=None: looks.append((after, top)) or plain(db, a, d, after, top)):
            with self.store.connect() as db:
                company_mail.prepare(db, ['work'], ['one.example', 'two.example'])
                company_mail.newest(db, ['work'], 'one.example', 30)
                company_mail.save(db, [one, two])
        self.assertEqual(looks, [(last, last + 3)])  # the three that came since
        self.assertEqual(self.saved(), saved)  # not written again for so few
        with mock.patch.object(company_mail, 'SAVE_EVERY', 3), self.store.connect() as db:
            company_mail.save(db, [one])  # and no line is about the other one now
        self.assertEqual([json.loads(v)[1] for v in self.saved().values()], [last + 3])
        with self.store.connect() as db:
            company_mail.newest(db, ['work'], 'two.example', 30)
            company_mail.save(db, [one, two])
        self.assertEqual(len(self.saved()), 2)  # a line about it again
        with self.store.connect() as db:
            db.execute("UPDATE events SET metadata=json_set(metadata,'$.from','lou@one.example') WHERE id=1")
        started_again()
        self.same()

    def test_new_mail_is_read_by_its_id(self):
        with self.store.connect() as db:
            self.assertFalse(db.execute("SELECT 1 FROM sqlite_master WHERE name='sqlite_stat1'").fetchone())  # as every Machine
            plan = [r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + company_mail._MATCH_NEW, (5, 9, '["work"]', '@a.example', '@a.example'))]
        self.assertEqual(plan[0], 'SEARCH events USING INTEGER PRIMARY KEY (rowid>? AND rowid<?)')

    def test_all_companies_of_a_brief_are_found_in_one_read_with_the_same_answer(self):
        domains = ['one.example', 'Two.example', 'nobody.example', '', None]
        for change in (None, "UPDATE events SET metadata=json_set(metadata,'$.to','lou@one.example') WHERE id=(SELECT min(id) FROM events)",
                       "UPDATE events SET metadata=json_remove(metadata,'$.from') WHERE id=(SELECT max(id) FROM events)"):
            self.add(60)
            with self.store.connect() as db:
                if change:
                    db.execute(change)
                    db.commit()
                for accounts in (['work'], ['work', 'home'], []):
                    company_mail.prepare(db, accounts, domains)
                with mock.patch.object(company_mail, '_found', side_effect=AssertionError('read again')):
                    kept = [company_mail.newest(db, ['home', 'work'], d, 99) for d in ('one.example', 'two.example', 'nobody.example')]
                self.assertTrue(kept[0] and kept[1] and not kept[2])
                read = []
                db.set_trace_callback(read.append)
                company_mail.prepare(db, ['work'], domains)
                db.set_trace_callback(None)
                self.assertFalse([q for q in read if 'metadata' in q])  # kept already
            self.same()  # and as reading every mail for each

    def test_new_mail_and_changed_labels_read_only_the_new_mail(self):
        self.add(40)
        looks, plain = [], company_mail._found
        with mock.patch.object(company_mail, '_found', lambda db, a, d, after=None, top=None: looks.append((after, top)) or plain(db, a, d, after, top)):
            with self.store.connect() as db:
                company_mail.newest(db, ['work'], 'one.example', 30)
                company_mail.newest(db, ['work'], 'one.example', 30)
            self.assertEqual([after for after, _ in looks], [0])  # everything once, then nothing
            with self.store.connect() as db:
                db.execute("UPDATE events SET metadata=json_set(metadata,'$.labels',json('[\"STARRED\"]')),version=version+1")
                db.execute('UPDATE events SET deleted=1 WHERE id=(SELECT max(id) FROM events)')
            self.add(1)
            with self.store.connect() as db:
                company_mail.newest(db, ['work'], 'one.example', 30)
            self.assertEqual(looks[1:], [(looks[0][1], looks[0][1] + 1)])  # the one new mail

    def test_inside_a_transaction_or_without_the_counter_nothing_is_kept(self):
        self.add(20)
        with self.store.connect() as db:
            company_mail._KEPT.clear()
            db.execute("UPDATE events SET metadata=json_set(metadata,'$.from','lou@one.example') WHERE kind='gmail.message'")
            self.assertIsNone(stamps.mail_moved(db))
            self.assertTrue(company_mail.newest(db, ['work'], 'one.example', 30))
            self.assertFalse(company_mail._KEPT)
            db.rollback()


class LinesBehindTheList(unittest.TestCase):
    setUp, facts, tell, lines, card_of, day = (getattr(fixture.BriefTodos, k) for k in ('setUp', 'facts', 'tell', 'lines', 'card_of', 'day'))

    def shown(self, kept=True):
        with self.store.connect() as db:
            rows = [dict(r) for r in db.execute("SELECT * FROM suggestions WHERE status='pending' ORDER BY id")]
            self.fleet.annotate_brief(db, rows, kept)
        return {r['id']: r['fleet_brief'] for r in rows if r.get('fleet_brief')}

    def test_the_list_shows_the_line_as_it_was_and_the_next_one_as_it_is(self):
        self.tell(fixture.PAT)
        self.shown()
        self.fleet.brief_shown_again()
        before, at = self.shown(), self.fleet.brief_shown_at
        self.assertEqual(before, self.shown(kept=False))
        self.fleet.brief_shown_again()
        self.assertEqual(self.fleet.brief_shown_at, at)  # nothing changed: a kept status stays
        with self.store.connect() as db:
            db.execute("UPDATE projects SET stage='Signed' WHERE id=90")
        with mock.patch.object(brief_todos.BriefTodos, '_brief_line_view', side_effect=AssertionError('the list waited for it')):
            self.assertEqual(self.shown(), before)
        self.fleet.brief_shown_again()
        self.assertEqual(self.fleet.brief_shown_at, at + 1)  # the kept status is made again (status_inputs)
        after = self.shown()
        self.assertNotEqual(after, before)
        self.assertEqual(after, self.shown(kept=False))

    def test_the_first_list_after_a_start_has_the_lines_without_their_details(self):
        self.tell(fixture.PAT)
        with mock.patch.object(brief_todos.BriefTodos, '_brief_line_view', side_effect=AssertionError('the first list waited for it')):
            first = self.shown()
        self.fleet.brief_shown_again()
        self.assertEqual(self.fleet.brief_shown_at, 1)  # the page has them with its next poll
        full = self.shown()
        self.assertEqual(full, self.shown(kept=False))
        self.assertEqual(first.keys(), full.keys())
        for card, brief in full.items():  # what the to-do itself shows is there at once
            self.assertEqual(first[card]['own'], brief['own'])
            for was, line in zip(first[card]['items'], brief['items'], strict=True):
                for part in ('key', 'kind', 'title', 'why', 'ask', 'open', 'at', 'mine', 'org'):
                    self.assertEqual(was[part], line[part], part)
                self.assertEqual([p['name'] for p in was['team']], [p['name'] for p in line['team']])

    def test_a_build_without_changes_never_reads_all_work_mail_again(self):
        self.tell(fixture.PAT)
        read, plain = [], self.fleet.connect

        @contextlib.contextmanager
        def traced():
            with plain() as db:
                db.set_trace_callback(read.append)
                try:
                    yield db
                finally:
                    db.set_trace_callback(None)

        def whole():  # the statements that look for a company in the mail from its start
            found = [q for q in read if "'$.from'" in q and 'FROM events' in q and not re.search(r'id>[1-9]', q)]
            read.clear()
            return len(found)

        def build():  # the list, then what follows behind it
            with traced() as db:
                rows = [dict(r) for r in db.execute("SELECT * FROM suggestions WHERE status='pending' ORDER BY id")]
                self.fleet.annotate_brief(db, rows, True)
            self.fleet.brief_shown_again()
            self.assertTrue([r for r in rows if r.get('fleet_brief')])
        started_again()
        with mock.patch.object(self.fleet, 'connect', traced):
            build()
            self.assertGreater(whole(), 0)  # the first one ever has to
            started_again()
            build()  # after a start
            self.assertEqual(whole(), 0)
            build()
            self.assertEqual(whole(), 0)
            self.store.commit_page('work', {}, [mail('work', 0, 'Ada <ada@globex.example>', 'owner@acme.example')])
            build()  # a new mail from that very company: only the new one is read
            self.assertEqual(whole(), 0)
        self.assertEqual(self.shown(), self.shown(kept=False))

    def test_a_new_line_or_one_in_other_words_is_never_an_older_one(self):
        self.tell({'unanswered': [fixture.GLOBEX]})
        self.shown()  # the first list since the start, and what follows behind it
        self.fleet.brief_shown_again()
        self.tell(fixture.PAT)
        self.assertEqual(self.shown(), self.shown(kept=False))
        found = self.fleet._brief_todos()
        for entry in found['work'].values():
            entry['item']['title'] = 'Another title'
        self.fleet._brief_todos_save(found)
        self.assertEqual({i['title'] for b in self.shown().values() for i in b['items']}, {'Another title'})

    def test_the_kept_status_is_made_again_when_a_line_changed(self):
        class App(StatusApp):
            config, store = {}, self.store
            fleet = self.fleet
            user_md = staticmethod(lambda: '/nonexistent/USER.md')
        app, was = App.__new__(App), None
        was = app.status_inputs()
        self.assertEqual(app.status_inputs(), was)
        self.fleet.brief_shown_at += 1
        self.assertNotEqual(app.status_inputs(), was)

    def test_the_lines_are_worked_out_after_the_answer(self):
        class App(StatusApp):
            fleet = mock.Mock()
        asked = []
        with mock.patch('machine.app.status.aside', lambda write, what, once=True: asked.append((write, what, once))):
            app = App.__new__(App)
            app._brief_looked = True  # since the start
            app.brief_later()
        self.assertEqual(asked, [(App.fleet.brief_shown_again, 'brief lines', False)])
        App.fleet.brief_shown_again.assert_not_called()

    def test_the_first_look_since_the_start_holds_nobody_up(self):
        going, looks = threading.Event(), []
        self.addCleanup(going.set)

        class App(StatusApp):
            fleet = mock.Mock(brief_shown_again=lambda: looks.append(threading.current_thread().name) or going.wait(20))
        App.__new__(App).brief_later()  # no request on this thread, as in the start's own list: back at once
        for _ in range(200):
            if looks:
                break
            time.sleep(.01)
        self.assertEqual(looks, ['brief-lines'])

    def test_a_look_asked_for_during_another_is_made_after_it_not_beside_it(self):
        self.tell(fixture.PAT)
        self.shown()
        looks, plain = [], self.fleet._brief_look

        def look():
            looks.append(1)
            if len(looks) == 1:
                other = threading.Thread(target=self.fleet.brief_shown_again)
                other.start()
                other.join(20)
                self.assertFalse(other.is_alive())
                self.assertEqual(len(looks), 1)
            plain()
        with mock.patch.object(self.fleet, '_brief_look', look):
            self.fleet.brief_shown_again()
        self.assertEqual(len(looks), 2)
        self.assertEqual(self.shown(), self.shown(kept=False))


if __name__ == '__main__':
    unittest.main()
