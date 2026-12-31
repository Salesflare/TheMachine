"""Chat and the private chat with The Machine in Slack as one conversation (`main_chat`): made-up words, a stand-in for the cloud and the model."""
import json
import unittest

from machine import chat
from machine.bot import jobs
import test_main_chat
import test_slack_bot
from test_slack_bot import Case, FLEET


class InSlack(Case):
    act, view, rows = (getattr(test_main_chat.MainChat, k) for k in ('act', 'view', 'rows'))

    def setUp(self):
        super().setUp()
        self.config['main_chat'] = True
        self.replies = []

    def model(self, _config, prompt):
        self.asked.append(prompt)
        if 'asking you on' not in prompt:
            return '{}'
        return json.dumps(self.replies.pop(0) if self.replies else {'is': 'question', 'answer': self.answer})

    def said(self):
        return [(r['who'], r['via'], r['text']) for r in self.view()['lines']]

    def test_what_is_said_there_is_in_the_chat_and_gone_on_from(self):
        self.app.main_chat_wake = lambda: None
        self.send('j1', text='Did Kim answer?')
        self.assertEqual(self.cloud.said('j1'), [('answer', 'here', self.answer, True)])
        self.assertEqual(self.said(), [('owner', 'slack', 'Did Kim answer?'), ('machine', 'slack', self.answer)])
        self.send('j2', text='And what did my sister say?')  # personal things too: it is one conversation
        self.assertIn('Did Kim answer? (you answered: ', self.asked[-1])

    def test_a_channel_stays_out_of_it(self):
        self.send('j1', kind='mention', text='Did Kim answer?')
        self.assertEqual(self.said(), [])
        self.assertEqual(self.cloud.last('j1')['kind'], 'answer')

    def test_their_own_private_matters_are_told_in_the_private_chat_only(self):
        seen, look = [], self.app.ask_tool
        self.app.ask_tool = lambda question, **more: (seen.append(more.get('own')), look(question, **more))[1]
        for ident, more in (('j1', {}), ('j2', {'kind': 'mention'}), ('j3', {'kind': 'mention', 'text': 'What am I allergic to? Tell me privately'})):
            self.send(ident, **{'text': 'What am I allergic to?', **more})
            self.assertEqual(set(seen), {True} if ident == 'j1' else {None}, ident)
            seen.clear()

    def test_a_greeting_is_a_line_and_a_message_handled_again_is_one(self):
        self.send('j1', text='hello')
        self.assertEqual([w for w, _, _ in self.said()], ['owner', 'machine'])
        self.send('j2', text='Did Kim answer?')
        with self.store.connect() as db:
            db.execute("UPDATE bot_jobs SET state='new' WHERE id='j2'")
        self.tick()
        self.assertEqual(len(self.said()), 4)

    def work(self):
        self.replies = [{'is': 'work'}]
        self.send('j1', text='Draft a reply to Kim')
        return self.row('j1')['suggestion_id']

    def test_work_is_followed_there_and_its_result_is_in_both(self):
        sid = self.work()
        self.assertEqual(self.rows('SELECT id,choice,actor,surface FROM decisions WHERE suggestion_id=?', sid), [('slack-chat-j1', 'accept', 'owner', 'slack')])
        self.assertEqual(self.cloud.said('j1'), [('status', 'here', 'On it', False)])
        self.ran(sid, 'done', 'Here is a reply.', [{'kind': 'email', 'to': ['kim@client.example'], 'subject': 'Offer', 'body': 'Hi Kim,\nThursday works.'}])
        self.tick()
        self.assertIn('> Hi Kim,\n> Thursday works.', self.cloud.last('j1')['text'])
        self.assertEqual(self.said()[-1], ('machine', 'slack', 'Here is a reply.'))
        self.assertEqual(self.rows('SELECT count(*) FROM action_jobs'), [(0,)])
        self.replies = [{'is': 'more', 'note': 'Added Friday'}]
        self.send('j2', text='Say Friday is fine too, my mother visits Thursday')
        self.ran(sid, 'done', 'Changed.')
        self.tick()
        self.view()
        with self.store.connect() as db:
            own = json.dumps(self.app.card_chat_service(db, sid)[0])
        self.assertIn('Added Friday, as you asked in Chat', own)
        self.assertNotIn('my mother', own)

    def test_a_yes_there_needs_the_draft_shown_there(self):
        sid = self.work()
        self.ran(sid, 'done', 'Here is a reply.')
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',next_action=? WHERE id=?", (json.dumps(test_main_chat.DRAFT), sid))
            db.execute('INSERT OR REPLACE INTO draft_saves(suggestion_id,revision,saved_at) VALUES(?,?,?)', (sid, 'r1', '2026-01-01T00:00:00+00:00'))
        self.replies = [{'is': 'more'}]
        self.send('j2', text='Send it')
        with self.store.connect() as db:
            job = db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (sid,)).fetchone()['job_id']
            self.assertIn('Slack has not shown', chat.unseen_draft(db, sid, 'r1', job))

    def test_deleted_in_the_app_its_words_are_nowhere(self):
        self.send('j1', text='Did Kim answer?')
        self.send('j2', text='And Robin?')
        self.act('main_chat_remove', id=self.view()['lines'][0]['id'])
        self.assertNotIn('Kim', json.dumps(self.row('j1')))
        self.assertIn('Robin', json.dumps(self.row('j2')))
        self.act('main_chat_clear')
        self.assertNotIn('Robin', json.dumps(self.row('j2')))

    def test_a_company_that_leaves_takes_what_was_said_in_its_slack(self):
        self.send('j1', text='Did Kim answer?')
        with self.store.connect() as db:
            jobs.forget(db, ['another'])
            self.assertEqual(db.execute('SELECT count(*) FROM main_chat').fetchone()[0], 2)
            jobs.forget(db, [FLEET])
            self.assertEqual(db.execute('SELECT count(*) FROM main_chat').fetchone()[0], 0)

    def test_off_it_is_as_before(self):
        self.config['main_chat'] = False
        self.send('j1', text='Did Kim answer?')
        self.assertEqual(self.rows('SELECT count(*) FROM main_chat'), [(0,)])
        self.assertEqual(self.row('j1')['verdict'], 'question')


if __name__ == '__main__':
    unittest.main()
