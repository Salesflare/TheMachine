"""Several calendar changes of one to-do, approved with one press (machine/store/calendar_steps.py). Made-up people, no provider."""
import json
import types
import unittest
from pathlib import Path

import test_calendar_writes as tcw
import test_preparation as p
import next_actions
import timeutil
from machine import cards
from machine.sending import calendar_writes


def event(at, **extra):
    return {'kind': 'calendar', 'op': 'create', 'calendar': 'cal', 'title': f'Session {at}', 'start': f'2027-01-{at:02}T15:00:00+01:00', 'end': f'2027-01-{at:02}T16:00:00+01:00', **extra}


class Broken(tcw.FakeGoogle):
    """Refuses the events with these titles."""
    refused = ()

    def run(self, command, **kwargs):
        shown = json.loads(Path(command[command.index('--body') + 1][1:]).read_text())
        self.answer = types.SimpleNamespace(returncode=1, stdout=json.dumps({'error': {'message': '{"code": 403}'}}), stderr='') if shown['summary'] in self.refused else None
        found = super().run(command, **kwargs)
        if self.answer:
            self.writes.pop()
        return found


class Steps(unittest.TestCase):
    setUp = p.Preparation.setUp
    job = p.Preparation.job
    accept = p.Preparation.accept

    def saved(self, *steps):
        self.app.config = tcw.CONFIG
        self.accept();self.app.preparation_step(lambda r: {'status': 'admitted'})
        self.app.action('prepare', {'suggestion_id': self.sid, 'job_id': self.job()['job_id'], 'body': 'Ready to add them.', 'next_actions': list(steps), 'outcome': 'needs_you', 'needs': 'Add them'})
        with self.store.connect() as db:
            db.execute("UPDATE preparation_runs SET status='ok',finished_at=?", (timeutil.now(),))
        return self.steps()

    def row(self):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM suggestions WHERE id=?', (self.sid,)).fetchone())

    def steps(self):
        return next_actions.actions(self.row()['next_action'])

    def jobs(self):
        with self.store.connect() as db:
            return {r['revision']: r['status'] for r in db.execute('SELECT revision,status FROM action_jobs')}

    def press(self, revisions, approval='tap', **extra):
        return self.app.action('confirm_action', {'suggestion_id': self.sid, 'revision': revisions[0], 'revisions': revisions, 'approval_id': approval, **extra}, owner_dashboard=True)

    def test_nine_with_the_same_guests_go_out_once_each_with_one_press(self):
        with self.store.connect() as db:
            ref = json.loads(db.execute('SELECT event_ids FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0])[0]
            kept = json.loads(db.execute('SELECT metadata FROM events WHERE id=?', (ref,)).fetchone()[0])
            db.execute('UPDATE events SET metadata=? WHERE id=?', (json.dumps({**kept, 'from': 'Dana Reed <dana@acme.example>'}), ref))
        all_of = [a['revision'] for a in self.saved(*(event(n, guests=['dana@acme.example']) for n in range(1, 10)))]
        google = tcw.FakeGoogle()
        transport = next_actions.ActionTransport(None, None, calendar=google.transport())
        with tcw.granted(google):
            self.assertIsNone(self.app.action_step(transport))
            self.assertEqual(google.writes, [])   # nothing before the press
            self.press(all_of)
            for _ in range(4):
                self.assertEqual(self.app.action_step(transport), 'sent')
            self.press(all_of, 'again')   # after a restart, or a second press: only what is left
            for _ in range(5):
                self.assertEqual(self.row()['status'], 'prepared')
                self.assertEqual(self.app.action_step(transport), 'sent')
            self.assertIsNone(self.app.action_step(transport))
        self.assertEqual([w[2]['summary'] for w in google.writes], [f'Session {n}' for n in range(1, 10)])
        self.assertEqual({w[1]['sendUpdates'] for w in google.writes}, {'all'})
        self.assertEqual(self.row()['status'], 'completed')
        with self.store.connect() as db:
            said = [r[0] for r in db.execute("SELECT feedback FROM decisions WHERE choice='complete'")]
        self.assertIn('9 events, invited 1 person', said[-1])

    def test_one_that_fails_is_the_only_one_left(self):
        all_of = [a['revision'] for a in self.saved(*(event(n) for n in range(1, 5)))]
        google = Broken()
        google.refused = ('Session 3',)
        transport = next_actions.ActionTransport(None, None, calendar=google.transport())
        with tcw.granted(google):
            self.press(all_of)
            for _ in range(4):
                self.app.action_step(transport)
            self.assertEqual([self.jobs()[r] for r in all_of], ['sent', 'sent', 'failed', 'sent'])
            self.assertEqual(self.row()['status'], 'prepared')
            google.refused = ()
            self.app.action('confirm_action', {'suggestion_id': self.sid, 'revision': all_of[2], 'approval_id': 'once-more'}, owner_dashboard=True)
            self.assertEqual(self.app.action_step(transport), 'sent')
        self.assertEqual(sorted(w[2]['summary'] for w in google.writes), [f'Session {n}' for n in range(1, 5)])
        self.assertEqual(self.row()['status'], 'completed')

    def test_all_are_approved_or_none(self):
        all_of = [a['revision'] for a in self.saved(event(1), event(2))]
        with self.assertRaisesRegex(ValueError, 'changed or is no longer ready'):
            self.press([all_of[0], 'f' * 12])
        with self.assertRaises(ValueError):
            self.press([all_of[0], all_of[0]])
        self.assertEqual(self.jobs(), {})
        with self.assertRaisesRegex(ValueError, 'approved in the dashboard'):   # a chat never approves a list
            self.app.action('confirm_action', {'suggestion_id': self.sid, 'revision': all_of[0], 'revisions': all_of, 'approval_id': 'telegram:1'})

    def test_twelve_at_most_each_event_once_and_other_steps_stay_few(self):
        check = lambda *steps: next_actions.validate(list(steps), tcw.CONFIG, set())  # noqa: E731
        link = lambda n: {'kind': 'open', 'label': f'Open page {n}', 'url': f'https://example.com/{n}'}  # noqa: E731
        self.assertEqual(len(check(*(event(n) for n in range(1, 13)), link(1))['actions']), 13)
        with self.assertRaisesRegex(ValueError, 'At most 12'):
            check(*(event(n) for n in range(1, 14)))
        with self.assertRaisesRegex(ValueError, 'distinct'):
            check(event(1), event(1, location='Elsewhere'))
        with self.assertRaisesRegex(ValueError, 'one to three'):
            check(event(1), link(1), link(2), link(3))

    def test_telegram_has_one_button_to_the_review_of_all(self):
        self.saved(*(event(n) for n in range(1, 10)))
        row = {**self.row(), 'next_actions': self.steps(), 'action_status': {}}
        buttons = [b for block in cards.controls(row, 'https://machine.example/')['blocks'] for b in block.get('buttons') or ()]
        links = [b for b in buttons if 'send=' in str(b['action'].get('url'))]
        self.assertEqual([b['label'] for b in links], ['Review 9 events'])
        self.assertTrue(links[0]['action']['url'].endswith('&all=1'))

    def test_telegram_waits_while_some_are_on_their_way(self):
        self.saved(*(event(n) for n in range(1, 10)))
        def links(*states):
            steps = [{**a, 'state': {'status': s} if s else {}} for a, s in zip(self.steps(), states)]
            found = cards.controls({**self.row(), 'next_actions': steps, 'action_status': {}}, 'https://machine.example/')['blocks']
            return [b['label'] for block in found for b in block.get('buttons') or () if 'send=' in str(b['action'].get('url'))]
        self.assertEqual(links(*['sent'] * 7, 'failed', 'queued'), [])
        self.assertEqual(links(*['sent'] * 7, 'failed', 'sent'), ['Add to calendar'])

    def test_what_was_done_in_one_line(self):
        done = lambda *found: calendar_writes.done_all([{'kind': 'calendar', 'op': op, 'calendar_name': where, 'title': 'A'} for op, where in found])  # noqa: E731
        self.assertEqual(done(('create', 'Kids'), ('create', 'Kids')), 'Added to Kids: 2 events')
        self.assertEqual(done(('create', 'Kids'), ('delete', 'Kids')), 'Changed in the calendar: 2 events')


if __name__ == '__main__':
    unittest.main()
