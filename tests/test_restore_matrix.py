"""A restore never gives back what the owner took away (backup.apply_journal): one Machine is copied (the snapshot),
then the owner takes something away, and the copy with the journal of the Machine as it was at its loss applied must
not have it back. One test per kind of change made after a backup. Made-up data only, in a temporary folder."""
import datetime as dt
import json
import shutil
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from pinned import pinned
from test_assistant import event

from machine import ai_access
from machine.owner_error import OwnerError
from machine.backup import core as backup
from machine.backup import review as backup_review
from machine.fleet import core as fleet
from machine.people import follow_ups
from machine import grant_history
import machine.main as machine_main
import onboarding
from machine import security_levels
from machine.app import graph_actions

NOW = dt.datetime(2026, 11, 29, 9, 0, tzinfo=dt.timezone.utc)
FAMILY = 'fl_' + 'f' * 16
WORK_FLEET = 'fl_' + 'a' * 16
WORK = {'id': 'work', 'service': 'gmail', 'email': 'sam@acme.example', 'boundary': 'work:Acme Rockets', 'boundary_by': 'owner'}
HOME = {'id': 'home', 'service': 'gmail', 'email': 'sam@home.example', 'boundary': 'personal:Home'}
SPARE = {'id': 'spare', 'service': 'gmail', 'email': 'spare@home.example'}


class Matrix(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        pin = pinned(NOW)
        pin.__enter__()
        self.addCleanup(pin.__exit__, None, None, None)
        self.tmp = Path(temp.name)
        self.space = self.tmp / 'workspace'
        (self.space / 'memory').mkdir(parents=True)
        self.db = self.tmp / 'old' / 'events.sqlite'
        self.db.parent.mkdir()
        self.config_path = self.db.with_name('config.json')
        self.config = {'database': str(self.db), 'prepare_ahead': True, 'self_fix_auto': True,
                       'accounts': [dict(WORK), dict(HOME), dict(SPARE)]}
        onboarding.save(self.config_path, self.config)
        self.store = machine_main.Store(self.db)
        self.store.commit_page('work', {}, [event(account='work', source='w1')])
        self.store.commit_page('home', {}, [event(account='home', source='h1')])
        with self.store.connect() as db:
            fleet.ensure(db)
            ai_access.ensure(db)
            grant_history.ensure(db)
        with self.store.connect() as db:
            self.ai = ai_access.new_key(db, 'Robin Example', 'draft', 'both', '30d')['id']
            db.execute("INSERT INTO fleet_meta(key,value) VALUES('directory',?)",
                       (json.dumps({'fleets': [{'id': FAMILY, 'kind': 'family'}, {'id': WORK_FLEET, 'kind': 'work', 'name': 'Acme Rockets'}]}),))
            grant_history.meta_saved(db, 'directory')
            self.board = db.execute("INSERT INTO boards(name,stages,source,created_at) VALUES('Deals',?,'owner',?)",
                                    (json.dumps([{'name': 'Lead'}]), NOW.isoformat())).lastrowid
            follow_ups.save(db, 'board', self.board, {'on': True, 'auto': True}, NOW.isoformat())
        self.fleet().set_rule(FAMILY, fleet.ALL, 'availability', rule='always', details=True)

    def fleet(self, store=None, config=None):
        return fleet.Fleet((store or self.store).connect, config or self.config, '', relay=backup._NoRelay())

    def snapshot(self):
        """The night's snapshot: the database and config.json copied as they are now."""
        self.snap = self.tmp / 'snap' / 'events.sqlite'
        self.snap.parent.mkdir()
        with closing(sqlite3.connect(self.db)) as source, closing(sqlite3.connect(self.snap)) as target:
            source.backup(target)
        config = json.loads(self.config_path.read_text())
        config['database'] = str(self.snap)
        self.snap_config = self.snap.with_name('config.json')
        self.snap_config.write_text(json.dumps(config))
        shutil.copytree(self.space, self.tmp / 'snap-workspace')

    def save(self, change):
        config = onboarding.load(self.config_path)
        change(config)
        onboarding.save(self.config_path, config)
        self.config = config

    def restore(self, found=None):
        """The copy put back, with the journal the old Machine had at its loss (or `found`). Returns the counts."""
        if found is None:
            with self.store.connect() as db:
                found = backup.journal(db, NOW)
        self.restored = machine_main.Store(self.snap)
        return backup.apply_journal(self.restored, self.snap_config, json.loads(json.dumps(found)), self.tmp / 'snap-workspace')

    def config_after(self):
        return json.loads(self.snap_config.read_text())

    def one(self, sql, args=()):
        with self.restored.connect() as db:
            row = db.execute(sql, args).fetchone()
        return row[0] if row else None

    # ---------------------------------------------------------------- a grant revoked
    def test_a_connected_ai_turned_off_stays_off(self):
        self.snapshot()
        with self.store.connect() as db:
            ai_access.turn_off(db, self.ai)
        self.restore()
        self.assertEqual(self.one('SELECT level FROM ai_connections WHERE id=?', (self.ai,)), 'off')
        self.assertEqual(self.one('SELECT count(*) FROM ai_tokens WHERE connection_id=?', (self.ai,)), 0)

    def test_a_connected_ai_removed_stays_removed(self):
        self.snapshot()
        with self.store.connect() as db:
            ai_access.remove(db, self.ai)
        self.restore()
        self.assertIsNone(self.one('SELECT 1 FROM ai_connections WHERE id=?', (self.ai,)))

    # ---------------------------------------------------------------- a scope narrowed
    def test_a_connected_ai_narrowed_stays_narrow(self):
        self.snapshot()
        with self.store.connect() as db:
            ai_access.change(db, self.ai, level='read', area='work')
        done = self.restore()
        self.assertEqual((self.one('SELECT level FROM ai_connections WHERE id=?', (self.ai,)),
                          self.one('SELECT area FROM ai_connections WHERE id=?', (self.ai,))), ('read', 'work'))
        self.assertEqual(done['not_applied'], [])

    def test_a_connected_ai_widened_later_is_not_widened_by_a_restore(self):
        self.snapshot()
        with self.store.connect() as db:
            ai_access.change(db, self.ai, level='read')
        self.snapshot_again()
        with self.store.connect() as db:
            ai_access.change(db, self.ai, level='draft')
        done = self.restore()
        self.assertEqual(self.one('SELECT level FROM ai_connections WHERE id=?', (self.ai,)), 'read')
        self.assertEqual(done['not_applied'], ['ai_connection:level'])

    def snapshot_again(self):
        shutil.rmtree(self.tmp / 'snap')
        shutil.rmtree(self.tmp / 'snap-workspace')
        self.snapshot()

    def test_an_account_that_may_no_longer_act_stays_so(self):
        self.snapshot()
        self.save(lambda c: next(a for a in c['accounts'] if a['id'] == 'home').update(actions=False))
        self.restore()
        self.assertIs(next(a for a in self.config_after()['accounts'] if a['id'] == 'home')['actions'], False)

    def test_a_sharing_rule_narrowed_stays_narrow(self):
        self.snapshot()
        self.fleet().set_rule(FAMILY, fleet.ALL, 'availability', rule='ask', details=False)
        done = self.restore()
        self.assertEqual(self.one("SELECT rule||':'||details FROM fleet_rules WHERE fleet=? AND member_id='*' AND kind='availability'", (FAMILY,)), 'ask:0')
        self.assertEqual(done['not_applied'], [])

    # ---------------------------------------------------------------- autonomy lowered, Do it turned off
    def test_send_without_asking_turned_off_stays_off(self):
        self.snapshot()
        with self.store.connect() as db:
            follow_ups.save(db, 'board', self.board, {'on': True, 'auto': False}, NOW.isoformat())
        self.restore()
        self.assertFalse(json.loads(self.one("SELECT settings FROM follow_up_rules WHERE scope='board'"))['auto'])

    def test_preparing_ahead_and_self_fixes_turned_off_stay_off(self):
        self.snapshot()
        self.save(lambda c: c.update(prepare_ahead=False, self_fix_auto=False))
        self.restore()
        self.assertEqual((self.config_after()['prepare_ahead'], self.config_after()['self_fix_auto']), (False, False))

    # ---------------------------------------------------------------- Careful raised
    def test_careful_picked_after_the_backup_is_careful_again(self):
        self.snapshot()
        with self.store.connect() as db:
            rules = security_levels.apply(db, 'careful')
        for ref, kind, rule in rules:
            self.fleet().set_rule(ref, fleet.ALL, kind, rule=rule)
        done = self.restore()
        with self.restored.connect() as db:
            self.assertEqual(security_levels.label(db), 'careful')
        self.assertEqual(done['not_applied'], [])

    def test_a_sharing_rule_widened_later_is_not_widened_by_a_restore(self):
        self.fleet().set_rule(FAMILY, fleet.ALL, 'availability', rule='ask')
        self.snapshot()
        self.fleet().set_rule(FAMILY, fleet.ALL, 'availability', rule='always')
        done = self.restore()
        self.assertEqual(self.one("SELECT rule FROM fleet_rules WHERE fleet=? AND member_id='*' AND kind='availability'", (FAMILY,)), 'ask')
        self.assertEqual(done['not_applied'], ['fleet:rule', 'machine:level'])  # the owner turns it on again (Standard again)

    def test_an_only_about_list_changed_later_waits_for_the_owner(self):
        self.fleet().set_rule(WORK_FLEET, fleet.ALL, 'relationships', rule='always', scope={'only': ['Globex']})
        self.snapshot()
        self.fleet().set_rule(WORK_FLEET, fleet.ALL, 'relationships', scope={'only': ['Globex', 'Hooli']})
        done = self.restore()
        self.assertEqual(self.one("SELECT rule FROM fleet_rules WHERE fleet=? AND member_id='*' AND kind='relationships'", (WORK_FLEET,)), 'ask')
        self.assertIn('fleet:scope', done['not_applied'])

    def test_a_rule_whose_never_about_list_changed_later_is_not_put_back_with_the_older_list(self):
        self.fleet().set_rule(WORK_FLEET, fleet.ALL, 'relationships', rule='always', scope={'never': ['Globex']})
        self.snapshot()
        self.fleet().set_rule(WORK_FLEET, fleet.ALL, 'relationships', scope={'never': ['Globex', 'Hooli']})
        self.restore()
        rule = next(i for i in self.review() if i['setting'] == 'rule')
        self.assertEqual((rule['now'], rule['back'], rule['can_back']), ('ask', 'always', False))
        with self.assertRaises(OwnerError):  # Always with the snapshot's list would share about Hooli again
            backup_review.settle(self.snap, self.restored, self.snap_config, rule['id'], 'back', fleet=self.fleet(self.restored, self.config_after()))
        self.assertEqual(self.one("SELECT rule FROM fleet_rules WHERE fleet=? AND member_id='*' AND kind='relationships'", (WORK_FLEET,)), 'ask')
        self.assertTrue(backup_review.settle(self.snap, self.restored, self.snap_config, rule['id'], 'keep'))

    def rule(self, store=None):
        with (store or self.restored).connect() as db:
            return db.execute("SELECT rule FROM fleet_rules WHERE fleet=? AND member_id='*' AND kind='relationships'", (WORK_FLEET,)).fetchone()[0]

    def scope_item(self):
        return next((i for i in self.review() if i['setting'] == 'scope'), None)

    def test_a_name_swapped_within_a_never_about_list_waits_for_the_owner(self):
        self.fleet().set_rule(WORK_FLEET, fleet.ALL, 'relationships', rule='always', scope={'never': ['Globex']})
        self.snapshot()
        self.fleet().set_rule(WORK_FLEET, fleet.ALL, 'relationships', scope={'never': ['Hooli']})  # same count
        with self.store.connect() as db:
            said = next(g['now'] for g in grant_history.newest(db) if g['setting'] == 'scope:relationships:*')
        self.assertTrue(said.startswith('only:0,never:1,work_only:on,lists:'))
        self.assertNotIn('Hooli', said)  # keyed, never the names
        self.restore()
        self.assertEqual(self.rule(), 'ask')
        rule = next(i for i in self.review() if i['setting'] == 'rule')
        self.assertEqual((rule['now'], rule['back'], rule['can_back']), ('ask', 'always', False))
        self.assertEqual((self.scope_item()['unknown'], self.scope_item()['work_only']), (False, False))  # known to have changed

    def test_a_list_empty_in_the_snapshot_that_has_a_name_now_plainly_changed(self):
        self.fleet().set_rule(WORK_FLEET, fleet.ALL, 'relationships', rule='always', scope={'only': [], 'never': [], 'work_only': True})
        self.snapshot()
        self.fleet().set_rule(WORK_FLEET, fleet.ALL, 'relationships', scope={'never': ['Hooli'], 'work_only': True})
        self.restore()
        self.assertEqual(self.rule(), 'ask')
        item = self.scope_item()
        self.assertEqual((item['unknown'], item['work_only']), (False, False))  # "Its lists changed since the backup."

    def test_only_the_work_only_option_changed_says_so_and_asks(self):
        self.fleet().set_rule(WORK_FLEET, fleet.ALL, 'relationships', rule='always', scope={'never': ['Globex'], 'work_only': True})
        self.snapshot()
        self.fleet().set_rule(WORK_FLEET, fleet.ALL, 'relationships', scope={'never': ['Globex'], 'work_only': False})
        self.restore()
        self.assertEqual(self.rule(), 'ask')
        item = self.scope_item()
        self.assertEqual((item['unknown'], item['work_only']), (False, True))

    def test_an_unchanged_list_stays_as_it_was(self):
        self.fleet().set_rule(WORK_FLEET, fleet.ALL, 'relationships', rule='always', scope={'never': ['Globex']})
        self.snapshot()
        self.restore()
        self.assertEqual(self.rule(), 'always')
        self.assertIsNone(self.scope_item())

    def test_the_same_lists_restored_twice_stay_as_they_were(self):
        # a second restore of the same snapshot, before the restored Machine's first night: its journal's fingerprints
        # are compared with the snapshot's, whose key it carries (a restored Machine's message key is new)
        self.fleet().set_rule(WORK_FLEET, fleet.ALL, 'relationships', rule='always', scope={'never': ['Globex']})
        self.snapshot()
        again = self.tmp / 'again' / 'events.sqlite'
        again.parent.mkdir()
        shutil.copy(self.snap, again)
        self.restore()
        self.assertEqual(self.rule(), 'always')
        with self.restored.connect() as db:
            found = backup.journal(db, NOW)
        shutil.copy(again, self.snap)
        self.restore(found)
        self.assertEqual(self.rule(), 'always')
        self.assertIsNone(self.scope_item())

    def test_an_older_list_row_without_a_fingerprint_cant_tell_and_asks(self):
        self.fleet().set_rule(WORK_FLEET, fleet.ALL, 'relationships', rule='always', scope={'never': ['Globex']})
        self.snapshot()
        with self.store.connect() as db:
            found = backup.journal(db, NOW)
        for grant in found['grants']:  # a journal from before fingerprints: counts only
            if grant['setting'].startswith('scope:'):
                grant['now'] = grant['now'].partition(',lists:')[0]
        self.restore(found)
        self.assertEqual(self.rule(), 'ask')
        self.assertTrue(self.scope_item()['unknown'])
        self.assertFalse(next(i for i in self.review() if i['setting'] == 'rule')['can_back'])

    def test_a_snapshot_from_before_the_lists_key_cant_tell_and_asks(self):
        self.fleet().set_rule(WORK_FLEET, fleet.ALL, 'relationships', rule='always', scope={'never': ['Globex']})
        self.snapshot()
        with closing(sqlite3.connect(self.snap)) as db, db:
            db.execute('DROP TABLE grant_lists_key')
        self.restore()
        self.assertEqual(self.rule(), 'ask')
        self.assertTrue(self.scope_item()['unknown'])

    def test_a_connection_taken_off_the_team_graph_stays_off(self):
        self.fleet().set_meta('graph_conn:' + WORK_FLEET, {'work': True})
        self.snapshot()
        self.fleet().set_meta('graph_conn:' + WORK_FLEET, {'work': False})
        self.restore()
        self.assertEqual(json.loads(self.one('SELECT value FROM fleet_meta WHERE key=?', ('graph_conn:' + WORK_FLEET,))), {'work': False})

    def test_an_ai_expiry_brought_forward_stays_forward(self):
        with self.store.connect() as db:
            ai_access.change(db, self.ai, expiry='1y')
        self.snapshot()
        with self.store.connect() as db:
            ai_access.change(db, self.ai, expiry='7d')
            until = db.execute('SELECT expires_at FROM ai_connections WHERE id=?', (self.ai,)).fetchone()[0]
        self.restore()
        self.assertEqual(self.one('SELECT expires_at FROM ai_connections WHERE id=?', (self.ai,)), until)

    def test_an_ai_moved_to_the_other_area_goes_off_until_the_owner_checks_it(self):
        with self.store.connect() as db:
            ai_access.change(db, self.ai, area='work')
        self.snapshot()
        with self.store.connect() as db:
            ai_access.change(db, self.ai, area='personal')
        done = self.restore()
        self.assertEqual(self.one('SELECT level FROM ai_connections WHERE id=?', (self.ai,)), 'off')
        self.assertIn('ai_connection:area', done['not_applied'])

    def test_replies_and_pairing_taken_out_stay_out(self):
        token = self.tmp / 'old' / 'fleet.json'
        token.write_text('{}')
        self.save(lambda c: (next(a for a in c['accounts'] if a['id'] == 'home').update(reply_credential='home-reply'),
                             c.setdefault('credentials', {}).update(fleet=str(token))))
        self.snapshot()
        self.save(lambda c: (next(a for a in c['accounts'] if a['id'] == 'home').pop('reply_credential'), c['credentials'].pop('fleet')))
        self.restore()
        config = self.config_after()
        self.assertNotIn('reply_credential', next(a for a in config['accounts'] if a['id'] == 'home'))
        self.assertNotIn('fleet', config.get('credentials') or {})

    # ---------------------------------------------------------------- deletions, connections
    def test_a_connection_removed_stays_removed(self):
        self.snapshot()
        onboarding.disconnect(self.config_path, 'spare')
        self.restore()
        self.assertNotIn('spare', [a['id'] for a in self.config_after()['accounts']])

    def test_a_person_deleted_permanently_stays_deleted(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('email:lee@globex.example','person','Lee Parker',1,1,?)",
                       (json.dumps({'identifiers': ['lee@globex.example']}),))
        self.snapshot()
        graph_actions.delete_person_everywhere(self.store, self.config, 'email:lee@globex.example', self.space)
        self.restore()
        self.assertIsNone(self.one("SELECT 1 FROM graph_nodes WHERE id='email:lee@globex.example'"))

    # ---------------------------------------------------------------- what a restore kept, confirmed in Settings
    def review(self):
        return backup_review.shown(self.snap, self.restored, self.config_after(), self.fleet(self.restored, self.config_after()))

    def test_what_a_restore_kept_is_listed_by_name_and_put_back_or_kept_one_by_one(self):
        self.fleet().set_rule(FAMILY, fleet.ALL, 'availability', rule='ask')
        with self.store.connect() as db:
            ai_access.change(db, self.ai, level='read')
        self.snapshot()
        self.fleet().set_rule(FAMILY, fleet.ALL, 'availability', rule='always')
        with self.store.connect() as db:
            ai_access.change(db, self.ai, level='draft')
        self.restore()
        items = {i['setting']: i for i in self.review()}
        self.assertEqual({k: (v['why'], v['now'], v['back']) for k, v in items.items() if k != 'level'},
                         {'ai_level': ('kept', 'read', 'draft'), 'rule': ('kept', 'ask', 'always')})
        self.assertEqual((items['ai_level']['what'], items['rule']['question']), ('Robin Example', 'availability'))
        self.assertFalse(items['level']['can_back'])  # the security level follows from its settings: no Put back
        stored = (backup.folder(self.snap) / backup_review.REVIEW_NAME).read_text()
        self.assertNotIn('Robin', stored)  # names are read when shown, never kept
        self.assertNotIn(self.ai, json.dumps(self.review()))
        self.assertTrue(backup_review.settle(self.snap, self.restored, self.snap_config, items['ai_level']['id'], 'back',
                                             fleet=self.fleet(self.restored, self.config_after())))
        self.assertTrue(backup_review.settle(self.snap, self.restored, self.snap_config, items['rule']['id'], 'keep'))
        self.assertEqual(self.one('SELECT level FROM ai_connections WHERE id=?', (self.ai,)), 'draft')
        self.assertEqual(self.one("SELECT rule FROM fleet_rules WHERE fleet=? AND member_id='*' AND kind='availability'", (FAMILY,)), 'ask')
        self.assertEqual([i['setting'] for i in self.review()], ['level'])
        self.assertFalse(backup_review.settle(self.snap, self.restored, self.snap_config, items['rule']['id'], 'keep'))

    def test_a_setting_put_back_goes_through_its_own_setter(self):
        self.snapshot()
        self.save(lambda c: c.update(prepare_ahead=True))
        self.restored = machine_main.Store(self.snap)
        backup_review.add(self.snap, [{'kind': 'machine', 'ref': 'config', 'setting': 'self_fix_auto', 'now': 'off', 'back': 'on'},
                                      {'kind': 'board', 'ref': str(self.board), 'setting': 'follow_ups_auto', 'now': 'off', 'back': 'on'},
                                      {'kind': 'machine', 'ref': 'learnings', 'setting': 'auto', 'now': 'off', 'back': 'on'}], 'restricted')
        with self.restored.connect() as db:
            follow_ups.save(db, 'board', self.board, {'on': True, 'auto': False}, NOW.isoformat())
        for item in self.review():
            self.assertTrue(item['can_back'])
            backup_review.settle(self.snap, self.restored, self.snap_config, item['id'], 'back')
        self.assertIs(self.config_after()['self_fix_auto'], True)
        self.assertTrue(json.loads(self.one("SELECT settings FROM follow_up_rules WHERE scope='board'"))['auto'])
        self.assertEqual(self.one("SELECT value FROM team_learning_prefs WHERE key='auto'"), 'on')
        self.assertEqual(self.review(), [])


if __name__ == '__main__':
    unittest.main()
