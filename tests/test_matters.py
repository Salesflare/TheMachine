"""A to-do with a line for each thing a change touches (machine/store/matters.py): every line has its own step and its own approval, and the
to-do is done once no line needs anything. Made-up people, no model, no provider."""
import hashlib
import json
import re
import unittest
from pathlib import Path

import test_preparation as p
import next_actions
import timeutil
from machine import cards, chat, todo_kinds, todo_states
from machine.owner_error import OwnerError
from machine.sending import calendar_writes
from machine.store import decisions, findings, matters


def mail(part, to, body='The new time is 23:40.'):
    return {'kind': 'email', 'account_id': 'gmail', 'from': 'me@example.com', 'to': [to], 'cc': [], 'bcc': [], 'subject': 'New time', 'body': body, 'label': 'Send', 'part': part}


def revised(action):
    return {**action, 'revision': hashlib.sha256(next_actions.canonical(action).encode()).hexdigest()[:12]}


class Matters(unittest.TestCase):
    setUp = p.Preparation.setUp

    def make(self, *lines):
        """The to-do with these lines ('sure' or 'ask' per line); gives their ids."""
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            event = json.loads(db.execute('SELECT event_ids FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0])[0]
            db.execute("INSERT INTO findings(id,maker,vein,area,matter,state,text,found_at,shown_at,suggestion_id) VALUES('f','consequences','change','work','m','shown','{}',?,?,?)",
                       (timeutil.now(), timeutil.now(), self.sid))
            return findings.keep_parts(db, 'f', [{'text': {'text': f'line {n}'}, 'sure': 'certain' if kind == 'sure' else 'maybe', 'event_id': event, 'ref': None} for n, kind in enumerate(lines)])

    def ready(self, *steps):
        self.store.code_draft(self.sid, {'kind': 'menu', 'actions': list(steps)} if len(steps) > 1 else steps[0], 'This goes with it:')

    def row(self):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM suggestions WHERE id=?', (self.sid,)).fetchone())

    def states(self):
        with self.store.connect() as db:
            return [r['state'] for r in matters.view(db, self.sid)['parts']]

    def show(self, step, **other):
        """The owner has the review of this step open."""
        with self.store.connect() as db:
            matters.saw(db, self.sid, step['revision'], {**matters.words(step), **other})

    def jobs(self):
        with self.store.connect() as db:
            return db.execute('SELECT count(*) FROM action_jobs').fetchone()[0]

    def send(self, step, approval):
        """The owner reads one step and presses Send under it; what the outbox does after it went out."""
        self.show(step)
        self.store.confirm_action(self.sid, step['revision'], approval, 'dashboard')
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            job = db.execute('SELECT id FROM action_jobs WHERE suggestion_id=? AND revision=?', (self.sid, step['revision'])).fetchone()[0]
            db.execute("UPDATE action_jobs SET status='sent' WHERE id=?", (job,))
            decisions.settle_sent(self.store, db, self.sid, job)

    def test_one_press_sends_one_line_and_the_to_do_stays_until_the_last(self):
        hotel, nora = self.make('sure', 'sure')
        one, two = revised(mail(hotel, 'hotel@example.com')), revised(mail(nora, 'nora@example.com'))
        self.ready(one, two)
        self.send(one, 'a')
        with self.store.connect() as db:
            self.assertEqual([r[0] for r in db.execute('SELECT revision FROM action_jobs')], [one['revision']])
        self.assertEqual((self.states(), self.row()['status']), (['sent', 'open'], 'prepared'))
        self.send(two, 'b')
        self.assertEqual((self.states(), self.row()['status']), (['sent', 'sent'], 'completed'))

    def test_nothing_goes_out_that_was_not_shown_in_full_wherever_the_yes_comes_from(self):
        hotel, nora = self.make('sure', 'sure')
        one, two = revised(mail(hotel, 'hotel@example.com')), revised(mail(nora, 'nora@example.com'))
        self.ready(one, two)
        for source in ('dashboard', 'telegram', 'assistant', 'voice', 'ai_card', 'ai:claude', 'auto', 'auto_follow_up'):
            with self.subTest(source), self.assertRaisesRegex(OwnerError, 'read it'):
                self.store.confirm_action(self.sid, one['revision'], source + ':1', source)
        # Another text, another person or only a part of it is not this message; neither is the other line's
        for other in ({'body': 'The new time is'}, {'to': ['someone@example.com']}, {'subject': ''}, {'cc': ['boss@example.com']}):
            self.show(one, **other)
        self.show(two)
        with self.assertRaisesRegex(OwnerError, 'read it'):
            self.store.confirm_action(self.sid, one['revision'], 'a', 'dashboard')
        self.assertEqual(self.jobs(), 0)
        self.show(one)
        self.store.confirm_action(self.sid, one['revision'], 'a', 'dashboard')
        self.assertEqual(self.jobs(), 1)

    def test_a_text_that_changed_after_it_was_read_is_read_again(self):
        hotel, _ = self.make('sure', 'sure')
        one, new = revised(mail(hotel, 'hotel@example.com')), revised(mail(hotel, 'hotel@example.com', 'The new time is 23:55.'))
        self.ready(one)
        self.show(one)
        self.store.prepare(self.sid, 'Changed again:', next_action=new)
        with self.assertRaisesRegex(OwnerError, 'read it'):
            self.store.confirm_action(self.sid, new['revision'], 'a', 'dashboard')
        with self.assertRaises(OwnerError):
            self.store.confirm_action(self.sid, one['revision'], 'a', 'dashboard')
        self.assertEqual(self.jobs(), 0)

    def test_the_page_says_it_showed_the_same_parts_the_machine_asks_for(self):
        script = (Path(__file__).resolve().parent.parent / 'dashboard/todos-send.js').read_text(encoding='utf-8')
        keys = re.search(r"const sendShown=.*?\[([^\]]+)\]", script)[1]
        self.assertEqual(tuple(k.strip("'") for k in keys.split(',')), matters.SHOWN)

    def test_send_it_in_the_chat_never_picks_a_line_for_them(self):
        hotel, _ = self.make('sure', 'sure')
        one = revised(mail(hotel, 'hotel@example.com'))
        self.ready(one)
        self.show(one)
        with self.store.connect() as db:
            self.assertIn('its own message', chat.unseen_draft(db, self.sid, one['revision']))

    def test_telegram_has_no_send_and_shows_where_to_read_it(self):
        hotel, _ = self.make('sure', 'sure')
        one = revised(mail(hotel, 'hotel@example.com'))
        self.ready(one)
        with self.store.connect() as db:
            row = {**self.row(), 'matter': matters.view(db, self.sid)}
        buttons = [b for block in cards.controls(row, 'https://machine.example/')['blocks'] for b in block['buttons']]
        self.assertEqual([b['action']['value'] for b in buttons if 'send_' in str(b) or 'confirm_' in str(b)], [])
        self.assertEqual([b['label'] for b in buttons if b['action']['type'] == 'url'], ['See what is ready'])
        self.assertIsNone(cards.card_draft(row))

    def test_not_needed_puts_one_line_aside_and_its_step_can_no_longer_go(self):
        hotel, nora = self.make('sure', 'sure')
        one, two = revised(mail(hotel, 'hotel@example.com')), revised(mail(nora, 'nora@example.com'))
        self.ready(one, two)
        self.assertEqual(matters.answer(self.app, self.sid, hotel, 'skipped'), {'state': 'skipped', 'closed': False})
        with self.assertRaises(OwnerError):
            self.store.confirm_action(self.sid, one['revision'], 'a', 'dashboard')
        self.assertEqual(matters.answer(self.app, self.sid, hotel, 'open')['state'], 'open')
        matters.answer(self.app, self.sid, hotel, 'skipped')
        self.send(two, 'b')  # the line put aside doesn't keep the to-do open
        self.assertEqual((self.states(), self.row()['status']), (['skipped', 'sent'], 'completed'))

    def test_a_skip_takes_nothing_back_that_went_out(self):
        hotel, _ = self.make('sure', 'sure')
        one = revised(mail(hotel, 'hotel@example.com'))
        self.ready(one)
        self.send(one, 'a')
        with self.assertRaises(OwnerError):
            matters.answer(self.app, self.sid, hotel, 'skipped')
        self.assertEqual(self.states()[0], 'sent')

    def test_putting_every_line_aside_closes_it(self):
        one, two = self.make('sure', 'ask')
        self.assertFalse(matters.answer(self.app, self.sid, one, 'skipped')['closed'])
        self.assertTrue(matters.answer(self.app, self.sid, two, 'done')['closed'])
        self.assertEqual(self.row()['status'], todo_states.COMPLETED)

    def test_a_question_keeps_it_open_and_never_gets_a_step_before_an_answer(self):
        hotel, meeting = self.make('sure', 'ask')
        with self.assertRaisesRegex(ValueError, 'question'):
            self.ready(revised(mail(meeting, 'guest@example.com')))
        one = revised(mail(hotel, 'hotel@example.com'))
        self.store.prepare(self.sid, 'This goes with it:', next_action=one)
        self.send(one, 'a')
        self.assertEqual(self.row()['status'], 'prepared')

    def test_a_new_preparation_keeps_the_other_lines_steps(self):
        hotel, nora = self.make('sure', 'sure')
        one, two = revised(mail(hotel, 'hotel@example.com')), revised(mail(nora, 'nora@example.com'))
        self.ready(one, two)
        self.store.prepare(self.sid, 'Changed again:', next_action=revised(mail(nora, 'nora@example.com', 'Now it is 23:55.')))
        self.assertEqual([(a['to'], a['body']) for a in next_actions.actions(self.row()['next_action'])],
                         [(['hotel@example.com'], 'The new time is 23:40.'), (['nora@example.com'], 'Now it is 23:55.')])

    def test_a_step_is_only_for_a_line_of_this_to_do(self):
        self.make('sure')
        with self.assertRaisesRegex(ValueError, 'lines'):
            self.ready(revised(mail('0' * 16, 'hotel@example.com')))

    def test_any_other_to_do_has_no_lines(self):
        with self.assertRaisesRegex(ValueError, 'line'):
            self.ready(revised(mail('0' * 16, 'hotel@example.com')))
        with self.store.connect() as db:
            self.assertIsNone(matters.view(db, self.sid))
            self.assertNotIn('matter', todo_kinds.views(db, self.sid, []))
            self.assertFalse(matters.settle(db, self.sid))
            self.assertEqual(matters.steps(db, self.sid, mail(None, 'a@example.com'), None), mail(None, 'a@example.com'))

    def test_eight_lines_have_a_step_each_and_never_two(self):
        steps = [{'kind': 'email', 'part': f'{n:016x}'} for n in range(8)]
        calendar_writes.room(steps)
        for refused in ([*steps, {'kind': 'email', 'part': 'f' * 16}], [steps[0], steps[0]], [{'kind': 'email'}] * 4):
            with self.assertRaises(OwnerError):
                calendar_writes.room(refused)


if __name__ == '__main__':
    unittest.main()
