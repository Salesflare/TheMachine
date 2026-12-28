"""Settings, Help improve The Machine (machine/learning/help_improve.py): one switch over five kinds, and an earlier no to
one of them stays a no, through the switch, a level, a restore and a move. Every starting combination. Made-up data only."""
import itertools
import json
import unittest

import help_topics
from machine import error_feed, grant_history, security_levels
from machine.backup import core as backup
from machine.backup import review as backup_review
from machine.export import inventory
from machine.fleet import core as fleet
from machine.learning import help_improve, team_learnings
from machine.owner_error import OwnerError

from test_backup import Machine
from test_error_feed import types_app

ON = dict.fromkeys(help_improve.KINDS, 'on')
OFF = dict.fromkeys(help_improve.KINDS, 'off')
# offer, auto, vote, help, errors: each as stored, or None where the owner never chose
STARTS = list(itertools.product((None, 'on', 'off'), (None, 'on', 'off'), (None, 'on', 'ask', 'off'), (None, 'on', 'off'), (None, 'on', 'off')))
RANK = {'off': 0, 'ask': 1, 'on': 2}


def store(db, start):
    """These rows exactly, as an older version left them."""
    team_learnings.ensure(db)
    error_feed.ensure(db)
    db.execute("DELETE FROM team_learning_prefs WHERE key!='auto_since'")
    db.execute("DELETE FROM error_feed_prefs WHERE key='on'")
    for key, value in zip(('offer', 'auto', 'vote', 'help_topics'), start[:4]):
        if value:
            db.execute('INSERT INTO team_learning_prefs(key,value) VALUES(?,?)', (key, value))
    if start[4]:
        db.execute("INSERT INTO error_feed_prefs(key,value) VALUES('on',?)", (start[4],))


def wider(now, before):
    return {k for k in now if RANK[now[k]] > RANK[before[k]]}


class Switch(Machine):
    def test_looking_never_changes_any_starting_combination(self):
        with self.store.connect() as db:
            for start in STARTS:
                store(db, start)
                rows = db.execute('SELECT key,value FROM team_learning_prefs ORDER BY key').fetchall()
                view = help_improve.view(db)
                self.assertEqual(db.execute('SELECT key,value FROM team_learning_prefs ORDER BY key').fetchall(), rows)
                now = help_improve.state(db)
                self.assertEqual(view['on'], any(now[k] != 'off' for k in help_improve.OWN), start)
                if view['on']:
                    self.assertEqual(view['off'], [k for k in help_improve.OWN if now[k] == 'off'], start)

    def test_a_no_survives_off_and_on_from_every_starting_combination(self):
        with self.store.connect() as db:
            for start in STARTS:
                store(db, start)
                before = help_improve.state(db)
                sent = help_improve.anything(before)
                help_improve.set_on(db, True)  # a page that didn't know it was on
                if sent:
                    self.assertEqual(help_improve.state(db), before, start)
                    help_improve.set_on(db, False)
                    self.assertEqual(help_improve.state(db), OFF, start)
                    kept = help_improve.view(db)
                    self.assertFalse(kept['on'])
                    help_improve.set_on(db, False)  # twice is once
                    view = help_improve.set_on(db, True)
                    self.assertEqual(help_improve.state(db), before, start)
                    self.assertEqual((view['off'], view['ask']), (kept['off'], kept['ask']), start)  # it said so beforehand
                    self.assertEqual(view['more'], before != ON, start)
                    help_improve.set_on(db, True, everything=True)
                self.assertEqual(help_improve.state(db), ON, start)
                self.assertEqual(help_improve.view(db), {'on': True, 'off': [], 'ask': [], 'more': False}, start)
                help_improve.set_on(db, False)
                help_improve.set_on(db, True)
                self.assertEqual(help_improve.state(db), ON, start)  # the old no went with their own Turn all on

    def test_no_level_turns_any_of_it_on(self):
        with self.store.connect() as db:
            for start, levels in itertools.product(STARTS, (('standard',), ('careful', 'standard'))):
                store(db, start)
                before = help_improve.state(db)
                for level in levels:
                    security_levels.apply(db, level)
                self.assertEqual(wider(help_improve.state(db), before), set(), (start, levels))
                self.assertEqual(security_levels.label(db), 'standard')
            help_improve.set_on(db, True, everything=True)
            security_levels.apply(db, 'careful')
            self.assertEqual({k: v for k, v in help_improve.state(db).items() if v == 'off'}, {'learnings': 'off', 'auto': 'off', 'help': 'off'})

    def test_a_careful_work_fleet_keeps_asking(self):
        with self.store.connect() as db:
            fleet.ensure(db)
            db.execute("INSERT OR REPLACE INTO fleet_meta(key,value) VALUES('directory',?)",
                       (json.dumps({'fleets': [{'id': 'fl_' + 'c' * 16, 'kind': 'work', 'name': 'Acme', 'security': {'level': 'careful'}}]}),))
            help_improve.set_on(db, False)
            view = help_improve.set_on(db, True)
            self.assertFalse(team_learnings.auto_on(db))
            self.assertEqual((view['ask'], view['off'], view['more']), (['learnings'], [], False))

    def test_off_drops_what_waits(self):
        with self.store.connect() as db:
            help_topics.record(db, {}, 'Backups', True, today='2026-11-29')
            error_feed.record(db, 'service', 'KeyError', '', 'machine/faults.py', 'fault_event', 1)
            help_improve.set_on(db, False)
            self.assertEqual(db.execute('SELECT (SELECT count(*) FROM help_topics)+(SELECT count(*) FROM error_feed)').fetchone()[0], 0)

    def test_the_action_is_the_owners_alone(self):
        app = types_app(self.db)
        with self.assertRaises(OwnerError):
            app.action('set_help_improve', {'on': True})
        done = app.action('set_help_improve', {'on': False}, owner_dashboard=True)
        self.assertFalse(done['team_learnings']['improve']['on'])
        self.assertEqual(done['security']['settings']['learnings'], 'off')
        self.assertTrue(app.action('set_help_improve', {'on': True}, owner_dashboard=True)['team_learnings']['improve']['on'])

    def test_a_move_takes_both_tables_and_the_kept_nos(self):
        for table in ('team_learning_prefs', 'error_feed_prefs'):
            self.assertIn(table, inventory.TABLES)
            self.assertNotIn(table, {*inventory.REGENERABLE, *inventory.OPERATIONAL, *inventory.EPHEMERAL})


class Restore(Machine):
    """A no after the snapshot, brought back from the journal, or off when the journal can't say."""

    def start(self, start):
        with self.store.connect() as db:
            store(db, start)
        grant_history.reconcile(self.store.connect, self.config)

    def test_a_later_no_to_each_kind_is_kept(self):
        self.start((None,) * 5)
        key = self.setup_backup()['key']
        self.assertTrue(self.nightly()['ok'])
        with self.store.connect() as db:
            team_learnings.set_vote(db, 'ask')
            team_learnings.set_auto(db, False)
            error_feed.set_on(db, False)
            help_topics.set_on(db, False)
            before = help_improve.state(db)
        self.assertTrue(backup.push_journal(self.config_path, backup.dt.datetime.now(backup.dt.timezone.utc))['ok'])
        self.restore(key)
        _, store_ = self.restored()
        with store_.connect() as db:
            self.assertEqual(help_improve.state(db), before)

    def test_the_switch_off_after_the_snapshot_stays_off_with_its_earlier_nos(self):
        self.start((None, None, 'ask', None, 'off'))
        key = self.setup_backup()['key']
        self.assertTrue(self.nightly()['ok'])
        with self.store.connect() as db:
            before = help_improve.state(db)
            help_improve.set_on(db, False)
        self.assertTrue(backup.push_journal(self.config_path, backup.dt.datetime.now(backup.dt.timezone.utc))['ok'])
        self.restore(key)
        _, store_ = self.restored()
        with store_.connect() as db:
            self.assertEqual(help_improve.state(db), OFF)
            help_improve.set_on(db, True)
            self.assertEqual(help_improve.state(db), before)

    def test_without_a_journal_all_of_it_waits_for_the_owner(self):
        for start in ((None,) * 5, (None, 'off', 'ask', None, 'off')):
            with self.store.connect() as db:
                store(db, start)
                before = help_improve.state(db)
            backup.restrict(self.store, self.config_path)
            with self.store.connect() as db:
                self.assertEqual(help_improve.state(db), OFF)
            for item in backup_review.shown(self.db, self.store, self.config):
                backup_review.settle(self.db, self.store, self.config_path, item['id'], 'back')
            with self.store.connect() as db:
                self.assertEqual(help_improve.state(db), before)


if __name__ == '__main__':
    unittest.main()
