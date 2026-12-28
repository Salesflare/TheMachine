"""Whether a self-hosted Machine's nightly update goes in (machine/update_watch.py): a failed update or a Machine behind
brings the owner one to-do that closes itself once the update is in, and a content-free signature for the error
reports, also with error reports off for the to-do."""
import datetime as dt
import json
import subprocess
import tempfile
import types
import unittest
import unittest.mock
from pathlib import Path

from machine import error_feed
import machine.main as machine_main
from machine import update_watch
from machine.app.workers import WorkersApp
from machine.setup import service
from pinned import pinned

WHO = ['-c', 'user.name=t', '-c', 'user.email=t@example.invalid']
GATEWAY = {'id': 'openclaw-gateway', 'service': 'gateway'}
NOW = dt.datetime(2026, 12, 13, 12, 0, tzinfo=dt.timezone.utc)


def git(app, *args):
    return subprocess.run(['git', *WHO, *args], cwd=app, check=True, capture_output=True, text=True).stdout.strip()


def ago(days):
    return (NOW - dt.timedelta(days=days)).isoformat()


class UpdateWatch(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.app = Path(tmp.name).resolve() / 'app'
        self.app.mkdir()
        git(self.app, 'init', '-q', '-b', 'main')
        (self.app / 'app.py').write_text('one')
        git(self.app, 'add', '.')
        git(self.app, 'commit', '-qm', 'one')
        self.store = machine_main.Store(Path(tmp.name) / 'a.sqlite')
        self.config = {'accounts': [GATEWAY], 'app_dir': str(self.app)}

    def state(self, **state):
        (self.app / '.git' / update_watch.STATE).write_text(json.dumps(state))

    def check(self, config=None):
        return update_watch.check(config or self.config, self.app, NOW)

    def test_a_current_machine_and_a_night_without_network_are_fine(self):
        self.state(tried=ago(0.3), outcome='current', step='', current_at=ago(0.3))
        self.assertEqual(self.check(), {'status': 'current'})
        self.state(tried=ago(0.3), outcome='failed', step='fetch', current_at=ago(2))
        self.assertIsNone(self.check())  # no network one night: not known yet, only once it is behind

    def test_a_failed_update_is_told_right_away_with_its_step(self):
        self.state(tried=ago(0.3), outcome='failed', step='verify', current_at=ago(1))
        found = self.check()
        self.assertEqual((found['failed'], found['behind'], found['step']), (True, False, 'verify'))
        self.assertEqual(update_watch.signatures(found), [('UpdateFailed', 'update failed: verify')])
        title, body, _ = update_watch.card(found)
        self.assertIn('signature check', body)
        self.assertNotIn('verify', body)

    def test_behind_for_any_reason(self):
        for outcome, step, why in (('busy', '', 'busy'), ('failed', 'fetch', 'fetch'), ('failed', 'install', 'install')):
            with self.subTest(outcome=outcome, step=step):
                self.state(tried=ago(0.3), outcome=outcome, step=step, current_at=ago(8))
                found = self.check()
                self.assertTrue(found['behind'])
                self.assertEqual(found['why'], why)
        self.state(tried=ago(8), outcome='current', step='', current_at=ago(8))  # no run since: off at night, timer gone
        self.assertEqual(self.check()['why'], 'missed')

    def test_nothing_when_the_update_is_off_hosted_or_not_from_git(self):
        self.state(tried=ago(0.3), outcome='failed', step='install', current_at=ago(9))
        self.assertEqual(self.check()['status'], 'needs')
        off = {'status': 'off'}
        self.assertEqual(self.check({**self.config, 'auto_update': False}), off)
        self.assertEqual(self.check({**self.config, 'manage_url': 'https://app.example.invalid/m'}), off)
        self.assertEqual(update_watch.check(self.config, self.app / 'nowhere', NOW), off)

    def test_every_signature_is_one_an_error_report_may_carry(self):
        for step in update_watch.STEPS + ('other',):
            for why in update_watch.STEPS + ('other', 'busy', 'missed'):
                for kind, message in update_watch.signatures({'failed': True, 'behind': True, 'step': step, 'why': why}):
                    self.assertEqual(error_feed.normalize(message), message)
                    self.assertTrue(error_feed.KIND.fullmatch(kind))

    def test_a_failed_install_names_its_part_and_says_what_the_owner_can_do(self):
        says = {'deps': 'Node.js or Python', 'openclaw': 'was not found', 'config': 'settings file', 'bridge': 'did not work',
                'service': 'Restart the computer', 'health': 'tries again'}
        self.assertEqual(set(says), set(update_watch.INSTALL_PARTS.values()))
        for part, words in says.items():
            with self.subTest(part=part):
                self.state(tried=ago(0.3), outcome='failed', step='install', part=part, current_at=ago(8))
                found = self.check()
                sent = update_watch.signatures(found)
                self.assertEqual(sent, [('UpdateFailed', f'update failed: install.{part}'), ('UpdateBehind', f'update behind: install.{part}')])
                for _, message in sent:
                    self.assertEqual(error_feed.normalize(message), message)
                self.assertIn(words, update_watch.card(found)[1])
        self.state(tried=ago(0.3), outcome='failed', step='install', part='/home/someone', current_at=ago(1))
        self.assertEqual(update_watch.signatures(self.check()), [('UpdateFailed', 'update failed: install')])  # fixed words only

    def step(self):
        app = types.SimpleNamespace(config=self.config, store=self.store)
        with pinned(NOW):  # the step reads the clock: unpinned, the states made "days ago" from NOW grow older each day
            return WorkersApp.update_watch_step(app)

    def todos(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute("SELECT title, status FROM suggestions ORDER BY rowid")]

    def closed_why(self):
        with self.store.connect() as db:
            return [r[0] for r in db.execute("SELECT feedback FROM decisions ORDER BY rowid")]

    def reports(self):
        with self.store.connect() as db:
            return [tuple(r) for r in db.execute('SELECT kind, message, location, count FROM error_feed ORDER BY kind')]

    def test_an_update_that_was_cut_off_runs_again_at_the_next_start(self):
        ran = []
        with unittest.mock.patch.object(service, 'start_soon', ran.append):
            for state in ({'tried': ago(0.01)}, {'outcome': 'moved'}, {'outcome': 'failed'}, {'install_pending': False}):  # still running, by hand, over
                self.state(**{'tried': ago(0.3), 'outcome': 'moving', 'step': 'move', 'install_pending': True, 'current_at': ago(1), **state})
                self.step()
            self.assertEqual(ran, [])
            self.state(tried=ago(0.3), outcome='moving', step='move', install_pending=True, current_at=ago(1))
            self.step()
        self.assertEqual(ran, [service.UPDATE_UNIT])

    def test_one_to_do_and_one_report_per_failure_closed_once_the_update_is_in(self):
        self.state(tried=ago(0.3), outcome='failed', step='install', current_at=ago(1))
        self.step()
        self.step()  # the next hour: no second to-do, no second count
        [todo] = self.todos()
        self.assertEqual((todo['title'], todo['status']), ('The update needs a look', 'pending'))
        self.assertEqual(self.reports(), [('UpdateFailed', 'update failed: install', ':'.join(update_watch.WHERE), 1)])
        self.state(tried=ago(0.1), outcome='failed', step='install', current_at=ago(1))  # failed again the next night
        self.step()
        self.assertEqual(self.reports()[0][3], 2)
        self.assertEqual(len(self.todos()), 1)
        self.state(tried=ago(0), outcome='current', step='', current_at=ago(0))
        self.step()
        self.assertEqual([t['status'] for t in self.todos()], ['completed'])

    def test_a_night_that_tells_nothing_keeps_it_open_and_a_later_stretch_tells_again(self):
        self.state(tried=ago(3), outcome='failed', step='install', current_at=ago(4))
        self.step()
        self.state(tried=ago(2), outcome='failed', step='fetch', current_at=ago(4))  # no network that night
        self.step()
        self.state(tried=ago(1), outcome='busy', step='', current_at=ago(4))  # work running the next
        self.step()
        self.assertEqual([t['status'] for t in self.todos()], ['pending'])
        self.state(tried=ago(0.5), outcome='current', step='', current_at=ago(0.5))  # it went in
        self.step()
        self.assertEqual([t['status'] for t in self.todos()], ['completed'])
        self.assertIn('The nightly update is in.', self.closed_why())
        later = NOW + dt.timedelta(days=9)  # then nothing ran for over a week: a new to-do, not the old one's key
        found = update_watch.check(self.config, self.app, later)
        self.assertEqual((found['status'], found['behind'], found['why']), ('needs', True, 'missed'))
        self.store.update_watch_card(GATEWAY['id'], found)
        self.assertEqual([t['status'] for t in self.todos()], ['completed', 'pending'])

    def test_turning_the_update_off_closes_it_without_saying_it_went_in(self):
        self.state(tried=ago(0.3), outcome='failed', step='verify', current_at=ago(1))
        self.step()
        self.config['auto_update'] = False
        self.step()
        self.assertEqual([t['status'] for t in self.todos()], ['completed'])
        self.assertIn('The nightly update is turned off.', self.closed_why())
        self.assertNotIn('The nightly update is in.', self.closed_why())

    def test_with_error_reports_off_the_owner_still_hears(self):
        with self.store.connect() as db:
            error_feed.set_on(db, False)
        self.state(tried=ago(9), outcome='busy', step='', current_at=ago(9))
        self.step()
        self.assertEqual(len(self.todos()), 1)
        self.assertEqual(self.reports(), [])

    def test_it_leaves_other_update_notes_alone(self):
        self.store.machine_card(GATEWAY['id'], 'machine.parked_fix', 'bridge-wait:x', 'Finish installing the last update', 'b', 's', {})
        self.store.update_watch_card(GATEWAY['id'], {'status': 'current'})
        self.store.update_watch_card(GATEWAY['id'], {'status': 'off'})
        self.assertEqual([t['status'] for t in self.todos()], ['pending'])


if __name__ == '__main__':
    unittest.main()
