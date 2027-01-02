"""A sticker for a sticker (machine/stickers.py, machine/app/sticker_back.py), in the Telegram bot and in Chat: made-up words, a stand-in for
Telegram, for our cloud and for the model."""
import json
import struct
import threading
import time
import unittest
from unittest import mock

from machine import config, feature_flags, stickers
from machine.app import main_chat_voice, sticker_back, telegram_chat as chat, telegram_taps as taps, workers
from machine.delivery import telegram_bot as bot
import test_main_chat
import test_main_chat_slack
import test_telegram_chat
import test_telegram_own as own
import test_telegram_shared as shared


def load_tests(loader, _tests, _pattern):
    """Only what is new here: the classes these build on run in their own files."""
    return unittest.TestSuite(case(name) for case in (Table, InTelegram, WithChatOff, ThroughOurCloud, InChat, InSlack) for name in dir(case)
                              if name.startswith('test_') and getattr(case, name) and any(name in c.__dict__ for c in case.__mro__ if c.__module__ == __name__))


def sticker(emoji, **more):
    return {'sticker': {'file_id': 's', 'emoji': emoji, 'set_name': 'SomeoneElses', **more}}


def first_and_at_once(case):
    """The first that fits, without his looking at it."""
    case.enterContext(mock.patch.object(stickers.random, 'choice', lambda of: of[0]))
    case.enterContext(mock.patch.object(sticker_back, 'LOOKS', (0, 0)))


class Table(unittest.TestCase):
    def test_what_comes_back_is_never_the_same_one_nor_the_last(self):
        self.assertEqual(set(stickers.BACK), set(stickers.STICKERS))
        for name, fits in stickers.BACK.items():
            self.assertTrue(2 <= len(set(fits)) <= 4 and set(fits) < set(stickers.STICKERS) - {name}, name)
            for last in (None, *stickers.STICKERS):
                for names in ([name], ['wave', name], ['love', name]):
                    self.assertNotIn(stickers.back(names, last), (name, last))
        for last in (None, *stickers.ANY):
            self.assertNotEqual(stickers.some(last), last)

    def test_done_only_for_an_emoji_that_says_so(self):
        every = lambda *a: {stickers.back(*a) for _ in range(200)}  # noqa: E731
        self.assertIn('done', every(['done'], None, True))
        for given in ((['done'], None, False), (['done'], 'done', True), (['done', 'wave'], None, True)):
            self.assertNotIn('done', every(*given))
        self.assertNotIn('done', {*stickers.ANY, *stickers.ASKED, *(n for fits in stickers.BACK.values() for n in fits)})
        self.assertIsNone(sticker_back.wanted({'sticker': 'done'}))

    def test_what_each_emoji_means(self):
        for text, name in (('❤️', 'love'), ('💙', 'love'), ('❤️\u200d🔥', 'love'), ('❤️❤️ ❤️', 'love'), ('😂', 'laugh'), ('👍🏽', 'thumbs-up'), ('✅', 'done'), ('✔️', 'done'), ('🔧', 'fixing'), ('🌙', 'good-night'), ('😱', 'oh-no'), ('❓', None), ('🎉', 'party'), ('😢', 'sad'), ('😴', 'sleepy'),
                           ('🤔', 'thinking'), ('👋🏿', 'wave'), ('🙋🏼\u200d♀️', 'wave'), ('👨\u200d💻', 'working'), ('🦄', 'unicorn'), ('💡', 'idea'),
                           ('❤️👍', None), ('🔥', None), ('hi ❤️', None), ('👨', None), ('', None), (None, None), ('?', None), ('❤' * 100, None)):
            self.assertEqual(stickers.meant(text), name, text)
        letters = [x for _, _, mine in stickers.STICKERS.values() for x in mine]
        self.assertEqual(len(letters), len(set(letters)))  # each goes one way
        for name in stickers.STICKERS:
            self.assertEqual(stickers.meant(stickers.emoji(name)), None if name == 'question' else name)  # ❓ asks the chat something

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
        self.app.config.update(main_chat=self.CHAT, chat_reactions=False)
        self.enterContext(mock.patch.dict(bot._had, clear=True))
        first_and_at_once(self)

    def sends(self, *messages):
        """(the words, the stickers) that come back."""
        before = len(self.sent('sendSticker'))
        return [m['text'] for m in self.write(*messages)], self.sent('sendSticker')[before:]

    def lines(self):
        return self.app.action('main_chat_view', {}, True)['lines']

    def test_a_heart_gets_one_that_fits_and_then_another(self):
        words, [first] = self.sends(sticker('❤️'))
        self.assertEqual((words, self.prompts), ([], []))
        self.assertEqual((first['chat_id'], first['sticker']), (own.OWNER, (config.ROOT / 'brand/wave.webp').read_bytes()))
        self.assertEqual(self.sends(sticker('💙'))[1][0]['sticker'], (config.ROOT / 'brand/party.webp').read_bytes())  # another one
        self.assertEqual(self.sends(sticker('💙')), ([], [{'chat_id': own.OWNER, 'sticker': 'its-id'}]))  # the bot has that picture now
        self.write({'text': 'What is on today?'})
        self.assertIn('❤️ (you answered: ', self.prompts[-1])  # and the chat knows

    def test_it_shows_in_chat(self):
        self.sends(sticker('💙'))
        self.sends(sticker('🤔', set_name=stickers.PACK))
        self.assertEqual([(r['who'], r['via'], r['text'], r['sticker']) for r in self.lines()], [
            ('owner', 'telegram', '💙', {}), ('machine', 'telegram', '👋', {'file': 'wave.webp', 'name': 'Waving hand'}),
            ('owner', 'telegram', '🤔', {'file': 'thinking.webp', 'name': 'Thinking'}), ('machine', 'telegram', '💡', {'file': 'sticker-idea.webp', 'name': 'Idea'})])
        with self.store.connect() as db:
            self.assertEqual([json.loads(r['data']) for r in db.execute('SELECT data FROM main_chat ORDER BY id')][:2], [{'sticker': True}, {'sticker': 'wave'}])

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
        self.assertEqual((words, len(back), self.prompts), ([], 1, []))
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

    def test_several_at_once_get_one_and_the_same_one_nothing_more(self):
        words, back = self.sends(sticker('❤️'), sticker('😂'), sticker('🎉'))
        self.assertEqual((words, len(back)), ([], 1))
        if self.CHAT:
            self.assertEqual([r['who'] for r in self.lines()], ['owner', 'owner', 'owner', 'machine'])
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

    def test_a_check_mark_is_no_done_near_a_question_or_a_new_to_do(self):
        with mock.patch.object(stickers.random, 'choice', lambda of: of[-1]):  # done, where it can be
            self.write({'text': 'What is on today?'})
            self.assertEqual(self.sends({'text': '✅'})[1][0]['sticker'], (config.ROOT / 'brand/sticker-done.webp').read_bytes())
            self.replies = [{'is': 'question', 'answer': 'Shall I add it to your to-dos?'}]
            self.write({'text': 'The boiler needs a check'})
            self.assertEqual(self.sends({'text': '✅'}), (['Nothing today.'], []))
            with self.store.connect() as db:
                db.execute('UPDATE deliveries SET message_id=? WHERE suggestion_id=?', (str(self.number + 5), self.sid))
            self.number += 9
            self.assertEqual(self.sends({'text': '✅'}), (['Nothing today.'], []))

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

    def came(self, number, emoji='❤️', **more):
        return {'message_id': number, 'date': 4102444800, 'from': {'id': int(own.OWNER)}, 'chat': {'id': int(own.OWNER)}, 'text': emoji, **sticker(emoji), **more}

    def test_he_looks_at_it_first_and_what_is_added_meanwhile_joins(self):
        with mock.patch.object(sticker_back, 'LOOKS', (.8, .8)):
            began = time.monotonic()
            taps.handle(self.app, {'message': self.came(401)})
            self.until(lambda: self.sent('sendChatAction'))
            self.assertEqual(self.sent('sendSticker'), [])
            time.sleep(.2)
            taps.handle(self.app, {'message': self.came(402, '🎉')})
            self.until(lambda: self.sent('sendSticker'))
            self.assertGreater(time.monotonic() - began, .6)
            time.sleep(.3)
        self.assertEqual((len(self.sent('sendSticker')), self.prompts), (1, []))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM telegram_said WHERE machine_wrote IS NULL').fetchone()[0], 0)

    def test_words_never_wait_for_his_looking(self):
        with mock.patch.object(sticker_back, 'LOOKS', (20, 20)):
            taps.handle(self.app, {'message': self.came(403)})
            self.until(lambda: self.sent('sendChatAction'))
            taps.handle(self.app, {'message': {k: v for k, v in self.came(404, 'What is on today?').items() if k != 'sticker'}})
            self.until(lambda: self.prompts)
        self.assertEqual(len(self.sent('sendSticker')), 1)
        self.assertIn('Their message:\nWhat is on today?', self.prompts[-1])

    def test_a_restart_while_he_looks_sends_it_once_after(self):
        with mock.patch.object(sticker_back, 'LOOKS', (20, 20)):
            taps.handle(self.app, {'message': self.came(405)})
            self.until(lambda: self.sent('sendChatAction'))
            stop, self.app.stop = self.app.stop, threading.Event()
            thread = self.app._telegram_chatting
            stop.set()  # the one that looks holds the old one
            self.app.stop.set()
            thread.join(5)
        self.assertEqual(self.sent('sendSticker'), [])
        self.app.stop = threading.Event()
        self.app._telegram_chatting = None
        for _ in range(2):
            chat.resume(self.app)
            self.until(lambda: self.sent('sendSticker'))
            time.sleep(.3)
        self.assertEqual((len(self.sent('sendSticker')), self.prompts), (1, []))

    def test_after_three_in_a_row_a_line_then_a_reaction(self):
        for emoji in ('❤️', '😂', '🎉'):
            self.assertEqual(len(self.sends(sticker(emoji))[1]), 1)
        words, back = self.sends(sticker('🎉'))
        self.assertEqual((words, back, self.prompts), ([sticker_back.enough()], [], []))
        if self.CHAT:
            self.app.config['chat_reactions'] = True
            self.assertEqual(self.sends(sticker('🎉')), ([], []))
            self.assertEqual(len(self.sent('setMessageReaction')), 1)
        self.write({'text': 'What is on today?'})
        self.assertEqual(len(self.sends(sticker('😢'))[1]), 1)  # words in between: from the start again

    def test_cut_off_as_it_went_it_is_answered_in_words_never_twice(self):
        message = {'message_id': 300, 'from': {'id': int(own.OWNER)}, 'chat': {'id': int(own.OWNER)}, 'text': '❤️', **sticker('❤️')}
        chat.came(self.app, {**message, 'tried': True})
        before = len(self.sent('sendMessage'))
        chat.resume(self.app)
        self.until(lambda: len(self.sent('sendMessage')) > before)
        time.sleep(.1)
        self.assertEqual(([m['text'] for m in self.sent('sendMessage')[before:]], self.sent('sendSticker')), (['Nothing today.'], []))
        self.assertIn(sticker_back.NOD, self.prompts[-1])

    def asks(self, text, name, answer='Here you go.'):
        self.replies = [{'is': 'question', 'answer': answer, 'sticker': name}]
        return self.sends({'text': text})

    def test_asked_for_one_in_words(self):
        words, [first] = self.asks('send me a sticker', 'unicorn')
        self.assertEqual((words, first['sticker']), (['Here you go.'], (config.ROOT / 'brand/sticker-unicorn.webp').read_bytes()))
        words, back = self.asks('another one', 'party')
        self.assertEqual((words, len(back)), (['Here you go.'], 1))
        self.assertIn('[your sticker unicorn]', self.prompts[-1])  # so it can pick another
        self.assertIn(sticker_back.LINE, self.prompts[-1])
        if self.CHAT:
            self.assertEqual([(r['who'], r['text'], (r.get('sticker') or {}).get('file')) for r in self.lines()][-3:],
                             [('owner', 'another one', None), ('machine', '🎉', 'party.webp'), ('machine', 'Here you go.', None)])

    def test_alone_when_there_is_nothing_to_add(self):
        for given in ({'answer': ''}, {}):
            self.replies = [{'is': 'question', 'sticker': 'wave', **given}]
            asked = len(self.prompts)
            words, back = self.sends({'text': 'send me a sticker'})
            self.assertEqual((words, len(back), len(self.prompts)), ([], 1, asked + 1))
            with self.store.connect() as db:
                self.assertFalse(db.execute('SELECT count(*) FROM telegram_said WHERE machine_wrote IS NULL OR state IS NOT NULL').fetchone()[0])
        self.write({'text': 'What is on today?'})
        self.assertIn('[your sticker wave]', self.prompts[-1])
        self.answers['sendSticker'] = [(400, {'description': 'Bad Request'})]
        self.assertEqual(self.asks('another', 'love', '')[0], ['I couldn’t send the sticker just now. Ask me again in a minute.'])

    def test_one_asked_for_that_cannot_be_sent(self):
        self.answers['sendSticker'] = [(400, {'description': 'Bad Request'})]
        words, back = self.asks('send me a sticker', 'love')
        self.assertEqual((words, len(back)), (['Here you go.\n\nI couldn’t send the sticker just now. Ask me again in a minute.'], 1))
        self.write({'text': 'What is on today?'})
        self.assertNotIn('[your sticker', self.prompts[-1])
        if self.CHAT:
            self.assertFalse(any(r.get('sticker') for r in self.lines()))

    def test_none_that_is_no_name_of_ours_and_none_with_the_voice_on(self):
        for name in ('robot', '', None, ['love'], True):
            self.assertEqual(self.asks('What is on today?', name), (['Here you go.'], []), name)
        with mock.patch.object(main_chat_voice, 'open_one', return_value=('t', {'chat': True})):
            self.assertEqual(self.asks('send me a sticker', 'love'), (['Here you go.'], []))
            self.assertNotIn('"sticker"', self.prompts[-1])

    def test_a_reaction_on_one_asked_for_shows_on_it(self):
        if self.CHAT:
            self.app.config['chat_reactions'] = True
            self.asks('send me a sticker', 'love')
            with self.store.connect() as db:
                rows = [json.loads(r['data']) for r in db.execute("SELECT data FROM main_chat WHERE who='machine' ORDER BY id")]
            self.assertEqual([len(r['there']) for r in rows], [1, 1])
            self.assertNotEqual(rows[0]['there'], rows[1]['there'])


class WithChatOff(InTelegram):
    CHAT = False
    test_it_shows_in_chat = None


class ThroughOurCloud(shared.Shared):
    def setUp(self):
        super().setUp()
        first_and_at_once(self)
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
        self.assertEqual((self.sent('sendSticker'), self.sent()[before:]), ([{'chat_id': shared.SAM, 'sticker': 'wave'}], []))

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
    def setUp(self):
        super().setUp()
        self.app.config['chat_reactions'] = False
        first_and_at_once(self)

    def test_only_an_emoji_gets_a_sticker(self):
        lines = self.say('❤️')['lines']
        self.assertEqual([(r['who'], r['text'], r.get('sticker')) for r in lines], [('owner', '❤️', None), ('machine', '👋', {'file': 'wave.webp', 'name': 'Waving hand'})])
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
        self.app.config[stickers.PICK] = False
        with self.assertRaises(ValueError):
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

    def test_asked_for_one_in_words(self):
        for text, name, file in (('send me a sticker', 'wave', 'wave.webp'), ('another one', 'laugh', 'laugh.webp'), ('a party one', 'party', 'party.webp')):
            lines = self.say(text, {'is': 'question', 'answer': 'Here.', 'sticker': name})['lines']
            self.assertEqual([(r['who'], r['text'], (r.get('sticker') or {}).get('file')) for r in lines][-3:],
                             [('owner', text, None), ('machine', stickers.emoji(name), file), ('machine', 'Here.', None)])
        self.assertIn('[your sticker laugh]', self.prompts[-1])
        self.assertEqual(json.loads(self.rows("SELECT data FROM main_chat WHERE who='machine' ORDER BY id")[0][0]), {'sticker': 'wave'})

    def test_alone_when_there_is_nothing_to_add(self):
        for n, reply in enumerate(({'answer': ''}, {}, {'answer': '', 'calls': []}), 1):
            view = self.say('send me a sticker', {'is': 'question', 'sticker': 'wave', **reply})
            self.assertEqual(([r['text'] for r in view['lines']][-2:], len(self.prompts), view['thinking']), (['send me a sticker', '👋'], n, False))

    def test_words_stay_beside_one_also_with_a_reaction(self):
        self.app.config['chat_reactions'] = True
        lines = self.say('ha, a sticker please', {'is': 'question', 'answer': 'Here.', 'sticker': 'love', 'react': '😂', 'enough': True})['lines']
        self.assertEqual([r['text'] for r in lines], ['ha, a sticker please', '❤️', 'Here.'])

    def test_asked_with_the_voice_on_there_is_none(self):
        with mock.patch.object(main_chat_voice, 'open_one', return_value=('t', {'chat': True})):
            self.assertNotIn('sticker', self.say('send me a sticker', {'is': 'question', 'answer': 'Later.', 'sticker': 'love'})['lines'][-1])
        self.assertNotIn('"sticker"', self.prompts[-1])
        self.assertFalse(sticker_back.may(self.app, 'voice'))

    def test_a_yes_in_an_emoji_is_no_sticker_in_a_row(self):
        for n in range(4):
            self.say(f'Dinner {n}', {'is': 'question', 'answer': 'Shall I add it?'})
            for _ in range(3):
                self.say('👍', {'is': 'question', 'answer': 'And this one?'})
        self.say('❤️', {'is': 'question', 'answer': 'Good.'})
        self.assertIn('sticker', self.say('❤️')['lines'][-1])

    def test_any_is_one_he_did_not_just_send(self):
        for _ in range(3):
            self.say('another one', {'is': 'question', 'answer': '', 'sticker': 'any'})
        self.assertEqual([r['text'] for r in self.view()['lines'] if r['who'] == 'machine'], ['❤️', '😂', '❤️'])

    def test_he_looks_first_what_is_added_joins_and_words_end_it(self):
        def send(n, text):
            self.act('main_chat_say', id=f'looking-{n}', text=text)
        with mock.patch.object(sticker_back, 'LOOKS', (.8, .8)):
            began = time.monotonic()
            send(1, '❤️')
            self.assertTrue(self.view()['thinking'])
            time.sleep(.2)
            send(2, '🎉')
            self.until_quiet()
            self.assertGreater(time.monotonic() - began, .7)
        self.assertEqual([r['who'] for r in self.view()['lines']], ['owner', 'owner', 'machine'])
        with mock.patch.object(sticker_back, 'LOOKS', (20, 20)):
            send(3, '❤️')
            time.sleep(.2)
            send(4, 'What is on today?')
            self.until_quiet()
        self.assertEqual([r['text'] for r in self.view()['lines'] if r['who'] == 'machine'][1:], ['👋', 'Nothing today.'])

    def test_a_restart_while_he_looks_sends_it_once_after(self):
        with mock.patch.object(sticker_back, 'LOOKS', (20, 20)):
            self.act('main_chat_say', id='looking-5', text='❤️')
            time.sleep(.2)
            self.app.stop.set()
            self.until_quiet()
        self.assertEqual(len(self.view()['lines']), 1)
        self.app.stop = threading.Event()
        for _ in range(2):
            self.app.main_chat_wake()
            self.until_quiet()
        self.assertEqual([r['who'] for r in self.view()['lines']], ['owner', 'machine'])

    def test_after_three_in_a_row_a_line_and_a_sad_one_still_gets_a_sticker(self):
        for emoji in ('❤️', '😂', '🎉'):
            self.assertIn('sticker', self.say(emoji)['lines'][-1])
        self.assertEqual(self.say('🎉')['lines'][-1]['text'], sticker_back.enough())
        self.assertIn('sticker', self.say('😢')['lines'][-1])
        self.app.config['chat_reactions'] = True
        lines = self.say('❤️')['lines']
        self.assertEqual((lines[-1]['who'], lines[-1]['react'][0]), ('owner', '❤️'))
        self.assertEqual(self.prompts, [])

    def test_the_picker_is_on_by_default(self):
        self.assertTrue(feature_flags.on({}, stickers.PICK))
        self.assertIn(stickers.PICK, workers.LIVE_ENGINE)

    def test_not_with_the_voice_on(self):
        with mock.patch.object(main_chat_voice, 'open_one', return_value=('t', {'chat': True})):
            self.assertNotIn('sticker', self.say('❤️')['lines'][-1])

    def test_without_a_match_and_with_words_as_before(self):
        for text in ('🔥', 'great ❤️'):
            self.assertEqual(self.say(text)['lines'][-1]['text'], 'Nothing today.')


class InSlack(test_main_chat_slack.InSlack):
    def test_none_there_and_it_knows_why(self):
        self.app.main_chat_wake = lambda: None
        asked = []
        self.app.ask_model = lambda _config, prompt: asked.append(prompt) or json.dumps({'is': 'question', 'answer': 'I have those in Chat and Telegram.', 'sticker': 'love'})
        self.send('j1', text='send me a sticker')
        self.assertEqual(self.cloud.last('j1')['text'], 'I have those in Chat and Telegram.')
        self.assertFalse(any(r.get('sticker') for r in self.view()['lines']))
        self.assertIn(sticker_back.NOT_IN_SLACK, asked[-1])
        self.assertNotIn(sticker_back.KEY, asked[-1])


if __name__ == '__main__':
    unittest.main()
