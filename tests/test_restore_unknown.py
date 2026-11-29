"""A restore whose journal can't be read (backup.restore, backup.restrict): with no journal, a journal from a newer
version, or a newer journal that can't be read, what the owner took away after the snapshot is unknown, so the
restored Machine starts restricted (connected AIs Off, learnings sent only when asked, a Fleet's Always asked first)
and lists each one in Settings with its value before, to keep or put back, while Do it and what it may do stay as the
owner set them. Made-up data only, in a temporary folder (test_backup's Machine)."""
import json
import unittest

import ai_access
import backup
import backup_review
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
        self.assertIn(('ai_connection', 'level', 'off', 'read'), {(i['kind'], i['setting'], i['now'], i['back']) for i in done['restricted']})
        self.assertIn(('machine', 'auto', 'off', 'on'), {(i['kind'], i['setting'], i['now'], i['back']) for i in done['restricted']})
        config, store = self.restored()
        with store.connect() as db:
            self.assertEqual(db.execute('SELECT level FROM ai_connections WHERE id=?', (self.ai,)).fetchone()[0], 'off')
            self.assertEqual(team_learnings.pref(db, 'auto'), 'off')
        self.assertIs(config['self_fix_auto'], True)  # Do it stays as the owner set it
        # Settings lists each by name with its value before; Put back gives it back, Keep leaves it restricted
        shown = {i['setting']: i for i in backup_review.shown(config['database'], store, config)}
        self.assertEqual((shown['ai_level']['why'], shown['ai_level']['what'], shown['ai_level']['back']), ('restricted', 'Robin Example', 'read'))
        backup_review.settle(config['database'], store, self.new_config, shown['ai_level']['id'], 'back')
        backup_review.settle(config['database'], store, self.new_config, shown['auto']['id'], 'keep')
        with store.connect() as db:
            self.assertEqual(db.execute('SELECT level FROM ai_connections WHERE id=?', (self.ai,)).fetchone()[0], 'read')
            self.assertEqual(team_learnings.pref(db, 'auto'), 'off')
        self.assertEqual(backup_review.shown(config['database'], store, config), [])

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

    def fleet(self):
        return fleet.Fleet(self.store.connect, json.loads(self.config_path.read_text()), '', relay=backup._NoRelay())

    def test_a_fleet_question_answered_by_itself_is_asked_first_also_one_that_follows_the_team_graph(self):
        team = 'fl_' + 'c' * 16
        with self.store.connect() as db:
            fleet.ensure(db)
            db.execute("INSERT OR REPLACE INTO fleet_meta(key,value) VALUES('directory',?)",
                       (json.dumps({'fleets': [{'id': team, 'kind': 'work', 'name': 'Acme Rockets', 'members': []}]}),))
            for kind in ('relationships', 'handling'):  # who handles a shared email follows the Team Graph: Always or Never
                db.execute("INSERT INTO fleet_rules(fleet,member_id,kind,rule,details,updated_at) VALUES(?,?,?,'always',0,'2026-10-16')",
                           (team, fleet.ALL, kind))
        self.assertTrue(self.fleet().follows_graph(team, 'handling'))
        done = backup.restrict(self.store, self.config_path)
        self.assertEqual({i['setting']: i['now'] for i in done if i['kind'] == 'fleet'},
                         {'rule:relationships:*': 'ask', 'rule:handling:*': 'ask', 'rule:brief:*': 'never'})  # brief facts take no Ask me first
        with self.store.connect() as db:
            self.assertEqual(self.fleet().rule(db, team, fleet.ALL, 'handling'), ('ask', False))
        # Put back: Always again, and it follows the Team Graph again
        item = next(i for i in backup_review.shown(self.db, self.store, self.config) if i['question'] == 'handling')
        self.assertEqual((item['what'], item['back'], item['can_back']), ('Acme Rockets', 'always', True))
        backup_review.settle(self.db, self.store, self.config_path, item['id'], 'back', fleet=self.fleet())
        with self.store.connect() as db:
            self.assertEqual(self.fleet().rule(db, team, fleet.ALL, 'handling'), ('always', False))
        self.assertTrue(self.fleet().follows_graph(team, 'handling'))

    def test_a_journal_that_reads_restricts_nothing(self):
        done = self.restore(self.key)
        self.assertEqual(done['restricted'], [])
        _, store = self.restored()
        with store.connect() as db:
            self.assertEqual(db.execute('SELECT level FROM ai_connections WHERE id=?', (self.ai,)).fetchone()[0], 'read')


if __name__ == '__main__':
    unittest.main()
