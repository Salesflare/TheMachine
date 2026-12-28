"""Reviews turned on while the first look runs apply without restarting the app (App.follow_config, LIVE_CONFIG): the
hosting agent's reviews on restarted it 44 s into a first look (2026-11-04). And on a new install the review worker looks
every few seconds while its first mail comes in, so the first look starts right after the AI sign-in. No Gateway."""
import datetime as dt, json, os, tempfile, unittest
from pathlib import Path
import machine.app.review as machine_app_review
import machine.app.workers as machine_app_workers
import machine.config as machine_config
import machine.main as machine_main
from machine.app import workers
import threading
import time
import timeutil
from pinned import pinned
from unittest.mock import patch


def mail(source_id, hours_ago=2):
    when = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=hours_ago)).isoformat()
    return {'account_id': 'work', 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': when, 'title': 'Hello',
            'body': 'Text', 'metadata': {'from': 'Sam <sam@example.org>', 'to': 'me@example.com', 'thread_id': source_id}, 'deleted': False}


class LiveActivation(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / 'config.json'
        self.config = {'accounts': [{'id': 'work', 'service': 'gmail'}], 'port': 8787, 'delivery_enabled': False,
                       'review_worker': {'enabled': False}}
        self.path.write_text(json.dumps(self.config))
        self.app = object.__new__(machine_main.App)
        self.app.config, self.app.config_path = dict(self.config), self.path
        self.app.config_stamp = self.path.stat().st_mtime_ns
        self.app.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite')

    def write(self, **changes):
        saved = {**json.loads(self.path.read_text()), **changes}
        before = self.path.stat().st_mtime_ns
        self.path.write_text(json.dumps(saved))
        stamp = max(before, self.path.stat().st_mtime_ns) + 1_000_000  # two writes in one tick of the file system's clock differ too
        os.utime(self.path, ns=(stamp, stamp))

    def test_reviews_on_apply_while_the_app_runs(self):
        self.assertFalse(self.app.follow_config())  # nothing changed since it started
        self.write(delivery_enabled=True, review_worker={'enabled': True}, port=9999)
        with self.assertLogs(machine_config.LOG, 'INFO'):
            self.assertTrue(self.app.follow_config())
        self.assertEqual((self.app.config['delivery_enabled'], self.app.config['review_worker']), (True, {'enabled': True}))
        self.assertEqual(self.app.config['port'], 8787)  # only the settings it can take live
        self.assertFalse(self.app.follow_config())  # once
        self.assertEqual(set(machine_app_workers.LIVE_CONFIG), {'delivery_enabled', 'review_worker', 'graph_lists', 'own_cards', 'browser_prepare'})  # the hosting agent checks for the first two

    def test_the_engine_switch_applies_and_goes_back_while_the_app_runs(self):
        self.app.store.config = self.app.config  # one and the same, as App sets it up
        with self.assertLogs(machine_config.LOG, 'INFO') as said:
            self.write(own_loop=True, own_loop_terra=True, own_loop_kinds=['preparation', 'review'], review_who_next=True)
            self.assertTrue(self.app.follow_config())
            self.assertEqual([self.app.config.get(k) for k in ('own_loop', 'own_loop_terra', 'own_loop_kinds')], [True, True, ['preparation', 'review']])
            self.assertTrue(self.app.store.own_config()['review_who_next'])  # read where a review ends too
            self.assertFalse(self.app.follow_config())
            saved = {k: v for k, v in json.loads(self.path.read_text()).items() if not k.startswith(('own_loop', 'review_who_next'))}
            self.path.write_text(json.dumps(saved))
            stamp = self.path.stat().st_mtime_ns + 5_000_000
            os.utime(self.path, ns=(stamp, stamp))
            self.assertTrue(self.app.follow_config())  # cleared: gone here too, so the next run starts in OpenClaw
        self.assertFalse([k for k in self.app.config if k.startswith(('own_loop', 'review_who_next'))])
        self.assertIn('own_loop', '\n'.join(said.output))

    def test_a_pilot_of_one_feature_goes_on_and_off_while_the_app_runs(self):
        """The hosting agent writes these without a restart: until 2026-12-26 a running app did not notice."""
        with self.assertLogs(machine_config.LOG, 'INFO'):
            for value in (True, False):
                self.write(steering=value)
                self.assertTrue(self.app.follow_config())
                self.assertEqual(self.app.config['steering'], value)

    def test_the_setting_of_a_feature_that_went_changes_nothing(self):
        """A config.json that still names it, sets it otherwise or drops it: no restart, no error, and the rest is applied."""
        for before, after in ((None, True), (True, False), (True, None), ('odd', 7)):
            running, saved = ({**json.loads(self.path.read_text()), **({} if v is None else {'meeting_practice': v})} for v in (before, after))
            self.assertEqual(workers.live_changes(running, saved), workers.live_changes(saved, saved), (before, after))
        self.write(meeting_practice=True, steering=True)
        self.assertTrue(self.app.follow_config())
        self.assertTrue(self.app.config['steering'])
        self.assertNotIn('meeting_practice', self.app.config)

    def test_an_unreadable_file_changes_nothing(self):
        self.path.write_text('{')
        stamp = self.path.stat().st_mtime_ns + 1_000_000
        os.utime(self.path, ns=(stamp, stamp))
        self.assertFalse(self.app.follow_config())
        self.assertEqual(self.app.config['review_worker'], {'enabled': False})

    def started(self):
        """Collectors the app starts, recorded instead of run."""
        self.app.stop = threading.Event()
        self.app.store.exclusions, self.app.store.owner_user_ids = {}, set()
        self.app.store.accounts = self.app.config['accounts']
        begun = []
        self.app.collector = lambda account: begun.append(account['id'])
        self.app.ability_checker = lambda account: begun.append('check:' + account['id'])
        return begun

    def test_a_new_account_starts_syncing_without_a_restart(self):
        # The account page connected Intercom and the restart after it left the Connections page on "Can't reach your
        # Machine" (2026-11-10). A new account now joins the running app: its settings, its collector, no restart.
        begun = self.started()
        self.app.config['credentials'] = {'api-token': '/keys/api'}
        intercom = {'id': 'work-intercom', 'service': 'intercom', 'transport': 'api', 'credential': 'intercom', 'boundary': 'work:Acme'}
        self.write(accounts=[*self.config['accounts'], intercom], credentials={'api-token': '/keys/api', 'intercom': '/keys/intercom'},
                   intercom_replies={'work-intercom': True})
        with self.assertLogs(machine_config.LOG, 'INFO'):
            answer = self.app.action('accounts_follow', {})
        self.assertEqual(answer, {'accounts': ['work', 'work-intercom'], 'taken': True})
        for _ in range(100):
            if begun:
                break
            time.sleep(0.01)
        self.assertEqual(begun, ['work-intercom'])
        self.assertIs(self.app.store.accounts, self.app.config['accounts'])
        self.assertEqual(self.app.config['credentials'], {'api-token': '/keys/api', 'intercom': '/keys/intercom'})
        self.assertEqual(self.app.config['intercom_replies'], {'work-intercom': True})
        self.assertEqual(self.app.action('accounts_follow', {}), {'accounts': ['work', 'work-intercom'], 'taken': True})
        time.sleep(0.05)
        self.assertEqual(begun, ['work-intercom'])  # once

    def test_a_changed_setting_or_a_bridge_still_restarts(self):
        # an account edited or removed is taken live now (test_live_accounts.py)
        begun = self.started()
        self.app.config['credentials'] = {'api-token': '/keys/api'}
        for change in ({'accounts': [*self.config['accounts'], {'id': 'chat', 'service': 'whatsapp'}]},  # its own process
                       {'accounts': [*self.config['accounts'], {'id': 'new', 'service': 'rss'}], 'port': 9999},  # a setting changed
                       {'accounts': [*self.config['accounts'], {'id': 'new', 'service': 'rss'}], 'credentials': {'api-token': '/keys/other'}}):
            with self.subTest(change=change):
                self.path.write_text(json.dumps({**self.config, 'credentials': {'api-token': '/keys/api'}}))
                self.write(**change)
                answer = self.app.action('accounts_follow', {})
                self.assertFalse(answer['taken'])
                self.assertEqual(answer['accounts'], ['work'])
        self.assertEqual(begun, [])
        self.assertEqual(self.app.config['port'], 8787)

    def test_a_file_being_written_is_read_again(self):
        self.started()
        self.path.write_text('{"accounts": [')
        stamp = self.path.stat().st_mtime_ns + 1_000_000
        os.utime(self.path, ns=(stamp, stamp))
        self.assertFalse(self.app.follow_config())
        self.path.write_text(json.dumps({**self.config, 'accounts': [*self.config['accounts'], {'id': 'feed', 'service': 'rss'}]}))
        os.utime(self.path, ns=(stamp, stamp))  # the same time stamp, now whole
        with self.assertLogs(machine_config.LOG, 'INFO'):
            self.assertTrue(self.app.follow_config())
        self.assertEqual([x['id'] for x in self.app.config['accounts']], ['work', 'feed'])

    def test_a_new_install_is_looked_at_often_while_its_first_mail_comes_in(self):
        self.app.config['accounts'] = []
        self.assertEqual(self.app.review_tick(), machine_app_review.REVIEW_TICK_SECONDS)  # nothing connected yet
        self.app.config['accounts'] = [{'id': 'work', 'service': 'gmail'}]
        # Just connected, its first page not in yet: already looked at often, so the first look starts as the page lands
        # (a 15 s tick set before it held the first look up to 15 s, agent users 2026-11-08)
        self.assertEqual(self.app.review_tick(), machine_app_review.FIRST_LOOK_TICK_SECONDS)
        with self.app.store.connect() as db:
            db.execute("UPDATE milestones SET at='2026-01-01T00:00:00+00:00' WHERE name='tracking_since'")
        self.assertEqual(self.app.review_tick(), machine_app_review.REVIEW_TICK_SECONDS)  # an older install: the usual pace
        with self.app.store.connect() as db:
            db.execute("UPDATE milestones SET at=? WHERE name='tracking_since'", (timeutil.now(),))
        self.app.store.commit_page('work', {}, [mail('m1')])
        self.assertEqual(self.app.review_tick(), machine_app_review.FIRST_LOOK_TICK_SECONDS)  # mail is in: the first look starts at once
        self.app.config['review_worker'] = {'enabled': False, 'first_look': False}
        self.assertEqual(self.app.review_tick(), machine_app_review.REVIEW_TICK_SECONDS)  # turned off by the owner
        self.app.config['review_worker'] = {'enabled': True}
        with self.app.store.connect() as db:
            db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at,finished_at) VALUES('r','ok',?,?,?)", (timeutil.now(),) * 3)
        self.assertEqual(self.app.review_tick(), machine_app_review.REVIEW_TICK_SECONDS)  # it reviewed before

    def first_admission(self, ai_at, mail_at, *, enabled, model_status=True, calendar_at=None):
        self.app.config['review_worker'] = {'enabled': enabled}
        if calendar_at:
            self.app.config['accounts'].append({'id': 'cal', 'service': 'calendar'})
        start = '2026-12-16T00:00:00+00:00'
        with pinned(start) as clock:
            class Wait:
                def __init__(self):
                    self.ready = False

                def set(self):
                    self.ready = True

                def clear(self):
                    self.ready = False

                def is_set(self):
                    return clock.at.second >= 58 or bool(admitted)

                def wait(self, seconds):
                    for _ in range(seconds):
                        if self.ready:
                            break
                        clock.move(seconds=1)
                        elapsed = clock.at.second
                        if elapsed == mail_at:
                            self_store.commit_page('work', {'mode': 'bootstrap'}, [{**mail('m1'), 'occurred_at': timeutil.now()}])
                        if elapsed == ai_at:
                            app.model_check_run('fixture/model', run=object())
                        if elapsed == calendar_at:
                            self_store.commit_page('cal', {}, [{**mail('meeting'), 'account_id': 'cal',
                                                               'kind': 'calendar.event', 'occurred_at': timeutil.now()}])
                    return self.is_set()

            app, self_store = self.app, self.app.store
            app.stop = Wait()
            with patch('machine.app.review.threading.Event', Wait):
                app.watch_first_look()
            with self_store.connect() as db:
                db.execute("UPDATE milestones SET at=? WHERE name='tracking_since'", (start,))
            admitted = []
            app.batch_review_on = lambda: False
            app.preparation_gateway = lambda call: admitted.append((clock.at.second, call['action'])) or {'status': 'admitted'}
            app.model_check_kick = lambda: None  # the first check's receipt arrives at ai_at
            for name in ('profile_step', 'first_profile_step', 'orgs_backfill_step', 'share_history_step', 'roles_backlog_step',
                         'recap_step', 'still_needed_step', 'blockers_step'):
                setattr(app, name, lambda: None)
            check = {'model': 'fixture/model', 'ok': True, 'failed': 0, 'at': start}
            with patch('models.main_model', return_value='fixture/model'), patch('models.model_ready', return_value=model_status), \
                    patch('model_check.check', return_value=check) as probe, patch('machine.app.first_look.claude_signin.answered'), \
                    patch.object(app, 'background_pause', return_value=None):
                app.review_worker()
            probe.assert_called_once()
            return admitted

    def test_first_admission_on_the_first_mail_after_ai_check(self):
        self.assertEqual(self.first_admission(ai_at=49, mail_at=54, enabled=False), [(54, 'start')])

    def test_first_admission_on_the_ai_check_after_first_mail(self):
        self.assertEqual(self.first_admission(ai_at=49, mail_at=42, enabled=True), [(49, 'start')])

    def test_a_pass_starts_the_preview_even_if_model_status_is_still_reading(self):
        self.assertEqual(self.first_admission(ai_at=49, mail_at=42, enabled=False, model_status=None), [(49, 'start')])

    def test_the_first_look_waits_for_mail_when_the_calendar_syncs_first(self):
        self.assertEqual(self.first_admission(ai_at=49, mail_at=54, enabled=True, calendar_at=50), [(54, 'start')])


if __name__ == '__main__':
    unittest.main()
