"""Chat and the private chat with The Machine in Slack as one conversation (`main_chat`): made-up words, a stand-in for the cloud and the model."""
import json
import unittest
from unittest import mock

from machine import chat, turn_steps
from machine.bot import jobs
from machine.sources import slack_emoji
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

    def test_what_is_sure_stands_while_it_looks_further(self):
        def ask(question, **more):
            turn_steps.telling()('Kim said March.', True)
            return {'answer': 'Kim said March.\n\nI looked further: Lee was against it.', 'sources': [{'type': 'message', 'id': 1}]}
        self.app.ask_tool = ask
        self.replies = [{'is': 'question', 'calls': [{'tool': 'ask', 'args': {'question': 'Who was against it?'}}]}]
        with mock.patch.object(jobs, 'reply', side_effect=jobs.reply) as reply:
            self.send('j1', text='Who was against it?')
        self.assertEqual([(c.args[2], c.args[3]) for c in reply.call_args_list], [('status', 'Kim said March.\n\nI’m looking a bit further.'), ('answer', 'Kim said March.\n\nI looked further: Lee was against it.')])

    def test_the_workspaces_own_emojis_come_with_what_was_said_there_and_stay_text_in_it(self):
        pictures = {'sus': 'https://emoji.slack-edge.com/T0ACME0001/sus/a1.png'}
        slack_emoji._write(slack_emoji._path(self.config, test_slack_bot.TEAM), {'read': 0, 'asked': 0, 'names': pictures, 'missing': []})
        self.answer = 'Nothing :sus: about it.'
        self.send('j1', text='Is this :sus:?')
        with mock.patch.object(slack_emoji, 'only_team', return_value=''):  # by the message's own workspace, not a guess
            lines = self.view()['lines']
        self.assertEqual([(r['text'], list(r.get('emoji', ()))) for r in lines], [('Is this :sus:?', ['sus']), (self.answer, ['sus'])])
        self.assertIn('Is this :sus:?', self.asked[-1])  # the AI reads the name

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

    def private_work(self, ident='c1', text='Plan lunch with Kim, just tell me', asks='Which day?'):
        """Work asked for in a channel, whose question went to the person alone."""
        self.app.ask_model = lambda _config, _prompt: json.dumps({'is': 'work', 'private': True})
        self.send(ident, 'mention', text, conversation='channel-' + ident)
        sid = self.row(ident)['suggestion_id']
        self.ran(sid, 'blocked', questions=[{'question': asks}])
        self.tick()
        self.assertTrue(self.cloud.last(ident)['asks'])
        self.app.ask_model = self.model
        return sid

    def owners(self, sid):
        return self.rows("SELECT choice,feedback FROM decisions WHERE suggestion_id=? AND actor='owner' ORDER BY rowid", sid)

    def test_an_answer_reaches_private_work_from_a_channel_and_it_stays_private(self):
        thread = {'quoted': [{'name': 'The Machine', 'text': 'Which day?', 'bot': True}]}
        for n, more in enumerate((thread, {})):  # in the question's thread, and as a plain message
            with self.subTest(more=more):
                sid = self.private_work(f'c{n}')
                self.replies = [{'is': 'more'}]
                self.send(f'j{n}', text='Friday', conversation=f'channel-c{n}', **more)
                self.assertIn('It waits for their answer to: ', self.asked[-1])
                self.assertEqual(self.owners(sid), [('accept', ''), ('other', 'Friday')])
                self.ran(sid, 'done', 'Lunch is on Friday.')
                self.tick(2)
                self.assertEqual(sum('Lunch is on Friday.' in r['text'] for r in self.cloud.replies if r['job'] == f'j{n}'), 1)
                self.assertEqual(self.row(f'j{n}')['state'], 'done')
                self.app.ask_model = lambda _config, _prompt: json.dumps({'is': 'more'})
                self.send(f'f{n}', 'followup', 'And book a table', conversation=f'channel-c{n}')  # written in the channel, saying nothing of where
                self.ran(sid, 'done', 'A table is booked.')
                self.tick()
                self.assertEqual(self.cloud.last(f'f{n}').get('to'), 'dm')
                self.app.ask_model = self.model

    def test_no_guess_when_two_wait_or_the_chat_went_on(self):
        lunch = self.private_work()
        with self.store.connect() as db:
            db.execute('UPDATE bot_jobs SET said_at=?', (jobs.in_seconds(-60),))  # asked a minute ago
        self.replies = [{'is': 'question', 'answer': 'Two things.'}]  # another question doesn't take the place of the answer
        self.send('q1', text='What is on my list?', conversation='channel-c1')
        self.replies = [{'is': 'work'}]
        self.send('w1', text='Draft a reply to Kim', conversation='dm')
        self.replies = [{'is': 'question', 'answer': 'For which one?'}]
        self.send('j1', text='Friday', conversation='dm')
        self.assertIn('Plan lunch with Kim', self.asked[-1].split('They wait: ')[1])
        self.assertNotIn('It waits for their answer to: ', self.asked[-1])
        room = self.private_work('c2', 'Book a room, just tell me')
        self.replies = [{'is': 'question', 'answer': 'For which one?'}]
        self.send('j2', text='Friday', conversation='dm')
        self.assertIn('Book a room', self.asked[-1].split('They wait: ')[1])
        self.assertEqual((self.owners(lunch), self.owners(room)), ([('accept', '')],) * 2)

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
