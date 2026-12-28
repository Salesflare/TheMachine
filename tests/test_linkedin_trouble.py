"""A LinkedIn sequence whose reads fail (machine/people/linkedin_trouble.py): tried again by itself, paused only after a full
working day of failures, on again when LinkedIn works, and never a send twice. What stops by itself reaches the owner as
one to-do that closes itself (machine/app/sequence_stops.py). A fake reader stands in for LinkedIn; no real sends."""
import datetime as dt
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import Mock, patch

import assistant
from machine.app import sequence_stops, source_stopped
from machine.people import linkedin_check, linkedin_trouble as trouble
from machine import notify, services
import linkedin_sequences as seq
from pinned import pinned
from test_linkedin_sequences import CONFIG, NINE_TO_FIVE, Rig
from test_linkedin_welcome import TUESDAY

UNKNOWN = (2, None, 'linkedin-inbox: browser command failed: something else\nlinkedin-inbox-failed step=page class=fail\n')
SIGNED_OUT = (2, None, 'linkedin-inbox: linkedin is signed out in the openclaw browser')
LIMIT = (4, {'sent': 'failed', 'status': 429, 'error': 'limit'}, '')
HOUR, DAY = dt.timedelta(hours=1), dt.timedelta(days=1)


class Setup(Rig):
    def setUp(self):
        super().setUp()
        self.sid = self.make('existing', ['Hi {first_name}', 'And again'], hours=NINE_TO_FIVE,
                             **{'ada-example': ('Ada Example', 'connected'), 'bo-example': ('Bo Example', 'connected')})
        self.app = object.__new__(assistant.App)
        self.app.store, self.app.config = self.store, {**CONFIG, 'dashboard_host': 'machine.example'}
        self.app.notify_on, self.app.notify_mail_target = Mock(return_value=False), Mock(return_value=None)
        self.push = Mock(return_value=[{'status': 201}])
        reach = patch.object(source_stopped, 'push_reach', return_value=([], 1))
        reach.start()
        self.addCleanup(reach.stop)

    def fails(self, answer=UNKNOWN):
        self.reader.answers.update(send=answer, invite=answer, sync=answer)

    def works(self):
        self.reader.answers.clear()

    def state(self, sid=None):
        with self.store.connect() as db:
            s = seq.get(db, sid or self.sid)
        return s['state'], s['why']

    def day_of_failures(self, start=TUESDAY):
        for after in (dt.timedelta(0), HOUR / 2, 2.5 * HOUR, DAY - HOUR):
            self.step(start + after)

    def synced(self, at, error=None):
        with self.store.connect() as db:
            db.execute("INSERT OR REPLACE INTO checkpoints(account_id,state,last_success,error,failures) VALUES('li','{}',?,?,0)", (at.isoformat(), error))

    def todos(self, at):
        with pinned(at.isoformat()):
            sequence_stops.todos(self.store, self.app.config)
            with self.store.connect() as db:
                return [dict(r) for r in db.execute("SELECT id,title,body,status FROM suggestions WHERE origin='machine' ORDER BY rowid")]

    def tell(self, at):
        with pinned(at.isoformat()):
            return sequence_stops.step(self.app, at, push=self.push, telegram=Mock(), mail=Mock())


class Trouble(Setup):
    # ---- tried again, then paused

    def test_an_unknown_failure_is_tried_again_and_goes_on(self):
        self.fails()
        self.assertEqual(self.step(TUESDAY), {'wait': 'failed'})
        self.assertEqual(self.state(), ('on', None))
        calls = len(self.reader.calls)
        self.assertEqual(self.step(TUESDAY + dt.timedelta(minutes=20)), {'wait': 'failed'})
        self.assertEqual(len(self.reader.calls), calls)  # not before its next try
        self.works()
        self.assertIn('sent', self.step(TUESDAY + dt.timedelta(minutes=31)))
        with self.store.connect() as db:
            self.assertIsNone(seq.get(db, self.sid)['trouble'])  # the count starts over

    def test_a_working_day_of_failures_pauses_it(self):
        self.fails()
        for after in (dt.timedelta(0), HOUR / 2, 2.5 * HOUR):
            self.assertEqual(self.step(TUESDAY + after), {'wait': 'failed'})
        self.assertEqual(self.step(TUESDAY + 5 * HOUR), {'wait': 'failed'})
        self.assertEqual(self.state(), ('on', None))
        self.assertEqual(self.step(TUESDAY + DAY - HOUR), {'pause': 'failed'})  # 09:00 the next working day
        self.assertEqual(self.state(), ('paused', 'failed'))

    def test_one_success_in_between_starts_the_count_again(self):
        self.fails()
        self.step(TUESDAY)
        self.step(TUESDAY + HOUR / 2)
        self.works()
        self.assertIn('sent', self.step(TUESDAY + 3 * HOUR))
        self.fails()
        for after in (4 * HOUR, 4.5 * HOUR, DAY - HOUR):
            self.assertEqual(self.step(TUESDAY + after), {'wait': 'failed'})

    def test_a_browser_that_stays_away_is_not_waited_for_in_silence(self):
        self.fails((2, None, 'linkedin-inbox: browser command failed: gateway closed'))
        self.assertEqual(self.step(TUESDAY), {'wait': 'busy'})
        self.assertEqual(self.step(TUESDAY + dt.timedelta(minutes=10)), {'wait': 'busy'})
        self.step(TUESDAY + dt.timedelta(minutes=31))
        self.step(TUESDAY + dt.timedelta(minutes=62))
        self.step(TUESDAY + 4 * HOUR)
        self.assertEqual(self.state(), ('on', None))
        self.assertEqual(self.step(TUESDAY + DAY - HOUR), {'pause': 'failed'})

    def test_a_reply_check_that_fails_for_an_unknown_reason_is_no_endless_wait(self):
        self.reader.answers['sync'] = UNKNOWN
        self.day_of_failures()
        self.assertEqual(self.state(), ('paused', 'failed'))
        self.assertEqual(self.sends(), [])

    def test_a_write_cut_off_is_tried_with_the_same_send_id_and_an_unclear_one_never_again(self):
        self.reader.answers['send'] = (-9, None, '')
        self.step(TUESDAY)
        self.step(TUESDAY + dt.timedelta(minutes=2))
        first, again = self.sends()
        self.assertEqual(first, again)  # the same person, text and id: the reader refuses an id it already tried
        self.reader.answers['send'] = (2, None, 'linkedin-inbox: this send (token x) was already attempted at 10:00 with result "intent"; not sending again')
        self.step(TUESDAY + dt.timedelta(minutes=4))
        self.assertEqual(self.people(self.sid)['ada-example']['why'], 'Unclear whether it went out')
        self.works()
        for minutes in range(6, 600, 30):
            self.step(TUESDAY + dt.timedelta(minutes=minutes))
        self.assertEqual([c[c.index('--profile') + 1] for c in self.sends()[3:] if '--profile' in c], ['bo-example'])

    # ---- one person who keeps failing

    def failing_for(self, *slugs, but=()):
        """A reader that fails on these people's profiles (and on the commands in `but`)."""
        real = self.reader

        def read(*args):
            mine = args[0] in ('send', 'invite') and '--profile' in args and args[args.index('--profile') + 1] in slugs
            return UNKNOWN if mine or args[0] in but else real(*args)
        return read

    def test_one_persons_profile_stops_nobody_else(self):
        read = self.failing_for('ada-example')
        self.step(TUESDAY, reader=read)
        self.assertEqual(self.people(self.sid)['ada-example']['state'], 'waiting')
        self.assertIn('sent', self.step(TUESDAY + HOUR / 30, reader=read))  # the next person goes right after
        got = next(g for m in range(30, 120, 5) if (g := self.step(TUESDAY + dt.timedelta(minutes=m), reader=read)).get('stopped'))  # once the sends' own spacing allows
        ada = self.people(self.sid)['ada-example']
        self.assertEqual((got.get('why'), ada['state'], ada['why']), ('unreachable', 'stopped', 'Couldn’t be reached, 2 tries'))
        self.assertEqual(self.state(), ('on', None))
        with self.store.connect() as db:
            self.assertIsNone(seq.get(db, self.sid)['trouble'])
            self.assertEqual(seq.add(db, self.sid, 'Ada Example', 'ada-example', 'owner', (TUESDAY + HOUR).isoformat()), 'resumed')
        self.assertIn('sent', self.step(TUESDAY + 2 * HOUR))  # added again, and LinkedIn shows them now

    def test_nobody_is_set_aside_while_linkedin_answers_for_no_one(self):
        with self.store.connect() as db:
            seq.stop_person(db, self.sid, self.people(self.sid)['bo-example']['id'], TUESDAY.isoformat())
        read = self.failing_for('ada-example', but=('connections',))
        for minutes in (0, 31):
            self.step(TUESDAY + dt.timedelta(minutes=minutes), reader=read)
        self.assertEqual(self.people(self.sid)['ada-example']['state'], 'waiting')
        with self.store.connect() as db:
            self.assertEqual(seq.get(db, self.sid)['trouble']['tries'], 1)

    def test_two_people_in_a_row_are_the_sequences_own_trouble(self):
        read = self.failing_for('ada-example', 'bo-example')
        for after in (0, 1 / 30, 0.6, 2.7, 23):
            self.step(TUESDAY + after * HOUR, reader=read)
        self.assertEqual(self.state(), ('paused', 'failed'))
        self.assertEqual({p['state'] for p in self.people(self.sid).values()}, {'waiting'})

    # ---- Can do things off and on, and an account that is gone

    def test_it_goes_on_when_can_do_things_is_on_again(self):
        off = {**CONFIG, 'accounts': [{**a, 'can_act': False} for a in CONFIG['accounts']]}
        with patch.object(seq.abilities, 'refuse', return_value='off'):
            self.assertEqual(self.step(TUESDAY, off), {'wait': 'off'})
            self.assertEqual(self.state(), ('paused', 'off'))
            self.step(TUESDAY + HOUR, off)
            self.assertEqual(self.state(), ('paused', 'off'))
        self.assertEqual(self.reader.calls, [])
        self.assertEqual(self.step(TUESDAY + 2 * HOUR), {'resumed': self.sid})
        self.assertIn('sent', self.step(TUESDAY + 2.1 * HOUR))

    def test_one_paused_before_or_by_the_owner_stays_paused(self):
        with self.store.connect() as db:
            seq.pause(db, self.sid, 'off', TUESDAY.isoformat())  # from a version that didn't keep since when
        self.step(TUESDAY + HOUR)
        self.assertEqual(self.state(), ('paused', 'off'))
        with self.store.connect() as db:
            seq.resume(db, self.sid)
            seq.pause(db, self.sid, None, by='owner')
        with patch.object(seq.abilities, 'refuse', return_value='off'):
            self.step(TUESDAY + 2 * HOUR)
        self.step(TUESDAY + 3 * HOUR)
        self.assertEqual(self.state(), ('paused', None))

    def test_a_sequence_whose_account_is_gone_says_so(self):
        other = {**CONFIG, 'accounts': [{**CONFIG['accounts'][0], 'id': 'li-new'}]}
        with self.store.connect() as db:
            [shown] = seq.overview(db, account_id='li-new', config=other)['sequences']
            self.assertEqual((shown['state'], shown['why'], shown['approved'], shown['next_at']),
                             ('paused', 'Its LinkedIn account is no longer connected', False, None))
            self.assertEqual(seq.detail(db, self.sid, config=other)['why'], shown['why'])
            self.assertEqual((seq.paused(db, 'li-new', other), seq.paused(db, 'li', CONFIG)), (1, 0))
            seq.stop(db, self.sid)
            self.assertEqual(seq.paused(db, 'li-new', other), 0)
        self.assertEqual(self.step(TUESDAY, other), {'wait': 'off'})

    # ---- on again by itself

    def test_after_a_pause_it_looks_once_a_day_without_a_write(self):
        self.fails()
        self.day_of_failures()
        before = len(self.reader.calls)
        self.assertEqual(self.step(TUESDAY + DAY), {'wait': 'failed'})
        self.assertEqual(len(self.reader.calls), before)
        self.step(TUESDAY + 2 * DAY)
        self.step(TUESDAY + 2 * DAY + HOUR)
        self.assertEqual(len(self.reader.calls), before + 1)
        self.works()
        sent = len(self.sends())
        self.assertEqual(self.step(TUESDAY + 3 * DAY), {'resumed': self.sid})
        self.assertEqual((self.state(), len(self.sends())), (('on', None), sent))
        self.assertIn('sent', self.step(TUESDAY + 3 * DAY + HOUR / 10))

    def test_the_owners_pause_is_never_lifted(self):
        with self.store.connect() as db:
            seq.pause(db, self.sid, None, TUESDAY.isoformat(), by='owner')
        self.synced(TUESDAY + DAY)
        for days in range(1, 10):
            self.step(TUESDAY + days * DAY)
        self.assertEqual((self.state(), self.reader.calls), (('paused', None), []))
        self.assertEqual(self.todos(TUESDAY + DAY), [])

    def test_signed_out_goes_on_once_linkedin_reads_again(self):
        self.fails(SIGNED_OUT)
        self.assertEqual(self.step(TUESDAY), {'pause': 'signed-out'})
        self.works()
        self.synced(TUESDAY - HOUR, 'linkedin_signed_out')
        self.assertEqual(self.step(TUESDAY + HOUR), {'wait': 'signed-out'})
        self.synced(TUESDAY + HOUR)
        self.assertEqual(self.step(TUESDAY + 1.1 * HOUR), {'resumed': self.sid})

    def test_a_security_check_waits_for_the_owner(self):
        self.fails((2, None, 'linkedin-inbox: linkedin asked for a security check; finish it'))
        self.assertEqual(self.step(TUESDAY), {'pause': 'security-check'})
        self.works()
        self.synced(TUESDAY + HOUR)
        calls = len(self.reader.calls)
        for days in range(1, 10):
            self.step(TUESDAY + days * DAY)
        self.assertEqual((self.state(), len(self.reader.calls)), (('paused', 'security-check'), calls))

    def test_the_limit_is_over_after_a_week_at_half_the_pace(self):
        with self.store.connect() as db:
            seq.stop(db, self.sid)
        sid = self.make('connect', ['Hi {first_name}.', 'Want to connect?', 'Thanks!'], hours=NINE_TO_FIVE, **{'cy-example': ('Cy Example', None)})
        self.reader.answers['invite'] = LIMIT
        self.assertIn('skipped', self.step(TUESDAY))  # the message half: not connected
        self.assertEqual(self.step(TUESDAY + HOUR / 60), {'pause': 'limit'})
        [card] = self.todos(TUESDAY)
        self.assertIn('at a slower pace', card['body'])
        self.works()
        calls = len(self.reader.calls)
        self.step(TUESDAY + 6 * DAY)
        self.assertEqual(self.state(sid), ('paused', 'limit'))
        self.assertEqual(self.step(TUESDAY + 7 * DAY + HOUR), {'resumed': sid})
        self.assertEqual(len(self.reader.calls), calls)
        with self.store.connect() as db:
            self.assertEqual(seq.limits(db, 'li')['invites_day'], 10)

    # ---- the owner hears of it

    def test_one_to_do_that_says_what_waits_and_closes_itself(self):
        self.fails()
        self.day_of_failures()
        at = TUESDAY + DAY
        [card] = self.todos(at)
        self.assertEqual((card['title'], card['status']), ('LinkedIn sequence “Existing” is paused', 'pending'))
        self.assertIn('2 people are waiting', card['body'])
        self.assertEqual(self.tell(at), {card['id']: ['push']})
        payload = self.push.call_args.args[3]
        self.assertEqual((payload['tag'], payload['url']), (card['id'], 'https://machine.example/#card=' + card['id']))
        self.assertTrue(notify.APP_ID.fullmatch(payload['tag']))
        for days in (1, 2):
            self.todos(at + days * DAY)
            self.tell(at + days * DAY)
        self.assertEqual(self.push.call_count, 1)
        self.tell(at + 5 * DAY)  # Wednesday to Monday: three working days
        self.assertEqual(self.push.call_args.args[3]['title'], 'Reminder: LinkedIn sequence “Existing” is paused')
        self.tell(at + 9 * DAY)
        self.assertEqual(self.push.call_count, 2)
        with self.store.connect() as db:
            self.assertEqual(seq.resume_all(db, 'li', 'failed'), [self.sid])
        self.assertEqual([c['status'] for c in self.todos(at + 9 * DAY)], ['completed'])
        self.assertEqual(self.tell(at + 9 * DAY), {})

    def test_two_sequences_stopped_for_the_same_reason_are_one_to_do(self):
        other = self.make('existing', ['Hello {first_name}', 'More'], hours=NINE_TO_FIVE, **{'di-example': ('Di Example', 'connected')})
        self.fails(SIGNED_OUT)
        self.step(TUESDAY)
        [first] = self.todos(TUESDAY)
        self.step(TUESDAY + HOUR / 10)
        self.assertEqual((self.state(), self.state(other)), (('paused', 'signed-out'),) * 2)
        [card] = self.todos(TUESDAY + HOUR / 5)
        self.assertEqual((card['id'], card['title']), (first['id'], '2 LinkedIn sequences are paused'))
        self.assertIn('3 people are waiting', card['body'])
        with self.store.connect() as db:
            self.store.machine_fix_views(db, cards := [{'id': card['id'], 'origin': 'machine', 'status': 'pending'}])
        self.assertEqual(cards[0]['reconnect'], {'sequences': 'signed-out', 'account': 'li'})

    def test_one_the_owner_closed_stays_closed_until_the_next_stop(self):
        self.fails(SIGNED_OUT)
        self.step(TUESDAY)
        [card] = self.todos(TUESDAY)
        self.store.decide(card['id'], 'reject', '', 'd1', 'dashboard')
        self.assertEqual([c['status'] for c in self.todos(TUESDAY + HOUR)], ['rejected'])
        with self.store.connect() as db:
            seq.resume(db, self.sid)
        self.step(TUESDAY + 2 * HOUR)
        self.assertEqual([c['status'] for c in self.todos(TUESDAY + 2 * HOUR)], ['rejected', 'pending'])

    def test_told_on_a_work_day_within_the_hours(self):
        self.fails(SIGNED_OUT)
        self.step(TUESDAY)
        self.todos(TUESDAY)
        self.assertEqual(self.tell(TUESDAY + 4 * DAY), {})  # Saturday
        self.assertEqual(self.tell(TUESDAY + 16 * HOUR), {})  # 02:00
        self.assertEqual(len(self.tell(TUESDAY + DAY)), 1)

    def test_a_sign_in_the_source_already_told_is_not_told_again(self):
        self.fails(SIGNED_OUT)
        self.step(TUESDAY)
        self.todos(TUESDAY)
        ref = source_stopped.ref(self.app.config['accounts'][0])
        with self.store.connect() as db:
            db.execute('INSERT INTO milestones(name,at,detail) VALUES(?,?,?)', (source_stopped.NAME + ref, TUESDAY.isoformat(), json.dumps({'told': TUESDAY.isoformat()})))
        self.assertEqual(self.tell(TUESDAY + HOUR), {})

    def test_resume_on_the_to_do_starts_them_and_closes_it(self):
        self.fails(SIGNED_OUT)
        self.step(TUESDAY)
        with pinned((TUESDAY + HOUR).isoformat()):
            self.app.sequence_todos()  # as the sequences' worker does after each pass
        [card] = self.todos(TUESDAY + HOUR)
        self.assertEqual(card['status'], 'pending')
        args = {'why': 'signed-out', 'account': 'li'}
        self.assertEqual(self.app.ACTION_HANDLERS['linkedin_sequences_resume'], 'linkedin_sequences_resume')
        with self.assertRaises(ValueError):
            self.app.linkedin_sequences_resume('linkedin_sequences_resume', args)  # not from the owner's dashboard
        for wrong in ({'why': 'changed', 'account': 'li'}, {'why': 'signed-out', 'account': 'other'}, {}):
            with self.assertRaises(ValueError):
                self.app.linkedin_sequences_resume('linkedin_sequences_resume', wrong, owner_dashboard=True)
        self.assertEqual(self.app.linkedin_sequences_resume('linkedin_sequences_resume', args, owner_dashboard=True), {'resumed': 1})
        self.assertEqual((self.state(), self.todos(TUESDAY + HOUR)[0]['status']), (('on', None), 'completed'))

    def test_the_card_counts_them(self):
        self.fails(SIGNED_OUT)
        self.step(TUESDAY)
        with self.store.connect() as db:
            self.assertEqual(seq.paused(db, 'li', CONFIG), 1)
            seq.resume(db, self.sid)
            seq.pause(db, self.sid, None, by='owner')
            self.assertEqual(seq.paused(db, 'li', CONFIG), 0)

    # ---- what the log says

    def test_the_log_names_the_failure_without_its_words(self):
        self.fails((2, None, 'linkedin-inbox: browser command failed: ada example secret\nlinkedin-inbox-failed step=open-tab class=odd-answer status=403\n'))
        with self.assertLogs('personal-assistant', 'WARNING') as logs:
            self.step(TUESDAY)
        [line] = logs.output
        self.assertIn('step=open-tab class=odd-answer status=403', line)
        self.assertIn('exit=2', line)
        self.assertNotIn('ada', line.lower())
        with self.store.connect() as db:
            self.assertEqual(seq.get(db, self.sid)['trouble']['failure'], {'read': 'sync', 'exit': 2, 'step': 'open-tab', 'class': 'odd-answer', 'status': 403})  # also after the log is gone


class Meaning(unittest.TestCase):
    def test_a_browser_that_was_busy_or_starting_again(self):
        for err in ('browser command failed: browser not reachable at http://127.0.0.1:9222: refused', 'browser command failed: the browser closed the connection',
                    'the linkedin tab did not load in time; try again', 'linkedin read failed: the browser did not open a tab: {}', 'browser command failed: tab not found'):
            self.assertEqual(trouble.meaning(2, None, 'linkedin-inbox: ' + err), 'busy', err)
        trace = 'traceback (most recent call last):\n  file "x", line 1\nbrowser_cdp.cdperror: browser not reachable at http://127.0.0.1:9222: x\n'
        self.assertEqual(trouble.meaning(1, None, trace), 'busy')
        self.assertEqual([trouble.meaning(code, None, '') for code in (-15, -9, 124, 137)], ['busy'] * 4)

    def test_the_rest_stays_unknown(self):
        for code, err in ((2, 'linkedin-inbox: linkedin answered in an unexpected shape: x'), (1, 'traceback (most recent call last):\nkeyerror: \'busy\''), (0, '')):
            self.assertIsNone(trouble.meaning(code, None, err), err)
        self.assertEqual(trouble.failure('invite', 1, None, "traceback (most recent call last):\nkeyerror: 'ada'"), {'read': 'invite', 'exit': 1, 'class': 'keyerror'})


class ReaderSays(unittest.TestCase):
    def test_a_failed_run_ends_with_its_step_and_class(self):
        path = Path(seq.READER)
        spec = importlib.util.spec_from_file_location('linkedin_inbox_said', path)
        inbox = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(inbox)
        inbox.at_step('page')
        self.assertEqual(inbox.failed_line(inbox.Fail('ada said hi', 'query-failed', 403)), 'linkedin-inbox-failed step=page class=query-failed status=403')
        self.assertEqual(inbox.failed_line(inbox.browser_cdp.CdpError('ada')), 'linkedin-inbox-failed step=page class=cdperror')
        r = subprocess.run([sys.executable, str(path), 'send', '--profile', 'x', '--text', ' '], capture_output=True, text=True, timeout=60)
        self.assertEqual((r.returncode, trouble.told(r.stderr)), (2, ('start', 'fail', '')))



class Safe(Setup):
    """A security check stops the whole account, the owner's Pause always wins, and a crash after a send is found again."""

    def second(self):
        with self.store.connect() as db:
            db.execute("UPDATE linkedin_welcome_people SET due_at='2027-01-01T00:00:00+00:00' WHERE sequence=? AND slug='bo-example'", (self.sid,))
        return self.make('existing', ['Hello {first_name}'], hours=NINE_TO_FIVE, **{'cy-example': ('Cy Example', 'connected')})

    def person_of(self, slug):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM linkedin_welcome_people WHERE slug=?', (slug,)).fetchone())

    def test_a_check_after_a_message_is_unclear_and_stops_the_whole_account(self):
        other = self.second()
        self.reader.answers['send'] = (4, {'sent': 'uncertain', 'error': 'security-check'}, '')
        self.assertEqual(self.step(TUESDAY)['pause'], 'security-check')
        self.assertEqual((self.person_of('ada-example')['state'], self.person_of('ada-example')['why']), ('stopped', 'unclear'))
        self.assertEqual(self.state(), ('paused', 'security-check'))
        self.works()
        calls = len(self.reader.calls)
        for hours in (1, 2, 26):
            self.step(TUESDAY + hours * HOUR)
        self.assertEqual((self.state(other), len(self.reader.calls)), (('paused', 'security-check'), calls))  # LinkedIn isn't asked anything

    def test_it_goes_on_only_after_resume_and_a_read_that_worked_since(self):
        other = self.second()
        self.fails((2, None, 'linkedin-inbox: linkedin asked for a security check; finish it'))
        self.step(TUESDAY)
        self.works()
        self.synced(TUESDAY + HOUR)  # reads can work all along: no sign that the check is finished
        self.step(TUESDAY + HOUR)
        self.assertEqual((self.state(), self.state(other)), (('paused', 'security-check'),) * 2)
        with self.store.connect() as db:
            seq.resume_all(db, 'li', 'security-check', (TUESDAY + 2 * HOUR).isoformat())
        self.assertEqual(self.step(TUESDAY + 2 * HOUR), {'wait': 'security-check'})
        self.assertEqual(self.sends(), [])
        self.synced(TUESDAY + 2.1 * HOUR)
        self.assertIn('sent', self.step(TUESDAY + 2.2 * HOUR))

    def test_a_check_another_read_met_stops_them_and_one_waiting_for_something_else(self):
        other = self.second()
        with self.store.connect() as db:
            seq.pause(db, other, 'off', TUESDAY.isoformat(), trouble={'paused': TUESDAY.isoformat()})
            linkedin_check.met(db, 'li', TUESDAY.isoformat())
        self.step(TUESDAY)
        self.step(TUESDAY + HOUR)
        self.assertEqual((self.state(), self.state(other), self.reader.calls), (('paused', 'security-check'), ('paused', 'off'), []))

    def test_the_syncs_own_check_holds_them_until_it_works(self):
        self.synced(TUESDAY, 'linkedin_security_check')
        self.assertEqual(self.step(TUESDAY), {'wait': 'security-check'})
        self.assertEqual((self.state(), self.reader.calls), (('on', None), []))
        self.synced(TUESDAY + HOUR)
        self.assertIn('sent', self.step(TUESDAY + HOUR))

    # ---- the owner's Pause

    def test_the_owners_pause_replaces_an_automatic_one(self):
        self.fails()
        self.day_of_failures()
        self.assertEqual(self.state(), ('paused', 'failed'))
        with self.store.connect() as db:
            seq.pause(db, self.sid, None, by='owner')
        self.assertEqual(self.state(), ('paused', None))
        self.works()
        for days in (2, 3, 9):
            self.step(TUESDAY + days * DAY)
        self.assertEqual(self.state(), ('paused', None))

    def test_a_switch_is_named_as_its_card_names_it(self):
        self.assertIn(services.SERVICES['linkedin']['does'], seq.WHY['off'])

    def test_it_says_when_it_goes_on_and_not_after_the_owners_pause(self):
        def said(at):
            with pinned(at.isoformat()), self.store.connect() as db:
                return seq.detail(db, self.sid, (), at.isoformat(), CONFIG)['goes_on']
        self.assertIsNone(said(TUESDAY))
        for why, words in (('failed', 'It tries again .*'), ('limit', 'It goes on by itself .*'), ('signed-out', 'It goes on by itself once LinkedIn is signed in.'),
                           ('off', 'It goes on by itself once “Send messages you approve” is on.'), ('security-check', None)):
            with self.store.connect() as db:
                db.execute("UPDATE linkedin_sequences SET state='on' WHERE id=?", (self.sid,))
                seq.pause(db, self.sid, why, TUESDAY.isoformat(), trouble=trouble.stopped(why, TUESDAY.isoformat()))
            with self.subTest(why):
                self.assertRegex(said(TUESDAY + HOUR), words) if words else self.assertIsNone(said(TUESDAY + HOUR))
        with self.store.connect() as db:
            seq.pause(db, self.sid, 'failed')
            seq.pause(db, self.sid, None, by='owner')
        self.assertIsNone(said(TUESDAY + HOUR))

    def test_the_owners_pause_while_it_looks_wins(self):
        self.fails()
        self.day_of_failures()
        self.works()
        real = self.reader

        def looked(*args):
            with self.store.connect() as db:
                seq.pause(db, self.sid, None, by='owner')
            return real(*args)
        self.step(TUESDAY + 2 * DAY, reader=looked)
        self.assertEqual(self.state(), ('paused', None))

    def test_a_pause_of_its_own_never_replaces_the_owners(self):
        with self.store.connect() as db:
            seq.pause(db, self.sid, None, by='owner')
            seq.pause(db, self.sid, 'failed', trouble={'paused': TUESDAY.isoformat()})
        self.assertEqual(self.state(), ('paused', None))

    # ---- a crash right after the write

    def crash(self, at):
        """The write goes out, and the Machine stops before it notes that."""
        real, sent = self.reader, []

        def stops(*args):
            if '--yes' in args:
                sent.append(args)
                raise KeyboardInterrupt
            return real(*args)
        with self.assertRaises(KeyboardInterrupt):
            self.step(at, reader=stops)
        return sent[0][sent[0].index('--send-id') + 1]

    def test_a_confirmed_message_goes_on_to_the_next_step(self):
        send_id = self.crash(TUESDAY)
        self.reader.answers['receipt'] = (0, {'sent': 'sent', 'at': TUESDAY.isoformat(), 'text': 'Hi Ada', 'conversationUrn': 'urn:li:msg_conversation:C9'}, '')
        self.assertIn('known', self.step(TUESDAY + dt.timedelta(minutes=2)))
        self.assertEqual(self.reader.calls[-1], ('receipt', '--send-id', send_id))
        ada = self.person_of('ada-example')
        self.assertEqual((ada['state'], ada['step'], ada['conversation']), ('waiting', self.key(self.sid, 1), 'urn:li:msg_conversation:C9'))
        with self.store.connect() as db:
            [row] = db.execute('SELECT outcome,text,send_id FROM linkedin_welcome_steps WHERE person_id=?', (ada['id'],)).fetchall()
        self.assertEqual(tuple(row), ('sent', 'Hi Ada', send_id))
        self.assertEqual(self.sends(), [])

    def test_an_unresolved_one_stays_unclear_and_nothing_known_is_sent_once(self):
        self.crash(TUESDAY)
        self.reader.answers['receipt'] = (0, {'sent': 'uncertain', 'at': TUESDAY.isoformat()}, '')
        self.assertEqual(self.step(TUESDAY + HOUR)['why'], 'unclear')
        self.assertEqual((self.person_of('ada-example')['why'], self.sends()), ('unclear', []))
        self.works()
        send_id = self.crash(TUESDAY + 2 * HOUR)  # Bo, whose write never reached the reader's log
        self.step(TUESDAY + 2.1 * HOUR)
        self.assertEqual([c[c.index('--send-id') + 1] for c in self.sends()], [send_id])

    def test_a_confirmed_invite_waits_for_the_accept(self):
        sid = self.make('connect', ['Hi {first_name}', 'Hi {first_name}', 'Thanks'], hours=NINE_TO_FIVE, **{'di-example': ('Di Example', None)})
        with self.store.connect() as db:
            seq.pause(db, self.sid, None, by='owner')
        self.step(TUESDAY)  # not connected: on to the invite
        self.crash(TUESDAY)
        self.reader.profiles['di-example']['relationship'] = 'invited'  # as LinkedIn shows them now
        self.reader.answers['receipt'] = (0, {'sent': 'sent', 'at': TUESDAY.isoformat(), 'text': 'Hi Di'}, '')
        self.assertIn('known', self.step(TUESDAY + HOUR))
        di = self.person_of('di-example')
        self.assertEqual((di['state'], di['step'], di['invited_at'], self.state(sid)), ('waiting', 'accept', TUESDAY.isoformat(), ('on', None)))


if __name__ == '__main__':
    unittest.main()
