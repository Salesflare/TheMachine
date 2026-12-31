"""A Do it that is a plain reply is done in one model turn (machine/app/one_turn.py): asked only when the start holds
everything it needs, saved through the run's own save, and handed to the full run in every other case. Offline."""
import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from machine.help import chat as help_chat
from machine.briefings import titles as meeting_titles
from machine import chatgpt_plan
from machine import speed_days
from machine.app import days_ahead
import machine.main as machine_main
from machine.models import direct as model_direct
import timeutil
from machine import model_reply
from machine.prompts import one_turn as prompts
from machine.store import decision_rows, open_drafts

ACCOUNTS = [{'id': 'work-mail', 'service': 'gmail', 'transport': 'gog', 'email': 'robin@larkspur.example', 'boundary': 'work:Larkspur'}]


def mail(source_id, thread, body='Could you confirm you got the signed quote?', **meta):
    return {'account_id': 'work-mail', 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': '2026-11-20T09:15:00+00:00',
            'title': 'Signed quote', 'body': body, 'deleted': False,
            'metadata': {'from': 'Tobias Brandt <tobias@fjordline.example>', 'to': 'Robin Hale <robin@larkspur.example>', 'thread_id': thread,
                         'message-id': f'<{source_id}@mail.example>', **meta}}


def draft(text='Hi Tobias,\n\nYes, it came in fine.\n\nBest,\nRobin', **details):
    return f'DRAFT\n{text}\nEND\n' + json.dumps({'reply_to': 1, 'body': 'Confirms the quote came in.', **details})


class OneTurn(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = {'accounts': ACCOUNTS, 'prepare_ahead': False, 'database': str(Path(self.temp.name) / 'e.sqlite'),
                           'owner_name': 'Robin Hale', 'openclaw_workspace': self.temp.name, 'one_turn_replies': True}
        self.store.accounts, self.store.config = ACCOUNTS, self.app.config
        self.asked, self.reply = [], draft()
        self.app.one_turn_model = self.model
        self.app.one_turn_ahead = lambda job: str(job['decision_id']).startswith('click')  # these are about the turn itself; who gets one: test_only_a_draft_nobody_waits_for_gets_the_turn

    def model(self, text):
        self.asked.append(text)
        if callable(self.reply):
            return self.reply()
        return self.reply

    def todo(self, **meta):
        self.store.commit_page('work-mail', {}, [mail('m1', 'th-41', **meta)])
        return self.app.action('suggest', {'dedupe_key': 'quote', 'title': 'Tell Tobias the quote came in', 'body': 'Tobias asks whether it arrived.',
                                           'event_ids': [1]})['id']

    def do(self, sid, decision='click-1', feedback=''):
        """The starts that went to the Gateway for this press."""
        self.store.decide(sid, 'other' if feedback else 'accept', feedback, decision, 'dashboard')
        return self.step()

    def step(self):
        sent = []
        self.app.preparation_step(lambda request: sent.append(request) or {'status': 'admitted'})
        return [r for r in sent if r.get('message')]

    def rows(self, sid):
        with self.store.connect() as db:
            return (dict(db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone()),
                    dict(db.execute('SELECT * FROM preparations WHERE suggestion_id=?', (sid,)).fetchone()))

    def test_a_plain_reply_is_saved_in_one_turn_without_a_gateway_start(self):
        sid = self.todo()
        self.assertEqual(self.do(sid), [])
        self.assertEqual(len(self.asked), 1)
        self.assertIn('Could you confirm you got the signed quote?', self.asked[0])
        todo, run = self.rows(sid)
        action = json.loads(todo['next_action'])
        action = action[0] if isinstance(action, list) else action.get('actions', [action])[0]
        self.assertIn('Yes, it came in fine.', action['body'])
        self.assertIn('tobias@fjordline.example', json.dumps(action['to']))
        self.assertEqual(json.loads(todo['outcome'])['state'], 'needs_you')
        self.assertNotIn(run['status'], ('queued', 'starting', 'running'))
        with self.store.connect() as db:  # the save is on record; nothing went out
            self.assertEqual(db.execute("SELECT count(*) FROM preparation_calls WHERE job_id=?", (run['job_id'],)).fetchone()[0], 1)

    def test_it_reads_when_the_owner_is_taken_on_the_days_the_messages_name_and_never_with_what(self):
        settled, never = "a day the owner's calendar below lists and that settles it", 'Never tell them what is planned'
        sides = []
        for calendar, said, shown in ((True, 'Does Friday the 27th work for a short call?', True), (True, 'Does next week work?', True), (False, 'Does next week work?', False)):
            with self.subTest(said=said, calendar=calendar):
                self.setUp()
                body = meeting_titles.mark('- Fri 2026-11-27: 14:00-15:00 taken (private)')
                dates = '\n\nWeeks by the calendar (Monday first): "next week" is Mon 2026-11-30 to Sun 2026-12-06.'
                block = f'\n\n{days_ahead.CALENDAR}, in their own time:\n{body}' if calendar else ''
                with patch.object(days_ahead, 'lines', lambda app, shown, side, *a: sides.append(side) or dates + block):
                    self.assertEqual(self.do(self.todo(body=said)), [])  # done in the one turn
                self.assertIn('Weeks by the calendar', self.asked[0])  # dates alone are no calendar
                self.assertEqual((settled in self.asked[0], never in self.asked[0], '14:00-15:00 taken' in self.asked[0]), (shown,) * 3)
        self.assertEqual(sides[1::2], [None] * 3)  # the turn's own lines: no side, so no titles

    def test_only_a_draft_nobody_waits_for_gets_the_turn(self):
        del self.app.one_turn_ahead
        sid = self.todo()
        self.assertEqual((len(self.do(sid)), self.asked, self.said(sid)), (1, [], 'pressed'))  # the full run, at once
        for job, ahead in (({'ahead': True, 'decision_id': 'ahead:x'}, True), ({'ahead': False, 'decision_id': open_drafts.PREFIX + 'x'}, True),
                           ({'ahead': False, 'decision_id': 'chat-1'}, False), ({'ahead': False, 'decision_id': None}, False)):
            self.assertEqual(self.app.one_turn_ahead(job), ahead, job)

    def test_the_timing_line_says_which_way_a_run_went(self):
        with self.assertLogs(level='INFO') as log:
            self.do(self.todo())
        line = next(x for x in log.output if 'preparation run timing' in x)
        for part in ('path=one_turn', 'turns=1 '):
            self.assertIn(part, line)
        self.assertNotIn('build=-', line)
        self.assertNotIn('one_turn=-', line)
        self.setUp()
        self.reply, sid = 'MORE: a calendar', self.todo()
        self.do(sid)
        with self.assertLogs(level='INFO') as log:
            self.app.run_timed(self.rows(sid)[1]['job_id'], 'ok')
        line = next(x for x in log.output if 'preparation run timing' in x)
        self.assertIn('path=handed_over', line)
        self.assertIn(' why=needs_more ', line)

    def test_the_waits_before_a_run_starts_working_are_kept_for_the_speed_of_its_day(self):
        took = []
        with patch.object(speed_days, 'note', lambda what, seconds, day=None: took.append(what)):
            self.do(self.todo())
        self.assertIn('context', took)

    def test_the_turn_gets_the_owners_booking_link_and_nothing_when_they_have_none(self):
        self.do(self.todo())
        self.assertNotIn('booking link', self.asked[0].lower())
        self.setUp()
        self.app.config['booking_links'] = {'call': 'https://larkspur.example/meet'}
        self.do(self.todo())
        self.assertIn('call: https://larkspur.example/meet', self.asked[0])

    def test_the_turn_never_picks_where_the_draft_goes(self):
        sid = self.todo()
        self.reply = draft(to=['someone@else.example'], thread_id='th-99')
        self.assertEqual(self.do(sid), [])
        self.assertNotIn('else.example', self.rows(sid)[0]['next_action'])

    def test_it_hands_over_whenever_the_turn_has_no_whole_answer(self):
        def down():
            raise help_chat.Unavailable('no')
        for name, reply in (('more', 'MORE: whether the owner is free on Friday'), ('no end', 'DRAFT\nHi Tobias'), ('words', 'Sure, here it is.'),
                            ('unlisted message', draft(reply_to=99)), ('refused by the save', draft('x' * 200_000)), ('no model', down)):
            with self.subTest(name):
                self.setUp()
                sid = self.todo()
                self.reply = reply
                self.assertEqual(len(self.do(sid)), 1)
                self.assertFalse(self.rows(sid)[0]['next_action'])

    def test_at_the_plans_limit_it_waits_and_no_full_run_starts(self):
        def limit():
            raise chatgpt_plan.at_limit()
        sid, self.reply = self.todo(), limit
        self.assertEqual(self.do(sid), [])
        run = self.rows(sid)[1]
        self.assertEqual((run['status'], run['error']), ('queued', 'usage_limited'))
        self.assertEqual(self.step(), [])
        self.assertEqual(self.store.preparation_holds[sid]['why'], 'limit')  # what the to-do says
        self.assertEqual(len(self.asked), 1)
        with self.store.connect() as db:
            db.execute('UPDATE preparations SET retry_at=?', ('2026-01-01T00:00:00+00:00',))
        self.reply = draft()
        self.assertEqual(self.step(), [])
        self.assertEqual(len(self.asked), 2)
        self.assertIn('it came in fine', self.rows(sid)[0]['next_action'])

    def test_it_is_not_asked_when_the_start_does_not_hold_everything(self):
        for name, why, meta, config in (('file', 'attachment', {'attachments': [{'name': 'quote.pdf', 'size': 9}]}, {}), ('long', ('messages', 'not_inline', 'newer', 'too_long'), {'body': 'word ' * 20_000}, {}),
                                   ('off', 'off', {}, {'one_turn_replies': False}), ('not set', 'off', {}, {'one_turn_replies': None})):
            with self.subTest(name):
                self.setUp()
                self.app.config.update(config)
                sid = self.todo(**meta)
                self.assertEqual(len(self.do(sid)), 1)
                self.assertEqual(self.asked, [])
                self.assertIn(self.said(sid), why if isinstance(why, tuple) else (why,))

    def said(self, sid):
        """The run's timing line: why it wasn't one turn."""
        with self.assertLogs(level='INFO') as log:
            self.app.run_timed(self.rows(sid)[1]['job_id'], 'ok')
        return re.search(r' why=(\S+) ', next(x for x in log.output if 'preparation run timing' in x))[1]

    def test_a_newer_message_in_the_conversation_goes_to_the_full_run(self):
        sid = self.todo()
        later = {**mail('m2', 'th-41', 'Small correction: the price is now 1,150.'), 'occurred_at': '2026-11-21T09:15:00+00:00'}
        self.store.commit_page('work-mail', {}, [later])
        self.assertEqual(len(self.do(sid)), 1)
        self.assertEqual(self.asked, [])
        self.assertEqual(self.said(sid), 'newer')

    def test_a_run_stopped_during_the_turn_saves_and_starts_nothing(self):
        sid = self.todo()

        def stopped():
            with self.store.connect() as db:
                db.execute("UPDATE preparations SET status='stopped' WHERE suggestion_id=?", (sid,))
            return draft()
        self.reply = stopped
        self.assertEqual(self.do(sid), [])
        self.assertFalse(self.rows(sid)[0]['next_action'])

    def test_what_the_owner_says_next_goes_to_a_full_run(self):
        sid = self.todo()
        self.do(sid)
        sent = self.do(sid, 'chat-2', 'Make it shorter')
        self.assertEqual(len(self.asked), 1)
        self.assertEqual(len(sent), 1)
        self.assertEqual(sent[0]['session_job_id'], sent[0]['job_id'])
        status = self.app.action('status', {'suggestion_id': sid})  # what a full start reads first
        self.assertIn('Make it shorter', json.dumps(status))
        self.assertIn('Yes, it came in fine.', sent[0]['message'])  # the draft it is about

    def test_a_restart_in_between_does_not_make_up_a_session(self):
        sid = self.todo()
        self.do(sid)
        machine_main.Store(Path(self.temp.name) / 'e.sqlite')  # its migrations, as at a restart
        sent = self.do(sid, 'chat-2', 'Make it shorter')
        self.assertEqual(sent[0]['session_job_id'], sent[0]['job_id'])

    def test_the_chat_shows_its_result(self):
        sid = self.todo()
        self.do(sid)
        self.app.card_chat_gateway = lambda request: {'error': 'no session'}
        chat = self.app.card_chat(sid)
        self.assertNotIn('unavailable', chat)
        self.assertIn('Confirms the quote came in.', json.dumps(chat['items']))

    def test_an_unknown_id_is_still_refused(self):
        sid, self.reply = self.todo(), draft(reply_to='99')
        self.assertEqual(len(self.do(sid)), 1)  # the full run, as for any answer that can't be used
        self.assertIsNone(self.rows(sid)[0]['next_action'])

    def test_an_id_written_as_text_is_used(self):
        sid, self.reply = self.todo(), draft(reply_to='1')
        self.assertEqual(self.do(sid), [])
        self.assertIn('Yes, it came in fine.', self.rows(sid)[0]['next_action'])

    def note(self, sid, choice, text, source, who):
        with self.store.connect() as db:
            decision_rows.write(db, 'note:' + choice, sid, choice, text, source, timeutil.now(), who=who)

    def test_the_reviews_own_note_is_not_the_owners_word(self):
        sid = self.todo()
        self.note(sid, 'update', 'Updated with a new signal. Before: Quote', 'assistant', decision_rows.BY_MACHINE)
        self.assertEqual((self.do(sid), len(self.asked)), ([], 1))

    def test_the_owners_own_word_goes_to_the_full_run(self):
        sid = self.todo()
        self.note(sid, 'snooze', 'He is away until Monday', 'dashboard', decision_rows.AS_NAMED)
        self.assertEqual((len(self.do(sid)), self.asked), (1, []))

    def test_the_draft_shows_while_it_is_written_and_is_gone_after(self):
        sid, seen = self.todo(), []

        def writing():
            job = self.rows(sid)[1]['job_id']
            for so_far in ('DRAFT\nHi Tob', draft()):
                self.app.one_turn_shown[job] = so_far
                seen.append(self.app.preparation_progress(sid))
            return draft()
        self.reply = writing
        self.do(sid)
        self.assertEqual(seen[0]['draft'], 'Hi Tob')
        self.assertEqual(seen[0]['steps'][0]['title'], 'Writing the draft')
        self.assertTrue(seen[1]['draft'].endswith('Robin'))  # never the details after it
        self.assertEqual(self.app.one_turn_shown, {})
        self.assertNotIn('draft', self.app.preparation_progress(sid))


class Words(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(prompts.parse('MORE: a calendar'), ('more', 'a calendar'))
        self.assertEqual(prompts.parse('ALREADY DONE: Mia answered on Monday'), ('done', 'Mia answered on Monday'))
        self.assertEqual(prompts.parse(draft('Hi\n\nEND of it'))[1], 'Hi\n\nEND of it')
        self.assertEqual(prompts.parse(draft(reply_to='8'))[2]['reply_to'], 8)  # GPT-6 Luna writes the id as text
        for bad in ('#8', '8.0', '-8', ' 8', '8 ', 'eight', '٨', '', True, None, 8.5, [8]):
            with self.subTest(reply_to=bad), self.assertRaises(model_reply.Unreadable):
                prompts.parse(draft(reply_to=bad))
        for bad in ('', 'MORE:', 'DRAFT\n\nEND\n{}', 'DRAFT\nHi\nEND\nnot json', 'Well. ' + draft()):
            with self.subTest(bad), self.assertRaises(model_reply.Unreadable):
                prompts.parse(bad)

    def test_so_far(self):
        for reply, text in ((None, ''), ('MORE: x', ''), ('DRA', ''), ('DRAFT\nHi', 'Hi'), ('DRAFT\nHi\nE', 'Hi'), ('DRAFT\nHi\nEND\n{"a"', 'Hi')):
            self.assertEqual(prompts.so_far(reply), text)

    def test_the_sign_in_service_route_tells_the_text_so_far(self):
        lines = [b'data: ' + json.dumps(e).encode() + b'\n' for e in (
            {'type': 'response.output_text.delta', 'delta': 'Hi '}, {'type': 'response.output_text.delta', 'delta': 'Tobias'},
            {'type': 'response.completed', 'response': {}})]
        told = []
        self.assertEqual(model_direct._answer(lines, float('inf'), on_text=told.append), 'Hi Tobias')
        self.assertEqual(told, ['Hi ', 'Hi Tobias'])


if __name__ == '__main__':
    unittest.main()
