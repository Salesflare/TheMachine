"""Earlier versions of the owner's notes files (machine/runs/note_history.py): USER.md and MEMORY.md keep each version seen, a run
names the USER.md it was given, the owner's own edit is marked as theirs, Delete permanently takes a person's lines out
of every kept version, and keep_experience off keeps and names nothing new. Bounded: the newest versions keep their
text, older ones their hash and size, and a file's rows stop at a cap; an unchanged file is not read again, nor one too
large. Secrets are scrubbed before they are kept. A temporary store and workspace with made-up data; no model call, no
send."""
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from machine.graph import core as graph
from machine import journal_scrub
import machine.main as machine_main
from machine.app import graph_actions
from machine.export import coverage, inventory
from machine import message_seal
from machine.runs import note_history
import onboarding
import plain_columns
from machine.runs import run_record
from machine import timeutil


class NoteHistoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.dir = Path(self.temp.name)
        self.space = self.dir / 'workspace'
        (self.space / 'memory').mkdir(parents=True)
        self.store = machine_main.Store(self.dir / 'events.sqlite')
        self.config = {'accounts': [{'id': 'work', 'email': 'sam@acme.example'}], 'openclaw_workspace': str(self.space)}
        self.tick = 0

    def write(self, name, text):
        path = self.space / name
        path.write_text(text, encoding='utf-8')
        self.tick += 1  # a later change, also within the file system's clock tick
        os.utime(path, ns=(1_800_000_000_000_000_000 + self.tick, 1_800_000_000_000_000_000 + self.tick))

    def keep(self, made_by='seen', config=None):
        return self.store.note_notes_files(self.space, self.config if config is None else config, made_by)

    def versions(self, name='USER.md'):
        with self.store.connect() as db:
            return note_history.versions(db, name)

    def test_a_version_is_kept_only_when_it_changed_and_a_b_a_keeps_three(self):
        self.write('USER.md', 'Version A\n')
        self.assertEqual(self.keep(), ['USER.md'])  # MEMORY.md was never there: nothing
        self.assertEqual(self.keep(), [])
        self.write('USER.md', 'Version B\n')
        self.keep()
        self.write('USER.md', 'Version A\n')
        self.keep()
        kept = self.versions()
        self.assertEqual([v['text'] for v in kept], ['Version A\n', 'Version B\n', 'Version A\n'])
        self.assertEqual(kept[0]['sha'], kept[2]['sha'])
        self.assertEqual({v['made_by'] for v in kept}, {'seen'})
        self.assertEqual(self.versions('MEMORY.md'), [])

    def test_a_missing_file_and_one_too_large_keep_a_marker_and_never_fail_a_run(self):
        self.write('MEMORY.md', '- note one\n')
        self.keep()
        (self.space / 'MEMORY.md').unlink()
        self.keep()
        self.keep()  # still missing: one marker
        self.write('MEMORY.md', 'x' * (note_history.LIMIT + 1))
        self.keep()
        kept = self.versions('MEMORY.md')
        self.assertEqual([(v['state'], v['chars']) for v in kept], [('', 11), ('missing', 0), ('too_large', note_history.LIMIT + 1)])
        self.assertIsNone(kept[2]['text'])
        self.assertTrue(kept[2]['sha'])
        self.assertEqual(self.store.note_notes_files(self.dir / 'nowhere', self.config), [])

    def test_a_file_too_large_is_never_read_as_text_and_an_unchanged_one_not_again(self):
        self.write('USER.md', 'y' * (note_history.LIMIT + 1))
        self.write('MEMORY.md', 'Version A\n')
        reads = []
        real = Path.read_bytes
        with patch.object(Path, 'read_bytes', lambda path: reads.append(path.name) or real(path)):
            self.keep()
            self.keep()
            self.keep()
        self.assertEqual(reads, ['MEMORY.md'])  # the large one by its size, the unchanged one by its size and time
        self.assertEqual([v['state'] for v in self.versions()], ['too_large'])

    def test_versions_are_bounded_newest_in_full_older_by_hash_and_size(self):
        with patch.object(note_history, 'KEEP_FULL', 5), patch.object(note_history, 'TEXT_BUDGET', 400), \
                patch.object(note_history, 'MAX_ROWS', 12):
            for n in range(30):
                self.write('MEMORY.md', f'{n:03d} ' + 'm' * 96 + '\n')  # 101 characters a version
                self.keep()
        kept = self.versions('MEMORY.md')
        self.assertEqual(len(kept), 12)  # the oldest rows go past the cap
        self.assertTrue(kept[-1]['text'].startswith('029 '))
        full = [v for v in kept if v['text'] is not None]
        self.assertEqual(len(full), 3)  # 400 characters of text at most, 5 versions at most
        self.assertEqual({v['state'] for v in kept if v['text'] is None}, {'trimmed'})
        self.assertTrue(all(v['sha'] and v['chars'] == 101 for v in kept))

    def test_many_saves_of_a_large_file_stay_within_the_budget(self):
        for n in range(60):
            self.write('MEMORY.md', f'{n:03d} ' + 'm' * 150_000)
            self.keep()
        with self.store.connect() as db:
            chars = db.execute("SELECT coalesce(sum(length(text)),0) FROM note_versions WHERE kind='MEMORY.md' AND text IS NOT NULL").fetchone()[0]
        self.assertLessEqual(chars, note_history.TEXT_BUDGET)
        self.assertEqual(len(self.versions('MEMORY.md')), 60)

    def test_secrets_are_scrubbed_before_they_are_kept_and_the_raw_text_dedups(self):
        secret = 'sk-' + 'A1b2C3d4' * 5
        self.write('USER.md', f'My key is {secret}\n')
        self.keep()
        self.keep()
        kept = self.versions()
        self.assertEqual(len(kept), 1)
        self.assertNotIn(secret, kept[0]['text'])
        self.assertEqual(kept[0]['text'], journal_scrub.text(f'My key is {secret}\n'))

    def test_keep_experience_off_keeps_nothing_new_and_names_nothing(self):
        self.write('USER.md', 'Version A\n')
        self.keep()
        off = {**self.config, 'keep_experience': False}
        self.write('USER.md', 'Version B\n')
        self.assertEqual(self.keep(config=off), [])
        self.assertEqual(len(self.versions()), 1)
        with self.store.connect() as db:
            run_record.open_run(db, 'r1', 'review', timeutil.now())
            self.assertFalse(note_history.given(db, 'r1', 'review', timeutil.now(), off))  # never the old version as if it were given
            self.assertEqual(db.execute("SELECT count(*) FROM run_inputs WHERE kind='notes'").fetchone()[0], 0)

    def test_a_run_names_the_user_md_it_was_given_once(self):
        self.write('USER.md', 'Version A\n')
        self.keep()
        with self.store.connect() as db:
            run_record.open_run(db, 'r1', 'review', timeutil.now())
            self.assertTrue(note_history.given(db, 'r1', 'review', timeutil.now(), self.config))
            self.assertFalse(note_history.given(db, 'r1', 'review', timeutil.now(), self.config))  # a start sent again
            self.assertFalse(note_history.given(db, 'not-a-run', 'review', timeutil.now(), self.config))
            run_record.open_run(db, 'r2', 'summary', timeutil.now())
            self.assertFalse(note_history.given(db, 'r2', 'summary', timeutil.now(), self.config))  # the plugin gives it no USER.md
            named = db.execute("SELECT ref,version FROM run_inputs WHERE run_id='r1' AND kind='notes'").fetchall()
        self.assertEqual([tuple(r) for r in named], [('USER.md', self.versions()[0]['sha'])])

    def test_the_owners_profile_line_edit_keeps_the_version_before_and_theirs(self):
        self.write('USER.md', '# About me\n\n' + onboarding.PROFILE_HEADING + '\n\n- Tone: Short\n')
        app = object.__new__(machine_main.App)
        app.store, app.config = self.store, self.config
        app.profile_line_action('profile_line_edit', {'line': '- Tone: Short', 'text': 'Warm'}, owner_dashboard=True)
        kept = self.versions()
        self.assertEqual([v['made_by'] for v in kept], ['seen', 'owner'])
        self.assertIn('- Tone: Short', kept[0]['text'])
        self.assertIn('- Tone: Warm', kept[1]['text'])

    def test_delete_permanently_takes_the_persons_lines_out_of_every_kept_version(self):
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'm1', 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
                                             'title': 'Hello', 'body': 'Made-up text.', 'deleted': False,
                                             'metadata': {'from': 'Lee Parker <lee@globex.example>', 'to': 'Sam <sam@acme.example>', 'thread_id': 't1'}}])
        with self.store.connect() as db:
            db.isolation_level = None
            graph.build(db, self.config, timeutil.now())
        self.write('USER.md', 'Likes tea\nLee Parker is a supplier\n')
        self.write('MEMORY.md', 'Call lee@globex.example on Monday\n')
        self.keep()
        graph_actions.delete_person_everywhere(self.store, self.config, 'email:lee@globex.example', workspace=self.space)
        self.assertEqual([v['text'] for v in self.versions()], ['Likes tea\n'])
        self.assertEqual([(v['text'], v['state']) for v in self.versions('MEMORY.md')], [(None, 'redacted')])

    def test_the_table_is_registered_sealed_and_needs_no_plain_column_listed(self):
        self.assertEqual(inventory.part_of('note_versions'), 'memories')
        self.assertIn('note_versions', inventory.TEXT)
        self.assertEqual(message_seal.DERIVED['note_versions'], ('text',))
        self.assertTrue(coverage.classified()['note_versions'].startswith('left out: '))
        listed = {name for names in (*plain_columns.WORDS.values(), plain_columns.CODES) for name in names.split()}
        self.assertFalse({n for n in listed if n.startswith('note_versions.')})  # every plain column is a code by its name
        with self.store.connect() as db:
            plain = {c for c in plain_columns.columns(db)['note_versions'] if c != 'text'}
        self.assertTrue(all(plain_columns.CODE_NAME.search(f'note_versions.{c}') for c in plain), plain)


if __name__ == '__main__':
    unittest.main()
