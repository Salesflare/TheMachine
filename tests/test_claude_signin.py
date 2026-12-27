"""A Claude sign-in that ended (machine/claude_signin.py): read without blocking the poll, said on Needs you with the
one step that signs in again, and told once on the phone, in Telegram and by email (machine/app/ai_signin.py)."""
import datetime as dt
import json
from pathlib import Path
import re
import subprocess
import tempfile
import time
import unittest
from unittest import mock

import assistant
import i18n
from machine import claude_signin
from machine.app import ai_signin
from machine.app import status as machine_app_status

NOW = time.time()
OFF = '[Turn these emails off in Settings, Notifications](https://app.example.com/open#settings/resultmail)'


def iso(seconds):
    return dt.datetime.fromtimestamp(NOW + seconds, dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')


def status_run(logged_in=True, ends=10 * 86400, calls=None):
    def run(command, **_):
        if calls is not None:
            calls.append(command)
        return subprocess.CompletedProcess(command, 0, json.dumps({'loggedIn': logged_in, 'authMethod': 'claude.ai', 'email': 'x@example.com',
                                                                   'subscriptionType': 'max', 'loginExpiresAt': iso(ends)}), '')
    return run


class Reading(unittest.TestCase):
    def setUp(self):
        claude_signin.reset()
        self.addCleanup(claude_signin.reset)
        self.config = {'claude': '/bin/claude'}

    def test_keeps_only_whether_the_plan_and_the_end(self):
        found = claude_signin.parse(status_run()(['x']).stdout, NOW)
        self.assertEqual(set(found), {'signed_in', 'plan', 'expires_at'})
        self.assertEqual((found['signed_in'], found['plan']), (True, 'max'))
        self.assertNotIn('example.com', json.dumps(found))
        self.assertIsNone(claude_signin.parse('not json', NOW))
        self.assertIsNone(claude_signin.parse('{"loggedIn": "yes"}', NOW))

    def test_past_its_end_it_is_signed_out_though_claude_code_still_says_logged_in(self):
        # Claude Code says loggedIn until a refresh fails; its `claude -p` then fails with "OAuth session expired"
        found = claude_signin.parse(status_run(ends=-60)(['x']).stdout, NOW)
        self.assertEqual((found['signed_in'], found['plan']), (False, None))
        self.assertFalse(claude_signin.parse(status_run(logged_in=False)(['x']).stdout, NOW)['signed_in'])

    def test_a_setup_token_sign_in_ends_when_its_end_file_says(self):
        # `claude auth status` says oauth_token without an end; the cloud's agent keeps the end and plan beside it
        with tempfile.TemporaryDirectory() as home, mock.patch.object(Path, 'home', return_value=Path(home)):
            (Path(home) / '.claude').mkdir()
            said = json.dumps({'loggedIn': True, 'authMethod': 'oauth_token', 'apiProvider': 'firstParty', 'loginExpiresAt': None})
            self.assertEqual(claude_signin.parse(said, NOW), {'signed_in': True, 'plan': None, 'expires_at': None})
            self.assertIsNone(claude_signin.stamp())
            ends = Path(home) / '.claude' / claude_signin.TOKEN_ENDS
            ends.write_text(json.dumps({'expires_at': iso(2.5 * 86400)[:19] + 'Z', 'plan': 'max'}))
            found = claude_signin.parse(said, NOW)
            self.assertEqual((found['signed_in'], found['plan'], claude_signin.days_left(found, NOW)), (True, 'max', 2))
            self.assertEqual(claude_signin.stamp(), int(ends.stat().st_mtime))  # a new token is a new sign-in
            ends.write_text(json.dumps({'expires_at': iso(-60)[:19] + 'Z', 'plan': 'max'}))
            self.assertEqual(claude_signin.parse(said, NOW)['signed_in'], False)
            ends.write_text('[1]')
            self.assertEqual(claude_signin.parse(said, NOW)['expires_at'], None)
            # a /login sign-in keeps its own end, whatever the file says
            self.assertEqual(claude_signin.parse(status_run(ends=10 * 86400)(['x']).stdout, NOW)['expires_at'], iso(10 * 86400)[:19] + '+00:00')

    def test_days_left_only_within_three_days(self):
        def left(seconds):
            return claude_signin.days_left(claude_signin.parse(status_run(ends=seconds)(['x']).stdout, NOW), NOW)
        self.assertIsNone(left(10 * 86400))
        self.assertEqual(left(2.5 * 86400), 2)
        self.assertEqual(left(30 * 3600), 1)
        self.assertEqual(left(3600), 0)
        self.assertIsNone(left(-60))

    def test_read_at_most_hourly_while_signed_in_and_again_after_a_failed_check(self):
        calls, clock = [], [1000.0]
        run = status_run(calls=calls)
        self.assertTrue(claude_signin.read(self.config, run, lambda: clock[0])['signed_in'])
        clock[0] += 600
        claude_signin.read(self.config, run, lambda: clock[0])
        self.assertEqual(len(calls), 1)
        claude_signin.stale()  # the AI failed its check (first_look.model_check_run)
        claude_signin.read(self.config, run, lambda: clock[0])
        self.assertEqual(len(calls), 2)
        clock[0] += 3600
        claude_signin.read(self.config, run, lambda: clock[0])
        self.assertEqual(len(calls), 3)

    def test_the_poll_never_waits_on_claude_code(self):
        started = []

        def run(command, **_):
            started.append(command)
            return status_run(ends=-60)(command)
        with mock.patch('threading.Thread') as thread:
            self.assertIsNone(claude_signin.read(self.config, run, wait=False))
        self.assertEqual(started, [])  # only the background thread runs it
        thread.return_value.start.assert_called_once()


SIGNED_OUT_TEXTS = ('Failed to authenticate: OAuth session expired and could not be refreshed',  # 2026-11-27, Claude Code 2.1
                    'Not logged in · Please run /login', 'OAuth token has expired. Please obtain a new token',
                    'OAuth token has been revoked')
OTHER_TEXTS = ('No API key found for provider "anthropic".', 'No answer within 60 seconds.', 'Overloaded', 'The model gave an empty answer.')


class SaidSignedOut(unittest.TestCase):
    """A refresh that failed before the sign-in's end: Claude Code's `claude -p` says so while `claude auth status`
    still says loggedIn with a later end (it only looks for a token)."""
    def setUp(self):
        claude_signin.reset()
        self.addCleanup(claude_signin.reset)

    def test_claude_codes_words_for_a_sign_in_it_cant_use(self):
        for text in SIGNED_OUT_TEXTS:
            self.assertTrue(claude_signin.said_signed_out(text), text)
        for text in OTHER_TEXTS + (None, ''):
            self.assertFalse(claude_signin.said_signed_out(text), text)

    def test_the_review_runner_names_the_same_words_auth_failed(self):
        source = (Path(__file__).parent.parent / 'helpers' / 'preparation-run.mjs').read_text()
        pattern = next(line for line in source.splitlines() if line.rstrip().endswith("/i,'auth_failed'],"))
        runner = re.compile(pattern.strip()[2:-len("/i,'auth_failed'],")].replace('\\/', '/'), re.I)
        for text in SIGNED_OUT_TEXTS:
            self.assertTrue(runner.search(text), text)

    def test_a_refusal_counts_as_signed_out_until_a_new_sign_in_or_a_check_that_passes(self):
        config, stamp = {'claude': '/bin/claude'}, [100]
        with mock.patch.object(claude_signin, 'stamp', side_effect=lambda: stamp[0]):
            self.assertTrue(claude_signin.read(config, status_run())['signed_in'])
            claude_signin.refused()
            found = claude_signin.read(config, status_run())
            self.assertEqual((found['signed_in'], found['plan']), (False, None))
            self.assertIsNone(claude_signin.days_left(found, NOW))
            self.assertEqual(ai_signin.lapse(found), found['expires_at'])  # told once for this sign-in
            claude_signin.answered()
            self.assertTrue(claude_signin.read(config, status_run())['signed_in'])
            claude_signin.refused()
            stamp[0] = 200  # signed in again: Claude Code wrote its credentials
            self.assertTrue(claude_signin.read(config, status_run())['signed_in'])


class NeedsYou(unittest.TestCase):
    def setUp(self):
        claude_signin.reset()
        self.addCleanup(claude_signin.reset)
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        path = Path(folder.name, 'openclaw.json')
        path.write_text(json.dumps({'agents': {'defaults': {'model': 'claude-cli/claude-opus-5-5'}}}))
        self.config = {'claude': '/bin/claude', 'openclaw_config': str(path)}

    def item(self, ends=10 * 86400, logged_in=True, manage='https://app.example.com/setup'):
        claude_signin.read(self.config, status_run(logged_in, ends))
        return machine_app_status.claude_signin_item(self.config, manage)

    def test_signed_out_says_so_with_sign_in_again(self):
        item = self.item(ends=-60)
        self.assertEqual(item['id'], 'claude-signed-out')
        self.assertEqual(item['text'], 'Claude is signed out, so nothing new gets checked or prepared.')
        self.assertEqual((item['url'], item['action']), ('https://app.example.com/setup?step=model#model', 'Sign in again'))
        self.assertEqual(item['sheet'], 'claude')
        self.assertTrue(item['stay'])  # through a new owner's hello too: nothing works without it
        claude_signin.reset()
        self.assertEqual(self.item(ends=-60, manage='')['action'], 'Run: claude auth login')

    def test_a_check_that_said_signed_out_says_so_while_claude_code_still_says_logged_in(self):
        self.assertIsNone(self.item())
        claude_signin.refused()  # first_look.model_check_run: "OAuth session expired and could not be refreshed"
        self.assertEqual(self.item()['id'], 'claude-signed-out')

    def test_three_days_ahead_too_and_nothing_while_it_holds(self):
        self.assertEqual(self.item(ends=3600)['text'], 'Your Claude sign-in ends today.')
        claude_signin.reset()
        self.assertEqual(self.item(ends=30 * 3600)['id'], 'claude-signin-ends')
        self.assertNotIn('stay', self.item(ends=30 * 3600))  # it still works: after the hello
        claude_signin.reset()
        self.assertIsNone(self.item())

    def test_only_on_the_claude_cli_route(self):
        Path(self.config['openclaw_config']).write_text(json.dumps({'agents': {'defaults': {'model': 'openai/gpt-6-astra'}}}))
        self.assertIsNone(self.item(ends=-60))

    def test_needs_you_has_it(self):
        claude_signin.read(self.config, status_run(ends=-60))
        with mock.patch.object(machine_app_status, 'main_model', return_value=None):
            items = machine_app_status.needs_you({**self.config, 'accounts': [], 'manage_url': 'https://app.example.com/setup'})
        self.assertIn('claude-signed-out', [i['id'] for i in items])


class ToldOnce(unittest.TestCase):
    def setUp(self):
        claude_signin.reset()
        self.addCleanup(claude_signin.reset)
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        path = Path(folder.name, 'openclaw.json')
        path.write_text(json.dumps({'agents': {'defaults': {'model': 'claude-cli/claude-opus-5-5'}}}))
        self.app = mock.Mock()
        self.app.config = {'claude': '/bin/claude', 'openclaw_config': str(path), 'manage_url': 'https://app.example.com/setup',
                           'telegram_owner': '1', 'database': str(Path(folder.name, 'a.sqlite'))}
        self.app.store = assistant.Store(self.app.config['database'])
        self.app.notify_on.return_value = True
        self.app.notify_mail_target.return_value = ('https://cp.example/api/fleet', 'token')
        self.pushes, self.telegrams, self.mails = [], [], []
        reach = mock.patch.object(ai_signin, 'push_reach', return_value=([{'endpoint': 'x'}], 1))
        reach.start()
        self.addCleanup(reach.stop)
        self.noon = dt.datetime.now().astimezone().replace(hour=12, minute=0)

    def step(self, when=None):
        return ai_signin.step(self.app, when or self.noon, push=lambda *a, **k: self.pushes.append((a, k)) or [{'status': 201}],
                              telegram=lambda config, message: self.telegrams.append(message),
                              mail=lambda *a, **k: self.mails.append((a, k)) or True)

    def test_a_lapse_is_told_once_on_the_phone_in_telegram_and_by_email(self):
        claude_signin.read(self.app.config, status_run(ends=-60))
        self.assertEqual(self.step(), ['push', 'telegram', 'email'])
        payload = self.pushes[0][0][3]
        self.assertEqual((payload['title'], payload['url']), ('Claude is signed out', 'https://app.example.com/open#signin-ai=claude'))
        self.assertEqual(ai_signin.push_url({**self.app.config, 'dashboard_host': 'machine.example'}, 'claude'),
                         'https://machine.example/#signin-ai=claude')  # straight to its own dashboard, so into the phone's app
        body = 'Nothing new gets checked or prepared until you sign in again.'
        self.assertEqual((payload['body'], payload['_body']), (body, body))
        self.assertEqual(self.pushes[0][1]['kind'], 'result')
        self.assertEqual(self.telegrams[0]['buttons'], [[{'text': 'Sign in again', 'url': 'https://app.example.com/open#signin-ai=claude'}]])
        (url, token, subject, text), kw = self.mails[0]
        self.assertEqual((url, token, subject), ('https://cp.example/api/fleet', 'token', 'Claude is signed out'))
        self.assertEqual(text.split('\n\n'), ['Claude is signed out', body, 'Sign in again: https://app.example.com/open#signin-ai=claude', OFF])
        self.assertRegex(kw['delivery'], r'^[0-9a-f]{32}$')  # the control plane sends it once, whatever happens to its answer
        self.assertEqual(self.step(), [])
        self.assertEqual((len(self.pushes), len(self.telegrams), len(self.mails)), (1, 1, 1))

    def test_one_email_three_days_ahead_and_none_again_when_it_ends(self):
        noon = self.noon.timestamp() - NOW  # the ends below are from the step's noon
        claude_signin.read(self.app.config, status_run(ends=noon + 30 * 3600))
        self.assertEqual(self.step(), ['email'])  # ahead: only the email (and Needs you), no phone or Telegram yet
        (_, _, subject, text), kw = self.mails[0]
        self.assertEqual(subject, 'Your Claude sign-in ends tomorrow.')
        self.assertEqual(text.split('\n\n'), ['Your Claude sign-in ends tomorrow.',
                                             'Background work will pause when your sign-in ends.',
                                             'Sign in again: https://app.example.com/open#signin-ai=claude', OFF])
        self.assertEqual(self.step(), [])
        claude_signin.reset()
        with mock.patch.object(claude_signin.time, 'time', return_value=NOW + noon + 30 * 3600 + 60):  # the same sign-in, past its end
            found = claude_signin.read(self.app.config, status_run(ends=noon + 30 * 3600))
        self.assertFalse(found['signed_in'])
        self.assertEqual(self.step(), ['push', 'telegram'])  # told on the phone and in Telegram, the email not again
        self.assertEqual(len(self.mails), 1)
        claude_signin.reset()
        claude_signin.read(self.app.config, status_run(ends=noon + 2 * 86400 + 12 * 3600))  # signed in again, and that one ends too
        self.assertEqual(self.step(), ['email'])
        self.assertEqual(self.mails[-1][0][2], 'Your Claude sign-in ends in 2 days.')
        self.assertNotEqual(self.mails[-1][1]['delivery'], self.mails[0][1]['delivery'])

    def lapsed(self, waiting=435, days=3):
        """Told that Claude is signed out on a Tuesday noon; returns the noon `days` later."""
        self.app.review_waiting.return_value = (waiting, '[]')
        self.app.config['review_worker'] = {'enabled': True}
        self.tuesday = self.noon - dt.timedelta(days=(self.noon.weekday() - 1) % 7)
        run = mock.patch.object(claude_signin.subprocess, 'run', status_run(ends=-60))
        run.start()
        self.addCleanup(run.stop)
        real = claude_signin.read  # the sign-in read for real right before it goes, from the same Claude Code
        read = mock.patch.object(claude_signin, 'read', side_effect=lambda config, wait=True: real(config, status_run(self.logged_in, self.ends)))
        self.logged_in, self.ends = True, -60
        read.start()
        self.addCleanup(read.stop)
        self.assertEqual(self.step(self.tuesday), ['push', 'telegram', 'email'])
        self.mails.clear(), self.pushes.clear(), self.telegrams.clear()
        return self.tuesday + dt.timedelta(days=days)

    def test_still_signed_out_three_days_later_is_one_more_email_and_never_a_second(self):
        due = self.lapsed()
        self.assertEqual(self.step(due - dt.timedelta(minutes=1)), [])
        self.assertEqual(self.step(due.replace(hour=3) + dt.timedelta(days=1)), [])  # the first notice's hours
        self.assertEqual(self.step(due), ['email'])
        (_, _, subject, text), kw = self.mails[0]
        self.assertEqual(subject, 'Claude is still signed out')
        self.assertEqual(text.split('\n\n'), ['Claude is still signed out', '435 messages are waiting to be checked.',
                                             'Sign in again: https://app.example.com/open#signin-ai=claude', OFF])
        self.assertRegex(kw['delivery'], r'^signin-reminder-[0-9a-f]{32}$')  # one without the reminder's checks refuses this id
        for days in (0, 1, 13, 60):  # the last one, two weeks after it, has its own test
            claude_signin.reset()  # as after a restart
            self.assertEqual(self.step(due + dt.timedelta(days=days)), [])
        self.assertEqual((len(self.mails), self.pushes, self.telegrams), (1, [], []))

    def test_one_message_reads_as_one_and_none_leaves_the_line_out(self):
        self.assertEqual(self.step(self.lapsed(waiting=1)), ['email'])
        self.assertIn('\n\n1 message is waiting to be checked.\n\n', self.mails[0][0][3])

    def test_a_large_number_reads_as_the_owners_language_writes_it(self):
        due = self.lapsed(waiting=3884)
        with mock.patch.object(i18n.locale_prefs, 'language', return_value='en'):
            self.assertEqual(self.step(due), ['email'])
        self.assertIn('\n\n3,884 messages are waiting to be checked.\n\n', self.mails[0][0][3])
        for lang, small, large in (('nl', '3.884', '53.884'), ('de', '3.884', '53.884'), ('fr', '3\u202f884', '53\u202f884'), ('ru', '3\u00a0884', '53\u00a0884'),
                                   ('es', '3884', '53.884'), ('it', '3884', '53.884'), ('pt-BR', '3.884', '53.884'), ('ja', '3,884', '53,884')):
            with mock.patch.object(i18n.locale_prefs, 'language', return_value=lang):
                self.assertEqual((str(i18n.Number(3884)), str(i18n.Number(53884)), str(i18n.Number(435))), (small, large, '435'), lang)

    def test_nothing_waiting_leaves_the_line_out(self):
        self.assertEqual(self.step(self.lapsed(waiting=0)), ['email'])
        self.assertEqual(self.mails[0][0][3], 'Claude is still signed out\n\nSign in again: https://app.example.com/open#signin-ai=claude\n\n' + OFF)

    def test_no_reminder_once_signed_in_again_on_another_ai_or_with_these_emails_off(self):
        due = self.lapsed()
        with mock.patch.object(ai_signin, 'lapse', side_effect=[ai_signin.lapse(claude_signin.read({}))] + [None] * 9):
            self.assertEqual(self.step(due), [])  # signed in between the notice's reading and the one right before it goes
        self.app.notify_on.side_effect = lambda kind, channel: channel != 'email'
        self.assertEqual(self.step(due), [])
        self.app.notify_on.side_effect = None
        path = Path(self.app.config['openclaw_config'])
        claude = path.read_text()
        path.write_text(json.dumps({'agents': {'defaults': {'model': 'mistral/mistral-large'}}}))
        self.assertEqual(self.step(due), [])
        path.write_text(claude)
        self.ends = 30 * 86400
        claude_signin.reset()
        self.assertEqual(self.step(due), [])
        self.assertEqual(self.mails, [])

    def test_a_late_one_waits_for_a_working_day(self):
        self.lapsed()
        saturday = self.tuesday + dt.timedelta(days=25)
        self.assertEqual([self.step(saturday), self.step(saturday + dt.timedelta(days=1))], [[], []])
        self.assertEqual(self.step(saturday + dt.timedelta(days=2)), ['email'])
        self.assertEqual(self.step(saturday + dt.timedelta(days=3)), [])

    def test_a_reminder_the_mailer_did_not_take_is_tried_once_a_day_under_the_same_id(self):
        due, tries = self.lapsed(), []
        def refuse(*a, **k):
            tries.append(k['delivery'])
            return False
        for days in (0, 0, 3):  # Friday, and Monday
            self.assertEqual(ai_signin.step(self.app, due + dt.timedelta(days=days), mail=refuse), [])
        self.assertEqual(len(tries), 2)
        self.assertEqual(self.step(due + dt.timedelta(days=4)), ['email'])
        self.assertEqual({*tries, self.mails[0][1]['delivery']}, {tries[0]})  # so the control plane never sends it twice

    def test_never_the_first_notice_and_the_reminder_on_one_day(self):
        due = self.lapsed()
        path = Path(self.app.config['openclaw_config'])
        claude, chatgpt = path.read_text(), json.dumps({'agents': {'defaults': {'model': 'openai-codex/gpt-6-astra'}}})
        out = mock.patch.object(ai_signin, 'oauth_lapse', return_value=('chatgpt', 'e1'))
        out.start()
        self.addCleanup(out.stop)
        path.write_text(chatgpt)
        self.assertEqual(self.step(due), ['push', 'telegram', 'email'])  # the first notice about another AI
        path.write_text(claude)
        self.assertEqual(self.step(due + dt.timedelta(hours=1)), [])
        self.assertEqual(self.step(due + dt.timedelta(days=3)), ['email'])  # Monday: the reminder
        self.ends = -30  # signed in again, and that one ended too, the same day
        claude_signin.reset()
        self.assertEqual(self.step(due + dt.timedelta(days=3, hours=1)), [])
        self.assertEqual(self.step(due + dt.timedelta(days=4)), ['push', 'telegram', 'email'])
        self.assertEqual([m[0][2] for m in self.mails], ['ChatGPT is signed out', 'Claude is still signed out', 'Claude is signed out'])

    def reminded(self, waiting=4140, checked=30):
        """The first reminder went, `checked` days after the last finished check; returns the noon the second is due."""
        due = self.lapsed(waiting)
        if checked is not None:
            with self.app.store.connect() as db:
                db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at,finished_at) VALUES('r','ok',?1,?1,?1)", ((due - dt.timedelta(days=checked)).isoformat(),))
        self.assertEqual(self.step(due), ['email'])
        self.mails.clear()
        return due + dt.timedelta(days=14)

    def test_two_weeks_after_the_reminder_is_one_last_email_and_never_a_third(self):
        due = self.reminded()
        self.assertEqual(self.step(due - dt.timedelta(days=1)), [])
        self.assertEqual(self.step(due.replace(hour=3)), [])  # not in the night
        self.assertEqual(self.step(due), ['email'])
        (_, _, subject, text), kw = self.mails[0]
        self.assertEqual(subject, 'Sign in to Claude again to get your messages checked')
        self.assertEqual(text.split('\n\n'), [subject, 'Nothing new has been checked for 44 days. 4,140 messages are waiting to be checked.',
                                             'Sign in again: https://app.example.com/open#signin-ai=claude', OFF])
        self.assertRegex(kw['delivery'], r'^signin-reminder-2-[0-9a-f]{32}$')
        for days in (0, 1, 3, 14, 28, 90):
            claude_signin.reset()
            self.assertEqual(self.step(due + dt.timedelta(days=days)), [])
        self.assertEqual((len(self.mails), self.pushes, self.telegrams), (1, [], []))

    def test_no_second_reminder_when_nothing_waits_or_something_was_checked_or_these_emails_are_off(self):
        due = self.reminded(checked=None)
        self.app.review_waiting.return_value = (0, '[]')
        self.assertEqual(self.step(due), [])
        self.app.review_waiting.return_value = (9, '[]')
        self.app.config['review_worker'] = {'enabled': False}
        self.assertEqual(self.step(due), [])
        self.app.config['review_worker'] = {'enabled': True}
        self.app.notify_on.side_effect = lambda kind, channel: channel != 'email'
        self.assertEqual(self.step(due), [])
        self.app.notify_on.side_effect = None
        with self.app.store.connect() as db:
            db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at,finished_at) VALUES('n','ok',?1,?1,?1)", (due.isoformat(),))
        self.assertEqual(self.step(due), [])
        self.assertEqual(self.mails, [])

    def test_no_second_reminder_after_signing_in_again_and_the_next_end_starts_from_the_first_notice(self):
        due = self.reminded(checked=None)
        self.ends = 30 * 86400
        claude_signin.reset()
        self.assertEqual(self.step(due), [])
        self.ends = -30  # that sign-in ended too
        claude_signin.reset()
        self.assertEqual(self.step(due), ['push', 'telegram', 'email'])
        self.assertEqual(self.step(due + dt.timedelta(days=1)), [])
        self.assertEqual(self.step(due + dt.timedelta(days=3)), ['email'])
        self.assertEqual([m[0][2] for m in self.mails], ['Claude is signed out', 'Claude is still signed out'])

    def test_a_second_reminder_not_taken_is_tried_once_a_day_for_a_week_under_one_id(self):
        due, tries = self.reminded(checked=None), []
        def refuse(*a, **k):
            tries.append(k['delivery'])
            return False
        for days in range(30):
            for _ in range(2):
                self.assertEqual(ai_signin.step(self.app, due + dt.timedelta(days=days), mail=refuse), [])
        self.assertEqual((len(tries), len(set(tries))), (6, 1))  # Friday, then its working days up to the next Friday

    def test_the_next_sign_in_that_ends_starts_over(self):
        due = self.lapsed()
        self.assertEqual(self.step(due), ['email'])
        self.ends = -30
        claude_signin.reset()
        later = due + dt.timedelta(days=14)
        self.assertEqual(self.step(later), ['push', 'telegram', 'email'])
        self.assertEqual(self.step(later + dt.timedelta(days=2)), [])
        self.assertEqual(self.step(later + dt.timedelta(days=3)), ['email'])
        self.assertEqual(self.mails[-1][0][2], 'Claude is still signed out')
        self.assertNotEqual(self.mails[-1][1]['delivery'], self.mails[0][1]['delivery'])

    def test_email_follows_the_owners_choice_and_needs_a_way_to_mail(self):
        self.app.notify_on.side_effect = lambda kind, channel: channel != 'email'
        claude_signin.read(self.app.config, status_run(ends=30 * 3600))
        self.assertEqual(self.step(), [])
        self.app.notify_on.side_effect = None
        self.app.notify_mail_target.return_value = None  # self-hosted, not paired: no mailer to hand it to
        self.assertEqual(self.step(), [])
        self.assertEqual(self.mails, [])

    def test_a_machine_without_its_setup_page_links_its_dashboard(self):
        self.app.config.update(manage_url='', dashboard_host='machine.example.com')
        claude_signin.read(self.app.config, status_run(ends=-60))
        self.step()
        self.assertTrue(self.mails[0][0][3].endswith('\n\nSign in again: https://machine.example.com/\n\n' + OFF.replace('app.example.com/open', 'machine.example.com/')))

    def test_nothing_while_signed_in_and_a_lapse_waits_for_work_hours(self):
        claude_signin.read(self.app.config, status_run())
        self.assertEqual(self.step(), [])
        claude_signin.reset()
        claude_signin.read(self.app.config, status_run(ends=-60))
        self.assertEqual(self.step(self.noon.replace(hour=3)), [])
        self.assertEqual(self.step(), ['push', 'telegram', 'email'])

    def test_telegram_follows_the_owners_choice(self):
        self.app.notify_on.side_effect = lambda kind, channel: channel != 'telegram'
        claude_signin.read(self.app.config, status_run(ends=-60))
        self.assertEqual(self.step(), ['push', 'email'])


if __name__ == '__main__':
    unittest.main()
