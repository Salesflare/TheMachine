"""Do it result files kept as records (result_files.py): a run's saved result and its end keep the files its to-do
links, a version only on a change, text up to a cap and binary files by hash only; the one import of the files from
before is read-only and keeps nothing twice; the dashboard opens the kept version when the workspace lost the file;
the rows go with their to-do (Work Fleet removal), Delete permanently takes a person's lines out, and keep_experience
off keeps nothing new. A temporary store and workspace with made-up data; no model call, no send."""
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest import mock

import deletion_reach
from machine.graph import core as graph
import machine.config as machine_config
import machine.main as machine_main
from machine.app import graph_actions
from machine.export import coverage, inventory
import message_seal
import result_files
import timeutil
import work_removal
from seams import patch_everywhere  # noqa: E402

NOW = '2026-11-29T10:00:00+00:00'


class ResultFiles(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.dir = Path(self.temp.name)
        self.space = self.dir / 'workspace'
        (self.space / 'memory/assistant').mkdir(parents=True)
        self.store = machine_main.Store(self.dir / 'events.sqlite')
        self.config = {'accounts': [{'id': 'work', 'email': 'sam@acme.example'}]}
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'one', 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
                                             'title': 'Evidence', 'body': 'Made-up evidence', 'metadata': {}, 'deleted': False}])
        self.sid = self.store.suggest('task', 'Prepare a plan', 'I can draft this.', [1])['id']
        patch = patch_everywhere(machine_config, 'WORKSPACE', self.space)
        patch.start()
        self.addCleanup(patch.stop)

    def write(self, name, data):
        path = self.space / 'memory/assistant' / name
        path.write_bytes(data) if isinstance(data, bytes) else path.write_text(data, encoding='utf-8')
        return path

    def link(self, *names, sid=None):
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET body=? WHERE id=?', (' '.join(f'[file](memory/assistant/{n})' for n in names), sid or self.sid))

    def keep(self, how='saved', config=None, sid=None):
        return self.store.keep_result_files(sid or self.sid, 'job-1', how, self.config if config is None else config)

    def versions(self, sid=None):
        with self.store.connect() as db:
            return result_files.versions(db, sid or self.sid)

    def test_a_file_a_save_links_but_nobody_wrote_goes_back_to_the_run(self):
        self.write('plan.md', 'Here\n'); self.write('my plan.md', 'Here\n')

        def wrong(text, space=self.space):
            with self.store.connect() as db:
                return result_files.unwritten(db, space, self.sid, (text, None))
        for fine in ('No file.', '[Plan](memory/assistant/plan.md)', '[memory/assistant/plan.md](memory/assistant/plan.md)', '`memory/assistant/plan.md`, see **memory/assistant/plan.md**.',
                     '[Part](memory/assistant/plan.md#part-2)', '[Mine](memory/assistant/my%20plan.md)', 'All in memory/assistant/'):
            self.assertEqual(wrong(fine), [], fine)
        self.assertEqual(len(wrong('[Plan](memory/assistant/gone.md) and again memory/assistant/gone.md')), 1)
        self.assertIn('memory/assistant/gone.md does not exist', wrong('[Plan](memory/assistant/gone.md)')[0])
        self.assertEqual(wrong('[Plan](memory/assistant/gone.md)', self.dir / 'elsewhere'), [])  # the workspace can't be seen from here
        with self.store.connect() as db:  # what the run lists as there (files), linked or not
            listed = lambda *names: result_files.unwritten(db, self.space, self.sid, ('The schedule is ready to print.',), list(names))  # noqa: E731
            self.assertEqual(listed('memory/assistant/plan.md', str(self.space / 'memory/assistant/plan.md'), 'https://docs.example/d/1', '', None), [])
            self.assertEqual(len(listed('schedule.pdf', 'schedule.pdf', str(self.dir / 'gone.pdf'))), 2)
            for odd in (None, 'plan.md', {'a': 1}, [1]):
                self.assertEqual(result_files.unwritten(db, self.space, self.sid, ('Done.',), odd), [])
        self.link('plan.md'); self.keep(); (self.space / 'memory/assistant/plan.md').unlink()
        self.assertEqual(wrong('[Plan](memory/assistant/plan.md)'), [])  # it was there: its kept version is served

    def test_a_version_is_kept_only_when_it_changed_and_a_b_a_keeps_three(self):
        self.write('plan.md', 'Version A\n')
        self.link('plan.md')
        self.assertEqual(self.keep(), 1)
        self.assertEqual(self.keep('finished'), 0)  # the same text again: no row
        self.write('plan.md', 'Version B\n')
        self.keep('finished')
        self.write('plan.md', 'Version A\n')
        self.keep()
        kept = self.versions()
        self.assertEqual([(v['text'], v['how'], v['job_id'], v['path']) for v in kept],
                         [('Version A\n', 'saved', 'job-1', 'memory/assistant/plan.md'), ('Version B\n', 'finished', 'job-1', 'memory/assistant/plan.md'),
                          ('Version A\n', 'saved', 'job-1', 'memory/assistant/plan.md')])
        self.assertEqual(kept[0]['sha'], kept[2]['sha'])
        self.assertEqual(kept[0]['size'], 10)

    def test_past_the_cap_and_binary_files_keep_their_hash_and_size_only(self):
        self.write('big.md', 'x' * (result_files.LIMIT + 1))
        self.write('scan.pdf', b'%PDF-1.7\n\x00\x01binary')
        self.write('notes.txt', 'Plain notes\n')
        self.link('big.md', 'scan.pdf', 'notes.txt')
        self.assertEqual(self.keep(), 3)
        kept = {v['path'].rsplit('/', 1)[1]: v for v in self.versions()}
        self.assertEqual((kept['big.md']['gap'], kept['big.md']['text'], kept['big.md']['size']), ('too_large', None, result_files.LIMIT + 1))
        self.assertEqual((kept['scan.pdf']['gap'], kept['scan.pdf']['text']), ('binary', None))
        self.assertTrue(kept['big.md']['sha'] and kept['scan.pdf']['sha'])
        self.assertEqual((kept['notes.txt']['gap'], kept['notes.txt']['text']), ('', 'Plain notes\n'))
        self.assertEqual(self.keep(), 0)  # unchanged: nothing again

    def test_key_files_are_never_read_and_secrets_in_kept_files_are_redacted(self):
        block = '-----BEGIN ' + 'OPENSSH PRIVATE KEY-----\n' + 'QUJD' * 6 + '\n-----END ' + 'OPENSSH PRIVATE KEY-----\n'  # made up, short
        key = 'API_KEY=' + 'zq' + '7f3a' * 6  # made up
        self.write('.env', key + '\n')
        self.write('id_ed25519', block)
        self.write('settings.json', '{"theme": "dark"}\n')
        self.write('api-credentials.md', 'Account notes\n')
        self.write('setup.md', 'Setup steps\n' + key + '\n')
        self.write('server.txt', 'Server notes\n' + block)
        self.write('plan.md', 'The plan\n')
        self.link('.env', 'id_ed25519', 'settings.json', 'api-credentials.md', 'setup.md', 'server.txt', 'plan.md')
        self.assertEqual(self.keep(), 3)
        kept = {v['path'].rsplit('/', 1)[1]: v['text'] for v in self.versions()}
        self.assertEqual(sorted(kept), ['plan.md', 'server.txt', 'setup.md'])
        self.assertEqual(kept['plan.md'], 'The plan\n')
        self.assertIn('Setup steps\n', kept['setup.md'])
        self.assertIn('[redacted:secret]', kept['setup.md'])
        self.assertIn('[redacted:secret]', kept['server.txt'])
        dump = json.dumps(self.versions())
        self.assertNotIn('7f3a7f3a', dump)
        self.assertNotIn('QUJDQUJD', dump)
        self.assertEqual(self.keep(), 0)  # the same file scrubbed the same way: no second row

    def test_300_edits_of_one_file_keep_the_newest_text_and_a_bounded_number_of_rows(self):
        plan = self.write('plan.md', 'v0\n')
        self.link('plan.md')
        for n in range(300):
            plan.write_text(f'v{n}\n', encoding='utf-8')
            self.keep()
        kept = self.versions()
        self.assertEqual(len(kept), result_files.MAX_ROWS)
        with_text = [v['text'] for v in kept if v['text'] is not None]
        self.assertEqual(with_text, [f'v{n}\n' for n in range(300 - result_files.KEEP_FULL, 300)])  # older text went first
        self.assertEqual({v['gap'] for v in kept if v['text'] is None}, {'trimmed'})
        self.assertTrue(all(v['sha'] and v['size'] for v in kept))

    def test_a_todos_rows_and_text_are_capped_older_text_first(self):
        names = [f'n{n}.md' for n in range(6)]
        for name in names:
            self.write(name, name * 4)  # 20 bytes each
        self.link(*names)
        with mock.patch.object(result_files, 'TODO_BUDGET', 50), mock.patch.object(result_files, 'TODO_ROWS', 4):
            self.keep()
        kept = self.versions()
        self.assertEqual([v['path'].rsplit('/', 1)[1] for v in kept], names[2:])  # the oldest rows went
        self.assertEqual([v['text'] is not None for v in kept], [False, False, True, True])  # the newest text stays

    def test_past_the_machines_budget_older_text_is_dropped_first(self):
        other = self.store.suggest('other', 'Write the report', 'I can write it.', [1])['id']
        self.write('a.md', 'a' * 20)
        self.write('b.md', 'b' * 20)
        self.link('a.md')
        self.link('b.md', sid=other)
        with mock.patch.object(result_files, 'BUDGET', 30):
            self.keep()
            self.keep(sid=other)
        a, b = self.versions()[0], self.versions(other)[0]
        self.assertEqual((a['text'], a['gap'], a['size']), (None, 'trimmed', 20))
        self.assertTrue(a['sha'])
        self.assertEqual((b['text'], b['gap']), ('b' * 20, ''))

    def test_a_file_with_the_same_size_and_time_is_not_read_again(self):
        plan = self.write('plan.md', 'Version A\n')
        os.utime(plan, ns=(10**18, 10**18))
        self.link('plan.md')
        self.assertEqual(self.keep(), 1)
        plan.write_text('Version B\n', encoding='utf-8')
        os.utime(plan, ns=(10**18, 10**18))  # same size, same time: taken as unchanged, not read
        real = Path.open

        class Unread:  # the handle is stat'ed, never read
            def __init__(self, handle):
                self.handle = handle

            def __enter__(self):
                return self

            def __exit__(self, *exc):
                self.handle.close()

            def fileno(self):
                return self.handle.fileno()

            def read(self, *_args):
                raise AssertionError('read again')

        def guarded(path, *args, **kwargs):
            handle = real(path, *args, **kwargs)
            return Unread(handle) if path.name == 'plan.md' else handle
        with mock.patch.object(Path, 'open', guarded):
            self.assertEqual(self.keep(), 0)
        os.utime(plan, ns=(10**18 + 1, 10**18 + 1))
        self.assertEqual(self.keep(), 1)
        self.assertEqual([v['text'] for v in self.versions()], ['Version A\n', 'Version B\n'])

    def test_delete_permanently_goes_through_the_versions_in_batches(self):
        names = [f'n{n}.md' for n in range(5)]
        for name in names:
            self.write(name, f'Keep {name}\nCall Lee Parker\n')
        self.link(*names)
        self.keep()
        seen = []
        real = result_files._forget_batch
        with mock.patch.object(result_files, 'FORGET_BATCH', 2), \
             mock.patch.object(result_files, '_forget_batch', side_effect=lambda db, after: seen.append(len(r := real(db, after))) or r):
            with self.store.connect() as db:
                self.assertEqual(result_files.forget_mentions(db, lambda text: 'Lee Parker' in text), 5)
        self.assertEqual(max(seen), 2)
        self.assertEqual(sorted(v['text'] for v in self.versions()), sorted(f'Keep {name}\n' for name in names))

    def test_a_link_out_of_the_folder_is_never_read_and_a_missing_file_adds_nothing(self):
        (self.space / 'secret.txt').write_text('Private', encoding='utf-8')
        (self.space / 'memory/assistant/out.md').symlink_to(self.space / 'secret.txt')
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET body=? WHERE id=?', ('memory/assistant/../../secret.txt memory/assistant/out.md memory/assistant/none.md', self.sid))
        self.assertEqual(self.keep(), 0)
        self.assertEqual(self.versions(), [])

    def test_keep_experience_off_keeps_nothing_new(self):
        self.write('plan.md', 'Version A\n')
        self.link('plan.md')
        self.assertEqual(self.keep(config={**self.config, 'keep_experience': False}), 0)
        self.assertEqual(self.versions(), [])
        self.assertEqual(result_files.backfill(self.store, self.space, {'keep_experience': False}, pause=0)['state'], 'off')
        self.assertEqual(result_files.backfill(self.store, self.dir / 'nowhere', self.config, pause=0)['state'], 'waiting')  # no workspace yet
        self.assertFalse(self.store.fix_done(result_files.NAME))

    def test_a_saved_result_and_the_runs_end_keep_the_files_it_links(self):
        app = object.__new__(machine_main.App)
        app.store, app.config = self.store, self.config
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='running'")
            job = db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone()[0]
        self.write('plan.md', 'The plan\n')
        app.action('prepare', {'suggestion_id': self.sid, 'job_id': job, 'body': 'Plan ready. [Plan](memory/assistant/plan.md)', 'outcome': 'done'})
        self.assertEqual([(v['how'], v['job_id'], v['text']) for v in self.versions()], [('saved', job, 'The plan\n')])
        self.write('plan.md', 'The plan, with sources\n')  # written after the save, before the run ended
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='running' WHERE suggestion_id=?", (self.sid,))
            row = dict(db.execute('SELECT * FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone())
        app.preparation_run_step(row, lambda request: {'status': 'ok'})
        self.assertEqual([v['how'] for v in self.versions()], ['saved', 'finished'])

    def test_the_import_of_the_files_from_before_is_read_only_and_twice_keeps_nothing_twice(self):
        other = self.store.suggest('other', 'Write the report', 'I can write it.', [1])['id']
        self.write('plan.md', 'The plan\n')
        report = self.write('report.md', 'The report\n')
        self.link('plan.md')
        self.link('report.md', 'plan.md', sid=other)
        before = {p.name: (p.read_bytes(), p.stat().st_mtime_ns) for p in (self.space / 'memory/assistant').iterdir()}
        first = result_files.backfill(self.store, self.space, self.config, pause=0, batch=1)
        self.assertEqual((first['state'], first['kept']), ('done', 3))
        self.assertIsNone(result_files.backfill(self.store, self.space, self.config, pause=0))  # over: not again
        with self.store.connect() as db:
            db.execute('DELETE FROM store_fixes WHERE name=?', (result_files.NAME,))
        again = result_files.backfill(self.store, self.space, self.config, pause=0)
        self.assertEqual((again['state'], again['kept']), ('done', 0))  # run twice: the same rows
        self.assertEqual([v['how'] for v in self.versions() + self.versions(other)], ['import'] * 3)
        self.assertEqual({p.name: (p.read_bytes(), p.stat().st_mtime_ns) for p in (self.space / 'memory/assistant').iterdir()}, before)
        self.assertTrue(report.is_file())

    def test_the_dashboard_opens_the_kept_version_once_the_workspace_lost_the_file(self):
        plan = self.write('plan.md', 'The plan\n')
        self.link('plan.md')
        self.keep()
        self.assertEqual(self.store.result_document(self.sid, 'memory/assistant/plan.md'), plan.resolve())  # there: the file itself
        plan.write_text('Edited by hand\n', encoding='utf-8')
        self.assertEqual(self.store.result_document(self.sid, 'memory/assistant/plan.md').read_text(), 'Edited by hand\n')
        plan.unlink()
        document = self.store.result_document(self.sid, 'memory/assistant/plan.md')
        self.assertEqual((document.name, document.suffix, document.read_text(), document.read_bytes()), ('plan.md', '.md', 'The plan\n', b'The plan\n'))
        with self.store.connect() as db:
            row = dict(db.execute('SELECT * FROM suggestions WHERE id=?', (self.sid,)).fetchone())
            self.assertEqual(self.store.suggestion_result(row, db)['result_files'], [{'name': 'plan.md', 'path': 'memory/assistant/plan.md'}])
        with self.assertRaises(ValueError):  # never one the to-do doesn't link
            self.store.result_document(self.sid, 'memory/assistant/other.md')
        plan.symlink_to(self.space / 'elsewhere.md')  # something is there again: never the kept version
        with self.assertRaises((ValueError, OSError)):
            self.store.result_document(self.sid, 'memory/assistant/plan.md')

    def test_the_rows_go_with_their_todo(self):
        self.write('plan.md', 'The plan\n')
        self.link('plan.md')
        self.keep()
        with self.store.connect() as db:
            deletion_reach.gone(db, 'todo', [self.sid])
        self.assertEqual(self.versions(), [])

    def test_delete_permanently_takes_their_lines_out_and_a_file_named_after_them(self):
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'm1', 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
                                             'title': 'Hello', 'body': 'Made-up text.', 'deleted': False,
                                             'metadata': {'from': 'Lee Parker <lee@globex.example>', 'to': 'Sam <sam@acme.example>', 'thread_id': 't1'}}])
        with self.store.connect() as db:
            db.isolation_level = None
            graph.build(db, self.config, timeutil.now())
        self.write('plan.md', 'Agenda\nCall Lee Parker on Monday\n')
        self.write('lee@globex.example.md', 'Notes\n')
        self.write('only.md', 'lee@globex.example\n')
        self.link('plan.md', 'lee@globex.example.md', 'only.md')
        self.keep()
        graph_actions.delete_person_everywhere(self.store, self.config, 'email:lee@globex.example', workspace=self.space)
        kept = {v['path']: v for v in self.versions()}
        self.assertEqual(sorted(kept), ['memory/assistant/only.md', 'memory/assistant/plan.md'])
        self.assertEqual(kept['memory/assistant/plan.md']['text'], 'Agenda\n')
        self.assertEqual((kept['memory/assistant/only.md']['text'], kept['memory/assistant/only.md']['gap']), (None, 'redacted'))
        self.assertEqual(self.keep(), 0)  # the scrubbed files in the workspace read as kept: nothing comes back
        self.assertNotIn('Lee Parker', json.dumps(self.versions()))

    def test_work_fleet_removal_takes_the_rows_of_the_todos_it_removes(self):
        accounts = [{'id': 'acme-gmail', 'service': 'gmail', 'email': 'alex@acme.com', 'boundary': 'work:Acme'},
                    {'id': 'personal-gmail', 'service': 'gmail', 'email': 'alex@gmail.com', 'boundary': 'personal:me'}]
        path = self.dir / 'config.json'
        path.write_text(json.dumps({'database': str(self.store.path), 'accounts': accounts, 'credentials': {}}))
        for account in ('acme-gmail', 'personal-gmail'):
            self.store.commit_page(account, {'cursor': account}, [{'account_id': account, 'source_id': account, 'kind': 'gmail.message',
                                                                    'occurred_at': NOW, 'title': 'x', 'body': 'x', 'metadata': {}, 'deleted': False}])
        with self.store.connect() as db:
            ids = {r[0]: r[1] for r in db.execute('SELECT source_id,id FROM events')}
            for card, account in (('work', 'acme-gmail'), ('home', 'personal-gmail')):
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES(?,?,?,?,?,?,'pending',?)",
                           (card, card, card, f'memory/assistant/{card}.md', json.dumps([ids[account]]), json.dumps([account]), NOW))
        for card in ('work', 'home'):
            self.write(f'{card}.md', f'{card} result\n')
            self.keep(sid=card)
        work_removal.remove(path, ['acme.com'], ['Acme'], restart=lambda: None, store=self.store)
        self.assertEqual(self.versions('work'), [])
        self.assertEqual([v['text'] for v in self.versions('home')], ['home result\n'])

    def test_the_table_is_registered_sealed_and_left_out_of_the_knowledge_export(self):
        self.assertEqual(inventory.part_of('result_files'), 'todos')
        self.assertIn('result_files', inventory.TEXT)
        self.assertEqual(message_seal.DERIVED['result_files'], ('path', 'text'))
        self.assertTrue(coverage.classified()['result_files'].startswith('left out: '))


if __name__ == '__main__':
    unittest.main()
