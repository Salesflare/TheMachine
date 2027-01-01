"""A sticker for a sticker (machine/stickers.py, machine/app/sticker_back.py), in the Telegram bot and in Chat: made-up words, a stand-in for
Telegram, for our cloud and for the model."""
import json
import struct
import time
import unittest
from unittest import mock

from machine import config, feature_flags, stickers
from machine.app import main_chat_voice, sticker_back, telegram_chat as chat, telegram_taps as taps, workers
from machine.delivery import telegram_bot as bot
import test_main_chat
import test_telegram_chat
import test_telegram_own as own
import test_telegram_shared as shared


def load_tests(loader, _tests, _pattern):
    """Only what is new here: the classes these build on run in their own files."""
    return unittest.TestSuite(case(name) for case in (Table, InTelegram, WithChatOff, ThroughOurCloud, InChat) for name in dir(case)
                              if name.startswith('test_') and getattr(case, name) and any(name in c.__dict__ for c in case.__mro__ if c.__module__ == __name__))


def sticker(emoji, **more):
    return {'sticker': {'file_id': 's', 'emoji': emoji, 'set_name': 'SomeoneElses', **more}}


class Table(unittest.TestCase):
    def test_what_each_emoji_means(self):
        for text, name in (('❤️', 'love'), ('💙', 'love'), ('❤️\u200d🔥', 'love'), ('❤️❤️ ❤️', 'love'), ('😂', 'laugh'), ('👍🏽', 'thumbs-up'), ('🎉', 'party'), ('😢', 'sad'), ('😴', 'sleepy'),
                           ('🤔', 'thinking'), ('👋🏿', 'wave'), ('🙋🏼\u200d♀️', 'wave'), ('👨\u200d💻', 'working'), ('🦄', 'unicorn'), ('💡', 'idea'),
                           ('❤️👍', None), ('🔥', None), ('hi ❤️', None), ('👨', None), ('', None), (None, None), ('?', None), ('❤' * 100, None)):
            self.assertEqual(stickers.meant(text), name, text)
        letters = [x for _, _, mine in stickers.STICKERS.values() for x in mine]
        self.assertEqual(len(letters), len(set(letters)))  # each goes one way
        for name in stickers.STICKERS:
            self.assertEqual(stickers.meant(stickers.emoji(name)), name)

    def test_every_picture_is_one_telegram_takes_and_the_page_gets(self):
        worker = (config.ROOT / 'sw.js').read_text(encoding='utf-8')
        for name in stickers.STICKERS:
            file = stickers.shown(name)['file']
            data = config.BRAND_ASSETS['/brand/' + file].read_bytes()
            self.assertEqual((data[:4], data[8:12]), (b'RIFF', b'WEBP'), file)
            size = struct.unpack('<HH', data[26:30]) if data[12:16] == b'VP8 ' else tuple(1 + int.from_bytes(data[n:n + 3], 'little') for n in (24, 27))
            self.assertEqual(size, (512, 512), file)
            self.assertLess(len(data), 512_000)
            self.assertIn(f"'{file}'", worker)
        self.assertIsNone(stickers.shown(True))


class InTelegram(test_telegram_chat.Chat):
    """A bot of the owner's own, with Chat on."""
    CHAT = True

    def setUp(self):
        super().setUp()
        self.app.config['main_chat'] = self.CHAT
        self.enterContext(mock.patch.dict(bot._had, clear=True))

    def sends(self, *messages):
        """(the words, the stickers) that come back."""
        before = len(self.sent('sendSticker'))
        return [m['text'] for m in self.write(*messages)], self.sent('sendSticker')[before:]

    def lines(self):
        return self.app.action('main_chat_view', {}, True)['lines']

    def test_a_heart_for_a_heart(self):
        words, [first] = self.sends(sticker('❤️'))
        self.assertEqual((words, self.prompts), ([], []))
        self.assertEqual((first['chat_id'], first['sticker']), (own.OWNER, (config.ROOT / 'brand/sticker-love.webp').read_bytes()))
        self.assertEqual(self.sends(sticker('💙')), ([], [{'chat_id': own.OWNER, 'sticker': 'its-id'}]))  # the bot has the picture now
        self.write({'text': 'What is on today?'})
        self.assertIn('❤️ (you answered: ', self.prompts[-1])  # and the chat knows

    def test_it_shows_in_chat(self):
        self.sends(sticker('💙'))
        self.sends(sticker('🤔', set_name=stickers.PACK))
        self.assertEqual([(r['who'], r['via'], r['text'], r['sticker']) for r in self.lines()], [
            ('owner', 'telegram', '💙', {}), ('machine', 'telegram', '❤️', {'file': 'sticker-love.webp', 'name': 'Heart'}),
            ('owner', 'telegram', '🤔', {'file': 'thinking.webp', 'name': 'Thinking'}), ('machine', 'telegram', '💡', {'file': 'sticker-idea.webp', 'name': 'Idea'})])
        with self.store.connect() as db:
            self.assertEqual([json.loads(r['data']) for r in db.execute('SELECT data FROM main_chat ORDER BY id')][:2], [{'sticker': True}, {'sticker': 'love'}])

    def test_an_answer_to_a_question_goes_to_the_chat_and_is_no_yes(self):
        self.replies = [{'is': 'question', 'answer': 'Shall I add it to your to-dos?'}]
        self.write({'text': 'The boiler needs a check'})
        with self.store.connect() as db:
            todos = db.execute('SELECT count(*) FROM suggestions').fetchone()[0]
        self.replies = [{'is': 'work', 'calls': [{'tool': 'create_todo', 'args': {'text': 'Have the boiler checked'}}, {'tool': 'mark_done', 'args': {'id': self.sid}}, {'tool': 'do_todo', 'args': {'id': self.sid}}]},
                        {'answer': 'Do you want me to add it? Write yes.'}]
        words, back = self.sends(sticker('👍'))
        self.assertEqual((words, back), (['Do you want me to add it? Write yes.'], []))
        self.assertIn('Their message:\n👍', self.prompts[1])
        self.assertIn(sticker_back.NOD, self.prompts[1])
        self.assertEqual(self.prompts[2].count('Nothing changed.'), 3)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], todos)
            self.assertEqual(db.execute('SELECT status FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0], 'pending')
            self.assertEqual(db.execute('SELECT count(*) FROM decisions').fetchone()[0], 0)

    def test_said_to_be_work_it_still_starts_nothing(self):
        self.replies = [{'is': 'question', 'answer': 'Shall I?'}]
        self.write({'text': 'Call Sam maybe'})
        self.replies = [{'is': 'more'}, {'answer': 'Say so in words?'}]
        self.assertEqual(self.sends(sticker('👍')), (['Say so in words?'], []))

    def test_one_without_a_match_goes_to_the_chat(self):
        self.assertEqual(self.sends(sticker('🔥')), (['Nothing today.'], []))
        self.assertIn('🔥', self.prompts[-1])

    def test_a_typed_emoji_gets_one_too(self):
        words, back = self.sends({'text': '❤️'})
        self.assertEqual((words, len(back), self.prompts), ([], 1, []))
        words, back = self.sends({'text': '😂'}, sticker('🎉'))
        self.assertEqual((words, len(back), self.prompts), ([], 2, []))
        self.assertEqual(self.sends({'text': '❤️', 'reply_to_message': {'message_id': 40}}), (['Nothing today.'], []))

    def test_a_typed_thumbs_up_is_the_yes_a_typed_yes_is(self):
        for n, text in enumerate(('yes', '👍'), 1):
            self.replies = [{'is': 'question', 'answer': 'Shall I add it to your to-dos?'}]
            self.write({'text': f'The boiler needs check {n}'})
            self.replies = [{'is': 'question', 'calls': [{'tool': 'create_todo', 'args': {'text': f'Have boiler {n} checked'}}]}, {'answer': 'Added.'}]
            self.assertEqual(self.sends({'text': text}), (['Added.'], []), text)
            self.assertNotIn(sticker_back.NOD, self.prompts[-1])
            with self.store.connect() as db:
                self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], 1 + n, text)

    def test_only_one_without_words(self):
        self.assertEqual(self.sends({'text': 'and what is on today?'}, sticker('👍')), (['Nothing today.'], []))
        self.assertIn('Their message:\nand what is on today?', self.prompts[-1])
        self.assertNotIn('👍', self.prompts[-1])  # beside words a sticker says nothing, so it is no yes there either
        if self.CHAT:
            self.assertEqual([r['text'] for r in self.lines()], ['and what is on today?', 'Nothing today.'])

    def test_several_in_a_row_get_one_each_and_the_same_one_nothing_more(self):
        words, back = self.sends(sticker('❤️'), sticker('😂'), sticker('🎉'))
        self.assertEqual((words, len(back)), ([], 3))
        self.number -= 1
        self.assertEqual(self.sends(sticker('🎉')), ([], []))

    def test_nothing_in_a_group_or_from_someone_else(self):
        for message in ({'chat': {'id': -1001}}, {'from': {'id': 5}, 'chat': {'id': 5}}):
            self.assertEqual(self.sends({**sticker('❤️'), **message}), ([], []))
        self.assertEqual(self.prompts, [])

    def test_when_it_cannot_be_sent_the_answer_comes_in_words(self):
        for refusal in ((400, {'description': 'Bad Request: wrong file identifier'}), (500, {})):
            self.answers['sendSticker'] = [refusal]
            words, back = self.sends(sticker('❤️'))
            self.assertEqual((words, len(back)), (['Nothing today.'], 1))
            self.assertIn('Their message:\n❤️', self.prompts[-1])

    def test_a_reply_to_a_to_dos_message_stays_about_that_to_do(self):
        self.assertEqual(self.sends({**sticker('❤️'), 'reply_to_message': {'message_id': 40}}), (['Nothing today.'], []))

    def test_a_thumbs_up_under_a_new_to_do_is_no_yes_to_it(self):
        with self.store.connect() as db:
            db.execute("UPDATE deliveries SET message_id='103' WHERE suggestion_id=?", (self.sid,))
        self.number = 101
        self.write({'text': 'hi'})  # 102: before it
        self.number = 110
        words, back = self.sends(sticker('👍'))
        self.assertEqual((words, back), (['Nothing today.'], []))
        words, back = self.sends(sticker('👍'))  # the talk went on since
        self.assertEqual((words, len(back)), ([], 1))

    def test_a_heart_under_a_new_to_do_gets_one(self):
        with self.store.connect() as db:
            db.execute("UPDATE deliveries SET message_id='99' WHERE suggestion_id=?", (self.sid,))
        self.assertEqual(len(self.sends(sticker('❤️'))[1]), 1)

    def test_while_ask_for_changes_waits_for_words(self):
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET feedback_until='2099-01-01T00:00:00+00:00' WHERE id=?", (self.sid,))
        self.assertEqual(self.sends(sticker('❤️')), (['Nothing today.'], []))

    def test_one_that_comes_in_as_the_app_starts_is_not_taken_for_cut_off(self):
        message = {'message_id': 301, 'from': {'id': int(own.OWNER)}, 'chat': {'id': int(own.OWNER)}, **sticker('❤️')}
        with mock.patch.object(chat, 'GATHER', .5):
            taps.handle(self.app, {'message': {**message, 'date': 4102444800}})
            chat.resume(self.app)  # the start finds it unanswered
            self.until(lambda: self.sent('sendSticker') or self.prompts)
        self.assertEqual((len(self.sent('sendSticker')), self.prompts), (1, []))

    def test_cut_off_by_a_restart_it_is_answered_in_words_never_twice(self):
        message = {'message_id': 300, 'from': {'id': int(own.OWNER)}, 'chat': {'id': int(own.OWNER)}, 'text': '❤️', **sticker('❤️')}
        chat.came(self.app, message)
        before = len(self.sent('sendMessage'))
        chat.resume(self.app)
        self.until(lambda: len(self.sent('sendMessage')) > before)
        time.sleep(.1)
        self.assertEqual(([m['text'] for m in self.sent('sendMessage')[before:]], self.sent('sendSticker')), (['Nothing today.'], []))
        self.assertIn(sticker_back.NOD, self.prompts[-1])


class WithChatOff(InTelegram):
    CHAT = False
    test_it_shows_in_chat = None


class ThroughOurCloud(shared.Shared):
    def setUp(self):
        super().setUp()
        self.app.ask_model = lambda _config, prompt: json.dumps({'is': 'question', 'answer': 'Nothing today.'}) if 'asking you on Telegram' in prompt else '{}'
        self.enterContext(mock.patch.object(chat, 'GATHER', .05))
        self.connect()

    def heart(self, number):
        person = {'id': int(shared.SAM)}
        taps.handle(self.app, {'message': {'message_id': number, 'date': 4102444800, 'from': person, 'chat': person, **sticker('❤️')}})

    def test_the_cloud_gets_only_its_name(self):
        before = len(self.sent())
        self.heart(70)
        self.until(lambda: self.sent('sendSticker'))
        time.sleep(.1)
        self.assertEqual((self.sent('sendSticker'), self.sent()[before:]), ([{'chat_id': shared.SAM, 'sticker': 'love'}], []))

    def test_a_cloud_that_does_not_know_stickers_yet(self):
        went, before = self.cloud.went, len(self.sent())

        def older(body):
            if body['method'] == 'sendSticker':
                raise ValueError('That can’t be asked of Telegram here.')
            return went(body)
        with mock.patch.object(self.cloud, 'went', older):
            self.heart(71)
            self.until(lambda: len(self.sent()) > before)
        self.assertEqual([m['text'] for m in self.sent()[before:]], ['Nothing today.'])


class InChat(test_main_chat.MainChat):
    def test_only_an_emoji_gets_a_sticker(self):
        lines = self.say('❤️')['lines']
        self.assertEqual([(r['who'], r['text'], r.get('sticker')) for r in lines], [('owner', '❤️', None), ('machine', '❤️', {'file': 'sticker-love.webp', 'name': 'Heart'})])
        self.assertEqual(self.prompts, [])
        self.say('What is on today?')
        self.assertIn('❤️ (you answered: ', self.prompts[-1])
        self.assertNotIn(sticker_back.NOD, self.prompts[-1])

    def test_after_a_question_it_goes_to_the_model(self):
        before = self.rows('SELECT count(*) FROM suggestions')[0][0]
        for n, text in enumerate(('yes', '👍'), 1):  # the same answer, under the same rules
            self.say(f'Dinner {n}', {'is': 'question', 'answer': 'Shall I add it?'})
            view = self.say(text, {'is': 'question', 'calls': [{'tool': 'create_todo', 'args': {'text': f'Dinner {n} on Friday'}}]}, {'answer': 'Added.'})
            self.assertEqual([r['text'] for r in view['lines'] if r['who'] != 'event'][-2:], [text, 'Added.'])
            self.assertEqual(self.rows('SELECT count(*) FROM suggestions'), [(before + n,)], text)
            self.assertNotIn(sticker_back.NOD, self.prompts[-1])

    def test_with_a_draft_that_is_ready_it_goes_to_the_model(self):
        self.ready()
        self.say('Show me the offsite one', {'is': 'question', 'answer': 'Here it is.', 'about': [self.sid]})
        self.assertNotIn('sticker', self.say('❤️', {'is': 'question', 'answer': 'Press Send.'})['lines'][-1])
        self.assertNotIn(sticker_back.NOD, self.prompts[-1])
        self.assertEqual(self.rows('SELECT count(*) FROM action_jobs'), [(0,)])

    def pick(self, name, *replies):
        self.replies = list(replies)
        self.app.action('main_chat_say', {'id': f'pick-{len(self.prompts)}-{name}-{time.monotonic_ns()}', 'sticker': name}, True)
        self.until_quiet()
        return self.view()['lines']

    def test_one_picked_behind_the_plus(self):
        with self.assertRaises(ValueError):  # off
            self.pick('sad')
        self.app.config[stickers.PICK] = True
        for bad in ('nope', ['sad'], 7):
            with self.assertRaises((ValueError, TypeError)):
                self.pick(bad)
        lines = self.pick('sad')
        self.assertEqual([(r['who'], r['text'], r['sticker']['file']) for r in lines], [('owner', '😢', 'sad.webp'), ('machine', '❤️', 'sticker-love.webp')])
        self.assertEqual(self.prompts, [])

    def test_a_picked_one_is_no_yes(self):
        self.app.config[stickers.PICK] = True
        before = self.rows('SELECT count(*) FROM suggestions')
        self.say('Dinner on Friday', {'is': 'question', 'answer': 'Shall I add it?'})
        lines = self.pick('thumbs-up', {'is': 'work', 'calls': [{'tool': 'create_todo', 'args': {'text': 'Dinner on Friday'}}]}, {'answer': 'Shall I? Write yes.'})
        self.assertEqual(([r['text'] for r in lines][-2:], self.rows('SELECT count(*) FROM suggestions')), (['👍', 'Shall I? Write yes.'], before))
        self.assertIn('Nothing changed.', self.prompts[-1])

    def test_which_one_comes_back(self):
        self.assertEqual({n: stickers.back(n) for n in stickers.STICKERS if stickers.back(n) != n}, {'sad': 'love', 'thinking': 'idea', 'idea': 'thumbs-up', 'working': 'thumbs-up'})
        self.assertFalse(feature_flags.on({}, stickers.PICK))
        self.assertIn(stickers.PICK, workers.LIVE_ENGINE)

    def test_not_with_the_voice_on(self):
        with mock.patch.object(main_chat_voice, 'open_one', return_value=('t', {'chat': True})):
            self.assertNotIn('sticker', self.say('❤️')['lines'][-1])

    def test_without_a_match_and_with_words_as_before(self):
        for text in ('🔥', 'great ❤️'):
            self.assertEqual(self.say(text)['lines'][-1]['text'], 'Nothing today.')


if __name__ == '__main__':
    unittest.main()
