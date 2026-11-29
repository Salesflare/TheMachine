"""Earlier versions of the owner's notes files (note_history.py): USER.md and MEMORY.md keep each version seen, a run
names the USER.md it was given, the owner's own edit is marked as theirs, Delete permanently takes a person's lines out
of every kept version, and keep_experience off keeps nothing new. A temporary store and workspace with made-up data; no
model call, no send."""
from pathlib import Path
import tempfile
import unittest

import graph
import machine.main as machine_main
from machine.app import graph_actions
from machine.export import coverage, inventory
import message_seal
import note_history
import onboarding
import run_record
import timeutil


class NoteHistoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.dir = Path(self.temp.name)
        self.space = self.dir / 'workspace'
        (self.space / 'memory').mkdir(parents=True)
        self.store = machine_main.Store(self.dir / 'events.sqlite')
        self.config = {'accounts': [{'id': 'work', 'email': 'sam@acme.example'}], 'openclaw_workspace': str(self.space)}

    def write(self, name, text):
        (self.space / name).write_text(text, encoding='utf-8')

    def keep(self, actor='seen', config=None):
        return self.store.note_notes_files(self.space, self.config if config is None else config, actor)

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
        self.assertEqual({v['actor'] for v in kept}, {'seen'})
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
        self.assertEqual([(v['gap'], v['chars']) for v in kept], [('', 11), ('missing', 0), ('too_large', note_history.LIMIT + 1)])
        self.assertIsNone(kept[2]['text'])
        self.assertTrue(kept[2]['sha'])
        self.assertEqual(self.store.note_notes_files(self.dir / 'nowhere', self.config), [])

    def test_keep_experience_off_keeps_nothing_new(self):
        self.write('USER.md', 'Version A\n')
        self.assertEqual(self.keep(config={**self.config, 'keep_experience': False}), [])
        self.assertEqual(self.versions(), [])

    def test_a_run_names_the_user_md_it_was_given_once(self):
        self.write('USER.md', 'Version A\n')
        self.keep()
        with self.store.connect() as db:
            run_record.open_run(db, 'r1', 'review', timeutil.now())
            self.assertTrue(note_history.given(db, 'r1', 'review', timeutil.now()))
            self.assertFalse(note_history.given(db, 'r1', 'review', timeutil.now()))  # a start sent again
            self.assertFalse(note_history.given(db, 'not-a-run', 'review', timeutil.now()))
            run_record.open_run(db, 'r2', 'summary', timeutil.now())
            self.assertFalse(note_history.given(db, 'r2', 'summary', timeutil.now()))  # the plugin gives it no USER.md
            named = db.execute("SELECT ref,version FROM run_inputs WHERE run_id='r1' AND kind='notes'").fetchall()
        self.assertEqual([tuple(r) for r in named], [('USER.md', self.versions()[0]['sha'])])

    def test_the_owners_profile_line_edit_keeps_the_version_before_and_theirs(self):
        self.write('USER.md', '# About me\n\n' + onboarding.PROFILE_HEADING + '\n\n- Tone: Short\n')
        app = object.__new__(machine_main.App)
        app.store, app.config = self.store, self.config
        app.profile_line_action('profile_line_edit', {'line': '- Tone: Short', 'text': 'Warm'}, owner_dashboard=True)
        kept = self.versions()
        self.assertEqual([v['actor'] for v in kept], ['seen', 'owner'])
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
        self.assertEqual([(v['text'], v['gap']) for v in self.versions('MEMORY.md')], [(None, 'redacted')])

    def test_the_table_is_registered_sealed_and_left_out_of_the_knowledge_export(self):
        self.assertEqual(inventory.part_of('note_versions'), 'memories')
        self.assertIn('note_versions', inventory.TEXT)
        self.assertEqual(message_seal.DERIVED['note_versions'], ('text',))
        self.assertTrue(coverage.classified()['note_versions'].startswith('left out: '))


if __name__ == '__main__':
    unittest.main()
