"""The LinkedIn welcome sequence (machine/people/linkedin_welcome.py, a sequence of linkedin_sequences.py): approve once, then invite, accept, two messages, each step
logged; and every way it stops or pauses. A fake reader stands in for LinkedIn: nothing here reaches it."""
import datetime as dt
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from machine.runs import activity_log
from machine.people import follow_ups
from machine.graph import core as graph
import linkedin_sequences
from machine.people import linkedin_welcome as lw
import machine.main as machine_main
import machine.sources.connectors as machine_sources_connectors
import timeutil

li = machine_sources_connectors.load_connector('linkedin')
H = machine_sources_connectors.CONNECTOR_HELPERS
ACCOUNT = {'id': 'li', 'service': 'linkedin', 'transport': 'linkedin-inbox', 'email': 'LinkedIn', 'boundary': 'work:linkedin'}
CONFIG = {'accounts': [ACCOUNT], 'linkedin_welcome': True, 'linkedin_sequences': False}
TEXTS = {'invite': 'Hi {first_name}, saw you tried our app. Happy to connect!', 'dm1': 'Thanks for connecting, {first_name}!',
         'dm2': 'All good so far, {first_name}?'}
TUESDAY = dt.datetime(2026, 12, 8, 9, 0, tzinfo=dt.timezone.utc)  # 10:00 in Brussels


class FakeReader:
    """LinkedIn as the reader answers it: a profile per slug, who is connected, and what each write gets back."""
    def __init__(self):
        self.calls, self.profiles, self.connected, self.answers, self.messages = [], {}, {}, {}, []

    def __call__(self, *args):
        self.calls.append(args)
        cmd = args[0]
        if cmd == 'relationship':
            slugs = [args[i + 1] for i, a in enumerate(args) if a == '--profile']
            return 0, {s: self.connected.get(s, {'connected': False}) for s in slugs}, ''
        if cmd == 'invite' and '--yes' not in args:
            p = self.profiles.get(args[2])
            return (0, {'preview': p}, '') if p else (2, None, 'linkedin-inbox: no linkedin profile matches "x"')
        if cmd == 'sync':  # what LinkedIn shows since then, as the reader's sync gives it
            return (0, {'messages': self.messages, 'state': {}}, '') if 'sync' not in self.answers else self.answers['sync']
        if cmd == 'send' and '--yes' not in args and args[1] == '--profile':  # the reader's send preview, as its JS shapes it
            p = self.profiles.get(args[2])
            return (0, {'preview': {'recipientUrn': p['member'], 'name': p['name']}}, '') if p else (2, None, 'linkedin-inbox: no recipient matches')
        if cmd == 'receipt':  # what the reader's log knows of a send id: nothing, unless a test says so
            return self.answers.get(cmd, (0, {'sent': None}, ''))
        answer = self.answers.get(cmd, (0, {'sent': 'sent', 'conversationUrn': 'urn:li:msg_conversation:C1'}, ''))
        return answer

    def writes(self):
        return [c for c in self.calls if '--yes' in c]


class Welcome(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.store = machine_main.Store(Path(tmp.name) / 'a.sqlite')
        timeutil.set_timezone('Europe/Brussels')
        for p in (patch.object(follow_ups, 'careful', return_value=False), patch.dict('os.environ', {'HOME': tmp.name})):
            p.start()
            self.addCleanup(p.stop)
        self.reader = FakeReader()
        self.reader.profiles['ada-example'] = {'slug': 'ada-example', 'member': 'urn:li:fsd_profile:ADA', 'first': 'Ada', 'name': 'Ada Example',
                                               'relationship': None}
        with self.store.connect() as db:
            lw.save(db, TEXTS, 20, 'ai:zap', TUESDAY.isoformat())
            lw.approve(db, lw.settings(db)['revision'], TUESDAY.isoformat(), account='li')
            self.assertEqual(lw.add(db, 'Ada Example', 'ada-example', 'ai:zap', TUESDAY.isoformat()), 'added')

    def step(self, at, config=CONFIG):
        return lw.step(self.store.connect, config, self.reader, at.isoformat())

    def sid(self, n):
        return f"welcome:{self.person()['token']}:invite:{n}"

    def person(self):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM linkedin_welcome_people').fetchone())

    def test_the_whole_sequence_with_only_the_approved_texts(self):
        self.assertEqual(self.step(TUESDAY)['invited'], 1)
        self.assertEqual(self.reader.writes()[0], ('invite', '--profile', 'ada-example', '--note', 'Hi Ada, saw you tried our app. Happy to connect!',
                                                    '--send-id', self.sid(0), '--yes', '--json'))
        self.assertEqual(self.step(TUESDAY + dt.timedelta(minutes=20)), {})  # the accept check waits half an hour
        self.assertEqual(self.step(TUESDAY + dt.timedelta(hours=1))['accepted'], 0)
        accepted = TUESDAY + dt.timedelta(hours=1, minutes=30)
        self.reader.connected['ada-example'] = {'connected': True, 'connected_at': int(accepted.timestamp() * 1000)}
        self.assertEqual(self.step(TUESDAY + dt.timedelta(hours=2))['accepted'], 1)
        self.assertEqual(len(self.reader.writes()), 1)  # the first message waits two hours after the accept
        self.assertEqual(self.step(accepted + dt.timedelta(hours=2))['step'], 'dm1')
        self.assertEqual(self.reader.writes()[1][:5], ('send', '--profile', 'ada-example', '--text', 'Thanks for connecting, Ada!'))
        self.step(accepted + dt.timedelta(days=2))
        self.assertEqual(len(self.reader.writes()), 2)
        self.assertEqual(self.step(accepted + dt.timedelta(days=3, hours=2))['step'], 'dm2')
        self.assertEqual(self.reader.writes()[2][:3], ('send', '--conversation', 'urn:li:msg_conversation:C1'))
        self.assertEqual(self.reader.writes()[2][4], 'All good so far, Ada?')
        self.assertEqual((self.person()['state'], self.person()['step']), ('done', 'dm2'))
        self.step(accepted + dt.timedelta(days=9))
        self.assertEqual(len(self.reader.writes()), 3)
        with self.store.connect() as db:
            lines = activity_log.page(db, CONFIG, kind='messages')['items']
            steps = db.execute('SELECT step,outcome,revision FROM linkedin_welcome_steps ORDER BY id').fetchall()
        self.assertEqual([tuple(s) for s in steps], [('invite', 'sent', 1), ('accept', 'connected', None), ('dm1', 'sent', 1), ('dm2', 'sent', 1),
                                                     ('end', 'done', None)])
        self.assertIn('LinkedIn message to Ada Example', str(lines))

    def test_nothing_runs_without_the_flag_the_approval_or_outside_hours(self):
        self.assertEqual(self.step(TUESDAY, {**CONFIG, 'linkedin_welcome': False}), {'wait': 'flag'})
        self.assertEqual(self.step(TUESDAY.replace(hour=5)), {'wait': 'hours'})
        self.assertEqual(self.step(dt.datetime(2026, 12, 12, 10, tzinfo=dt.timezone.utc)), {'wait': 'hours'})  # Saturday
        with patch.object(follow_ups, 'careful', return_value=True):
            self.assertEqual(self.step(TUESDAY), {'wait': 'careful'})
        with self.store.connect() as db:
            lw.save(db, {**TEXTS, 'dm2': 'Changed, {first_name}'}, 20, 'ai:zap', TUESDAY.isoformat())
        self.assertEqual(self.step(TUESDAY), {'wait': 'changed'})
        with self.store.connect() as db:
            self.assertFalse(lw.resume(db))  # a change needs a new approval, not a resume
            with self.assertRaises(ValueError):
                lw.approve(db, 1)  # the revision the owner saw is no longer the stored one
            lw.approve(db, 2)
        self.assertEqual(self.reader.calls, [])
        self.assertEqual(self.step(TUESDAY)['invited'], 1)

    def test_approval_needs_all_three_texts(self):
        with self.store.connect() as db:
            lw.save(db, {**TEXTS, 'dm1': ''}, 20, 'ai:zap')
            with self.assertRaises(ValueError):
                lw.approve(db, lw.settings(db)['revision'])
            lw.save(db, {**TEXTS, 'invite': 'x' * 195 + '{first_name}'}, 20, 'ai:zap')
            with self.assertRaises(ValueError):
                lw.approve(db, lw.settings(db)['revision'])

    def test_one_person_once(self):
        with self.store.connect() as db:
            self.assertEqual(lw.add(db, 'Ada Example', 'Ada-Example', 'ai:zap'), 'exists')

    def test_someone_added_through_another_key_is_never_sent_anything(self):
        with self.store.connect() as db:
            lw.add(db, 'Bo Sample', 'bo-sample', 'ai:other', (TUESDAY - dt.timedelta(hours=1)).isoformat())  # due first
        self.assertEqual(self.step(TUESDAY)['invited'], 1)
        self.assertEqual([w[2] for w in self.reader.writes()], ['ada-example'])
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT state,why FROM linkedin_welcome_people WHERE slug='bo-sample'").fetchone()[:], ('stopped', 'source'))

    def test_a_pause_stop_or_delete_during_the_reads_wins_over_the_write(self):
        for change in ('pause', 'stop', 'delete'):
            with self.subTest(change=change):
                with self.store.connect() as db:
                    db.execute('DELETE FROM linkedin_welcome_people')
                    lw.resume(db, TUESDAY.isoformat())
                    lw.add(db, 'Ada Example', 'ada-example', 'ai:zap', TUESDAY.isoformat())
                fake, calls = self.reader, []

                def meanwhile(*args):  # the owner acts while the reader reads the profile
                    calls.append(args)
                    if args[0] == 'invite' and '--yes' not in args:
                        with self.store.connect() as db:
                            {'pause': lambda: lw.pause(db), 'stop': lambda: lw.stop(db),
                             'delete': lambda: db.execute('DELETE FROM linkedin_welcome_people')}[change]()
                    return fake(*args)
                self.assertEqual(lw.step(self.store.connect, CONFIG, meanwhile, TUESDAY.isoformat()), {'wait': 'changed'})
                self.assertEqual([c for c in calls if '--yes' in c], [])
                with self.store.connect() as db:
                    lw.approve(db, lw.settings(db)['revision'])  # Stop turns it off: on again for the next case

    def test_the_first_message_goes_only_to_the_profile_invited(self):
        self.step(TUESDAY)
        self.reader.connected['ada-example'] = {'connected': True}
        self.step(TUESDAY + dt.timedelta(hours=1))
        self.reader.profiles['ada-example'] = {**self.reader.profiles['ada-example'], 'member': 'urn:li:fsd_profile:SOMEONE'}
        self.assertEqual(self.step(TUESDAY + dt.timedelta(hours=4))['why'], 'name')
        self.assertEqual(len(self.reader.writes()), 1)  # only the invite

    def test_delete_permanently_never_takes_someone_else_of_the_same_name(self):
        with self.store.connect() as db:
            lw.add(db, 'Ada Example', 'ada-example-2', 'ai:zap', TUESDAY.isoformat())
            lw.forget(db, {'slugs': ['ada-example'], 'conversations': []}, ['Ada Example'])
            self.assertEqual([r[0] for r in db.execute('SELECT slug FROM linkedin_welcome_people')], ['ada-example-2'])

    def test_what_was_sent_is_sealed_at_rest_and_reads_back(self):
        import contextlib
        import sqlite3
        self.store = machine_main.Store(self.store.path, protect=True)  # message protection on, as a Machine has it
        self.step(TUESDAY)
        with contextlib.closing(sqlite3.connect(self.store.path)) as raw:
            stored = raw.execute("SELECT text FROM linkedin_welcome_steps WHERE step='invite'").fetchone()[0]
        self.assertIsInstance(stored, bytes)
        self.assertNotIn(b'Ada', stored)
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT text FROM linkedin_welcome_steps WHERE step='invite'").fetchone()[0],
                             'Hi Ada, saw you tried our app. Happy to connect!')

    def test_the_approved_account_only_and_its_can_do_things_at_the_last_check(self):
        other = {**CONFIG, 'accounts': [{**ACCOUNT, 'id': 'li-2'}]}
        self.assertEqual(self.step(TUESDAY, other), {'wait': 'no-account'})  # another account than the one approved
        fake, calls = self.reader, []

        def meanwhile(*args):  # Can do things goes off while the reader reads the profile
            calls.append(args)
            if args[0] == 'invite' and '--yes' not in args:
                refuse.return_value = True
            return fake(*args)
        with patch.object(lw.abilities, 'refuse', return_value=False) as refuse:
            self.assertEqual(lw.step(self.store.connect, CONFIG, meanwhile, TUESDAY.isoformat()), {'wait': 'changed'})
        self.assertEqual([c for c in calls if '--yes' in c], [])

    def accepted(self):
        self.step(TUESDAY)
        self.reader.connected['ada-example'] = {'connected': True}
        self.step(TUESDAY + dt.timedelta(hours=1))

    def test_a_reply_read_fresh_before_a_message_stops_it(self):
        self.accepted()
        self.reader.messages = [{'urn': 'urn:li:msg_message:1', 'conversation': 'urn:li:msg_conversation:X', 'fromMe': False,
                                 'from': 'Ada Example', 'at': int((TUESDAY + dt.timedelta(hours=2)).timestamp() * 1000)}]
        self.assertEqual(self.step(TUESDAY + dt.timedelta(hours=4))['why'], 'replied')
        self.assertEqual(len(self.reader.writes()), 1)  # only the invite

    def test_a_reply_check_that_fails_sends_nothing_and_waits(self):
        self.accepted()
        self.reader.answers['sync'] = (2, None, 'linkedin-inbox: the browser did not answer in time; try again')
        self.assertEqual(self.step(TUESDAY + dt.timedelta(hours=4))['wait'], 'busy')
        self.assertEqual(len(self.reader.writes()), 1)
        with self.store.connect() as db:
            self.assertEqual(lw.settings(db)['state'], 'on')

    def test_a_send_id_is_never_reused_after_a_person_is_deleted(self):
        self.step(TUESDAY)
        first = self.reader.writes()[0][6]
        with self.store.connect() as db:
            db.execute('DELETE FROM linkedin_welcome_steps')
            db.execute('DELETE FROM linkedin_welcome_people')
            lw.add(db, 'Ada Example', 'ada-example', 'ai:zap', TUESDAY.isoformat())
        self.step(TUESDAY + dt.timedelta(minutes=10))
        self.assertNotEqual(self.reader.writes()[1][6], first)

    def test_a_dry_run_only_previews(self):
        self.reader.answers['invite'] = (0, {'sent': 'dry-run'}, '')
        self.assertEqual(self.step(TUESDAY, {**CONFIG, 'linkedin_welcome_dry_run': True})['dry-run'], 1)
        self.assertEqual((self.person()['step'], self.person()['state'], self.person()['invited_at']), ('invite', 'waiting', None))

    def test_the_cap_counts_by_the_local_date(self):
        early = dt.datetime(2026, 12, 7, 23, 30, tzinfo=dt.timezone.utc)  # 00:30 on Tuesday in Brussels: Monday in UTC
        with self.store.connect() as db:
            lw.save(db, TEXTS, 1, 'ai:zap')
            lw.approve(db, lw.settings(db)['revision'])
            lw.add(db, 'Bo Sample', 'bo-sample', 'ai:zap', (early - dt.timedelta(hours=1)).isoformat())  # due then; Ada only later
        self.reader.profiles['bo-sample'] = {'slug': 'bo-sample', 'member': 'urn:li:fsd_profile:BO', 'first': 'Bo', 'name': 'Bo Sample', 'relationship': None}
        with patch.object(linkedin_sequences, 'in_hours', return_value=True):
            self.assertEqual(self.step(early)['invited'], 2)  # Bo
        self.assertNotIn('invited', self.step(TUESDAY))  # the same Brussels day: the cap of one is used
        self.assertEqual(len(self.reader.writes()), 1)

    def test_contention_waits_and_an_unclear_invite_with_a_security_check_pauses(self):
        self.reader.profiles['ada-example']['relationship'] = None
        busy = (2, None, 'linkedin-inbox: could not claim the browser lease: held')
        self.reader.answers['invite'] = busy
        self.assertEqual(self.step(TUESDAY), {'wait': 'busy'})
        with self.store.connect() as db:
            self.assertEqual(lw.settings(db)['state'], 'on')
        self.reader.answers['invite'] = (4, {'sent': 'uncertain', 'error': 'security-check'}, '')
        self.assertEqual(self.step(TUESDAY)['outcome'], 'uncertain')
        with self.store.connect() as db:
            self.assertEqual((lw.settings(db)['state'], lw.settings(db)['why']), ('paused', 'security-check'))

    def test_a_gateway_restart_waits_instead_of_pausing(self):
        self.reader.profiles['ada-example']['relationship'] = None
        for err in ("linkedin-inbox: browser command failed: couldn't connect to openclaw.",
                    'linkedin-inbox: browser command failed: gateway closed (1012): service restart',
                    'linkedin-inbox: browser command failed: browser has been closed'):
            self.reader.answers['invite'] = (2, None, err)
            self.assertEqual(self.step(TUESDAY), {'wait': 'busy'})
            with self.store.connect() as db:
                self.assertEqual(lw.settings(db)['state'], 'on')
            self.assertEqual(self.person()['state'], 'waiting')
        self.reader.answers['invite'] = (2, None, 'linkedin-inbox: browser command failed: something else')
        self.assertEqual(self.step(TUESDAY), {'wait': 'failed'})  # anything unknown is tried again later (test_linkedin_trouble.py)

    def test_a_shared_first_name_is_not_the_same_person(self):
        self.assertFalse(lw.same_person('Ada Example', 'Ada Lovelace'))
        self.assertTrue(lw.same_person('Ada Example', 'Dr. Ada M. Example'))

    def test_already_connected_or_invited_is_never_invited(self):
        self.reader.profiles['ada-example']['relationship'] = 'connected'
        self.assertEqual(self.step(TUESDAY)['why'], 'already-connected')
        self.assertEqual(self.reader.writes(), [])
        with self.store.connect() as db:
            lw.add(db, 'Bob Example', 'bob-example', 'ai:zap', TUESDAY.isoformat())
        self.reader.profiles['bob-example'] = {'slug': 'bob-example', 'first': 'Bob', 'name': 'Bob Example', 'relationship': None}
        self.reader.answers['invite'] = (0, {'sent': 'skipped', 'reason': 'already-invited'}, '')
        self.assertEqual(self.step(TUESDAY)['why'], 'already-invited')
        with self.store.connect() as db:
            self.assertEqual([r[0] for r in db.execute("SELECT why FROM linkedin_welcome_people ORDER BY id")], ['already-connected', 'already-invited'])

    def test_delete_permanently_takes_their_rows_steps_and_texts_and_nothing_more_is_sent(self):
        from machine.app import graph_actions
        self.step(TUESDAY)  # the invite went out: a step with its text
        with self.store.connect() as db:
            for slug, name in (('bo-sample', 'Bo Sample'), ('cy-other', 'Cy Other')):
                self.assertEqual(lw.add(db, name, slug, 'ai:zap', TUESDAY.isoformat()), 'added')
            people = [('li:ADA', 'Ada Example', 'https://www.linkedin.com/in/ada-example/'), ('email:bo@example.com', 'Bo Sample', None)]
            for ident, name, url in people:
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,'person',?,1,?,1,?)",
                           (ident, name, TUESDAY.isoformat(), '{"identifiers": ["%s"]}' % ident))
                if url:
                    db.execute("INSERT INTO person_facts(identifier,field,value,rank,source,seen_at) VALUES(?,'linkedin_url',?,2,'linkedin',?)",
                               (ident, url, TUESDAY.isoformat()))
            self.assertTrue(db.execute('SELECT 1 FROM linkedin_welcome_steps WHERE text IS NOT NULL').fetchone())
        for ident, _, _ in people:  # one known by their LinkedIn profile, one only by their full name
            graph_actions.delete_person_everywhere(self.store, {}, ident, workspace=Path(self.store.path).parent / 'workspace')
        with self.store.connect() as db:
            self.assertEqual([r[0] for r in db.execute('SELECT name FROM linkedin_welcome_people')], ['Cy Other'])
            left = db.execute('SELECT DISTINCT person_id FROM linkedin_welcome_steps').fetchall()
            self.assertEqual([r[0] for r in left], [r[0] for r in db.execute('SELECT id FROM linkedin_welcome_people')] if left else [])
        before = len(self.reader.writes())
        self.reader.profiles.clear()
        self.reader.connected['ada-example'] = {'connected': True}  # she accepted: her first message would be due
        for hours in (1, 4, 30):
            self.step(TUESDAY + dt.timedelta(hours=hours))
        self.assertEqual(self.reader.writes()[before:], [])  # Ada's message due by then is gone with her

    def test_known_connection_in_the_graph_is_skipped_before_linkedin(self):
        with patch.object(linkedin_sequences, 'connected_in_graph', return_value=True):
            self.assertEqual(self.step(TUESDAY)['stopped'], 1)
        self.assertEqual(self.reader.calls, [])

    def test_another_name_stops_before_any_write(self):
        self.reader.profiles['ada-example']['name'] = 'Someone Else'
        self.assertEqual(self.step(TUESDAY)['why'], 'name')
        self.assertEqual(self.reader.writes(), [])

    def test_a_reply_stops_it(self):
        self.step(TUESDAY)
        msg = li.event(ACCOUNT, {'urn': 'urn:li:msg_message:(urn:li:fsd_profile:ME,2-R==)', 'conversation': 'urn:li:msg_conversation:(urn:li:fsd_profile:ME,2-X==)',
                                 'with': 'Ada Example', 'from': 'Ada Example', 'fromMe': False, 'at': int((TUESDAY + dt.timedelta(hours=1)).timestamp() * 1000),
                                 'text': 'Thanks!', 'group': False, 'categories': ['INBOX']}, H)
        self.store.commit_page('li', {}, [msg])
        self.reader.connected['ada-example'] = {'connected': True, 'connected_at': int(TUESDAY.timestamp() * 1000)}
        self.step(TUESDAY + dt.timedelta(hours=3))
        self.assertEqual((self.person()['state'], self.person()['why']), ('stopped', 'replied'))
        self.assertEqual(len(self.reader.writes()), 1)

    def test_signed_out_pauses_everything_and_the_person_waits(self):
        self.reader.answers['invite'] = (2, None, 'linkedin-inbox: linkedin is signed out in the openclaw browser')
        self.assertEqual(self.step(TUESDAY), {'pause': 'signed-out'})
        self.assertEqual(self.person()['state'], 'waiting')
        self.assertEqual(self.step(TUESDAY + dt.timedelta(minutes=10)), {'wait': 'signed-out'})
        self.assertEqual(len(self.reader.writes()), 1)
        del self.reader.answers['invite']
        with self.store.connect() as db:
            self.assertTrue(lw.resume(db))
        self.step(TUESDAY + dt.timedelta(minutes=20))
        self.assertEqual(self.reader.writes()[-1][6], self.sid(0))  # nothing was logged, so the same send id

    def test_a_limit_pauses_and_the_next_try_has_a_new_send_id(self):
        self.reader.answers['invite'] = (4, {'sent': 'failed', 'status': 429, 'error': 'limit'}, '')
        self.assertEqual(self.step(TUESDAY), {'pause': 'limit'})
        del self.reader.answers['invite']
        with self.store.connect() as db:
            lw.resume(db)
        self.step(TUESDAY + dt.timedelta(days=1))
        self.assertEqual([w[6] for w in self.reader.writes()], [self.sid(0), self.sid(1)])

    def test_an_unclear_invite_is_never_sent_again(self):
        self.reader.answers['invite'] = (4, {'sent': 'uncertain'}, '')
        self.assertEqual(self.step(TUESDAY)['outcome'], 'uncertain')
        self.assertEqual(self.person()['step'], 'accept')
        self.step(TUESDAY + dt.timedelta(days=21, hours=1))
        self.assertEqual((self.person()['state'], self.person()['why']), ('expired', 'expired'))
        self.assertEqual(len(self.reader.writes()), 1)

    def test_an_unclear_message_stops_that_person(self):
        self.step(TUESDAY)
        self.reader.connected['ada-example'] = {'connected': True, 'connected_at': int(TUESDAY.timestamp() * 1000)}
        self.reader.answers['send'] = (4, {'sent': 'uncertain'}, '')
        self.step(TUESDAY + dt.timedelta(hours=1))
        self.step(TUESDAY + dt.timedelta(hours=3))
        self.assertEqual((self.person()['state'], self.person()['why']), ('stopped', 'unclear'))

    def test_the_daily_cap(self):
        with self.store.connect() as db:
            lw.save(db, TEXTS, 1, 'ai:zap')
            lw.approve(db, lw.settings(db)['revision'])
            lw.add(db, 'Bob Example', 'bob-example', 'ai:zap', TUESDAY.isoformat())
        self.reader.profiles['bob-example'] = {'slug': 'bob-example', 'first': 'Bob', 'name': 'Bob Example', 'relationship': None}
        self.step(TUESDAY)
        self.step(TUESDAY + dt.timedelta(minutes=10))
        self.assertEqual(len(self.reader.writes()), 1)
        self.step(TUESDAY + dt.timedelta(days=1))
        self.assertEqual(len(self.reader.writes()), 2)

    def test_stop_ends_everyone(self):
        with self.store.connect() as db:
            lw.stop(db)
        self.assertEqual((self.person()['state'], self.person()['why']), ('stopped', 'stopped'))
        self.assertEqual(self.step(TUESDAY), {'wait': 'off'})

    def test_dry_run_passes_the_env(self):
        seen = {}
        def run(cmd, **kw):
            seen.update(kw['env'])
            raise lw.subprocess.TimeoutExpired(cmd, 1)
        with patch.object(lw.subprocess, 'run', side_effect=run):
            self.assertEqual(lw.Reader({'accounts': [ACCOUNT]}, ACCOUNT, dry=True)('invite', '--profile', 'x')[0], 124)
        self.assertEqual(seen['LINKEDIN_INBOX_DRY_RUN'], '1')

    def test_slug_from_a_link(self):
        self.assertEqual(lw.slug_of('https://www.linkedin.com/in/Ada-Example/?utm=x'), 'ada-example')
        self.assertIsNone(lw.slug_of('https://example.com/ada'))


class SendLog(unittest.TestCase):
    """Delete permanently in the reader's own send log (lw.forget_sends, the reader's send-people and forget-sends),
    run as the app runs it, in a HOME of its own."""
    BO = 'urn:li:msg_conversation:BO'
    SENDS = [{'at': 't1', 'token': 'welcome:1:invite:1', 'kind': 'invite', 'result': 'intent', 'text': 'Hi Ada, welcome aboard',
              'to': {'slug': 'ada-example', 'name': 'Ada Example', 'member': 'urn:li:fsd_profile:ADA'}},
             {'at': 't2', 'token': 'welcome:1:invite:1', 'kind': 'invite', 'result': 'sent', 'to': {'slug': 'ada-example', 'name': 'Ada Example'}},
             {'at': 't3', 'token': 'm-bo', 'result': 'sent', 'text': 'Hello Bo', 'to': {'conversationUrn': BO, 'name': 'Bo Sample'}, 'conversation': BO},
             {'at': 't4', 'token': 'm-cy', 'result': 'sent', 'text': 'Hello Cy', 'to': {'name': 'Cy Other'}}]

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        env = patch.dict('os.environ', {'HOME': tmp.name})
        env.start()
        self.addCleanup(env.stop)
        self.log = Path(tmp.name) / '.local/share/linkedin-inbox/sends.jsonl'
        self.log.parent.mkdir(parents=True)
        self.log.write_text(''.join(json.dumps(e) + '\n' for e in self.SENDS))

    def reader(self):
        spec = importlib.util.spec_from_file_location('linkedin_inbox_forget', lw.READER)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)  # SENDS_LOG under this test's HOME
        return module

    def test_their_names_profiles_and_texts_go_and_a_used_send_id_still_never_sends_again(self):
        self.assertEqual(lw.forget_sends({}, lambda key: key == 'li:' + self.BO, lw.send_keys(slugs=['Ada-Example'])), 3)
        text = self.log.read_text()
        for gone in ('Ada', 'ada-example', 'ADA', 'Bo Sample', 'Hello Bo', 'welcome:1:invite:1', 'm-bo', self.BO):
            self.assertNotIn(gone, text)
        self.assertIn('Hello Cy', text)  # someone else's stays
        self.assertEqual(self.log.stat().st_mode & 0o777, 0o600)
        reader = self.reader()
        self.assertEqual(self.reader().SENDS_LOG, self.log)
        self.assertEqual(reader.prior_send('welcome:1:invite:1')['result'], 'sent')
        self.assertEqual(reader.prior_send('m-bo')['at'], 't3')
        self.assertIsNone(reader.prior_send('m-new'))
        self.assertEqual(lw.forget_sends({}, lambda key: False, lw.send_keys(slugs=['ada-example'])), 0)  # nothing left to match

    def test_by_full_name_or_send_id_never_a_first_name_alone(self):
        self.assertEqual(lw.forget_sends({}, lambda key: False, lw.send_keys(names=['Cy'], tokens=['m-bo'])), 1)
        self.assertIn('Hello Cy', self.log.read_text())
        self.assertEqual(lw.forget_sends({}, lambda key: False, lw.send_keys(names=['Cy  OTHER'])), 1)
        self.assertEqual([e.get('token') for e in map(json.loads, self.log.read_text().splitlines())], ['welcome:1:invite:1'] * 2 + [None, None])

    def test_a_known_profile_never_takes_a_namesakes_sends(self):
        everyone = graph.name_keys('Cy Other')  # someone of that name was deleted before: not a key for this person
        self.assertEqual(lw.forget_sends({}, lambda key: key in everyone, lw.send_keys(slugs=['cy-other'])), 0)
        self.assertIn('Hello Cy', self.log.read_text())

    def test_an_owed_deletion_keeps_hashes_and_a_retry_takes_exactly_their_sends(self):
        from machine.app import graph_actions
        with self.log.open('a') as f:  # someone else of the same name, on another profile
            f.write(json.dumps({'at': 't5', 'token': 'm-ada2', 'result': 'sent', 'text': 'Hi other Ada',
                                'to': {'slug': 'ada-example-2', 'name': 'Ada Example'}}) + '\n')
        salt, missing = 'k' * 64, {'linkedin_inbox': str(self.log.parent / 'missing')}
        owed = [graph_actions.LINKEDIN_SENDS, *sorted(lw.owed_keys(salt, lw.send_keys(['welcome:1:invite:1'], ['ada-example'])))]
        self.assertFalse(any('ada' in o for o in owed))  # no name, profile or send id in what is owed
        self.assertEqual(graph_actions.forget_in_chats(missing, lambda key: False, only=owed, salt=salt), (0, owed))  # still owed
        self.assertEqual(graph_actions.forget_in_chats({}, lambda key: False, only=owed, salt=salt), (0, []))
        text = self.log.read_text()
        self.assertNotIn('ada-example"', text)
        self.assertIn('Hi other Ada', text)  # the namesake's stay

    def test_a_reader_that_cannot_run_or_read_leaves_the_deletion_owed(self):
        from machine.app import graph_actions
        self.assertIsNone(lw.forget_sends({'linkedin_inbox': str(self.log.parent / 'missing')}, lambda key: True))
        self.assertEqual(graph_actions.forget_in_chats({'linkedin_inbox': str(self.log.parent / 'missing')}, lambda key: True),
                         (0, [graph_actions.LINKEDIN_SENDS]))
        self.assertEqual(graph_actions.forget_in_chats({}, lambda key: False, only=['tg-home']), (0, []))  # not asked for: not run
        self.log.chmod(0)
        try:
            self.assertIsNone(lw.forget_sends({}, lambda key: True))  # a log it can't read is never "nothing to forget"
        finally:
            self.log.chmod(0o600)
        self.assertIn('Hello Bo', self.log.read_text())

    def test_other_line_separators_in_a_text_survive_a_rewrite(self):
        with self.log.open('a', encoding='utf-8') as f:
            f.write(json.dumps({'at': 't6', 'token': 'm-dee', 'result': 'sent', 'text': 'one\u2028two\x85three', 'to': {'name': 'Dee Last'}},
                               ensure_ascii=False) + '\n')
        self.assertEqual(lw.forget_sends({}, lambda key: False, lw.send_keys(tokens=['m-bo'])), 1)
        self.assertEqual(self.reader().prior_send('m-dee')['text'], 'one\u2028two\x85three')


if __name__ == '__main__':
    unittest.main()
