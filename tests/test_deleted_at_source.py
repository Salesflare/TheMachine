"""Deleted at the source (the sources guide, "Deleted at the source"): every collector that learns a message was deleted or
revoked where it lives records it the same way. Its text goes from the event, its earlier readings, the evidence of the
to-dos built on it and kept run detail; a tombstone without content (source_deletions) keeps that it existed and when it
went, so the experience reader can say so. A canceled meeting is a change of status, not a deletion. Outlook and IMAP,
whose change lists never name a deleted message, find them in a bounded hourly check that needs proof, never absence
alone. Made-up data only."""
import datetime as dt
import json
import pathlib
import sqlite3
import subprocess
import tempfile
import time
import unittest
from unittest import mock

import experience_fixtures as fx
import test_event_versions as tev
import test_experience as tx
import test_imap as ti
import test_ms_graph as tg
from connectors import granola, teams
from machine import steps_apart
from machine.runs import experience as experience_store
from machine.store import event_versions
from machine.export import experience_inspector as experience
from machine.sources.signal_chats import signal_event
from machine.sources.telegram import telegram_event
from machine.sources.whatsapp import whatsapp_event
import machine.sources.gmail as gmail_source
import machine.app.sync as slack_sync
import machine.main as machine_main
from machine.sources.reading import SourceError
import timeutil

CANARY = tev.CANARY
HOME = {'id': 'home'}
PERSON = '11111111-1111-4111-8111-111111111111'


def mail(source, text=CANARY + ' The offer ends Friday.'):
    return {'account_id': 'home', 'source_id': source, 'kind': 'gmail.message', 'occurred_at': tev.START, 'title': 'Offer ' + CANARY,
            'body': text, 'deleted': False, 'metadata': {'from': 'Robin <robin@client.example>', 'thread_id': 'thread-01',
                                                         'message-id': f'<{source}@client.example>'}}


def slack(ts):
    return {'account_id': 'home', 'source_id': 'C0001:' + ts, 'kind': 'slack.message', 'occurred_at': tev.START, 'title': '#sales',
            'body': CANARY, 'deleted': False, 'metadata': {'channel_id': 'C0001', 'message_ts': ts}}


def teams_raw(**more):
    return {'id': '1700000000001', 'messageType': 'message', 'createdDateTime': '2026-11-02T08:00:00Z', 'body': {'contentType': 'text', 'content': CANARY},
            'from': {'user': {'id': 'u-sam', 'displayName': 'Sam Doe'}}, **more}


TEAMS_CHAT = {'id': 'chat-01', 'kind': 'oneOnOne', 'name': 'Sam Doe', 'url': None, 'join_url': None}


def whatsapp_raw(**more):
    return {'ChatJID': '32470000001@s.whatsapp.net', 'MsgID': 'MSG0001', 'FromMe': False, 'Timestamp': tev.START, 'Text': CANARY,
            'ChatName': 'Sam Doe', **more}


def telegram_raw(**more):
    return {'chat_id': '7', 'msg_id': 4, 'from_me': 0, 'text': CANARY, 'occurred_at': tev.START, 'chat_name': 'Sam Doe', **more}


def signal_raw(**more):
    return {'chat_id': PERSON, 'author': PERSON, 'sent_at': 1700000000000, 'from_me': 0, 'text': CANARY, 'occurred_at': tev.START, **more}


class Shapes(tev.Base):
    def gone(self, source):
        with self.store.connect() as db:
            row = db.execute('SELECT d.* FROM source_deletions d JOIN events e ON e.id=d.event_id WHERE e.source_id=?', (source,)).fetchone()
        return dict(row) if row else None

    def stored(self, source):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM events WHERE source_id=?', (source,)).fetchone())

    def everything(self):
        """Every row of the tables that hold message text, as text."""
        with self.store.connect() as db:
            return json.dumps([[list(map(str, r)) for r in db.execute(f'SELECT * FROM {t}')] for t in ('events', 'event_versions', 'source_deletions')])

    def test_every_source_keeps_a_tombstone_without_its_text(self):
        notes = {'account_id': 'home', 'source_id': granola.source_id('notes', 'note-01'), 'kind': 'granola.notes', 'occurred_at': tev.START,
                 'title': 'Pilot call', 'body': CANARY, 'metadata': {}, 'deleted': False}
        cases = [  # (source, what was read, what it said when it went, kind)
            ('gmail', mail('msg-0001'), lambda: self.store.tombstone('home', 'msg-0001'), 'deleted'),
            ('slack', slack('1700000000.000100'), lambda: self.store.tombstone('home', 'C0001:1700000000.000100'), 'deleted'),
            ('granola', notes, lambda: granola.gone(HOME, 'note-01', timeutil.clock())[0], 'deleted'),
            ('teams', teams.message_event(HOME, TEAMS_CHAT, teams_raw(), {}, 'u-me'),
             lambda: teams.message_event(HOME, TEAMS_CHAT, teams_raw(deletedDateTime='2026-11-02T09:00:00Z'), {}, 'u-me'), 'deleted'),
            ('teams, no longer saying who wrote it', teams.message_event(HOME, TEAMS_CHAT, teams_raw(id='1700000000002'), {}, 'u-me'),
             lambda: teams.message_event(HOME, TEAMS_CHAT, teams_raw(id='1700000000002', deletedDateTime='2026-11-02T09:00:00Z', **{'from': None}), {}, 'u-me'), 'deleted'),
            ('whatsapp', whatsapp_event(HOME, whatsapp_raw()), lambda: whatsapp_event(HOME, whatsapp_raw(Revoked=True)), 'revoked'),
            ('telegram', telegram_event(HOME, telegram_raw()), lambda: telegram_event(HOME, telegram_raw(deleted=True)), 'revoked'),
            ('signal', signal_event(HOME, signal_raw()), lambda: signal_event(HOME, signal_raw(deleted=True)), 'revoked'),
        ]
        for name, first, went, how in cases:
            with self.subTest(name):
                self.commit({**first, 'body': first['body'] + ' v1'}, first)  # two readings, so an earlier one is kept too
                self.assertIsNone(self.gone(first['source_id']))
                self.commit(went())
                row, tomb = self.stored(first['source_id']), self.gone(first['source_id'])
                self.assertEqual((row['deleted'], row['body']), (1, ''))
                self.assertEqual({k: tomb[k] for k in ('account_id', 'source_id', 'kind', 'occurred_at', 'deletion_kind')},
                                 {'account_id': 'home', 'source_id': first['source_id'], 'kind': first['kind'], 'occurred_at': row['occurred_at'],
                                  'deletion_kind': how})
                self.assertEqual(tomb['deleted_at'], timeutil.now())  # when it was learned here, not when the row was last touched
                self.assertEqual(set(tomb), {'event_id', 'account_id', 'source_id', 'kind', 'occurred_at', 'deleted_at', 'deletion_kind'})
                self.assertNotIn(CANARY, self.everything())  # deletion wins over keeping: the earlier readings went too
                self.pin.move(hours=1)
                self.commit(went())  # told again: the first time stays
                self.assertEqual(self.gone(first['source_id'])['deleted_at'], tomb['deleted_at'])

    def test_what_the_details_said_goes_too(self):
        first = slack('1700000000.000200')
        first['metadata'].update({k: [{'title': CANARY, 'name': CANARY}] for k in event_versions.WORDS})
        self.commit(first)
        self.assertIn(CANARY, self.everything())
        self.commit(self.store.tombstone('home', first['source_id']))
        self.assertNotIn(CANARY, self.everything())
        self.assertEqual(json.loads(self.stored(first['source_id'])['metadata'])['message_ts'], '1700000000.000200')

    def test_teams_reads_a_deletion_without_its_writer_but_no_notice_or_bot(self):
        gone = {'deletedDateTime': '2026-11-02T09:00:00Z'}
        self.assertTrue(teams.to_read(teams_raw(**gone, **{'from': None})))
        self.assertFalse(teams.to_read(teams_raw(**{'from': None})))
        self.assertFalse(teams.to_read(teams_raw(**gone, **{'from': {'application': {'id': 'a-bot'}}})))
        self.assertFalse(teams.to_read({**teams_raw(**gone, **{'from': None}), 'messageType': 'systemEventMessage'}))

    def test_a_canceled_meeting_is_a_change_of_status_and_a_meeting_gone_from_a_full_window_is_deleted(self):
        def meeting(source):
            return {'account_id': 'home', 'source_id': source, 'kind': 'calendar.event', 'occurred_at': tev.START, 'title': 'Pilot review',
                    'body': CANARY, 'deleted': False, 'metadata': {'status': 'confirmed', 'end_at': '2026-11-02T10:00:00+00:00'}}
        self.commit(meeting('ev-cancel'), meeting('ev-absent'))
        canceled = self.store.tombstone('home', 'ev-cancel')
        canceled['metadata']['status'] = 'cancelled'  # as machine/sources/calendar.py makes it
        absent = self.store.tombstone('home', 'ev-absent')
        absent['metadata']['removal_reason'] = 'absent_from_complete_window'
        self.commit(canceled, absent)
        row = self.stored('ev-cancel')
        self.assertEqual((row['title'], json.loads(row['metadata'])['status'], row['body']), ('Pilot review', 'cancelled', ''))
        self.assertIsNone(self.gone('ev-cancel'))
        self.assertEqual(self.gone('ev-absent')['deletion_kind'], 'deleted')

    def test_a_chat_row_with_nothing_to_read_is_not_a_deletion(self):
        self.commit(whatsapp_event(HOME, whatsapp_raw(Text='', DisplayText='(message)')))
        self.assertEqual(self.stored(whatsapp_event(HOME, whatsapp_raw())['source_id'])['deleted'], 1)
        self.assertEqual(self.everything().count('source_deletions'), 0)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM source_deletions').fetchone()[0], 0)

    def test_revoked_before_it_was_read_keeps_only_that_it_existed(self):
        event = whatsapp_event(HOME, whatsapp_raw(Revoked=True))
        self.commit(event)
        self.assertEqual(self.gone(event['source_id'])['deletion_kind'], 'revoked')
        self.commit(*granola.gone(HOME, 'never-kept', timeutil.clock()))  # a note deleted before it was read: nothing to keep of it
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM source_deletions').fetchone()[0], 1)

    def test_what_was_learned_stays_without_the_words_it_quoted(self):
        """D4: a role, an organization and a trip learned from a message stay; the line each quoted goes, a booking
        mail's text waiting for the model is not read any more, and the message's title goes with its body."""
        from machine.knowledge import trip_notes
        self.commit(mail('msg-0003'), mail('msg-0004'))
        gone, kept = self.event_id('msg-0003'), self.event_id('msg-0004')
        with self.store.connect() as db:
            trip_notes.ensure(db)
            for who, event in (('email:robin@client.example', gone), ('email:sam@client.example', kept)):
                db.execute("INSERT INTO person_roles(identifier,role,source,created_at,event_id,quote) VALUES(?,'Head of Sales','review',?,?,?)",
                           (who, tev.START, event, 'Robin, ' + CANARY))
                db.execute("INSERT INTO person_orgs(identifier,org,source,event_id,quote,created_at) VALUES(?,'Client Inc','review',?,?,?)",
                           (who, event, 'At Client Inc, ' + CANARY, tev.START))
                db.execute('INSERT INTO trip_pending(event_id,account_id,occurred_at,text) VALUES(?,?,?,?)', (event, 'home', tev.START, CANARY))
        self.commit(self.store.tombstone('home', 'msg-0003'))
        with self.store.connect() as db:
            roles = {r[0]: tuple(r)[1:] for r in db.execute('SELECT event_id,role,quote FROM person_roles')}
            orgs = {r[0]: tuple(r)[1:] for r in db.execute('SELECT event_id,org,quote FROM person_orgs')}
            trips = {r[0]: tuple(r)[1:] for r in db.execute('SELECT event_id,text,done_at IS NOT NULL FROM trip_pending')}
        self.assertEqual(roles[gone], ('Head of Sales', None))
        self.assertEqual(orgs[gone], ('Client Inc', None))
        self.assertEqual(trips[gone], (None, 1))
        self.assertEqual((roles[kept][1], orgs[kept][1], trips[kept]), ('Robin, ' + CANARY, 'At Client Inc, ' + CANARY, (CANARY, 0)))
        self.assertEqual((self.stored('msg-0003')['title'], self.stored('msg-0003')['body']), ('', ''))
        self.assertEqual(self.stored('msg-0004')['title'], 'Offer ' + CANARY)

    def test_a_note_from_older_mail_and_a_replaced_value_keep_no_quote(self):
        """A note read from the owner's older mail (its edit kept too) and the old value of a role it replaced keep
        no words of a message deleted at the source; a message that stays keeps its own."""
        from machine import change_log
        from machine.graph import core as graph
        from machine.store import facts
        self.commit(mail('msg-0003'), mail('msg-0004'))
        gone, kept = self.event_id('msg-0003'), self.event_id('msg-0004')
        robin = 'email:robin@client.example'
        with self.store.connect() as db:
            noted = {e: facts.history_fact(db, f'Prefers calls on {d}', False, True, e, '2026-03-0' + d[-1], 'Call me, ' + CANARY, 'work')
                     for e, d in ((gone, 'Monday 1'), (kept, 'Tuesday 2'))}
            change_log.change(db, 'facts', (noted[gone],), {'text': 'Prefers calls'}, tev.START, 'owner')
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,'person','Robin Example',1,?,1,?)",
                       (robin, tev.START, json.dumps({'identifiers': [robin]})))
            db.executemany('INSERT INTO graph_events(node_id,event_id,at,direct) VALUES(?,?,?,1)', [(robin, gone, tev.START), (robin, kept, tev.START)])
            graph.set_role(db, robin, 'Sales lead', 'review', tev.START, gone, CANARY + ' The offer ends Friday')
            graph.set_role(db, robin, 'Head of Sales', 'review', tev.START, kept, 'The offer ends Friday')
        self.commit(self.store.tombstone('home', 'msg-0003'))
        with self.store.connect() as db:
            quotes = {r[0]: r[1] for r in db.execute('SELECT id,quote FROM facts')}
            olds = {r[0]: json.loads(r[1]) for r in db.execute('SELECT tbl,old_row FROM changes')}
        self.assertEqual((quotes[noted[gone]], quotes[noted[kept]]), (None, 'Call me, ' + CANARY))
        self.assertEqual((olds['facts']['quote'], olds['facts']['text']), (None, 'Prefers calls on Monday 1'))
        self.assertEqual((olds['person_roles']['quote'], olds['person_roles']['role']), (None, 'Sales lead'))

    def test_the_tombstone_goes_with_its_message(self):
        self.commit(mail('msg-0002'))
        self.commit(self.store.tombstone('home', 'msg-0002'))
        with self.store.connect() as db:
            db.execute("DELETE FROM events WHERE source_id='msg-0002'")
            self.assertEqual(db.execute('SELECT COUNT(*) FROM source_deletions').fetchone()[0], 0)


class FakeSlack:
    """A channel as Slack's history and replies give it: what it has now, never what went."""

    def __init__(self):
        self.said, self.calls, self.page = {}, [], 100

    def profile(self):
        pass

    def say(self, ts, text, thread=None, **more):
        self.said[ts] = {'ts': ts, 'text': text, 'user': 'U2', **({'thread_ts': thread} if thread else {}), **more}

    def get(self, method, params):
        self.calls.append((method, dict(params)))
        if method == 'users.conversations':
            return {'channels': [{'id': 'C0001', 'name': 'sales'}]}
        if method == 'conversations.info':
            return {'channel': {'last_read': f'{time.time():.6f}'}}
        if method == 'users.info':
            return {'user': {'name': 'sam'}}
        rows = sorted(self.said.values(), key=lambda m: float(m['ts']))
        if method == 'conversations.replies':
            rows = [m for m in rows if params['ts'] in (m['ts'], m.get('thread_ts'))]
            if not rows:
                raise SourceError('slack_thread_not_found:conversations.replies')
        else:
            rows = [m for m in reversed(rows) if m.get('thread_ts', m['ts']) == m['ts']]
        rows = [m for m in rows if m['ts'] == params.get('ts') or float(params.get('oldest') or 0) <= float(m['ts']) <= float(params.get('latest') or 9e9)]
        at, size = int(params.get('cursor') or 0), min(self.page, int(params.get('limit') or 100))
        return {'messages': [dict(m) for m in rows[at:at + size]], **({'response_metadata': {'next_cursor': str(at + size)}} if len(rows) > at + size else {})}


class SlackSaysItInFourWays(unittest.TestCase):
    """However Slack reports a deletion, the message ends the same."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.account = {'id': 'home', 'user_id': 'U1', 'service': 'slack', 'boundary': 'work:Example', 'email': 'me@example.com', 'slack_host': 'example.slack.com'}
        self.store = machine_main.Store(pathlib.Path(temp.name) / 'events.sqlite')
        self.slack, start = FakeSlack(), time.time()
        self.ts = lambda minutes: f'{start - minutes * 60:.6f}'
        self.start = start

    def read(self, full=True):
        """A round of reads, the daily one over the whole week when full."""
        state = self.store.checkpoint('home')
        if state and state.get('channels'):
            for channel in state['channels']:
                channel.update(due=0, **({'next_full': 0} if full else {}))
            self.store.commit_page('home', state, [], record_sync=False)
        rest = 3  # a round after it ended too: what seemed gone is asked for then
        for _ in range(60):
            rest -= not slack_sync.sync_slack(self.store, {}, self.account, self.slack)['more']
            if not rest:
                return
        self.fail('the read did not end')

    def everywhere(self):
        """The tables with its words. The index's own pages hold a removed word until SQLite merges them: what counts is that no search finds it."""
        with self.store.connect() as db:
            tables = [r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND sql NOT LIKE 'CREATE VIRTUAL%'")]
            return [t for t in tables if CANARY in json.dumps([list(map(str, r)) for r in db.execute(f'SELECT * FROM "{t}"')]) and (
                t != 'event_search_data' or db.execute('SELECT 1 FROM event_search WHERE event_search MATCH ?', (CANARY,)).fetchone())]

    def row(self, ts):
        with self.store.connect() as db:
            return dict(db.execute('SELECT e.*,d.deletion_kind,(SELECT count(*) FROM event_vectors v WHERE v.event_id=e.id) vectors FROM events e '
                                   'LEFT JOIN source_deletions d ON d.event_id=e.id WHERE e.source_id=?', ('C0001:' + ts,)).fetchone())

    def kept(self, *stamps):
        """Read twice, edited in between, so an earlier reading holds the words too, and each has its meaning."""
        self.read()
        for ts in stamps:
            self.slack.said[ts]['text'] += ' Edited.'
        self.read()
        with self.store.connect() as db:
            for ts in stamps:
                db.execute("INSERT INTO event_vectors(event_id,version,model,dims,vector) SELECT id,version,'m',1,x'00' FROM events WHERE source_id=?", ('C0001:' + ts,))
            self.assertEqual(db.execute("SELECT count(*) FROM event_versions WHERE state='kept'").fetchone()[0], len(stamps))
        self.assertIn('event_versions', self.everywhere())

    def went(self, ts):
        row = self.row(ts)
        self.assertEqual((row['deleted'], row['title'], row['body'], row['deletion_kind'], row['vectors']), (1, '', '', 'deleted', 0))
        self.assertEqual(self.everywhere(), [])

    def test_a_tombstone_where_its_thread_stays(self):
        ts = self.ts(50)
        self.slack.say(ts, CANARY, ts, reply_count=1, latest_reply=self.ts(40), files=[{'name': CANARY + '.pdf'}])
        self.slack.say(self.ts(40), 'Noted.', ts)
        self.kept(ts)
        self.slack.said[ts] = {'ts': ts, 'thread_ts': ts, 'subtype': 'tombstone', 'user': 'USLACKBOT', 'text': 'This message was deleted.', 'hidden': True,
                               'reply_count': 1, 'latest_reply': self.ts(40)}
        self.read()
        self.went(ts)
        self.assertEqual(self.row(self.ts(40))['body'], 'Noted.')

    def test_a_change_into_a_tombstone_and_a_deletion_by_name(self):
        for at, said in ((50, lambda ts: {'subtype': 'message_changed', 'ts': self.ts(1), 'message': {'ts': ts, 'subtype': 'tombstone', 'text': 'This message was deleted.'}}),
                         (45, lambda ts: {'subtype': 'message_deleted', 'ts': self.ts(1), 'deleted_ts': ts})):
            with self.subTest(at):
                ts = self.ts(at)
                self.slack.say(ts, CANARY)
                self.read()
                self.slack.said = {self.ts(1): said(ts)}
                self.read()
                self.went(ts)

    def test_gone_from_the_history(self):
        first, ts = self.ts(60), self.ts(50)
        self.slack.say(first, 'Good morning.')
        self.slack.say(ts, CANARY)
        self.slack.say(self.ts(30), 'See you at noon.')
        self.kept(ts)
        del self.slack.said[ts]
        self.read()
        self.went(ts)
        self.assertEqual([self.row(t)['deleted'] for t in (first, self.ts(30))], [0, 0])
        asked = [p for m, p in self.slack.calls if m == 'conversations.replies']
        self.assertEqual([p['ts'] for p in asked], [ts])  # that one alone, once

    def test_a_reply_and_a_whole_thread_gone(self):
        root, reply = self.ts(50), self.ts(40)
        self.slack.say(root, 'Who can go?', root, reply_count=2, latest_reply=self.ts(35))
        self.slack.say(reply, CANARY, root)
        self.slack.say(self.ts(35), 'I can.', root)
        self.kept(reply)
        del self.slack.said[reply]
        self.slack.said[root].update(reply_count=1)
        self.read()
        self.went(reply)
        self.assertEqual([self.row(t)['deleted'] for t in (root, self.ts(35))], [0, 0])
        self.slack.said = {}
        self.read()
        self.read()
        self.assertEqual([self.row(t)['deleted'] for t in (root, self.ts(35))], [1, 1])

    def test_absence_alone_proves_nothing(self):
        ts = self.ts(50)
        self.slack.say(ts, CANARY)
        self.read()
        real = self.slack.get
        # left out of the page, still there when asked for; and Slack's trouble on that question
        for answer in (lambda m, p: {'messages': []} if m == 'conversations.history' else real(m, p),
                       lambda m, p: {'messages': []} if m == 'conversations.history' else (_ for _ in ()).throw(SourceError('slack_not_in_channel:' + m))):
            with mock.patch.object(self.slack, 'get', answer):
                self.read()
            self.assertEqual((self.row(ts)['deleted'], self.row(ts)['body']), (0, CANARY))

    def test_a_page_says_nothing_about_what_is_beyond_it(self):
        self.slack.page = 2
        for n in range(7):
            self.slack.say(self.ts(60 - n), f'Line {n}')
        self.read()
        self.read()
        self.assertFalse([p for m, p in self.slack.calls if m == 'conversations.replies'])
        del self.slack.said[self.ts(60)]  # the oldest, on the last page
        del self.slack.said[self.ts(57)]
        self.read()
        self.assertEqual([self.row(self.ts(60 - n))['deleted'] for n in range(7)], [1, 0, 0, 1, 0, 0, 0])

    def test_one_kept_as_an_edit_before_goes_once(self):
        ts = self.ts(50)
        self.slack.say(ts, CANARY, ts)
        self.kept(ts)
        with mock.patch('machine.sources.slack.slack_deleted', return_value=None):  # as it was read before 2026-12-28
            self.slack.said[ts] = {'ts': ts, 'thread_ts': ts, 'subtype': 'tombstone', 'user': 'USLACKBOT', 'text': 'This message was deleted.'}
            self.read()
        self.assertIn('event_versions', self.everywhere())
        self.slack.said = {}
        state = self.store.checkpoint('home')
        state.pop('deleted_cleared')
        self.store.commit_page('home', state, [], record_sync=False)
        with mock.patch.object(slack_sync, 'slack_note_absent'):
            self.read()
        self.went(ts)


class TextGoesEverywhere(tx.Case):
    """A deleted message's text leaves the event, its earlier readings, the evidence of the to-do built on it and the
    run detail kept about it; the to-do itself stays."""

    def test_deleted_at_the_source_reaches_every_copy(self):
        def build(w):
            first, = w.arrive(fx.mail('m1', fx.START, CANARY + ' first wording', **{'message-id': '<offer-0001@client.example>'}))
            w.tick()
            w.arrive(fx.mail('m1', fx.START, CANARY + ' The offer ends Friday.', **{'message-id': '<offer-0001@client.example>'}))
            sid = w.todo('offer', 'Offer ends Friday', 'Robin wrote about an offer.', [first])
            w.sql("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES('run-1',?,'session-1','done',?)",
                  sid, timeutil.now())
            w.sql("INSERT INTO preparation_calls(job_id,call_id,tool,params,result,started_at) VALUES('run-1','c1','read_thread',?,?,?)",
                  json.dumps({'id': '<offer-0001@client.example>'}), CANARY + ' The offer ends Friday.', timeutil.now())
            w.tick()
            with w.store.connect() as db:
                self.assertTrue(db.execute('SELECT COUNT(*) FROM proposal_evidence WHERE event_id=?', (first,)).fetchone()[0])
            w.store.commit_page('own', {}, [w.store.tombstone('own', 'm1')])
            return sid
        world, todo = self.case(build)
        with world.store.connect() as db:
            for table in ('events', 'event_versions', 'proposal_evidence', 'proposal_revisions', 'preparation_calls'):
                rows = json.dumps([list(map(str, r)) for r in db.execute(f'SELECT * FROM {table}')])
                self.assertNotIn(CANARY, rows, table)
            self.assertEqual(db.execute('SELECT COUNT(*) FROM suggestions WHERE id=?', (todo,)).fetchone()[0], 1)
        found = tx.read(world, todo)
        item, = found['steps']['seen']
        self.assertEqual(item['deleted_at_source']['kind'], 'deleted')
        self.assertIn('Deleted at its source (deleted, ', ' '.join(g['why'] for g in found['gaps']))
        self.assertNotIn(CANARY, json.dumps(found))


class QuotingGoesAfterTheCommit(tx.Case):
    """The tool calls that quote a message deleted at its source go after the page that deleted it commits, matched on a
    read that holds no write lock (experience.forget_quoting): on a large history that match took over a minute, and
    every other writer timed out behind it."""

    BODY = CANARY + ' The offer ends Friday and the pilot starts on the first of next month for the whole team.'

    def build(self, w):
        first, = w.arrive(fx.mail('m1', fx.START, self.BODY, **{'message-id': '<offer-0001@client.example>'}))
        w.tick()
        sid = w.todo('offer', 'Offer ends Friday', 'Robin wrote about an offer.', [first])
        w.sql("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES('run-1',?,'session-1','done',?)",
              sid, timeutil.now())
        calls = (('session-1', 'c1', 'nothing about it'),  # tied: the run of the to-do made from it
                 ('other-1', 'c2', json.dumps({'id': '<offer-0001@client.example>'})),  # names it
                 ('other-2', 'c3', 'Pasted: ' + self.BODY),  # carries its words
                 ('other-3', 'c4', 'An unrelated page about the weather.'))  # stays
        for job, call, result in calls:
            w.sql("INSERT INTO preparation_calls(job_id,call_id,tool,params,result,started_at) VALUES(?,?,'read',?,?,?)",
                  job, call, '{}', result, timeutil.now())
        w.tick()
        return sid

    def test_the_calls_that_go_are_the_ones_it_found_before(self):
        world, _ = self.case(self.build)
        with world.store.connect() as db:  # what forget_messages found in the deleting transaction, before this change
            event_id, = [r[0] for r in db.execute("SELECT id FROM events WHERE source_id='m1'")]
            found = experience_store.messages(db, [event_id])
            before = experience_store.quoting(db, found, experience_store.ties(db, found))['calls']
            names = dict(db.execute('SELECT rowid,call_id FROM preparation_calls').fetchall())
        self.assertEqual(sorted(names[r] for r in before), ['c1', 'c2', 'c3'])
        world.store.commit_page('own', {}, [world.store.tombstone('own', 'm1')])
        self.assertEqual([r[0] for r in world.sql('SELECT call_id FROM preparation_calls')], ['c4'])

    def test_many_calls_are_matched_in_a_process_of_their_own_with_the_same_answer(self):
        """Python runs one calculation at a time in a process: one evening's emptied trash beside a month of tool calls held
        up every page for half a minute."""
        world, _ = self.case(self.build)
        with world.store.connect() as db:
            event_id, = [r[0] for r in db.execute("SELECT id FROM events WHERE source_id='m1'")]
            found = experience_store.messages(db, [event_id])
            tied = experience_store.ties(db, found)
            here = experience_store.quoting(db, found, tied)
        self.assertEqual(len(here['calls']), 3)
        self.assertEqual(steps_apart.quoting(world.store, found, tied), here)
        with mock.patch.object(experience_store, 'APART_ROWS', 4), mock.patch.object(experience_store, 'quoting') as matched_here:
            world.store.commit_page('own', {}, [world.store.tombstone('own', 'm1')])
        matched_here.assert_not_called()
        self.assertEqual([r[0] for r in world.sql('SELECT call_id FROM preparation_calls')], ['c4'])

    def test_where_no_process_can_run_they_go_all_the_same(self):
        killed = mock.Mock(returncode=-9)
        killed.communicate.return_value = (b'', b'')
        for name, broken in (('busy', mock.patch.object(steps_apart, 'run', side_effect=steps_apart.Busy('step', 0))),
                             ('stopped', mock.patch.object(subprocess, 'Popen', return_value=killed)),
                             ('refused', mock.patch.object(subprocess, 'Popen', side_effect=PermissionError('sandbox')))):
            with self.subTest(name):
                world, _ = self.case(self.build)
                tomb = world.store.tombstone('own', 'm1')
                with mock.patch.object(experience_store, 'APART_ROWS', 4), mock.patch.object(steps_apart, 'QUOTING_WAIT', 0), broken:
                    world.store.commit_page('own', {}, [tomb])
                self.assertEqual([r[0] for r in world.sql('SELECT call_id FROM preparation_calls')], ['c4'])

    def test_other_writers_go_on_while_the_calls_are_matched(self):
        world, _ = self.case(self.build)
        real, wrote = experience_store.quoting, []

        def quoting(db, found, tied):
            other = sqlite3.connect(world.path, timeout=0)  # waits for no one: a held write lock fails it at once
            try:
                other.execute('BEGIN IMMEDIATE')
                other.execute('ROLLBACK')
                wrote.append(True)
            finally:
                other.close()
            return real(db, found, tied)
        with mock.patch.object(experience_store, 'quoting', quoting):
            world.store.commit_page('own', {}, [world.store.tombstone('own', 'm1')])
        self.assertEqual(wrote, [True])
        self.assertEqual(world.sql("SELECT deleted FROM events WHERE source_id='m1'")[0][0], 1)
        self.assertEqual([r[0] for r in world.sql('SELECT call_id FROM preparation_calls')], ['c4'])

    def test_a_message_an_exclusion_takes_out_holds_up_no_writer_either(self):
        """A phone's page with a notification the owner's exclusion now takes out: its calls were matched under the write lock,
        for up to fourteen seconds (2026-12-24)."""
        for rows in (1000, 4):  # matched here, and in a process of its own
            with self.subTest(rows), mock.patch.object(experience_store, 'APART_ROWS', rows):
                world, _ = self.case(self.build)
                real, wrote = experience_store.forget_quoting, []

                def forget(connect, found, tied, **kwargs):
                    other = sqlite3.connect(world.path, timeout=0)
                    try:
                        wrote.append(other.execute("SELECT count(*) FROM events WHERE source_id='m1'").fetchone()[0])  # it went already
                        other.execute('BEGIN IMMEDIATE')
                        other.execute('ROLLBACK')
                    finally:
                        other.close()
                    return real(connect, found, tied, **kwargs)
                with mock.patch.object(experience_store, 'forget_quoting', forget), \
                        mock.patch.object(experience_store, 'forget_messages', side_effect=AssertionError('under the write lock')):
                    world.store.commit_page('own', {}, [], excluded_source_ids=['m1'])
                self.assertEqual(wrote, [0])
                self.assertEqual([r[0] for r in world.sql('SELECT call_id FROM preparation_calls')], ['c4'])

    def test_the_rows_go_in_small_writes(self):
        world, _ = self.case(self.build)
        with world.store.connect() as db:
            event_id, = [r[0] for r in db.execute("SELECT id FROM events WHERE source_id='m1'")]
            found = experience_store.messages(db, [event_id])
            tied = experience_store.ties(db, found)
        opened = []

        def connect(real=world.store.connect):
            opened.append(True)
            return real()
        self.assertEqual(experience_store.forget_quoting(connect, found, tied, batch=1), {'calls': 3, 'evidence': 0})
        self.assertEqual(len(opened), 1 + 3)  # one read, then one write per row
        self.assertEqual(experience_store.forget_quoting(connect, found, tied), {'calls': 0, 'evidence': 0})  # a second run: nothing left


class Inspector(tx.Case):
    def test_read_as_of_before_the_deletion_it_was_there_and_its_text_is_not(self):
        world, todo = self.case(fx.deleted_at_source)
        found = tx.read(world, todo, world.as_of)
        item, = found['steps']['seen']
        self.assertEqual(item['kind'], 'gmail.message')
        self.assertNotIn('text', item)
        self.assertNotIn('REMOVED', json.dumps(found))
        self.assertIn('Deleted at its source later', ' '.join(g['why'] for g in found['gaps']))

    def test_a_canceled_meeting_reads_as_canceled_not_unknown(self):
        def build(w):
            first, = w.arrive({'account_id': 'own', 'source_id': 'ev-1', 'kind': 'calendar.event', 'occurred_at': fx.START, 'title': 'Pilot review',
                               'body': 'Agenda', 'deleted': False, 'metadata': {'status': 'confirmed', 'end_at': fx.START}})
            sid = w.todo('review', 'Prepare the pilot review', 'A meeting.', [first])
            w.tick()
            canceled = w.store.tombstone('own', 'ev-1')
            canceled['metadata']['status'] = 'cancelled'
            w.store.commit_page('own', {}, [canceled])
            return sid
        world, todo = self.case(build)
        found = tx.read(world, todo)
        item, = found['steps']['seen']
        self.assertNotIn('deleted_at_source', item)
        self.assertIn('Canceled at its source', ' '.join(g['why'] for g in found['gaps']))


class Outlook(tg.Base):
    """Outlook's changes never name a deleted message: an hourly check finds the ones deleted for good."""

    def setUp(self):
        super().setUp()
        self.fake.folders['recoverableitemsdeletions'] = 'f-purged'
        listed = self.fake.answer

        def answer(verb, path, query, data):  # Recoverable Items is not among the mailbox's messages, as in Graph
            found = listed(verb, path, query, data)
            if verb == 'GET' and path == '/me/messages':
                found = {**found, 'value': [m for m in found['value'] if self.fake.messages[m['id']]['parentFolderId'] != 'f-purged']}
            return found
        self.fake.answer = answer
        recent = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=1)).strftime('%Y-%m-%dT%H:%M:%SZ')
        for mid in ('m1', 'm2', 'm3', 'm4'):
            self.fake.add(mid, tg.INBOX, recent, recent, tg.mime('Offer', 'Bo <bo@client.test>', 'alex@acme.test', CANARY, f'<{mid}@client.test>'),
                          internet_id=f'<{mid}@client.test>')
        gmail_source.sync_gmail(self.store, self.config, self.mail)  # the first look
        gmail_source.sync_gmail(self.store, self.config, self.mail)  # changes from here, and the first check

    def deleted(self):
        with self.store.connect() as db:
            return {r[0]: r[1] for r in db.execute('SELECT e.source_id,d.deletion_kind FROM events e JOIN source_deletions d ON d.event_id=e.id')}

    def check_now(self):
        with self.store.connect() as db:
            db.execute("UPDATE checkpoints SET state=json_set(state,'$.gone_checked_at','2000-01-01T00:00:00+00:00') WHERE account_id=?",
                       (self.mail['id'],))

    def test_deleted_for_good_is_deleted_here_moved_or_in_the_trash_is_not(self):
        del self.fake.messages['m1']  # deleted for good: reading it answers 404
        self.fake.messages['m2']['parentFolderId'] = 'f-trash'  # in Deleted Items: still the owner's
        self.fake.messages['m3']['parentFolderId'] = 'f-purged'  # in Recoverable Items: deleted for good
        self.fake.messages['m4']['parentFolderId'] = 'f-archive'  # moved to a folder of the owner's own
        gmail_source.sync_gmail(self.store, self.config, self.mail)
        self.assertEqual(self.deleted(), {}, 'checked at most once an hour')
        self.check_now()
        gmail_source.sync_gmail(self.store, self.config, self.mail)
        self.assertEqual(self.deleted(), {'m1': 'deleted', 'm3': 'deleted'})
        with self.store.connect() as db:
            self.assertNotIn(CANARY, json.dumps([list(map(str, r)) for r in db.execute("SELECT * FROM events WHERE source_id IN ('m1','m3')")]))
            self.assertEqual(db.execute("SELECT deleted FROM events WHERE source_id='m2'").fetchone()[0], 0)

    def test_a_check_that_fails_proves_nothing(self):
        del self.fake.messages['m1']
        self.fake.fail['GET /me/messages/m1'] = 503
        self.check_now()
        gmail_source.sync_gmail(self.store, self.config, self.mail)
        self.assertEqual(self.deleted(), {})


class Imap(ti.Base):
    """IMAP lists what is new, never what was expunged: an hourly check finds a message gone from its folder and from
    every other folder by its Message-ID."""

    def setUp(self):
        super().setUp()
        inbox = self.server.folders['INBOX']
        self.server.folders['Archive'] = ti.Folder(1700000002)
        self.uids = {}
        for name in ('gone', 'archived', 'kept'):
            self.uids[name] = inbox.add(ti.mime('Offer', 'Bo <bo@client.test>', ti.USER, CANARY, f'<{name}@client.test>', ti.when()), ti.when())
        machine_sources_gmail = gmail_source
        machine_sources_gmail.sync_gmail(self.store, self.config, self.account)  # the first look
        machine_sources_gmail.sync_gmail(self.store, self.config, self.account)  # changes from here, and the first check

    def deleted(self):
        with self.store.connect() as db:
            return {json.loads(r[1]).get('message-id'): r[2] for r in db.execute(
                'SELECT e.source_id,e.metadata,d.deletion_kind FROM events e JOIN source_deletions d ON d.event_id=e.id')}

    def check_now(self):
        with self.store.connect() as db:
            db.execute("UPDATE checkpoints SET state=json_set(state,'$.gone_checked_at','2000-01-01T00:00:00+00:00') WHERE account_id=?",
                       (self.account['id'],))

    def test_expunged_and_in_no_folder_is_deleted_moved_to_another_folder_is_not(self):
        inbox, archive = self.server.folders['INBOX'], self.server.folders['Archive']
        inbox.messages.pop(self.uids['gone'])
        moved = inbox.messages.pop(self.uids['archived'])
        archive.add(moved['mime'], moved['at'])
        self.check_now()
        gmail_source.sync_gmail(self.store, self.config, self.account)
        self.assertEqual(self.deleted(), {'<gone@client.test>': 'deleted'})
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM events WHERE deleted=0').fetchone()[0], 2)
            self.assertNotIn(CANARY, json.dumps([list(map(str, r)) for r in db.execute('SELECT * FROM events WHERE deleted=1')]))

    def test_a_renumbered_folder_proves_nothing(self):
        inbox = self.server.folders['INBOX']
        inbox.messages.pop(self.uids['gone'])
        inbox.validity += 1  # every UID read before means nothing now
        self.check_now()
        gmail_source.sync_gmail(self.store, self.config, self.account)
        self.assertEqual(self.deleted(), {})
