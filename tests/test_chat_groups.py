"""A chat group's own picture and members from its source (machine/sources/chat_groups.py): WhatsApp's participants as wacli's sync
keeps them, Telegram's photo and members through the mirror, Slack's channel members with the sign-in's own scopes.
Asked once a day per group in the sync, never for a one-to-one chat; the reply window's head shows the group's own
picture and Conversation info its members. Stand-in sources shaped like the real answers; no live calls. All people
and numbers are made up."""
import asyncio
import contextlib
import hashlib
import json
import os
import re
import shutil
import sqlite3
import tarfile
import tempfile
import types
import unittest
from pathlib import Path
from unittest.mock import patch

from machine.sources import chat_groups
from machine.export import chat_mirrors
from machine.sources import enrichment
from machine.graph import core as graph
from machine.backup import core as backup
from machine import forgotten_people
import machine.main as machine_main
from machine.export import moving
from machine.chat_stores import signal_store
import telegram_mirror as tm
from machine.chat_stores import telegram_store as ts
from machine.app import graph_actions
from machine.sources import whatsapp as wa_source
from machine.sources.slack import Slack
from machine.sources.telegram import Telegram
from machine.sources.whatsapp import WhatsApp
from machine.store import message_view
from machine.sources.reading import SourceError

NOW = '2026-12-09T10:00:00+00:00'
TOMORROW = '2026-12-10T10:30:00+00:00'
JPEG = b'\xff\xd8\xff\xe0' + b'GROUP-PICTURE' * 20
PHOTO_URL = re.compile(r'^api/person-photo\?p=[0-9a-f]{32}$')  # dashboard/todos-cards.js PHOTO_URL
GROUP = '120363000000000001@g.us'
OWNER_JID = '32470000001@s.whatsapp.net'
ACCOUNTS = [{'id': 'wa', 'service': 'whatsapp', 'store': '/nowhere', 'boundary': 'personal:me',
             'identity_sha256': hashlib.sha256(OWNER_JID.encode()).hexdigest()},
            {'id': 'tg', 'service': 'telegram', 'store': '/nowhere', 'boundary': 'personal:me', 'identity_sha256': ts.identity(4242)},
            {'id': 'sl', 'service': 'slack', 'user_id': 'U0OWNER001', 'team_id': 'T0TEAM0001', 'boundary': 'work:Acme'}]
# `wacli --read-only --json groups participants list --jid <group>`: the snapshot wacli's sync keeps
WACLI_PARTICIPANTS = {'success': True, 'error': None, 'data': [
    {'group_jid': GROUP, 'user_jid': OWNER_JID, 'role': 'admin', 'updated_at': '2026-12-08T09:00:00Z'},
    {'group_jid': GROUP, 'user_jid': '32470000002@s.whatsapp.net', 'role': 'member', 'updated_at': '2026-12-08T09:00:00Z'},
    {'group_jid': GROUP, 'user_jid': '32470000003@s.whatsapp.net', 'role': 'member', 'updated_at': '2026-12-08T09:00:00Z'},
    {'group_jid': GROUP, 'user_jid': '98765432101234@lid', 'role': 'member', 'updated_at': '2026-12-08T09:00:00Z'}]}


def ts_now():
    return __import__('datetime').datetime.fromisoformat(NOW)


def event(account, source_id, kind, when, title, body, **meta):
    return {'account_id': account, 'source_id': source_id, 'kind': kind, 'occurred_at': when, 'title': title, 'body': body,
            'metadata': meta, 'deleted': False}


class FakeWhatsApp(WhatsApp):
    def __init__(self, answer=WACLI_PARTICIPANTS):
        super().__init__({}, ACCOUNTS[0])
        self.answer, self.asked = answer, []

    def read(self, command):
        self.asked.append(command)
        return self.answer['data']


class FakeTelegram(Telegram):
    def __init__(self, answers):
        super().__init__({}, ACCOUNTS[1])
        self.answers, self.asked = answers, []

    def group(self, chat_id, keep_out=None):
        self.asked.append(chat_id)
        answer = self.answers.get(chat_id, {})
        if isinstance(answer, Exception):
            raise answer
        return answer


class FakeSlack(Slack):
    def __init__(self, pages):
        self.pages, self.asked, self.account = pages, [], ACCOUNTS[2]

    def get(self, method, params=None):
        self.asked.append((method, params['channel']))
        page = self.pages[params['channel']]
        if isinstance(page, Exception):
            raise page
        return page


class Groups(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = {'accounts': [dict(x) for x in ACCOUNTS], 'prepare_ahead': False, 'inbox': True}
        self.store.accounts = self.app.config['accounts']
        crew = dict(chat_id=GROUP, chat_name='Booth crew')
        self.store.commit_page('wa', {}, [
            event('wa', 'g1', 'whatsapp.message', '2026-12-08T09:01:00+00:00', 'Booth crew', 'Who brings the banner?', message_id='G1',
                  sender_display='Mira Stone', **{'from': 'Mira Stone'}, sender_id='32470000002@s.whatsapp.net', **crew),
            event('wa', 'g2', 'whatsapp.message', '2026-12-08T09:02:00+00:00', 'Booth crew', 'I can.', message_id='G2',
                  sender_display='Owen Hart', **{'from': 'Owen Hart'}, sender_id='32470000003@s.whatsapp.net', **crew),
            event('wa', 'g3', 'whatsapp.message', '2026-12-08T09:03:00+00:00', 'Booth crew', 'See you there.', message_id='G3',
                  sender_display='You', **{'from': 'You'}, from_me=True, **crew),
            event('wa', 'd1', 'whatsapp.message', '2026-12-08T09:04:00+00:00', 'Robin Vale', 'Dinner Friday?', message_id='D1',
                  sender_display='Robin Vale', chat_id='32470000009@s.whatsapp.net')])
        self.store.commit_page('tg', {}, [
            event('tg', 't1', 'telegram.message', '2026-12-08T10:00:00+00:00', 'Climbing club', 'Rope check at six', message_id=1,
                  chat_id='-1001234567', chat_kind='group', sender_id='71', **{'from': 'Ivy North'}),
            event('tg', 't2', 'telegram.message', '2026-12-08T10:05:00+00:00', 'Sam Whitlock', 'Coffee?', message_id=2,
                  chat_id='77', chat_kind='dm', sender_id='77', **{'from': 'Sam Whitlock'})])
        self.store.commit_page('sl', {}, [
            event('sl', 's1', 'slack.message', '2026-12-08T11:00:00+00:00', '#launch', 'Ship it Thursday', channel_id='C0LAUNCH01',
                  user_id='U0ALICE001', message_ts='1765000000.000100'),
            event('sl', 's2', 'slack.message', '2026-12-08T11:05:00+00:00', 'DM', 'Lunch?', channel_id='D0DIRECT01',
                  user_id='U0ALICE001', message_ts='1765000000.000200')])
        with self.store.connect() as db:
            self.ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
            graph.ensure(db)
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('p:mira','person','Mira Stone',1,1,?)",
                       (json.dumps({'role': 'Designer', 'identifiers': ['wa:32470000002']}),))
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('p:alice','person','Alice Brook',1,1,?)",
                       (json.dumps({'identifiers': ['slack:U0ALICE001']}),))
            db.execute("INSERT INTO identity_names(identifier,name,checked_at) VALUES('slack:U0BOB00001','Bob Reyes',?)", (NOW,))

    def row(self, account, chat):
        with self.store.connect() as db:
            found = db.execute('SELECT * FROM chat_groups WHERE account_id=? AND chat_id=?', (account, chat)).fetchone()
            return dict(found) if found else None

    def members(self, account, chat):
        with self.store.connect() as db:
            return chat_groups.members(db, account, chat, owner=chat_groups.owner_check(self.app.config, db))

    def info(self, source_id):
        return self.app.action('message_info', {'event': self.ids[source_id]}, owner_dashboard=True)

    def window(self, source_id):
        return self.app.action('message_reply', {'event': self.ids[source_id]}, owner_dashboard=True)

    # ------------------------------------------------------------------------------------------ WhatsApp

    def test_whatsapp_keeps_each_groups_participants_never_the_owner_and_never_a_one_to_one_chat(self):
        source = FakeWhatsApp()
        self.assertEqual(chat_groups.refresh_whatsapp(self.store, self.app.config, ACCOUNTS[0], source, NOW), 1)
        self.assertEqual(source.asked, [['groups', 'participants', 'list', '--jid', GROUP]])  # the group only, not Robin's chat
        self.assertIsNone(self.row('wa', '32470000009@s.whatsapp.net'))
        kept = self.members('wa', GROUP)
        self.assertEqual([(m['name'], m.get('node')) for m in kept],
                         [('Mira Stone', 'p:mira'), ('Owen Hart', None)])  # named by their messages; the owner and an unnamed lid left out
        self.assertIsNone(self.row('wa', GROUP)['photo_key'])  # the participant read doesn't ask for pictures

    def test_whatsapp_reads_only_the_participant_list_and_wacli_without_a_snapshot_is_none(self):
        source = WhatsApp({}, ACCOUNTS[0])
        with self.assertRaises(SourceError):
            source.read(['groups', 'participants', 'add', '--jid', GROUP, '--user', '32470000004'])
        with self.assertRaises(SourceError):
            source.read(['groups', 'info', '--jid', GROUP])
        done = types.SimpleNamespace(returncode=0, stdout=json.dumps(WACLI_PARTICIPANTS))
        with patch.object(wa_source.subprocess, 'run', return_value=done) as run:
            self.assertEqual(len(source.read(['groups', 'participants', 'list', '--jid', GROUP])), 4)
        self.assertIn('--read-only', run.call_args[0][0])
        empty = types.SimpleNamespace(returncode=0, stdout=json.dumps({'success': True, 'data': None, 'error': None}))
        with patch.object(wa_source.subprocess, 'run', return_value=empty):
            self.assertEqual(source.read(['groups', 'participants', 'list', '--jid', GROUP]), [])

    def test_once_a_day_per_group(self):
        source = FakeWhatsApp()
        chat_groups.refresh_whatsapp(self.store, self.app.config, ACCOUNTS[0], source, NOW)
        chat_groups.refresh_whatsapp(self.store, self.app.config, ACCOUNTS[0], source, '2026-12-09T18:00:00+00:00')
        self.assertEqual(len(source.asked), 1)  # the same day: not asked again
        chat_groups.refresh_whatsapp(self.store, self.app.config, ACCOUNTS[0], source, TOMORROW)
        self.assertEqual(len(source.asked), 2)
        # an empty answer waits its day as well, keeping what was kept
        nothing = FakeWhatsApp({'data': []})
        chat_groups.refresh_whatsapp(self.store, self.app.config, ACCOUNTS[0], nothing, '2026-12-11T11:00:00+00:00')
        self.assertEqual(len(self.members('wa', GROUP)), 2)
        chat_groups.refresh_whatsapp(self.store, self.app.config, ACCOUNTS[0], nothing, '2026-12-11T12:00:00+00:00')
        self.assertEqual(len(nothing.asked), 1)
        # and the sync's own pass runs at most every few minutes, never failing the sync
        with patch.object(chat_groups, 'refresh_whatsapp', side_effect=RuntimeError('boom')) as step:
            chat_groups._passes.clear()
            self.assertEqual(chat_groups.refresh('whatsapp', self.store, self.app.config, ACCOUNTS[0], source, NOW), 0)
            chat_groups.refresh('whatsapp', self.store, self.app.config, ACCOUNTS[0], source, NOW)
        self.assertEqual(step.call_count, 1)

    # ------------------------------------------------------------------------------------------ Telegram

    def test_telegram_takes_the_mirrors_photo_and_members_on_a_later_pass(self):
        source = FakeTelegram({'-1001234567': {'pending': True}})
        self.assertEqual(chat_groups.refresh_telegram(self.store, self.app.config, ACCOUNTS[1], source, NOW), 0)
        self.assertEqual(source.asked, ['-1001234567'])  # the group only, never Sam's private chat
        self.assertIsNone(self.row('tg', '-1001234567'))  # still waiting: asked again next pass
        source.answers['-1001234567'] = {'photo': (JPEG, 'image/jpeg'), 'members': [
            {'id': '71', 'name': 'Ivy North', 'username': 'ivynorth'}, {'id': '4242', 'name': 'Owner', 'username': None},
            {'id': '72', 'name': 'Kai Moss', 'username': None}]}
        self.assertEqual(chat_groups.refresh_telegram(self.store, self.app.config, ACCOUNTS[1], source, NOW), 1)
        self.assertEqual([m['name'] for m in self.members('tg', '-1001234567')], ['Ivy North', 'Kai Moss'])  # never the owner
        with self.store.connect() as db:
            pic = chat_groups.pic(db, 'tg', '-1001234567')
            self.assertRegex(pic, PHOTO_URL)
            self.assertEqual(chat_groups.photo(db, pic.split('=')[1]), (JPEG, 'image/jpeg'))
        # the mirror can't answer: nothing kept, the next pass asks again
        down = FakeTelegram({'-1001234567': SourceError('telegram_source_unavailable')})
        self.assertEqual(chat_groups.refresh_telegram(self.store, self.app.config, ACCOUNTS[1], down, TOMORROW), 0)
        self.assertEqual(self.row('tg', '-1001234567')['checked_at'], NOW)

    def test_the_mirror_answers_a_small_group_it_reads_sealed_and_never_the_owner_or_a_bot(self):
        folder = Path(self.temp.name) / 'tg'
        seal = ts.sealer(folder)
        client = types.SimpleNamespace(
            get_entity=lambda chat: asyncio.sleep(0, types.SimpleNamespace(id=chat, photo=types.SimpleNamespace(photo_id=9))),
            download_profile_photo=lambda entity, file=None, download_big=True: asyncio.sleep(0, JPEG if not download_big else b''),
            get_participants=lambda entity, limit=None: asyncio.sleep(0, [
                types.SimpleNamespace(id=71, first_name='Ivy', last_name='North', username='ivynorth'),
                types.SimpleNamespace(id=4242, first_name='Owner', last_name=None, username=None, is_self=True),
                types.SimpleNamespace(id=90, first_name='Helper', last_name='Bot', username='helperbot', bot=True)]))
        mirror = tm.Mirror(client, folder, seal)
        self.addCleanup(mirror.db.close)
        clock = [100.0]
        mirror.clock = lambda: clock[0]
        for cid, kind, members, skipped in (('-1001234567', 'group', 6, ''), ('-1009999999', 'group', 900, 'big_group')):
            mirror.db.execute('INSERT INTO chats(id, kind, name, members, skipped, updated_at) VALUES (?,?,?,?,?,?)',
                              (cid, kind, seal.seal('Climbing club'), members, skipped, ts.now()))
        mirror.db.commit()
        self.assertIsNone(asyncio.run(mirror.group()))  # nothing asked: nothing fetched
        self.assertEqual(ts.ask_group(mirror.db, seal, '-1001234567'), {'pending': True})
        self.assertEqual(ts.ask_group(mirror.db, seal, '-1009999999'), {'pending': True})
        self.assertEqual(asyncio.run(mirror.group()), 'done')
        self.assertIsNone(asyncio.run(mirror.group()))  # paced like the photos
        clock[0] += 10
        self.assertEqual(asyncio.run(mirror.group()), 'none')  # a group it doesn't read is never asked at Telegram
        self.assertNotIn(b'Ivy', (folder / ts.DB_NAME).read_bytes())  # sealed at rest
        self.assertEqual(ts.ask_group(mirror.db, seal, '-1001234567'),
                         {'photo': JPEG, 'members': [{'id': '71', 'name': 'Ivy North', 'username': 'ivynorth'}]})
        self.assertEqual(ts.ask_group(mirror.db, seal, '-1009999999'), {})
        self.assertEqual(mirror.db.execute('SELECT count(*) FROM group_asks').fetchone()[0], 0)  # taken out

    # ------------------------------------------------------------------------------------------ Slack

    def test_slack_keeps_a_channels_members_by_the_sign_ins_own_scopes(self):
        source = FakeSlack({'C0LAUNCH01': {'ok': True, 'members': ['U0ALICE001', 'U0BOB00001', 'U0OWNER001', 'U0NONAME01'],
                                           'response_metadata': {'next_cursor': ''}}})
        self.assertEqual(chat_groups.refresh_slack(self.store, self.app.config, ACCOUNTS[2], source, NOW), 1)
        self.assertEqual(source.asked, [('conversations.members', 'C0LAUNCH01')])  # never the direct message
        self.assertEqual([(m['name'], m.get('node')) for m in self.members('sl', 'C0LAUNCH01')],
                         [('Alice Brook', 'p:alice'), ('Bob Reyes', None)])  # by the Graph or Slack's name; the owner and nameless ids never
        self.assertIn('conversations.members', Slack.METHODS)

    def test_slack_without_the_scope_keeps_the_writers_quietly(self):
        before = self.info('s1')
        source = FakeSlack({'C0LAUNCH01': SourceError('slack_missing_scope:conversations.members')})
        self.assertEqual(chat_groups.refresh_slack(self.store, self.app.config, ACCOUNTS[2], source, NOW), 1)
        self.assertIsNone(self.row('sl', 'C0LAUNCH01')['members'])
        chat_groups.refresh_slack(self.store, self.app.config, ACCOUNTS[2], source, '2026-12-09T12:00:00+00:00')
        self.assertEqual(len(source.asked), 1)  # asked again only the next day
        self.assertEqual(self.info('s1'), before)  # the writers, as before, and no head
        self.assertNotIn('head', before)
        # a rate limit or a network hiccup keeps nothing and waits for the next pass
        busy = FakeSlack({'C0LAUNCH01': SourceError('slack:conversations.members', 429, 60)})
        self.assertEqual(chat_groups.refresh_slack(self.store, self.app.config, ACCOUNTS[2], busy, TOMORROW), 0)
        self.assertEqual(self.row('sl', 'C0LAUNCH01')['checked_at'], NOW)
        # a channel bigger than one page keeps no list
        big = FakeSlack({'C0LAUNCH01': {'ok': True, 'members': ['U0BOB00001'], 'response_metadata': {'next_cursor': 'dXNlcjpVMEc5V0ZYTlo='}}})
        chat_groups.refresh_slack(self.store, self.app.config, ACCOUNTS[2], big, TOMORROW)
        self.assertEqual(self.members('sl', 'C0LAUNCH01'), [])

    # ------------------------------------------------------------------------------------------ the window and the info

    def test_the_head_shows_the_groups_own_picture_and_the_info_lists_every_member(self):
        group_row = lambda: next(r for r in self.app.inbox_page({'channel': 'whatsapp'})['items'] if r['who'] == 'Booth crew')
        before = self.window('g1')
        self.assertEqual((before.get('group'), before.get('pic'), before.get('node')), (True, None, None))  # nothing kept: as today
        self.assertNotIn('head', self.info('g1'))
        self.assertNotIn('pic', group_row())
        ask = lambda account, jid: {'id': '1', 'url': 'https://pps.whatsapp.net/v/g.jpg'} if (account, jid) == ('wa', GROUP) else {}
        self.assertEqual(enrichment.whatsapp_photos_step(self.store.connect, NOW, ask, ['wa'], fetch=lambda _: (JPEG, 'image/jpeg')), 1)
        chat_groups.refresh_whatsapp(self.store, self.app.config, ACCOUNTS[0], FakeWhatsApp({'data': WACLI_PARTICIPANTS['data'] + [
            {'group_jid': GROUP, 'user_jid': '32470000004@s.whatsapp.net', 'role': 'member'}]}), NOW)
        with self.store.connect() as db:
            mira_pic = 'api/person-photo?p=' + 'c' * 32
            db.execute("UPDATE graph_nodes SET info=? WHERE id='p:mira'",
                       (json.dumps({'role': 'Designer', 'identifiers': ['wa:32470000002'], 'profile': {'photo': mira_pic}}),))
        head = self.window('g2')
        self.assertEqual(head.get('group'), True)
        self.assertRegex(head['pic'], PHOTO_URL)  # the group's own, never a member's
        self.assertEqual(group_row()['pic'], head['pic'])
        self.assertNotEqual(head['pic'], mira_pic)
        self.assertNotIn('node', head)
        info = self.info('g2')
        self.assertEqual(info['head'], {'pic': head['pic']})
        self.assertEqual([(p.get('id'), p['name'], p.get('role'), p.get('pic') or p.get('photo')) for p in info['people']],
                         [(None, 'Owen Hart', None, None),  # the newest writer first
                          ('p:mira', 'Mira Stone', 'Designer', mira_pic),  # then the rest by name
                          (None, '+32470000004', None, None)])  # a member nobody named yet, by their number; never the owner
        # a one-to-one chat is untouched: its person's head, no group picture
        one = self.window('d1')
        self.assertNotIn('group', one)
        self.assertNotIn('pic', self.info('d1').get('head') or {})  # its number under the name, never a group picture
        with self.store.connect() as db:
            self.assertEqual(chat_groups.due(db, 'wa', 'whatsapp', TOMORROW), [GROUP])

    def test_with_members_puts_the_list_after_the_writers_and_never_joins_two_by_name(self):
        views = [{'event_id': None, 'from': 'Zoe Park'}, {'event_id': None, 'from': 'You'}, {'event_id': None, 'from': 'Abe Lund'}]
        with self.store.connect() as db:
            got = message_view.with_members(db, {}, views, [{'name': 'Zoe Park', 'identifier': 'wa:32470000021'}, {'name': 'Cleo Diaz'},
                                                            {'name': 'Ben Ortiz'}, {'name': '', 'node': 'p:mira'}])
        # a writer without an id at the source and a listed Zoe Park may be two people: both stay
        self.assertEqual([p['name'] for p in got['people']], ['Abe Lund', 'Zoe Park', 'Ben Ortiz', 'Cleo Diaz', 'Mira Stone', 'Zoe Park'])

    def test_two_members_sharing_a_name_stay_two_people(self):
        # two Sam Lees in one group: the one who wrote (by their number), and another the Graph knows, who never wrote
        self.store.commit_page('wa', {}, [event('wa', 'g9', 'whatsapp.message', '2026-12-08T09:09:00+00:00', 'Booth crew', 'On my way',
                                                message_id='G9', sender_display='Sam Lee', **{'from': 'Sam Lee'},
                                                sender_id='32470000011@s.whatsapp.net', chat_id=GROUP, chat_name='Booth crew')])
        with self.store.connect() as db:
            self.ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('p:sam2','person','Sam Lee',1,1,?)",
                       (json.dumps({'role': 'Driver', 'identifiers': ['wa:32470000012']}),))
            chat_groups.save(db, 'wa', GROUP, NOW, members=[{'name': 'Sam Lee', 'identifier': 'wa:32470000011'},
                                                            {'name': 'Sam Lee', 'identifier': 'wa:32470000012'},
                                                            {'name': 'Mira Stone', 'identifier': 'wa:32470000002'}])
        people = self.info('g9')['people']
        sams = [(p.get('id'), p.get('role')) for p in people if p['name'] == 'Sam Lee']
        self.assertEqual(sams, [(None, None), ('p:sam2', 'Driver')])  # the writer first, unlinked; the other with their own page
        self.assertEqual([p['name'] for p in people].count('Mira Stone'), 1)  # a writer and her listed number: one person
        self.assertEqual(next(p for p in people if p['name'] == 'Mira Stone').get('id'), 'p:mira')

@unittest.skipUnless(shutil.which('openssl'), 'openssl not installed')
class DeletePermanently(unittest.TestCase):
    """Delete permanently reaches a group's member list: the kept roster, the Telegram mirror's answers, and a later
    answer from any source. Read back from an export made after the deletion, not from the dashboard."""

    def setUp(self):
        patcher = patch.dict(os.environ)
        patcher.start()
        self.addCleanup(patcher.stop)
        os.environ.pop('MESSAGE_PROTECTION_TEST', None)
        connectors = patch.object(moving, 'own_connectors', return_value=[])
        connectors.start()
        self.addCleanup(connectors.stop)
        self.tmp = Path(tempfile.mkdtemp(prefix='chat-groups-'))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.data, self.space, self.claw = self.tmp / 'old/data', self.tmp / 'old/workspace', self.tmp / 'old/openclaw'
        for folder in (self.data / 'tg', self.data / 'tg2', self.space, self.claw):
            folder.mkdir(parents=True)
        self.account = {**ACCOUNTS[1], 'store': str(self.data / 'tg')}
        self.other = {**ACCOUNTS[1], 'id': 'tg2', 'store': str(self.data / 'tg2')}  # a second Telegram, where Ivy never wrote
        ts.connect(self.data / 'tg2').close()
        self.config = {'database': str(self.data / 'events.sqlite'), 'accounts': [self.account, self.other]}
        self.config_path = self.data / 'config.json'
        self.config_path.write_text(json.dumps(self.config))
        self.store = machine_main.Store(self.data / 'events.sqlite', protect=True)
        club = dict(chat_id='-1001234567', chat_name='Climbing club', chat_kind='group')
        self.store.commit_page('tg', {}, [
            event('tg', 't1', 'telegram.message', '2026-12-08T10:00:00+00:00', 'Ivy North', 'Rope check at six?', message_id=1,
                  chat_id='71', chat_kind='dm', sender_id='71', **{'from': 'Ivy North'}),
            event('tg', 't2', 'telegram.message', '2026-12-08T10:05:00+00:00', 'Climbing club', 'Bring chalk', message_id=2,
                  sender_id='72', **{'from': 'Kai Moss'}, **club)])
        with self.store.connect() as db:
            db.isolation_level = None
            graph.build(db, {**self.config, 'embeddings': {'model': 'test', 'dims': 4}}, NOW)
        with self.store.connect() as db:
            [(self.ivy,)] = db.execute("SELECT node_id FROM graph_identifiers WHERE identifier='tg:71'").fetchall()
            chat_groups.save(db, 'tg', '-1001234567', NOW, members=[
                {'name': 'Ivy North', 'identifier': 'tg:71', 'handle': 'ivynorth'}, {'name': 'Kai Moss', 'identifier': 'tg:72'}])
        self.seal = ts.sealer(self.data / 'tg')
        with contextlib.closing(ts.connect(self.data / 'tg')) as tg:  # a mirror answer the app hasn't taken yet
            ts.ask_group(tg, self.seal, '-1007654321')
            ts.answer_group(tg, self.seal, '-1007654321', 'done', members=[{'id': '71', 'name': 'Ivy North', 'username': 'ivynorth'}])

    def exported(self):
        """(every kept member list, each mirror store's answered member lists, whether each mirror keeps Ivy out) as an export
        made now restores them."""
        out = self.tmp / f'out{len(list(self.tmp.glob("out*")))}'
        archive, _ = moving.export(self.config_path, out, passphrase='a synthetic passphrase for tests', keys=True,
                                   workspace=self.space, openclaw_home=self.claw, source='local')
        new = out / 'new'
        moving.import_(archive, new / 'data/config.json', passphrase='a synthetic passphrase for tests',
                       workspace=new / 'workspace', openclaw_home=new / 'openclaw')
        with machine_main.Store(new / 'data/events.sqlite', protect=True).connect() as db:
            rosters = {(r[0], r[1]): json.loads(r[2]) for r in db.execute('SELECT account_id,chat_id,members FROM chat_groups WHERE members IS NOT NULL')}
        answers, out_kept = {}, {}
        for name in ('tg', 'tg2'):
            seal = ts.sealer(new / 'data' / name, create=False)
            with contextlib.closing(ts.connect(new / 'data' / name)) as tg:
                answers[name] = [json.loads(seal.open(bytes(r[0]))) if r[0] is not None else None
                                 for r in tg.execute("SELECT members FROM group_asks WHERE status!='queued'")]
                out_kept[name] = ts.forgotten(tg)('71')
        return rosters, answers, out_kept

    def test_a_silent_member_on_another_telegram_is_kept_out_by_every_mirror_and_every_save(self):
        with self.store.connect() as db:  # Ivy only listed in a group on the second Telegram: she never wrote there
            chat_groups.save(db, 'tg2', '-1005550001', NOW, members=[{'name': 'Ivy North', 'identifier': 'tg:71'}, {'name': 'Kai Moss', 'identifier': 'tg:72'}])
        graph_actions.delete_person_everywhere(self.store, self.config, self.ivy, workspace=self.space)
        # the second mirror keeps her out from now on, and a list it gives later never brings her back
        self.store.commit_page('tg2', {}, [event('tg2', 'u1', 'telegram.message', '2026-12-09T09:00:00+00:00', 'Board games', 'Friday?',
                                                 message_id=5, chat_id='-1005550001', chat_kind='group', sender_id='72', **{'from': 'Kai Moss'})])
        late = FakeTelegram({'-1005550001': {'photo': None, 'members': [{'id': '71', 'name': 'Ivy North', 'username': 'ivynorth'},
                                                                        {'id': '72', 'name': 'Kai Moss', 'username': None}]}})
        chat_groups.refresh_telegram(self.store, self.config, self.other, late, TOMORROW)
        rosters, answers, kept_out = self.exported()
        self.assertEqual(rosters[('tg2', '-1005550001')], [{'name': 'Kai Moss', 'identifier': 'tg:72', 'handle': None}])
        self.assertNotIn('Ivy', json.dumps(list(rosters.values())))
        self.assertEqual((answers, kept_out), ({'tg': [], 'tg2': []}, {'tg': True, 'tg2': True}))

    def test_a_restore_takes_them_out_of_every_member_list_by_the_hashes_alone(self):
        # the backup's snapshot: Ivy only on a WhatsApp roster, no Graph person for her; she was deleted after it
        with self.store.connect() as db:
            chat_groups.save(db, 'wa', GROUP, NOW, members=[{'name': 'Ivy North', 'identifier': 'wa:32470000005'},
                                                            {'name': 'Kai Moss', 'identifier': 'wa:32470000006'}])
            salt = forgotten_people.salt(db, create=True)
            self.assertFalse(db.execute("SELECT 1 FROM graph_identifiers WHERE identifier='wa:32470000005'").fetchone())
        found = {'salt': salt, 'at': NOW, 'people': [forgotten_people.digest(salt, 'wa:32470000005')]}
        backup.apply_journal(self.store, self.config_path, found, self.space)
        rosters, _, _ = self.exported()
        self.assertEqual(rosters[('wa', GROUP)], [{'name': 'Kai Moss', 'identifier': 'wa:32470000006'}])
        self.assertNotIn('wa:32470000005', json.dumps(list(rosters.values())))

    def live_answers(self, name):
        """The answered member lists the mirror in `name` keeps for the app now."""
        seal = ts.sealer(self.data / name)
        with contextlib.closing(ts.connect(self.data / name)) as tg:
            return [json.loads(seal.open(bytes(r[0]))) if r[0] is not None else None
                    for r in tg.execute("SELECT members FROM group_asks WHERE status!='queued'")]

    def mirror_answers(self, name, chat, members):
        """The app asks a group of the mirror in `name`, with the deletion list as it is now, and the mirror answers."""
        seal = ts.sealer(self.data / name)
        with self.store.connect() as db:
            keep_out = forgotten_people.keep_out(db)
        with contextlib.closing(ts.connect(self.data / name)) as tg:
            self.assertEqual(ts.ask_group(tg, seal, chat, keep_out), {'pending': True})
            ts.answer_group(tg, seal, chat, 'done', members=members)

    def test_a_restore_leaves_no_snapshot_answer_and_the_next_answer_is_kept_out_by_the_hashes(self):
        # the snapshot: Noa, whom the Graph never knew, a silent member in a group answer the app hadn't taken yet;
        # she was deleted after it (her hash in the journal)
        self.mirror_answers('tg2', '-1005550002', [{'id': '81', 'name': 'Noa Field', 'username': 'noafield'}, {'id': '72', 'name': 'Kai Moss'}])
        self.mirror_answers('tg2', '-1005550003', [{'id': '81', 'name': 'Noa Field', 'username': 'noafield'}])
        with contextlib.closing(ts.connect(self.data / 'tg2')) as tg:  # one still waiting for the mirror
            tg.execute("UPDATE group_asks SET status='queued',members=NULL WHERE chat_id='-1005550003'")
            tg.commit()
        with self.store.connect() as db:
            salt = forgotten_people.salt(db, create=True)
        found = {'salt': salt, 'at': NOW, 'people': [forgotten_people.digest(salt, 'tg:81')]}
        backup.apply_journal(self.store, self.config_path, found, self.space)
        _, answers, _ = self.exported()
        self.assertEqual(answers['tg2'], [])  # no answer from the snapshot is left
        # the app asks again; the mirror's answer leaves her out by the hashes alone, without her ids or a Graph person
        self.mirror_answers('tg2', '-1005550002', [{'id': '81', 'name': 'Noa Field', 'username': 'noafield'}, {'id': '72', 'name': 'Kai Moss'}])
        _, answers, _ = self.exported()
        self.assertEqual(answers['tg2'], [])  # an export carries no group asks
        self.assertEqual(self.live_answers('tg2'), [[{'id': '72', 'name': 'Kai Moss'}]])  # the mirror's own, without them

    def test_a_deletion_retried_later_still_keeps_a_silent_member_out_of_the_next_answer(self):
        # the second Telegram's store is busy during Delete permanently: it is owed, and the retry has no ids for Ivy,
        # who only ever sat silent in a group there
        busy, opened = self.data / 'tg2', ts.connect
        def connect(folder, *args, **kwargs):
            if Path(folder).expanduser() == busy:
                raise sqlite3.OperationalError('database is locked')
            return opened(folder, *args, **kwargs)
        with patch.object(ts, 'connect', side_effect=connect):
            graph_actions.delete_person_everywhere(self.store, self.config, self.ivy, workspace=self.space)
        with self.store.connect() as db:
            self.assertEqual(forgotten_people.chats_owed(db), ['tg2'])
        graph_actions.retry_chats(self.store, self.config)
        with self.store.connect() as db:
            self.assertEqual(forgotten_people.chats_owed(db), [])
        self.mirror_answers('tg2', '-1005550001', [{'id': '71', 'name': 'Ivy North', 'username': 'ivynorth'}, {'id': '72', 'name': 'Kai Moss'}])
        rosters, answers, _ = self.exported()
        self.assertEqual(answers['tg2'], [])  # an export carries no group asks
        self.assertEqual(self.live_answers('tg2'), [[{'id': '72', 'name': 'Kai Moss'}]])  # the mirror's own, without them
        self.assertNotIn('Ivy', json.dumps(answers))
        self.assertNotIn('tg:71', json.dumps(list(rosters.values())))

    def test_an_answer_written_before_a_retry_never_leaves_in_an_export_or_a_backup(self):
        # the second Telegram's store is busy during Delete permanently; its mirror answers an ask from before the
        # deletion (no hashes yet) before the retry runs: the export and the backup made in that window carry no ask
        seal = ts.sealer(self.data / 'tg2')
        with contextlib.closing(ts.connect(self.data / 'tg2')) as tg:
            self.assertEqual(ts.ask_group(tg, seal, '-1005550001'), {'pending': True})
        busy, opened = self.data / 'tg2', ts.connect
        def connect(folder, *args, **kwargs):
            if Path(folder).expanduser() == busy:
                raise sqlite3.OperationalError('database is locked')
            return opened(folder, *args, **kwargs)
        with patch.object(ts, 'connect', side_effect=connect):
            graph_actions.delete_person_everywhere(self.store, self.config, self.ivy, workspace=self.space)
        with contextlib.closing(ts.connect(self.data / 'tg2')) as tg:
            ts.answer_group(tg, seal, '-1005550001', 'done', members=[{'id': '71', 'name': 'Ivy North', 'username': 'ivynorth'}])
        with self.store.connect() as db:
            self.assertEqual(forgotten_people.chats_owed(db), ['tg2'])  # the retry hasn't run
        _, answers, _ = self.exported()
        self.assertEqual(answers, {'tg': [], 'tg2': []})
        place = self.tmp / 'backup'
        backup.stage(self.config_path, place, ts_now(), workspace=self.space, openclaw_home=self.claw)
        copies = [p for p in (place / 'copies').rglob('*') if p.is_file()]
        self.assertTrue(any(p.name == ts.DB_NAME and p.parent.name == 'tg2' for p in copies))
        for path in copies:
            self.assertNotIn(b'ivynorth', path.read_bytes())
            if path.name == ts.DB_NAME:
                with contextlib.closing(sqlite3.connect(path)) as copy:
                    self.assertEqual(copy.execute('SELECT count(*) FROM group_asks').fetchone()[0], 0)
        with contextlib.closing(ts.connect(self.data / 'tg2')) as tg:  # the live store keeps its answer for the app
            self.assertEqual(tg.execute("SELECT count(*) FROM group_asks WHERE status='done'").fetchone()[0], 1)

    def test_a_mirror_store_in_the_workspace_goes_through_the_scrub_too(self):
        # the second Telegram keeps its store in the workspace, where the planner otherwise copies files byte for byte
        store = self.space / 'mirror'
        store.mkdir()
        self.config['accounts'][1] = {**self.other, 'store': str(store)}
        self.config_path.write_text(json.dumps(self.config))
        seal = ts.sealer(store)
        with contextlib.closing(ts.connect(store)) as tg:
            ts.ask_group(tg, seal, '-1005550001')
            ts.answer_group(tg, seal, '-1005550001', 'done', members=[{'id': '71', 'name': 'Ivy North', 'username': 'ivynorth'}])
            sealed = bytes(tg.execute('SELECT members FROM group_asks').fetchone()[0])
        archive, _ = moving.export(self.config_path, self.tmp / 'out', passphrase='a synthetic passphrase for tests', keys=True,
                                   workspace=self.space, openclaw_home=self.claw, source='local')
        proc, stream, zipped = moving._decrypted(archive, 'a synthetic passphrase for tests')
        self.assertFalse(zipped)
        with tarfile.open(fileobj=stream, mode='r|gz') as box:
            members = {m.name: box.extractfile(m).read() for m in box if m.isfile()}
        moving._done(proc, stream)
        self.assertTrue([name for name in members if name.endswith('mirror/' + ts.DB_NAME)])  # the store still moves
        self.assertEqual([name for name, data in members.items() if sealed in data], [])
        place = self.tmp / 'backup'
        backup.stage(self.config_path, place, ts_now(), workspace=self.space, openclaw_home=self.claw)
        copies = [p for p in (place / 'copies').rglob('*') if p.is_file()]
        self.assertTrue([p for p in copies if p.name == ts.DB_NAME and p.parent.name == 'mirror'])
        self.assertEqual([p for p in copies if sealed in p.read_bytes()], [])
        kinds = {path.resolve(): kind for kind, path, _ in moving.plan(self.config_path, self.space, self.claw)}
        self.assertEqual(kinds[(store / ts.DB_NAME).resolve()], 'store-db')
        self.assertFalse([path for path in kinds if path.name.startswith(ts.DB_NAME + '-')])  # no -wal or -shm byte for byte

    def test_a_mirror_copy_made_before_a_change_reaches_restic_without_group_asks(self):
        # an update copied the mirror's store next to the database first, under a name of its own
        with contextlib.closing(ts.connect(self.data / 'tg')) as tg:
            sealed = bytes(tg.execute('SELECT members FROM group_asks').fetchone()[0])
            with contextlib.closing(sqlite3.connect(self.data / 'telegram-before-update.sqlite')) as copy:
                tg.backup(copy)
        sent = {}

        class Restic:
            def backup(self, paths, tags):
                for path in paths:
                    sent[Path(path).name] = Path(path).read_bytes()
                return {'id': 'synthetic'}
        self.assertEqual(backup.snapshot_before_change(Restic(), self.data / 'events.sqlite', NOW), 1)
        self.assertEqual(list(sent), ['telegram-before-update.sqlite'])
        self.assertNotIn(sealed, sent['telegram-before-update.sqlite'])
        self.assertNotIn(b'ivynorth', sent['telegram-before-update.sqlite'])
        self.assertFalse((backup.folder(self.data / 'events.sqlite') / 'before-change').exists())  # the scrubbed copy is gone
        with contextlib.closing(sqlite3.connect(self.data / 'telegram-before-update.sqlite')) as copy:  # the copy itself stays
            self.assertEqual(copy.execute('SELECT count(*) FROM group_asks').fetchone()[0], 1)
        self.assertTrue(chat_mirrors.is_mirror_db(self.data / 'telegram-before-update.sqlite'))

    def test_an_import_holds_the_queued_sends_of_every_mirror_it_restores(self):
        # one mirror keeps its store in the workspace; both have an approved send still waiting when the export is made
        store = self.space / 'mirror'
        store.mkdir()
        self.config['accounts'][1] = {**self.other, 'store': str(store)}
        self.config_path.write_text(json.dumps(self.config))
        for folder in (self.data / 'tg', store):
            with contextlib.closing(ts.connect(folder)) as tg, tg:
                tg.execute("INSERT INTO outbox(id,op,chat_id,created_at) VALUES('s1','send','72',?)", (NOW,))
        out = self.tmp / 'out'
        archive, _ = moving.export(self.config_path, out, passphrase='a synthetic passphrase for tests', keys=True,
                                   workspace=self.space, openclaw_home=self.claw, source='local')
        new = out / 'new'
        result = moving.import_(archive, new / 'data/config.json', passphrase='a synthetic passphrase for tests',
                                workspace=new / 'workspace', openclaw_home=new / 'openclaw')
        stores = [new / 'data/tg' / ts.DB_NAME, new / 'workspace/mirror' / ts.DB_NAME]
        for path in stores:
            with contextlib.closing(sqlite3.connect(path)) as tg:
                self.assertEqual(tg.execute('SELECT status FROM outbox').fetchall(), [('held',)], path)
        self.assertEqual(result['held'].get('telegram'), 2)

    def test_an_import_with_force_keeps_no_group_ask_in_its_copy_of_the_data_folder(self):
        with contextlib.closing(ts.connect(self.data / 'tg')) as tg:
            sealed = bytes(tg.execute('SELECT members FROM group_asks').fetchone()[0])
        archive, _ = moving.export(self.config_path, self.tmp / 'out', passphrase='a synthetic passphrase for tests', keys=True,
                                   workspace=self.space, openclaw_home=self.claw, source='local')
        for path in self.data.rglob('*.sqlite'):  # the service stopped: no database left open
            with contextlib.closing(sqlite3.connect(path)) as db:
                db.execute('PRAGMA journal_mode=DELETE')
        moving.import_(archive, self.config_path, passphrase='a synthetic passphrase for tests', workspace=self.space,
                       openclaw_home=self.claw, force=True)
        [keep] = self.data.parent.glob('data.before-import-*')
        files = [p for p in keep.rglob('*') if p.is_file()]
        self.assertTrue((keep / 'tg' / ts.DB_NAME).is_file() and (keep / 'events.sqlite').is_file())
        self.assertEqual([p for p in files if sealed in p.read_bytes()], [])
        self.assertFalse([p for p in files if p.name.startswith(ts.DB_NAME + '-')])
        with contextlib.closing(sqlite3.connect(keep / 'tg' / ts.DB_NAME)) as copy:  # the rest of the store is kept
            self.assertEqual(copy.execute('SELECT count(*) FROM group_asks').fetchone()[0], 0)
            self.assertTrue(chat_mirrors.is_mirror_db(keep / 'tg' / ts.DB_NAME))

    def test_an_import_beside_a_mirror_of_this_computer_stops_and_changes_nothing(self):
        store = self.space / 'mirror'
        store.mkdir()
        self.config['accounts'][1] = {**self.other, 'store': str(store)}
        self.config_path.write_text(json.dumps(self.config))
        with contextlib.closing(ts.connect(store)) as tg, tg:
            tg.execute("INSERT INTO outbox(id,op,chat_id,created_at) VALUES('s1','send','72',?)", (NOW,))
        out = self.tmp / 'out'
        archive, _ = moving.export(self.config_path, out, passphrase='a synthetic passphrase for tests', keys=True,
                                   workspace=self.space, openclaw_home=self.claw, source='local')
        new = out / 'new'
        mine = new / 'workspace/mirror'  # this computer already has a mirror there, with an approved send of its own
        mine.mkdir(parents=True)
        with contextlib.closing(ts.connect(mine)) as tg, tg:
            tg.execute("INSERT INTO outbox(id,op,chat_id,created_at) VALUES('s9','send','90',?)", (NOW,))
        with self.assertRaisesRegex(moving.MoveError, 'already has its own Telegram chats store in ' + re.escape(str(mine))):
            moving.import_(archive, new / 'data/config.json', passphrase='a synthetic passphrase for tests',
                           workspace=new / 'workspace', openclaw_home=new / 'openclaw')
        with contextlib.closing(sqlite3.connect(mine / ts.DB_NAME)) as tg:
            self.assertEqual(tg.execute('SELECT id,status FROM outbox').fetchall(), [('s9', 'queued')])
        self.assertEqual(sorted(p.name for p in mine.iterdir() if not p.name.startswith(ts.DB_NAME + '-')), [ts.DB_NAME])
        self.assertFalse((new / 'data/config.json').exists())

    def test_an_import_holds_only_the_signal_sends_it_wrote(self):
        def queue(folder, send):
            with contextlib.closing(signal_store.connect(folder)) as db, db:
                db.execute("INSERT INTO signal_outbox(id,op,chat_id,created_at) VALUES(?,'send','90',?)", (send, NOW))
            with contextlib.closing(sqlite3.connect(folder / signal_store.DB_NAME)) as db:
                db.execute('PRAGMA journal_mode=DELETE')
        queue(self.data / 'sig', 's1')
        out = self.tmp / 'out'
        archive, _ = moving.export(self.config_path, out, passphrase='a synthetic passphrase for tests', keys=True,
                                   workspace=self.space, openclaw_home=self.claw, source='local')
        new = out / 'new'
        queue(new / 'data/sig-mine', 's9')  # a store of this computer's own the export doesn't have
        result = moving.import_(archive, new / 'data/config.json', passphrase='a synthetic passphrase for tests',
                                workspace=new / 'workspace', openclaw_home=new / 'openclaw')
        for folder, want in (('sig', [('s1', 'held')]), ('sig-mine', [('s9', 'queued')])):
            with contextlib.closing(sqlite3.connect(new / 'data' / folder / signal_store.DB_NAME)) as db:
                self.assertEqual(db.execute('SELECT id,status FROM signal_outbox').fetchall(), want, folder)
        self.assertEqual(result['held'].get('sends'), 1)

    def test_an_export_after_the_deletion_carries_no_trace_of_them_in_any_member_list(self):
        graph_actions.delete_person_everywhere(self.store, self.config, self.ivy, workspace=self.space)
        # an answer that finishes after the deletion, from the mirror or any other source, never puts them back
        late = FakeTelegram({'-1001234567': {'photo': None, 'members': [{'id': '71', 'name': 'Ivy North', 'username': 'ivynorth'},
                                                                        {'id': '73', 'name': 'Lou Park', 'username': None}]}})
        chat_groups.refresh_telegram(self.store, self.config, self.account, late, TOMORROW)
        archive, _ = moving.export(self.config_path, self.tmp / 'out', passphrase='a synthetic passphrase for tests', keys=True,
                                   workspace=self.space, openclaw_home=self.claw, source='local')
        new = self.tmp / 'new'
        moving.import_(archive, new / 'data/config.json', passphrase='a synthetic passphrase for tests',
                       workspace=new / 'workspace', openclaw_home=new / 'openclaw')
        restored = machine_main.Store(new / 'data/events.sqlite', protect=True)
        with restored.connect() as db:
            rosters = [json.loads(r[0]) for r in db.execute('SELECT members FROM chat_groups WHERE members IS NOT NULL')]
        self.assertEqual(rosters, [[{'name': 'Lou Park', 'identifier': 'tg:73', 'handle': None}]])
        with contextlib.closing(ts.connect(new / 'data/tg')) as tg:
            self.assertEqual(tg.execute("SELECT count(*) FROM group_asks WHERE status!='queued'").fetchone()[0], 0)


if __name__ == '__main__':
    unittest.main()
