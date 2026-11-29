"""A restore whose journal can't be read (backup.restore, backup.restrict): with no journal, a journal from a newer
version, or a newer journal that can't be read, what the owner took away after the snapshot is unknown, so the
restored Machine starts restricted (connected AIs Off, learnings sent only when asked) and says so, while Do it and
what it may do stay as the owner set them. Made-up data only, in a temporary folder (test_backup's Machine)."""
import json
import unittest

import ai_access
import backup
import fleet
import team_learnings

from test_backup import Machine


class UnknownJournal(Machine):
    def setUp(self):
        super().setUp()
        with self.store.connect() as db:
            team_learnings.ensure(db)
            team_learnings.set_pref(db, 'auto', 'on')
        self.key = self.setup_backup()['key']
        self.assertTrue(self.nightly()['ok'])

    def journals(self, name):
        return [p for p in (self.repo / 'snaps').rglob(name) if p.is_file()]

    def assert_restricted(self, done):
        self.assertIn('ai_connection:level', done['restricted'])
        self.assertIn('machine:learnings', done['restricted'])
        config, store = self.restored()
        with store.connect() as db:
            self.assertEqual(db.execute('SELECT level FROM ai_connections WHERE id=?', (self.ai,)).fetchone()[0], 'off')
            self.assertEqual(team_learnings.pref(db, 'auto'), 'off')
        self.assertIs(config['self_fix_auto'], True)  # Do it stays as the owner set it

    def test_a_snapshot_without_its_journal_restores_restricted(self):
        for path in self.journals('journal.json'):
            path.unlink()
        self.assert_restricted(self.restore(self.key))

    def test_a_journal_from_a_newer_version_restores_restricted(self):
        for path in self.journals('journal.json'):
            path.write_text(json.dumps({**json.loads(path.read_text()), 'format': backup.FORMAT + 1}))
        self.assert_restricted(self.restore(self.key))

    def test_a_newer_journal_that_cannot_be_read_restores_restricted(self):
        with self.store.connect() as db:
            ai_access.change(db, self.ai, level='draft')  # a change after the snapshot, sent in a journal of its own
        self.assertTrue(backup.push_journal(self.config_path, backup.dt.datetime.now(backup.dt.timezone.utc))['ok'])
        sent = [p for p in self.journals('journal.json') if p.parent.name == 'journal']
        self.assertTrue(sent)
        for path in sent:
            path.write_text('{not json')
        self.assert_restricted(self.restore(self.key))

    def test_a_fleet_question_answered_by_itself_is_asked_first(self):
        team = 'fl_' + 'c' * 16
        with self.store.connect() as db:
            fleet.ensure(db)
            db.execute("INSERT OR REPLACE INTO fleet_meta(key,value) VALUES('directory',?)",
                       (json.dumps({'fleets': [{'id': team, 'kind': 'work', 'name': 'Acme Rockets', 'members': []}]}),))
            db.execute("INSERT INTO fleet_rules(fleet,member_id,kind,rule,details,updated_at) VALUES(?,?,'relationships','always',0,'2026-10-16')",
                       (team, fleet.ALL))
        self.assertIn('fleet:rule', backup.restrict(self.store, self.config_path))
        with self.store.connect() as db:
            self.assertNotEqual(db.execute("SELECT rule FROM fleet_rules WHERE fleet=? AND kind='relationships'", (team,)).fetchone()[0], 'always')

    def test_a_journal_that_reads_restricts_nothing(self):
        done = self.restore(self.key)
        self.assertEqual(done['restricted'], [])
        _, store = self.restored()
        with store.connect() as db:
            self.assertEqual(db.execute('SELECT level FROM ai_connections WHERE id=?', (self.ai,)).fetchone()[0], 'read')


if __name__ == '__main__':
    unittest.main()
