"""One-shot turns on the owner's ChatGPT plan over The Machine's own sign-in (machine/chatgpt_plan.py), against a made-up
OpenAI: what is sent, who may use it, and what each refusal means. Whatever it doesn't take goes OpenClaw's way."""
import json
import os
import re
import tempfile
import time
import unittest
import urllib.parse
from pathlib import Path
from unittest import mock

import fake_openai
from machine.help import chat as help_chat
import model_fallback
import model_service
from machine import chatgpt_plan, signin_search
from machine.ai import photo_reading
from machine.app import family_questions, one_turn, search_ask
from machine.app.chatgpt_own import ASKED, BACKGROUND, KEPT, MOVED, ChatGPTOwnApp
from machine.credentials import own_chatgpt as own
from machine.engine import own_ai
from machine.owner_error import OwnerError
from machine.prompts.cut import Cut
from machine.models.direct import Down
from test_architecture import MODEL_RUN_SITES, ROOT

CALL, LIST = '/v1/responses', '/v1/models'
# OpenAI's own list of what this route refuses, and what it asks for
REFUSED = {'background', 'conversation', 'max_output_tokens', 'max_tool_calls', 'metadata', 'moderation', 'multi_agent', 'prompt', 'prompt_cache_retention',
           'safety_identifier', 'temperature', 'top_logprobs', 'top_p', 'truncation', 'user', 'previous_response_id', 'tools'}


class Plan(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        base = Path(temp.name)
        (base / 'key').write_bytes(b'k' * 32)
        (base / 'key').chmod(0o600)
        self.settings = {'agents': {'defaults': {'model': {'primary': 'openai/gpt-fake'}, 'thinkingDefault': 'low'}}}
        (base / 'openclaw.json').write_text(json.dumps(self.settings))
        self.openclaw = base / 'openclaw.json'
        self.config = {own.FLAG: True, 'credential_broker_dir': str(base / 'vault'), 'credential_broker_key': str(base / 'key'), 'openclaw_config': str(self.openclaw)}
        self.openai = fake_openai.FakeOpenAI()
        self.addCleanup(self.openai.close)
        patch = mock.patch.object(own, 'send', self.openai.open)
        patch.start()
        self.addCleanup(patch.stop)
        slept = mock.patch.object(chatgpt_plan, 'AGAIN', (0, 0))
        slept.start()
        self.addCleanup(slept.stop)
        own._vaults.clear()
        own._unsaved.clear()
        chatgpt_plan.forget()
        self.sign_in()

    def sign_in(self, background=False):
        attempt = own.Attempt(self.config, background)
        self.openai.browser(attempt.url)
        self.assertEqual(attempt.wait(5), 'signed_in')

    def run_turn(self, asked=True, **kw):
        return chatgpt_plan.run(self.config, 'Hello', asked=asked, **{'timeout': 10, 'purpose': 'one_turn', **kw})

    def down(self, code, **kw):
        with self.assertRaises(Down) as found:
            self.run_turn(**kw)
        self.assertEqual(str(found.exception), code)

    def sent(self, path=CALL):
        return [(body, headers) for where, body, headers in self.openai.calls if where == path]

    def test_the_call_is_what_openai_asks_for(self):
        used, seen = [], []
        self.assertEqual(self.run_turn(usage=used, on_text=seen.append, purpose='one_turn'), 'Ready')
        self.assertEqual((used, seen), ([{'provider': 'openai', 'model': 'gpt-fake', 'input': 9, 'output': 2}], ['Rea', 'Ready']))
        (raw, headers), = self.sent()
        body = json.loads(raw)
        self.assertFalse(REFUSED & set(body))
        self.assertEqual((body['model'], body['store'], body['stream'], body['reasoning']), ('gpt-fake', False, True, {'effort': 'low'}))
        self.assertEqual(body['input'], [{'type': 'message', 'role': 'user', 'content': [{'type': 'input_text', 'text': 'Hello'}]}])
        self.assertNotIn('OpenClaw', body['instructions'])
        self.assertNotIn('oaiapp_1', raw.decode())
        names = {k.lower() for k in headers}
        self.assertFalse({'originator', 'openai-beta', 'session_id', 'chatgpt-account-id'} & names)
        self.assertEqual(headers['User-agent'] if 'User-agent' in headers else headers['User-Agent'], 'the-machine')
        self.assertTrue(headers['Authorization'].startswith('Bearer access-secret-'))
        self.assertEqual({k.lower(): v for k, v in headers.items()}['session-id'], json.loads(raw)['prompt_cache_key'])  # the cache works only with it
        self.run_turn(purpose='one_turn')
        self.assertEqual(len(self.sent(LIST)), 1)  # the model list is kept
        self.assertEqual(json.loads(self.sent()[1][0])['prompt_cache_key'], body['prompt_cache_key'])

    def test_the_machines_own_work_waits_for_its_own_yes(self):
        self.down('no_background', asked=False)
        self.assertEqual(self.sent() + self.sent(LIST), [])
        own.set_background(self.config, True, 'Also by itself.')
        self.assertEqual(self.run_turn(asked=False), 'Ready')

    def test_what_someone_else_starts_never_goes_over_the_plan(self):
        own.set_background(self.config, True, 'Also by itself.')
        before = len(self.openai.calls)
        for purpose in ('family_question', 'made_up_later', None):
            for asked in (True, False):
                self.down('not_own', purpose=purpose, asked=asked)
        self.assertEqual(len(self.openai.calls), before)  # nothing asked, not even the model list
        with mock.patch.object(model_service, 'takes', return_value=False), \
                mock.patch.object(help_chat, 'openclaw_model_run', return_value='by OpenClaw'):
            app = mock.Mock(spec=['config', 'question_model'], config=self.config, question_model=lambda: (None, None))
            self.assertEqual(family_questions.FamilyQuestionsApp.question_turn(app, 'Hello'), 'by OpenClaw')

    def test_every_purpose_is_decided_on(self):
        """A new one-shot turn: put its purpose in chatgpt_plan.OWN only when the owner, or their Machine for them, starts it;
        else here, with the ones another person starts."""
        others = {'family_question'}
        used = {word for rel in (*MODEL_RUN_SITES, 'machine/ai/photo_reading.py') for word in re.findall(r"purpose='([a-z_]+)'", (ROOT / rel).read_text(encoding='utf-8'))}
        used -= {'preparation', 'review', 'routine', 'run', 'todo_chat', 'talk', 'chat', 'ask'}  # memory_use's own column
        self.assertEqual(used | {'help'}, chatgpt_plan.OWN | others)
        self.assertFalse(chatgpt_plan.OWN & others)

    def test_model_service_goes_here_first_and_openclaw_takes_the_rest(self):
        with mock.patch.object(model_service, 'takes', return_value=False), \
                mock.patch.object(help_chat, 'openclaw_model_run', return_value='by OpenClaw') as openclaw:
            self.assertEqual(model_service.run(self.config, 'Hello', purpose='one_turn', asked=True), 'Ready')
            openclaw.assert_not_called()
            self.assertEqual(model_service.run(self.config, 'Hello', purpose='one_turn'), 'by OpenClaw')  # nobody said the owner asked
            for change in ({own.FLAG: False}, {'manage_url': 'https://box.example/_manage', own.HOSTED: False}):
                self.assertEqual(model_service.run({**self.config, **change}, 'Hello', purpose='one_turn', asked=True), 'by OpenClaw')
            for model in ('anthropic/claude-x', 'included/gpt-fake', 'openai-codex/gpt-fake'):
                self.assertEqual(model_service.run(self.config, 'Hello', model, purpose='one_turn', asked=True), 'by OpenClaw')
            self.assertEqual(len(self.sent()), 1)
            own.sign_out(self.config)
            self.assertEqual(model_service.run(self.config, 'Hello', purpose='one_turn', asked=True), 'by OpenClaw')
        self.assertEqual(json.loads(self.openclaw.read_text()), self.settings)

    def test_only_a_model_the_account_lists_and_a_level_it_knows(self):
        self.down('model', model='openai/gpt-other')
        self.down('level', thinking='enormous')
        self.assertEqual(self.sent(), [])
        self.assertEqual(self.run_turn(thinking='off'), 'Ready')
        self.assertEqual(json.loads(self.sent()[0][0])['reasoning'], {'effort': 'none'})

    def body(self):
        return json.loads(self.sent()[-1][0])

    def test_the_highest_levels_are_the_highest_effort_the_model_takes(self):
        for name, effort in (('gpt-6.2-sol', 'max'), ('gpt-6-astra', 'high'), ('gpt-5.5', 'xhigh')):
            chatgpt_plan.forget()
            self.openai.models = [{'slug': name, 'display_name': name, 'visibility': 'list'}]
            for level in ('max', 'ultra'):
                self.assertEqual(self.run_turn(model='openai/' + name, thinking=level), 'Ready')
                self.assertEqual(self.body()['reasoning'], {'effort': effort}, name)

    def test_a_picture_goes_along(self):
        self.assertEqual(self.run_turn(purpose='photo', images=[(b'a photo', 'image/png')]), 'Ready')
        self.assertEqual(self.body()['input'][0]['content'], [{'type': 'input_text', 'text': 'Hello'},
                         {'type': 'input_image', 'image_url': 'data:image/png;base64,YSBwaG90bw=='}])
        self.assertFalse(REFUSED & set(self.body()))
        self.openai.models = [{'slug': 'gpt-6-codex-spark', 'display_name': 'Spark', 'visibility': 'list'}]
        chatgpt_plan.forget()
        self.down('images', model='openai/gpt-6-codex-spark', images=[(b'a photo', 'image/png')])  # reads words only
        self.assertEqual(len(self.sent()), 1)

    def test_a_search_is_one_look_in_openais_index_and_always_looks(self):
        self.assertEqual(self.run_turn(purpose='meeting_prep', search=True), 'Ready')
        body = self.body()
        self.assertEqual(body['tools'], [{'type': 'web_search', 'external_web_access': False, 'search_context_size': 'low'}])
        self.assertEqual(body['tool_choice'], 'required')
        self.assertFalse(REFUSED - {'tools'} & set(body))
        self.run_turn()
        self.assertNotIn('tools', self.body())

    def test_a_refused_picture_search_or_level_leaves_the_plain_turns_alone(self):
        def refuse(raw):
            body = json.loads(raw)
            special = body.get('tools') or len(body['input'][0]['content']) > 1 or body.get('reasoning', {}).get('effort') in ('max', 'xhigh')
            return (400, {'error': {'code': 'unsupported', 'message': 'private words'}}) if special else None
        self.openai.fail[CALL] = refuse
        for more in ({'images': [(b'a photo', 'image/png')]}, {'search': True}, {'thinking': 'max'}):
            with self.subTest(sorted(more)):
                before = len(self.sent())
                with self.assertLogs('personal-assistant', 'DEBUG') as said:
                    self.down('http_400', **more)
                self.assertIn('http_400', '\n'.join(said.output))
                self.assertNotIn('private words', '\n'.join(said.output))
                self.down('resting', **more)
                self.assertEqual(len(self.sent()), before + 1)
                self.assertEqual(self.run_turn(), 'Ready')

    def test_a_used_up_plan_also_stops_a_picture(self):
        self.openai.fail[CALL] = (429, {'error': {'code': chatgpt_plan.LIMIT}})
        with self.assertRaises(help_chat.Unavailable):
            self.run_turn(images=[(b'a photo', 'image/png')])

    def test_a_photo_is_read_on_the_plan_and_never_by_openclaw_when_it_is_refused(self):
        own.set_background(self.config, True, 'Also by itself.')
        path = self.openclaw.with_name('photo.png')
        path.write_bytes(b'\x89PNG\r\n\x1a\nmade up')
        self.openai.stream = [('response.output_text.delta', {'delta': 'Description: A receipt.\nText: Total 7.40'}), self.openai.stream[-1]]
        openclaw = mock.Mock(return_value=mock.Mock(returncode=0, stdout=json.dumps({'ok': True, 'outputs': [{'text': 'Description: By OpenClaw'}]}), stderr=''))
        seen = {}
        self.assertEqual(photo_reading.describe(self.config, path, 'openai/gpt-fake', openclaw, seen), ('A receipt.', 'Total 7.40'))
        self.assertEqual((seen['model'], seen['tokens_in'], openclaw.call_count), ('gpt-fake', 9, 0))
        self.assertEqual(photo_reading.own_models(self.config)[-1], 'openai/gpt-fake')  # known to see, though OpenClaw's settings don't list it
        self.openai.fail[CALL] = (400, {})
        self.assertIsNone(photo_reading.describe(self.config, path, 'openai/gpt-fake', openclaw))
        self.assertEqual(openclaw.call_count, 0)
        own.set_background(self.config, False)
        chatgpt_plan.forget()
        calls = len(self.sent())
        self.assertEqual(photo_reading.own_models(self.config), [])
        photo_reading.describe(self.config, path, 'openai/gpt-fake', openclaw)  # no second yes: its own work stays off the plan
        self.assertEqual(len(self.sent()), calls)
        self.openai.fail.clear()  # but the owner waits for this one
        self.assertEqual(photo_reading.said(self.config, path, 'openai/gpt-fake', None, {}, 'What is it?', asked=True), 'Description: A receipt.\nText: Total 7.40')

    def test_a_first_meeting_is_searched_on_the_plan_and_through_the_gateway_when_it_is_refused(self):
        own.set_background(self.config, True, 'Also by itself.')
        config = {**self.config, 'database': str(self.openclaw.with_name('events.sqlite'))}
        page = {'title': 'Team', 'url': 'https://globex.example/team', 'text': 'Sam Rivera runs operations at Globex Labs.', 'published': ''}
        ask = {'about': 'person', 'name': 'Sam Rivera', 'organization': 'Globex Labs', 'domain': 'globex.example', 'query': '"Sam Rivera" "Globex Labs"'}
        self.openai.stream = [('response.output_text.delta', {'delta': json.dumps({'results': [page]})}), self.openai.stream[-1]]
        gateway = mock.Mock(return_value=mock.Mock(returncode=0, stdout=json.dumps({'ok': True, 'text': json.dumps({'results': [{**page, 'title': 'Gateway'}]})})))
        self.addCleanup(signin_search._tried.clear)
        signin_search._tried.clear()
        with mock.patch.object(signin_search, 'provider_set_up', return_value=False):
            self.assertEqual([r['title'] for r in signin_search.search(config, ask, run=gateway)], ['Team'])
            self.assertEqual((gateway.call_count, self.body()['reasoning']), (0, {'effort': 'low'}))
            signin_search._tried.clear()
            self.assertIsNone(signin_search.search(config, {**ask, 'lookups': False}, run=gateway))
            self.openai.fail[CALL] = (403, {})
            signin_search._tried.clear()
            self.assertEqual([r['title'] for r in signin_search.search(config, ask, run=gateway)], ['Gateway'])
        self.assertEqual((gateway.call_count, len(self.sent())), (1, 2))

    def free_plan(self, *has, status=404, said=None):
        """OpenAI lists all three and answers only on `has`, as the free plan does (live, 2026-12-25)."""
        self.openai.models = [{'slug': name} for name in ('gpt-6.2-sol', 'gpt-6.1-sol', 'gpt-6-luna')]
        gone = said or {'error': {'code': 'model_not_found', 'message': 'The model `x` does not exist or you do not have access to it.'}}
        self.openai.fail[CALL] = lambda raw: None if json.loads(raw)['model'] in has else (status, gone)

    def asked_of(self):
        return [json.loads(raw)['model'] for raw, _ in self.sent()]

    def test_a_prompt_that_says_what_stays_the_same_goes_as_two_messages(self):
        def sent(ask):
            self.openai.calls.clear()
            self.assertEqual(chatgpt_plan.run(self.config, ask, timeout=10, purpose='batch_review', asked=True), 'Ready')
            (raw, _), = self.sent()
            self.assertNotIn(b'prompt_cache_options', raw)  # the plan refuses a call with either
            self.assertNotIn(b'prompt_cache_breakpoint', raw)
            return [(m['role'], [part['text'] for part in m['content']]) for m in json.loads(raw)['input']]
        cut = Cut('The rules. ', 'A mail. Again.')
        self.assertEqual(sent(cut), [('user', ['The rules. A mail. Again.'])])  # off by default
        self.config['prompt_cut'] = True
        self.assertEqual(sent(cut), [('user', ['The rules. ']), ('user', ['A mail. Again.'])])  # never a developer's: other people's words are in both
        self.assertEqual(sent('Any other prompt.'), [('user', ['Any other prompt.'])])
        body = chatgpt_plan.request(self.config, cut, None, 'low', 'batch_review', 'c', images=[(b'x', 'image/png')])
        self.assertEqual([[part['type'] for part in m['content']] for m in body['input']], [['input_text'], ['input_text', 'input_image']])

    def test_a_refusal_says_which_field_it_was_and_quotes_nothing(self):
        said = {'code': 'invalid_parameter', 'param': 'prompt_cache_options', 'message': "prompt_cache_options is not supported on this model: 'Dear Kim' for org-a1b2c3"}
        self.openai.fail[CALL] = (400, {'error': said})
        with self.assertLogs('personal-assistant', 'WARNING') as log, self.assertRaises(Down):
            chatgpt_plan.run(self.config, 'A mail.', timeout=10, purpose='batch_review', asked=True)
        line, = log.output
        self.assertIn('purpose=batch_review status=400 code=invalid_parameter param=prompt_cache_options said=prompt_cache_options is not supported on this model: · · for ·', line)
        self.assertNotIn('Kim', line)

    def test_a_model_the_plan_lacks_goes_on_with_the_next_it_has_where_no_openclaw_can(self):
        self.config['openclaw_off'] = 'never'
        self.free_plan('gpt-6-luna')
        used = []
        self.assertEqual(self.run_turn(model='openai/gpt-6.2-sol', usage=used), 'Ready')
        self.assertEqual((self.asked_of(), used[0]['model']), (['gpt-6.2-sol', 'gpt-6.1-sol', 'gpt-6-luna'], 'gpt-6-luna'))
        self.openai.calls.clear()
        self.assertEqual(self.run_turn(model='openai/gpt-6.1-sol'), 'Ready')  # known by now: not asked again
        self.assertEqual(self.asked_of(), ['gpt-6-luna'])
        chatgpt_plan.forget()
        self.free_plan('gpt-6.2-sol', 'gpt-6.1-sol')
        self.openai.calls.clear()
        self.down('model', model='openai/gpt-6-luna')  # never one above what they chose
        self.assertEqual(self.asked_of(), ['gpt-6-luna'])
        for status, said in ((400, None), (404, {}), (400, {'detail': "The 'gpt-6.2-sol' model is not supported here."})):
            with self.subTest(status=status, said=said):
                chatgpt_plan.forget()
                self.free_plan('gpt-6.1-sol', status=status, said=said)
                self.assertEqual(self.run_turn(model='openai/gpt-6.2-sol'), 'Ready')

    def test_only_a_model_that_is_not_there_is_passed_over(self):
        self.config['openclaw_off'] = 'never'
        for status, code in ((429, 'rate_limit_exceeded'), (503, ''), (500, 'model_not_found'), (403, 'forbidden'), (400, 'bad')):
            with self.subTest(status=status):
                chatgpt_plan.forget()
                self.free_plan('gpt-6-luna', status=status, said={'error': {'code': code}})
                self.openai.calls.clear()
                self.down(f'http_{status}', model='openai/gpt-6.2-sol')
                self.assertEqual(set(self.asked_of()), {'gpt-6.2-sol', 'gpt-6.1-sol'} if status >= 500 else {'gpt-6.2-sol'})  # too busy: machine/chatgpt_plan.py WHEN_BUSY
        chatgpt_plan.forget()
        self.free_plan('gpt-6-luna', status=429, said={'error': {'code': chatgpt_plan.LIMIT}})
        with self.assertRaises(help_chat.Unavailable):
            self.run_turn(model='openai/gpt-6.2-sol')

    def test_where_openclaw_is_it_takes_what_the_plan_lacks_and_the_sign_in_does_not_rest(self):
        self.free_plan('gpt-6-luna')
        self.down('model', model='openai/gpt-6.2-sol')
        self.down('model', model='openai/gpt-6.2-sol')
        self.assertEqual(self.asked_of(), ['gpt-6.2-sol'])
        self.assertEqual(self.run_turn(model='openai/gpt-6-luna'), 'Ready')

    def test_the_check_of_a_chosen_model_says_that_the_plan_lacks_it(self):
        """Its words are the ones the hosting service's agent looks for before it moves the main model (NOT_THERE there)."""
        self.config['openclaw_off'] = 'never'
        own.set_background(self.config, True, 'Also by itself.')
        self.free_plan('gpt-6-luna')
        ok, data, _ = model_fallback.turn(self.config, 'openai/gpt-6.2-sol')
        self.assertFalse(ok)
        self.assertIn('model_not_found', data['error']['message'])
        self.assertEqual(self.asked_of(), ['gpt-6.2-sol'])
        self.assertTrue(model_fallback.turn(self.config, 'openai/gpt-6-luna')[0])
        self.free_plan('gpt-6.2-sol')  # a plan that has it since
        self.assertTrue(model_fallback.turn(self.config, 'openai/gpt-6.2-sol')[0])
        self.assertFalse(chatgpt_plan.missing(self.config, 'openai/gpt-6.2-sol'))

    def test_the_first_question_and_each_models_own(self):
        token = own.access(self.config, False)[0]
        ask = lambda name=None: chatgpt_plan.answers_on(token, name)  # noqa: E731
        self.free_plan('gpt-6-luna')
        self.assertEqual((ask(), ask('gpt-6.2-sol'), ask('gpt-6-luna'), ask('gpt-other')), (True, False, True, False))
        self.free_plan('gpt-6.1-sol', status=400)  # without a Luna it asks the next
        self.assertEqual((ask(), ask('gpt-6.2-sol')), (True, False))
        self.free_plan(status=503, said={})
        self.assertEqual((ask(), ask('gpt-6.2-sol')), (None, None))

    def test_a_first_choice_ends_on_a_model_the_plan_has(self):
        """The setup page and Settings of a Machine without OpenClaw."""
        self.config.update(openclaw_off='never', openclaw_config=str(self.openclaw.parent / 'ai/settings.json'))
        names = ['gpt-6.2-sol', 'gpt-6.1-sol', 'gpt-6-luna']
        choose = lambda **more: own_ai.choose(self.config, 'chatgpt', models=lambda *a: names, **more)  # noqa: E731
        self.free_plan('gpt-6-luna')
        self.assertEqual((choose(), own_ai.chosen(self.config)), ('gpt-6-luna', 'openai/gpt-6-luna'))
        with self.assertRaises(own_ai.Refused):  # one they picked themselves: that one or nothing
            choose(model='gpt-6.2-sol')
        self.assertEqual(own_ai.chosen(self.config), 'openai/gpt-6-luna')
        chatgpt_plan.forget()
        self.free_plan('gpt-6-luna', status=503, said={})
        self.openai.calls.clear()
        self.assertRaises(own_ai.Refused, choose)
        self.assertEqual(set(self.asked_of()), {'gpt-6.2-sol'})
        chatgpt_plan.forget()
        self.free_plan(*names)
        self.assertEqual(choose(), 'gpt-6.2-sol')

    def test_a_model_the_plan_lacks_is_that_also_for_a_photo_or_a_search(self):
        """The model is passed over, and photos and searches don't rest: the next model takes them."""
        for more in ({'purpose': 'photo', 'images': [(b'a photo', 'image/png')]}, {'purpose': 'meeting_prep', 'search': True}, {'thinking': 'max'}):
            for status, said in ((404, None), (404, {}), (400, {'detail': "The 'gpt-6.2-sol' model is not supported here."})):
                with self.subTest(sorted(more), status=status):
                    chatgpt_plan.forget()
                    self.config['openclaw_off'] = 'never'
                    self.free_plan('gpt-6-luna', status=status, said=said)
                    self.openai.calls.clear()
                    for _ in range(2):
                        self.assertEqual(self.run_turn(model='openai/gpt-6.2-sol', **more), 'Ready')
                    self.assertEqual(self.asked_of(), ['gpt-6.2-sol', 'gpt-6.1-sol', 'gpt-6-luna', 'gpt-6-luna'])
                    self.config.pop('openclaw_off')  # where OpenClaw is, it takes the turn
                    self.down('model', model='openai/gpt-6.2-sol', **more)

    def test_a_refused_photo_search_or_level_is_not_a_model_the_plan_lacks(self):
        self.config['openclaw_off'] = 'never'
        for more, words in (({'images': [(b'a photo', 'image/png')]}, 'This model is not supported with image input.'),
                            ({'search': True}, 'web_search: this model is not supported.'), ({'search': True}, 'Hosted tool not found.'),
                            ({'thinking': 'max'}, 'This model is not supported with reasoning effort max.')):
            for status in (400, 404):
                with self.subTest(words, status=status):
                    chatgpt_plan.forget()
                    self.openai.models = [{'slug': name} for name in ('gpt-6.2-sol', 'gpt-6.1-sol', 'gpt-6-luna')]
                    self.openai.fail[CALL] = (status, {'error': {'code': 'invalid_request', 'message': words}})
                    self.openai.calls.clear()
                    self.down(f'http_{status}', model='openai/gpt-6.2-sol', **more)
                    self.assertFalse(chatgpt_plan.missing(self.config, 'openai/gpt-6.2-sol'))
                    self.openai.fail.clear()
                    self.down('resting', model='openai/gpt-6.2-sol', **more)
                    self.assertEqual(self.run_turn(model='openai/gpt-6.2-sol'), 'Ready')
                    self.assertEqual(self.asked_of(), ['gpt-6.2-sol'] * 2)  # and never a smaller model
                    self.assertEqual(self.run_turn(model='openai/gpt-6.1-sol', **more), 'Ready')  # another model may take it

    def test_a_token_turned_down_is_renewed_once(self):
        self.openai.good.clear()
        self.assertEqual(self.run_turn(), 'Ready')
        self.openai.fail[CALL] = (401, {'detail': 'no'})
        self.down('http_401')
        self.assertEqual(len(self.sent()), 3)
        self.down('resting')
        self.assertEqual(len(self.sent()), 3)

    def test_a_used_up_plan_stops_there_and_is_never_worked_around(self):
        limit = {'error': {'code': chatgpt_plan.LIMIT}}
        for way in ('status', 'stream'):
            with self.subTest(way):
                chatgpt_plan.forget()
                self.openai.calls.clear()
                self.openai.fail = {CALL: (429, limit)} if way == 'status' else {}
                before, self.openai.stream = self.openai.stream, [('response.failed', {'response': limit})] if way == 'stream' else self.openai.stream
                with mock.patch.object(help_chat, 'openclaw_model_run', side_effect=AssertionError('worked around')):
                    for _ in range(2):
                        with self.assertRaises(help_chat.Unavailable) as found:
                            model_service.run(self.config, 'Hello', purpose='one_turn', asked=True)
                        self.assertEqual(found.exception.reason, 'plan_limit')
                self.assertEqual(len(self.sent()), 1)  # not asked again right away
                self.assertTrue(chatgpt_plan.limited(self.config))
                self.assertIsNone(chatgpt_plan.pause(self.config))  # its own work doesn't run on this plan
                own.set_background(self.config, True, 'Also by itself.')
                self.assertTrue(chatgpt_plan.pause(self.config)['limited'])
                own.set_background(self.config, False)
                self.assertIn('ChatGPT', search_ask.ask_error('planned', found.exception)['message'])
                self.openai.fail, self.openai.stream = {}, before
                with mock.patch.object(chatgpt_plan.time, 'monotonic', return_value=time.monotonic() + chatgpt_plan.LIMIT_REST + 1):
                    self.assertFalse(chatgpt_plan.limited(self.config))

    def test_an_account_that_may_not_is_not_asked_again_until_the_next_sign_in(self):
        self.openai.fail[CALL] = (403, {'error': {'code': chatgpt_plan.NOT_ELIGIBLE}})
        self.down('http_403')
        chatgpt_plan.forget()  # a restart
        self.down('not_eligible')
        self.assertFalse(own.status(self.config)['plan'])
        self.openai.fail.clear()
        self.sign_in()
        self.assertEqual(self.run_turn(), 'Ready')

    def test_a_field_it_does_not_take_is_left_out_from_then_on(self):
        self.openai.fail[CALL] = lambda raw: (400, {'error': {'code': chatgpt_plan.UNSUPPORTED, 'param': 'prompt_cache_key'}}) if b'prompt_cache_key' in raw else None
        self.down('http_400')
        self.assertEqual(self.run_turn(), 'Ready')

    def test_a_passing_failure_rests_and_an_answer_that_began_is_never_asked_again(self):
        self.openai.fail[CALL] = (503, {})
        self.down('http_503')
        self.down('resting')
        chatgpt_plan.forget()
        self.openai.fail = {LIST: (500, {})}
        self.down('http_500')
        chatgpt_plan.forget()
        self.openai.fail = {LIST: (200, {'data': []})}
        self.down('models')
        chatgpt_plan.forget()
        self.openai.fail.clear()
        self.openai.stream = self.openai.stream[:1]  # it breaks off
        with self.assertRaises(help_chat.Unavailable):
            self.run_turn()
        self.openai.stream = [('response.failed', {'response': {'error': {'code': 'server_error'}}})]
        self.down('refused_response.failed')
        chatgpt_plan.forget()
        self.openai.stream = [('response.incomplete', {'response': {}})]  # over before a word of it
        self.down('refused_response.incomplete')
        with mock.patch.object(own, 'send', side_effect=ConnectionRefusedError):
            chatgpt_plan.forget()
            self.down('models')

    def test_a_turn_openai_was_too_busy_for_is_asked_again(self):
        good, busy = self.openai.stream, [('error', {'error': {'type': 'service_unavailable_error', 'code': 'server_is_overloaded'}})]
        streams = []
        real = self.openai.open

        def each(call, timeout=None):
            if call.full_url.endswith(CALL):
                self.openai.stream = streams.pop(0)
            return real(call, timeout=timeout)
        with mock.patch.object(own, 'send', each):
            for more in ({}, {'search': True}):  # a search that found no room doesn't rest for a quarter of an hour either
                streams[:] = [busy, busy, good]
                self.assertEqual(self.run_turn(**more), 'Ready')
            streams[:] = [busy] * 3 + [good]
            self.down('refused_error')
            self.down('resting')
            self.assertEqual(len(streams), 1)
            self.config['openclaw_off'] = 'never'
            self.assertEqual(self.run_turn(), 'Ready')  # they wait for it, and nothing else can answer

    def busy(self, *names):
        """OpenAI has no room for these models, and answers on the others."""
        self.free_plan('gpt-6.2-sol', 'gpt-6.1-sol', 'gpt-6-luna')
        self.openai.fail[CALL] = lambda raw: (503, {}) if json.loads(raw)['model'] in names else None

    def test_a_turn_that_found_no_room_twice_goes_to_the_other_model_that_one_time(self):
        sol, other = 'gpt-6.2-sol', 'gpt-6.1-sol'
        for off, more in ((True, {}), (False, {}), (True, {'search': True})):
            with self.subTest(off=off, **more):
                self.config.update(openclaw_off='never') if off else self.config.pop('openclaw_off', None)
                chatgpt_plan.forget()
                self.busy(sol)
                self.openai.calls.clear()
                used = []
                with self.assertLogs('personal-assistant', 'INFO') as logs:
                    self.assertEqual(self.run_turn(model='openai/' + sol, usage=used, **more), 'Ready')
                self.assertEqual(self.asked_of(), [sol, sol, other])
                self.assertEqual([u['model'] for u in used], [other])
                self.assertIn(f'busy={sol} model={other}', logs.output[-1])
        self.config['openclaw_off'] = 'never'
        for busy, model, purpose, asked in (((sol, other), sol, 'one_turn', [sol, sol, other, other]),  # never further down
                                            ((other,), other, 'one_turn', [other] * 3), (('gpt-6-luna',), 'gpt-6-luna', 'one_turn', ['gpt-6-luna'] * 3),
                                            ((sol,), sol, 'model_check', [sol] * 3)):  # the check says whether the chosen one answers
            with self.subTest(busy=busy, purpose=purpose):
                chatgpt_plan.forget()
                self.busy(*busy)
                self.openai.calls.clear()
                self.down('http_503', model='openai/' + model, purpose=purpose)
                self.assertEqual(self.asked_of(), asked)

    def later(self, seconds):
        """So many seconds pass for the calls after this."""
        self.passed = getattr(self, 'passed', 0) + seconds
        if self.passed == seconds:
            real = time.monotonic
            patch = mock.patch.object(chatgpt_plan.time, 'monotonic', lambda: real() + self.passed)
            patch.start(); self.addCleanup(patch.stop)

    def test_after_two_busy_answers_turns_start_with_the_other_model_until_there_is_room(self):
        sol, other = 'gpt-6.2-sol', 'gpt-6.1-sol'
        self.config['openclaw_off'] = 'never'

        def turn(asked, *busy, **more):
            self.busy(*busy)
            self.openai.calls.clear()
            self.assertEqual(self.run_turn(model='openai/' + sol, **more), 'Ready')
            self.assertEqual(self.asked_of(), asked)
        with self.assertLogs('personal-assistant', 'INFO') as logs:
            turn([sol, sol, other], sol)
            start = len(logs.output)
            for _ in range(3):
                turn([other], sol)  # and no wait
            turn([other, other, sol], other)  # that one has no room either: the chosen one after all
            turn([sol], purpose='model_check')
            self.later(chatgpt_plan.FULL[2] + 1)
            turn([sol, other], sol)  # one turn tries it, once
            turn([other], sol)
            self.assertEqual([x for x in logs.output[start:] if 'room' in x or 'another model' in x], [])
            self.later(chatgpt_plan.FULL[2] + 1)
            turn([sol])
            turn([sol])
        self.assertEqual([x.split(':', 2)[2] for x in logs.output if ' room' in x],
                         [f'chatgpt plan has no room, turns start with another model busy={sol} model={other}', f'chatgpt plan has room again model={sol}'])

    def test_a_busy_answer_now_and_then_keeps_the_chosen_model(self):
        sol, once = 'gpt-6.2-sol', []
        self.config['openclaw_off'] = 'never'
        self.busy()
        self.openai.fail[CALL] = lambda raw: once.pop() if once else None
        for gap in (0, 0, chatgpt_plan.FULL[1] + 1):
            once.append((503, {}))
            self.openai.calls.clear()
            self.later(gap)
            self.assertEqual(self.run_turn(model='openai/' + sol), 'Ready')
            self.assertEqual(self.asked_of(), [sol, sol])  # it answered in between

    def test_while_one_turn_tries_the_chosen_model_the_others_go_on(self):
        chatgpt_plan._state['me'] = {'full': {'gpt-6.2-sol': 0}}
        self.assertEqual([chatgpt_plan.full('me', 'gpt-6.2-sol') for _ in range(3)], ['try', True, True])

    def test_no_other_model_for_a_busy_one_where_the_plan_lacks_either(self):
        sol, other, luna = 'gpt-6.2-sol', 'gpt-6.1-sol', 'gpt-6-luna'
        self.config['openclaw_off'] = 'never'
        gone = (404, {'error': {'code': 'model_not_found', 'message': 'The model `x` does not exist'}})
        for answers, asked in (({sol: gone, other: (503, {})}, [sol, other, other, other]), ({sol: (503, {}), other: gone}, [sol, sol, other])):
            with self.subTest(asked=asked):
                chatgpt_plan.forget()
                self.free_plan(sol, other, luna)
                self.openai.fail[CALL] = lambda raw, answers=answers: answers.get(json.loads(raw)['model'])
                self.openai.calls.clear()
                with self.assertRaises(Down):
                    self.run_turn(model='openai/' + sol)
                self.assertEqual(self.asked_of(), asked)

    def test_no_secret_is_ever_said(self):
        with self.assertLogs(level='DEBUG') as logs:
            self.openai.fail[CALL] = (401, {'error': {'code': 'x', 'message': 'access-secret-1'}})
            self.down('http_401')
            self.down('no_background', asked=False)
        self.assertNotIn('access-secret', ' '.join(logs.output))
        self.assertNotIn('Hello', ' '.join(logs.output))

    def test_the_card_signs_in_changes_the_second_choice_and_signs_out(self):
        own.sign_out(self.config)
        app = ChatGPTOwnApp()
        app.config = self.config
        act = lambda **args: app.chatgpt_own_action('chatgpt_own', args, owner_dashboard=True)  # noqa: E731
        with self.assertRaises(ValueError):
            app.chatgpt_own_action('chatgpt_own', {'do': 'sign_in'})
        first = act(do='sign_in')
        self.assertTrue(first['chatgpt_own']['waiting'])
        answer = act(do='sign_in', background=True)  # pressed again: the earlier page no longer counts
        with self.assertRaises(OSError):
            self.openai.browser(first['url'])
        attempt = app._chatgpt_attempt
        self.openai.browser(answer['url'], None)
        self.assertTrue(attempt.done.wait(5))
        view = app.chatgpt_own_view()
        self.assertEqual([view[k] for k in ('signed_in', 'plan', 'background', 'welcome', 'waiting', 'limited', 'problem')], [True, True, True, True, False, False, None])
        self.assertEqual(own._record(own.vault(self.config))['said'][-1]['words'], MOVED)  # what stood above the button
        self.assertNotIn('secret', json.dumps(view))
        self.assertFalse(act(do='seen')['chatgpt_own']['welcome'])
        self.assertFalse(act(do='background', on=False)['chatgpt_own']['background'])
        self.assertEqual(act(do='sign_out')['confirmed'], True)
        self.assertFalse(app.chatgpt_own_view()['signed_in'])
        with self.assertRaises(ValueError):
            act(do='background', on=True)
        waiting = act(do='sign_in')
        self.assertFalse(act(do='cancel')['chatgpt_own']['waiting'])
        self.assertIsNone(app.chatgpt_own_view()['problem'])
        self.assertIn('auth.openai.com', waiting['url'])
        # from another device: the app or the owner brings the address back, and it is worth something once
        started = act(do='sign_in', away=True)
        self.assertTrue(started['chatgpt_own']['away'])
        asked = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(started['url']).query))
        self.openai.codes['code-9'] = asked
        back = asked['redirect_uri'] + '?' + urllib.parse.urlencode({'code': 'code-9', 'client_id': 'oaiapp_1', 'state': asked['state']})
        for wrong in (None, '', 'x' * 9000, 'https://example.com/?code=code-9&state=x', asked['redirect_uri']):
            with self.assertRaises(OwnerError) as said:
                act(do='answer', address=wrong)
            self.assertNotIn('code-9', str(said.exception))
        with self.assertRaises(ValueError):
            app.chatgpt_own_action('chatgpt_own', {'do': 'answer', 'address': back})
        with self.assertNoLogs(level='WARNING'):
            view = act(do='answer', address=f' {back} ')['chatgpt_own']
        self.assertEqual([view[k] for k in ('signed_in', 'plan', 'waiting', 'away', 'problem')], [True, True, False, False, None])
        with self.assertRaises(OwnerError):
            act(do='answer', address=back)
        act(do='sign_out')
        # nothing of it where it can't be used
        with mock.patch.object(own, 'can_sign_in', return_value=False):
            self.assertIsNone(app.chatgpt_own_view())
        self.openclaw.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': 'anthropic/claude-x'}}}}))
        self.assertIsNone(app.chatgpt_own_view())
        for change in ({own.FLAG: False}, {'manage_url': 'https://box.example/_manage', own.HOSTED: False}):
            app.config = {**self.config, **change}
            self.assertIsNone(app.chatgpt_own_view())
            with self.assertRaises(ValueError):
                act(do='sign_in')

    def test_the_yes_that_is_kept(self):
        """OpenClaw does the work here: one sentence, one yes to both. After ChatGPT ended it the same account's yes, or no, goes on.
        Where OpenClaw does nothing, the second choice is asked on its own."""
        app = ChatGPTOwnApp()
        app.config = self.config

        def signs_in(client_id='oaiapp_1', **args):
            url = app.chatgpt_own_action('chatgpt_own', {'do': 'sign_in', 'background': True, **args}, owner_dashboard=True)['url']
            attempt = app._chatgpt_attempt
            self.openai.browser(url, client_id)
            self.assertTrue(attempt.done.wait(5))
            record = own._record(own.vault(self.config))
            return record['background'], record['said'][-1]['words']

        def ends(**change):
            store = own.vault(self.config)
            own._save(store, {**own._record(store), 'state': 'signed_out', 'last_error': {'code': 'x', 'at': 1}, **change})
        own.sign_out(self.config)
        self.assertEqual(signs_in(), (True, MOVED))
        ends()
        self.assertEqual(signs_in(), (True, KEPT))
        ends(background=False)
        self.assertEqual(signs_in(), (False, KEPT))
        ends()
        self.openai.subject = 'user-2'
        self.assertEqual(signs_in('oaiapp_2', another=True), (True, MOVED))
        own.sign_out(self.config)
        app.config = {**self.config, 'openclaw_off': True}
        self.assertEqual(signs_in('oaiapp_2'), (True, ASKED + ' ' + BACKGROUND))

    def test_the_card_shows_a_save_made_in_the_same_moment_as_the_last_one(self):
        # two saves within milliseconds can get the same file time: here they always do
        path = own.vault(self.config).path
        os.utime(path, ns=(10**18, 10**18))
        self.assertTrue(own.status(self.config)['signed_in'])
        own.sign_out(self.config)
        os.utime(path, ns=(10**18, 10**18))
        self.assertFalse(own.status(self.config)['signed_in'])

    def test_a_pressed_do_it_is_asked_for_and_a_draft_ahead_is_not(self):
        import sqlite3
        db = sqlite3.connect(':memory:')
        self.addCleanup(db.close)
        db.executescript("""CREATE TABLE suggestions(id,early);CREATE TABLE decisions(id,source);INSERT INTO suggestions VALUES('a',0),('b',1);
            INSERT INTO decisions VALUES('press','dashboard'),('ahead','ahead');""")
        app = mock.Mock()
        app.store.connect.return_value.__enter__ = lambda _: db
        app.store.connect.return_value.__exit__ = lambda *_: None
        for card, decision, asked in (('a', 'press', True), ('b', 'press', False), ('a', 'ahead', False), ('a', None, False)):
            self.assertIs(one_turn.OneTurnApp.owner_pressed(app, {'suggestion_id': card, 'decision_id': decision}), asked)


if __name__ == '__main__':
    unittest.main()
