"""Synthetic rollouts only. The collector never points at the test runner's home."""
import datetime as dt
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from ai_app import AiApp
from assistant import Store
import knowledge
from machine.app.review import ReviewApp
from machine.app.search_ask import SearchAskApp
from pinned import pinned
import search_ask
from machine.sources import coding_chat_reader as reader, coding_chats
from machine.store import event_versions
from machine.store.review import review_view
from timeutil import now

SID = '55555555-1111-4222-8333-444444444444'
SID2 = '66666666-1111-4222-8333-444444444444'
NOW = dt.datetime(2026, 12, 8, 12, tzinfo=dt.timezone.utc)
WHEN = NOW - dt.timedelta(hours=1)
OLD = NOW - dt.timedelta(days=8)


def claude(text, role='user', sid=SID, **extra):
    return {'type': role, 'sessionId': sid, 'timestamp': WHEN.isoformat(), 'isSidechain': False,
            'cwd': '/workspace/project-example', 'entrypoint': 'cli', 'userType': 'external',
            'message': {'role': role, 'content': [{'type': 'text', 'text': text}]}, **extra}


def codex(text, type_='user_message'):
    key = 'last_agent_message' if type_ == 'task_complete' else 'message'
    return {'type': 'event_msg', 'timestamp': WHEN.isoformat(), 'payload': {'type': type_, key: text}}


def meta(sid=SID, **extra):
    return {'type': 'session_meta', 'timestamp': WHEN.isoformat(),
            'payload': {'id': sid, 'cwd': '/workspace/project-example', 'timestamp': WHEN.isoformat(),
                        'originator': 'codex_cli_rs', 'source': 'cli', **extra}}


class CodingChats(unittest.TestCase):
    def setUp(self):
        self.enterContext(pinned(NOW))
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.claude = self.root / 'claude'
        self.codex = self.root / 'codex'
        self.config = {'database': str(self.root / 'events.sqlite'), 'coding_chats': {'claude': True, 'codex': True}}
        self.store = Store(self.config['database'])
        self.store.config = self.config

    def path(self, tool, sid=SID):
        path = (self.claude / 'projects' / 'fixture' / (sid + '.jsonl')) if tool == 'claude' else (
            self.codex / 'sessions' / '2026' / '01' / '01' / ('rollout-fixture-' + sid + '.jsonl'))
        path.parent.mkdir(parents=True, exist_ok=True)
        return path

    def write(self, tool, rows, *, sid=SID, append=False, partial=b'', mtime=WHEN):
        path = self.path(tool, sid)
        with path.open('ab' if append else 'wb') as stream:
            stream.writelines(json.dumps(row).encode() + b'\n' for row in rows)
            stream.write(partial)
        os.utime(path, (mtime.timestamp(), mtime.timestamp()))
        return path

    def run_pass(self, tool, current=NOW):
        return coding_chats.local_pass(self.store, self.config, tool, current, claude_dirs=[self.claude], codex_home=self.codex)

    def rows(self, tool):
        return self.store.events(['coding-' + tool])

    def review(self, tool):
        answer = self.store.begin_analysis(['coding-' + tool])
        self.store.finish_analysis(answer['analysis_id'])

    def test_off_by_default_and_strict_boolean(self):
        self.write('claude', [claude('This must stay unread.')])
        for value in (None, True, {}, {'claude': 1}, {'claude': 'true'}, {'claude': False}):
            with self.subTest(value=value), patch.object(reader, 'discover', side_effect=AssertionError('off')):
                self.config['coding_chats'] = value
                self.assertEqual(self.run_pass('claude'), {})
        self.assertEqual(self.rows('claude'), [])

    def test_claude_continue_new_lines_only_and_same_event(self):
        self.write('claude', [claude('Use a shaded panel.'), claude('The panel is ready.', 'assistant')])
        self.assertEqual(self.run_pass('claude'), {'stored': 1})
        row, = self.rows('claude')
        self.review('claude')
        self.write('claude', [claude('Next choose the archive policy.')], append=True)
        with patch.object(reader, '_row', wraps=reader._row) as read:
            self.assertEqual(self.run_pass('claude'), {'stored': 1})
            self.assertEqual(read.call_count, 1)
        new, = self.rows('claude')
        self.assertEqual((new['id'], new['version']), (row['id'], 2))
        self.assertEqual(new['title'], 'Use a shaded panel.')
        self.assertIn('shaded panel', new['body'])
        self.assertNotIn('shaded panel', review_view(new)['body'])
        self.assertIn('archive policy', review_view(new)['body'])
        with self.store.connect() as db:
            self.assertIn('shaded panel', event_versions.readings(db, row['id'])[0]['body'])
        self.assertEqual(self.run_pass('claude'), {})
        app = SearchAskApp()
        app.store, app.config = self.store, self.config
        self.config['coding_chats']['claude'] = False  # turning off the reader does not erase already saved notes
        found, = app.search_ask_rows('shaded panel', None)
        source, = search_ask.sources([found])
        self.assertIn('Owner: Use a shaded panel.', source['text'])
        self.assertEqual(source['from'], '')
        self.assertEqual(app.search_ask_rows('shaded panel', 'work'), [])

    def test_continuation_after_the_initial_window_keeps_its_cursor(self):
        self.write('claude', [claude('The first decision was to keep exports.')])
        self.run_pass('claude')
        first, = self.rows('claude')
        self.review('claude')
        later = WHEN + dt.timedelta(days=15)
        self.write('claude', [claude('The export decision still holds.', timestamp=later.isoformat())], append=True, mtime=later)
        with patch.object(reader, '_row', wraps=reader._row) as read:
            self.assertEqual(self.run_pass('claude', NOW + dt.timedelta(days=15)), {'stored': 1})
            self.assertEqual(read.call_count, 1)
        updated, = self.rows('claude')
        self.assertEqual((updated['id'], updated['version']), (first['id'], 2))

    def test_codex_restart_mid_file_and_truncated_tail(self):
        path = self.write('codex', [meta(), codex('Decide on a quiet queue.')], partial=b'{"type":')
        self.assertEqual(self.run_pass('codex'), {'advanced': 1})
        self.assertEqual(self.rows('codex'), [])
        self.store = Store(self.config['database'])
        suffix = json.dumps(codex('The quiet queue is implemented.', 'task_complete')).encode()[8:]
        with path.open('ab') as stream:
            stream.write(suffix + b'\n')
        os.utime(path, (WHEN.timestamp(), WHEN.timestamp()))
        self.assertEqual(self.run_pass('codex'), {'stored': 1})
        row, = self.rows('codex')
        self.assertIn('AI: The quiet queue', row['body'])
        self.assertIn('Owner: Decide on a quiet queue.', row['body'])

    def test_multi_gigabyte_sparse_line_is_bounded_and_can_resume(self):
        path = self.write('codex', [meta(), codex('A kept turn.')])
        with path.open('r+b') as stream:
            stream.seek(0, 2)
            stream.write(b'{"type":"response_item","payload":{"body":"')
            stream.seek(3 * 1024**3)
            stream.write(b'"}}\n')
        os.utime(path, (WHEN.timestamp(), WHEN.timestamp()))
        got = reader.read_file('codex', path, path.stat(), SID, {}, OLD.timestamp(), reader.PASS_BYTES)
        cursor, record, used, error = got
        self.assertIsNone(error)
        self.assertLessEqual(used, reader.FILE_BYTES)
        self.assertFalse(record['complete'])
        self.assertTrue(record['shortened'])
        newer, _, page, error = reader.read_file('codex', path, path.stat(), SID, cursor, OLD.timestamp(), reader.PASS_BYTES)
        self.assertIsNone(error)
        self.assertGreater(newer['pos'], cursor['pos'])
        self.assertLessEqual(page, reader.FILE_BYTES)

    def test_unknown_or_changed_shape_yields_nothing_and_reports_once(self):
        self.write('claude', [claude('Do not keep this.'), {'type': 'surprise', 'secret': 'private-fixture'}])
        self.assertEqual(self.run_pass('claude'), {reader.FORMAT: 1})
        self.assertEqual(self.rows('claude'), [])
        self.assertEqual(self.run_pass('claude'), {})
        self.write('codex', [{'type': 'new_format', 'payload': {'body': 'Do not keep me.'}}])
        self.assertEqual(self.run_pass('codex'), {reader.FORMAT: 1})
        self.assertEqual(self.rows('codex'), [])

    def test_program_subagent_and_machine_paths(self):
        inputs = [
            ('claude', 'program', [claude('script', entrypoint='sdk-cli')]),
            ('claude', 'program', [claude('print mode', entrypoint='headless')]),
            ('claude', 'subagent', [claude('sidechain', isSidechain=True)]),
            ('claude', 'machine_run', [claude('job', cwd='/workspace/agent-jobs/a/work')]),
            ('claude', 'uncertain', [claude('unknown', entrypoint=None)]),
            ('codex', 'program', [meta(source='exec'), codex('script')]),
            ('codex', 'program', [meta(source='vscode', originator='the_machine'), codex('app server')]),
            ('codex', 'subagent', [meta(source={'subagent': 'review'}), codex('sidechain')]),
            ('codex', 'machine_run', [meta(cwd='/workspace/.openclaw/workspace'), codex('review')]),
        ]
        for num, (tool, why, rows) in enumerate(inputs):
            with self.subTest(tool=tool, why=why):
                sid = f'{num:08x}' + SID[8:]
                rows[0].get('payload', rows[0])['id' if tool == 'codex' else 'sessionId'] = sid
                self.write(tool, rows, sid=sid)
                self.assertEqual(self.run_pass(tool), {why: 1})
                self.assertEqual(self.rows(tool), [])

    def test_left_out_old_and_active(self):
        self.config['coding_chats']['leave_out'] = ['folder-example']
        self.write('claude', [claude('omit', cwd='/workspace/folder-example/child')])
        self.write('claude', [claude('old', sid=SID2, timestamp=OLD.isoformat())], sid=SID2, mtime=OLD)
        self.write('codex', [meta(), codex('still active')], mtime=NOW)
        self.assertEqual(self.run_pass('claude'), {'left_out': 1})
        self.assertEqual(self.run_pass('codex'), {})
        self.assertEqual(self.rows('claude') + self.rows('codex'), [])

    def test_redacts_before_storage_and_drops_non_prose(self):
        secret = 'sk-' + 'A' * 30
        password = 'fictional-pass-' + 'B' * 10
        dsn = 'postgresql://sample:' + password + '@db.example/test'
        pem = '-----BEGIN PRIVATE KEY-----\n' + 'C' * 40 + '\n-----END PRIVATE KEY-----'
        fence = chr(96) * 3
        private = f'Decide on a quiet queue.\npassword: {password}\n{dsn}\n{secret}\n{pem}\n{fence}\nfenced secret\n{fence}'
        rows = [claude(private), claude('<system-reminder>local reminder</system-reminder>\nOwner prose.'),
                claude('tool output', toolUseResult={'text': 'bad'})]
        self.write('claude', rows)
        self.assertEqual(self.run_pass('claude'), {'stored': 1})
        row, = self.rows('claude')
        self.assertIn('quiet queue', row['body'])
        self.assertIn('Owner prose', row['body'])
        disk = json.dumps([row, self.store.checkpoint('coding-claude')])
        for omitted in (secret, password, dsn, 'BEGIN PRIVATE KEY', 'fenced secret', 'local reminder', 'tool output'):
            self.assertNotIn(omitted, disk)
        self.assertIn('[redacted:secret]', row['body'])
        view, = self.store.event_views([row['id']])
        self.assertEqual((view['format'], view['app'], view['card']['ref']), ('text', 'Claude Code', 'Claude Code · project-example'))

    def test_ai_promise_is_not_an_owner_promise(self):
        said = 'I will send the approved plan on Friday.'
        fake = 'I will deploy the demo next week.'
        pasted = codex('Do not keep this pasting.')
        pasted['payload']['text_elements'] = [{'byte_range': {'start': 0, 'end': 19}}]
        self.write('codex', [meta(), codex(said), pasted, codex(fake, 'task_complete')])
        self.run_pass('codex')
        row, = self.rows('codex')
        self.assertNotIn('Do not keep this pasting', row['body'])
        args = dict(event_id=row['id'], who='Project reviewer', what='send the approved plan', work=True,
                    direction='mine')
        with self.assertRaisesRegex(ValueError, 'exact quote'):
            self.store.promise({**args, 'owner_quote': fake})
        with self.assertRaisesRegex(ValueError, 'only the owner'):
            self.store.promise({**args, 'owner_quote': said, 'direction': 'theirs'})
        self.assertEqual(self.store.promises(), [])
        self.assertEqual(self.store.promise({**args, 'owner_quote': said})['status'], 'open')
        self.assertEqual(self.store.promises()[0]['area'], 'work')

    def test_completion_requires_owner_confirmation_and_keeps_coding_words_private(self):
        self.store.commit_page('live', {}, [dict(account_id='live', kind='owner.card', source_id='live', title='Deploy demo',
                                                 body='Deploy the demo.', occurred_at=WHEN.isoformat(), metadata={}, deleted=False)])
        live, = self.store.events(['live'])
        card = self.store.suggest('deploy-demo', 'Deploy demo', 'Deploy the demo.', [live['id']])
        self.write('codex', [meta(), codex('I deployed the demo and confirmed it is live.'),
                             codex('I deployed the demo and proved it with a screenshot.', 'task_complete')])
        self.run_pass('codex')
        row, = self.rows('codex')
        review = ReviewApp()
        review.store = self.store
        settings = {'suggestion_id': card['id'], 'event_ids': [row['id']]}
        with self.assertRaisesRegex(ValueError, 'exact quote'):
            review.looks_handled_action('looks_handled', {**settings, 'owner_quote': 'proved it with a screenshot'})
        result = review.looks_handled_action('looks_handled', {**settings, 'owner_quote': 'I deployed the demo and confirmed it is live.'})
        self.assertTrue(result['saved'])
        with self.store.connect() as db:
            hint, = db.execute('SELECT handled_hint FROM suggestions WHERE id=?', (card['id'],)).fetchone()
            self.assertNotIn('confirmed it is live', hint)
            self.assertTrue(knowledge.held_check(db)(row))

    def test_connected_ai_cannot_read_coding_promises_or_cards(self):
        self.write('claude', [claude('I will send the final plan on Friday.')])
        self.run_pass('claude')
        row, = self.rows('claude')
        self.store.promise({'event_id': row['id'], 'direction': 'mine', 'owner_quote': 'I will send the final plan on Friday.',
                            'who': 'Project reviewer', 'what': 'send the final plan', 'work': True})
        ai = AiApp()
        ai.store, ai.config = self.store, self.config
        self.assertFalse(ai.ai_promise_ok(self.store.promises()[0], None))
        self.assertFalse(ai.ai_visible(['coding-claude'], set(), None))
        with self.store.connect() as db:
            self.assertTrue(knowledge.held_check(db)(row))

    def test_daily_budget_and_live_signal_first(self):
        for n in range(coding_chats.DAILY_MAX + 2):
            sid = f'{100+n:08x}' + SID[8:]
            self.write('codex', [meta(sid), codex(f'Choice number {n}')], sid=sid, mtime=WHEN + dt.timedelta(seconds=n))
        self.assertEqual(self.run_pass('codex').get('stored'), coding_chats.DAILY_MAX)
        self.assertEqual(len(self.rows('codex')), coding_chats.DAILY_MAX)
        self.store.commit_page('live', {}, [dict(account_id='live', kind='owner.card', source_id='live', title='Live signal', body='An active item',
                                                 occurred_at=now(), metadata={}, deleted=False)])
        claim = self.store.begin_analysis(['coding-codex', 'live'], 1)
        self.assertEqual([r['account_id'] for r in claim['events']], ['live'])

    def test_wire_rejects_invalid_values_and_replay(self):
        path = self.write('codex', [meta(), codex('One decision.')])
        _, record, _, _ = reader.read_file('codex', path, path.stat(), SID, {}, OLD.timestamp(), reader.PASS_BYTES)
        ship = lambda value: coding_chats.intake(self.store, self.config, json.dumps(value).encode(), NOW)
        for change in ({'version': True}, {'version': 2}, {'position': -1}, {'session_id': '../escape'}, {'tool': ['codex']},
                       {'turns': [[99, WHEN.isoformat(), 'system', 'not a turn']]}, {'last': (NOW + dt.timedelta(days=1)).isoformat()}):
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, '^coding_chat_record$'):
                ship({**record, **change})
        self.assertEqual(ship({**record, 'base_position': 20, 'turns': []}), 'out_of_order')
        self.assertEqual(ship(record), 'stored')
        self.assertEqual(ship(record), 'replay')

    def test_ordinary_erase_removes_the_note_and_its_earlier_readings(self):
        self.write('claude', [claude('The original design decision.')])
        self.run_pass('claude')
        row, = self.rows('claude')
        self.review('claude')
        self.write('claude', [claude('The decision after review.')], append=True)
        self.run_pass('claude')
        with self.store.connect() as db:
            self.store.exclude_sources(db, 'coding-claude', [SID])
            self.assertEqual(event_versions.readings(db, row['id']), [])
        self.assertEqual(self.rows('claude'), [])


if __name__ == '__main__':
    unittest.main()
