"""A restore whose journal can't be read (backup.restore, backup.restrict): with no journal, a journal from a newer
version, or a newer journal that can't be read, what the owner took away after the snapshot is unknown, so the restore
stops (tests/test_restore_stops.py) unless the owner chooses --restricted; then the restored Machine starts restricted (connected AIs Off, learnings sent only when asked, a Fleet's Always asked first)
and lists each one in Settings with its value before, to keep or put back, while Do it and what it may do stay as the
owner set them. Made-up data only, in a temporary folder (test_backup's Machine)."""
import json
import unittest

from machine import ai_access
from machine.backup import core as backup
from machine.backup import review as backup_review
from machine.fleet import core as fleet
import help_topics
import onboarding
from machine import security_levels
from machine.learning import team_learnings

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
        rest = backup_review.shown(config['database'], store, config)  # the sharing switches on by default, also restricted
        self.assertEqual({i['setting'] for i in rest}, {'meet_asks', 'people_lookup', 'help_topics', 'learnings', 'vote', 'errors'})
        for item in rest:
            backup_review.settle(config['database'], store, self.new_config, item['id'], 'keep')
        self.assertEqual(backup_review.shown(config['database'], store, config), [])

    def restore_chosen(self, why):
        """Without the owner's choice the restore stops and puts nothing back; with --restricted it starts restricted."""
        with self.assertRaisesRegex(backup.JournalError, why):
            self.restore(self.key)
        self.assertFalse(self.new_config.exists())
        return self.restore(self.key, restricted=True)

    def test_a_snapshot_without_its_journal_restores_restricted(self):
        for path in self.journals('journal.json'):
            path.unlink()
        self.assert_restricted(self.restore_chosen('could not be read'))

    def test_a_journal_from_a_newer_version_restores_restricted(self):
        for path in self.journals('journal.json'):
            path.write_text(json.dumps({**json.loads(path.read_text()), 'format': backup.FORMAT + 1}))
        self.assert_restricted(self.restore_chosen('newer version of The Machine'))

    def test_a_newer_journal_that_cannot_be_read_restores_restricted(self):
        with self.store.connect() as db:
            ai_access.change(db, self.ai, level='draft')  # a change after the snapshot, sent in a journal of its own
        self.assertTrue(backup.push_journal(self.config_path, backup.dt.datetime.now(backup.dt.timezone.utc))['ok'])
        sent = [p for p in self.journals('journal.json') if p.parent.name == 'journal']
        self.assertTrue(sent)
        for path in sent:
            path.write_text('{not json')
        self.assert_restricted(self.restore_chosen('could not be read'))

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

    def team(self, members=()):
        team = 'fl_' + 'c' * 16
        with self.store.connect() as db:
            fleet.ensure(db)
            db.execute("INSERT OR REPLACE INTO fleet_meta(key,value) VALUES('directory',?)",
                       (json.dumps({'fleets': [{'id': team, 'kind': 'work', 'name': 'Acme Rockets', 'members': list(members)}]}),))
        return team

    def test_a_teammates_exception_stays_through_a_restricted_restore_and_put_back(self):
        team, robin = self.team(), 'fm_' + 'r' * 16
        with self.store.connect() as db:
            for member, kind, rule in ((fleet.ALL, 'relationships', 'always'), (robin, 'relationships', 'ask'),
                                       (fleet.ALL, 'brief', 'always'), (robin, 'brief', 'never')):
                db.execute("INSERT INTO fleet_rules(fleet,member_id,kind,rule,details,updated_at) VALUES(?,?,?,?,0,'2026-10-16')", (team, member, kind, rule))
        backup.restrict(self.store, self.config_path)
        def rules():
            with self.store.connect() as db:
                return {(r[0], r[1]): r[2] for r in db.execute('SELECT member_id,kind,rule FROM fleet_rules WHERE fleet=?', (team,))}
        self.assertEqual(rules()[(robin, 'relationships')], 'ask')  # matches the Fleet's Ask now, and still isn't deleted
        self.assertEqual(rules()[(robin, 'brief')], 'never')
        for item in backup_review.shown(self.db, self.store, self.config):
            if item['setting'] == 'rule':
                backup_review.settle(self.db, self.store, self.config_path, item['id'], 'back', fleet=self.fleet())
        self.assertEqual({k: v for k, v in rules().items() if k[1] in ('relationships', 'brief')},
                         {(fleet.ALL, 'relationships'): 'always', (robin, 'relationships'): 'ask',
                          (fleet.ALL, 'brief'): 'always', (robin, 'brief'): 'never'})  # Put back never gives Robin Always

    def test_sharing_switches_are_turned_off_and_put_back_exactly(self):
        team = self.team([{'me': True, 'account_email': 'sam@acme.example'}])  # both connections are the company's
        self.fleet().set_meta('network', {'find': True, 'discoverable': True})
        self.fleet().set_meta('graph_conn:' + team, {'work': True, 'home': False})
        config = json.loads(self.config_path.read_text())
        onboarding.save(self.config_path, {**config, 'gbrain': {'on': True, 'work': True}})
        with self.store.connect() as db:
            security_levels.set_pref(db, 'meet_asks', 'freebusy')
            help_topics.record(db, {}, 'Backups', True, today='2026-11-29')
        done = backup.restrict(self.store, self.config_path)
        said = {(i['kind'], i['setting']): (i['now'], i['back']) for i in done}
        for key in (('machine', 'find'), ('machine', 'discoverable'), ('fleet', 'team_graph:work'), ('machine', 'gbrain_work'),
                    ('machine', 'people_lookup'), ('machine', 'help_topics')):
            self.assertEqual(said[key], ('off', 'on'), key)
        self.assertEqual(said[('machine', 'meet_asks')], ('off', 'freebusy'))
        self.assertEqual(said[('fleet', 'team_graph:spare')], ('off', 'on'))  # no entry: on as the company's Work connection
        self.assertNotIn(('fleet', 'team_graph:home'), said)  # off already
        self.assertEqual(self.fleet().meta('network'), {'find': False, 'discoverable': False})
        self.assertEqual(self.fleet().meta('graph_conn:' + team), {'work': False, 'home': False, 'spare': False})
        self.assertEqual({c['id']: c['on'] for c in self.fleet().graph_connections(team)}, {'work': False, 'spare': False})
        self.assertIs(json.loads(self.config_path.read_text())['gbrain']['work'], False)
        with self.store.connect() as db:
            self.assertEqual({k: security_levels.pref(db, k) for k in backup.RESTRICT_PREFS},
                             {'meet_asks': 'off', 'people_lookup': 'off', 'help_topics': 'off', 'learnings': 'off'})
            self.assertEqual(db.execute('SELECT count(*) FROM help_topics').fetchone()[0], 1)  # waits, not deleted
        self.assertIs(json.loads(self.config_path.read_text())['self_fix_auto'], True)  # never tightened
        for item in backup_review.shown(self.db, self.store, self.config):
            self.assertTrue(item['can_back'], item)
            backup_review.settle(self.db, self.store, self.config_path, item['id'], 'back', fleet=self.fleet())
        self.assertEqual(self.fleet().meta('network'), {'find': True, 'discoverable': True})
        self.assertEqual(self.fleet().meta('graph_conn:' + team), {'work': True, 'home': False, 'spare': True})
        self.assertEqual({c['id']: c['on'] for c in self.fleet().graph_connections(team)}, {'work': True, 'spare': True})
        self.assertEqual(json.loads(self.config_path.read_text())['gbrain'], {'on': True, 'work': True})
        with self.store.connect() as db:
            self.assertEqual({k: security_levels.pref(db, k) for k in backup.RESTRICT_PREFS},
                             {'meet_asks': 'freebusy', 'people_lookup': 'on', 'help_topics': 'on', 'learnings': 'on'})
            self.assertEqual(db.execute('SELECT count(*) FROM help_topics').fetchone()[0], 1)

    def test_a_journal_that_reads_restricts_nothing(self):
        done = self.restore(self.key)
        self.assertEqual(done['restricted'], [])
        _, store = self.restored()
        with store.connect() as db:
            self.assertEqual(db.execute('SELECT level FROM ai_connections WHERE id=?', (self.ai,)).fetchone()[0], 'read')


if __name__ == '__main__':
    unittest.main()
