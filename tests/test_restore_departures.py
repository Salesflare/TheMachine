"""A restore never brings back a connection, a Work Fleet's company data or an exclusion rule the owner took away
after the backup (backup.apply_journal, the journal's connection, Fleet and exclusion lists): one Machine is copied
(the snapshot), then the owner leaves a Work Fleet, removes a connection or adds an exclusion, and the copy with the
journal of the Machine at its loss applied must not have it back. Made-up data only, in a temporary folder."""
import datetime as dt
import json
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from pinned import pinned
from test_assistant import event

import backup
import fleet
import grant_history
import machine.main as machine_main
import onboarding
import work_removal

NOW = dt.datetime(2026, 11, 29, 9, 0, tzinfo=dt.timezone.utc)
LEFT, STAYS = 'fl_' + 'a' * 16, 'fl_' + 'b' * 16
WORK = {'id': 'work', 'service': 'gmail', 'email': 'sam@acme.example', 'boundary': 'work:Acme Rockets', 'boundary_by': 'owner',
        'credential': 'work-token'}
OTHER = {'id': 'other', 'service': 'gmail', 'email': 'sam@initech.example', 'boundary': 'work:Initech', 'boundary_by': 'owner'}
HOME = {'id': 'home', 'service': 'gmail', 'email': 'sam@home.example', 'boundary': 'personal:Home'}
SPARE = {'id': 'spare', 'service': 'gmail', 'email': 'spare@home.example'}
RULE = {'from': ['news@lists.example']}


class Departures(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        pin = pinned(NOW)
        pin.__enter__()
        self.addCleanup(pin.__exit__, None, None, None)
        self.tmp = Path(temp.name)
        self.db = self.tmp / 'old' / 'events.sqlite'
        self.db.parent.mkdir()
        self.config_path = self.db.with_name('config.json')
        self.token = self.db.with_name('work-token.env')
        self.token.write_text('made-up\n')
        self.config = {'database': str(self.db), 'credentials': {'work-token': str(self.token)},
                       'accounts': [dict(WORK), dict(OTHER), dict(HOME), dict(SPARE)]}
        onboarding.save(self.config_path, self.config)
        self.store = machine_main.Store(self.db)
        for account in ('work', 'other', 'home', 'spare'):
            self.store.commit_page(account, {}, [event(account=account, source=account + '-1')])
        with self.store.connect() as db:
            fleet.ensure(db)
            grant_history.ensure(db)
        with self.store.connect() as db:
            db.execute("INSERT INTO fleet_meta(key,value) VALUES('directory',?)",
                       (json.dumps({'fleets': [{'id': LEFT, 'kind': 'work', 'name': 'Acme Rockets'}, {'id': STAYS, 'kind': 'work', 'name': 'Initech'}]}),))
            grant_history.meta_saved(db, 'directory')

    def snapshot(self):
        self.snap = self.tmp / 'snap' / 'events.sqlite'
        self.snap.parent.mkdir()
        with closing(sqlite3.connect(self.db)) as source, closing(sqlite3.connect(self.snap)) as target:
            source.backup(target)
        config = json.loads(self.config_path.read_text())
        config['database'] = str(self.snap)
        self.snap_config = self.snap.with_name('config.json')
        self.snap_config.write_text(json.dumps(config))
        self.snap_token = self.snap.with_name('work-token.env')
        self.snap_token.write_text('made-up\n')
        config['credentials'] = {'work-token': str(self.snap_token)}
        self.snap_config.write_text(json.dumps(config))

    def journal(self, config=True):
        with self.store.connect() as db:
            return json.loads(json.dumps(backup.journal(db, NOW, onboarding.load(self.config_path) if config else None)))

    def restore(self, found=None):
        found = self.journal() if found is None else found
        self.restored = machine_main.Store(self.snap)
        return backup.apply_journal(self.restored, self.snap_config, found, self.tmp / 'workspace')

    def accounts(self):
        return [a['id'] for a in json.loads(self.snap_config.read_text())['accounts']]

    def count(self, sql, args=()):
        with self.restored.connect() as db:
            return db.execute(sql, args).fetchone()[0]

    def leave(self):
        work_removal.remove(self.config_path, domains=['acme.example'], store=self.store, fleet_id=LEFT)

    def test_a_work_fleet_left_after_the_backup_takes_its_company_data_again(self):
        self.snapshot()
        self.leave()
        done = self.restore()
        self.assertEqual(self.accounts(), ['other', 'home', 'spare'])
        self.assertEqual(done['connections'], 1)
        self.assertEqual(self.count("SELECT count(*) FROM events WHERE account_id='work'"), 0)
        self.assertEqual(self.count("SELECT count(*) FROM events WHERE account_id IN ('other','home','spare')"), 3)
        self.assertFalse(self.snap_token.exists())  # its own sign-in goes with it
        self.assertNotIn('work-token', json.loads(self.snap_config.read_text()).get('credentials') or {})
        # what the Fleet left allowed goes, another Work Fleet's stays
        self.assertEqual(self.count("SELECT count(*) FROM grant_history WHERE target_id=? OR account_id='work'", (LEFT,)), 0)
        self.assertGreater(self.count('SELECT count(*) FROM grant_history WHERE target_id=?', (STAYS,)), 0)

    def test_a_connection_removed_keeps_its_messages_as_a_removal_does(self):
        self.snapshot()
        onboarding.disconnect(self.config_path, 'spare')
        with self.store.connect() as db:
            db.execute("DELETE FROM grant_history WHERE account_id='spare'")  # even when its history says nothing
        done = self.restore()
        self.assertNotIn('spare', self.accounts())
        self.assertEqual(done['connections'], 1)
        self.assertEqual(self.count("SELECT count(*) FROM events WHERE account_id='spare'"), 1)  # a removal keeps them

    def test_a_connection_added_after_the_snapshot_or_a_journal_from_before_takes_nothing(self):
        self.snapshot()
        self.save(lambda c: c['accounts'].append({'id': 'later', 'service': 'gmail', 'email': 'later@home.example'}))
        self.assertEqual(self.restore()['connections'], 0)
        self.assertEqual(self.accounts(), ['work', 'other', 'home', 'spare'])

    def test_a_journal_without_the_lists_removes_nothing(self):
        self.snapshot()
        self.leave()
        done = self.restore(self.journal(config=False))
        self.assertEqual(done['connections'], 0)
        self.assertIn('work', self.accounts())

    def save(self, change):
        config = onboarding.load(self.config_path)
        change(config)
        onboarding.save(self.config_path, config)

    def test_an_exclusion_added_after_the_backup_is_there_again(self):
        self.snapshot()
        self.save(lambda c: (next(a for a in c['accounts'] if a['id'] == 'home').update(exclude=[RULE], excluded_terms=['newsletter']),
                             c.update(excluded_email_subjects=['^Out of office'])))
        done = self.restore()
        config = json.loads(self.snap_config.read_text())
        home = next(a for a in config['accounts'] if a['id'] == 'home')
        self.assertEqual((home['exclude'], home['excluded_terms']), ([RULE], ['newsletter']))
        self.assertIn('^Out of office', config['excluded_email_subjects'])
        self.assertGreaterEqual(done['exclusions'], 3)

    def test_an_exclusion_taken_out_later_is_kept_by_a_restore(self):
        self.save(lambda c: next(a for a in c['accounts'] if a['id'] == 'home').update(exclude=[RULE]))
        self.snapshot()
        self.save(lambda c: next(a for a in c['accounts'] if a['id'] == 'home').update(exclude=[]))
        self.assertEqual(self.restore()['exclusions'], 0)
        self.assertEqual(next(a for a in json.loads(self.snap_config.read_text())['accounts'] if a['id'] == 'home')['exclude'], [RULE])

    def test_the_lists_name_no_account_or_fleet(self):
        text = json.dumps({k: v for k, v in self.journal().items() if k in ('accounts', 'kept')})
        for needle in ('work', 'home', 'spare', 'acme', 'sam@', LEFT, STAYS):
            self.assertNotIn(needle, text)


if __name__ == '__main__':
    unittest.main()
