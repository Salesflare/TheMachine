"""The look back (machine/store/look_back.py): a new person whose week held little gets up to 40 older mails read once,
chosen without a model (test_look_back_now.py: as part of the first look). Made-up mailboxes, no model."""
import datetime as dt, json, tempfile, unittest
from pathlib import Path

from machine.prompts import review as review_words
from machine.prompts.batch_review import batch_prompt
from machine.store import history
from machine.todos import check_now
from test_first_look import a, patch_everywhere

NOW = dt.datetime(2026, 12, 28, 10, tzinfo=dt.timezone.utc)


def mail(key, days, who, title, body='', **meta):
    return {'account_id': 'work', 'source_id': key, 'kind': 'gmail.message', 'occurred_at': (NOW - dt.timedelta(days=days)).isoformat(), 'title': title,
            'body': body, 'metadata': {'from': who, 'to': 'Pat <pat@home.example>', 'thread_id': 't-' + key, **meta}, 'deleted': False}


LEE, SHOP = 'Lee Moss <lee@friends.example>', 'Offers <news@shop.example>'


class LookBack(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        for target, value in ((a, NOW.isoformat()),):
            p = patch_everywhere(target, 'now', return_value=value); p.start(); self.addCleanup(p.stop)
        self.store = a.Store(Path(temp.name) / 'events.sqlite')
        self.store.accounts = [{'id': 'work', 'service': 'gmail', 'email': 'pat@home.example'}]
        self.app = object.__new__(a.App); self.app.store = self.store
        self.app.config = {'accounts': [{'id': 'work', 'service': 'gmail', 'email': 'pat@home.example'}], 'review_worker': {'enabled': True}}

    def history(self, *mails):
        self.store.commit_page('work', None, list(mails), history=True)

    def ended(self, hours=1, reached=True):
        """The first look ended without a to-do; the mailbox's history is (or isn't) there."""
        with self.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at,detail) VALUES('first_dig_done',?,'covered')", ((NOW - dt.timedelta(hours=hours)).isoformat(),))
            history.save(db, 'work', {}, NOW.isoformat(), done=reached)

    def to_do(self, key='s1'):
        with self.store.connect() as db:
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,created_at) VALUES(?,?,'Call Lee','','[1]','[\"work\"]',?)", (key, 'k-' + key, NOW.isoformat()))

    def titles(self):
        with self.store.connect() as db:
            return {r[0] for r in db.execute('SELECT title FROM events WHERE analyzed_version<version AND history=0')}

    def cut_short(self):
        """It looked back during the first look, but its read stopped early and chose nothing."""
        with self.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at,detail) VALUES('look_back',?,'{\"ids\":[],\"again\":true}')", (NOW.isoformat(),))

    def step(self, hours=0):
        return self.app.look_back_step(NOW + dt.timedelta(hours=hours))

    def test_it_chooses_what_still_waits_and_what_lies_ahead(self):
        self.history(
            mail('ask', 16, LEE, 'The form', 'Can you send me the signed form?'),
            mail('answered', 12, LEE, 'Dinner?', 'Are you coming?'), mail('answer', 11, 'Pat <pat@home.example>', 'Re: Dinner?', 'Yes', thread_id='t-answered', labels=['SENT']),
            mail('thanks', 10, LEE, 'Thanks for the lift', 'See you'),
            mail('offer', 9, SHOP, 'Last chance? Order 58213 before January 5, 2027', 'Now EUR 19.99', list_unsubscribe='<x>', labels=['CATEGORY_PROMOTIONS']),
            mail('bill', 14, 'Energy <no-reply@energy.example>', 'Invoice 2026-88121', 'Please pay EUR 84.20 by January 12, 2027.'),
            mail('paid', 20, 'Energy <no-reply@energy.example>', 'Invoice 2026-77121', 'Please pay EUR 80.10 by December 10, 2026.'),
            mail('stay', 25, 'Stays <no-reply@stays.example>', 'Booking confirmed: hotel', 'Reservation number AB12345. Check-in 15/01/2027.'),
            mail('school', 13, 'School office <office@school.example>', 'Enrolment', 'A ficha de matrícula deve ser entregue até 8 de janeiro de 2027.'),
            mail('old', 45, LEE, 'Old', 'Could you help me?'))
        self.ended()
        self.assertEqual(self.step(), 4)
        self.assertEqual(self.titles(), {'The form', 'Invoice 2026-88121', 'Booking confirmed: hotel', 'Enrolment'})

    def test_once_only_for_someone_with_nothing_and_only_when_the_history_is_there(self):
        self.assertIsNone(self.step())  # the first look goes on
        self.history(mail('ask', 16, LEE, 'The form', 'Can you send me the signed form?'))
        self.ended(reached=False)
        self.cut_short()
        self.assertIsNone(self.step())  # the mailbox is still being read back
        self.assertEqual(self.step(hours=24), 1)  # a day later with what is there
        self.assertIsNone(self.step(hours=25))

    def test_a_first_look_that_found_something_or_ended_long_ago_gets_none(self):
        self.history(mail('ask', 16, LEE, 'The form', 'Can you send me the signed form?'))
        self.ended(hours=24 * 8)
        self.assertIsNone(self.step())
        with self.store.connect() as db:
            db.execute("UPDATE milestones SET at=? WHERE name='first_dig_done'", (NOW.isoformat(),))
        self.to_do(); self.to_do('s2'); self.to_do('s3')
        self.assertIsNone(self.step())

    def test_once_cut_short_any_to_do_is_enough(self):
        self.history(mail('ask', 16, LEE, 'The form', 'Can you send me the signed form?'))
        self.ended()
        self.cut_short()
        self.to_do()
        self.assertIsNone(self.step())

    def test_at_most_forty_newest_first_and_one_per_thread(self):
        self.history(*(mail(f'q{n}', 8 + n / 4, LEE, f'Question {n}', 'Could you look at this?') for n in range(60)),
                     mail('again', 25, LEE, 'Question 0 before', 'Could you look?', thread_id='t-q0'))
        self.ended()
        self.assertEqual(self.step(), 40)
        self.assertIn('Question 0', self.titles()); self.assertNotIn('Question 59', self.titles()); self.assertNotIn('Question 0 before', self.titles())

    def test_the_review_is_told_which_are_older_and_the_page_never_calls_them_new(self):
        self.history(mail('ask', 16, LEE, 'The form', 'Can you send me the signed form?'))
        self.ended(); self.step()
        ids = self.app.look_back_ids()
        self.assertEqual(len(ids), 1)
        rule = review_words.look_back_rule(ids)
        view = [{'id': next(iter(ids)), 'kind': 'gmail.message'}]
        self.assertIn(rule, batch_prompt(['work'], view, {}, {}, look_back=ids))
        self.assertNotIn('older than the past week', batch_prompt(['work'], [{'id': 999, 'kind': 'gmail.message'}], {}, {}, look_back=ids))
        self.assertIn(rule, review_words.review_prompt('r', ['work'], look_back=ids))
        with self.store.connect() as db:
            db.execute('INSERT INTO analyses(id,started_at,finished_at,items,status) VALUES(?,?,?,?,?)',
                       ('x', NOW.isoformat(), NOW.isoformat(), json.dumps([{'id': i, 'version': 1} for i in ids]), 'complete'))
            self.assertIsNone(check_now.mail_check(db, NOW))

    def waits(self, hours=0, **mark):
        """How many minutes a new mail from a person and a bill's notice wait, after the first look."""
        at = NOW + dt.timedelta(hours=hours)
        out = []
        for key, who in (('p', LEE), ('n', 'Energy <no-reply@energy.example>')):
            self.store.commit_page('work', None, [{**mail(key + str(hours), 0, who, 'Hello', 'Hi'), 'occurred_at': at.isoformat()}])
            with self.store.connect() as db:
                db.execute('UPDATE events SET ingested_at=? WHERE analyzed_version<version', (at.isoformat(),))
                out.append(round((dt.datetime.fromisoformat(self.app.review_queue(db, at)['starts_at']) - at).total_seconds() / 60))
                db.execute('UPDATE events SET analyzed_version=version')
        return out

    def reviewed(self, n, at=NOW):
        with self.store.connect() as db:
            for i in range(n):
                db.execute("INSERT INTO review_runs(run_id,status,started_at,finished_at,updated_at) VALUES(?,'ok',?,?,?)", (f'r{i}{at}', *[at.isoformat()] * 3))

    def test_new_mail_waits_less_on_the_first_day_until_the_first_to_do(self):
        with self.store.connect() as db:
            db.execute("INSERT OR REPLACE INTO milestones(name,at) VALUES('tracking_since',?)", ((NOW - dt.timedelta(hours=1)).isoformat(),))
        self.assertEqual(self.waits(), [15, 45])  # the first look isn't over yet
        self.ended(hours=0.5)
        self.assertEqual(self.waits(1), [3, 15])
        self.reviewed(1, NOW + dt.timedelta(hours=2))
        self.assertEqual(self.waits(2), [3, 15])  # the gap after a review is as short
        self.assertEqual(self.waits(24), [15, 45])  # its second day
        self.reviewed(11)
        self.assertEqual(self.waits(3), [15, 45])  # twelve reviews

    def test_the_first_to_do_ends_the_short_waits(self):
        self.ended()
        with self.store.connect() as db:
            db.execute("INSERT OR REPLACE INTO milestones(name,at) VALUES('tracking_since',?)", (NOW.isoformat(),))
        self.assertEqual(self.waits(), [3, 15])
        self.to_do()
        self.assertEqual(self.waits(1), [15, 45])


if __name__ == '__main__':
    unittest.main()
