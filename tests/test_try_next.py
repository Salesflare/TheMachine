"""Try next (machine/app/try_next.py): one feature to try, never without its signal, never in setup's first weeks,
at most one every few days, not on a busy day, never again after Try it or Not for me, off from Settings, a holdout that
shows nothing, What's new entries that name their feature joining by themselves, and never Included AI. Fake data only."""
import datetime as dt
import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import assistant as a
import machine.actions as machine_actions
import machine.main as machine_main
from machine.bot import jobs as bot_jobs
from machine.routines import core as routines
from machine.app import try_next
from machine.owner_error import OwnerError

UTC = dt.timezone.utc
ROOT = Path(__file__).resolve().parent.parent
REAL_ENTRIES = list(try_next.whats_new.ENTRIES)
NOW = dt.datetime(2026, 12, 10, 12, 0, tzinfo=UTC)
WN = [{'id': 'old-big', 'date': '2026-10-01', 'weight': 3, 'title': 'A big thing', 'text': 'It does a lot.', 'feature': 'routines',
       'action': {'label': 'Open', 'run': 'go-routines'}, 'art': 'routines'},
      {'id': 'old-small', 'date': '2026-10-02', 'weight': 2, 'title': 'A small thing', 'text': 'It does a little.',
       'action': {'label': 'Open', 'run': 'go-routines'}, 'art': 'routines'},
      {'id': 'included', 'date': '2026-10-03', 'weight': 3, 'title': 'Included AI for all', 'text': 'Use Included AI.',
       'action': {'label': 'Open', 'run': 'go-settings-model'}, 'art': 'routines'},
      {'id': 'unnamed', 'date': '2026-10-05', 'weight': 3, 'title': 'No feature', 'text': 'Nothing says who uses it.',
       'action': {'label': 'Open', 'run': 'go-routines'}, 'art': 'routines'},
      {'id': 'desk', 'date': '2026-10-04', 'weight': 3, 'title': 'Desktop', 'text': 'On your desktop.', 'feature': 'desktop-app',
       'action': {'label': 'Open', 'run': 'go-settings-apps'}, 'art': 'routines'}]


class TryNext(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = a.Store(Path(temp.name) / 'events.sqlite')
        self.config = {'accounts': [{'id': 'me-gmail', 'service': 'gmail', 'email': 'sam@example.org'}]}
        self.n = 0
        patch = mock.patch.object(try_next.whats_new, 'ENTRIES', [])
        patch.start()
        self.addCleanup(patch.stop)
        self.group('shown')
        self.onboarded(NOW - dt.timedelta(days=40))

    def run_sql(self, sql, *args):
        with self.store.connect() as db:
            db.execute(sql, args)

    def onboarded(self, when):
        self.run_sql("INSERT OR REPLACE INTO milestones(name,at) VALUES('first_dig_done',?)", when.isoformat())

    def group(self, which):
        with self.store.connect() as db:
            try_next.ensure(db)
        self.run_sql('INSERT OR REPLACE INTO try_state(name,value,at) VALUES(?,?,?)', try_next.GROUP, which, NOW.isoformat())

    def event(self, kind, n=1, days_ago=1, **metadata):
        when = (NOW - dt.timedelta(days=days_ago)).isoformat()
        with self.store.connect() as db:
            for _ in range(n):
                self.n += 1
                db.execute('INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) VALUES(?,?,?,?,?,?,?,?,?)',
                           ('me', f's{self.n}', kind, when, 'x', 'x', json.dumps(metadata), 'h', when))

    def todos(self, n, at):
        with self.store.connect() as db:
            for _ in range(n):
                self.n += 1
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,created_at) VALUES(?,?,'A to-do','','[]','[]',?)",
                           (f't{self.n}', f'd{self.n}', at.isoformat()))

    def phone(self, platform='fcm'):
        with self.store.connect() as db:
            db.execute('CREATE TABLE IF NOT EXISTS notify_app_devices(id TEXT PRIMARY KEY,platform TEXT NOT NULL,label TEXT NOT NULL,created_at TEXT NOT NULL,gone_at TEXT)')
            db.execute('INSERT INTO notify_app_devices(id,platform,label,created_at) VALUES(?,?,?,?)', ('p' + platform, platform, 'Phone', NOW.isoformat()))

    def pick(self, current=NOW, config=None):
        return try_next.pick_step(self.store, config or self.config, current)

    def view(self, current=NOW):
        got = try_next.view(self.store, current)
        if got:  # the dashboard reports it drew it
            try_next.answer(self.store, got['id'], 'seen', current)
        return got

    def test_no_signal_no_suggestion(self):
        self.event('gmail.message', 5)
        self.assertIsNone(self.pick())
        self.assertIsNone(self.view())

    def test_heavy_chats_without_the_app_get_the_phone_app(self):
        self.event('whatsapp.message', 25)
        self.assertEqual(self.pick(), 'phone-app')
        shown = self.view()
        self.assertEqual(shown['id'], 'phone-app')
        self.assertEqual(shown['title'], 'Get the phone app? 25 chat messages came in this week.')
        self.assertTrue(shown['href'].startswith('https://'))

    def test_a_feature_in_use_is_never_suggested(self):
        self.event('whatsapp.message', 25)
        self.phone()
        self.assertIsNone(self.pick())

    def test_a_watch_on_an_android_phone_without_the_watch_app(self):
        self.phone('fcm')
        self.event('android.notification', 1, days_ago=10, package_name='com.samsung.android.app.watchmanager')
        self.assertEqual(self.pick(), 'watch-app')
        self.assertEqual(self.view()['title'], 'Add a to-do from your watch? The Machine has a Wear OS app.')

    def test_chatgpt_used_a_lot_but_not_connected(self):
        self.event('browser.visit', 12, host='chatgpt.com')
        self.assertEqual(self.pick(), 'chatgpt')
        self.assertEqual(self.view(), {'id': 'chatgpt', 'title': 'Use your Machine in ChatGPT? 12 visits to ChatGPT this week.',
                                       'icon': 'ai', 'run': 'go-settings-apps', 'focus': '[data-ai-app~="chatgpt"]',
                                       'setup_until': (NOW - dt.timedelta(days=40) + dt.timedelta(days=7)).isoformat()})

    # Most Machines have only mail and a calendar: every catalog feature has a reason found there
    def mail(self, n, sender, days_ago=1):
        self.event('gmail.message', n, days_ago=days_ago, **{'from': sender})

    def test_chatgpt_from_its_makers_mail(self):
        self.mail(3, 'OpenAI <noreply@tm.openai.com>')
        self.assertEqual(self.pick(), 'chatgpt')
        self.assertEqual(self.view()['title'], 'Use your Machine in ChatGPT? 3 emails from OpenAI this month.')

    def test_a_look_alike_domain_is_no_maker(self):
        self.mail(3, 'Deals <offers@notopenai.com>')
        self.assertIsNone(self.pick())

    def test_the_phone_app_from_the_to_dos_mail_brings(self):
        self.todos(12, NOW - dt.timedelta(days=2))
        self.assertEqual(self.pick(), 'phone-app')
        self.assertEqual(self.view()['title'], 'Your to-dos on your phone? 12 new ones this week.')

    def test_the_watch_app_from_a_watch_account_mail(self):
        self.phone('fcm')
        self.mail(1, 'Fitbit <no-reply@fitbit.com>', days_ago=12)
        self.assertEqual(self.pick(), 'watch-app')

    def test_the_slack_bot_from_slacks_notification_mails(self):
        self.config = {**self.config, 'slack_bot': True, 'accounts': [*self.config['accounts'], {'id': 's', 'service': 'slack'}]}
        self.mail(12, 'Slack <notification@slack.com>')
        self.assertEqual(self.pick(), 'slack-bot')
        self.assertEqual(self.view()['title'], 'Ask The Machine in Slack? 12 emails from Slack this week.')

    def test_never_the_slack_bot_to_someone_who_asked_it_something(self):
        self.config = {**self.config, 'slack_bot': True, 'accounts': [*self.config['accounts'], {'id': 's', 'service': 'slack'}]}
        self.mail(12, 'Slack <notification@slack.com>')
        with self.store.connect() as db:  # a question there is no decision on a to-do
            bot_jobs.ensure(db)
            db.execute("INSERT INTO bot_jobs(id,fleet,conversation,kind,state,body,created_at,expires_at) VALUES('j','f','c','ask','done','{}','2026-12-18T14:28:25+00:00','2026-12-18T15:28:25+00:00')")
        self.assertNotEqual(self.pick(), 'slack-bot')

    def test_never_a_source_to_connect(self):
        # Connections' Suggested for you has video calls without their notes source: Try next leaves them to it
        self.event('calendar.event', 6, location='https://meet.google.com/abc-defg-hij')
        self.assertIsNone(self.pick())
        sig = {'phones': {'fcm': 1, 'apns': 1}, 'surfaces': {'phone_app': 9}, 'ais': set(), 'services': {'slack'}, 'chats': 50,
               'slack': 60, 'watch': 1, 'visits': dict.fromkeys(try_next.AIS, 9), 'receipts': dict.fromkeys(try_next.AIS, 9),
               'slack_mail': 20, 'watch_mail': 1, 'todos': 30, 'desktop': False, 'routines': 0, 'routine_offer': 0,
               'chrome': 0, 'slack_bot': True, 'slack_asked': 0}
        for f in try_next.CATALOG:
            go = f.get('href')
            self.assertFalse(try_next.leads_to_source(go(sig) if callable(go) else go, f.get('run')), f['id'])
        for entry in REAL_ENTRIES:
            if entry.get('feature'):
                self.assertFalse(try_next.leads_to_source(None, entry['action']['run']), entry['id'])
        connect = [{**WN[0], 'id': 'connect-it', 'action': {'label': 'Connect', 'run': 'add-connection'}}]
        with mock.patch.object(try_next.whats_new, 'ENTRIES', connect):
            self.assertIsNone(self.pick())

    def test_the_routines_tip_only_with_no_routine_and_none_waiting(self):
        with mock.patch.object(try_next.whats_new, 'ENTRIES', WN[:1]):
            with self.store.connect() as db:
                db.execute("CREATE TABLE IF NOT EXISTS routine_offers(key TEXT PRIMARY KEY,n INTEGER NOT NULL,status TEXT NOT NULL DEFAULT 'open',"
                           'created_at TEXT NOT NULL,updated_at TEXT NOT NULL,decided_at TEXT)')
                db.execute("INSERT INTO routine_offers(key,n,created_at,updated_at) VALUES('newsletters',40,?,?)", (NOW.isoformat(), NOW.isoformat()))
            self.assertIsNone(self.pick())  # Turn on Newsletter cleanup? is waiting
            self.run_sql("UPDATE routine_offers SET status='declined'")
            with self.store.connect() as db:
                routines.ensure(db)
            self.run_sql("INSERT INTO routines(id,name,instructions,rule,anchor,at,state,created_at,updated_at) "
                         "VALUES('r1','Weekly report','x','{}','2026-12-01','09:00','suggested',?,?)", NOW.isoformat(), NOW.isoformat())
            self.assertIsNone(self.pick())  # Routines' Suggested has one
            self.run_sql('DELETE FROM routines')
            self.assertEqual(self.pick(), 'wn-old-big')

    def test_from_the_day_after_the_first_look_held_back_while_setup_is_open_for_a_week(self):
        self.onboarded(NOW - dt.timedelta(hours=5))
        self.event('whatsapp.message', 25)
        self.assertIsNone(self.pick())
        self.onboarded(NOW - dt.timedelta(days=1))
        self.assertEqual(self.pick(), 'phone-app')
        # the dashboard keeps it back while the setup to-do is open, until a week after the first look (try-next.js)
        self.assertEqual(self.view()['setup_until'], (NOW + dt.timedelta(days=6)).isoformat())

    def test_at_most_one_every_three_days(self):
        self.event('whatsapp.message', 25)
        self.event('browser.visit', 12, host='chatgpt.com')
        self.assertEqual(self.pick(), 'phone-app')
        self.view()
        self.assertIsNone(self.pick(NOW + dt.timedelta(days=1)))
        self.assertIsNone(self.pick(NOW + dt.timedelta(days=2)))
        self.assertEqual(self.pick(NOW + dt.timedelta(days=3)), 'chatgpt')

    def test_once_a_day_and_only_that_day(self):
        self.event('whatsapp.message', 25)
        self.pick()
        self.assertIsNone(self.pick(NOW + dt.timedelta(hours=1)))
        self.assertIsNotNone(self.view())
        self.assertIsNone(self.view(NOW + dt.timedelta(days=1)))

    def test_not_for_me_and_try_it_are_final_later_waits(self):
        self.event('whatsapp.message', 25)
        self.event('browser.visit', 12, host='chatgpt.com')
        self.pick()
        self.view()
        try_next.answer(self.store, 'phone-app', 'never', NOW)
        self.assertIsNone(self.view())
        self.assertEqual(self.pick(NOW + dt.timedelta(days=3)), 'chatgpt')
        self.view(NOW + dt.timedelta(days=3))
        try_next.answer(self.store, 'chatgpt', 'later', NOW + dt.timedelta(days=3))
        self.assertIsNone(self.pick(NOW + dt.timedelta(days=6)))  # Later: not within 30 days, and Not for me never
        self.event('browser.visit', 12, days_ago=-33, host='chatgpt.com')  # still opened a lot that week
        self.assertEqual(self.pick(NOW + dt.timedelta(days=34)), 'chatgpt')
        with self.assertRaises(ValueError):
            try_next.answer(self.store, 'chatgpt', 'maybe')

    def test_left_alone_comes_back_once_at_most(self):
        self.event('whatsapp.message', 25)
        self.pick()
        self.view()
        self.assertIsNone(self.pick(NOW + dt.timedelta(days=10)))
        self.event('whatsapp.message', 25, days_ago=-30)
        self.assertEqual(self.pick(NOW + dt.timedelta(days=31)), 'phone-app')
        self.event('whatsapp.message', 25, days_ago=-69)
        self.view(NOW + dt.timedelta(days=31))
        self.assertIsNone(self.pick(NOW + dt.timedelta(days=70)))

    def test_a_busy_day_hides_it(self):
        self.event('whatsapp.message', 25)
        for d in range(1, 15):
            self.todos(2, NOW - dt.timedelta(days=d))
        self.pick()
        self.todos(6, NOW - dt.timedelta(hours=1))
        self.assertIsNone(self.view())

    def test_a_usual_day_shows_it(self):
        self.event('whatsapp.message', 25)
        for d in range(1, 15):
            self.todos(8, NOW - dt.timedelta(days=d))
        self.todos(6, NOW - dt.timedelta(hours=1))
        self.pick()
        self.assertIsNotNone(self.view())

    def test_off_in_settings(self):
        self.event('whatsapp.message', 25)
        try_next.set_on(self.store, False)
        self.assertIsNone(self.pick())
        try_next.set_on(self.store, True)
        self.assertEqual(self.pick(), 'phone-app')
        try_next.set_on(self.store, False)
        self.assertIsNone(self.view())

    def test_the_holdout_shows_nothing_and_counts(self):
        self.group('held')
        self.event('whatsapp.message', 25)
        self.assertEqual(self.pick(), 'phone-app')
        self.assertIsNone(self.view())
        self.phone()
        self.pick(NOW + dt.timedelta(days=3))
        with self.store.connect() as db:
            report = try_next.report(db)
        self.assertEqual(report['held'], {'picks': 1, 'tried': 0, 'never': 0, 'later': 0, 'adopted': 1})
        self.assertEqual(report['shown']['picks'], 0)

    def test_whats_new_entries_join_by_themselves_never_included_ai(self):
        with mock.patch.object(try_next.whats_new, 'ENTRIES', WN):
            self.assertEqual(self.pick(), 'wn-desk')
            self.assertEqual(self.view()['title'], 'Desktop')
            self.run_sql('DELETE FROM try_log')
            self.run_sql("INSERT INTO milestones(name,at) VALUES('desktop_app',?)", NOW.isoformat())
            self.assertEqual(self.pick(), 'wn-old-big')  # the desktop app is used; weight 2 and Included AI never
            with self.store.connect() as db:
                found = [fid for fid, _ in try_next.candidates(db, self.config, NOW)]
        self.assertNotIn('wn-included', found)
        self.assertNotIn('wn-old-small', found)
        self.assertNotIn('wn-unnamed', found)  # without its feature nothing says it isn't in use already

    def test_every_whats_new_feature_is_a_catalog_feature(self):
        for entry in REAL_ENTRIES:
            if entry.get('feature'):
                self.assertIn(entry['feature'], try_next.BY_ID, entry['id'])
        self.assertIn('routines', try_next.BY_ID)

    def test_every_target_lands_where_it_is_offered(self):
        # Try it opens a page, or a help page or a store; with a focus, the row on that page that offers the feature.
        # Every catalog feature and every What's new entry that can join: its command exists, and its row is drawn by
        # that page's own code. A Try it that opens a page without the thing on it (Le Chat on an Apps tab with only
        # ChatGPT and Claude) fails here.
        keys = (ROOT / 'dashboard/shell-keys.js').read_text()
        tabs = re.findall(r"\['([a-z]+)','[^']+'\]", re.search(r'const SETTINGS_TABS=\[(.*?)\];', (ROOT / 'dashboard/settings-shared.js').read_text()).group(1))
        commands = set(re.findall(r"\{id:'([a-z-]+)'", keys)) | {'go-settings-' + t for t in tabs}
        # the code that draws what each command opens
        pages = {'go-settings-apps': ('dashboard/settings-ai.js', 'dashboard/settings-apps.js', 'dashboard/settings-panels.html'),
                 'go-connections-chat': ('dashboard/connections-slack-bot.js',)}
        sites = ('https://themachine.computer/app', try_next.CHROME_EXTENSION)  # the phone's store by device; the extension's store page
        targets = [(f['id'], try_next.target(f)) for f in try_next.CATALOG if 'title' in f]
        targets += [(e['id'], try_next.wn_target(e)) for e in REAL_ENTRIES if e.get('weight') == 3 and e.get('feature') and e.get('action')]
        self.assertIn('le-chat', dict(targets))
        for fid, go in targets:
            with self.subTest(fid):
                self.assertEqual(bool(go.get('run')) + bool(go.get('href')), 1, go)
                if go.get('href'):
                    help_page = re.fullmatch(r'https://themachine\.computer/help/([a-z0-9-]+)(?:#([a-z0-9-]+))?', go['href'])
                    if not help_page:
                        self.assertIn(go['href'], sites)
                        continue
                    text = (ROOT / 'docs/help' / (help_page[1] + '.md')).read_text()
                    if help_page[2]:
                        heads = [re.sub(r'[^a-z0-9]+', '-', h.lower()).strip('-') for h in re.findall(r'^#+ (.+)$', text, re.M)]
                        self.assertIn(help_page[2], heads)
                    continue
                self.assertIn(go['run'], commands)
                if not go.get('focus'):
                    continue
                self.assertIn(go['run'], pages, 'which code draws what it opens')
                code = ''.join((ROOT / name).read_text() for name in pages[go['run']])
                sel = re.fullmatch(r'\[([a-z-]+)(?:~="([a-z-]+)")?\]|\.([a-z-]+)', go['focus'])
                self.assertTrue(sel, go['focus'])
                attr, word, cls = sel.groups()
                if cls:
                    self.assertRegex(code, rf'class="[^"]*\b{cls}\b')
                elif word:
                    self.assertRegex(code, rf'{attr}="[^"]*\b{word}\b')
                else:
                    self.assertIn(attr + '=', code)

    def test_catalog_signals_come_before_whats_new(self):
        self.event('browser.visit', 12, host='claude.ai')
        with mock.patch.object(try_next.whats_new, 'ENTRIES', WN):
            self.assertEqual(self.pick(), 'claude')

    def test_only_the_owner_on_the_dashboard(self):
        self.assertIn('try_answer', machine_actions.DASHBOARD_ACTIONS)
        self.assertIn('try_setting', machine_actions.OWNER_ACTIONS)
        app = object.__new__(machine_main.App)
        app.store, app.config = self.store, self.config
        with self.assertRaises(OwnerError):
            app.action('try_setting', {'on': False})
        self.assertEqual(app.action('try_setting', {'on': False}, owner_dashboard=True), {'try_next': None, 'try_next_on': False})


if __name__ == '__main__':
    unittest.main()
