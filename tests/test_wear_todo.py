"""A to-do on the watch (machine/app/wear_todo.py): the same buttons and words as elsewhere, its chat, and a send only for
the exact draft that was read there to its end, on the owner's own press."""
import json
import time
import unittest
from unittest.mock import patch

from test_siri import DRAFT, SID, Siri as Base

import next_actions
from machine import actions, chat, talk_live
from machine.app import wear_todo

SHORT = {'body': 'Hi Dana, Thursday works.\n\nSee you then.'}
NAMES = ('wear_act', 'wear_chat', 'wear_draft_seen', 'wear_send', 'wear_send_undo', 'wear_todo')


class WearTodo(unittest.TestCase):
    setUp, act, ready, jobs = Base.setUp, Base.act, Base.ready, Base.jobs

    def todo(self):
        return self.act('wear_todo', {'id': SID})

    def set(self, **columns):
        with self.store.connect() as db:
            for name, value in columns.items():
                db.execute(f'UPDATE suggestions SET {name}=? WHERE id=?', (value, SID))

    def decisions(self):
        with self.store.connect() as db:
            return [tuple(r) for r in db.execute('SELECT id,choice,feedback FROM decisions WHERE suggestion_id=? ORDER BY rowid', (SID,))]

    def test_only_the_owner_from_their_own_sign_in(self):
        for name in NAMES:
            self.assertIn(name, actions.WEAR_ACTIONS)
            with self.assertRaises(ValueError):
                self.app.action(name, {'id': SID}, owner_dashboard=False)

    def test_a_waiting_todo_leads_with_do_it_and_says_everything(self):
        self.set(body='**Dana** asks which day works.\n\nShe needs it [today](https://x.example/a).')
        got = self.todo()
        self.assertEqual(got['lead'], {'kind': 'do', 'label': 'Do it'})
        self.assertEqual(got['about'], 'Dana asks which day works.\n\nShe needs it today.')
        self.assertTrue(got['done'] and got['reject'])
        self.assertEqual([x['option'] for x in got['snooze']][:2], ['2h', 'tomorrow'])

    def test_a_drafts_button_has_the_dashboards_words(self):
        for label, said in (('Send reply', 'Review and send reply'), ('Send to Dana', 'Review and send to Dana'), ('Reply to Dana', 'Review and send'), ('Send', 'Review and send')):
            self.assertEqual(wear_todo.review_label(label), said)

    def test_what_is_said_while_it_works_goes_in_when_that_is_on(self):
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='accepted' WHERE id=?", (SID,))
            db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at) VALUES(?,'d1','j1','running','2026-11-28T09:00:00Z','2026-11-28T09:00:00Z')", (SID,))
        for on, add in ((True, 'Add something'), (False, None)):
            with patch.object(wear_todo.steering, 'hears', lambda db, config, job: on):
                self.assertEqual(self.todo()['working'].get('add'), add)

    def test_do_it_is_the_dashboards_decide_once_per_press(self):
        for _ in range(2):
            self.assertTrue(self.act('wear_act', {'id': SID, 'do': 'do', 'decision_id': 'wear-press-1'})['ok'])
        self.assertEqual([x[:2] for x in self.decisions()], [('wear-press-1', 'accept')])

    def test_after_do_it_the_robot_works_and_the_button_is_gone(self):
        self.act('wear_act', {'id': SID, 'do': 'do', 'decision_id': 'wear-press-2'})
        got = self.todo()
        self.assertEqual(got['lead']['kind'], 'working', got)
        with self.assertRaises(ValueError):
            self.act('wear_act', {'id': SID, 'do': 'do', 'decision_id': 'wear-press-3'})

    def test_a_word_goes_into_the_chat_of_the_todo(self):
        self.act('wear_act', {'id': SID, 'do': 'say', 'text': 'Ask about  parking', 'decision_id': 'wear-say-1'})
        self.assertEqual(self.decisions(), [('chat-wear-say-1', 'other', 'Ask about parking')])

    def test_snooze_not_needed_and_nothing_else(self):
        with self.assertRaises(ValueError):
            self.act('wear_act', {'id': SID, 'do': 'send', 'decision_id': 'wear-x-12'})
        with self.assertRaises(ValueError):
            self.act('wear_act', {'id': SID, 'do': 'do', 'decision_id': 'other-12345'})
        self.act('wear_act', {'id': SID, 'do': 'snooze', 'option': '3d', 'decision_id': 'wear-snooze-1'})
        self.assertEqual(self.decisions()[0][1], 'snooze')

    def test_a_closed_todo_takes_no_press(self):
        self.set(status='completed')
        self.assertEqual(self.todo()['lead']['kind'], 'closed')
        for do in ('do', 'done', 'reject', 'snooze', 'retry'):
            with self.assertRaises(ValueError):
                self.act('wear_act', {'id': SID, 'do': do, 'decision_id': 'wear-late-' + do})
        self.assertEqual(self.decisions(), [])

    def pinned(self):
        draft = self.todo()['drafts'][0]
        return {'id': SID, 'revision': draft['revision'], 'digest': draft['digest']}

    def test_a_draft_shows_whole_and_goes_only_after_it_was_read(self):
        self.ready(**SHORT, cc=['sam@client.example'])
        got = self.todo()
        self.assertEqual(got['lead']['kind'], 'draft')
        draft = got['drafts'][0]
        self.assertEqual((draft['text'], draft['to'], draft['cc'], draft['subject']),
                         (SHORT['body'], ['dana@client.example'], ['sam@client.example'], 'Re: Offsite'))
        pin = self.pinned()
        self.assertEqual(self.act('wear_send', {**pin, 'approval': 'wear-send-1'})['status'], 'unread')
        self.assertEqual(self.jobs(), [])
        self.assertTrue(self.act('wear_draft_seen', pin)['ok'])
        for _ in range(2):
            self.assertEqual(self.act('wear_send', {**pin, 'approval': 'wear-send-1'}), {'status': 'queued', 'seconds': talk_live.UNDO_SECONDS})
        job, = self.jobs()
        self.assertTrue(job['retry_at'])
        self.assertEqual(json.loads(job['basis'])['via'], 'watch')
        self.assertEqual(self.todo()['sending']['state'], 'waiting')
        self.act('wear_send_undo', {'id': SID, 'approval': 'wear-send-1'})
        self.assertEqual(self.jobs()[0]['status'], 'cancelled')

    def test_a_draft_that_changed_after_it_was_read_does_not_go(self):
        self.ready(**SHORT)
        pin = self.pinned()
        self.act('wear_draft_seen', pin)
        for change in ({'body': 'Hi Dana, Friday works.'}, {**SHORT, 'to': ['sam@client.example']}, {**SHORT, 'bcc': ['sam@client.example']}):
            self.ready(**change)
            self.assertEqual(self.act('wear_send', {**pin, 'approval': 'wear-send-2'})['status'], 'changed')
            self.assertFalse(self.act('wear_draft_seen', pin)['ok'])
        self.assertEqual(self.jobs(), [])

    def test_the_dashboards_own_showing_is_not_the_watchs(self):
        action = self.ready(**SHORT)
        pin = self.pinned()
        self.app.record_draft_seen(SID, action)
        self.assertEqual(self.act('wear_send', {**pin, 'approval': 'wear-send-3'})['status'], 'unread')

    def test_a_yes_in_the_chat_on_the_watch_sends_only_what_was_read_there(self):
        self.ready(**SHORT)
        pin = self.pinned()
        self.act('wear_act', {'id': SID, 'do': 'say', 'text': 'Send it', 'decision_id': 'wear-say-2'})
        with self.store.connect() as db:
            db.execute('INSERT OR REPLACE INTO draft_saves(suggestion_id,revision,saved_at) VALUES(?,?,?)', (SID, pin['revision'], '2026-11-28T09:00:00+00:00'))
            db.execute("UPDATE decisions SET created_at='2099-01-01T00:00:00+00:00' WHERE suggestion_id=?", (SID,))
            self.assertIn('watch has not shown', chat.unseen_draft(db, SID, pin['revision']))
        with self.store.connect() as db:
            action = next_actions.selected(db.execute('SELECT next_action FROM suggestions WHERE id=?', (SID,)).fetchone()[0], pin['revision'])
        self.app.record_draft_seen(SID, action, 'draft_on_watch')
        with self.store.connect() as db:
            self.assertIsNone(chat.unseen_draft(db, SID, pin['revision']))

    def test_a_long_draft_or_one_with_a_pick_is_for_the_phone(self):
        self.ready()   # DRAFT's own text is longer than a wrist reads
        draft = self.todo()['drafts'][0]
        self.assertTrue(draft['long'])
        self.assertNotIn('text', draft)
        self.assertFalse(self.act('wear_draft_seen', self.pinned())['ok'])
        self.assertEqual(self.act('wear_send', {**self.pinned(), 'approval': 'wear-send-4'})['status'], 'changed')
        self.ready(**SHORT, to_options=['dana@client.example', 'dana@home.example'])
        got = self.todo()
        self.assertEqual((got['drafts'], got['lead']['kind']), ([], 'phone'))
        with self.assertRaises(ValueError):
            self.act('wear_act', {'id': SID, 'do': 'do', 'decision_id': 'wear-press-9'})

    def test_the_chat_is_short_text_without_private_notes(self):
        chat = {'active': False, 'cursor': 'c1', 'items': [
            {'kind': 'source', 'from': 'Dana', 'text': 'Which day **works**?', 'at': 1},
            {'kind': 'you', 'text': 'my own note', 'via': 'context', 'private_context': 'Private file', 'at': 2},
            {'kind': 'you', 'text': 'Say Thursday', 'at': 3},
            {'kind': 'learned', 'text': 'x', 'at': 4},
            {'kind': 'reply', 'text': 'Done.', 'drafts': [DRAFT], 'at': 5}]}
        with patch.object(self.app, 'card_chat', lambda sid, cursor=None: chat):
            got = self.act('wear_chat', {'id': SID})
        self.assertEqual([(i['kind'], i['text'], i['mine']) for i in got['items']],
                         [('source', 'Which day works?', False), ('you', 'Say Thursday', True), ('reply', 'Done.', False)])

    def blocked(self, reason, error=None, questions='[]', steps=()):
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='accepted',body='Dana asks which color.' WHERE id=?", (SID,))
            db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,reason,error,questions,created_at,updated_at) "
                       "VALUES(?,'d1','j1','blocked',?,?,?,'2026-11-28T09:00:00Z','2026-11-28T09:00:00Z')", (SID, reason, error, questions))
            for i, (params, result) in enumerate(steps):
                db.execute("INSERT INTO preparation_calls(job_id,call_id,tool,params,result,started_at) VALUES('j1',?,'browser',?,?,?)",
                           (str(i), json.dumps(params), json.dumps(result), f'2026-11-28T09:00:0{i}Z'))

    CHAT = {'session': True, 'active': False, 'cursor': 'c1', 'items': [{'kind': 'you', 'text': 'Ask for the green one', 'at': 7}]}

    def chat(self, found=None, **args):
        with patch.object(self.app, 'card_chat', side_effect=lambda sid, cursor=None: {**self.CHAT, **(found or {}), **({'unchanged': True} if cursor else {})}):
            return self.act('wear_chat', {'id': SID, **args})

    def test_a_stop_for_a_sign_in_says_so_on_the_page_and_at_the_chats_end(self):
        self.blocked('Sign in in the open Toyshop tab so I can ask the seller, then tap Continue.',
                     steps=[({'action': 'open', 'url': 'https://www.toyshop.example/messages'}, {})])
        got, said = self.todo(), 'Toyshop wants you to sign in first.'
        self.assertEqual((got['lead'], got['question'], got['mood']), ({'kind': 'phone', 'label': '', 'what': 'signin'}, said, 'needs'))
        self.assertEqual(got['about'], 'Dana asks which color.')  # still there, with its chat
        last = self.chat()['items'][-1]
        self.assertEqual((last['kind'], last['text'], last['mine']), ('reply', said, False))

    def test_every_other_stop_says_why(self):
        for reason, error, questions, words, mood in (
                ('The shop has no green one.', None, '[]', 'The shop has no green one.', 'needs'),
                ('Which size?', None, '[{"question": "Which size?"}]', 'Which size?', 'needs'),
                ('This took too long.', 'timeout', '[]', 'This took too long.', 'sorry'),
                (None, 'crashed', '[]', 'I couldn’t finish this. You can try again or change the request.', 'sorry'),
                ('Stopped', 'stopped', '[]', 'Stopped. Write what to do next, or tap Try again.', 'needs')):
            with self.subTest(words):
                with self.store.connect() as db:
                    db.execute('DELETE FROM preparations')
                self.blocked(reason, error, questions)
                got = self.todo()
                self.assertEqual((got['question'], got['mood']), (words, mood))
                self.assertEqual(self.chat()['items'][-1]['text'], words)
                told = {'items': [*self.CHAT['items'], {'kind': 'reply', 'text': 'Sorry. ' + words}]}
                self.assertEqual(len(self.chat(told)['items']), 2)  # the run said it itself: not twice

    def test_the_last_words_also_reach_a_chat_that_was_open(self):
        self.blocked('The shop has no green one.')
        got = self.chat(cursor='c1')  # it had everything the run itself said
        self.assertEqual(got['items'][-1]['text'], 'The shop has no green one.')
        self.assertTrue(self.chat(cursor=got['cursor'])['unchanged'])

    def test_a_run_that_finished_without_a_word_still_ends_with_an_answer(self):
        self.ready(**SHORT)
        with self.store.connect() as db:
            db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at) VALUES(?,'d1','j1','done','2026-11-28T09:00:00Z','2026-11-28T09:00:00Z') "
                       "ON CONFLICT DO UPDATE SET status='done'", (SID,))
        self.assertEqual(self.chat()['items'][-1]['text'], 'Ready to approve. Nothing goes out until you do.')
        told = {'items': [*self.CHAT['items'], {'kind': 'reply', 'text': 'Here it is.'}]}
        self.assertEqual(self.chat(told)['items'][-1]['text'], 'Here it is.')
        self.assertEqual(self.chat({'active': True})['items'][-1]['kind'], 'you')  # still at it

    def test_the_watch_is_its_own_surface(self):
        self.ready(**SHORT)
        pin = self.pinned()
        self.act('wear_draft_seen', pin)
        self.act('wear_send', {**pin, 'approval': 'wear-send-5'})
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM draft_seen WHERE signal_kind='draft_on_watch'").fetchone()[0], 1)


class LongText(unittest.TestCase):
    def test_a_long_text_is_cleaned_in_one_go(self):
        self.assertEqual(wear_todo.prose('# Plan\n\n\n  ## Two\nSee [the plan](https://example.com/a) and **bold** [1] a#b\n#tag', 200),
                         'Plan\n\nTwo\nSee the plan and bold [1] a#b\n#tag')
        for run in ('[', '[a](', '\n', '# '):   # also what strip_result_links does with it: its pattern is put together as it runs
            start = time.process_time()
            wear_todo.prose(run * (20000 // len(run)), 4000)
            self.assertLess(time.process_time() - start, 3, repr(run))


if __name__ == '__main__':
    unittest.main()
