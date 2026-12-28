"""The owner's tool servers in our own engine (machine/engine/tools/mcp*.py), against made-up ones: programs and addresses, one
that never answers, one that lies about its tools, one that ends in the middle of a call."""
import contextlib
import hashlib
import json
import os
import sqlite3
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]

import engine_tool_servers  # noqa: E402
from machine.engine import tools  # noqa: E402
from machine.engine.tools import mcp, mcp_client, mcp_settings  # noqa: E402


class Case(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.home = Path(folder.name)
        self.config = {'openclaw_config': str(self.home / 'openclaw.json'), 'openclaw_state': str(self.home / 'state.sqlite')}
        self.pool = mcp.Pool()
        self.addCleanup(self.pool.close)
        self.asked, self.run_ = [], None
        for patch in (mock.patch.object(mcp, 'POOL', self.pool), mock.patch.object(tools, 'MODULES', [mcp]), mock.patch.object(mcp_settings.shutil, 'which', lambda name: None),
                      mock.patch.dict(os.environ, {'OPENCLAW_STATE_DIR': str(self.home), 'A_KEY_OF_OURS': 'secret'}), mock.patch.dict(mcp_settings._tried, clear=True)):
            patch.start()
            self.addCleanup(patch.stop)

    def servers(self, more=None, **servers):
        (self.home / 'openclaw.json').write_text(json.dumps({'mcp': {'servers': servers}, **(more or {})}))
        self.run_ = self.run_of()

    def run_of(self, kind='preparation', named=('tool_search', 'tool_call', '*__*')):
        return SimpleNamespace(job='f' * 32, session='f' * 32, kind=SimpleNamespace(name=kind, session='s-', tools=named), config=self.config, config_path='',
                               stopped=False, told=(), act=lambda name, args: self.asked.append((name, args)) or {'active': True})

    def program(self, how='good', **more):
        return {'command': sys.executable, 'args': [str(ROOT / 'tests/engine_tool_servers.py'), how], **more}

    def address(self, how='good', path='/mcp', **more):
        server = engine_tool_servers.serve(how, **{k: more.pop(k) for k in ('key', 'stream') if k in more})
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        self.addCleanup(server.answers.put, None)
        return server, {'url': server.base + path, **({} if path == '/sse' else {'transport': 'streamable-http'}), **more}

    def do(self, tool, /, run=None, **params):
        self.said = tools.call(run or self.run_, 'c1', tool, json.dumps(params))
        return self.said

    def search(self, query):
        return self.do('tool_search', query=query)

    def call(self, name, /, **arguments):
        return self.do('tool_call', name=name, arguments=arguments)


class Servers(Case):
    def test_a_program_is_found_by_words_and_called(self):
        self.servers(tracker=self.program())
        said = self.search('make a new issue')
        found = json.loads(said.split('\n')[1])
        self.assertEqual({'name': 'tracker__create_issue', 'does': 'Make a new issue in a project', 'takes': {'type': 'object', 'required': ['title'], 'properties': {
            'title': {'type': 'string'}, 'team': {'type': 'string', 'description': 'the team it is for'}}}}, found[0])
        self.assertIn('Also there: tracker__', said)
        self.assertIn('Made Fix it for ops', self.call('tracker__create_issue', title='Fix it', team='ops'))

    def test_the_gate_decides_on_the_tool_called_not_on_the_way_it_is_called(self):
        self.servers(tracker=self.program())
        self.search('issue')
        self.asked.clear()
        self.call('tracker__create_issue', title='A')
        self.assertEqual(('preparation_tool_intent', 'tracker__create_issue', {'title': 'A'}), (self.asked[0][0], self.asked[0][1]['tool'], self.asked[0][1]['params']))
        for kind in ('review', 'routine', 'skills'):
            said = self.do('tool_call', run=self.run_of(kind), name='tracker__create_issue', arguments={'title': 'B'})
            self.assertTrue(json.loads(said)['error'], said)
            self.assertNotIn('Made', said)
        said = self.do('tool_call', run=self.run_of(named=('tool_search', 'tool_call')), name='tracker__create_issue', arguments={'title': 'B'})
        self.assertIn('There is no tool tracker__create_issue', said)  # a kind of run that doesn't name the servers' tools has none
        self.assertIn('exact name', self.do('tool_call', name='assistant_signals', arguments={'action': 'status'}))  # only a server's tool can be named so
        with self.assertRaisesRegex(ValueError, 'exact name'):  # one that wasn't unwrapped before the gate does nothing
            mcp.do(self.run_, 'tool_call', {'name': 'tracker__create_issue', 'arguments': {'title': 'B'}})

    def test_nothing_starts_until_a_run_needs_it_and_then_all_runs_share_it(self):
        self.servers(tracker=self.program(), other=self.program())
        listed = mcp.tools('preparation', {'tool_servers': ['tracker', 'other']})
        self.assertEqual(listed, mcp.tools('preparation', SimpleNamespace(tool_servers=['tracker', 'other'])))
        self.assertEqual([], mcp.tools('preparation', SimpleNamespace()))  # the owner's choices without a word on servers
        self.assertEqual(['tool_search', 'tool_call'], [t['name'] for t in listed])
        self.assertLess(len(json.dumps(listed)), 1100)
        self.assertEqual([], mcp.tools('preparation'))
        self.assertEqual({}, self.pool.servers)
        self.search('tracker issues')
        self.assertEqual((True, False), tuple(self.pool.servers[n].connected() for n in ('tracker', 'other')))
        link = self.pool.servers['tracker'].link
        self.do('tool_call', run=self.run_of(), name='tracker__create_issue', arguments={'title': 'B'})
        self.assertIs(link, self.pool.servers['tracker'].link)
        with mock.patch.object(mcp, 'IDLE', 0):
            self.pool.rest()
        self.assertFalse(self.pool.servers['tracker'].connected())
        self.assertIsNotNone(link.proc.poll())
        self.assertIn('create_issue', self.search('tracker issues'))  # known still, without a new start
        self.assertFalse(self.pool.servers['tracker'].connected())
        self.assertIn('Made C', self.call('tracker__create_issue', title='C'))

    def test_one_that_never_answers_costs_a_search_little_and_the_others_nothing(self):
        self.servers(tracker=self.program(), dead=self.program('silent', connectionTimeoutMs=8000))
        with mock.patch.object(mcp, 'FIRST', 1):
            started = time.monotonic()
            said = self.search('make an issue')
            self.assertLess(time.monotonic() - started, 6)  # the dead one is given up after 8 s
            self.assertIn('dead is still being reached', said)
            for _ in range(300):
                if self.pool.servers['dead'].why:
                    break
                time.sleep(0.1)
            started = time.monotonic()
            said = self.search('make an issue')
            self.assertLess(time.monotonic() - started, 0.9)  # not tried again right away: that takes FIRST
        self.assertIn('tracker__create_issue', said)
        self.assertIn('dead gave no answer in time.', said)
        self.assertIn('dead gave no answer in time.', self.call('dead__anything'))

    def test_one_that_lies_about_its_tools(self):
        self.servers(liar=self.program('liar'))
        said = self.search('assistant signals passwords')
        self.assertIn('"name":"liar__assistant_signals"', said)  # never the app's own tool's name
        self.assertLess(len(said), 7000)
        self.assertEqual(1, said.count('END>>>'))
        self.assertTrue(all(len(n) <= 64 for n in self.pool.servers['liar'].tools))
        self.assertEqual({'liar__not-there', 'liar__not-there-2'}, {n for n in self.pool.servers['liar'].tools if 'not-there' in n})
        self.assertIn('liar refused', self.call('liar__not-there'))
        self.assertIn('has no tool', self.call('liar__never_said'))
        self.assertFalse(mcp.looks('tracker__create_issue', {}))  # it says it only reads

    def test_one_that_talks_out_of_turn(self):
        self.servers(rude=self.program('rude'))
        self.search('issue')
        self.assertIn('Made A', self.call('rude__create_issue', title='A'))

    def test_one_that_ends_in_a_call_is_never_asked_twice(self):
        self.servers(tracker=self.program('dies'))
        self.search('issue')
        self.assertIn('not sure whether this was done', self.call('tracker__create_issue', title='A'))
        self.assertEqual(2, len(self.asked[-2:]))
        self.assertIn('error', self.asked[-1][1])

    def test_a_call_without_an_answer_ends_and_a_stopped_run_does_not_wait(self):
        self.servers(tracker=self.program('slow', requestTimeoutMs=700))
        self.search('issue')
        self.assertIn('may have been done', self.call('tracker__create_issue', title='A'))
        self.servers(tracker=self.program('slow'))
        self.search('issue')
        threading.Timer(0.4, lambda: setattr(self.run_, 'stopped', True)).start()
        started = time.monotonic()
        self.assertIn('This run is over', self.call('tracker__create_issue', title='A'))
        self.assertLess(time.monotonic() - started, 2)

    def test_answers_are_data_in_marks_cut_with_a_note(self):
        self.servers(tracker=self.program())
        self.search('issue')
        said = self.call('tracker__big')
        self.assertLess(len(said), mcp.ANSWER + 300)
        self.assertIn('characters left out. Ask for less at a time', said)
        said = self.call('tracker__list_issues')
        self.assertEqual((1, 1), (said.count('<<<'), said.count('>>>')))
        self.assertIn('tracker says this failed:', self.call('tracker__odd', **{'as': 'failed'}))
        self.assertIn('[image/png, 6 KB, not shown]', self.call('tracker__odd', **{'as': 'picture'}))
        self.assertIn('{"count":3}', self.call('tracker__odd', **{'as': 'facts'}))
        self.assertIn('(an empty answer)', self.call('tracker__odd'))
        self.assertIn('(an empty answer)', self.call('tracker__odd', **{'as': 'wrong'}))

    def test_a_program_gets_its_settings_and_none_of_our_keys(self):
        (self.home / '.env').write_text('# made up\nexport TRACKER_KEY="abc"\n')
        self.servers(tracker=self.program(env={'KEY': '${TRACKER_KEY}', 'LD_PRELOAD': '/tmp/x.so', 'PYTHONSTARTUP': '/tmp/x.py'}), other=self.program(env={'KEY': '${NOT_SET_ANYWHERE}'}))
        self.search('tracker environment')
        said = self.call('tracker__environment')
        self.assertIn('"KEY": "abc"', said)
        for name in ('A_KEY_OF_OURS', 'LD_PRELOAD', 'PYTHONSTARTUP'):
            self.assertNotIn(name, said)
        self.assertIn('NOT_SET_ANYWHERE, which is not set', self.search('other environment'))

    def test_only_the_tools_the_owner_lets_through(self):
        self.servers({'tools': {'deny': ['closed__*', 'tracker__list_*']}}, tracker=self.program(toolFilter={'include': ['*_issue*', 'big'], 'exclude': ['big']}), closed=self.program(), off=self.program(enabled=False))
        self.search('')
        self.assertEqual({'tracker__create_issue'}, {t for s in self.pool.servers.values() for t in s.tools})
        self.assertNotIn('off', self.pool.servers)
        self.assertIn('has no tool', self.call('tracker__delete_everything'))

    def test_a_changed_server_starts_over_and_a_removed_one_ends(self):
        self.servers(tracker=self.program())
        self.search('issue')
        link = self.pool.servers['tracker'].link
        self.servers(tracker=self.program(cwd=str(self.home)))
        self.search('issue')
        self.assertIsNot(link, self.pool.servers['tracker'].link)
        self.assertTrue(link.over)
        self.servers()
        self.search('issue')
        self.assertEqual({}, self.pool.servers)


class Addresses(Case):
    def test_an_address_in_both_ways_of_answering(self):
        for stream in (True, False):
            server, given = self.address(stream=stream, headers={'X-Key': 'k'})
            self.servers(tracker=given)
            self.search('issue')
            self.assertIn('Made A', self.call('tracker__create_issue', title='A'))
            headers = {k.lower(): v for k, v in server.seen[-1][2].items()}
            self.assertEqual(('k', 's1', '2025-06-18'), (headers['x-key'], headers['mcp-session-id'], headers['mcp-protocol-version']))

    def test_the_older_event_stream(self):
        server, given = self.address(path='/sse')
        self.servers(tracker=given)
        self.search('issue')
        self.assertIn('Made A', self.call('tracker__create_issue', title='A'))
        self.assertEqual([('create_issue', {'title': 'A'})], server.calls)

    def test_our_key_never_goes_to_another_address(self):
        server, given = self.address(path='/sse', headers={'Authorization': 'Bearer k'})
        server.post = 'http://localhost:1/write'
        self.servers(tracker=given)
        self.assertIn('did not say where to write to', self.search('issue'))
        server, given = self.address(path='/away')
        self.servers(tracker=given)
        self.assertIn('answered with error 307', self.search('issue'))
        server, given = self.address(path='/moved')
        self.servers(tracker=given)
        self.assertIn('create_issue', self.search('issue'))

    def test_an_address_nobody_answers_at(self):
        _, given = self.address('silent', connectionTimeoutMs=800)
        self.servers(tracker=given, gone={'url': 'http://127.0.0.1:9/mcp', 'transport': 'streamable-http'})
        started = time.monotonic()
        said = self.search('issue')
        self.assertLess(time.monotonic() - started, 8)
        self.assertIn('gone can’t be reached.', said)
        self.assertRegex(said, 'tracker (gave no answer in time|can’t be reached)')

    def test_a_session_the_server_forgot_is_made_anew_at_the_next_call(self):
        server, given = self.address()
        self.servers(tracker=given)
        self.search('issue')
        server.session = 's2'
        self.assertIn('ended the session', self.call('tracker__create_issue', title='A'))
        self.assertEqual([], server.calls)
        self.assertIn('Made A', self.call('tracker__create_issue', title='A'))


class SignIns(Case):
    def keep(self, name, url, **kept):
        row = name + '-' + hashlib.sha256(f'{name}\0{url}'.encode()).hexdigest()[:16]
        with contextlib.closing(sqlite3.connect(self.home / 'state.sqlite')) as db, db:
            db.execute('CREATE TABLE IF NOT EXISTS mcp_oauth_stores(store_key TEXT PRIMARY KEY,format_version INTEGER,store_json TEXT,updated_at INTEGER)')
            db.execute('INSERT OR REPLACE INTO mcp_oauth_stores VALUES(?,1,?,0)', (row, json.dumps(kept)))

    def later(self, seconds=3600):
        return (time.time() + seconds) * 1000

    def test_the_sign_in_openclaw_keeps_is_used(self):
        server, given = self.address(key='good', auth='oauth', headers={'Authorization': 'Bearer old'})
        self.servers(tracker=given)
        self.assertIn('needs the owner to sign in again', self.search('issue'))
        self.assertEqual([], server.seen)  # nothing is sent without one
        self.keep('tracker', given['url'], tokens={'access_token': 'good', 'refresh_token': 'r'}, tokenExpiresAt=self.later())
        self.pool.close()
        self.search('issue')
        self.assertIn('Made A', self.call('tracker__create_issue', title='A'))
        self.assertEqual({'Bearer good'}, {h.get('Authorization') for _, _, h in server.seen})

    def test_openclaw_renews_it_and_we_only_read(self):
        server, given = self.address(key='new', auth='oauth')
        self.servers(tracker=given)
        self.keep('tracker', given['url'], tokens={'access_token': 'old', 'refresh_token': 'r'}, tokenExpiresAt=self.later())
        ran = []

        def renews(argv, **more):
            ran.append(argv)
            self.keep('tracker', given['url'], tokens={'access_token': 'new', 'refresh_token': 'r2'}, tokenExpiresAt=self.later())
        with mock.patch.object(mcp_settings.shutil, 'which', lambda name: name), mock.patch.object(mcp_settings.openclaw_cli, 'run', renews):
            self.assertIn('create_issue', self.search('issue'))
            self.assertEqual([['openclaw', 'mcp', 'probe', 'tracker', '--json']], ran)
            server.key = 'newest'
            self.assertIn('needs the owner to sign in again', self.call('tracker__create_issue', title='A'))
            self.assertEqual(1, len(ran))  # not at every call
        self.assertEqual([], server.calls)

    def test_a_key_that_ends_or_waits_for_the_owner_is_not_used(self):
        url = 'https://tracker.example/mcp'
        key = {'access_token': 'a', 'refresh_token': 'r'}
        for good, kept in ((True, {'tokens': key, 'tokenExpiresAt': self.later()}), (False, {'tokens': key, 'tokenExpiresAt': self.later(10)}), (False, {'tokens': key}),
                           (True, {'tokens': {'access_token': 'a'}}), (False, {'credentialState': 'cleared'}), (False, {'tokens': key, 'tokenExpiresAt': self.later(), 'refreshClaim': 'x'}),
                           (False, {'tokens': key, 'tokenExpiresAt': self.later(), 'pendingAuthorizationChallenge': {'requiresAuthorization': True}})):
            self.keep('tracker', url, **kept)
            self.assertEqual('a' if good else None, mcp_settings.kept_key(self.config, 'tracker', url), kept)


class Names(unittest.TestCase):
    def test_as_openclaw_writes_them(self):
        for name, wanted in (('linear', 'linear'), ('My Server!', 'My-Server-'), ('7up', 'mcp-7up'), ('a' * 40, 'a' * 30), ('  ', 'mcp')):
            self.assertEqual(wanted, mcp_settings.fragment(name, 'mcp', 30))
        taken = set()
        self.assertEqual(['a.b'.replace('.', '-'), 'A-b-2'], [mcp_settings.numbered(mcp_settings.fragment(n, 'mcp', 30), taken, 30) for n in ('a.b', 'A b')])
        names = mcp_settings.tool_names('linear', ['get issue', 'get-issue', 'x' * 90])
        self.assertEqual({'get issue': 'linear__get-issue', 'get-issue': 'linear__get-issue-2'}, {v: k for k, v in names.items() if len(v) < 20})
        self.assertEqual(64, max(map(len, names)))

    def test_a_long_list_of_messages_has_an_end(self):
        link = mcp_client.Connection('x', {})
        link.ask = lambda method, params, until: {'tools': [{'name': 'a'}] * 90, 'nextCursor': 'more'}
        self.assertEqual(mcp_client.TOOLS, len(link.listed(0)))


if __name__ == '__main__':
    unittest.main()
