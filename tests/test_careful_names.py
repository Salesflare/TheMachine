"""One name, one person? What speaks against it (machine/graph/by_name.py), from the messages and from the lists."""
import datetime as dt
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import graph_equality as g
import machine.main as machine_main
from machine.store import graph_history
import timeutil
from machine import write_turns
from machine.graph import core as graph, doubles, fill, parted

ANN, WORK, OTHER = 'email:ann.lee@gmail.com', 'email:ann.lee@globex.example', 'email:a.lee@initech.example'
CHAT, BO = 'li:ann', 'email:bo.berg@acme.example'


class CarefulNames(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.store, self.rows = machine_main.Store(Path(folder.name) / 'events.sqlite', protect=True), g.Rows('mail')
        self.config = {**g.CONFIG, 'accounts': [*g.CONFIG['accounts'], {'id': 'linkedin', 'service': 'linkedin', 'email': 'LinkedIn'}]}
        self.n = 0

    def mail(self, sender, to=(), cc=(), thread=None, name='Ann Lee', body='Hello there'):
        self.n += 1
        said = lambda i: g.OWNER if i == 'me' else f'{name} <{i[6:]}>'
        g.put(self.store, {}, [{**self.rows.mail(g.NOW - dt.timedelta(days=9, minutes=-self.n), said(sender), ', '.join(map(said, to or ('me',))), ', '.join(map(said, cc)),
                                                 labels=('SENT',) if sender == 'me' else ('INBOX',), thread=thread), 'body': body}])

    def chat(self, headline=None, name='Ann Lee', chat=CHAT):
        self.n += 1
        g.put(self.store, {}, [{**self.rows.mail(g.NOW - dt.timedelta(days=5, minutes=-self.n), '', ''), 'account_id': 'linkedin', 'kind': 'linkedin.message', 'metadata': {
            'conversation_id': chat[3:], 'from_me': False, 'from': name, 'chat_name': name, 'name': name, **({'headline': headline} if headline else {})}}])

    def crowd(self, firsts, lasts, others=0):
        """So many others called Ann, and so many called Lee, among so many more."""
        letters = lambda n: 'q' + ''.join('abcdefghij'[int(d)] for d in str(n))
        for n, name in enumerate([f'Ann {letters(n)}' for n in range(firsts)] + [f'{letters(n)} Lee' for n in range(lasts)] + [f'{letters(n)}x {letters(n)}y' for n in range(others)]):
            self.mail(f'email:{letters(n)}@crowd.example', name=name)

    def fact(self, who, field, value, source='google'):
        with self.store.connect() as db:
            db.execute('INSERT OR REPLACE INTO person_facts(identifier,field,value,rank,source,seen_at) VALUES(?,?,?,1,?,?)', (who, field, value, source, g.NOW.isoformat()))

    def build(self, careful, lists):
        with self.store.connect() as db:
            db.commit()
            graph.build(db, {**self.config, 'careful_names': careful}, g.NOW.isoformat(), history=True, lists=lists)

    def one(self, a, b, careful=True):
        """Whether these are one person, from an empty Graph; the same from the messages and from the lists."""
        while not fill.some(self.store.connect, self.config, g.NOW.isoformat(), 5):
            pass
        found = set()
        for lists in (False, True):
            with self.store.connect() as db:
                db.execute('DELETE FROM graph_nodes')
            self.build(careful, lists)
            found.add(self.now(a, b))
        self.assertEqual(len(found), 1)
        return found.pop()

    def now(self, a, b):
        with self.store.connect() as db:
            return graph.resolve(db, a)['id'] == graph.resolve(db, b)['id']

    def asked(self, a, b):
        with self.store.connect() as db:
            return db.execute('SELECT count(*) FROM graph_same WHERE a IN (?,?) AND b IN (?,?)', (a, b, a, b)).fetchone()[0]

    def test_two_who_write_in_an_imported_conversation_are_two(self):
        two = 'email:a.lee@globex.example'
        said = lambda i: f'Ann Lee <{i[6:]}>'
        for n, (one, other, are_one) in enumerate(((WORK, two, True), (two, WORK, False))):  # the first copies the other in; then that one answers
            g.put(self.store, None, [self.rows.mail(g.NOW - dt.timedelta(days=200, minutes=-n), said(one), g.OWNER, said(other), thread='old')], history=True)
            with self.store.connect() as db:
                graph_history.ensure(db)
                while graph_history.advance(db, (g.NOW - dt.timedelta(days=400)).isoformat(), g.NOW.isoformat(), step=1000):
                    pass
            self.assertEqual(self.one(WORK, two), are_one)

    def test_once_the_mail_that_showed_it_is_deleted_they_are_two_again(self):
        self.mail(WORK, thread='a')
        self.mail(OTHER, thread='b')
        self.mail(WORK, cc=[OTHER], thread='c', body='The one mail')
        self.assertTrue(self.one(WORK, OTHER))
        for lists in (True, False):  # it stays while that mail is there
            self.build(True, lists)
            self.assertTrue(self.now(WORK, OTHER))
        with self.store.connect() as db:
            gone = db.execute('SELECT max(id) FROM events').fetchone()[0]
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (gone,))
            kept = [tuple(r) for r in db.execute('SELECT id,info FROM graph_nodes')]
        for lists in (True, False):
            while not fill.some(self.store.connect, self.config, g.NOW.isoformat(), 5):
                pass
            with self.store.connect() as db:
                db.executemany('UPDATE graph_nodes SET info=? WHERE id=?', [(info, i) for i, info in kept])
            self.build(True, lists)
            self.assertFalse(self.now(WORK, OTHER))

    def test_who_comes_apart_is_found_before_the_write_lock(self):
        """Everyone's identities are never read while others wait to write."""
        self.mail(WORK, cc=[OTHER])
        self.assertTrue(self.one(WORK, OTHER))
        real, order, begun = parted._groups, [], write_turns.begun
        with mock.patch.object(parted, '_groups', lambda *a: order.append('read') or real(*a)), \
                mock.patch.object(write_turns, 'begun', lambda *a, **k: order.append('lock') or begun(*a, **k)):
            self.mail(BO, name='Bo Berg')
            while not fill.some(self.store.connect, self.config, g.NOW.isoformat(), 5):
                pass
            with self.store.connect() as db:
                db.commit()
                db.isolation_level = None
                graph.build(db, {**self.config, 'careful_names': True}, g.NOW.isoformat(), history=True, lock_last=False, tries=1)
        self.assertEqual(order, ['read', 'lock'])

    def test_someone_who_copies_their_other_address_in_or_is_written_to_at_both(self):
        self.mail(WORK, cc=[ANN], thread='a')
        self.mail('me', to=[WORK, OTHER], thread='b')
        self.assertTrue(self.one(WORK, ANN))
        self.assertTrue(self.one(WORK, OTHER))

    def test_two_who_write_in_one_conversation_with_both_on_it(self):
        self.mail(WORK, cc=[OTHER], thread='a')
        self.mail(OTHER, cc=[WORK], thread='a')
        self.assertTrue(self.one(WORK, OTHER, careful=False))
        self.assertFalse(self.one(WORK, OTHER))

    def test_someone_who_goes_on_from_their_private_address_with_the_other_on_it_is_a_question(self):
        self.mail(WORK, thread='a')
        self.mail(ANN, cc=[WORK], thread='a')
        self.assertFalse(self.one(WORK, ANN))
        self.assertTrue(self.asked(WORK, ANN))
        self.assertTrue(self.one(WORK, ANN, careful=False))  # and one already stays one
        for lists in (True, False):
            self.build(True, lists)
            self.assertTrue(self.now(WORK, ANN))

    def test_someone_whose_company_got_another_website_is_a_question(self):
        moved = 'email:ann.lee@northwind.example'
        self.mail(WORK, thread='a')
        self.mail(moved, cc=[WORK], thread='a')
        self.assertFalse(self.one(WORK, moved))
        self.assertTrue(self.asked(WORK, moved))

    def test_two_people_stay_two_with_a_third_address_of_one_of_them(self):
        private = 'email:ann.lee@gmail.com'
        self.mail(WORK, cc=[OTHER], thread='a')
        self.mail(OTHER, cc=[WORK], thread='a')
        self.mail(private, cc=[WORK, OTHER], thread='b')
        self.assertFalse(self.one(WORK, OTHER))

    def test_two_people_stay_two_with_one_number_in_both_signatures(self):
        g.put(self.store, {}, [self.rows.said('whatsapp.message', g.NOW - dt.timedelta(days=5), 'phone', chat_id='32470123456@s.whatsapp.net', chat_name='Ann Lee', from_me=False)])
        for sender, other in ((WORK, OTHER), (OTHER, WORK)):
            self.mail(sender, cc=[other], thread='a', body='Best,\nAnn Lee\n+32 470 12 34 56')
        self.assertTrue(self.one(WORK, OTHER, careful=False))
        self.assertFalse(self.one(WORK, OTHER))

    def test_someone_who_goes_on_from_another_address(self):
        self.mail(WORK, thread='a')
        self.mail(ANN, thread='a')
        self.assertTrue(self.one(WORK, ANN))

    def test_a_rare_name_on_two_channels_is_one_person_also_after_another_job(self):
        self.mail(WORK)
        self.chat('CEO at Initech')
        self.assertTrue(self.one(WORK, CHAT))

    def test_a_common_name_here_is_a_question(self):
        self.crowd(9, 9)
        self.mail(WORK)
        self.chat('CEO at Initech')
        self.assertFalse(self.one(WORK, CHAT))
        self.assertTrue(self.asked(WORK, CHAT))

    def test_a_common_name_and_one_thing_more_is_one_person(self):
        said = {'the company in their headline': lambda: self.chat('CEO at Globex'), 'the company further on in it': lambda: self.chat('Speaker | Globex | ex-Initech'),
                'a profile in their signature': lambda: (self.fact(WORK, 'linkedin_url', 'https://linkedin.com/in/ann', 'signature'), self.fact(CHAT, 'linkedin_url', 'https://linkedin.com/in/ann', 'linkedin')),
                'a phone number': lambda: (self.fact(WORK, 'phone', '+1 555 010 0199', 'signature'), self.fact(CHAT, 'phone', '15550100199'))}
        for what, say in said.items():
            with self.subTest(what):
                self.setUp()
                self.crowd(9, 9)
                self.mail(WORK)
                self.chat()
                self.assertFalse(self.one(WORK, CHAT))
                say()
                self.assertTrue(self.one(WORK, CHAT))

    def test_a_job_title_is_no_company(self):
        self.crowd(9, 9)
        self.mail('email:ann.lee@salesworks.example')
        self.chat('Sales manager')
        self.assertFalse(self.one('email:ann.lee@salesworks.example', CHAT))

    def test_two_addresses_of_a_common_name_on_one_message(self):
        colleague = 'email:ann.lee2@globex.example'
        self.crowd(9, 9)
        self.mail(WORK, cc=[OTHER], thread='a')
        self.mail(BO, to=['me', WORK, colleague], thread='b')
        self.assertTrue(self.one(WORK, OTHER))
        self.assertFalse(self.one(WORK, colleague))  # two of one name at one company
        with self.store.connect() as db:
            self.assertTrue(self.asked(graph.resolve(db, WORK)['id'], colleague))

    def test_a_name_alone_is_only_asked_about_with_an_open_to_do(self):
        self.crowd(9, 9)
        self.mail(WORK)
        self.chat()
        self.assertFalse(self.one(WORK, CHAT))
        on = {**self.config, 'careful_names': True, 'people_doubles': True}
        said = lambda db: ([{r['a']['id'], r['b']['id']} for r in doubles.listed(db)], [set(q[:2]) for q in doubles.questions(db, True)])
        for status, asked in (('pending', [{WORK, CHAT}]), ('completed', [])):
            with self.store.connect() as db:
                event = db.execute("SELECT id FROM events WHERE account_id='linkedin'").fetchone()[0]
                db.execute("INSERT OR REPLACE INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES('s','s','Answer Ann','',?,'[]',?,?)",
                           (f'[{event}]', status, g.NOW.isoformat()))
                self.assertEqual(said(db), (asked, asked))
                self.assertEqual(doubles.questions(db), [])
            if asked:
                with self.store.connect() as db, mock.patch.object(doubles, 'ASKED_MOST', 1):
                    db.execute("INSERT INTO graph_merges(a,b,same,source,created_at) VALUES('email:x@acme.example','email:y@acme.example',1,'owner',?)", (timeutil.stamp(),))
                    self.assertEqual(said(db)[1], [])  # as many as it asks in a month were answered
                    db.execute("DELETE FROM graph_merges")
            doubles.step(self.store.connect, on, timeutil.stamp())
            with self.store.connect() as db:
                self.assertEqual(db.execute('SELECT count(*) FROM graph_doubles').fetchone()[0], len(asked))

    def test_what_is_on_record_says_they_are_two(self):
        self.mail(WORK)
        self.chat()
        for field, one, other in (('birthday', '1980-01-02', '1981-03-04'), ('linkedin_url', 'https://linkedin.com/in/ann', 'https://linkedin.com/in/ann-2')):
            with self.subTest(field):
                self.fact(WORK, field, one)
                self.fact(CHAT, field, other, 'linkedin')
                self.assertFalse(self.one(WORK, CHAT))
                self.assertFalse(self.asked(WORK, CHAT))
                self.fact(WORK, field, one, 'linkedin')  # what LinkedIn has was put there for the name alone
                self.assertTrue(self.one(WORK, CHAT))
                self.fact(WORK, field, other)
                self.assertTrue(self.one(WORK, CHAT))

    def test_who_is_one_already_stays_so_until_something_says_they_are_two(self):
        self.crowd(9, 9)
        self.mail(WORK)
        self.chat('CEO at Initech')
        self.assertTrue(self.one(WORK, CHAT, careful=False))
        for lists in (True, False, True):
            self.build(True, lists)
            self.assertTrue(self.now(WORK, CHAT))
        self.fact(WORK, 'birthday', '1980-01-02')
        self.fact(CHAT, 'birthday', '1981-03-04', 'linkedin')
        self.build(True, True)
        self.assertFalse(self.now(WORK, CHAT))


if __name__ == '__main__':
    unittest.main()
