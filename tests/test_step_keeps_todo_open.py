"""Carrying out one step of a to-do never closes it while another step still waits for the owner (2026-11-06: a confirmed
doc cleanup went through, its run saved only an Open doc link, and the to-do closed with the reply email unsent: "we
haven't emailed him yet... and you're closing it?"). The run's result keeps the other steps; the to-do is done when all
of them are, or when the owner marks it done. Synthetic data only."""
import unittest

import test_chat_do_now as dn
import test_next_actions as tn
import test_ux as ux
import json
import machine.app.preparation as preparation
import machine.cards as machine_cards
import machine.store.decisions as machine_store_decisions
from machine.store import outcomes
import next_actions
import timeutil

CLEANUP, PLACEMENT = dn.CLEANUP, dn.PLACEMENT
OPEN = {'kind': 'open', 'label': 'Open Google Doc', 'url': 'https://docs.example.invalid/d/42/edit'}


class StepKeepsTodoOpen(unittest.TestCase):
    setUp = ux.UX.setUp
    row = ux.UX.row
    draft = tn.NextActions.draft
    say = dn.ChatDoNow.say

    def app(self):
        if not hasattr(self, '_app'):
            self._app = tn.NextActions.app(self)
        return self._app

    def job(self):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM preparations').fetchone())

    def steps(self):
        return {next_actions.label(s): s for s in self.row()['next_actions']}

    def ready(self, steps):
        """The to-do as an owner had it: a doc cleanup to confirm and the reply email to send."""
        self.store.decide(self.sid, 'accept', '', 'tap', 'dashboard')
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='running'")
        self.app().action('prepare', {'suggestion_id': self.sid, 'job_id': self.job()['job_id'], 'body': 'The cleanup and the reply are ready.',
                                      'next_actions': steps, 'outcome': 'needs_you', 'needs': 'confirm the cleanup, then send the email'})
        return self.steps()

    def confirm(self, step):
        """The owner's Confirm: the step's own run starts."""
        self.app().action('confirm_action', {'suggestion_id': self.sid, 'revision': step['revision'], 'approval_id': 'confirm-' + step['revision']},
                          owner_dashboard=True)
        self.app().preparation_step(lambda r: {'status': 'admitted'})
        return self.job()['job_id']

    def closed(self):
        with self.store.connect() as db:
            return db.execute("SELECT count(*) FROM decisions WHERE suggestion_id=? AND choice='complete'", (self.sid,)).fetchone()[0]

    def test_a_confirmed_doc_edit_keeps_the_unsent_email_and_the_to_do_open(self):
        before = self.ready([CLEANUP, self.draft()])
        email = before['Send']
        run = self.confirm(before['Confirm document cleanup'])
        # The run did the cleanup and saved, as it did that night: done, with only the doc's link
        saved = self.app().action('prepare', {'suggestion_id': self.sid, 'job_id': run, 'body': 'Cleaned up the doc formatting.',
                                              'next_actions': [OPEN], 'outcome': 'done', 'finish_state': 'completed'})
        self.assertEqual(saved['status'], 'prepared')
        row = self.row()
        self.assertEqual(row['status'], 'prepared')
        self.assertEqual(self.closed(), 0)
        self.assertIsNone(row['done_report'])
        after = self.steps()
        self.assertEqual(after['Send'], email)  # the draft exactly as it was: same revision, text and recipient
        self.assertIn('Open Google Doc', after)
        self.assertNotIn('Confirm document cleanup', after)  # that step is done
        self.assertIsNone(row['outcome'])
        self.assertIn('Send', [b['label'] for b in machine_cards.controls(row)['blocks'][0]['buttons']])
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT status FROM action_jobs WHERE revision=?", (before['Confirm document cleanup']['revision'],)).fetchone()[0], 'done')
        # Sending the email is the last step: then the to-do is done
        with self.store.connect() as db:
            db.execute("INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id) "
                       "VALUES('send-1',?,?,'{}','sent',?,?,'send','dashboard','')", (self.sid, email['revision'], timeutil.now(), timeutil.now()))
            self.assertTrue(machine_store_decisions.settle_sent(self.store, db, self.sid, 'send-1', 'Send'))
        self.assertEqual(self.row()['status'], 'completed')

    def test_a_result_that_keeps_needs_you_also_keeps_the_draft(self):
        before = self.ready([CLEANUP, self.draft()])
        run = self.confirm(before['Confirm document cleanup'])
        self.app().action('prepare', {'suggestion_id': self.sid, 'job_id': run, 'body': 'Cleaned up the doc formatting.',
                                      'next_actions': [OPEN], 'outcome': 'needs_you', 'needs': 'check the doc', 'finish_state': 'completed'})
        self.assertEqual(self.steps()['Send'], before['Send'])
        self.assertEqual(json.loads(self.row()['outcome'])['needs'], 'check the doc')

    def test_another_confirm_stays_too(self):
        before = self.ready([CLEANUP, PLACEMENT, self.draft()])
        run = self.confirm(before['Confirm document cleanup'])
        self.app().action('prepare', {'suggestion_id': self.sid, 'job_id': run, 'body': 'Cleaned up the doc formatting.',
                                      'next_actions': [OPEN], 'outcome': 'done', 'finish_state': 'completed'})
        after = self.steps()
        self.assertEqual(after['Confirm placement update'], before['Confirm placement update'])
        self.assertEqual(after['Send'], before['Send'])
        self.assertEqual(self.row()['status'], 'prepared')
        self.assertEqual(self.closed(), 0)

    def test_a_new_draft_in_the_result_replaces_the_old_one(self):
        before = self.ready([CLEANUP, self.draft()])
        run = self.confirm(before['Confirm document cleanup'])
        self.app().action('prepare', {'suggestion_id': self.sid, 'job_id': run, 'body': 'Cleaned up the doc; the reply now mentions it.',
                                      'next_actions': [OPEN, self.draft(body='Cleaned up, here it is.')], 'outcome': 'needs_you',
                                      'needs': 'check the draft and send it', 'finish_state': 'completed'})
        drafts = [s for s in self.row()['next_actions'] if s['kind'] == 'email']
        self.assertEqual([d['body'] for d in drafts], ['Cleaned up, here it is.'])

    def finished(self, **extra):
        """The doc cleanup, the to-do's only step, confirmed and gone through, saved with `extra`."""
        run = self.confirm(self.ready([CLEANUP])['Confirm document cleanup'])
        return self.app().action('prepare', {'suggestion_id': self.sid, 'job_id': run, 'body': 'Cleaned up the doc formatting.',
                                             'next_actions': [OPEN], 'finish_state': 'completed', **extra})

    def test_a_reply_the_finished_step_leaves_keeps_the_to_do_open(self):
        # 2026-12-23: a confirmed signing closed the to-do while its mail also asked for more, and nobody had answered it
        self.finished(next_actions=[OPEN, self.draft()], outcome='needs_you', needs='check the draft and send it')
        self.assertEqual((self.row()['status'], self.closed()), ('prepared', 0))
        self.assertIsNone(self.row()['done_report'])
        self.assertIn('Send', self.steps())

    def test_what_the_finished_step_says_is_left_keeps_the_to_do_open_without_a_draft(self):
        for extra in ({'outcome': 'needs_you', 'needs': 'Which day suits you for the call they ask for?'}, {'outcome': 'waiting', 'waiting_on': 'Pat picks a date'}):
            with self.subTest(**extra):
                self.setUp()
                self.__dict__.pop('_app', None)
                self.assertEqual(self.finished(**extra)['status'], 'prepared')
                self.assertEqual((self.row()['status'], self.closed()), ('prepared', 0))
                self.assertEqual(json.loads(self.row()['outcome'])['state'], extra['outcome'])
                with self.store.connect() as db:  # the step itself is on record as done, never offered again
                    self.assertEqual(db.execute('SELECT status FROM action_jobs').fetchone()[0], 'done')

    def test_with_nothing_left_the_finished_step_closes_the_to_do(self):
        asked = [{'what': 'clean up the doc', 'open': False}]
        self.assertEqual(self.finished(outcome='done', asked=asked)['status'], 'completed')
        self.assertEqual((self.row()['status'], self.closed()), ('completed', 1))
        with self.store.connect() as db:  # what its run said is kept with the step: closing clears the to-do's own
            kept = json.loads(db.execute('SELECT payload FROM action_jobs').fetchone()[0])['finish_result']
        self.assertEqual((kept['outcome'], kept['asked']), ({'state': 'done'}, asked))

    def aim(self, line, by='review'):
        """The result an earlier review or run gave this to-do."""
        with self.store.connect() as db:
            outcomes.set_done_when(db, self.sid, line, by)

    def test_a_finished_step_that_is_the_result_closes_the_to_do(self):
        # 2026-12-30: the owner confirmed the last step, the run did it and saw it done, and the to-do then waited a week for that very result
        self.aim('The double booking is found and canceled')
        saved = self.finished(outcome='done', asked=[], done_when_met=True)
        self.assertEqual((saved['status'], saved['reported']), ('completed', True))
        self.assertEqual((self.row()['status'], self.closed()), ('completed', 1))
        self.assertTrue(self.row()['done_report'])

    def test_a_finished_step_whose_result_still_has_to_come_waits_for_it(self):
        for said in ({}, {'done_when_met': False}):  # no answer is no
            with self.subTest(**said):
                self.setUp()
                self.__dict__.pop('_app', None)
                self.aim('The airline refunded the ticket')
                self.finished(outcome='done', asked=[], **said)
                self.assertEqual((self.row()['status'], self.closed()), ('prepared', 0))
                self.assertEqual({k: json.loads(self.row()['outcome'])[k] for k in ('state', 'waiting_on')},
                                 {'state': 'waiting', 'waiting_on': 'The airline refunded the ticket'})

    def test_only_a_step_that_went_through_is_the_result(self):
        self.aim('The double booking is canceled')
        self.finished(outcome='needs_you', needs='Check whether it went through', finish_state='uncertain', done_when_met=True)
        self.assertEqual((self.row()['status'], self.closed()), ('prepared', 0))
        with self.store.connect() as db:
            self.assertNotIn(outcomes.MET, json.loads(db.execute('SELECT payload FROM action_jobs').fetchone()[0]))

    def test_a_result_named_with_the_finished_step_is_waited_for(self):
        self.finished(outcome='done', asked=[], done_when='The refund is in')
        self.assertEqual((self.row()['status'], json.loads(self.row()['outcome'])['waiting_on']), ('prepared', 'The refund is in'))

    def test_the_reply_after_a_step_that_was_the_result_closes_it(self):
        self.aim('The doc is cleaned up')
        self.finished(next_actions=[OPEN, self.draft()], outcome='needs_you', needs='check the draft and send it', done_when_met=True)
        self.assertEqual(self.row()['status'], 'prepared')

        def sent():
            with self.store.connect() as db:
                db.execute("INSERT OR REPLACE INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id) "
                           "VALUES('send-1',?,?,'{}','sent',?,?,'send','dashboard','')", (self.sid, self.steps()['Send']['revision'], timeutil.now(), timeutil.now()))
                machine_store_decisions.settle_sent(self.store, db, self.sid, 'send-1', 'Send')
            return self.row()['status']
        with self.store.connect() as db:  # not on a result that changed since, nor once the owner took it back
            row = dict(db.execute('SELECT * FROM suggestions').fetchone())
            self.assertFalse(outcomes.result_reached(db, {**row, 'done_when': 'Sam approved the doc'}))
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('back',?,'reopen','','dashboard',?)", (self.sid, timeutil.now()))
            self.assertFalse(outcomes.result_reached(db, row))
            db.execute("DELETE FROM decisions WHERE id='back'")
        self.assertEqual(sent(), 'completed')

    def test_a_message_never_counts_as_the_result(self):
        self.assertEqual(outcomes.reaches([{'kind': 'email', 'done_when_met': True}, {'kind': 'finish', 'done_when_met': True}], 'Paid'), [{'kind': 'email'}, {'kind': 'finish'}])
        self.assertEqual(outcomes.reaches({'kind': 'linear', 'done_when_met': True}, 'Closed'), {'kind': 'linear', 'done_when_met': 'Closed'})
        self.assertEqual(outcomes.reaches({'kind': 'linear', 'done_when_met': 'Something else'}, 'Closed'), {'kind': 'linear'})
        self.assertEqual(outcomes.reaches({'kind': 'linear', 'done_when_met': True}, None), {'kind': 'linear'})

    def test_a_run_that_names_something_open_cannot_save_done(self):
        with self.assertRaisesRegex(ValueError, 'still open: send the photos'):
            self.finished(outcome='done', asked=[{'what': 'clean up the doc', 'open': False}, {'what': 'send the photos', 'open': True}])
        with self.assertRaisesRegex(ValueError, 'read its messages once more'):  # nor without saying what was asked
            self.app().action('prepare', {'suggestion_id': self.sid, 'job_id': self.job()['job_id'], 'body': 'Cleaned up the doc formatting.',
                                          'next_actions': [OPEN], 'finish_state': 'completed', 'outcome': 'done'})
        with self.assertRaisesRegex(ValueError, 'read its messages once more'):  # a done without finish_state counts as completed too
            self.app().action('prepare', {'suggestion_id': self.sid, 'job_id': self.job()['job_id'], 'body': 'Cleaned up the doc formatting.',
                                          'next_actions': [OPEN], 'outcome': 'done'})
        self.assertEqual(self.closed(), 0)

    def test_a_confirmed_step_is_told_to_look_for_what_is_left(self):
        asked = []
        step = self.ready([CLEANUP])['Confirm document cleanup']
        self.app().action('confirm_action', {'suggestion_id': self.sid, 'revision': step['revision'], 'approval_id': 'c'}, owner_dashboard=True)
        self.app().preparation_step(lambda r: asked.append(r) or {'status': 'admitted'})
        message = next(r['message'] for r in asked if r.get('message'))
        self.assertIn(preparation.FINISH_LEFT, message)
        self.assertNotIn(preparation.FINISH_LEFT, preparation.preparation_prompt({'job_id': 'j', 'suggestion_id': 's'}))
        self.assertNotIn('done_when_met', message)  # asked only where a to-do has a result
        said = preparation.preparation_prompt({'job_id': 'j', 'suggestion_id': 's', 'done_when': 'The booking is canceled', 'finish': next_actions.actions(step)[0]})
        self.assertIn(preparation.FINISH_RESULT.format('The booking is canceled'), said)

    def test_a_step_run_on_the_owners_word_keeps_the_draft(self):
        before = self.ready([self.draft()])
        job = self.say('there are some weird a tags on headers in the doc, fix it', 'chat-fix')
        saved = self.app().action('prepare', {'suggestion_id': self.sid, 'job_id': job, 'body': 'Cleaning up the doc now.',
                                              'next_actions': [CLEANUP], 'outcome': 'needs_you', 'needs': 'check the doc',
                                              'note_kind': 'new_ask', 'do_now': True})
        self.assertEqual(saved['done_now'], {'status': 'queued'})
        self.assertEqual(self.steps()['Send'], before['Send'])
        with self.store.connect() as db:  # only the asked step runs; the email still waits for Send
            self.assertEqual([r[0] for r in db.execute('SELECT revision FROM action_jobs')], [self.steps()['Confirm document cleanup']['revision']])

    def test_an_ordinary_chat_turn_still_drops_what_the_owner_no_longer_wants(self):
        self.ready([CLEANUP, self.draft()])
        self.only('skip the doc, just the email', self.draft(), True)
        self.assertEqual(list(self.steps()), ['Send'])

    def test_and_the_other_way_around(self):
        self.ready([CLEANUP, self.draft()])
        self.only('no email, just the doc', CLEANUP, True)
        self.assertEqual(list(self.steps()), ['Confirm document cleanup'])

    def test_a_step_that_was_only_forgotten_stays(self):
        self.ready([CLEANUP, self.draft()])
        self.only('make the email shorter', self.draft(), False)
        self.assertEqual(set(self.steps()), {'Send', 'Confirm document cleanup'})

    def only(self, words, step, drop):
        """A chat turn that saves this step alone: it is asked about the other one, which is still there, and says whether it goes."""
        job = self.say(words, 'chat-skip')
        save = {'suggestion_id': self.sid, 'job_id': job, 'body': 'Only this one now.', 'next_actions': [step], 'outcome': 'needs_you',
                'needs': 'check it', 'note_kind': 'new_ask'}
        with self.assertRaisesRegex(ValueError, 'drop_draft:false.*drop_draft:true'):
            self.app().action('prepare', save)
        self.assertEqual(len(self.steps()), 2)
        self.app().action('prepare', {**save, 'drop_draft': drop})

    def test_which_steps_count_as_the_same(self):
        email = {'kind': 'email', 'to': ['Pat@example.com']}
        self.assertEqual(next_actions.step_target(email), next_actions.step_target({'kind': 'email', 'to': ['pat@example.com']}))
        self.assertNotEqual(next_actions.step_target(email), next_actions.step_target({'kind': 'email', 'to': ['sam@example.com']}))
        self.assertNotEqual(next_actions.step_target(CLEANUP), next_actions.step_target(PLACEMENT))  # two Confirms on one doc
        self.assertEqual(next_actions.step_target({'kind': 'email', 'thread_id': 't1', 'to': ['x@example.com']})[1], 't1')


if __name__ == '__main__':
    unittest.main()
