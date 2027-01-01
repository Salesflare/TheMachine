"""A start's parts are read side by side, and the slow ones ahead when the owner opens a to-do; a part read ahead is used
only while it is still true (machine/app/prep_context.py)."""
from pathlib import Path
import tempfile
import concurrent.futures
import threading
import time
import unittest
from unittest.mock import patch

from machine.search import embeddings
from machine.learning import memory_use
import machine.main as machine_main
from machine.app import prep_context, start_message
from machine.owner_error import OwnerError
import timeutil


class Context(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': f'm{n}', 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
                                             'title': f'Mail {n}', 'body': 'Body', 'metadata': {}, 'deleted': False} for n in (1, 2)])
        self.sid = self.store.suggest('task', 'Prepare a draft', 'I can draft this.', [1])['id']
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.config, self.app.stop = self.store, {'accounts': []}, threading.Event()
        self.reads = []

        def related(sid):
            self.reads.append(sid)
            memory_use.note('signal', 2, 'line', 'closeness')
            return 'RELATED'
        for name in ('note_lines',):
            patcher = patch.object(machine_main.App, name, lambda *a: '')
            patcher.start(); self.addCleanup(patcher.stop)
        self.app.related_lines = related

    def do(self, sql, *args):
        with self.store.connect() as db:
            db.execute(sql, args)

    def test_parts_that_need_nothing_of_each_other_are_read_at_the_same_time(self):
        both = threading.Barrier(2, timeout=10)  # passes only while two parts are being read
        self.app.related_lines = lambda sid: both.wait() and '' or ''
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        sent = []
        with patch.object(machine_main.App, 'note_lines', lambda *a: both.wait() and '' or ''):
            self.app.preparation_step(lambda r: sent.append(r) or {'status': 'admitted'})
        self.assertFalse(both.broken)
        self.assertEqual(len(sent), 1)

    def test_its_tools_are_asked_beside_the_parts_and_the_language_as_it_is_opened(self):
        both, asked = threading.Barrier(2, timeout=10), threading.Event()
        self.app.related_lines = lambda sid: both.wait() and '' or ''
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        with patch.object(machine_main.App, 'own_tools', lambda *a: both.wait() and None or None), self.assertLogs('personal-assistant', 'INFO') as logs, \
             patch.object(machine_main.App, 'draft_language', lambda *a: time.sleep(0.15)):
            self.app.preparation_step(lambda r: {'status': 'admitted'})
        self.assertFalse(both.broken)
        self.assertIn('language:0.', next(line for line in logs.output if 'preparation start timing' in line))  # not hidden in `before`
        self.app.related_lines = lambda sid: ''
        with patch.object(machine_main.App, 'draft_language', lambda *a: asked.set()):
            self.app.make_ready(self.sid)
            self.assertTrue(asked.wait(10))

    def test_a_slow_search_in_email_files_does_not_hold_the_start(self):
        go, sent = threading.Event(), []
        self.addCleanup(go.set)
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        with patch.object(start_message, 'LATE_WAIT', 0.1), patch('machine.search.attachment_passages.prep_lines', lambda *a: go.wait(30) and 'FILE LINES'):
            self.app.preparation_step(lambda r: sent.append(r) or {'status': 'admitted'})
            self.assertFalse(go.is_set())
        self.assertIn('RELATED', sent[0]['message'])
        self.assertIn(prep_context.FILES_LATE.strip(), sent[0]['message'])
        self.assertNotIn('FILE LINES', sent[0]['message'])

    def test_email_files_found_in_time_are_in_the_start(self):
        sent = []
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        with patch('machine.search.attachment_passages.prep_lines', lambda *a: 'FILE LINES'):
            self.app.preparation_step(lambda r: sent.append(r) or {'status': 'admitted'})
        self.assertIn('FILE LINES', sent[0]['message'])
        self.assertNotIn(prep_context.FILES_LATE.strip(), sent[0]['message'])

    def late_files(self):
        go, sent = threading.Event(), []
        self.addCleanup(go.set)
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        with patch.object(start_message, 'LATE_WAIT', 0.1), patch('machine.search.attachment_passages.prep_lines', lambda *a: go.wait(30) and '\n\nFILE LINES'):
            self.app.preparation_step(lambda r: sent.append(r) or {'status': 'admitted'})
        run = sent[0]['job_id']

        def there():
            go.set()
            self.app._parts_late[run]['parts']['files'].result(20)
        return run, there

    def test_late_email_files_come_once_with_the_runs_next_read(self):
        run, there = self.late_files()
        read = lambda: self.app.action('status', {'suggestion_id': self.sid, '_prep_run': run})
        self.assertNotIn('email_files', read())
        there()
        self.assertEqual(read()['email_files'], 'FILE LINES')
        self.assertNotIn('email_files', read())
        self.assertNotIn(run, self.app._parts_late)

    def test_late_email_files_from_the_side_it_left_are_never_given(self):
        run, there = self.late_files()
        there()
        with patch.object(self.app, 'lookup_area', lambda db, sid: 'elsewhere'):
            self.assertNotIn('email_files', self.app.action('status', {'suggestion_id': self.sid, '_prep_run': run}))
        self.assertNotIn('email_files', self.app.action('status', {'suggestion_id': self.sid, '_prep_run': run}))

    def test_a_turn_without_reads_gives_the_files_a_little_longer(self):
        run, there = self.late_files()
        start = start_message.StartMessage(60000)
        start.add('files_late', prep_context.FILES_LATE, start_message.RELATED)
        with patch.object(prep_context, 'FILES_ONE_TURN', 0.1):
            self.assertFalse(self.app.files_now({'job_id': run}, start))
        self.assertEqual([b[0] for b in start.blocks], ['files_late'])
        there()
        self.assertTrue(self.app.files_now({'job_id': run}, start))
        self.assertEqual([b[0] for b in start.blocks], ['files'])
        self.assertFalse(self.app.files_now({'job_id': run}, start))

    def late_start(self):
        """A press whose related list isn't there in time: (its request, what lets the list come, the wait for it)."""
        go, sent = threading.Event(), []
        self.addCleanup(go.set)
        self.app.related_lines = lambda sid: go.wait(30) and memory_use.note('signal', '2', 'LATE LIST', 'closeness') or 'LATE LIST'
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        with patch.object(start_message, 'LATE_WAIT', 0.1):
            self.app.preparation_step(lambda r: sent.append(r) or {'status': 'admitted'})
        run = sent[0]['job_id']

        def there():
            go.set()
            self.app._parts_late[run]['parts']['related'].result(20)
        return sent[0], run, there

    def test_a_late_related_list_comes_once_with_the_runs_next_read(self):
        request, run, there = self.late_start()
        self.assertIn(prep_context.RELATED_LATE.strip(), request['message'])
        self.assertNotIn('LATE LIST', request['message'])
        read = lambda name='status', **more: self.app.action(name, {'suggestion_id': self.sid, '_prep_run': run, **more})
        self.assertNotIn('possibly_related', read())  # not there yet: that read doesn't wait
        there()
        self.assertEqual(read()['possibly_related'], 'LATE LIST')
        self.assertNotIn('possibly_related', read())
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM memory_use WHERE run_id=? AND kind='signal' AND row_id='2'", (run,)).fetchone()[0], 1)

    def test_a_late_related_list_of_another_run_or_from_the_side_it_left_is_never_given(self):
        _, run, there = self.late_start()
        there()
        self.assertNotIn('possibly_related', self.app.action('status', {'suggestion_id': self.sid, '_prep_run': 'another'}))
        with patch.object(self.app, 'lookup_area', lambda db, sid: 'elsewhere'):
            self.assertNotIn('possibly_related', self.app.action('status', {'suggestion_id': self.sid, '_prep_run': run}))
        self.assertNotIn('possibly_related', self.app.action('status', {'suggestion_id': self.sid, '_prep_run': run}))

    def test_a_turn_without_reads_waits_for_the_list(self):
        _, run, there = self.late_start()
        start = start_message.StartMessage(60000)
        start.add('related_late', prep_context.RELATED_LATE, start_message.RELATED)
        with patch.object(prep_context, 'ONE_TURN_WAIT', 0.1):
            self.assertIs(self.app.related_now({'job_id': run}, start), False)  # the full run goes, and gets it with a read
        there()
        self.assertIs(self.app.related_now({'job_id': run}, start), True)
        self.assertEqual([b[:2] for b in start.blocks], [('related', 'LATE LIST')])
        self.assertIsNone(self.app.related_now({'job_id': run}, start))

    def late_notes(self, notes='NOTE LINES', scope=(['notes'], None, True)):
        go, sent = threading.Event(), []
        self.addCleanup(go.set)
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        for name, value in (('note_lines', lambda *a: go.wait(30) and notes), ('notes_for', lambda *a: ({}, scope, [], 'q')), ('notes_rule', lambda *a, **k: 'SEARCH THEM ONCE')):
            patcher = patch.object(machine_main.App, name, value)
            patcher.start(); self.addCleanup(patcher.stop)
        with patch.object(start_message, 'LATE_WAIT', 0.1):
            self.app.preparation_step(lambda r: sent.append(r) or {'status': 'admitted'})
        run = sent[0]['job_id']

        def there():
            go.set()
            self.app._parts_late[run]['parts']['notes'].result(20)
        return sent[0]['message'], run, there

    def test_late_notes_come_once_with_the_runs_next_read_and_their_rule_is_never_late(self):
        message, run, there = self.late_notes()
        self.assertIn(prep_context.NOTES_LATE.strip() + '\nSEARCH THEM ONCE', message)
        self.assertNotIn('NOTE LINES', message)
        read = lambda: self.app.action('status', {'suggestion_id': self.sid, '_prep_run': run})
        self.assertNotIn('owner_notes', read())
        there()
        self.assertEqual(read()['owner_notes'], 'NOTE LINES')
        self.assertNotIn('owner_notes', read())

    def test_a_turn_without_reads_waits_for_the_notes(self):
        _, run, there = self.late_notes()
        start = start_message.StartMessage(60000)
        start.add('notes_late', prep_context.NOTES_LATE, start_message.RELATED)
        with patch.object(prep_context, 'ONE_TURN_WAIT', 0.1):
            self.assertIs(self.app.related_now({'job_id': run}, start), False)
        there()
        self.assertIs(self.app.related_now({'job_id': run}, start), True)
        self.assertEqual([b[:2] for b in start.blocks], [('notes', 'NOTE LINES')])

    def test_a_late_part_that_had_no_thread_yet_still_comes(self):
        class Start:
            side = None
        self.app.related_lines = lambda sid: 'RELATED'
        self.app._later({'job_id': 'j', 'suggestion_id': self.sid}, Start, 'related', concurrent.futures.Future())
        self.assertEqual(self.app._parts_late['j']['parts']['related'].result(20)[0], 'RELATED')

    def test_rules_and_facts_are_never_late(self):
        self.assertEqual(set(prep_context.LATE), {'related', 'notes', 'files'})

    def test_what_a_start_can_go_without_gets_one_wait_for_all_of_it(self):
        go = threading.Event()
        self.addCleanup(go.set)
        self.app.related_lines = lambda sid: go.wait(30) and ''
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        waited, real = [], start_message.OneWait.result

        def result(wait, part):
            waited.append(wait.left)
            return real(wait, part)
        with patch.object(start_message, 'LATE_WAIT', 0.1), patch.object(start_message.OneWait, 'result', result), \
                patch('machine.search.attachment_passages.prep_lines', lambda *a: go.wait(30) and ''), self.assertLogs('personal-assistant', 'INFO') as logs:
            self.app.preparation_step(lambda r: {'status': 'admitted'})
        self.assertEqual(waited[0], 0.1)
        self.assertLessEqual(waited[1], 0.001, 'the first used it up')
        line = next(line for line in logs.output if 'preparation start timing' in line)
        self.assertRegex(line, r' reads=\S*related:late\S*files:late')

    def test_the_log_says_which_wait_a_part_ran_into(self):
        read = prep_context.Read()
        with patch.object(embeddings, 'PREPARATION_WAIT', 0.2), embeddings.TURNS.turn(True, 1, ['Dinner with Ann']), self.assertLogs('personal-assistant', 'INFO') as logs:
            class Memory:
                def pick(self, block):
                    try:
                        embeddings.embed({'url': 'http://127.0.0.1:9', 'model': 'm'}, ['x'])
                    except embeddings.EmbeddingError:
                        return 'BY WORDS', []
            found = []
            other = threading.Thread(target=lambda: found.append(self.app._read_part(Memory(), 'rules', read)), name='start-part_3')
            other.start(); other.join(20)
        self.assertEqual(found, [('BY WORDS', [])])
        self.assertRegex(read.said(), r'^0\.\d/embedding:0\.\d/busy$')
        line, = [x for x in logs.output if 'embedding wait in vain' in x]
        self.assertRegex(line, r'waited=0\.\ds by=start/start-part behind=search/mainthread running=0\.\ds texts=1 chars=15')
        self.assertNotIn('Ann', ''.join(logs.output))

    def test_a_part_that_fails_leaves_the_others(self):
        self.app.related_lines = lambda sid: 1 / 0
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        sent = []
        with patch.object(machine_main.App, 'note_lines', lambda *a: '\n\nTHE NOTES'):
            self.app.preparation_step(lambda r: sent.append(r) or {'status': 'admitted'})
        self.assertIn('THE NOTES', sent[0]['message'])

    def test_an_opened_to_do_starts_from_what_was_read_ahead(self):
        self.assertTrue(self.app.make_ready(self.sid))
        self.assertFalse(self.app.make_ready(self.sid))  # ready already: not read twice
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        sent = []
        self.app.preparation_step(lambda r: sent.append(r) or {'status': 'admitted'})
        self.assertEqual(self.reads, [self.sid])
        self.assertIn('RELATED', sent[0]['message'])
        with self.store.connect() as db:  # and the log says what the prompt read, as for a part read at the press
            self.assertEqual(db.execute("SELECT count(*) FROM memory_use WHERE kind='signal' AND row_id='2'").fetchone()[0], 1)

    def test_opening_a_to_do_asks_the_programs_a_start_waits_for(self):
        with patch.object(prep_context, 'calendar_prompt') as calendars, patch.object(prep_context, 'doc_write_prompt') as docs, \
                patch.object(self.app, 'servers_ready', side_effect=ValueError) as servers:  # one that fails costs nothing
            self.app.make_ready(self.sid)
            self.app.make_ready(self.sid)  # its parts are ready already: these are asked all the same, and answer from what is kept
        self.assertEqual([m.call_count for m in (calendars, docs, servers)], [2, 2, 2])

    def test_a_part_read_while_the_embedding_server_was_down_is_not_kept(self):
        def by_words(sid):  # as App.related does: the call fails, its words answer
            try:
                embeddings.embed({'url': 'http://127.0.0.1:9', 'model': 'm'}, ['x'], timeout=1)
            except embeddings.EmbeddingError:
                return 'BY WORDS'
        self.app.related_lines = by_words
        with patch.object(embeddings, 'request', side_effect=embeddings.EmbeddingError('unreachable')):
            self.app.make_ready(self.sid)
        parts = self.app.ready_parts(self.sid)
        self.assertNotIn('related', parts)
        self.assertIn('notes', parts)

    def test_what_changed_since_is_read_again(self):
        changes = {'the to-do': ("UPDATE suggestions SET title='Another title'",),
                   'what was learned': ("INSERT INTO facts(text,decision_id,created_at) VALUES('New','d','2026-12-01')",),
                   'a removed fact': ("UPDATE facts SET removed_at='2026-12-02'",)}
        for what, change in changes.items():
            with self.subTest(what):
                self.app.make_ready(self.sid)
                self.assertIn('related', self.app.ready_parts(self.sid))
                self.do(*change)
                self.assertEqual(self.app.ready_parts(self.sid), {})

    def test_the_log_says_why_what_was_read_ahead_is_not_used(self):
        why = lambda: self.app.ready_why(self.sid)  # noqa: E731
        self.assertEqual(why(), 'never')
        self.app.make_ready(self.sid)
        self.assertEqual(why(), 'ahead')
        with patch.object(prep_context, 'READY_SECONDS', -1):
            self.assertEqual(why(), 'old')
        self.do("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('n',?,'other','Shorter','dashboard','2026-12-01')", self.sid)
        self.assertEqual(why(), 'words')
        self.do("INSERT INTO facts(text,decision_id,created_at) VALUES('New','d','2026-12-01')")
        self.assertEqual(why(), 'facts')
        self.do("UPDATE suggestions SET title='Another title'")
        self.assertEqual(why(), 'card')
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        with self.assertLogs('personal-assistant', 'INFO') as logs:
            self.app.preparation_step(lambda r: {'status': 'admitted'})
        self.assertRegex(next(x for x in logs.output if 'preparation start timing' in x), r' reads=\S+ ready=card chars=')

    def test_new_words_of_the_owner_take_only_what_they_help_pick(self):
        self.app.make_ready(self.sid)
        self.do("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('n',?,'other','Shorter','dashboard','2026-12-01')", self.sid)
        self.assertEqual(set(self.app.ready_parts(self.sid)), set(prep_context.READY) - {'rules', 'facts', 'retained'})
        self.app.make_ready(self.sid)
        self.assertEqual(set(self.app.ready_parts(self.sid)), set(prep_context.READY))

    def noted(self, server):
        """The rules at a press after new words of the owner, with this embedding server; and how long it waited at most."""
        for n in range(40):
            self.do("INSERT INTO facts(text,decision_id,created_at,kind) VALUES(?,?,?,'draft')", f'Rule {n}: ' + 'x' * 120, f'd{n}', timeutil.now())
        waits = []

        def ranked(asked, facts, settings, **k):
            waits.append(getattr(embeddings.LANE, 'preparation', None))  # none while it is read ahead
            return server(asked, facts)
        with patch.object(embeddings, 'settings', lambda config: {'url': 'http://127.0.0.1:9', 'model': 'm'}), patch.object(self.store, 'facts_ranked', ranked):
            self.app.make_ready(self.sid)
            self.do("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('n',?,'other','Say it shorter','dashboard','2026-12-01')", self.sid)
            waits.clear()
            message = self.press()
        return message, waits

    def test_rules_read_ahead_go_first_when_the_embedding_server_is_slow_after_new_words(self):
        calls = []

        def slow_later(asked, facts):
            if 'shorter' in asked:
                embeddings.LANE.failures.append('timeout')
                raise embeddings.EmbeddingError('timeout')
            calls.append(asked)
            return [(0.9 if f['text'].startswith(('Rule 3:', 'Rule 17:')) else 0.0, f) for f in facts]
        message, waits = self.noted(slow_later)
        self.assertTrue(calls)
        first = [line for line in message.splitlines() if 'Rule ' in line]
        self.assertEqual({w for line in first[:2] for w in ('Rule 3:', 'Rule 17:') if w in line}, {'Rule 3:', 'Rule 17:'}, first[:3])
        self.assertGreater(len(first), 2)  # and those that count most after them
        self.assertTrue(waits and max(waits) <= prep_context.NOTED_WAIT, waits)

    def test_a_short_wait_does_not_keep_the_others_from_the_embedding_server(self):
        settings = {'url': 'http://127.0.0.1:9/v1/embeddings', 'model': 'short'}
        with patch.object(embeddings, '_PREPARATION_FAILURE', (None, 0.0)), patch.object(embeddings, 'request', side_effect=embeddings.EmbeddingError('timeout')):
            for most, kept in ((1.0, None), (None, 'short')):
                with self.subTest(most=most), embeddings.preparing(most), self.assertRaises(embeddings.EmbeddingError):
                    embeddings.preparation_vectors(settings, ['x'], 5, True)
                self.assertEqual((embeddings._PREPARATION_FAILURE[0] or (None, None))[1], kept)

    def press(self):
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        sent = []
        self.app.preparation_step(lambda r: sent.append(r) or {'status': 'admitted'})
        return sent[0]['message']

    def test_a_press_while_a_part_is_read_ahead_waits_for_that_one(self):
        reading, go = threading.Event(), threading.Event()
        read = self.app.related_lines
        self.app.related_lines = lambda sid: (reading.set(), go.wait(25), read(sid))[-1]
        ahead = threading.Thread(target=self.app.make_ready, args=(self.sid,))
        ahead.start(); self.assertTrue(reading.wait(20))
        entry = self.app._ready()['kept'][self.sid]

        def once_pressed():   # not after a fixed time: on a busy computer the press may come later than that
            end = time.monotonic() + 20
            while not entry['pressed'] and time.monotonic() < end:
                time.sleep(0.005)
            go.set()
        threading.Thread(target=once_pressed).start()
        self.assertIn('RELATED', self.press())
        ahead.join(20)
        self.assertLessEqual(len(self.reads), 2, 'read ahead, and at the press at most once more')
        self.assertNotIn('notes', self.app._ready()['kept'][self.sid]['parts'], 'what comes after it is left to the press')

    def test_one_that_takes_long_ahead_is_read_at_the_press_at_once(self):
        reading, go = threading.Event(), threading.Event()
        read = self.app.related_lines
        def slow(sid):
            if not reading.is_set():
                reading.set(); go.wait(20)
            return read(sid)
        self.app.related_lines = slow
        ahead = threading.Thread(target=self.app.make_ready, args=(self.sid,))
        ahead.start(); self.assertTrue(reading.wait(20))
        self.assertIn('RELATED', self.press())
        self.assertFalse(go.is_set(), 'nothing waited for it')
        go.set(); ahead.join(20)

    def test_how_the_owner_writes_is_ready_until_a_voice_changes(self):
        with patch.object(self.store, 'style_text', return_value='STYLE', create=True) as style:
            self.app.make_ready(self.sid)
            self.assertEqual(self.app.ready_style(self.sid), 'STYLE')
            self.assertIn('STYLE', self.press())
            self.assertEqual(style.call_count, 1)
        self.do("INSERT INTO voices(channel,text,source,updated_at) VALUES('Email','Short.','owner','2026-12-01')")
        self.assertIsNone(self.app.ready_style(self.sid))

    def test_a_deleted_or_edited_message_takes_its_part_only(self):
        for change in ("UPDATE events SET version=version+1 WHERE id=2", "DELETE FROM events WHERE id=2"):
            self.app.make_ready(self.sid)
            self.do(change)
            parts = self.app.ready_parts(self.sid)
            self.assertNotIn('related', parts)
            self.assertIn('rules', parts)
            self.app._ready()['kept'].clear()

    def test_it_lasts_a_while_and_only_for_a_few(self):
        self.app.make_ready(self.sid)
        with patch.object(prep_context, 'READY_SECONDS', -1):
            self.assertEqual(self.app.ready_parts(self.sid), {})
        with patch.object(prep_context, 'READY_KEPT', 1):
            other = self.store.suggest('other', 'Another', 'Text', [1])['id']
            self.app.make_ready(self.sid), self.app.make_ready(other)
        self.assertEqual(list(self.app._ready()['kept']), [other])
        self.do("UPDATE suggestions SET status='completed'")
        self.assertFalse(self.app.make_ready(self.sid))

    def test_only_the_owner_asks_and_a_small_machine_only_for_what_is_open(self):
        with self.assertRaises(OwnerError):
            self.app.action('todo_ready', {'ids': [self.sid], 'opened': True})
        for cores, opened, asked in ((2, False, 0), (2, True, 1), (8, False, 1)):
            with patch.object(prep_context.os, 'cpu_count', return_value=cores), patch.object(self.app, 'ready_soon', create=True) as soon:
                self.app.action('todo_ready', {'ids': [self.sid, 5, 'x'], 'opened': opened}, owner_dashboard=True)
                self.assertEqual(soon.call_count, asked, (cores, opened))

    def test_asked_twice_it_is_read_once_on_its_own_thread(self):
        self.app.ready_soon([self.sid])  # not the running service
        self.assertEqual(self.reads, [])
        self.app.ready_ahead = True
        self.app.ready_soon([self.sid])
        self.app.ready_soon([self.sid])
        end = time.monotonic() + 10
        while self.app._ready()['asked'] and time.monotonic() < end:
            time.sleep(0.01)
        self.assertEqual(self.reads, [self.sid])

    def test_two_at_once_on_a_small_machine(self):
        self.assertEqual([prep_context.workers(c) for c in (1, 2, 4, 6, 8)], [2, 2, 2, 4, 6])


if __name__ == '__main__':
    unittest.main()
