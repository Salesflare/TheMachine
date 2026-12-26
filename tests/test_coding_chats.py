"""Synthetic rollouts only. The collector never points at the test runner's home."""
import datetime as dt
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch

from machine.app.ai_access import AiApp
from assistant import Store
from machine.knowledge import core as knowledge
from machine.app.review import ReviewApp
from machine.app.search_ask import SearchAskApp
from pinned import pinned
from machine.search import ask as search_ask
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


def response(*blocks, role='user', **extra):
    return {'type': 'response_item', 'timestamp': WHEN.isoformat(),
            'payload': {'type': 'message', 'role': role,
                        'content': [{'type': 'input_text' if role == 'user' else 'output_text', 'text': text}
                                    for text in blocks], **extra}}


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
            self.assertEqual(self.run_pass('claude', NOW + dt.timedelta(hours=3)), {'stored': 1})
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

    def queued(self, text, when=WHEN, origin='human', mode='prompt', **extra):
        """What the owner types while Claude is working, as Claude Code 2.1.358 writes it."""
        row = claude('', timestamp=when.isoformat())
        row.pop('message')
        return {**row, 'type': 'attachment', 'attachment': {'type': 'queued_command', 'prompt': text, 'commandMode': mode,
                                                            'origin': {'kind': origin}, **extra}}

    def busy(self, start, hours, own=(), size=1500):
        """A conversation that never goes quiet: a tool call and its result every minute, a notification and the AI's
        answer to it every ten, and the owner's own turns ({minute: text}) in between, typed while it works."""
        own = dict(own)
        for minute in range(int(hours * 60)):
            at = (start + dt.timedelta(minutes=minute)).isoformat()
            yield claude('', timestamp=at, toolUseResult={'stdout': 'x' * size},
                         message={'role': 'user', 'content': [{'type': 'tool_result', 'content': 'tool words'}]})
            if minute % 10 == 5:
                yield claude('<task-notification>agent words</task-notification>', timestamp=at, promptSource='system',
                             turnOrigin='task_notification', origin={'kind': 'task-notification'})
                yield self.queued('agent message', dt.datetime.fromisoformat(at), origin='peer')
                yield claude('An answer to an agent.', 'assistant', timestamp=at)
            if minute in own:
                yield self.queued(own[minute], dt.datetime.fromisoformat(at))
                yield claude('Answer to: ' + own[minute], 'assistant', timestamp=at)

    def test_a_conversation_that_is_never_quiet_gives_the_owners_words(self):
        start = NOW - dt.timedelta(days=3)
        first = claude('Start of the made-up project.', timestamp=start.isoformat(), origin={'kind': 'human'}, promptSource='typed')
        own = {m: f'Decision number {m} about the panel.' for m in range(30, 71 * 60, 53)}
        self.write('claude', [first, *self.busy(start, 71, own)], mtime=NOW)
        for hours in (0, 1, 4):  # the last few turns wait three hours after the note before
            self.run_pass('claude', NOW + dt.timedelta(hours=hours))
        rows = self.rows('claude')
        text = ' '.join(r['body'] for r in rows)
        for minute in own:
            self.assertEqual(text.count(f'Owner: Decision number {minute} about'), 1)
        self.assertIn('Start of the made-up project.', text)
        for never in ('agent', 'tool words', 'notification', 'shortened'):
            self.assertNotIn(never, text)
        self.assertEqual({r['source_id'].partition(':')[0] for r in rows}, {SID})
        self.assertGreater(len(rows), 2)
        with self.store.connect() as db:
            states = db.execute("SELECT history,analyzed_version=version,occurred_at<? FROM events", ((NOW - dt.timedelta(days=1)).isoformat(),)).fetchall()
        self.assertTrue(all(tuple(r) in ((1, 1, 1), (0, 0, 0)) for r in states), [tuple(r) for r in states])
        self.assertEqual(self.run_pass('claude', NOW + dt.timedelta(hours=5)), {})
        with self.store.connect() as db:  # the session's id stands for all its notes
            self.store.exclude_sources(db, 'coding-claude', [SID])
        self.assertEqual(self.rows('claude'), [])
        self.write('claude', [self.queued('Not after it was erased.')], append=True, mtime=NOW)
        self.run_pass('claude', NOW + dt.timedelta(hours=9))
        self.assertEqual(self.rows('claude'), [])

    def test_no_turn_is_lost_or_doubled_over_many_notes(self):
        for protect in (False, True):
            self.store = Store(self.root / f'many-{protect}.sqlite', protect=protect)
            self.store.config = self.config
            start = NOW - dt.timedelta(days=40)
            when = [start + dt.timedelta(hours=8 * n) for n in range(100)]
            self.write('claude', [claude(f'Choice {n:03} ' + 'with some words ' * (n % 40), timestamp=at.isoformat()) for n, at in enumerate(when)], mtime=NOW)
            for hours in range(0, 12, 4):
                self.run_pass('claude', NOW + dt.timedelta(hours=hours))
            text = ' '.join(r['body'] for r in self.store.events(['coding-claude'], limit=200))
            self.assertEqual({n: c for n in range(100) if (c := text.count(f'Choice {n:03}')) != 1}, {})
            self.assertNotIn('shortened', text)

    def test_only_a_persons_queued_message_counts(self):
        self.write('claude', [claude('Please begin.'), self.queued('The blue one.'),
                              self.queued([{'type': 'text', 'text': 'With a picture.'}, {'type': 'image', 'source': {'data': 'AAAA'}}]),
                              self.queued('Never from a peer.', origin='peer'), self.queued('Never without origin.', origin=None),
                              self.queued('Never a notification.', mode='task-notification'),
                              self.queued('Never scheduled.', scheduledTaskId='1'), {**self.queued('Never meta.'), 'isMeta': True},
                              {**self.queued('Never of another session.'), 'sessionId': SID2},
                              claude('[Request interrupted by user for tool use]', rowSource='harness'),
                              claude('Never a schedule.', promptSource='system', scheduledTaskId='1', isMeta=True)])
        self.assertEqual(self.run_pass('claude'), {'stored': 1})
        body = self.rows('claude')[0]['body']
        self.assertIn('Owner: The blue one.', body)
        self.assertIn('Owner: With a picture.', body)
        self.assertNotIn('Never', body)
        self.assertNotIn('interrupted', body)

    def test_text_the_program_marks_as_pasted_is_left_out(self):
        pasted = '<pasted_content id="dd84">\nfrom somebody else </pasted_content>\nstill theirs\n</pasted_content id="dd84">'
        self.write('claude', [claude('Before.\n' + pasted + '\nMy own line.'), self.queued(pasted + '\nAlso mine.')])
        self.run_pass('claude')
        body = self.rows('claude')[0]['body']
        for own in ('Before.', 'My own line.', 'Also mine.'):
            self.assertIn(own, body)
        for theirs in ('somebody else', 'still theirs', 'pasted_content'):
            self.assertNotIn(theirs, body)

    def test_a_message_with_a_large_picture_keeps_its_words(self):
        picture = {'type': 'image', 'source': {'type': 'base64', 'data': 'A' * 3 * 1024 * 1024}}
        row = claude('')
        row['message']['content'] = [picture, {'type': 'text', 'text': 'Make this panel wider.'}]
        self.write('claude', [claude('Look at this.'), row,
                              claude('', toolUseResult={'n': 1}, message={'role': 'user', 'content': [{'type': 'tool_result', 'content': 'y' * 400_000}]})])
        self.run_pass('claude')
        self.assertIn('Owner: Make this panel wider.', self.rows('claude')[0]['body'])
        self.assertNotIn('AAAA', self.rows('claude')[0]['body'])

    def test_a_session_file_that_was_written_again_shorter_goes_on(self):
        filler = [claude('x' * 900, toolUseResult={'n': n}) for n in range(3000)]
        path = self.write('claude', [claude('The first decision.'), *filler])
        self.run_pass('claude')
        self.review('claude')
        held = json.loads(json.dumps(self.rows('claude')[0]['metadata']))['coding_position']
        later = NOW + dt.timedelta(hours=1)
        # Claude Code took the tool results out of its own file, and the conversation went on
        self.write('claude', [claude('The first decision.'), *filler[:20], claude('The second decision.', timestamp=later.isoformat())], mtime=later)
        self.assertLess(path.stat().st_size, held)
        self.assertEqual(self.run_pass('claude', later + dt.timedelta(hours=3)), {'rewritten': 1, 'stored': 1})
        self.review('claude')
        row, = self.rows('claude')
        self.assertEqual(row['body'].count('The first decision.'), 1)
        self.assertIn('The second decision.', row['body'])
        self.assertGreater(row['metadata']['coding_position'], held)
        after = later + dt.timedelta(hours=4)
        self.write('claude', [claude('The third decision.', timestamp=after.isoformat())], append=True, mtime=after)
        self.assertEqual(self.run_pass('claude', after + dt.timedelta(hours=3)), {'stored': 1})
        self.assertIn('The third decision.', self.rows('claude')[0]['body'])

    def test_a_session_an_earlier_version_gave_up_on_is_read_again(self):
        path = self.write('claude', [claude('The first decision.')])
        self.run_pass('claude')
        self.review('claude')
        state = self.store.checkpoint('coding-claude')
        state['scan'] = {reader.file_key(path): {'skip': 'rewritten'}}
        self.store.commit_page('coding-claude', state, [], record_sync=False)
        self.write('claude', [claude('The second decision.')], append=True)
        self.assertEqual(self.run_pass('claude', NOW + dt.timedelta(hours=3)), {'stored': 1})
        body = ' '.join(r['body'] for r in self.rows('claude'))
        self.assertEqual((body.count('The first decision.'), body.count('The second decision.')), (1, 1))

    def test_a_long_file_is_read_whole_once_in_pieces(self):
        old = claude('An early decision.', timestamp=OLD.isoformat())
        path = self.write('claude', [old], mtime=NOW)
        with path.open('ab') as stream:
            row = json.dumps(claude('z' * 9000, toolUseResult={'n': 1})).encode() + b'\n'
            for _ in range(80):
                stream.write(row * 110)  # about 80 MiB
        self.write('claude', [claude('A decision of today.')], append=True, mtime=NOW, partial=b'{"type":')
        pages, read = [], reader.read_file

        def observe(*args, **kwargs):
            result = read(*args, **kwargs)
            pages.append(result[2])
            return result

        with patch.object(reader, 'read_file', side_effect=observe), patch.object(reader.time, 'sleep') as rest:
            self.assertEqual(self.run_pass('claude'), {'advanced': 1})
            self.assertLessEqual(sum(pages), reader.PASS_BYTES)
            self.assertTrue(rest.called)
            self.write('claude', [], append=True, mtime=NOW, partial=b'"mode"}\n')
            self.run_pass('claude', NOW + dt.timedelta(minutes=5))
        self.assertLessEqual(max(pages), reader.FILE_BYTES)
        self.assertLess(sum(pages), path.stat().st_size + 3 * reader.LINE_BYTES)
        text = ' '.join(r['body'] for r in self.rows('claude'))
        self.assertIn('An early decision.', text)
        self.assertIn('A decision of today.', text)
        self.assertNotIn('zzz', text)

    def test_a_place_in_a_long_file_is_found_by_time(self):
        self.write('claude', [claude('t' * 2000, timestamp=(NOW - dt.timedelta(minutes=9000 - n)).isoformat()) for n in range(9000)], mtime=NOW)
        path = self.path('claude')
        size, wanted = path.stat().st_size, NOW - dt.timedelta(minutes=3000)
        with path.open('rb') as stream:
            place, used = reader._place(stream, size, wanted.isoformat())
        exact = size * 6000 / 9000
        self.assertLess(place, exact)
        self.assertGreater(place, exact - 3 * reader.PLACE_BYTES)
        self.assertLess(used, reader.PLACE_BYTES)

    def test_more_files_than_places_are_not_read_again_and_again(self):
        with patch.object(coding_chats, 'CURSORS_MAX', 5):
            for n in range(9):
                sid = f'{100+n:08x}' + SID[8:]
                self.write('claude', [claude('A scripted run.', sid=sid, entrypoint='sdk-cli')], sid=sid, mtime=WHEN - dt.timedelta(seconds=n))
            self.assertEqual(self.run_pass('claude'), {'program': 5})
            self.assertEqual(self.run_pass('claude'), {})

    def test_reviews_read_a_little_within_a_daily_budget(self):
        self.assertLessEqual(coding_chats.REVIEW_DAY, 8000)
        words = 'My own choice for this panel is the wide one, because the narrow one hides the title. '
        for n in range(12):
            sid = f'{100+n:08x}' + SID[8:]
            at = WHEN - dt.timedelta(minutes=n)
            self.write('claude', [claude(words * 20, sid=sid, timestamp=at.isoformat()), claude('The answer. ' * 80, 'assistant', sid=sid, timestamp=at.isoformat())],
                       sid=sid, mtime=at)
        self.run_pass('claude')
        self.assertEqual(len(self.rows('claude')), 12)
        self.store.commit_page('live', {}, [], record_sync=False)
        self.assertEqual(self.store.begin_analysis(['coding-claude', 'live'])['events'], [])  # never a review of its own
        total, seen = 0, []
        with patch.object(coding_chats, 'REVIEW_DAY', 2000), self.assertLogs('personal-assistant', 'INFO') as log:
            for n in range(3):
                self.store.commit_page('live', {}, [dict(account_id='live', kind='owner.card', source_id=f'live{n}', title='Live signal', body='An item',
                                                         occurred_at=now(), metadata={}, deleted=False)])
                claim = self.store.begin_analysis(['coding-claude', 'live'])
                notes = [e for e in claim['events'] if e['account_id'] == 'coding-claude']
                seen += notes
                total += sum(len(json.dumps(e)) for e in notes) // 3
                self.store.finish_analysis(claim['analysis_id'], released_ids=[])
        self.assertIn(len(seen), range(2, 5))
        self.assertLessEqual(total, 2000 * 1.15)
        self.assertEqual(sum('purpose=coding_chats' in line for line in log.output), 1)
        for e in seen:
            self.assertLess(len(e['body']), 1500)
            self.assertNotIn('coding_position', json.dumps(e))
            self.assertNotIn('body_clipped', e)

    def test_unknown_rows_and_malformed_json_do_not_hide_known_turns(self):
        self.write('claude', [{'type': 'api-request'}, {'type': 'bridge-session'}], partial=b'not json\n')
        self.write('claude', [{'type': 'atis-latch'}, claude('Keep this conversation.')], append=True)
        self.assertEqual(self.run_pass('claude'), {'malformed': 1, 'stored': 1})
        row, = self.rows('claude')
        self.assertIn('Keep this conversation', row['body'])
        self.assertEqual(self.run_pass('claude'), {})
        self.write('codex', [{'type': 'token_usage_record'}, meta(), codex('Keep this one too.')])
        self.assertEqual(self.run_pass('codex'), {'stored': 1})

    def test_unknown_format_retries_only_after_reader_upgrade(self):
        self.write('codex', [{'type': 'new_format'}])
        self.assertEqual(self.run_pass('codex'), {reader.FORMAT: 1})
        self.assertEqual(self.rows('codex'), [])
        self.write('codex', [meta(), codex('Now recognized.')])
        self.assertEqual(self.run_pass('codex'), {})
        with patch.object(reader, 'READER_VERSION', reader.READER_VERSION + 1):
            self.assertEqual(self.run_pass('codex'), {'stored': 1})
        self.write('claude', [claude('Do not keep this.'), {'type': 'user', 'message': 'changed shape'}])
        self.assertEqual(self.run_pass('claude'), {reader.FORMAT: 1})
        self.assertEqual(self.rows('claude'), [])

    def test_legacy_format_skip_and_saved_event_resume_after_upgrade(self):
        path = self.write('claude', [claude('The earlier choice passed review.')])
        self.assertEqual(self.run_pass('claude'), {'stored': 1})
        self.review('claude')
        key = reader.file_key(path)
        # The old reader stored an unversioned skip and cleared the session checkpoint.
        self.store.commit_page('coding-claude', {'scan': {key: {'skip': reader.FORMAT}}}, [], record_sync=False)
        self.write('claude', [{'type': 'api-request'}, claude('Import just the new decision.')], append=True)
        self.assertEqual(self.run_pass('claude'), {'stored': 1})
        updated, = self.rows('claude')
        self.assertEqual(updated['version'], 2)
        self.assertNotIn('earlier choice', review_view(updated)['body'])
        self.assertIn('just the new decision', review_view(updated)['body'])

    def test_claude_injected_rows_can_precede_provenance_without_blocking_growth(self):
        self.write('claude', [{'type': 'summary', 'summary': 'Do not save a generated title.'},
                              claude('Do not save the notification.', entrypoint='sdk-cli',
                                     origin={'kind': 'task-notification'}, promptSource='system')], mtime=NOW)
        self.assertEqual(self.run_pass('claude'), {'uncertain': 1})
        self.write('claude', [claude('The owner chose blue.', entrypoint='claude-vscode',
                                    origin={'kind': 'human'}, promptSource='typed')], append=True, mtime=NOW)
        self.assertEqual(self.run_pass('claude'), {'stored': 1})
        row, = self.rows('claude')
        self.assertEqual(row['title'], 'The owner chose blue.')
        self.assertNotIn('Do not save', row['body'])

    def test_claude_owner_origin_and_desktop_entrypoint(self):
        rows = [claude('Owner legacy terminal.'), claude('Never copy meta.', isMeta=True),
                claude('Never copy synthetic.', isSynthetic=True),
                claude('Never copy summary.', isCompactSummary=True),
                claude('Never copy missing origin.', promptSource='typed'),
                claude('Never copy system.', origin={'kind': 'human'}, promptSource='system')]
        for kind in (None, 'task-notification', 'peer'):
            rows.append(claude('Never copy automated.', origin={'kind': kind}, promptSource='system'))
        for source in ('typed', 'queued', 'sdk'):
            rows.append(claude('Owner from ' + source + '.', entrypoint='claude-desktop',
                               origin={'kind': 'human'}, promptSource=source))
        self.write('claude', rows)
        self.assertEqual(self.run_pass('claude'), {'stored': 1})
        row, = self.rows('claude')
        self.assertNotIn('Never copy', row['body'])
        for value in ('legacy terminal', 'from typed', 'from queued', 'from sdk'):
            self.assertIn(value, row['body'])

    def test_claude_resumed_session_with_older_rows_and_remote_control_turns(self):
        older = claude('Older rows carry no entry point.', 'assistant')
        for key in ('entrypoint', 'userType'):
            older.pop(key)
        remote = dict(entrypoint='sdk-cli', origin={'kind': 'human'}, promptSource='sdk')
        self.write('claude', [older, claude('Owner from the phone.', **remote),
                              claude('Never copy a scripted prompt.', entrypoint='sdk-cli', promptSource='sdk')], mtime=NOW)
        self.assertEqual(self.run_pass('claude'), {'active': 1, 'advanced': 1})
        self.assertEqual(self.rows('claude'), [])
        self.write('claude', [claude('Owner from the terminal.', origin={'kind': 'human'}, promptSource='queued')],
                   append=True, mtime=NOW)
        self.assertEqual(self.run_pass('claude', NOW + dt.timedelta(hours=1)), {'stored': 1})
        row, = self.rows('claude')
        for value in ('Older rows', 'from the phone', 'from the terminal'):
            self.assertIn(value, row['body'])
        self.assertNotIn('scripted', row['body'])

    def test_claude_program_verdict_waits_for_a_quiet_file(self):
        self.write('claude', [claude('A scripted run.', entrypoint='sdk-cli')], mtime=NOW)
        self.assertEqual(self.run_pass('claude'), {'active': 1, 'advanced': 1})
        self.assertEqual(self.run_pass('claude', NOW + dt.timedelta(hours=1)), {'program': 1})
        self.assertEqual(self.run_pass('claude', NOW + dt.timedelta(hours=2)), {})
        self.assertEqual(self.rows('claude'), [])

    def test_codex_desktop_responses_are_structural_and_only_final_ai_text_survives(self):
        self.write('codex', [meta(originator='Codex Desktop', source='vscode', thread_source='user'),
                             response('<environment_context>Injected A</environment_context>'),
                             response('# AGENTS.md instructions for /fixture\n<INSTRUCTIONS>Injected B</INSTRUCTIONS>'),
                             response('<permissions instructions>Injected C</permissions instructions>'),
                             response('<plugin_instructions>Injected D</plugin_instructions>'),
                             response('<app_context>Injected E</app_context>'),
                             response('Keep the response owner words.', '<attached_file>Injected F</attached_file>'),
                             response('Discard commentary.', role='assistant', phase='commentary'),
                             response('Keep the final answer.', role='assistant', phase='final_answer'),
                             codex('Keep the final answer.', 'task_complete')])
        self.assertEqual(self.run_pass('codex'), {'stored': 1})
        row, = self.rows('codex')
        self.assertEqual(row['body'].count('Owner: Keep the response owner words.'), 1)
        self.assertEqual(row['body'].count('AI: Keep the final answer.'), 1)
        self.assertNotIn('Injected', row['body'])
        self.assertNotIn('commentary', row['body'])

    def test_codex_editor_event_first_also_uses_one_copy(self):
        self.write('codex', [meta(originator='codex_vscode', source='vscode', thread_source='user'),
                             codex('Keep the first copy.'), response('Keep the first copy.')])
        self.assertEqual(self.run_pass('codex'), {'stored': 1})
        row, = self.rows('codex')
        self.assertEqual(row['body'].count('Keep the first copy.'), 1)

    def test_codex_event_wins_when_both_copies_exist_across_passes(self):
        self.store = Store(self.config['database'], protect=True)
        path = self.write('codex', [meta(), response('Keep one copy.')], mtime=NOW,
                          partial=b'{"type":')
        self.assertEqual(self.run_pass('codex'), {'advanced': 1})
        self.assertNotIn('Keep one copy', json.dumps(self.store.checkpoint('coding-codex')))
        event = codex('Keep one copy.')
        hidden = codex('Do not keep pasted text.')
        hidden['payload']['text_elements'] = [{'byte_range': {'start': 0, 'end': 10}}]
        with path.open('ab') as stream:
            stream.write(json.dumps(event).encode()[8:] + b'\n')
        self.write('codex', [response('Do not keep pasted text.'), hidden,
                             response('A separate response-only prompt.')], append=True, mtime=NOW)
        self.assertEqual(self.run_pass('codex'), {'stored': 1})
        row, = self.rows('codex')
        self.assertEqual(row['body'].count('Keep one copy.'), 1)
        self.assertNotIn('pasted text', row['body'])
        self.assertIn('A separate response-only prompt.', row['body'])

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

    def test_sibling_config_folders_and_extra_dirs_without_symlinks_or_subagents(self):
        home = self.root / 'home'
        work = home / '.claude-work'
        (home / '.claude-empty').mkdir(parents=True)  # no projects folder: not Claude Code's
        (home / '.claude-gone' / 'projects').mkdir(parents=True)
        (home / '.claude-link').symlink_to(work, target_is_directory=True)
        (home / '.claude-links').mkdir()
        (home / '.claude-links' / 'projects').symlink_to(work / 'projects', target_is_directory=True)
        extra = self.root / 'elsewhere'
        self.config['coding_chats']['claude_dirs'] = [str(extra), str(work), 5, '']
        session = work / 'projects' / 'fixture' / (SID + '.jsonl')
        session.parent.mkdir(parents=True)
        session.write_text(json.dumps(claude('Keep the sibling config folder.')) + '\n')
        nested = work / 'projects' / 'fixture' / SID / 'subagents' / (SID2 + '.jsonl')
        nested.parent.mkdir(parents=True)
        nested.write_text(json.dumps(claude('A delegated helper run.', sid=SID2)) + '\n')
        for path in (session, nested):
            os.utime(path, (WHEN.timestamp(), WHEN.timestamp()))
        with patch.dict(os.environ, {'CLAUDE_CONFIG_DIR': str(home / '.claude')}):
            dirs = coding_chats.claude_config_dirs(self.config, home)
        self.assertEqual(dirs, [home / '.claude', home / '.claude-gone', work, extra])
        self.assertEqual(coding_chats.local_pass(self.store, self.config, 'claude', NOW, claude_dirs=dirs, codex_home=self.codex),
                         {'stored': 1})
        row, = self.rows('claude')
        self.assertIn('sibling config folder', row['body'])
        self.assertNotIn('delegated helper', row['body'])

    def test_left_out_old_and_active(self):
        self.config['coding_chats']['leave_out'] = ['folder-example']
        self.write('claude', [claude('omit', cwd='/workspace/folder-example/child')])
        self.write('claude', [claude('old', sid=SID2, timestamp=OLD.isoformat())], sid=SID2, mtime=OLD)
        self.write('codex', [meta(), {**codex('still active'), 'timestamp': NOW.isoformat()}], mtime=NOW)
        self.assertEqual(self.run_pass('claude'), {'left_out': 1})
        self.assertEqual(self.run_pass('codex'), {'advanced': 1, 'active': 1})
        self.assertEqual(self.rows('claude') + self.rows('codex'), [])

    def test_pending_checkpoint_is_content_free_with_protection_on_and_off(self):
        for protected, sid in ((False, SID), (True, SID2)):
            with self.subTest(protected=protected):
                db = self.root / f'protected-{protected}.sqlite'
                self.store = Store(db, protect=protected)
                self.claude = self.root / f'claude-{protected}'
                self.assertEqual(self.store.protected, protected)
                self.write('claude', [{'type': 'custom-title', 'customTitle': 'Fixture title'},
                                      claude('Keep this fixture decision.', sid=sid, timestamp=NOW.isoformat())],
                           sid=sid, mtime=NOW)
                self.assertEqual(self.run_pass('claude'), {'advanced': 1, 'active': 1})
                saved = json.dumps(self.store.checkpoint('coding-claude'))
                for value in ('fixture decision', 'Fixture title', 'project-example', '"pending"'):
                    self.assertNotIn(value, saved)
                self.store = Store(db)
                self.run_pass('claude', NOW + dt.timedelta(minutes=31))
                row = next(row for row in self.rows('claude') if row['source_id'] == sid)
                self.assertEqual(row['title'], 'Fixture title')
                self.assertEqual(row['metadata']['project_folder'], 'project-example')
                self.assertIn('fixture decision', row['body'])

    def test_legacy_checkpoint_loses_text_and_rereads_uncommitted_turns(self):
        path = self.write('claude', [claude('Recover this turn from the file.', timestamp=NOW.isoformat())], mtime=NOW)
        pos = path.stat().st_size
        account = 'coding-claude'
        self.store.commit_page(account, {'scan': {reader.file_key(path): {'pos': pos, 'inode': path.stat().st_ino,
                               'inflight': True, 'title': 'Stale title', 'project': 'Stale project',
                               'start': NOW.isoformat(), 'last': NOW.isoformat()}},
                               'sessions': {SID: {'position': pos, 'last': NOW.isoformat(), 'complete': False,
                                                  'pending': '[[0,"old","owner","Stale text"]]'}}}, [], record_sync=False)
        self.run_pass('claude')
        self.assertNotIn('Stale', json.dumps(self.store.checkpoint(account)))
        self.run_pass('claude', NOW + dt.timedelta(minutes=31))
        row, = self.rows('claude')
        self.assertIn('Recover this turn', row['body'])

    def test_erasing_and_clearing_also_block_pending_sessions_after_reenable(self):
        account = 'coding-claude'
        self.write('claude', [claude('An earlier retained note.')])
        self.run_pass('claude')
        later = NOW + dt.timedelta(hours=2)
        self.write('claude', [claude('Uncommitted continuation.', timestamp=later.isoformat())], append=True, mtime=later)
        self.write('claude', [claude('Uncommitted other session.', sid=SID2, timestamp=later.isoformat())], sid=SID2, mtime=later)
        self.run_pass('claude', later)
        with self.store.connect() as db:
            self.assertEqual(self.store.exclude_sources(db, account, [SID]), 1)
            state = self.store.checkpoint(account, db=db)
            self.assertNotIn(SID, state.get('sessions', {}))
            self.assertNotIn(reader.file_key(self.path('claude')), state.get('scan', {}))
        self.run_pass('claude', later + dt.timedelta(minutes=31))
        self.assertNotIn(SID, [r['source_id'] for r in self.rows('claude')])
        self.config['coding_chats']['claude'] = False
        self.assertEqual(self.store.clear_coding_chats(account, later.isoformat()), 1)
        self.assertFalse(self.store.checkpoint(account).get('scan'))
        self.config['coding_chats']['claude'] = True
        after = later + dt.timedelta(hours=4)
        self.write('claude', [claude('Appended after erasure.', timestamp=after.isoformat())], append=True, mtime=after)
        self.write('claude', [claude('Also appended after clearing.', sid=SID2, timestamp=after.isoformat())],
                   sid=SID2, append=True, mtime=after)
        self.run_pass('claude', after + dt.timedelta(hours=1))
        self.assertEqual(self.rows('claude'), [])
        sid3 = '77777777-1111-4222-8333-444444444444'
        self.write('claude', [claude('A new session is eligible.', sid=sid3, timestamp=after.isoformat())], sid=sid3, mtime=after)
        self.run_pass('claude', after + dt.timedelta(hours=1))
        self.assertEqual([r['source_id'] for r in self.rows('claude')], [sid3])

    def test_multiline_credentials_are_removed_before_prose_filter_and_clip(self):
        fixture = ('Keep the password reset workflow and the token counter.\n'
                   'backend_password: |\n    yaml-piece-one\n    yaml-piece-two\n'
                   '{\n  "client_secret":\n    "json-piece-one"\n}\n'
                   'SERVICE_TOKEN=\n  "env-piece-one\nenv-piece-two"\n'
                   '| Account | Password |\n| --- | --- |\n| fixture | table-piece-one |\n'
                   'Credentials:\n  issuer: fixture\n  unclear-piece-one\n'
                   'Keep this closing sentence.')
        self.write('claude', [{'type': 'custom-title', 'customTitle': 'api_key: >\n  title-piece-one\n  title-piece-two'},
                              claude(fixture)])
        self.assertEqual(self.run_pass('claude'), {'stored': 1})
        row, = self.rows('claude')
        self.assertNotIn('-piece-', json.dumps(row))
        self.assertIn('password reset workflow and the token counter', row['body'])
        self.assertIn('Keep this closing sentence.', row['body'])

    def test_pasted_blocks_cannot_corroborate_owner_quotes(self):
        own = 'Please check the rollout for me.'
        quoted = 'I will ship the fixture this Friday.'
        for block in (f'Alex wrote:\n{quoted}', f'From: alex@example.test\nSubject: Rollout\n\n{quoted}',
                      f'[10:42] Alex: {quoted}', f'Alex: {quoted}', f'> {quoted}'):
            with self.subTest(block=block):
                metadata = {'coding_turns': [[1, WHEN.isoformat(), 'owner', f'{own}\n\n{block}']]}
                self.assertTrue(coding_chats.owner_quote(metadata, own))
                self.assertFalse(coding_chats.owner_quote(metadata, quoted))
        msg = response(own, quoted)
        msg['payload']['content'][1]['text_elements'] = [{'byte_range': {'start': 0, 'end': len(quoted)}}]
        self.write('codex', [meta(), msg])
        self.assertEqual(self.run_pass('codex'), {'stored': 1})
        row, = self.rows('codex')
        self.assertTrue(coding_chats.owner_quote(row['metadata'], own))
        self.assertNotIn(quoted, row['body'])
        self.write('claude', [claude(f'{own}\n\n[10:42] Alex:\n{quoted}')])
        self.assertEqual(self.run_pass('claude'), {'stored': 1})
        row, = self.rows('claude')
        self.assertTrue(coding_chats.owner_quote(row['metadata'], own))
        self.assertFalse(coding_chats.owner_quote(row['metadata'], quoted))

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
        self.assertEqual(coding_chats.DAILY_MAX, 12)
        for n in range(14):
            sid = f'{100+n:08x}' + SID[8:]
            moment = WHEN + dt.timedelta(seconds=n)
            self.write('codex', [meta(sid), {**codex(f'Choice number {n}.'), 'timestamp': moment.isoformat()}],
                       sid=sid, mtime=NOW - dt.timedelta(seconds=n))
        self.assertEqual(self.run_pass('codex').get('stored'), coding_chats.DAILY_MAX)
        self.assertEqual(len(self.rows('codex')), coding_chats.DAILY_MAX)
        self.store.commit_page('live', {}, [dict(account_id='live', kind='owner.card', source_id='live', title='Live signal', body='An active item',
                                                 occurred_at=now(), metadata={}, deleted=False)])
        claim = self.store.begin_analysis(['coding-codex', 'live'], 1)
        self.assertEqual([r['account_id'] for r in claim['events']], ['live'])
        self.assertEqual({r['source_id'] for r in self.rows('codex')},
                         {f'{100+n:08x}' + SID[8:] for n in range(2, 14)})
        self.assertEqual(self.run_pass('codex', NOW + dt.timedelta(days=1)).get('stored'), 2)

    def test_active_owner_gets_a_part_after_three_hours_and_session_waits_between_notes(self):
        first = NOW - dt.timedelta(hours=3, minutes=1)
        self.write('claude', [claude('Start the design.', timestamp=first.isoformat()),
                              claude('Keep talking.', timestamp=NOW.isoformat())], mtime=NOW)
        self.assertEqual(self.run_pass('claude'), {'stored': 1})
        self.review('claude')
        later = NOW + dt.timedelta(hours=1)
        self.write('claude', [claude('A new design choice.', timestamp=later.isoformat())], append=True, mtime=later)
        self.assertEqual(self.run_pass('claude', later + dt.timedelta(minutes=31)).get('session_limit'), 1)
        self.assertEqual(self.rows('claude')[0]['version'], 1)
        self.assertEqual(self.run_pass('claude', NOW + dt.timedelta(hours=3)).get('stored'), 1)
        self.assertIn('A new design choice.', self.rows('claude')[0]['body'])

    def test_worker_logs_skip_counts_only_when_they_change(self):
        app = type('CollectorApp', (), {'config': {'coding_chats': {'codex': True}}, 'store': self.store})()
        app.stop = Mock()
        app.stop.is_set.return_value = False
        app.stop.wait.side_effect = [False, False, False, True]
        with patch.object(coding_chats, 'local_pass', side_effect=[
                {'active': 2}, {'active': 2}, {'active': 3}, {}]), patch.object(coding_chats.LOG, 'info') as log:
            coding_chats.collect(app)
        self.assertEqual([call.args[-1] for call in log.call_args_list], [{'active': 2}, {'active': 3}, {}])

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
        self.run_pass('claude', NOW + dt.timedelta(hours=3))
        with self.store.connect() as db:
            self.store.exclude_sources(db, 'coding-claude', [SID])
            self.assertEqual(event_versions.readings(db, row['id']), [])
        self.assertEqual(self.rows('claude'), [])


if __name__ == '__main__':
    unittest.main()
