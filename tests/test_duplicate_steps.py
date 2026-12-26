"""Duplicate protection beyond email replies (machine/store/action_effects.py): a final step (Pay, Book, Submit, Sign)
that names the one numbered thing it acts on, and changes that add a new copy each time (a calendar event, a Linear
issue or comment, a new doc). Three states: done already elsewhere (a completed record with the same key: "Already
done"), tried elsewhere without a confirmed outcome ("Tried …, outcome unknown", and its Confirm run checks the source
first), and a legitimate repeat (no note). Same amount, payee or words alone never count. No live services."""
import json
import unittest

import next_actions
from machine import timeutil
import test_preparation as p
from machine.owner_error import OwnerError
from machine.store import action_effects

PAY = {'kind': 'finish', 'label': 'Pay Acme invoice', 'url': 'https://bank.invalid/transfer',
       'instructions': 'Transfer EUR 120.00 to Acme, reference INV-2026-0142.',
       'preview': 'EUR 120.00 to Acme, reference INV-2026-0142.', 'ref': {'by': 'Acme', 'id': 'INV-2026-0142'}}
UNKNOWN = 'UNKNOWN outcome'


class FinishSteps(unittest.TestCase):
    setUp = p.Preparation.setUp
    job = p.Preparation.job

    def ended(self):
        with self.store.connect() as db:
            db.execute("UPDATE preparation_runs SET status='ok',finished_at=?", (timeutil.now(),))

    def offer(self, step, slug):
        """A new to-do whose run offers this final step; returns the step as saved (with its revision)."""
        made = self.store.suggest(slug, 'Pay the invoice ' + slug, 'An invoice came in.', [1])
        self.assertFalse(made['duplicate'])
        self.sid = made['id']
        with self.store.connect() as db:
            db.execute("UPDATE deliveries SET status='sent',message_id='100' WHERE suggestion_id=?", (self.sid,))
        self.store.decide(self.sid, 'accept', '', 'click-' + slug, 'telegram')
        self.app.preparation_step(lambda r: {'status': 'admitted'})
        self.app.action('prepare', {'suggestion_id': self.sid, 'job_id': self.job()['job_id'], 'body': 'Ready to pay.',
                                    'next_actions': [step], 'outcome': 'needs_you', 'needs': 'Confirm'})
        self.ended()
        with self.store.connect() as db:
            return next_actions.actions(db.execute('SELECT next_action FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0])[0]

    def confirm(self, action):
        self.app.action('confirm_action', {'suggestion_id': self.sid, 'revision': action['revision'], 'approval_id': 'confirm-' + self.sid},
                        owner_dashboard=True)
        calls = []
        self.app.preparation_step(lambda r: calls.append(r) or {'status': 'admitted'})
        return next((r['message'] for r in calls if r.get('message')), '')

    def finish(self, state, step=PAY, slug='pay-1'):
        """One to-do's step confirmed and its run's result saved with this finish_state."""
        action = self.offer(step, slug)
        self.confirm(action)
        self.app.action('prepare', {'suggestion_id': self.sid, 'job_id': self.job()['job_id'], 'body': 'Paid; bank receipt TX-991.',
                                    'next_actions': [step], 'outcome': 'done' if state == 'completed' else 'needs_you', 'asked': [],
                                    **({} if state == 'completed' else {'needs': 'Check the bank'}), 'finish_state': state})
        self.ended()
        return self.sid

    def note(self):
        with self.store.connect() as db:
            row = dict(db.execute('SELECT * FROM suggestions WHERE id=?', (self.sid,)).fetchone())
            return self.store.suggestion_result(row, db)['next_actions'][0].get('earlier_reply')

    def test_a_completed_payment_with_the_same_reference_is_done_already(self):
        first = self.finish('completed')
        with self.store.connect() as db:
            row = dict(db.execute('SELECT * FROM action_effects').fetchone())
        self.assertEqual((row['suggestion_id'], row['kind'], row['effect_key']), (first, 'finish', action_effects.key(PAY)[0]))
        again = self.offer({**PAY, 'preview': 'EUR 120,00 to ACME BV.', 'ref': {'by': ' acme ', 'id': 'inv 2026/0142'}}, 'pay-2')
        note = self.note()
        self.assertEqual(note['id'], first)
        self.assertTrue(note['warning'].startswith('Already done '))
        message = self.confirm(again)  # a note only: the owner's Confirm still runs it
        self.assertIn(PAY['instructions'], message)
        self.assertNotIn(UNKNOWN, message)

    def test_same_amount_payee_and_words_without_the_same_reference_never_warn(self):
        self.finish('completed')
        for n, step in enumerate(({**PAY, 'ref': {'by': 'Acme', 'id': 'INV-2026-0143'}},  # the next invoice
                                  {**PAY, 'ref': {'by': 'Beta', 'id': 'INV-2026-0142'}},  # another issuer's number
                                  {**PAY, 'label': 'Book Acme invoice review'},  # another step on the same invoice
                                  {k: v for k, v in PAY.items() if k != 'ref'})):  # no reference at all
            with self.subTest(step=step.get('ref'), label=step['label']):
                self.offer(step, f'other-{n}')
                self.assertIsNone(self.note())

    def test_an_unconfirmed_payment_elsewhere_is_checked_before_paying(self):
        first = self.finish('uncertain')
        again = self.offer(PAY, 'pay-2')
        note = self.note()
        self.assertEqual(note['id'], first)
        self.assertTrue(note['warning'].startswith('Tried '))
        self.assertIn('outcome unknown', note['warning'])
        self.assertIn(UNKNOWN, self.confirm(again))

    def test_a_payment_shown_not_done_elsewhere_gets_no_note(self):
        self.finish('not_performed')
        again = self.offer(PAY, 'pay-2')
        self.assertIsNone(self.note())
        self.assertNotIn(UNKNOWN, self.confirm(again))

    def test_occurrences_of_one_recurring_to_do_are_a_legitimate_repeat(self):
        first = self.finish('completed')
        self.offer(PAY, 'pay-2')
        self.assertIsNotNone(self.note())
        with self.store.connect() as db:
            db.execute('CREATE TABLE IF NOT EXISTS recurring_cards(suggestion_id TEXT PRIMARY KEY,series_id TEXT NOT NULL,due TEXT NOT NULL,created_at TEXT NOT NULL)')
            for sid in (first, self.sid):
                db.execute("INSERT OR REPLACE INTO recurring_cards VALUES(?,'rent','2026-10-01',?)", (sid, timeutil.now()))
        self.assertIsNone(self.note())

    def test_ref_is_checked_when_saved(self):
        for ref in ({'by': 'Acme'}, {'by': 'Acme', 'id': ''}, {'by': 'Acme', 'id': 'A\nB'}, 'INV-1', {'by': 'Acme', 'id': 'x' * 101},
                    {'by': 'Acme', 'id': '1', 'amount': '120'}):
            with self.subTest(ref=ref), self.assertRaises((ValueError, OwnerError)):
                next_actions.validate({**PAY, 'ref': ref}, {}, [])
        self.assertEqual(next_actions.validate(PAY, {}, [])['ref'], PAY['ref'])


CREATE = {'kind': 'calendar', 'op': 'create', 'calendar': 'primary', 'calendar_name': 'Work', 'title': 'Pilot kickoff',
          'start': '2026-10-20T10:00:00+00:00', 'end': '2026-10-20T10:30:00+00:00', 'guests': ['sam@client.example'], 'revision': 'r1'}


class Changes(unittest.TestCase):
    setUp = p.Preparation.setUp

    def done(self, action, sid='earlier'):
        with self.store.connect() as db:
            db.execute('INSERT INTO action_effects(job_id,suggestion_id,at,kind,effect_key) VALUES(?,?,?,?,?)',
                       ('job-' + sid + action.get('revision', ''), sid, '2026-10-19T08:00:00+00:00', action['kind'], action_effects.key(action)[0]))

    def note(self, action):
        with self.store.connect() as db:
            return action_effects.reply_note(db, self.sid, action).get('earlier_reply')

    def test_a_second_identical_add_from_another_to_do_is_done_already(self):
        comment = {'kind': 'linear', 'op': 'comment', 'account_id': 'lin', 'issue': 'ENG-7', 'body': 'Fixed in 1.2.', 'revision': 'r2'}
        issue = {'kind': 'linear', 'op': 'create', 'account_id': 'lin', 'team': 'ENG', 'title': 'Export fails', 'description': 'Steps…', 'revision': 'r3'}
        doc = {'kind': 'doc_write', 'op': 'create', 'account_id': 'docs', 'title': 'Pilot plan', 'body': 'Goals', 'revision': 'r4'}
        for action in (CREATE, comment, issue, doc):
            with self.subTest(kind=action['kind'], op=action['op']):
                self.assertIsNone(self.note(action))
                self.done(action)
                self.assertEqual(self.note({**action, 'label': 'Other words', 'revision': 'new'}),
                                 {'warning': self.note(action)['warning'], 'id': 'earlier'})
                self.assertTrue(self.note(action)['warning'].startswith('Already done '))

    def test_changes_that_differ_or_set_a_state_never_warn(self):
        self.done(CREATE)
        for action in ({**CREATE, 'start': '2026-10-27T10:00:00+00:00', 'end': '2026-10-27T10:30:00+00:00'},  # next week's
                       {**CREATE, 'guests': ['kim@client.example']},  # same title and time, someone else
                       {**CREATE, 'calendar': 'home'}):
            with self.subTest(action=action):
                self.assertIsNone(self.note(action))
        update = {'kind': 'calendar', 'op': 'update', 'event_id': 'ev1', 'title': 'Pilot kickoff', 'start': CREATE['start'], 'revision': 'u'}
        state = {'kind': 'linear', 'op': 'state', 'account_id': 'lin', 'issue': 'ENG-7', 'state': 'Done', 'revision': 's'}
        edit = {'kind': 'doc_write', 'op': 'edit', 'file_id': 'f1', 'changes': [{'find': 'a', 'replace': 'b'}], 'revision': 'e'}
        for action in (update, state, edit):  # checked against the provider when they run: no note
            with self.subTest(op=action['op']):
                self.done(action)
                self.assertIsNone(self.note({**action, 'revision': 'again'}))

    def test_its_own_record_is_no_earlier_one(self):
        self.done(CREATE, sid=self.sid)
        with self.store.connect() as db:
            db.execute("INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id) "
                       "VALUES(?,?,?,?,'sent',?,?,'tap','dashboard','')",
                       ('job-' + self.sid + 'r1', self.sid, 'r1', json.dumps(CREATE), timeutil.now(), timeutil.now()))
        self.assertIsNone(self.note(CREATE))


if __name__ == '__main__':
    unittest.main()
