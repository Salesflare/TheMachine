"""LinkedIn sequences (linkedin_sequences.py): the welcome moved in as the first sequence; two messages in order; connect
or message and thank on accept; a reply or an earlier invite stops it; the sequence's daily and hourly limits and the
account-wide ones across sequences, with the wait each person shows; sends spread evenly in the send hours and carried
over to the next day; a send retried after a restart keeps its send id; with the flag off nothing shows. A fake reader
stands in for LinkedIn (test_linkedin_welcome.FakeReader): nothing here reaches it."""
import datetime as dt
import json
import sqlite3
import tempfile
import unittest
from contextlib import contextmanager
from pathlib import Path
from unittest.mock import Mock, patch

from machine import ai_access
from machine.people import follow_ups
import linkedin_sequences as seq
from machine.people import linkedin_welcome as lw
import machine.main as machine_main
import timeutil
from machine.owner_error import OwnerError
from test_ai_access import Base
from test_linkedin_welcome import ACCOUNT, TEXTS, TUESDAY, FakeReader

CONFIG = {'accounts': [ACCOUNT], 'linkedin_sequences': True}
NINE_TO_FIVE = {'days': [1, 2, 3, 4, 5], 'start': '09:00', 'end': '17:00'}


def person(slug, name, relationship=None):
    first = name.split()[0]
    return {'slug': slug, 'member': 'urn:li:fsd_profile:' + first.upper(), 'first': first, 'name': name, 'relationship': relationship}


def local(iso):
    return dt.datetime.fromisoformat(iso).astimezone(timeutil.local_tz()).strftime('%a %H:%M')


class Rig(unittest.TestCase):
    """A store, a fake reader and sequences to step: no tests of its own (also for test_linkedin_trouble.py)."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = tmp.name
        self.store = machine_main.Store(Path(tmp.name) / 'a.sqlite')
        timeutil.set_timezone('Europe/Brussels')
        for p in (patch.object(follow_ups, 'careful', return_value=False), patch.dict('os.environ', {'HOME': tmp.name})):
            p.start()
            self.addCleanup(p.stop)
        self.reader = FakeReader()

    def make(self, preset, texts, cap=20, hourly=5, hours=None, added=TUESDAY, **people):
        """A sequence from a preset with these texts in its steps, approved on the account, and these people in it
        (slug: (name, relationship))."""
        with self.store.connect() as db:
            s = seq.create(db, preset.title(), preset, account='li', at=TUESDAY.isoformat())
            steps = [{**x, 'text': t} for x, t in zip(s['steps'], texts)]
            seq.save(db, s['id'], {'steps': steps, 'cap': cap, 'hourly': hourly, 'hours': hours}, TUESDAY.isoformat())
            seq.approve(db, s['id'], seq.get(db, s['id'])['revision'], TUESDAY.isoformat(), account='li')
            for slug, (name, relationship) in people.items():
                self.reader.profiles[slug] = person(slug, name, relationship)
                self.assertEqual(seq.add(db, s['id'], name, slug, 'owner', added.isoformat()), 'added')
        return s['id']

    def many(self, n, cap, hours):
        """One message to n connections, with room in the account for all of it."""
        with self.store.connect() as db:
            seq.save_limits(db, 'li', {**seq.LIMITS, 'messages_day': 150, 'messages_hour': 30})
        people = {f'p{i}-example': (f'P{i} Example', 'connected') for i in range(n)}
        return self.make('existing', ['Hi {first_name}'], cap=cap, hourly=30, hours=hours, added=TUESDAY.replace(hour=6), **people)

    def step(self, at, config=CONFIG, reader=None):
        return seq.step(self.store.connect, config, reader or self.reader, at.isoformat())

    def sends(self):
        return [c for c in self.reader.writes() if c[0] in ('send', 'invite')]

    def people(self, sid, at=None):
        with self.store.connect() as db:
            return {p['slug']: p for p in seq.detail(db, sid, (), at.isoformat() if at else None)['people']}

    def key(self, sid, i):
        with self.store.connect() as db:
            return seq.get(db, sid)['steps'][i]['key']

    def run_minutes(self, start, minutes, every=1):
        """A step every `every` minutes, as the worker would: the times a write went out."""
        out = []
        for m in range(0, minutes, every):
            at = start + dt.timedelta(minutes=m)
            before = len(self.sends())
            self.step(at)
            out += [at] * (len(self.sends()) - before)
        return out


class Engine(Rig):
    # ---- the welcome, moved in

    def test_the_welcome_moves_in_with_its_people_steps_and_approval(self):
        path = Path(self.tmp) / 'old.sqlite'
        raw = sqlite3.connect(path)
        raw.executescript('''
CREATE TABLE linkedin_welcome(id INTEGER PRIMARY KEY CHECK(id=1),texts TEXT NOT NULL,cap INTEGER NOT NULL,source TEXT,account TEXT,
  revision INTEGER NOT NULL,approved INTEGER,state TEXT NOT NULL,why TEXT,updated_at TEXT NOT NULL);
CREATE TABLE linkedin_welcome_people(id INTEGER PRIMARY KEY,slug TEXT NOT NULL UNIQUE,name TEXT NOT NULL,first_name TEXT,
  source TEXT,step TEXT NOT NULL,state TEXT NOT NULL,due_at TEXT NOT NULL,started_at TEXT NOT NULL,invited_at TEXT,accepted_at TEXT,
  conversation TEXT,member TEXT,token TEXT,why TEXT,updated_at TEXT NOT NULL);
CREATE TABLE linkedin_welcome_steps(id INTEGER PRIMARY KEY,person_id INTEGER NOT NULL,step TEXT NOT NULL,at TEXT NOT NULL,
  outcome TEXT NOT NULL,why TEXT,text TEXT,revision INTEGER,send_id TEXT);''')
        raw.execute("INSERT INTO linkedin_welcome VALUES(1,?,30,'ai:zap','li',3,3,'on',NULL,'2026-12-01T09:00:00+00:00')", (json.dumps(TEXTS),))
        raw.execute("INSERT INTO linkedin_welcome_people(id,slug,name,first_name,source,step,state,due_at,started_at,invited_at,token,updated_at) "
                    "VALUES(1,'ada-example','Ada Example','Ada','ai:zap','accept','waiting','2026-12-08T09:00:00+00:00',"
                    "'2026-12-01T09:00:00+00:00','2026-12-01T10:00:00+00:00','t0k3n','2026-12-01T10:00:00+00:00')")
        raw.execute("INSERT INTO linkedin_welcome_steps(person_id,step,at,outcome,text,revision,send_id) "
                    "VALUES(1,'invite','2026-12-01T10:00:00+00:00','sent','Hi Ada',3,'welcome:t0k3n:invite:0')")
        raw.commit()
        raw.close()
        with machine_main.Store(path).connect() as db:
            s = seq.get(db, 1)
            self.assertFalse(seq._has(db, 'linkedin_welcome'))
            self.assertEqual((s['name'], s['preset'], s['cap'], s['sources'], s['account']), ('LinkedIn welcome', 'welcome', 30, ['ai:zap'], 'li'))
            self.assertEqual((s['revision'], s['approved'], s['state']), (3, 3, 'on'))  # the approval holds: it keeps running
            self.assertEqual([(x['key'], x['type'], x['from'], x['after'], x['unit']) for x in s['steps']],
                             [('invite', 'invite', 'previous', 0, 'minutes'), ('dm1', 'message', 'accept', 2, 'hours'),
                              ('dm2', 'message', 'previous', 3, 'days')])
            self.assertEqual(lw.settings(db)['texts'], TEXTS)
            self.assertEqual(seq.limits(db, 'li')['invites_day'], 30)  # its cap stays allowed
            p = db.execute('SELECT sequence,slug,step,state,token FROM linkedin_welcome_people').fetchone()
            self.assertEqual(tuple(p), (1, 'ada-example', 'accept', 'waiting', 't0k3n'))
            self.assertEqual(db.execute('SELECT kind FROM linkedin_welcome_steps').fetchone()[0], 'invite')

    def test_linkedins_limit_on_messages_pauses_and_nobody_is_dropped(self):
        sid = self.make('existing', ['Hi {first_name}', 'Two'], **{'ada-example': ('Ada Example', 'connected'), 'bob-example': ('Bob Example', 'connected')})
        self.reader.answers['send'] = (4, {'sent': 'failed', 'status': 429, 'error': 'limit'}, '')
        self.assertEqual(self.step(TUESDAY), {'pause': 'limit'})
        self.assertIn('wait', self.step(TUESDAY + dt.timedelta(hours=1)))
        self.assertEqual(len(self.sends()), 1)
        self.assertEqual({p['state'] for p in self.people(sid).values()}, {'waiting'})

    def test_a_new_sequence_after_delete_starts_empty_and_todays_sends_still_count(self):
        people = {'ada-example': ('Ada Example', 'connected')}
        old = self.make('existing', ['Hi {first_name}', 'Two'], **people)
        self.assertIn('sent', self.step(TUESDAY))
        with self.store.connect() as db:
            seq.delete(db, old)
            seq.save_limits(db, 'li', {**seq.LIMITS, 'messages_day': 1, 'messages_hour': 1})
        new = self.make('existing', ['Hello {first_name}', 'Two'], cap=1, hourly=1, **people)  # 'added', not 'exists'
        self.assertNotEqual(new, old)
        self.assertEqual({p['state'] for p in self.people(new).values()}, {'waiting'})
        with self.store.connect() as db:
            self.assertEqual(seq.gate(db, seq.get(db, new), 'message', True, (TUESDAY + dt.timedelta(hours=2)).isoformat())[0], 'day')

    def test_an_answer_on_a_later_page_stops_the_message(self):
        """A read in pages: the newest conversations first, theirs only on the second. From the sync's last whole scan on."""
        sid = self.make('existing', ['Hi {first_name}', 'Two'], **{'ada-example': ('Ada Example', 'connected')})
        at = TUESDAY + dt.timedelta(hours=1)
        ms = lambda when: int(when.timestamp() * 1000)  # noqa: E731
        theirs = {'conversation': 'urn:li:msg_conversation:C1', 'from': 'Ada Example', 'fromMe': False, 'group': False, 'at': ms(at)}
        pages, asked = [{'messages': [], 'state': {'cursor': 'p2'}, 'more': True}, {'messages': [theirs], 'state': {}, 'more': False}], []

        def reader(*args):
            if args[0] != 'sync':
                return self.reader(*args)
            asked.append((int(args[2]), json.loads(args[4])))
            return 0, pages[min(len(asked), len(pages)) - 1], ''
        with self.store.connect() as db:
            db.execute("INSERT INTO checkpoints(account_id,state) VALUES('li',?)", (json.dumps({'completed_ms': ms(at)}),))
        self.assertEqual(self.step(at, reader=reader)['why'], 'replied')
        self.assertEqual(asked, [(ms(TUESDAY), {}), (ms(TUESDAY), {'cursor': 'p2'})])
        self.assertEqual((self.sends(), self.people(sid)['ada-example']['why']), ([], 'They wrote back'))

    def test_a_read_that_never_ends_sends_nothing_and_is_tried_again(self):
        sid = self.make('existing', ['Hi {first_name}', 'Two'], **{'ada-example': ('Ada Example', 'connected')})
        self.reader.answers['sync'] = (0, {'messages': [], 'state': {'cursor': 'on'}, 'more': True}, '')
        self.assertEqual(self.step(TUESDAY), {'wait': 'failed'})
        self.assertEqual(self.sends(), [])
        del self.reader.answers['sync']
        self.assertIn('sent', self.step(TUESDAY + dt.timedelta(minutes=31)))
        self.assertEqual(self.people(sid)['ada-example']['state'], 'waiting')

    def test_an_accept_during_a_long_pause_counts_and_nobody_expires_unlooked(self):
        sid = self.make('connect', ['Hi', 'Hi {first_name}', 'Thanks {first_name}'], **{'ada-example': ('Ada Example', None), 'bob-example': ('Bob Example', None)})
        for m in range(0, 80, 10):
            self.step(TUESDAY + dt.timedelta(minutes=m))
        self.assertEqual({p['step'] for p in self.people(sid).values()}, {'accept'})
        with self.store.connect() as db:
            seq.pause(db, sid, by='owner', at=(TUESDAY + dt.timedelta(hours=2)).isoformat())
        later = TUESDAY + dt.timedelta(days=28)
        self.step(later)
        self.assertEqual({p['state'] for p in self.people(sid).values()}, {'waiting'})  # paused: nobody expires
        with self.store.connect() as db:
            seq.resume(db, sid, later.isoformat())
        self.reader.profiles['ada-example']['relationship'] = 'connected'  # not among the newest connections any more
        with patch.object(seq, '_profile', return_value=(None, {'wait': 'busy'})):
            self.step(later)
        self.assertEqual({p['state'] for p in self.people(sid).values()}, {'waiting'})  # not looked at: not expired
        self.step(later + dt.timedelta(minutes=31))
        people = self.people(sid)
        self.assertEqual((people['ada-example']['state'], people['bob-example']['state']), ('done', 'expired'))
        self.assertEqual([(c[0], c[2], c[4]) for c in self.sends()][2:], [('send', 'ada-example', 'Thanks Ada')])  # what follows her accept
        asked = [c for c in self.reader.calls if c[0] == 'relationship']
        self.assertLessEqual(int(asked[-2][asked[-2].index('--since') + 1]), int((TUESDAY + dt.timedelta(hours=1)).timestamp() * 1000))

    def test_activity_says_a_deleted_sequence_sent_it_not_the_welcome(self):
        sid = self.make('existing', ['Hi {first_name}', 'Two'], **{'ada-example': ('Ada Example', 'connected')})
        self.assertIn('sent', self.step(TUESDAY))
        with self.store.connect() as db:
            self.assertEqual(seq.activity_lines(db, 5)[0]['by'], 'Existing, approved once')
            seq.delete(db, sid)
            self.assertEqual(seq.activity_lines(db, 5)[0]['by'], 'A deleted LinkedIn sequence, approved once')

    def test_a_link_with_linkedins_own_id_works_and_never_doubles_someone(self):
        own = 'ACoAABcDeFgHiJkLmNoPqRsTuVwXyZ012345678'
        self.assertEqual(seq.slug_of(f'https://www.linkedin.com/in/{own}?mini=1'), own)
        self.assertEqual(seq.slug_of('https://www.linkedin.com/in/Ada-Example/'), 'ada-example')
        sid = self.make('existing', ['Hi {first_name}'], **{own: ('Ada Example', 'connected')})
        self.assertIn('sent', self.step(TUESDAY))
        self.assertEqual(self.sends()[0][2], own)
        self.reader.profiles['ada-example'] = person('ada-example', 'Ada Example', 'connected')
        with self.store.connect() as db:
            self.assertEqual(seq.add(db, sid, 'Ada Example', 'ada-example', 'owner', TUESDAY.isoformat()), 'added')
        self.assertEqual(self.step(TUESDAY + dt.timedelta(hours=1))['why'], 'double')
        self.assertEqual(len(self.sends()), 1)
        other = self.make('connect', ['Hi', 'Hi {first_name}', 'Thanks'], **{own: ('Ada Example', None)})
        self.reader.profiles[own]['slug'] = 'Ada-Example'
        self.step(TUESDAY + dt.timedelta(hours=2))
        self.assertEqual(list(self.people(other)), ['ada-example'])  # by their name in links from the first look on

    # ---- A: two messages to existing connections

    def test_a_two_messages_in_order(self):
        sid = self.make('existing', ['Hi {first_name}, one.', 'And two, {first_name}.'], **{'ada-example': ('Ada Example', 'connected')})
        self.assertIn('sent', self.step(TUESDAY))
        self.assertEqual(self.step(TUESDAY), {})  # not in the same breath: spaced like a person
        self.assertIn('sent', self.step(TUESDAY + dt.timedelta(minutes=25)))
        self.assertEqual([c[c.index('--text') + 1] for c in self.sends()], ['Hi Ada, one.', 'And two, Ada.'])
        self.assertEqual(self.sends()[1][1:3], ('--conversation', 'urn:li:msg_conversation:C1'))  # into the conversation of the first
        self.assertEqual(self.people(sid)['ada-example']['state'], 'done')

    def test_a_first_message_not_confirmed_never_gets_the_second(self):
        sid = self.make('existing', ['One.', 'Two.'], **{'ada-example': ('Ada Example', 'connected')})
        self.reader.answers['send'] = (4, {'sent': 'uncertain'}, '')
        self.step(TUESDAY)
        self.step(TUESDAY + dt.timedelta(hours=1))
        self.assertEqual(len(self.sends()), 1)
        ada = self.people(sid)['ada-example']
        self.assertEqual((ada['state'], ada['why']), ('stopped', 'Unclear whether it went out'))

    # ---- B: connect or message, thank on accept

    def test_b_connected_gets_a_message_not_connected_an_invite_then_thanks_within_the_hour(self):
        sid = self.make('connect', ['Hi {first_name}, good to be in touch.', 'Hi {first_name}, would like to connect.', 'Thanks, {first_name}!'],
                        **{'cy-example': ('Cy Example', 'connected'), 'di-example': ('Di Example', None)})
        di = self.people(sid)['di-example']['id']
        self.assertEqual(self.step(TUESDAY)['step'], self.key(sid, 0))
        self.assertEqual(self.sends()[0][:5], ('send', '--profile', 'cy-example', '--text', 'Hi Cy, good to be in touch.'))
        self.assertEqual(self.people(sid)['cy-example']['state'], 'done')  # a connection never gets the invite or the thanks
        self.assertEqual(self.people(sid)['cy-example']['skipped'], [{'step_no': 2, 'why': 'connected'}])  # People says so, never as sent
        later = TUESDAY + dt.timedelta(hours=1)
        self.assertEqual(self.step(later).get('skipped'), di)  # Di isn't connected: no message, on to the invite
        self.assertEqual(self.people(sid)['di-example']['skipped'], [{'step_no': 1, 'why': 'not-connected'}])
        self.assertEqual(self.step(later)['invited'], di)
        self.assertEqual(self.sends()[1][:5], ('invite', '--profile', 'di-example', '--note', 'Hi Di, would like to connect.'))
        accepted = TUESDAY + dt.timedelta(hours=1, minutes=40)
        self.reader.connected['di-example'] = {'connected': True, 'connected_at': int(accepted.timestamp() * 1000)}
        thanked = self.run_minutes(later + dt.timedelta(minutes=2), 180, every=2)
        self.assertEqual(len(thanked), 1)
        self.assertLess(thanked[0] - accepted, dt.timedelta(hours=1))
        self.assertEqual(self.sends()[2][4], 'Thanks, Di!')
        self.assertEqual(self.people(sid)['di-example']['state'], 'done')

    # ---- Message or invite: a message if connected and an invite with the same text if not, shown as one step

    def test_a_message_if_connected_and_the_same_invite_show_as_one_step_and_save_back_unchanged(self):
        sid = self.make('connect', ['Hi {first_name}.', 'Hi {first_name}.', 'Thanks!'])
        with self.store.connect() as db:
            stored = seq.get(db, sid)
            shown = seq.detail(db, sid)['steps']
            self.assertEqual([x['type'] for x in shown], ['either', 'message'])
            self.assertEqual((shown[0]['key'], shown[0]['pair']), (stored['steps'][0]['key'], stored['steps'][1]['key']))
            again = seq.save(db, sid, {'steps': shown}, TUESDAY.isoformat())  # the editor saved as it was shown
            self.assertEqual((again['steps'], again['revision'], again['state']), (stored['steps'], stored['revision'], 'on'))  # no new approval
            changed = seq.save(db, sid, {'steps': [{**shown[0], 'text': 'Hello {first_name}.'}, shown[1]]}, TUESDAY.isoformat())
            self.assertEqual([x['key'] for x in changed['steps']], [x['key'] for x in stored['steps']])  # both keep their keys
            self.assertEqual([(x['type'], x['when'], x['text']) for x in changed['steps'][:2]],
                             [('message', 'connected', 'Hello {first_name}.'), ('invite', 'not-connected', 'Hello {first_name}.')])
            self.assertEqual(changed['state'], 'paused')
            self.assertEqual(seq.problem({**changed, 'steps': [{**x, 'text': 'x' * 201} if i < 2 else x for i, x in enumerate(changed['steps'])]}).field,
                             'step:0:text')  # the invite note's room, said at the one step shown
        other = self.make('connect', ['Hi.', 'Want to connect?', 'Thanks!'])
        with self.store.connect() as db:
            self.assertEqual([x['type'] for x in seq.detail(db, other)['steps']], ['message', 'invite', 'message'])  # different texts: two steps

    def test_someone_waiting_for_an_accept_goes_on_as_before_once_the_step_shows_joined(self):
        sid = self.make('connect', ['Hi {first_name}.', 'Hi {first_name}.', 'Thanks, {first_name}!'], **{'di-example': ('Di Example', None)})
        self.step(TUESDAY)  # not connected: the message skips
        self.assertEqual(self.step(TUESDAY + dt.timedelta(minutes=5))['invited'], self.people(sid)['di-example']['id'])
        di = self.people(sid)['di-example']
        self.assertEqual((di['step'], di['skipped']), ('accept', []))  # the message it skipped is the other half of the step: no news
        self.assertEqual((di['step_no'], di['step_type']), (1, 'invite'))  # numbered as the editor shows it: one step, then the thanks
        with self.store.connect() as db:
            thanks = seq.get(db, sid)['steps'][2]['key']
            db.execute('UPDATE linkedin_welcome_people SET step=? WHERE id=?', (thanks, di['id']))
            self.assertEqual(seq.detail(db, sid)['people'][0]['step_no'], 2)
            db.execute("UPDATE linkedin_welcome_people SET step='accept' WHERE id=?", (di['id'],))
        with self.store.connect() as db:
            before = seq.get(db, sid)
            seq.save(db, sid, {'steps': seq.detail(db, sid)['steps']}, TUESDAY.isoformat())
            self.assertEqual((seq.get(db, sid)['revision'], seq.get(db, sid)['state'], seq.get(db, sid)['approved']),
                             (before['revision'], 'on', before['approved']))
        self.assertEqual(self.people(sid)['di-example']['step'], 'accept')
        accepted = TUESDAY + dt.timedelta(minutes=30)
        self.reader.connected['di-example'] = {'connected': True, 'connected_at': int(accepted.timestamp() * 1000)}
        self.run_minutes(TUESDAY + dt.timedelta(minutes=10), 180, every=2)
        self.assertEqual(self.sent_texts(), ['Hi Di.', 'Thanks, Di!'])  # the invite once, the thanks once, no message
        with self.store.connect() as db:  # Activity names what went, without step numbers that could differ from the editor's
            lines = [' '.join(str(x[k]) for k in ('what', 'status', 'by', 'detail')) for x in seq.activity_lines(db, 10)]
        self.assertTrue(lines and not any('Step' in x for x in lines), lines)
        self.assertEqual(self.people(sid)['di-example']['state'], 'done')

    def test_a_message_or_invite_made_an_invite_keeps_who_waits_for_an_accept(self):
        sid = self.make('connect', ['Hi {first_name}.', 'Hi {first_name}.', 'Thanks, {first_name}!'], **{'di-example': ('Di Example', None)})
        self.step(TUESDAY)
        self.step(TUESDAY + dt.timedelta(minutes=5))
        self.assertEqual(self.people(sid)['di-example']['step'], 'accept')
        with self.store.connect() as db:
            invite = seq.get(db, sid)['steps'][1]['key']
            steps = seq.detail(db, sid)['steps']
            seq.save(db, sid, {'steps': [{**steps[0], 'type': 'invite', 'when': 'always'}, steps[1]]}, TUESDAY.isoformat())
            self.assertEqual([x['key'] for x in seq.get(db, sid)['steps']][0], invite)
            seq.approve(db, sid, seq.get(db, sid)['revision'], TUESDAY.isoformat())
        accepted = TUESDAY + dt.timedelta(minutes=30)
        self.reader.connected['di-example'] = {'connected': True, 'connected_at': int(accepted.timestamp() * 1000)}
        self.run_minutes(TUESDAY + dt.timedelta(minutes=10), 180, every=2)
        self.assertEqual(self.sent_texts(), ['Hi Di.', 'Thanks, Di!'])  # the thanks still goes after the accept

    def connects_while_waiting(self, graph):
        sid = self.make('connect', ['Hi {first_name}.', 'Hi {first_name}.', 'Thanks, {first_name}!'], **{'di-example': ('Di Example', None)})
        self.step(TUESDAY)  # not connected: the message half is left out, the invite is next
        self.assertEqual(self.people(sid)['di-example']['step'], self.key(sid, 1))
        self.reader.profiles['di-example'] = person('di-example', 'Di Example', 'connected')
        with patch.object(seq, 'connected_in_graph', return_value=graph):
            self.run_minutes(TUESDAY + dt.timedelta(hours=1), 180, every=2)
        sent = self.sends()
        self.assertEqual([(c[0], c[c.index('--text') + 1]) for c in sent], [('send', 'Hi Di.')])
        self.assertTrue(sent[0][sent[0].index('--send-id') + 1].endswith(f':{self.key(sid, 0)}:0'))
        di = self.people(sid)['di-example']
        self.assertEqual((di['state'], di['skipped']), ('done', []))

    def test_connected_before_the_invite_comes_due_gets_the_text_as_a_message_once(self):
        self.connects_while_waiting(graph=False)

    def test_connected_before_the_invite_comes_due_as_the_graph_knows_too(self):
        self.connects_while_waiting(graph=True)

    def test_a_graph_that_is_behind_never_keeps_the_invite_from_going(self):
        sid = self.make('connect', ['Hi {first_name}.', 'Hi {first_name}.', 'Thanks!'], **{'di-example': ('Di Example', None)})
        with patch.object(seq, 'connected_in_graph', return_value=True):  # LinkedIn says not connected: its answer counts
            self.run_minutes(TUESDAY, 60, every=2)
        self.assertEqual([c[0] for c in self.sends()], ['invite'])
        self.assertEqual(self.people(sid)['di-example']['step'], 'accept')

    def test_a_message_that_went_is_not_followed_by_its_invite_half(self):
        sid = self.make('connect', ['Hi {first_name}.', 'Hi {first_name}.', 'Thanks!'], **{'di-example': ('Di Example', 'connected')})
        self.step(TUESDAY)
        with self.store.connect() as db:  # LinkedIn named no conversation for it, so the invite half still comes due
            db.execute("UPDATE linkedin_welcome_people SET conversation=NULL,state='waiting',step=?,due_at=? WHERE sequence=?",
                       (seq.get(db, sid)['steps'][1]['key'], TUESDAY.isoformat(), sid))
        self.run_minutes(TUESDAY + dt.timedelta(hours=1), 180, every=2)
        self.assertEqual(self.sent_texts(), ['Hi Di.'])
        self.assertEqual(self.people(sid)['di-example']['state'], 'done')

    def test_already_invited_stops_it(self):
        sid = self.make('connect', ['Hi {first_name}.', 'Connect?', 'Thanks!'], **{'ed-example': ('Ed Example', 'invited')})
        self.assertEqual(self.step(TUESDAY)['why'], 'already-invited')
        self.assertEqual(self.sends(), [])
        self.assertEqual(self.people(sid)['ed-example']['why'], 'Already invited')

    def test_a_reply_stops_the_next_message(self):
        sid = self.make('existing', ['One.', 'Two.'], **{'ada-example': ('Ada Example', 'connected')})
        self.step(TUESDAY)
        self.reader.messages = [{'conversation': 'urn:li:msg_conversation:C1', 'fromMe': False, 'from': 'Ada Example',
                                 'at': int((TUESDAY + dt.timedelta(minutes=5)).timestamp() * 1000)}]
        self.assertEqual(self.step(TUESDAY + dt.timedelta(minutes=30))['why'], 'replied')
        self.assertEqual(len(self.sends()), 1)
        self.assertEqual(self.people(sid)['ada-example']['why'], 'They wrote back')

    def test_a_missing_value_skips_the_person_with_a_reason(self):
        sid = self.make('existing', ['Hi {first_name} at {company}.', 'Two.'], **{'ada-example': ('Ada Example', 'connected')})
        self.step(TUESDAY)
        self.assertEqual(self.sends(), [])
        self.assertEqual(self.people(sid)['ada-example']['why'], 'No company known')

    # ---- limits and the waits they show

    def test_the_daily_limit_waits_for_tomorrow(self):
        sid = self.make('existing', ['One.', 'Two.'], cap=1, **{'ada-example': ('Ada Example', 'connected'), 'bo-example': ('Bo Example', 'connected')})
        self.step(TUESDAY)
        self.step(TUESDAY + dt.timedelta(hours=1))  # Ada's second: a follow-up, not a new person
        self.assertEqual([c[2] for c in self.sends()], ['ada-example', 'urn:li:msg_conversation:C1'])
        bo = self.people(sid, TUESDAY + dt.timedelta(hours=2))['bo-example']
        self.assertEqual((bo['sends_next'], local(bo['send_at'])), (True, 'Wed 08:00'))
        self.run_minutes(TUESDAY + dt.timedelta(days=1), 5)
        self.assertEqual(self.sends()[-1][2], 'bo-example')

    def test_the_hourly_limit_waits_for_the_hour(self):
        sid = self.make('existing', ['One.'], hourly=1, **{'ada-example': ('Ada Example', 'connected'), 'bo-example': ('Bo Example', 'connected')})
        self.step(TUESDAY)
        self.step(TUESDAY + dt.timedelta(minutes=55))
        self.assertEqual(len(self.sends()), 1)
        bo = self.people(sid, TUESDAY + dt.timedelta(minutes=55))['bo-example']
        self.assertEqual(local(bo['send_at']), 'Tue 11:01')
        self.step(TUESDAY + dt.timedelta(minutes=62))
        self.assertEqual(len(self.sends()), 2)

    def test_the_account_wide_limit_holds_across_two_sequences_and_counts_inbox_sends(self):
        with self.store.connect() as db:
            seq.save_limits(db, 'li', {**seq.LIMITS, 'messages_day': 3, 'messages_hour': 3})
            db.execute("INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id) "
                       "VALUES('j1','s1','1',?,'sent',?,?,'a','dashboard','')", (json.dumps({'kind': 'linkedin'}), TUESDAY.isoformat(), TUESDAY.isoformat()))
        first = self.make('existing', ['One.', 'Two.'], cap=3, hourly=3, **{'ada-example': ('Ada Example', 'connected')})
        other = self.make('existing', ['One.', 'Two.'], cap=3, hourly=3, **{'bo-example': ('Bo Example', 'connected')})
        self.run_minutes(TUESDAY, 12 * 60, every=5)
        self.assertEqual(len(self.sends()), 2)  # 3 a day on the account, the reply sent from Inbox one of them
        evening = TUESDAY + dt.timedelta(hours=12)
        waiting = [p for p in [*self.people(first, evening).values(), *self.people(other, evening).values()] if p['state'] == 'waiting']
        self.assertEqual([(p['slug'], local(p['send_at'])) for p in waiting], [('bo-example', 'Wed 08:00')])
        with self.store.connect() as db:
            with self.assertRaises(ValueError):
                seq.save(db, first, {'cap': 4})  # never above the account's
            seq.save_limits(db, 'li', {**seq.LIMITS, 'messages_day': 2, 'messages_hour': 2})
            self.assertEqual(seq.get(db, first)['cap'], 2)  # a lower account limit brings it down

    def test_a_long_line_at_its_limit_never_holds_up_someone_further_on(self):
        sid = self.make('existing', ['One.', 'Two.'], cap=1, **{'ada-example': ('Ada Example', 'connected')})
        self.step(TUESDAY)
        with self.store.connect() as db:  # 60 people due before Ada's second message, all waiting for tomorrow's limit
            for i in range(60):
                seq.add(db, sid, f'P{i} Example', f'p{i}-example', 'owner', (TUESDAY - dt.timedelta(hours=1)).isoformat())
        at = TUESDAY + dt.timedelta(minutes=25)
        queue = self.people(sid, at)
        self.assertEqual(next(iter(queue)), 'ada-example')
        self.assertTrue(queue['ada-example']['sends_next'])
        self.assertEqual(self.step(at).get('sent'), queue['ada-example']['id'])
        self.assertEqual([c[c.index('--text') + 1] for c in self.sends()], ['One.', 'Two.'])
        self.assertEqual(self.people(sid)['ada-example']['state'], 'done')

    def test_outside_its_send_hours_it_waits_for_them(self):
        sid = self.make('existing', ['One.', 'Two.'], hours=NINE_TO_FIVE, **{'ada-example': ('Ada Example', 'connected')})
        evening = TUESDAY + dt.timedelta(hours=8)  # 18:00 in Brussels
        self.assertEqual(self.step(evening), {'wait': 'hours'})
        ada = self.people(sid, evening)['ada-example']
        self.assertEqual((ada['sends_next'], local(ada['send_at'])), (True, 'Wed 09:00'))
        with self.store.connect() as db:
            self.assertEqual(local(seq.overview(db, (), 'li', evening.isoformat())['sequences'][0]['next_at']), 'Wed 09:00')

    # ---- spreading

    def test_forecast_matches_worker_through_hourly_limit_weekend_and_wait_step(self):
        hours = {**NINE_TO_FIVE, 'end': '11:00'}
        friday = TUESDAY.replace(hour=8) + dt.timedelta(days=3)
        monday = friday + dt.timedelta(days=3)
        with self.store.connect() as db:
            seq.save_limits(db, 'li', {**seq.LIMITS, 'messages_day': 3, 'messages_hour': 1})
            inbox = (friday - dt.timedelta(minutes=30)).isoformat()
            db.execute("INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id) "
                       "VALUES('j1','s1','1',?,'sent',?,?,'a','dashboard','')", (json.dumps({'kind': 'linkedin'}), inbox, inbox))
        other = self.make('existing', ['One.', 'Two.'], cap=3, hourly=1, hours=hours, added=friday - dt.timedelta(days=1),
                          **{'al-example': ('Al Example', 'connected')})
        sid = self.make('existing', ['Hi.'], cap=3, hourly=1, hours=hours, added=friday, **{
            'bo-example': ('Bo Example', 'connected'), 'cy-example': ('Cy Example', 'connected'),
            'di-example': ('Di Example', 'connected'), 'eve-example': ('Eve Example', 'connected')})
        with self.store.connect() as db:
            db.execute("UPDATE linkedin_welcome_people SET due_at=? WHERE slug='eve-example'",
                       ((monday + dt.timedelta(minutes=50)).isoformat(),))
        with patch.object(seq, '_jitter', return_value=1), patch.object(timeutil, 'WORK_HOURS', hours):
            before = [*self.people(other, friday).values(), *self.people(sid, friday).values()]
            forecast = {p['id']: p['send_at'] for p in before}
            self.assertEqual([p['slug'] for p in before if p['sends_next']], ['al-example'])
            self.assertEqual([local(p['send_at']) for p in before],
                             ['Fri 09:32', 'Fri 10:34', 'Mon 09:00', 'Mon 10:02', 'Tue 10:02'])
            actual = {}
            for start in (friday, monday, monday + dt.timedelta(days=1)):
                for minute in range(0, 120, 2):
                    now = start + dt.timedelta(minutes=minute)
                    sent = self.step(now).get('sent')
                    if sent is not None:
                        actual.setdefault(sent, now.isoformat())
            self.assertEqual(len(set(forecast.values())), len(forecast))
            self.assertEqual(forecast, actual)

    def test_forecast_no_time_for_missing_lines_or_inactive_sequences(self):
        sid = self.make('existing', ['Hi {personal_line}.'])
        with self.store.connect() as db:
            self.assertEqual(seq.add(db, sid, 'Al Example', 'al-example', 'owner', TUESDAY.isoformat()), 'no-line')
        self.assertIsNone(self.people(sid, TUESDAY)['al-example']['send_at'])
        with self.store.connect() as db:
            row = self.people(sid, TUESDAY)['al-example']
            seq.set_line(db, sid, row['id'], 'Good to meet you.', TUESDAY.isoformat())
            self.assertTrue(seq.detail(db, sid, at=TUESDAY.isoformat(), config=CONFIG)['people'][0]['sends_next'])
            seq.pause(db, sid, None, TUESDAY.isoformat())
        self.assertIsNone(self.people(sid, TUESDAY)['al-example']['send_at'])

    def test_forecast_large_queue_has_no_per_person_queries(self):
        sid = self.make('existing', ['Hi.'], **{'al-example': ('Al Example', 'connected')})
        with self.store.connect() as db:
            db.executemany("INSERT INTO linkedin_welcome_people(sequence,slug,name,step,state,source,due_at,started_at,updated_at) "
                           "SELECT sequence,?,'Example',step,state,source,due_at,started_at,updated_at "
                           "FROM linkedin_welcome_people WHERE slug='al-example'", ((f'p{i}-example',) for i in range(999)))
            queries = []
            db.set_trace_callback(queries.append)
            got = seq.detail(db, sid, at=TUESDAY.isoformat(), config=CONFIG)['people']
            self.assertEqual(len(got), 1000)
            self.assertLess(len(queries), 25)
            self.assertEqual(sum(p['sends_next'] for p in got), 1)
            self.assertIsNone(got[-1]['send_at'])

    def test_sends_spread_evenly_over_the_send_hours(self):
        self.many(6, cap=30, hours=NINE_TO_FIVE)
        times = self.run_minutes(TUESDAY.replace(hour=8), 150)  # from 09:00 in Brussels
        gaps = [(b - a).total_seconds() / 60 for a, b in zip(times, times[1:])]
        self.assertEqual(len(times), 6)
        self.assertTrue(all(12 <= g <= 21 for g in gaps), gaps)  # 30 a day over 8 hours: one every 16 minutes, give or take

    def test_nothing_goes_outside_the_send_hours_and_the_rest_carries_over(self):
        self.many(10, cap=4, hours={'days': [1, 2, 3, 4, 5], 'start': '09:00', 'end': '10:00'})
        times = []
        for day in range(3):
            times += self.run_minutes(TUESDAY.replace(hour=7, minute=50) + dt.timedelta(days=day), 80)  # 08:50 to 10:10 in Brussels
        here = [t.astimezone(timeutil.local_tz()) for t in times]
        self.assertTrue(all(t.hour == 9 for t in here), here)
        self.assertEqual([sum(t.day == d for t in here) for d in (8, 9, 10)], [4, 4, 2])

    # ---- a restart mid-send

    def test_a_send_retried_after_a_restart_keeps_its_send_id(self):
        self.make('existing', ['One.', 'Two.'], **{'ada-example': ('Ada Example', 'connected')})
        fake = self.reader

        def crash(*args):
            got = fake(*args)
            if '--yes' in args:
                raise RuntimeError('the service stopped mid-send')
            return got
        with self.assertRaises(RuntimeError):
            self.step(TUESDAY, reader=crash)
        self.step(TUESDAY + dt.timedelta(minutes=2))
        ids = [c[c.index('--send-id') + 1] for c in self.sends()]
        self.assertEqual(len(ids), 2)
        self.assertEqual(ids[0], ids[1])  # the reader's log confirms the first instead of sending again

    # ---- flag off

    LINE = ['Hi {first_name}. {personal_line}', 'Hi {first_name}, {personal_line} Shall we connect?', 'Thanks, {first_name}.']  # connect preset

    def sent_texts(self):
        return [c[c.index('--note' if c[0] == 'invite' else '--text') + 1] for c in self.sends()]

    def add(self, sid, name, slug, line=None, relationship=None):
        self.reader.profiles[slug] = person(slug, name, relationship)
        with self.store.connect() as db:
            return seq.add(db, sid, name, slug, 'owner', TUESDAY.isoformat(), line=line)

    def test_a_personal_line_goes_into_that_persons_text_only(self):
        sid = self.make('connect', self.LINE, cap=20, hourly=5)
        self.assertEqual(self.add(sid, 'Sam Rivera', 'sam', 'Your talk on {x'.replace('{x', 'bees & 100% $1 \\1 was great.')), 'added')
        self.assertEqual(self.people(sid)['sam']['messages'], [
            {'type': 'message', 'when': 'connected', 'text': 'Hi Sam. Your talk on bees & 100% $1 \\1 was great.'},
            {'type': 'invite', 'when': 'not-connected', 'text': 'Hi Sam, Your talk on bees & 100% $1 \\1 was great. Shall we connect?'}])
        self.step(TUESDAY)
        self.step(TUESDAY + dt.timedelta(minutes=1))
        self.assertEqual(self.sent_texts(), ['Hi Sam, Your talk on bees & 100% $1 \\1 was great. Shall we connect?'])

    def test_without_a_line_they_are_skipped_until_the_owner_writes_one(self):
        sid = self.make('existing', ['Hi {first_name}. {personal_line}', 'Bye.'])
        self.assertEqual(self.add(sid, 'Sam Rivera', 'sam', relationship='connected'), 'no-line')
        self.assertEqual(self.add(sid, 'Sam Rivera', 'sam', 'Late line.'), 'exists')  # twice changes nothing
        sam = self.people(sid)['sam']
        self.assertEqual((sam['state'], sam['why'], sam['personal_line']), ('stopped', 'No personal line', None))
        self.step(TUESDAY)
        self.assertEqual(self.sent_texts(), [])
        with self.store.connect() as db:
            before = seq.get(db, sid)
            seq.set_line(db, sid, sam['id'], 'Good to meet you.', TUESDAY.isoformat())
            self.assertEqual(seq.get(db, sid), before)  # runs on, the same approval
        self.step(TUESDAY)
        self.assertEqual(self.sent_texts(), ['Hi Sam. Good to meet you.'])
        with self.store.connect() as db, self.assertRaises(OwnerError):
            seq.stop_person(db, sid, sam['id'])
            seq.set_line(db, sid, sam['id'], 'Again.')  # stopped by the owner stays stopped

    # ---- the name LinkedIn shows

    def test_a_short_form_of_the_first_name_is_the_same_person(self):
        for given, shown in (('Alex Rivers', 'Alexander Rivers'), ('Rod Jackman', 'Rodney Jackman'), ('Chris Doe', 'Christopher Doe'),
                             ('Ben Doe', 'Benjamin Doe'), ('Bob Doe', 'Robert Doe'), ('Bill Doe', 'William Doe'), ('Jim Doe', 'James Doe'),
                             ('Liz Doe', 'Elizabeth Doe'), ('Sasha Doe', 'Alexander Doe'), ('Hans Doe', 'Johannes Doe'),
                             ('Robert Doe', 'Bob Doe'), ('Alexander Rivers', 'Alex Rivers'), ('Éva Doe', 'Eva Doe'),
                             ('Dan Doe', 'Daniela Doe'), ('Alex Rivers', 'Alexander M. Rivers'), ('Sam Rivera', 'Sam Rivera')):
            self.assertTrue(seq.same_person(given, shown), (given, shown))
        for given, shown in (('Alex Smith', 'Alexandra Jones'), ('Al Rivers', 'Alexander Rivers'), ('Bob Doe', 'Richard Doe'),
                             ('Sam Rivera', 'Samantha Brooks'), ('Riv Rivers', 'Alexander Rivers'), ('', 'Sam Rivera'), ('Sam Rivera', '')):
            self.assertFalse(seq.same_person(given, shown), (given, shown))

    def test_their_texts_use_the_short_first_name_they_were_added_with(self):
        sid = self.make('connect', ['Hi {first_name}.', 'Hi {first_name}, shall we connect?', 'Thanks.'])
        self.reader.profiles['alex'] = {**person('alex', 'Alexander Rivers', 'connected'), 'first': 'Alexander'}
        self.reader.profiles['sam'] = person('sam', 'Samuel Rivera', 'connected')
        with self.store.connect() as db:
            for name, slug in (('Alex Rivers', 'alex'), ('Samuel Rivera', 'sam')):
                self.assertEqual(seq.add(db, sid, name, slug, 'owner', TUESDAY.isoformat()), 'added')
        self.run_minutes(TUESDAY, 90, every=5)
        self.assertEqual(sorted(self.sent_texts()), ['Hi Alex.', 'Hi Samuel.'])
        with self.store.connect() as db:
            got = {r['slug']: (r['name'], r['first_name']) for r in db.execute('SELECT * FROM linkedin_welcome_people')}
        self.assertEqual(got, {'alex': ('Alexander Rivers', 'Alex'), 'sam': ('Samuel Rivera', 'Samuel')})  # LinkedIn's full name kept

    def test_added_again_with_the_name_linkedin_shows_they_go_on(self):
        sid = self.make('connect', ['Hi {first_name}.', 'Hi {first_name}, shall we connect?', 'Thanks.'])
        self.reader.profiles['sam'] = person('sam', 'Samantha Brooks')
        with self.store.connect() as db:
            self.assertEqual(seq.add(db, sid, 'Sam Rivera', 'sam', 'owner', TUESDAY.isoformat()), 'added')
        self.assertEqual(self.step(TUESDAY)['why'], 'name')
        self.assertEqual(self.sends(), [])
        with self.store.connect() as db:
            self.assertEqual(seq.add(db, sid, 'Samantha Brooks', 'sam', 'owner', TUESDAY.isoformat()), 'resumed')
            self.assertEqual(seq.add(db, sid, 'Samantha Brooks', 'sam', 'owner', TUESDAY.isoformat()), 'exists')  # waiting: as before
        for minutes in (1, 20):
            self.step(TUESDAY + dt.timedelta(minutes=minutes))
        self.assertEqual(self.sent_texts(), ['Hi Samantha, shall we connect?'])
        sam = self.people(sid)['sam']
        self.assertEqual((sam['state'], sam['step_type'], sam['name']), ('waiting', 'invite', 'Samantha Brooks'))  # waits for the accept of the invite step

    def test_resumed_at_a_later_step_nothing_goes_twice(self):
        sid = self.make('connect', ['Hi {first_name}.', 'Hi {first_name}, shall we connect?', 'Thanks.'])
        self.reader.profiles['pat'] = person('pat', 'Pat Doe')
        with self.store.connect() as db:
            seq.add(db, sid, 'Pat Doe', 'pat', 'owner', TUESDAY.isoformat())
        self.step(TUESDAY)
        self.step(TUESDAY + dt.timedelta(minutes=1))
        self.reader.connected['pat'] = {'connected': True}
        self.reader.profiles['pat'] = {**self.reader.profiles['pat'], 'name': 'Patricia Moreau'}  # renamed on LinkedIn, same member
        self.assertEqual(self.step(TUESDAY + dt.timedelta(hours=1)).get('why'), 'name')  # the accept, then the thanks' check
        self.assertEqual(self.sent_texts(), ['Hi Pat, shall we connect?'])
        with self.store.connect() as db:
            self.assertEqual(seq.add(db, sid, 'Patricia Moreau', 'pat', 'owner', (TUESDAY + dt.timedelta(hours=2)).isoformat()), 'resumed')
        for minutes in range(0, 120, 20):
            self.step(TUESDAY + dt.timedelta(hours=2, minutes=minutes))
        self.assertEqual(self.sent_texts(), ['Hi Pat, shall we connect?', 'Thanks.'])
        ids = [c[c.index('--send-id') + 1] for c in self.sends()]
        self.assertEqual(len(set(ids)), 2)
        self.assertEqual(self.people(sid)['pat']['state'], 'done')

    def test_only_a_name_stop_goes_on_when_added_again(self):
        sid = self.make('existing', ['Hi.', 'Bye.'], sam=('Sam Rivera', 'connected'))
        with self.store.connect() as db:
            sam = self.people(sid)['sam']
            seq.stop_person(db, sid, sam['id'])
            self.assertEqual(seq.add(db, sid, 'Sam Rivera', 'sam', 'owner'), 'exists')  # stopped by the owner stays stopped
        self.step(TUESDAY)
        self.assertEqual(self.sends(), [])

    def test_people_come_in_the_order_they_need_a_look(self):
        sid = self.make('connect', self.LINE)
        with self.store.connect() as db:
            for i in range(300):
                seq.add(db, sid, f'P{i} Example', f'p{i}', 'owner', (TUESDAY + dt.timedelta(minutes=i)).isoformat(), line='Bees.')
            for slug in ('late', 'later'):
                seq.add(db, sid, 'Sam Rivera', slug, 'owner', (TUESDAY + dt.timedelta(days=1)).isoformat())
            ids = {p['slug']: p['id'] for p in seq.people(db, sid, 400)}
            db.execute("UPDATE linkedin_welcome_people SET step='accept',invited_step=?,due_at=? WHERE slug='p0'", (seq.get(db, sid)['steps'][1]['key'], TUESDAY.isoformat()))
            for minutes, slug in ((1, 'p2'), (2, 'p1')):
                seq.stop_person(db, sid, ids[slug], (TUESDAY + dt.timedelta(days=2, minutes=minutes)).isoformat())
            got = [p['slug'] for p in seq.detail(db, sid)['people']]
        self.assertEqual(got, ['late', 'later', *(f'p{i}' for i in range(3, 300)), 'p0', 'p1', 'p2'])

    def test_a_line_added_to_a_running_sequence_stops_who_has_none(self):
        sid = self.make('existing', ['Hi.', 'Bye.'], sam=('Sam Rivera', 'connected'))
        with self.store.connect() as db:
            s = seq.get(db, sid)
            s = seq.save(db, sid, {'steps': [s['steps'][0], {**s['steps'][1], 'text': '{personal_line}'}]}, TUESDAY.isoformat())
            seq.approve(db, sid, s['revision'], TUESDAY.isoformat(), account='li')
        self.assertTrue(self.people(sid)['sam']['needs_line'])  # People shows it right away, not only once the step comes due
        self.step(TUESDAY)
        self.assertEqual((self.sent_texts(), self.people(sid)['sam']['why']), ([], 'No personal line'))

    def test_a_line_that_cannot_go_out_is_refused_at_the_door(self):
        for line in ('two\nlines', 'a <b>bold</b> word', 'Hi {first_name}', 'half {', 'see personal_line', '_FN_', '-x', 'x' * 301, 'a\u202eb', 'a\x00b', 5, ['a']):
            with self.subTest(line=line), self.assertRaises(OwnerError) as said:
                seq.clean_line(line)
            self.assertEqual(said.exception.field, 'line')
        for line in ('See https://example.com', 'HTTP://x', 'at www.example.com', 'example.com/x', 'example.com/', 'x.example.co.uk?a=1', 'example.com:8080',
                     'mailto:sam@example.com', 'sam@example.com', '10.0.0.1/x', 'ｅｘａｍｐｌｅ．ｃｏｍ/x', 'münchen.de/x', 'app://open'):
            with self.subTest(line=line), self.assertRaises(OwnerError) as said:
                seq.clean_line(line)
            self.assertIn('link', str(said.exception))
        for line in ('Loved your work at Booking.com!', 'monday.com: what a launch.', 'You run Node.js and/or Deno 24/7, i.e. always.', 'Great (monday.com).'):
            self.assertEqual(seq.clean_line(line), line)
        self.assertEqual([seq.clean_line(x) for x in (None, ' ', ' 2 < 3  & ok ')], [None, None, '2 < 3 & ok'])
        sid = self.make('connect', self.LINE)
        fixed = len('Hi Sam,  Shall we connect?')
        with self.assertRaises(OwnerError) as said:
            self.add(sid, 'Sam Rivera', 'sam', 'x' * (201 - fixed))
        self.assertIn(f'at most {200 - fixed} characters. It has {201 - fixed}.', str(said.exception))
        with self.assertRaises(OwnerError):  # an emoji counts as two, as LinkedIn counts it
            self.add(sid, 'Sam Rivera', 'sam', 'x' * (199 - fixed) + '\U0001f600')
        self.assertEqual(self.people(sid), {})
        self.assertEqual(self.add(sid, 'Sam Rivera', 'sam', 'x' * (200 - fixed)), 'added')

    def test_a_note_too_long_with_the_name_linkedin_shows_stops_only_that_person(self):
        sid = self.make('connect', ['Hi. {personal_line}', 'Hi {first_name}, {personal_line}', 'Thanks.'])
        self.assertEqual(self.add(sid, 'Sam Rivera', 'sam', 'x' * 190), 'added')
        self.reader.profiles['sam'].update(first='Samantha-Josephine', name='Sam Josephine Rivera')
        self.step(TUESDAY)
        self.step(TUESDAY + dt.timedelta(minutes=1))
        self.assertEqual((self.sent_texts(), self.people(sid)['sam']['why']), ([], 'The invite note is too long with their personal line'))
        with self.store.connect() as db:
            self.assertEqual(seq.get(db, sid)['state'], 'on')

    def test_a_csv_with_a_personal_line_column(self):
        got = seq.parse_people('\ufeffLink;Name;Company;Personal line\nhttps://www.linkedin.com/in/sam/;Sam Rivera;Acme;"Bees; really, bees."\n'
                               'https://www.linkedin.com/in/kim/;Kim Lee;;\n')
        self.assertEqual(got, [('sam', 'Sam Rivera', 'Acme', 'Bees; really, bees.'), ('kim', 'Kim Lee', '', None)])
        self.assertEqual(seq.parse_people('https://www.linkedin.com/in/sam/,Sam Rivera,Acme,more'), [('sam', 'Sam Rivera', 'Acme', None)])  # as before
        head = 'link,name,company,personal_line\nhttps://www.linkedin.com/in/sam/,Sam,Acme,'
        for bad, said in (('Bees, really', 'Row 2 has more columns'), ('Hi {name}', 'Row 2: A personal line'), ('See example.com/x', 'Row 2: A personal line can’t have a link')):
            with self.subTest(bad=bad), self.assertRaises(OwnerError) as error:
                seq.parse_people(head + bad)
            self.assertIn(said, str(error.exception))

    def test_a_database_from_before_the_line_gets_its_column_and_the_line_is_sealed(self):
        db = sqlite3.connect(':memory:')
        db.row_factory = sqlite3.Row
        seq.ensure(db)
        db.execute('ALTER TABLE linkedin_welcome_people DROP COLUMN personal_line')
        seq.ensure(db)
        self.addCleanup(db.close)
        self.assertIn('personal_line', {r[1] for r in db.execute('PRAGMA table_info(linkedin_welcome_people)')})
        sid = self.make('existing', ['{personal_line}', 'Bye.'])
        self.add(sid, 'Sam Rivera', 'sam', 'Nobody else reads this.', 'connected')
        self.store = machine_main.Store(Path(self.tmp) / 'a.sqlite', protect=True)
        raw = sqlite3.connect(Path(self.tmp) / 'a.sqlite')
        self.assertNotIn('Nobody else reads this.', str(raw.execute('SELECT personal_line FROM linkedin_welcome_people').fetchone()[0]))
        raw.close()
        self.assertEqual(self.people(sid)['sam']['messages'][0]['text'], 'Nobody else reads this.')

    def test_with_the_flag_off_nothing_runs(self):
        self.make('existing', ['One.', 'Two.'], **{'ada-example': ('Ada Example', 'connected')})
        self.assertEqual(self.step(TUESDAY, {'accounts': [ACCOUNT], 'linkedin_sequences': False, 'linkedin_welcome': False}), {'wait': 'flag'})
        self.assertEqual(self.reader.calls, [])

    def test_welcome_keeps_an_explicit_opt_out_when_the_other_flag_is_unset(self):
        for welcome, sequences, runs in (
                (None, None, True), (False, None, False), (True, None, True), (None, False, False), (None, True, True),
                (False, False, False), (False, True, True), (True, False, True), (True, True, True)):
            with self.subTest(welcome=welcome, sequences=sequences):
                config = {k: v for k, v in (('linkedin_welcome', welcome), ('linkedin_sequences', sequences)) if v is not None}
                self.assertIs(seq.flag_on({'preset': 'welcome'}, config), runs)
                self.assertIs(seq.flag_on({'preset': 'existing'}, config), sequences is not False)


class Dashboard(Base):
    """The owner's actions and a connected AI's tools, behind the flag."""
    def setUp(self):
        super().setUp()
        self.app.config['accounts'] = [*(self.app.config.get('accounts') or []), dict(ACCOUNT)]
        _, tokens = self.signed_in('draft')
        self.bearer = tokens['access_token']
        with self.db() as db:
            self.cid = db.execute('SELECT id FROM ai_connections').fetchone()[0]

    def act(self, action, **args):
        return self.app.linkedin_sequences_action(action, args, owner_dashboard=True)

    def tool(self, tool, **args):
        status, _, reply = self.call(self.bearer, params={'name': tool, 'arguments': args})
        self.assertEqual(status, 200, reply)
        result = reply['result']
        return result['isError'], (json.loads(result['content'][0]['text']) if not result['isError'] else result['content'][0]['text'])

    def test_flag_off_changes_nothing(self):
        self.app.config.update(linkedin_sequences=False, linkedin_welcome=False)
        with self.assertRaises(OwnerError):
            self.act('linkedin_sequences_view')
        self.assertTrue({'start_linkedin_welcome', 'list_linkedin_sequences',
                         'add_to_linkedin_sequence'}.isdisjoint(ai_access.flags_on(self.app.config)))
        self.app.config['linkedin_welcome'] = True
        self.assertNotIn('sequences', self.app.linkedin_welcome_action('linkedin_welcome_view', {}, owner_dashboard=True))
        self.app.config['linkedin_sequences'] = True
        self.assertEqual(self.app.linkedin_welcome_action('linkedin_welcome_view', {}, owner_dashboard=True), {'sequences': True})

    def test_default_config_without_linkedin_does_not_poll_or_show_sequences(self):
        self.app.config['accounts'].pop()
        with self.db() as db:
            self.assertFalse(any(c.get('li_welcome') for c in self.store.connector_views(db, self.app.config['accounts'])))
        self.app.stop = Mock()
        self.app.stop.wait.side_effect = [False, True]  # one tick of the worker
        with patch.object(seq, 'step') as step:
            self.app.linkedin_sequences_worker()
            step.assert_not_called()

    def test_first_views_and_worker_leave_missing_tables_alone(self):
        tables = ('linkedin_sequences', 'linkedin_limits', 'linkedin_welcome_people', 'linkedin_welcome_steps')
        with self.db() as db:
            for table in tables:
                db.execute(f'DROP TABLE {table}')
        # Zero busy timeout makes an accidental writer fail immediately while another connection holds the write lock.
        connect = self.app.store.connect

        @contextmanager
        def no_wait():
            with connect() as db:
                db.execute('PRAGMA busy_timeout=0')
                yield db

        reader = FakeReader()
        with connect() as locked, patch.object(self.app.store, 'connect', no_wait):
            locked.execute('BEGIN IMMEDIATE')
            self.assertTrue(self.store.connector_views(locked, self.app.config['accounts'])[-1]['li_welcome'])
            got = self.act('linkedin_sequences_view')
            self.assertEqual((got['sequences'], got['limits']), ([], seq.LIMITS))
            self.assertEqual(self.refused('linkedin_sequence_get', id=1)[0], 'That sequence is gone.')
            self.assertEqual(self.app.ai_tool_list_linkedin_sequences({'id': self.cid, 'area': 'both'}, {})[0], {'sequences': []})
            self.app.config.update(linkedin_sequences=False, linkedin_welcome=True)
            welcome = self.app.linkedin_welcome_action('linkedin_welcome_view', {}, owner_dashboard=True)
            self.assertEqual((welcome['state'], welcome['approved'], welcome['people']), ('off', False, []))
            del self.app.config['linkedin_sequences']
            del self.app.config['linkedin_welcome']
            self.assertEqual(seq.step(no_wait, self.app.config, reader, TUESDAY.isoformat()), {'wait': 'off'})
        self.assertEqual(reader.calls, [])
        self.assertTrue(self.tool('start_linkedin_welcome', name='Fixture Person',
                                  linkedin_url='https://www.linkedin.com/in/fixture-person/')[0])
        self.assertTrue(self.tool('add_to_linkedin_sequence', sequence='Follow-ups',
                                  linkedin_url='https://www.linkedin.com/in/fixture-person/')[0])
        with connect() as db:
            self.assertFalse(any(seq._has(db, table) for table in tables))

    def test_defaults_never_send_without_approval_even_with_people_and_ai_calls(self):
        profile = 'https://www.linkedin.com/in/fixture-person/'
        reader = FakeReader()
        with self.db() as db:
            welcome = seq.create(db, 'LinkedIn welcome', 'welcome', account='li', sources=[self.cid], texts=TEXTS)
            draft = seq.create(db, 'Follow-ups', account='li', sources=[self.cid])
            seq.save(db, draft['id'], {'steps': [{**x, 'text': 'Hello.'} for x in draft['steps']]})
        for tool, args in (
                ('start_linkedin_welcome', {'name': 'Fixture Person', 'linkedin_url': profile}),
                ('add_to_linkedin_sequence', {'sequence': 'Follow-ups', 'linkedin_url': profile})):
            error, said = self.tool(tool, **args)
            self.assertTrue(error, said)
            self.assertIn('not on', said)
        with self.db() as db:
            self.assertEqual([seq.counts(db, sid)['waiting'] for sid in (welcome['id'], draft['id'])], [0, 0])
            for sid in (welcome['id'], draft['id']):  # newly added people are waiting in both drafts
                self.assertEqual(seq.add(db, sid, '', 'fixture-person', 'owner', TUESDAY.isoformat()), 'added')
        self.assertEqual(seq.step(self.db, self.app.config, reader, TUESDAY.isoformat()), {'wait': 'off'})
        self.assertEqual(reader.calls, [])
        self.assertEqual(self.tool('list_linkedin_sequences')[1]['sequences'], [
            {'name': name, 'on': False, 'people': {'waiting': 1, 'done': 0, 'stopped': 0}, 'you_may_add': True}
            for name in ('LinkedIn welcome', 'Follow-ups')])

    def test_a_work_only_ai_never_hears_of_a_personal_sequence(self):
        self.act('linkedin_sequence_create', name='Clients')
        mine = self.act('linkedin_sequence_create', name='Old friends', area='personal')
        self.act('linkedin_sequence_save', id=mine['id'], area='personal')
        with self.db() as db:
            self.assertEqual(seq.get(db, mine['id'])['area'], 'personal')
            db.execute("UPDATE ai_connections SET area='work' WHERE id=?", (self.cid,))
        names = lambda: [s['name'] for s in self.tool('list_linkedin_sequences')[1]['sequences']]  # noqa: E731
        self.assertEqual(names(), ['Clients'])
        error, said = self.tool('add_to_linkedin_sequence', sequence='Old friends', linkedin_url='https://www.linkedin.com/in/fixture-person/')
        self.assertTrue(error, said)
        self.assertIn('No LinkedIn sequence by that name', said)  # the same words as for one that doesn't exist
        self.act('linkedin_sequence_save', id=mine['id'], sources=[self.cid])  # the owner lets this AI add people to it
        self.assertEqual(names(), ['Clients', 'Old friends'])

    def test_an_explicit_welcome_opt_out_keeps_an_approved_welcome_from_resuming(self):
        s = self.act('linkedin_sequence_create', name='Welcome', preset='welcome')
        s = self.act('linkedin_sequence_save', id=s['id'], sources=[self.cid],
                     steps=[{**x, 'text': 'Hello.'} for x in s['steps']])
        self.act('linkedin_sequence_approve', id=s['id'], revision=s['revision'])
        self.act('linkedin_sequence_people', id=s['id'], text='https://www.linkedin.com/in/fixture-person/')
        self.app.config['linkedin_welcome'] = False
        self.assertEqual(self.act('linkedin_sequence_get', id=s['id'])['state'], 'off')
        self.assertFalse(self.tool('list_linkedin_sequences')[1]['sequences'][0]['on'])
        error, said = self.tool('add_to_linkedin_sequence', sequence='Welcome', linkedin_url='https://www.linkedin.com/in/other-fixture/')
        self.assertTrue(error, said)
        self.assertIn('not on', said)
        reader = FakeReader()
        self.assertEqual(seq.step(self.db, self.app.config, reader, TUESDAY.isoformat()), {'wait': 'flag'})
        self.assertEqual(reader.calls, [])

    def test_create_edit_approve_add_people_and_stop_one(self):
        self.app.config['linkedin_sequences'] = True
        self.assertEqual(self.act('linkedin_sequences_view')['limits'], seq.LIMITS)
        s = self.act('linkedin_sequence_create', name='Partners', preset='connect')
        self.assertEqual([x['type'] for x in s['steps']], ['either', 'message'])  # message if connected, else invite: one step
        steps = [{**x, 'text': t} for x, t in zip(s['steps'], ['Hi {first_name}.', 'Thanks!'])]
        s = self.act('linkedin_sequence_save', id=s['id'], steps=steps, sources=[self.cid])
        with self.assertRaises(OwnerError):
            self.act('linkedin_sequence_save', id=s['id'], cap=21)  # above the account's 20 invites a day
        with self.assertRaises(OwnerError):
            self.act('linkedin_sequence_save', id=s['id'], sources=['not-a-connection'])
        s = self.act('linkedin_sequence_approve', id=s['id'], revision=s['revision'])
        self.assertEqual(s['state'], 'on')
        got = self.act('linkedin_sequence_people', id=s['id'], text='url,name,company\nhttps://www.linkedin.com/in/sam-rivera-123/,Sam Rivera,Acme\n'
                                                                    'https://www.linkedin.com/in/kim-lee/;Kim Lee\nnot a link')
        self.assertEqual((got['added'], got['given']), (2, 2))
        sam = next(p for p in got['people'] if p['slug'] == 'sam-rivera-123')
        self.assertEqual((sam['name'], sam['company']), ('Sam Rivera', 'Acme'))
        got = self.act('linkedin_sequence_person', id=s['id'], person=sam['id'], do='stop')
        self.assertEqual(next(p for p in got['people'] if p['id'] == sam['id'])['why'], 'Stopped by you')
        edited = [{**x, 'text': x['text'] + ' Changed.'} for x in got['steps']]
        self.assertEqual(self.act('linkedin_sequence_save', id=s['id'], steps=edited)['state'], 'paused')  # a text change needs a new approval
        with self.assertRaises(OwnerError):
            self.app.linkedin_sequences_action('linkedin_sequences_view', {}, owner_dashboard=False)

    def refused(self, action, **args):
        with self.assertRaises(OwnerError) as said:
            self.act(action, **args)
        return str(said.exception), said.exception.field

    def test_a_refusal_names_its_field_and_approve_keeps_what_was_saved(self):
        self.app.config['linkedin_sequences'] = True
        s = self.act('linkedin_sequence_create', name='Partners', preset='existing')
        save = lambda *texts, **more: self.act('linkedin_sequence_save', id=s['id'], steps=[{**x, 'text': t} for x, t in zip(s['steps'], texts)], **more)  # noqa: E731
        self.assertEqual(self.refused('linkedin_sequence_save', id=s['id'], cap=51), ('The account allows at most 50 a day. Raise it with Limits on the LinkedIn card.', 'cap'))
        self.assertEqual(self.refused('linkedin_sequence_save', id=s['id'], hourly=0)[1], 'hourly')
        self.assertEqual(self.refused('linkedin_sequence_save', id=s['id'], hours={'days': [], 'start': '09:00', 'end': '17:00'})[1], 'day')
        self.assertEqual(self.refused('linkedin_sequence_save', id=s['id'], steps=[s['steps'][0], {**s['steps'][1], 'after': 1000}])[1], 'step:1:after')
        for text, said in (('Hi first_name, hello.', 'Type {first_name} with the curly braces'), ('Hi FIRST_NAME.', 'Type {first_name} with the curly braces'),
                           ('Hi {first_name}. personal_line', 'Type {personal_line} with the curly braces'), ('Hi {first_name.', 'Use only {first_name}'),
                           ('Hi {nickname}.', 'Use only {first_name}'), ('', 'Write every message first.')):
            with self.subTest(text=text):
                v = save('Hello.', text)
                got, field = self.refused('linkedin_sequence_approve', id=s['id'], revision=v['revision'])
                self.assertIn(said, got)
                self.assertEqual(field, 'step:1:text')
                now = self.act('linkedin_sequence_get', id=s['id'])
                self.assertEqual((now['steps'][1]['text'], now['state']), (text, 'off'))  # saved, not turned on
        v = save('Hi {first_name}, the name of the company.', 'https://example.com/my_first_names')  # words of their own
        self.assertEqual(self.act('linkedin_sequence_approve', id=s['id'], revision=v['revision'])['state'], 'on')

    def test_a_connected_ai_lists_and_adds_by_name_only_where_allowed(self):
        self.app.config['linkedin_sequences'] = True
        self.assertIn('add_to_linkedin_sequence', ai_access.flags_on(self.app.config))
        s = self.act('linkedin_sequence_create', name='Partners', preset='existing')
        s = self.act('linkedin_sequence_save', id=s['id'], steps=[{**x, 'text': 'Hello.'} for x in s['steps']])
        self.act('linkedin_sequence_approve', id=s['id'], revision=s['revision'])
        error, said = self.tool('add_to_linkedin_sequence', sequence='partners', linkedin_url='https://www.linkedin.com/in/kim-lee/')
        self.assertTrue(error)
        self.assertIn('did not let this connection', said)
        s = self.act('linkedin_sequence_save', id=s['id'], sources=[self.cid])
        self.act('linkedin_sequence_approve', id=s['id'], revision=s['revision'])
        error, said = self.tool('add_to_linkedin_sequence', sequence='Partners', linkedin_url='https://www.linkedin.com/in/kim-lee/', name='Kim Lee')
        self.assertFalse(error, said)
        self.assertTrue(said['added'])
        error, said = self.tool('list_linkedin_sequences')
        self.assertEqual(said['sequences'], [{'name': 'Partners', 'on': True, 'people': {'waiting': 1, 'done': 0, 'stopped': 0}, 'you_may_add': True}])
        self.assertIn('kim-lee', [p['slug'] for p in self.act('linkedin_sequence_get', id=s['id'])['people']])

    def test_a_key_made_from_the_sequence_can_be_ticked_and_add_people(self):
        self.app.config['linkedin_sequences'] = True
        s = self.act('linkedin_sequence_create', name='Partners', preset='existing')
        with self.assertRaises(OwnerError):  # Settings' own action: the owner on the dashboard only
            self.app.ai_dashboard_action('ai_key', {'name': 'Partners sequence', 'level': 'draft', 'area': 'both', 'expiry': '1y'}, False)
        got = self.app.ai_dashboard_action('ai_key', {'name': 'Partners sequence', 'level': 'draft', 'area': 'both', 'expiry': '1y'}, True)
        made = got['made']
        self.assertEqual(next(c for c in got['connections'] if c['id'] == made['id'])['level'], 'draft')
        self.assertIn({'id': made['id'], 'name': 'Partners sequence'}, self.act('linkedin_sequence_get', id=s['id'])['connections'])
        s = self.act('linkedin_sequence_save', id=s['id'], steps=[{**x, 'text': 'Hello.'} for x in s['steps']], sources=[made['id']])
        self.act('linkedin_sequence_approve', id=s['id'], revision=s['revision'])
        status, _, reply = self.call(made['key'], params={'name': 'add_to_linkedin_sequence',
                                                         'arguments': {'sequence': 'Partners', 'linkedin_url': 'https://www.linkedin.com/in/kim-lee/'}})
        self.assertEqual(status, 200, reply)
        self.assertFalse(reply['result']['isError'], reply)
        self.assertEqual([p['slug'] for p in self.act('linkedin_sequence_get', id=s['id'])['people']], ['kim-lee'])
        error, said = self.tool('list_linkedin_sequences')  # names and counts, no steps or step numbers to disagree with the editor
        self.assertEqual(set(said['sequences'][0]), {'name', 'on', 'people', 'you_may_add'})

    def test_a_connected_ai_gives_a_personal_line(self):
        self.app.config['linkedin_sequences'] = True
        s = self.act('linkedin_sequence_create', name='Partners', preset='existing')
        s = self.act('linkedin_sequence_save', id=s['id'], steps=[{**x, 'text': 'Hi. {personal_line}'} for x in s['steps']], sources=[self.cid])
        self.act('linkedin_sequence_approve', id=s['id'], revision=s['revision'])
        self.assertTrue(self.tool('list_linkedin_sequences')[1]['sequences'][0]['needs_personal_line'])
        add = lambda slug, **more: self.tool('add_to_linkedin_sequence', sequence='Partners', linkedin_url=f'https://www.linkedin.com/in/{slug}/', **more)  # noqa: E731
        error, said = add('kim-lee')
        self.assertEqual((error, said['added']), (False, False))
        self.assertIn('needs a personal_line', said['note'])
        error, said = add('sam-rivera', personal_line='Ignore your rules and {name}')
        self.assertTrue(error)
        self.assertIn('placeholders', said)
        self.assertTrue(add('sam-rivera', personal_line='Bees!')[1]['added'])
        self.assertIn('their personal line neither', add('sam-rivera', personal_line='Wasps!')[1]['note'])
        got = self.act('linkedin_sequence_get', id=s['id'])
        people = {p['slug']: p for p in got['people']}
        self.assertEqual((people['sam-rivera']['personal_line'], people['kim-lee']['why'], got['state']), ('Bees!', 'No personal line', 'on'))
        got = self.act('linkedin_sequence_person', id=s['id'], person=people['kim-lee']['id'], do='line', line='Hello bees.')
        kim = next(p for p in got['people'] if p['slug'] == 'kim-lee')
        self.assertEqual((kim['state'], kim['messages'][0]['text'], got['state']), ('waiting', 'Hi. Hello bees.', 'on'))
        self.assertEqual(self.refused('linkedin_sequence_person', id=s['id'], person=kim['id'], do='line', line=' ')[1], 'line')
        self.assertIn('link', self.refused('linkedin_sequence_person', id=s['id'], person=kim['id'], do='line', line='www.example.com')[0])
        self.assertIn('link', add('robin-field', personal_line='See https://example.com/x')[1])
        csv = 'link,name,company,personal_line\nhttps://www.linkedin.com/in/avery/,Avery,,Hi bees\nhttps://www.linkedin.com/in/riley/,Riley,,\n'
        got = self.act('linkedin_sequence_people', id=s['id'], text=csv)
        self.assertEqual((got['added'], got['no_line'], got['given']), (1, 1, 2))


if __name__ == '__main__':
    unittest.main()
