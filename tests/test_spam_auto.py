"""Spam cleanup that asks less (machine/routines/spam_auto.py, flag `spam_auto`): a sender marked before and surely spam go to the
spam folder by themselves, never a real contact's or a list's, at most so many a day; what it moved is on the routine's card with Not
spam, which holds for good. Made-up mail only; the mailbox is a stand-in and nothing is sent."""
import datetime as dt
import json
import unittest
from unittest.mock import patch

import test_mail_cleanup as base
from machine import notify
from machine.app import workers
from machine.routines import mail_cleanup as mc, spam_auto, templates as routine_templates
from machine.store import event_versions

a, stamp = base.a, base.stamp


class ByItself(unittest.TestCase):
    gateway, act, mail, todos, runs, view, event, moved_to_spam, items, again, rid = (getattr(base.Cleanup, n) for n in (
        'gateway', 'act', 'mail', 'todos', 'runs', 'view', 'event', 'moved_to_spam', 'items', 'again', 'rid'))
    add = base.Cleanup.add
    spam_run = base.Cleanup.spam_run

    def setUp(self):
        base.Cleanup.setUp(self)
        self.app.config['spam_auto'] = True
        self.marks, self.writes, self.broken = True, [], False
        p = patch.object(a.next_actions.ThreadSnooze, 'write', self.write); p.start(); self.addCleanup(p.stop)
        self.app.profile_lines_view = lambda: [{'label': 'Role', 'text': 'Makes booking software for hotels', 'line': ''},
                                               {'label': 'Tone', 'text': 'Short', 'line': ''}]

    def write(self, account, method, params, body):
        if self.broken:
            raise RuntimeError('no')
        self.writes.append((params['id'], tuple(body['addLabelIds'])))
        return {}

    def new(self, sender, title, **more):
        return self.mail(sender, title, hours_ago=more.pop('hours_ago', -0.01), **more)

    def sure(self, *sources, kind='pitch', sure=True, why=''):
        return [{'event_id': self.event(s), 'kind': kind, 'sure': sure, 'why': why} for s in sources]

    def went(self):
        return [w[0] for w in self.writes if w[1] == ('SPAM',)]

    def card(self):
        return next(r for r in self.app.routines_view()['routines'] if r['template'] == 'spam')

    def remember(self, address, choice, account='w'):
        with self.store.connect() as db:
            mc.remember(db, 'spam', address, choice, stamp(5), 1, account)

    def test_a_sender_marked_before_goes_without_a_model_or_a_todo(self):
        self.add('spam')
        self.remember('sales@leads.example', 'gone')
        mail = self.new('Lead Lists <sales@leads.example>', 'Last chance: leads')
        self.assertIsNone(self.spam_run())
        self.assertEqual((self.writes, self.todos()), ([(mail, ('SPAM',))], []))
        self.assertEqual(self.runs()[-1]['result'], 'Moved 1 spam email.')
        self.assertEqual([(x['from'], x['title'], x['why'], x['back']) for x in self.card()['moved']],
                         [('Lead Lists', 'Last chance: leads', 'Marked as spam before', False)])
        self.assertIsNone(self.spam_run())  # its new labels only come with the next sync: never moved twice
        self.assertEqual(len(self.writes), 1)

    def test_only_what_it_is_sure_about_goes_and_the_rest_says_why_it_may_be_worth_a_look(self):
        self.add('spam')
        crude, talk = self.new('SEO <x@rank.example>', 'Page one'), self.new('Ana Ruiz <ana@fair.example>', 'Speak in Lisbon?')
        asked = self.spam_run(self.sure(crude) + self.sure(talk, sure=False, why='A talk at a hotel fair'))
        self.assertIn('Makes booking software for hotels', asked)
        self.assertNotIn('Short', asked)
        self.assertEqual(self.went(), [crude])
        [todo] = self.todos()
        self.assertEqual(self.items(todo['id']), [('ana@fair.example', 'A talk at a hotel fair', 'open')])
        self.assertTrue(self.runs()[-1]['result'].startswith('Moved 1 spam email. Made a to-do with 1 '))

    def test_what_the_code_never_moves_however_sure_the_model_is(self):
        self.mail('Owner <owner@acme.example>', 'Hello', hours_ago=40, from_me=True, labels=['SENT'], to='pat@supplier.example')
        with self.store.connect() as db:
            a.graph.build(db, self.app.config, stamp(0))
            db.execute("INSERT INTO manual_nodes(identifier,kind,name,created_at) VALUES('email:lee@added.example','person','Lee',?)", (stamp(9),))
        self.add('spam')
        held = {
            'through a group': self.new("\"'Growth' via hello@team.example\" <hello@team.example>", 'Page one', **{'reply-to': 'Growth <seo@ranks.example>'}),
            'a list': self.new('Deals <deals@offers.example>', 'Half off', list_id='<deals.offers.example>'),
            'a reply': self.new('Kim <kim@vale.example>', 'Re: our call', **{'in-reply-to': '<x@y>'}),
            'somebody at the same organization': self.new('Billing <finance@supplier.example>', 'Your first invoice'),
            'a contact': self.new('Lee <lee@added.example>', 'New address'),
            'the same organization as the owner': self.new('IT <it@acme.example>', 'Your password'),
            'a star': self.new('Star <s@star.example>', 'Offer', labels=['INBOX', 'STARRED'])}
        self.spam_run(self.sure(*held.values()))
        self.assertEqual(self.went(), [])
        [todo] = self.todos()
        self.assertEqual(len(self.items(todo['id'])), len(held))
        late, soon = (self.new('Late <l@late.example>', 'Offer', hours_ago=ago, synced=0) for ago in (0.7, 0.1))
        with self.store.connect() as db:  # one that came in long after it was sent: the owner may just have taken it out of spam
            self.assertEqual([spam_auto.may(db, {'event': self.event(m), 'address': 'l@late.example'}) for m in (late, soon)], [False, True])

    def test_every_question_about_who_they_know_can_be_asked(self):
        with self.store.connect() as db:  # known_to_them reads an error as a no: none may hide behind that
            for sql in (*spam_auto._KNOWN, spam_auto._KNOWN_ORG):
                self.assertIsNone(db.execute(sql, {'who': 'nobody', 'mail': '[]'}).fetchone(), sql)

    def test_a_mail_in_a_thread_the_owner_wrote_in_is_never_moved(self):
        self.mail('Owner <owner@acme.example>', 'Trip', hours_ago=1, from_me=True, labels=['SENT'], thread_id='shared')
        self.add('spam')
        late = self.new('Stranger <s@other.example>', 'Trip', thread_id='shared')
        self.spam_run(self.sure(late))
        self.assertEqual(self.went(), [])

    def test_not_spam_puts_it_back_for_good_and_its_kind_asks_again_for_a_week(self):
        self.add('spam')
        first = self.new('Kim Vale <kim@vale.example>', 'A question')
        self.spam_run(self.sure(first))
        with self.assertRaises(ValueError):
            self.act('spam_back', owner=False, event=self.event(first))
        self.act('spam_back', event=self.event(first))
        self.assertEqual(self.writes[-1], (first, ('INBOX',)))
        self.assertEqual([x['back'] for x in self.card()['moved']], [True])
        with self.assertRaises(ValueError):  # once
            self.act('spam_back', event=self.event(first))
        self.new('Kim Vale <kim@vale.example>', 'Hello again')
        self.assertIsNone(self.spam_run())  # never read again, never moved
        pitch, scam = self.new('A <a@pitch.example>', 'Offer'), self.new('B <b@scam.example>', 'You won')
        self.spam_run(self.sure(pitch) + self.sure(scam, kind='scam'))
        self.assertEqual(self.went(), [first, scam])  # that kind asks; another kind still goes
        self.assertEqual([i[0] for i in self.items(self.todos()[0]['id'])], ['a@pitch.example'])
        with self.store.connect() as db:
            now = dt.datetime.now(dt.timezone.utc)
            self.assertEqual((spam_auto.resting(db, now), spam_auto.resting(db, now + dt.timedelta(days=8))), ({'pitch'}, set()))

    def test_taking_it_out_of_spam_in_the_mailbox_says_the_same(self):
        self.add('spam')
        first = self.new('Kim Vale <kim@vale.example>', 'A question')
        self.spam_run(self.sure(first))
        self.moved_to_spam(first)  # the sync brings what we did
        self.new('Other <o@other.example>', 'Hi')
        self.spam_run()
        with self.store.connect() as db:  # by our own hand: never the owner's mark
            self.assertEqual(db.execute('SELECT count(*) FROM mail_cleanup_spam').fetchone()[0], 0)
            self.assertEqual(mc.marks_count(db, ['w'], 7), 0)
            row = db.execute('SELECT id,metadata FROM events WHERE source_id=?', (first,)).fetchone()
            event_versions.keep(db, row[0], stamp(0))
            db.execute('UPDATE events SET metadata=?,version=version+1,ingested_at=? WHERE id=?',
                       (json.dumps({**json.loads(row[1]), 'labels': ['INBOX']}), stamp(0), row[0]))
        self.new('Kim Vale <kim@vale.example>', 'Hello again')
        self.assertNotIn('kim@vale.example', self.spam_run() or '')
        self.assertEqual([x['back'] for x in self.card()['moved']], [True])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT address,choice FROM mail_cleanup_spam').fetchall()[0][:], ('kim@vale.example', 'keep'))
            self.assertEqual(spam_auto.resting(db, dt.datetime.now(dt.timezone.utc)), {'pitch'})

    def test_no_more_than_the_days_limit(self):
        self.add('spam')
        some = [self.new(f'N{i} <n{i}@bulk.example>', 'Offer') for i in range(4)]
        with patch.object(spam_auto, 'DAY_MAX', 3):
            self.spam_run(self.sure(*some))
        self.assertEqual((len(self.went()), len(self.items(self.todos()[0]['id']))), (3, 1))

    def test_a_mailbox_that_says_no_leaves_it_on_the_todo(self):
        self.add('spam')
        self.broken = True
        self.spam_run(self.sure(self.new('A <a@pitch.example>', 'Offer')))
        self.assertEqual([i[0] for i in self.items(self.todos()[0]['id'])], ['a@pitch.example'])
        self.assertEqual(self.card()['moved'], [])

    def test_read_only_mail_is_never_moved_and_a_sender_marked_before_isnt_asked_again(self):
        self.marks = False
        self.add('spam')
        self.remember('sales@leads.example', 'mark')
        self.new('Lead Lists <sales@leads.example>', 'Leads')
        self.assertIsNone(self.spam_run())
        self.assertEqual((self.writes, self.todos()), ([], []))
        self.spam_run(self.sure(self.new('A <a@pitch.example>', 'Offer')))
        self.assertEqual((self.writes, len(self.todos())), ([], 1))

    def test_a_reply_that_is_no_answer_moves_nothing_new_and_is_read_again(self):
        self.add('spam')
        self.new('A <a@pitch.example>', 'Offer')
        self.reply = 'Sure, all spam'
        self.now += dt.timedelta(hours=1)
        self.app.routines_step()
        self.assertEqual((self.writes, self.runs()[-1]['state']), ([], 'failed'))

    def test_one_todo_for_work_and_personal(self):
        self.app.config['accounts'].append({'id': 'p', 'email': 'owner@home.example', 'boundary': 'personal'})
        self.add('spam')
        work, home = self.new('A <a@one.example>', 'Offer'), self.new('B <b@two.example>', 'Offer', account='p')
        self.spam_run(self.sure(work, home, sure=False))
        [todo] = self.todos()
        self.assertEqual((json.loads(todo['account_ids']), len(self.items(todo['id']))), (['p'], 2))
        self.spam_run(self.sure(self.new('C <c@three.example>', 'Offer'), sure=False))
        self.assertEqual([len(self.items(t['id'])) for t in self.todos()], [3])

    def test_off_nothing_goes_by_itself(self):
        self.app.config['spam_auto'] = False
        self.add('spam')
        self.remember('sales@leads.example', 'gone')
        self.new('Lead Lists <sales@leads.example>', 'Leads')
        self.spam_run(self.sure(self.new('A <a@pitch.example>', 'Offer')))
        self.assertEqual((self.writes, len(self.items(self.todos()[0]['id']))), ([], 2))
        self.assertIn('spam_auto', workers.LIVE_ENGINE)

    def test_its_words_say_what_it_does_and_stay_its_own_either_way(self):
        t = routine_templates.TEMPLATES['spam']
        self.assertEqual(routine_templates.words('spam', {'spam_auto': True}), t['auto']['words'])
        self.assertEqual(routine_templates.words('spam', {}), t['words'])
        for text in (t['words'], t['auto']['words'], t['auto']['what']):
            self.assertTrue(routine_templates.is_own('spam', text))

    def test_the_morning_summary_says_how_many_in_one_line_and_never_for_that_alone(self):
        self.add('spam')
        self.spam_run(self.sure(*[self.new(f'N{i} <n{i}@bulk.example>', 'Offer') for i in range(3)]))
        self.assertEqual(self.app.spam_moved_lately(dt.datetime.now(dt.timezone.utc)), 3)
        with self.store.connect() as db:
            notify.ensure(db)
            db.execute("INSERT INTO notify_digests(day,status,created_at) VALUES('2000-01-01','sent',?)", (stamp(-1),))
        self.assertEqual(self.app.spam_moved_lately(dt.datetime.now(dt.timezone.utc)), 0)  # said already
        out = notify.compose([], [{'title': 'Answer the school'}], [], spam=3)
        self.assertEqual(out['text'].count('Moved 3 spam emails.'), 1)
        self.assertNotIn('spam', out['push']['body'])
        self.assertIsNone(notify.compose([], [], [], spam=3))

    def test_a_deleted_mail_takes_its_row_along(self):
        self.add('spam')
        first = self.new('A <a@pitch.example>', 'Offer')
        self.spam_run(self.sure(first))
        with self.store.connect() as db:
            db.execute('UPDATE events SET deleted=1 WHERE source_id=?', (first,))
            self.assertEqual(db.execute('SELECT count(*) FROM mail_spam_moved').fetchone()[0], 0)


if __name__ == '__main__':
    unittest.main()
