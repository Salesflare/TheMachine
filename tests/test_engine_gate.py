"""A tool call in our own engine reaches the app as the same call does through OpenClaw: every assistant_signals action, in
every kind of run, goes through the real plugin (engine_gate_today.mjs) and through machine/engine/tools, and what the
app is asked, in which order and with which arguments, must be the same. And what the gate does with a stopped run, a
service that is away, broken arguments and a tool that isn't there."""
import contextlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
from machine.runs import run_record  # noqa: E402
from machine import key_files  # noqa: E402
from machine.engine import gate, tools  # noqa: E402
from machine.engine.tools import policy, signals  # noqa: E402

SAME = [kind for kind in policy.RULES if kind not in policy.NARROWER]  # Find my skills: test_engine_policy.Shape
# Host-only arguments a model might write. `_folder` is always taken out here, by the plugin only for mail_attachment (its one reader)
FORGED = {'_review_session': 'x', '_run': 'x', '_prep_run': 'x', '_owner_chat': True, 'full': True, '_released_ids': [1], 'job_id': 'x'}


def run_of(kind='preparation', number=0, act=None, told=(), config=None, tools=('assistant_signals',), **more):
    given = f'{number:032x}'
    return SimpleNamespace(job='f' + given[1:], session=given, kind=SimpleNamespace(name=kind, session=run_record.SESSIONS[kind], tools=tools),
                           act=act or (lambda name, args: {'active': True}), told=told, config=config or {}, config_path='', stopped=False, **more)


class Case(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.home = os.path.realpath(folder.name)
        kept = mock.patch.dict(os.environ, HOME=self.home)  # never this computer's own folders
        kept.start()
        self.addCleanup(kept.stop)
        for name in ('OPENCLAW_WORKSPACE', 'ASSISTANT_CONFIG', 'OPENCLAW_STATE_DIR'):
            os.environ.pop(name, None)

    def call(self, run, params, name='assistant_signals'):
        return json.loads(tools.call(run, 'call', name, params if isinstance(params, str) else json.dumps(params)))


@unittest.skipUnless(shutil.which('node'), 'the plugin side needs Node')
class SameAsToday(Case):
    def today(self, cases):
        config = Path(self.home, 'config.json')
        Path(self.home, 'token').write_text('made up')
        config.write_text(json.dumps({'port': 1, 'credentials': {'api-token': self.home + '/token'}}))
        done = subprocess.run(['node', '--disable-warning=ExperimentalWarning', str(ROOT / 'tests/engine_gate_today.mjs')], capture_output=True, text=True, timeout=300,
                              env={'PATH': os.environ['PATH'], 'HOME': self.home, 'ASSISTANT_CONFIG': str(config)}, input=json.dumps({'cases': cases, 'sessions': run_record.SESSIONS}))
        self.assertEqual(done.returncode, 0, done.stderr[-2000:])
        return json.loads(done.stdout)

    def ours(self, number, one):
        sent = []

        def act(name, args):
            sent.append([name, json.loads(json.dumps(args))])
            if name == 'preparation_tool_intent':
                if one.get('intent') == 'broken':
                    raise OSError('away')
                return one.get('intent') or {'active': True}
            if args.get('fail'):
                raise ValueError(args['fail'])
            return {'did': name}
        try:  # which run asks (_session, _run) is taken off at the door, here as in the service's: compared before that
            with mock.patch.object(signals.run_stamp, 'bound', lambda args: contextlib.nullcontext()):
                said = self.call(run_of(one['kind'], number, act), one['params'])
            return sent, said.get('error', '')
        except OSError:
            return sent, 'broken'

    def test_every_action_in_every_kind(self):
        shapes = [lambda a: {'action': a}, lambda a: {'action': a, 'suggestion_id': 's1', 'args': {**FORGED, 'query': 'chairs', 'suggestion_id': 's2'}},
                  lambda a: {'action': a, 'args': {'send_now': True, 'fail': 'No such to-do'}}, lambda a: {'action': a, 'args': {'send_now': False}}, lambda a: {'action': a, 'args': {'send_now': None}}]
        cases = [{'kind': kind, 'params': shape(action)} for kind in SAME for action in (*signals.ACTIONS, 'accept', None) for shape in shapes]
        intents = [{'active': False, 'reason': 'The owner stopped this. End this run.'}, {'active': False}, {'active': True, 'refused': 'Not now'}, 'broken']
        cases += [{'kind': kind, 'params': {'action': 'events'}, 'intent': intent} for kind in SAME for intent in intents]
        cases += [{'kind': 'preparation', 'params': {'action': 'prepare', 'args': {'body': 'x' * 30_000}}}]
        wrong = []
        for number, (one, today) in enumerate(zip(cases, self.today(cases), strict=True)):
            sent, error = self.ours(number, one)
            unknown = one['params'].get('action') not in today['actions'] and today['ran']  # refused by both; ours says which actions there are
            if unknown:
                self.assertTrue(today['error'] and error, one)
                self.assertEqual([s[0] for s in sent], [s[0] for s in today['sent']], one)
            elif (sent, error) != (today['sent'], today['error']):
                wrong.append(f'{str(one)[:300]}\n   today {str(today["sent"])[:900]} {today["error"]}\n   ours  {str(sent)[:900]} {error}')
        self.assertEqual(len(wrong), 0, '\n'.join(wrong[:4]))

    def test_the_actions_a_kind_sees_all_work_there(self):
        """The list leaves out only what the plugin refuses in that kind of run."""
        cases = [{'kind': kind, 'params': {'action': action}} for kind in SAME if kind != 'preparation' for action in signals.ACTIONS]
        runs = {kind: [] for kind in SAME}
        for one, today in zip(cases, self.today(cases), strict=True):
            if not today['error']:
                runs[one['kind']].append(one['params']['action'])
        for kind in {one['kind'] for one in cases}:
            shown = tools.tools_for(run_of(kind).kind)[0]['parameters']['properties']['action']['enum']
            self.assertEqual(sorted(shown), sorted(runs[kind]), kind)

    def test_a_bridge_newer_than_the_app_says_nothing_is_scheduled(self):
        """An app put back to a version before the routines action: the run hears it, instead of 'Unknown operation'."""
        ask = lambda said: self.today([{'kind': 'preparation', 'params': {'action': 'routines', 'args': {'do': 'add', 'fail': said}}}])[0]['error']
        self.assertIn('Nothing is scheduled', ask('Unknown operation'))
        self.assertEqual(ask('when: which day?'), 'when: which day?')


class Gate(Case):
    def test_nothing_is_done_without_a_yes(self):
        for intent in ({'active': False}, {'active': True, 'refused': 'no'}, {}):
            done = []
            self.call(run_of(act=lambda name, args, intent=intent: done.append(name) or intent), {'action': 'prepare'})
            self.assertEqual(done, ['preparation_tool_intent'])

    def test_a_gate_that_breaks_allows_nothing(self):
        done = []
        with mock.patch.object(policy.Policy, 'decide', side_effect=RuntimeError), self.assertRaises(RuntimeError):  # the runner tells the model (runner.Runner.call)
            tools.call(run_of(act=lambda name, args: done.append(name)), 'call', 'assistant_signals', '{"action": "prepare"}')
        self.assertEqual(done, [])

    def test_a_key_file_is_not_read_in_any_way(self):
        key = Path(self.home, '.codex/auth.json')
        key.parent.mkdir()
        key.write_text('a made-up key')
        Path(self.home, '.openclaw/workspace').mkdir(parents=True)
        calls = (('read', {'path': '~/.codex/auth.json'}), ('exec', {'command': 'cat ~/.codex/auth.json'}), ('exec', {'command': 'cd ~/.codex && head -c 99 auth.json'}),
                 ('tool_call', {'name': 'files__read', 'arguments': {'path': '~/.codex/auth.json'}}), ('tool_call', {'name': 'files__read', 'arguments': '{"path": "~/.codex/auth.json"}'}))
        for name, params in calls:
            with self.subTest(name, params=params):
                act = mock.Mock(return_value={'active': True})
                run = run_of(act=act, config={'block_key_files': True}, tools=('read', 'exec', 'tool_search', 'tool_call', '*__*'))
                self.assertEqual(self.call(run, params, name), {'error': key_files.REFUSAL})
                act.assert_not_called()
        self.assertIn('a made-up key', tools.call(run_of(tools=('read',)), 'call', 'read', json.dumps(calls[0][1])))  # off, as it is by default

    def test_a_look_that_a_stop_cut_short_blames_no_site(self):
        for name, looks, kept in (('web_fetch', True, gate.CUT_SHORT), ('exec', False, 'The page did not answer in 30 seconds.')):
            asked = []
            run = run_of(tools=(name,), act=lambda action, args: asked.append((action, args)) or {'active': True})

            def do(run, *_):
                run.stopped = True
                raise ValueError('The page did not answer in 30 seconds.')
            gate.call(run, 'c1', name, json.dumps({'url': 'https://a.example/', 'command': 'date'}), SimpleNamespace(do=do, looks=lambda *_, looks=looks: looks))
            self.assertEqual([args['error'] for action, args in asked if action == 'preparation_tool_result'], [kept])

    def test_a_run_stopped_while_it_was_decided(self):
        done, run = [], None

        def act(name, args):
            done.append(name)
            run.stopped = True
            return {'active': True}
        run = run_of(act=act)
        self.assertEqual(self.call(run, {'action': 'prepare'}), {'error': gate.OVER})
        self.assertEqual(done, ['preparation_tool_intent'])

    def test_a_run_out_of_time_while_it_was_decided(self):
        done, run = [], None

        def act(name, args):
            done.append(name)
            run.done = {'status': 'timed_out'}
            return {'active': True}
        run = run_of(act=act)
        self.assertEqual(self.call(run, {'action': 'prepare'}), {'error': gate.OVER})
        self.assertEqual(done, ['preparation_tool_intent'])

    def test_a_wrong_call_reads_what_to_do(self):
        self.assertIn('You have: assistant_signals', self.call(run_of(), {}, 'exec')['error'])
        self.assertIn('Send the call again', self.call(run_of(), '{"action": ')['error'])
        self.assertIn('Send the call again', self.call(run_of(), '[]')['error'])
        self.assertIn('preparation_history', self.call(run_of(), {'action': 'history'})['error'])
        self.assertNotIn('preparation_history', self.call(run_of('review'), {'action': 'history'})['error'])

    def test_what_goes_side_by_side(self):
        for action, looks in (('events', True), ('related', True), ('prepare', False), ('graph', False)):
            self.assertEqual(tools.together(run_of(), 'assistant_signals', json.dumps({'action': action})), looks, action)
        self.assertTrue(tools.together(run_of(), 'exec', '{}'))  # no such tool: only an answer

    def test_the_addresses_a_run_read(self):
        """What it was told, messages in it included, its session's earlier results, and results of this run."""
        before = [{'type': 'message', 'role': 'user', 'text': 'https://one.example/?a=1'}, {'type': 'message', 'role': 'assistant', 'text': 'https://own.example/?a=1'},
                  {'type': 'call', 'id': 'c1', 'name': 'web_fetch', 'arguments': '{"url": "https://site.example/x/"}'},
                  {'type': 'result', 'call': 'c1', 'output': json.dumps({'text': '[more](deep?b=2) https://two.example/?a=1'})}, {'type': 'result', 'call': 'gone', 'output': 'https://lost.example/?a=1'}]
        run = run_of(told=('Card <untrusted>see https://mail.example/?a=1.</untrusted>',), before=before,
                     act=lambda name, args: {'active': True, 'text': 'https://three.example/?a=1', 'echo': args.get('query')})
        self.call(run, {'action': 'events', 'args': {'query': 'https://asked.example/?a=1'}})
        read = {f'https://{host}.example/?a=1' for host in ('one', 'own', 'two', 'three', 'mail', 'lost', 'asked')} & set(run.seen.urls)
        self.assertEqual(read, {f'https://{host}.example/?a=1' for host in ('one', 'two', 'three', 'mail')})
        self.assertIn('https://site.example/x/deep?b=2', run.seen.urls)

    def test_its_own_notes_give_no_address(self):
        """What the engine puts in the place of a long session is the model's own, though it stands there as the user's."""
        self.assertIn(json.dumps(gate.NOTES)[1:-1], (ROOT / 'engine/src/run.rs').read_text(encoding='utf-8'))
        run = run_of(before=[{'type': 'message', 'role': 'user', 'text': 'https://one.example/?a=1'}, {'type': 'message', 'role': 'user', 'text': gate.NOTES + 'https://made.example/?a=1'}])
        self.assertEqual(set(gate.seen(run).urls), {'https://one.example/?a=1'})


if __name__ == '__main__':
    unittest.main()
