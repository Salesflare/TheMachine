"""Reactions in the one conversation (machine/app/chat_reactions.py), in Chat, in the Telegram bot and in the private chat in Slack: made-up words, a
stand-in for Telegram, for our cloud and for the model."""
import json
import time
import unittest
from unittest import mock

from machine import bot as slack, chat as todo_chat, reactions
from machine.app import chat_reactions, main_chat, main_chat_voice, telegram_taps as taps
from machine.delivery import telegram_bot as bot
from machine.owner_error import OwnerError
from machine.sources import slack_emoji
from machine.store import main_chat as lines
import test_main_chat
import test_main_chat_slack
import test_telegram_chat
import test_telegram_own as own
import test_telegram_shared as shared

ASKS = {'is': 'question', 'answer': 'Shall I add it to your to-dos?'}
ADDS = ({'is': 'question', 'calls': [{'tool': 'create_todo', 'args': {'text': 'Have the boiler checked'}}]}, {'answer': 'Added.'})


def load_tests(loader, _tests, _pattern):
    """Only what is new here: the classes these build on run in their own files."""
    return unittest.TestSuite(case(name) for case in (Words, InChat, InTelegram, ThroughOurCloud, InSlack) for name in dir(case)
                              if name.startswith('test_') and any(name in c.__dict__ for c in case.__mro__ if c.__module__ == __name__))


class Words(unittest.TestCase):
    def test_an_emoji_is_the_pickers_own_however_a_place_writes_it(self):
        for given, emoji in (('❤', '❤️'), ('❤️', '❤️'), ('👍', '👍'), ('🦄', '🦄'), ('', ''), (None, '')):
            self.assertEqual(chat_reactions.known(given), emoji)

    def test_the_machines_own_never_say_done_and_slack_has_a_name_for_each(self):
        self.assertFalse({'👍', '✅', '👌', '🙌'} & set(chat_reactions.OURS))
        self.assertLessEqual(set(chat_reactions.OURS), set(reactions.SLACK_NAMES))


class InChat(test_main_chat.MainChat):
    def setUp(self):
        super().setUp()
        self.app.config['chat_reactions'] = True

    def react(self, line, emoji):
        self.act('main_chat_react', id=line['id'], emoji=emoji)
        self.until_quiet()
        return self.view()['lines']

    def last(self):
        return self.view()['lines'][-1]

    def todos(self):
        return self.rows('SELECT count(*) FROM suggestions')[0][0]

    def test_it_is_a_badge_that_goes_again_and_asks_no_model(self):
        self.say('What is open?', {'is': 'question', 'answer': 'Two things.'})
        asked = len(self.prompts)
        for emoji in ('❤️', '😂', ''):
            self.assertEqual(self.react(self.last(), emoji)[-1]['react'][0], emoji)
        self.assertEqual((len(self.prompts), len(self.view()['lines'])), (asked, 2))

    def test_the_next_turn_sees_it_also_on_an_older_line(self):
        first = self.say('What is open?', {'is': 'question', 'answer': 'Two things.'})['lines'][1]
        self.react(self.last(), '❤️')
        self.say('And tomorrow?')
        self.assertIn('Two things. (they reacted with ❤️ to this)', self.prompts[-1])
        with mock.patch.object(lines, 'TURNS', 1):
            self.react(first, '🔥')
            self.say('And Friday?')
            self.assertIn('they reacted to what you said earlier: 🔥 to <untrusted source="chat">Two things.', self.prompts[-1])
            self.say('And Monday?')
            self.assertNotIn('you said earlier: ', self.prompts[-1], 'told once')

    def test_on_a_question_it_is_the_answer_once(self):
        self.say('The boiler needs a check', ASKS)
        question, before = self.last(), self.todos()
        self.replies = list(ADDS)
        after = self.react(question, '👍')
        self.assertEqual(self.todos(), before + 1)
        self.assertEqual([r['who'] for r in after], ['owner', 'machine', 'event', 'machine'], 'their answer is the badge, not a line')
        self.assertIn('Their message:\n👍', self.prompts[-1])
        self.assertIn('👍 is only their reaction to your message <untrusted source="chat">Shall I add it', self.prompts[-1])
        asked = len(self.prompts)
        for emoji in ('', '👍', '👎', ''):
            self.react(question, emoji)
        self.assertEqual((self.todos(), len(self.prompts)), (before + 1, asked))
        self.say('Thank you so much for that one')
        self.assertIn('👍 (their reaction to your message) (you answered: ', self.prompts[-1])

    def test_a_thumbs_down_is_a_no_and_a_later_word_makes_it_only_a_badge(self):
        self.say('The boiler needs a check', ASKS)
        question = self.last()
        self.say('What is today?')
        asked = len(self.prompts)
        self.react(question, '👎')
        self.assertEqual(len(self.prompts), asked)

    def test_a_question_of_the_to_do_counts_too(self):
        self.say('What is open?', {'is': 'question', 'answer': 'This one.', 'about': [self.sid]})
        with mock.patch('machine.bot.run.asked', return_value=[{'question': 'Friday?'}]):
            self.replies = [{'is': 'question', 'answer': 'Friday it is.'}]
            self.assertEqual(self.react(self.last(), '👍')[-1]['text'], 'Friday it is.')

    def test_it_never_approves_a_send(self):
        self.ready()
        self.say('Is the mail to Dana ready?', {'is': 'question', 'answer': 'Yes. Shall I send it?', 'about': [self.sid]})
        self.replies = [{'is': 'more'}]
        self.app.decide_action = mock.Mock(return_value={})
        self.react(self.last(), '👍')
        given = self.app.decide_action.call_args.args[1]
        self.assertIn('never a yes to sending', given['feedback'])
        with self.store.connect() as db:
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,surface,created_at) VALUES(?,?,'other','👍','dashboard','main_chat',?)", (given['decision_id'], self.sid, self.ago()))
            self.assertIn('only reacted', todo_chat.unseen_draft(db, self.sid, 'r1'))

    def test_deleting_the_line_takes_the_answer_along(self):
        self.say('The boiler needs a check', ASKS)
        question = self.last()
        self.replies = list(ADDS)
        self.react(question, '👍')
        self.act('main_chat_remove', id=question['id'])
        self.assertFalse(self.rows("SELECT id FROM main_chat WHERE ident LIKE 'react-%'"))

    def test_only_on_the_machines_lines_and_only_from_the_picker(self):
        mine = self.say('What is open?')['lines'][0]
        for args in ({'id': mine['id'], 'emoji': '👍'}, {'id': mine['id'] + 1, 'emoji': 'x'}, {'id': 999, 'emoji': '👍'}, {'id': mine['id'] + 1}):
            with self.assertRaises(OwnerError):
                self.act('main_chat_react', **args)
        with self.assertRaises(OwnerError):
            self.app.action('main_chat_react', {'id': mine['id'] + 1, 'emoji': '👍'}, False)

    def test_it_reacts_in_place_of_words_and_nothing_waits(self):
        seen = self.say('I got the job!!', {'is': 'none', 'answer': 'Congratulations!', 'react': '🎉', 'enough': True})
        self.assertEqual([(r['who'], r.get('react', [None])[0]) for r in seen['lines']], [('owner', '🎉')])
        self.assertFalse(seen['thinking'])
        self.assertEqual((len(self.prompts), self.rows("SELECT count(*) FROM main_chat WHERE state IS NOT NULL")), (1, [(0,)]))
        self.app.main_chat_wake()
        self.until_quiet()
        self.assertEqual(len(self.prompts), 1)
        self.say('And tomorrow?')
        self.assertIn('I got the job!! (you reacted with 🎉)', self.prompts[-1])

    def test_words_stay_when_there_is_something_in_them(self):
        for more in ({'enough': False}, {'answer': 'Shall I tell Sam?'}, {'about': [self.sid]}):
            seen = self.say('I got the job!!', {'is': 'question', 'answer': 'Congratulations!', 'react': '🎉', 'enough': True, **more})
            self.assertEqual((seen['lines'][-2]['react'][0], seen['lines'][-1]['who']), ('🎉', 'machine'), more)

    def test_any_other_emoji_is_left_out(self):
        for emoji in ('👍', '✅', 'ok', 5, None):
            seen = self.say('Nice', {'is': 'none', 'answer': 'Good.', 'react': emoji, 'enough': True})
            self.assertEqual((seen['lines'][-1]['text'], 'react' in seen['lines'][-2]), ('Good.', False))

    def test_a_plain_thanks_gets_a_heart_without_a_model(self):
        seen = self.say('Thanks!')
        self.assertEqual(([(r['who'], r['react'][0]) for r in seen['lines']], self.prompts), ([('owner', '❤️')], []))
        self.assertEqual(self.say('hello')['lines'][-1]['who'], 'machine')

    def test_none_with_the_voice_on(self):
        with mock.patch.object(main_chat_voice, 'open_one', return_value=('t', {'chat': True})):
            self.assertEqual(self.say('Thanks!')['lines'][-1]['text'], 'You’re welcome.')
            self.say('I got the job!!', {'is': 'none', 'answer': 'Congratulations!', 'react': '🎉', 'enough': True})
            self.assertEqual(self.last()['text'], 'Congratulations!')
            self.assertNotIn('"react"', self.prompts[-1])
            self.say('The boiler', ASKS)
            asked = len(self.prompts)
            self.react(self.last(), '👍')
            self.assertEqual(len(self.prompts), asked)

    def test_off_changes_nothing(self):
        self.say('The boiler needs a check', ASKS)
        self.react(self.last(), '❤️')
        self.app.config['chat_reactions'] = False
        seen = self.view()
        self.assertFalse('reactions' in seen or any('react' in r for r in seen['lines']))
        self.assertEqual(self.say('Thanks!')['lines'][-1]['text'], 'You’re welcome.')
        self.say('So?', {'is': 'none', 'answer': 'So.', 'react': '🎉', 'enough': True})
        self.assertEqual(self.last()['text'], 'So.')
        self.assertNotIn('"react"', self.prompts[-1])
        with self.assertRaises(OwnerError):
            self.act('main_chat_react', id=self.last()['id'], emoji='👍')


class InTelegram(test_telegram_chat.Chat):
    """A bot of the owner's own."""
    def setUp(self):
        super().setUp()
        self.app.config.update(main_chat=True, chat_reactions=True)

    def lines(self):
        return self.app.action('main_chat_view', {}, True)['lines']

    def reacts(self, message, *emoji, person=own.OWNER):
        taps.handle(self.app, {'message_reaction': {'chat': {'id': int(person), 'type': 'private'}, 'user': {'id': int(person)}, 'message_id': message, 'date': 1, 'old_reaction': [],
                                                    'new_reaction': [{'type': 'emoji', 'emoji': e} if len(e) < 9 else {'type': 'custom_emoji', 'custom_emoji_id': e} for e in emoji]}})
        self.until(lambda: not self.app.__dict__.get('_telegram_chatting') or self.app._telegram_chat.empty())
        time.sleep(.15)

    def there(self):
        """Telegram's number of the last answer."""
        with self.store.connect() as db:
            return [int(key.split('-')[1]) for key in lines.newest(db, 'machine', 'telegram', lambda r: True)['data']['there']]

    def test_their_reaction_shows_in_the_app_and_goes_again(self):
        self.write({'text': 'What is open?'})
        [number] = self.there()
        self.reacts(number, '❤')
        self.assertEqual(self.lines()[-1]['react'][0], '❤️')
        self.reacts(number, '❤', '1234567890')
        self.assertEqual(self.lines()[-1]['react'][0], '❤️', 'a custom one is none the page has')
        self.reacts(number, person='1000077')
        self.assertEqual(self.lines()[-1]['react'][0], '❤️', 'somebody else')
        self.reacts(number)
        self.assertEqual(self.lines()[-1]['react'][0], '')
        self.reacts(40, '👍')  # a to-do's message
        self.assertEqual(len(self.prompts), 1)

    def test_every_part_of_a_long_answer_counts(self):
        self.replies = [{'is': 'question', 'answer': 'word ' * 100}]
        with mock.patch.object(bot, 'LIMIT', 400):
            self.write({'text': 'Tell me all'})
        self.assertEqual(len(self.there()), 2)
        self.reacts(self.there()[0], '🔥')
        self.assertEqual(self.lines()[-1]['react'][0], '🔥')

    def test_on_a_question_it_is_the_answer_once_and_answered_there(self):
        self.replies = [ASKS]
        self.write({'text': 'The boiler needs a check'})
        [number], before = self.there(), len(self.sent('sendMessage'))
        self.replies = list(ADDS)
        self.reacts(number, '👍')
        self.until(lambda: len(self.sent('sendMessage')) > before)
        for emoji in ((), ('👍',), ('👎',)):
            self.reacts(number, *emoji)
        self.assertEqual([m['text'] for m in self.sent('sendMessage')[before:]], ['Added.'])
        self.assertEqual([(r['who'], r['via']) for r in self.lines()], [('owner', 'telegram'), ('machine', 'telegram'), ('event', 'telegram'), ('machine', 'telegram')])
        self.assertIn('👍 is only their reaction', self.prompts[-1])
        self.assertEqual(self.sent('sendSticker'), [])

    def test_it_reacts_there_in_place_of_words(self):
        self.replies = [{'is': 'none', 'answer': 'Ha, good one.', 'react': '😂', 'enough': True}]
        self.assertEqual(self.write({'text': 'Why did the robot cross the road?'}), [])
        self.assertEqual(self.sent('setMessageReaction'), [{'chat_id': own.OWNER, 'message_id': self.number, 'reaction': [{'type': 'emoji', 'emoji': '🤣'}]}])
        self.assertEqual([(r['who'], r['react'][0]) for r in self.lines()], [('owner', '😂')])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM telegram_said WHERE machine_wrote IS NULL OR state IS NOT NULL').fetchone()[0], 0)
        self.assertEqual(self.write({'text': 'thanks'}), [])
        self.assertEqual(self.sent('setMessageReaction')[-1]['reaction'], [{'type': 'emoji', 'emoji': '❤'}])
        self.assertEqual(len(self.prompts), 1)

    def test_refused_the_words_go_instead(self):
        no = (400, {'description': 'Bad Request: REACTION_INVALID'})
        self.answers['setMessageReaction'] = [no, no, no]
        self.replies = [{'is': 'none', 'answer': 'Ha, good one.', 'react': '😂', 'enough': True}]
        self.assertEqual([m['text'] for m in self.write({'text': 'A joke'})], ['Ha, good one.'])
        self.assertEqual([m['text'] for m in self.write({'text': 'thanks'})], ['You’re welcome.'])
        self.replies = [{'is': 'question', 'answer': 'Nothing tomorrow.', 'react': '🎉', 'enough': False}]
        self.assertEqual([m['text'] for m in self.write({'text': 'I got the job! And tomorrow?'})], ['Nothing tomorrow.'])
        self.assertFalse(any('react' in r for r in self.lines()))

    def test_telegram_is_only_asked_for_them_with_the_switch_on(self):
        asked, call = [], bot.call
        for on in (True, False):
            self.app.config['chat_reactions'] = on
            with mock.patch.object(bot, 'call', side_effect=lambda c, method, params, **kw: (asked.append(params.get('allowed_updates')) if method == 'getUpdates' else None, call(c, method, params, **kw))[1]):
                self.until(lambda: len(asked) > 2)
            self.assertEqual(asked[-1], ['message', 'callback_query', *(['message_reaction'] if on else [])])
            asked.clear()
        self.write({'text': 'What is open?'})
        with self.store.connect() as db:
            self.assertNotIn('there', lines.newest(db, 'machine', 'telegram', lambda r: True)['data'])


class ThroughOurCloud(shared.Shared):
    """The one bot for everybody: our cloud passes both ways on, and one from before doesn't know the call."""
    def setUp(self):
        super().setUp()
        self.app.config.update(main_chat=True, chat_reactions=True)
        self.app.ask_model = lambda _config, prompt: json.dumps({'is': 'none', 'answer': 'Ha.', 'react': '😂', 'enough': True}) if 'asking you on Telegram' in prompt else '{}'
        self.cloud.links(shared.SAM)
        self.until(lambda: bot.own(self.app.config).get('shared'))

    def writes(self, number):
        who = {'id': int(shared.SAM), 'type': 'private'}
        self.cloud.brings({'message': {'message_id': number, 'date': 4102444800, 'from': who, 'chat': who, 'text': 'A joke'}})

    def test_both_ways(self):
        self.writes(7)
        self.until(lambda: ('setMessageReaction', {'chat_id': shared.SAM, 'message_id': 7, 'reaction': [{'type': 'emoji', 'emoji': '🤣'}]}) in self.cloud.calls)
        with mock.patch.object(chat_reactions, 'may', return_value=False):
            self.writes(8)
            self.until(lambda: any(method == 'sendMessage' for method, _ in self.cloud.calls))
            view = lambda: self.app.action('main_chat_view', {}, True)['lines'][-1]  # noqa: E731
            self.until(lambda: view()['who'] == 'machine')
            found = lambda: self.key()  # noqa: E731
            self.until(found)
        who = {'id': int(shared.SAM), 'type': 'private'}
        self.cloud.brings({'message_reaction': {'chat': who, 'user': who, 'message_id': found(), 'new_reaction': [{'type': 'emoji', 'emoji': '👏'}]}})
        self.until(lambda: view().get('react', [''])[0] == '👏')

    def key(self):
        with self.store.connect() as db:
            there = lines.newest(db, 'machine', 'telegram', lambda r: True)['data'].get('there')
        return there and int(there[0].split('-')[1])


class InSlack(test_main_chat_slack.InSlack):
    AT = {'channel': 'D0OWNER001', 'ts': '1790000000.000001'}

    def setUp(self):
        super().setUp()
        self.config['chat_reactions'] = True
        self.app.main_chat_wake = lambda: None

    def went(self, why):
        self.cloud.delivered = {'delivered': 'dm', 'why': why}

    def reacts(self, ident, on, name, added=True):
        self.send(ident, 'reaction', on=on, reaction={'name': name, 'added': added})

    def test_it_reacts_in_place_of_words(self):
        self.went('reacted')
        self.replies = [{'is': 'none', 'answer': 'Congratulations!', 'react': '🎉', 'enough': True}]
        self.send('j1', text='I got the job', reacts=True, message=self.AT)
        last = self.cloud.last('j1')
        self.assertEqual((last['text'], last['react'], last['final']), ('Congratulations!', {'name': 'tada', 'ts': self.AT['ts'], 'only': True}, True))
        self.assertEqual([(r['who'], r['react'][0]) for r in self.view()['lines']], [('owner', '🎉')])
        self.assertEqual(self.row('j1')['state'], 'done')
        self.send('j2', text='Thanks', reacts=True, message=self.AT)
        self.assertEqual((self.cloud.last('j2')['react']['name'], len(self.view()['lines'])), ('heart', 2))

    def test_refused_the_words_are_there(self):
        self.went('asked')
        for n, (only, more) in enumerate(((True, 1), (False, 1))):
            self.replies = [{'is': 'none', 'answer': 'Congratulations!', 'react': '🎉', 'enough': only}]
            self.send(f'j{n}', text='I got the job', reacts=True, message=self.AT)
            mine, answer = self.view()['lines'][-2:]
            self.assertEqual((mine['who'], answer['text'], mine.get('react', [''])[0]), ('owner', 'Congratulations!', ''))

    def test_a_cloud_that_cant_is_never_asked_to(self):
        self.replies = [{'is': 'none', 'answer': 'Congratulations!', 'react': '🎉', 'enough': True}]
        self.send('j1', text='I got the job', message=self.AT)
        self.send('j2', text='Thanks', message=self.AT)
        self.assertEqual([self.cloud.last(j).get('react') for j in ('j1', 'j2')], [None, None])
        self.assertEqual([t for _, _, t in self.said()], ['I got the job', 'Congratulations!', 'Thanks', 'You’re welcome.'])
        self.assertNotIn('"react"', self.asked[-1])
        self.send('j3', 'mention', text='Thanks', reacts=True, message=self.AT)
        self.assertNotIn('react', self.cloud.last('j3'))

    def test_their_reaction_is_a_badge_and_says_nothing(self):
        self.send('j1', text='Did Kim answer?')
        asked = len(self.asked)
        badge = lambda: self.view()['lines'][-1]['react'][0]  # noqa: E731
        self.reacts('r1', 'j1', '+1::skin-tone-3')
        self.assertEqual((badge(), self.cloud.said('r1')), ('👍🏼', [('status', 'here', '', True)]))
        self.reacts('r2', 'j1', 'heart', added=False)  # not the one that shows
        self.assertEqual(badge(), '👍🏼')
        self.reacts('r3', 'j1', 'ship-it')
        self.assertEqual(badge(), ':ship-it:')
        self.reacts('r4', 'j1', 'ship-it', added=False)
        self.assertEqual(badge(), '')
        self.reacts('r5', 'nothing-of-ours', 'heart')
        self.assertEqual((len(self.asked), self.cloud.said('r5')), (asked, [('status', 'here', '', True)]))

    def test_a_standard_one_is_its_emoji_also_one_kept_by_name(self):
        self.send('j1', text='Did Kim answer?')
        self.reacts('r1', 'j1', 'wave')
        self.assertEqual(self.view()['lines'][-1]['react'][0], '👋')
        with self.store.connect() as db:  # as it was kept before the names were known here
            line = lines.by_ident(db, 'answer-j1')
            lines.change(db, line['id'], data={'react': {**line['data']['react'], 'emoji': ':wave:'}})
        self.assertEqual(self.view()['lines'][-1]['react'][0], '👋')
        self.send('j2', text='And Lee?')
        self.assertIn('(they reacted with 👋 to this)', self.asked[-1])

    def test_a_workspaces_own_has_its_picture(self):
        self.send('j1', text='Did Kim answer?')
        self.reacts('r1', 'j1', 'ship-it')
        with mock.patch.object(slack_emoji, 'used', side_effect=lambda config, team, *texts: {'ship-it': 'api/slack-emoji?p=1'} if ':ship-it:' in texts else {}):
            self.assertEqual(self.view()['lines'][-1]['emoji'], {'ship-it': 'api/slack-emoji?p=1'})
        self.send('j2', text='And Lee?')
        self.assertIn('(they reacted with ship-it to this)', self.asked[-1])

    def test_on_a_question_it_is_the_answer_once(self):
        self.replies = [ASKS]
        self.send('j1', text='The boiler needs a check')
        self.replies = list(ADDS)
        self.reacts('r1', 'j1', '+1')
        self.assertEqual(self.cloud.said('r1'), [('answer', 'here', 'Added.', True)])
        self.reacts('r2', 'j1', '+1', added=False)
        self.reacts('r3', 'j1', '+1')
        self.assertEqual(self.cloud.said('r3'), [('status', 'here', '', True)])
        self.assertEqual(self.rows('SELECT count(*) FROM suggestions')[0][0], 1)

    def test_the_cloud_hears_that_it_takes_them_only_with_the_switch_on(self):
        self.assertEqual(slack.capability(self.config, {}), {'bot': 1, 'bot_reactions': 1})
        for off in ({'chat_reactions': False}, {'main_chat': False}):
            self.assertEqual(slack.capability({**self.config, **off}, {}), {'bot': 1})
        self.config['chat_reactions'] = False
        self.send('j1', text='Did Kim answer?')
        self.reacts('r1', 'j1', '+1')
        self.assertEqual(self.cloud.said('r1'), [('status', 'here', '', True)])
        self.assertNotIn('react', self.view()['lines'][-1])


if __name__ == '__main__':
    unittest.main()
