"""The Machine's character (machine/prompts/character.py) is where it talks with its own owner, lighter where others read along, and nowhere else."""
import json
from pathlib import Path
import re
import unittest

from machine import gpt_live, owner_tools
from machine.app import ai_ask, preparation, workers
from machine.bot import run
from machine.prompts import character
import test_owner_tools

ROOT = Path(__file__).resolve().parent.parent
USERS = {'machine/owner_tools.py', 'machine/app/ai_ask.py', 'machine/bot/run.py', 'machine/app/preparation.py', 'machine/gpt_live.py', 'machine/talk_live.py'}


class Where(unittest.TestCase):
    def test_only_the_chats_with_the_owner_have_it(self):
        have = {str(p.relative_to(ROOT)) for p in (ROOT / 'machine').rglob('*.py') if re.search(r'^from machine\.prompts import .*\bcharacter\b', p.read_text(encoding='utf-8'), re.M)}
        self.assertEqual(have, USERS)

    def test_the_bot_answers_with_it(self):
        for readers in ('', 'channel', 'thread'):
            app = test_owner_tools.App([json.dumps({'calls': [{'tool': 'ask', 'args': {'question': 'What color is it?'}}]}), json.dumps({'answer': 'Green.'})])
            owner_tools.ask(app, 'slack', 'what color is it?', app.turn, readers=readers)
            for prompt in app.prompts:
                self.assertIn(character.text(readers), prompt)

    def test_lighter_where_others_read(self):
        self.assertNotIn(character.CHANNEL, character.text())
        self.assertIn(character.CHANNEL, character.text('channel'))
        self.assertNotIn(character.THREAD, character.text('channel'))
        self.assertIn(character.THREAD, character.text('thread'))

    def test_who_reads_along(self):
        others, own = [{'name': 'Kim', 'text': 'It is late again'}], [{'name': 'Sam', 'text': 'And who does it?', 'mine': True}]
        for body, readers in (({'place': {'type': 'dm'}, 'quoted': others}, ''), ({'place': {'type': 'channel'}}, 'channel'), ({'place': {'type': 'channel'}, 'quoted': own}, 'channel'),
                              ({'place': {'type': 'channel'}, 'quoted': others}, 'thread'), ({'place': {'type': 'channel'}, 'quoted': others, 'alone': True}, '')):
            with self.subTest(body=body):
                self.assertEqual(run.readers(body), readers)

    def test_ask_tells_facts_without_it(self):
        class App:
            config = {}

            def search_ask(self, *args, **more):
                self.more = more
                return {'answer': 'Green.', 'sources': []}
        app = App()
        ai_ask.answer(app, 'what color is it?')
        self.assertNotIn('tone', app.more)
        ai_ask.answer(app, 'what color is it?', via=True)
        self.assertNotIn('tone', app.more)  # facts are told as they are in Search
        ai_ask.answer(app, 'no, wrong', before=['what color is it? (you answered: Red.)'], via=True)
        self.assertEqual(app.more['tone'], character.SORRY)

    def test_a_to_dos_chat_has_it_for_the_reply_and_no_other_run_has_it(self):
        job = {'job_id': 'j', 'suggestion_id': 's', 'ahead': False, 'title': 'Call Kim', 'body': 'Call Kim'}
        self.assertIn('How your reply sounds (only the reply: body, title, drafts and steps stay as their own rules say). ' + character.text(), preparation.chat_prompt(job))
        self.assertNotIn(character.OWN, (ROOT / 'PREPARATION.md').read_text(encoding='utf-8'))
        self.assertEqual((ROOT / 'machine/app/preparation.py').read_text(encoding='utf-8').count('character.text('), 1)

    def test_talk_sounds_the_same(self):
        self.assertIn(character.SPOKEN, gpt_live.instructions(None, 'en', 'Monday 10:00', 'Europe/Brussels', ['en']))

    def test_how_the_voice_says_it_waits_for_its_flag(self):
        said = lambda config: gpt_live.session({'talk_gpt_live': {'key_file': 'x'}, **config}, 'en', 'cedar', None, 'Monday 10:00', 'Europe/Brussels', ['en'], [], 'before', 'heard')
        off, on = said({}), said({gpt_live.DELIVERY: True})
        self.assertEqual(said({gpt_live.DELIVERY: False}), off)
        for words in (character.DELIVERY, character.LAUGH):
            self.assertNotIn(words, off['instructions'])
            self.assertEqual(on['instructions'].count(' ' + words), 1)
            on['instructions'] = on['instructions'].replace(' ' + words, '')
        self.assertEqual(on, off)  # nothing else differs, and the model behind the voice never hears of it
        self.assertNotIn(character.DELIVERY, character.text())
        self.assertIn(gpt_live.DELIVERY, workers.LIVE_ENGINE)


class Plain(unittest.TestCase):
    def test_a_small_models_keys_as_plain_lines_never_show(self):
        for reply in ('is: question  \nanswer: You told ChatGPT once.', 'Answer: You told ChatGPT once.', 'You told ChatGPT once.'):
            app = test_owner_tools.App([reply])
            self.assertEqual(owner_tools.ask(app, 'telegram', 'how do you know', app.turn)['answer'], 'You told ChatGPT once.')


if __name__ == '__main__':
    unittest.main()
