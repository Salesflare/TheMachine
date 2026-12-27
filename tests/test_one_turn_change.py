"""A Change of a drafted message in one turn (machine/app/one_turn_change.py): the text only, else the full run; what it
teaches is kept after. No model and no Gateway."""
from machine.runs import preparation_state
import json
import threading
import time
import unittest
from unittest.mock import patch

from machine import model_reply
from machine.app import one_turn_change
from machine.prompts import one_turn_change as prompts
from tests import test_one_turn_lookup as lookup
from tests.test_one_turn_lookup import draft, mail


def rewrite(text='Hi Tobias,\n\nDL-88213.\n\nRobin', reply='Made it shorter.', kind='style'):
    return f'DRAFT\n{text}\nEND\n' + json.dumps({'reply': reply, 'kind': kind})


class Change(unittest.TestCase):
    def setUp(self):
        lookup.Lookups.setUp(self)
        self.app.config['one_turn_changes'] = True
        self.lessons, self.taught = [], '{"save": []}'
        self.app.lesson_model = lambda text: self.lessons.append(text) or (self.taught.pop(0) if isinstance(self.taught, list) else self.taught)
        self.assertEqual(lookup.Lookups.do(self, draft()), [])
        self.asked.clear()

    model = lookup.Lookups.model

    def change(self, *replies, said='Make it shorter', id='chat-1'):
        self.replies = [None] * len(self.asked) + list(replies)
        self.store.decide(self.sid, 'other', said, id, 'dashboard')
        sent = []
        self.app.preparation_step(lambda request: sent.append(request) or {'status': 'admitted'})
        for t in threading.enumerate():
            if t.name == 'change-turn':
                t.join(20)
        return [r for r in sent if r.get('message')]

    def row(self, sql, *args):
        with self.store.connect() as db:
            return db.execute(sql, args).fetchone()

    def now(self):
        action = json.loads(self.row('SELECT next_action FROM suggestions WHERE id=?', self.sid)[0])
        return action['actions'][0] if action.get('kind') == 'menu' else action

    def kind(self, id='chat-1'):
        return tuple(self.row('SELECT kind,source FROM note_kinds WHERE decision_id=?', id) or ())

    def test_the_text_is_new_and_everything_else_stays(self):
        before = self.now()
        self.assertEqual(self.change(rewrite()), [])
        after = self.now()
        self.assertEqual(after['body'], 'Hi Tobias,\n\nDL-88213.\n\nRobin')
        same = lambda a: {k: v for k, v in a.items() if k not in ('body', 'revision', 'signature')}  # noqa: E731
        self.assertEqual(same(after), same(before))
        self.assertEqual(self.kind(), ('style', 'assistant'))
        self.assertEqual(self.row('SELECT status FROM suggestions WHERE id=?', self.sid)[0], 'prepared')
        self.assertIn('Make it shorter', self.asked[0])
        self.assertIn('It is DL-88213.', self.asked[0])
        with self.store.connect() as db:
            self.assertIn('Made it shorter.', json.dumps(self.app.card_chat_service(db, self.sid)[1], default=str))

    def test_a_change_gets_the_owners_booking_link(self):
        self.app.config['booking_links'] = {'call': 'https://larkspur.example/meet'}
        self.assertEqual(self.change(rewrite(), said='Offer a call'), [])
        self.assertIn('call: https://larkspur.example/meet', self.asked[0])

    def test_a_change_the_draft_suggested_itself(self):
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET next_action=? WHERE id=?', (json.dumps({**self.now(), 'response_options': {'change_pills': [{'text': 'Shorter'}]}}), self.sid))
        self.assertEqual(self.change(rewrite(), said='Shorter'), [])
        self.assertNotIn('response_options', self.now())

    def test_when_in_doubt_the_full_run_goes_with_no_second_press(self):
        before = self.now()
        for n, reply in enumerate(('MORE: another recipient', 'something else', rewrite(kind='other'), rewrite(before['body']))):
            with self.subTest(reply[:20]):
                self.setUp()
                self.assertEqual(len(self.change(reply)), 1)
                self.assertEqual(self.now()['body'], before['body'])
                self.assertEqual(self.kind(), ())
                self.assertEqual(self.lessons, [])

    def test_what_it_is_not_asked_for(self):
        self.app.config['one_turn_changes'] = None
        self.assertEqual(len(self.change()), 1)
        self.assertEqual(self.asked, [])
        self.setUp()
        with self.store.connect() as db:
            action = self.now()
            db.execute('UPDATE suggestions SET next_action=? WHERE id=?', (json.dumps({**action, 'attachments': ['a.pdf']}), self.sid))
        self.assertEqual(len(self.change()), 1)
        self.assertEqual(self.asked, [])
        self.setUp()
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET next_action=NULL WHERE id=?', (self.sid,))
        self.assertEqual(len(self.change('MORE: there is no draft to make shorter')), 1)
        self.assertEqual(len(self.asked), 1)  # not a Change: their words for a first draft (one_turn_note), and the run's when they aren't

    def test_it_runs_while_the_start_is_put_together(self):
        building = threading.Event()
        real = self.app.full_start

        def slow(*args):
            building.set()
            return real(*args)
        self.app.full_start = self.app.chat_start = slow
        self.assertEqual(self.change(lambda: building.wait(15) and rewrite()), [])
        self.assertTrue(building.is_set())

    def test_one_that_takes_too_long_is_given_up_and_never_saves_after(self):
        go, before = threading.Event(), self.now()['body']
        self.addCleanup(go.set)
        self.replies = [lambda: go.wait(20) and rewrite()]
        self.store.decide(self.sid, 'other', 'Make it shorter', 'chat-1', 'dashboard')
        sent = []
        with patch.object(one_turn_change.ChangeTurn.result, '__defaults__', (0.2,)):
            self.app.preparation_step(lambda request: sent.append(request) or {'status': 'admitted'})
        self.assertEqual(len([r for r in sent if r.get('message')]), 1)
        go.set()
        for t in threading.enumerate():
            if t.name == 'change-turn':
                t.join(20)
        self.assertEqual(self.now()['body'], before)

    def test_stopped_in_the_middle_nothing_is_saved_and_no_full_run_starts(self):
        before = self.now()['body']

        def stop():
            self.app.card_chat_gateway = lambda request: self.fail('nothing to read there')
            self.assertEqual(self.app.chat_stop(self.sid), {'stopped': True})
            return rewrite()
        self.assertEqual(self.change(stop), [])
        self.assertEqual(self.now()['body'], before)
        self.assertEqual((self.kind(), self.lessons), ((), []))

    def test_a_plan_at_its_limit_waits(self):
        def limit():
            raise one_turn_change.help_chat.Unavailable('no', reason='plan_limit')
        self.assertEqual(self.change(limit), [])
        self.assertEqual(self.row('SELECT status FROM preparations WHERE suggestion_id=?', self.sid)[0], 'queued')

    def test_the_page_says_it_is_writing_from_the_first_moment(self):
        said = []

        def look():
            said.append(self.app.preparation_progress(self.sid)['steps'][0]['title'])
            return rewrite()
        self.change(look)
        self.assertEqual(said, ['Writing the draft'])

    def test_what_a_note_teaches_is_kept_from_their_own_words(self):
        self.taught = json.dumps({'save': [{'kind': 'draft', 'text': 'Order answers give only the number.', 'quote': 'only give the number', 'decision_id': 'someone-else'}]})
        self.change(rewrite(), said='Next time only give the number')
        fact = self.row("SELECT text,kind,decision_id FROM facts")
        self.assertEqual(tuple(fact), ('Order answers give only the number.', 'draft', 'chat-1'))
        self.assertEqual(self.kind(), ('style', 'assistant'))

    def test_a_voice_is_kept_for_its_channel(self):
        self.taught = json.dumps({'save': [{'kind': 'voice', 'channel': 'Email', 'text': 'No greeting on short answers.'}]})
        self.change(rewrite(), said='Never greet on short answers')
        self.assertEqual(self.store.voices()[0]['text'], 'No greeting on short answers.')

    def test_a_lesson_that_failed_is_tried_again(self):
        self.taught = 'no json'
        self.assertEqual(self.change(rewrite(), said='Next time only give the number'), [])
        self.assertEqual(self.kind(), ('style', 'one-turn'))
        with self.store.connect() as db:
            db.execute("UPDATE note_kinds SET created_at=strftime('%Y-%m-%dT%H:%M:%S','now','-10 minutes')||'+00:00'")
        self.taught = json.dumps({'save': [{'kind': 'draft', 'text': 'Order answers give only the number.', 'quote': 'only give the number'}]})
        self.app._lessons_at = time.monotonic() - one_turn_change.LESSON_EVERY
        self.app.change_lessons()
        self.assertEqual(self.kind(), ('style', 'assistant'))
        self.assertEqual(self.row('SELECT count(*) FROM facts')[0], 1)

    def test_a_newer_message_is_in_front_of_it(self):
        self.store.commit_page('work-mail', {}, [mail('m2', 'th-41', 'And the delivery day too please.', at='2026-11-21T09:15:00+00:00')])
        self.change('MORE: the delivery day')
        self.assertIn('And the delivery day too please.', self.asked[0])

    def test_what_came_since_elsewhere_is_read_as_a_lookup_would(self):
        """A meeting or a chat with them on the to-do's own side is read too (inline_block, side), not a reason for the full run."""
        from machine.app import one_turn_change
        sides, real = [], one_turn_change.inline_block
        with patch.object(one_turn_change, 'inline_block', side_effect=lambda *a, **k: sides.append(k.get('side')) or real(*a, **k)):
            self.change('MORE: x')
        self.assertEqual(sides, [self.app.lookup_side(self.sid)])
        self.assertTrue(sides[0])


SAID = {'reply': 'It says Friday works.', 'kind': 'fact'}


class FirstWords(unittest.TestCase):
    """What the owner types on a to-do that has no draft yet is written in one turn, as a Do it's plain reply is."""

    def setUp(self):
        lookup.Lookups.setUp(self)
        self.app.config['one_turn_changes'] = True
        self.lessons = []
        self.app.lesson_model = lambda text: self.lessons.append(text) or '{"save": []}'

    model, change, row, now, kind = lookup.Lookups.model, Change.change, Change.row, Change.now, Change.kind

    def test_their_words_are_the_reply(self):
        self.assertEqual(self.change(draft('Friday works.', **SAID), said='friday', id='typed-1'), [])
        self.assertIn('friday', self.asked[0])
        self.assertIn('comes before the title and body', self.asked[0])
        self.assertNotIn('Short words make a short message', self.asked[0])
        self.assertEqual(self.now()['body'], 'Friday works.')
        self.assertEqual(self.kind('typed-1'), ('fact', 'assistant'))
        self.assertEqual(len(self.lessons), 1)

    def test_a_draft_that_doesnt_answer_them_is_the_full_runs(self):
        self.assertEqual(len(self.change(draft('Friday works.'), said='friday', id='typed-1')), 1)
        self.assertEqual(self.kind('typed-1'), ())
        self.assertEqual(self.lessons, [])

    def test_more_than_a_reply_is_the_full_runs(self):
        self.assertEqual(len(self.change('MORE: a file to find', said='find the contract and attach it', id='typed-1')), 1)
        self.assertEqual(self.kind('typed-1'), ())

    def test_what_it_is_not_asked_for(self):
        for config, said, id in (({'one_turn_changes': False}, 'friday', 'typed-1'), ({}, 'does friday work for them?', 'chat-1'), ({}, 'x' * 2001, 'typed-2')):
            with self.subTest(config=config, id=id):
                self.app.config['one_turn_changes'] = True
                self.app.config.update(config)
                self.change(draft('Friday works.', **SAID), said=said, id=id)
                self.assertEqual(self.asked, [])

    def in_a_chat(self, *replies, said):
        """Their message in the chat of a to-do whose first run ended without a draft: (the runs that went, that first run)."""
        first = []
        self.app.config['one_turn_replies'] = False
        self.store.decide(self.sid, 'accept', '', 'first', 'dashboard')
        self.app.preparation_step(lambda request: first.append(dict(request)) or {'status': 'admitted'})
        with self.store.connect() as db:
            preparation_state.end_run(db, first[0]['job_id'], 'ok', '2026-12-10T09:00:00+00:00')
        self.app.config['one_turn_replies'] = True
        return self.change(*replies, said=said, id='chat-2'), first[0]['job_id']

    def test_their_words_in_a_chat_that_goes_on(self):
        sent, first = self.in_a_chat(draft('Friday works.', **SAID), said='friday')
        self.assertEqual(sent, [])
        self.assertIn('friday', self.asked[0])
        self.assertIn('Short words make a short message', self.asked[0])
        self.assertEqual(self.now()['body'], 'Friday works.')
        self.assertEqual(self.kind('chat-2'), ('fact', 'assistant'))
        with self.store.connect() as db:  # the session stays the to-do's: its next turn is told what this one left (one_turn_left)
            self.assertEqual(db.execute('SELECT session_job_id FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone()[0], first)

    def test_a_chat_message_handed_over_goes_to_its_session_as_always(self):
        sent, first = self.in_a_chat('MORE: a file to find', said='find the contract and attach it')
        self.assertEqual((len(sent), sent[0]['session_job_id'], len(self.asked)), (1, first, 1))
        self.assertIn('The owner wrote to you in the chat of suggestion', sent[0]['message'])
        self.assertNotIn('_inline_reads', sent[0])  # what only the turn was given is never marked as read by the run
        self.assertEqual(self.kind('chat-2'), ())

    def test_a_question_in_a_chat_waits_for_no_turn(self):
        sent, _ = self.in_a_chat(said='does friday work for them?')
        self.assertEqual((len(sent), self.asked), (1, []))
        self.assertEqual(self.why(), 'question')

    def why(self):
        """The word its timing line will say for why it wasn't one turn."""
        return list(self.app._run_timing.values())[-1].get('why')

    def test_the_log_says_why_a_chat_message_was_no_turn(self):
        for config, said, why in (({'one_turn_changes': False}, 'friday', 'off'), ({'one_turn_lookups': False}, 'friday', 'off'), ({}, 'x' * 2001, 'too_long')):
            with self.subTest(why=why, config=config):
                before = dict(self.app.config)
                self.app.config.update(config)
                self.in_a_chat(said=said)
                self.assertEqual((self.why(), self.asked), (why, []))
                self.app.config.update(before)
                self.setUp()

    def test_the_log_says_what_the_turn_itself_came_to(self):
        self.in_a_chat('MORE: a file to find', said='find the contract and attach it')
        self.assertEqual(self.why(), 'needs_more')  # not that there was no draft to change


class Words(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(prompts.parse(rewrite()), ('draft', 'Hi Tobias,\n\nDL-88213.\n\nRobin', 'Made it shorter.', 'style'))
        self.assertEqual(prompts.parse('MORE:  a file '), ('more', 'a file'))
        for bad in ('', 'DRAFT\nHi', 'DRAFT\nHi\nEND\n{}', 'Sure! ' + rewrite()):
            with self.assertRaises(model_reply.Unreadable):
                prompts.parse(bad)

    def test_a_lesson_sets_only_its_own_fields(self):
        self.assertEqual(prompts.lessons('{"save":[{"kind":"fact","text":"A b c","quote":"q","id":4,"replaces":[1]}]}'), [{'kind': 'fact', 'text': 'A b c', 'quote': 'q'}])
        with self.assertRaises(model_reply.Unreadable):
            prompts.lessons('{"save":"none"}')


if __name__ == '__main__':
    unittest.main()
