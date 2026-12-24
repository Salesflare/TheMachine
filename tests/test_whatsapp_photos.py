"""Read-only WhatsApp pictures for people in the Graph and groups in recent messages."""
import datetime as dt
import json
import subprocess
import unittest
from unittest import mock

import test_graph as tg

graph = tg.graph
from machine.sources import enrichment
from machine.sources import chat_groups
import machine.sources.whatsapp as machine_sources_whatsapp
from machine.sources import reading as sources
NOW = tg.NOW.isoformat()
JPEG = (b'\xff\xd8\xff' + b'0' * 50, 'image/jpeg')
GROUP = '120363000000000001@g.us'


def group(days_ago, phone, name, chat=GROUP):
    n = next(tg.counter)
    return {'account_id': 'chat', 'source_id': f'g{n}', 'kind': 'whatsapp.message', 'occurred_at': tg.at(days_ago), 'title': 'Book club', 'body': 'Hi',
            'deleted': False, 'metadata': {'chat_id': chat, 'chat_name': 'Book club', 'from_me': False, 'from': name,
                                           'sender_id': phone + '@s.whatsapp.net'}}


class WhatsAppPhotos(unittest.TestCase):
    add, build = tg.Graph.add, tg.Graph.build

    def setUp(self):
        tg.Graph.setUp(self)
        self.asked = []

    def ask(self, answers):
        def ask(account, jid):
            self.asked.append((account, jid))
            return answers(jid) if callable(answers) else answers
        return ask

    def step(self, answers, now=NOW, **kwargs):
        return enrichment.whatsapp_photos_step(self.store.connect, now, self.ask(answers), ['chat'], fetch=lambda url: JPEG, **kwargs)

    def saved(self):
        with self.store.connect() as db:
            return {r[0] for r in db.execute('SELECT identifier FROM person_photos')}

    def test_people_in_the_graph_get_their_picture_once_strongest_first(self):
        self.add(*(tg.chat(1, '3255501', 'Ann Lee') for _ in range(4)), tg.chat(2, '3255502', 'Bo Kim'), group(1, '3255503', 'Cy Park'))
        self.build()
        saved = self.step({'id': '77', 'url': 'https://pps.whatsapp.net/v/t61/p.jpg'})
        self.assertEqual(saved, 4)
        self.assertEqual(self.asked[0], ('chat', '3255501@s.whatsapp.net'))  # most in touch first
        self.assertIn(('chat', '3255503@s.whatsapp.net'), self.asked)  # met only in a group: its address from their message
        self.assertEqual(self.asked[-1], ('chat', GROUP))
        self.assertEqual(self.saved(), {'wa:3255501', 'wa:3255502', 'wa:3255503'})
        with self.store.connect() as db:
            self.assertEqual(chat_groups.photo(db, chat_groups.key('chat', GROUP)), JPEG)
        self.asked.clear()
        self.assertEqual(self.step({'id': '77', 'url': 'https://pps.whatsapp.net/v/t61/p.jpg'}), 0)
        self.assertEqual(self.asked, [])  # saved here: never asked again

    def test_at_most_fifty_asks_a_day(self):
        self.add(*(tg.chat(1, str(3255600 + i), f'Person {i}') for i in range(60)))
        self.build()
        self.step({})
        self.assertEqual(len(self.asked), 50)
        self.step({}, now=(tg.NOW + dt.timedelta(hours=3)).isoformat())
        self.assertEqual(len(self.asked), 50)  # the same day: nothing left
        self.step({}, now=(tg.NOW + dt.timedelta(days=1)).isoformat())
        self.assertEqual(len(self.asked), 60)  # the next day: the rest

    def test_a_group_shares_the_budget_and_a_missing_photo_retries_after_thirty_days(self):
        self.add(group(1, '3255502', 'Direct contact'), tg.chat(2, '3255502', 'Direct contact'))
        self.build()
        self.step({}, limit=2)
        self.assertEqual(len(self.asked), 2)
        self.assertEqual(self.asked[-1], ('chat', GROUP))
        self.add(group(1, '3255503', 'Group member', chat='120363000000000002@g.us'))
        self.step({}, now=(tg.NOW + dt.timedelta(hours=1)).isoformat(), limit=2)
        self.assertEqual(len(self.asked), 2)  # the group's miss spent the last slot
        with self.store.connect() as db:
            self.assertIsNone(chat_groups.pic(db, 'chat', GROUP))
            # The group is still active at each retry.
            db.execute("UPDATE events SET occurred_at=? WHERE json_extract(metadata,'$.chat_id')=?", ((tg.NOW + dt.timedelta(days=28)).isoformat(), GROUP))
        self.asked.clear()
        self.step({}, now=(tg.NOW + dt.timedelta(days=29)).isoformat())
        self.assertEqual(self.asked, [])
        self.step({'id': '7', 'url': 'https://pps.whatsapp.net/v/g.jpg'}, now=(tg.NOW + dt.timedelta(days=31)).isoformat())
        self.assertIn(('chat', GROUP), self.asked)
        with self.store.connect() as db:
            self.assertEqual(chat_groups.photo(db, chat_groups.key('chat', GROUP)), JPEG)

    def test_a_group_refusal_on_an_old_bridge_does_not_pause_people(self):
        self.add(group(1, '3255503', 'Group member'))
        self.assertEqual(self.step(None), 0)  # only the group is a candidate before building the Graph
        self.assertEqual(self.asked, [('chat', GROUP)])
        self.add(tg.chat(1, '3255502', 'Direct contact'))
        self.build()
        self.asked.clear()
        self.step({}, now=(tg.NOW + dt.timedelta(hours=1)).isoformat())
        self.assertIn(('chat', '3255502@s.whatsapp.net'), self.asked)
        self.assertNotIn(('chat', GROUP), self.asked)

    def test_no_picture_is_asked_again_after_30_days(self):
        self.add(tg.chat(1, '3255701', 'Dee Fox'))
        self.build()
        self.step({})  # none, or hidden from the owner
        self.step({}, now=(tg.NOW + dt.timedelta(days=29)).isoformat())
        self.assertEqual(len(self.asked), 1)
        self.step({'id': '5', 'url': 'https://pps.whatsapp.net/v/t61/d.jpg'}, now=(tg.NOW + dt.timedelta(days=31)).isoformat())
        self.assertEqual(len(self.asked), 2)
        self.assertEqual(self.saved(), {'wa:3255701'})
        with self.store.connect() as db:  # Delete permanently takes the picture and its asks too
            graph.delete_person(db, 'wa:3255701', tg.CONFIG, NOW)
            self.assertEqual(db.execute("SELECT count(*) FROM whatsapp_photo_asks").fetchone()[0], 0)
        self.assertEqual(self.saved(), set())

    def test_someone_who_keeps_writing_after_no_picture_is_asked_again_in_three_days(self):
        # a new chat: they hid their picture from non-contacts, then saved the owner's number. 30 days is too long to wait
        self.add(tg.chat(1, '3255702', 'Eli Moss'))
        self.build()
        self.step({})
        with self.store.connect() as db:  # they wrote again two days later (the next build's last_at)
            db.execute("UPDATE graph_nodes SET last_at=? WHERE id='wa:3255702'", ((tg.NOW + dt.timedelta(days=2)).date().isoformat(),))
        self.step({}, now=(tg.NOW + dt.timedelta(days=2, hours=23)).isoformat())
        self.assertEqual(len(self.asked), 1)  # never more often than every three days
        self.step({'id': '6', 'url': 'https://pps.whatsapp.net/v/t61/e.jpg'}, now=(tg.NOW + dt.timedelta(days=3, hours=1)).isoformat())
        self.assertEqual(len(self.asked), 2)
        self.assertEqual(self.saved(), {'wa:3255702'})

    def test_a_picture_that_didnt_download_is_asked_again_the_next_day(self):
        self.add(tg.chat(1, '3255711', 'Ivy Low'))
        self.build()
        enrichment.whatsapp_photos_step(self.store.connect, NOW, self.ask({'id': '5', 'url': 'https://pps.whatsapp.net/v/i.jpg'}), ['chat'], fetch=lambda url: None)
        self.step({'id': '5', 'url': 'https://pps.whatsapp.net/v/i.jpg'}, now=(tg.NOW + dt.timedelta(hours=12)).isoformat())
        self.assertEqual(len(self.asked), 1)
        self.step({'id': '5', 'url': 'https://pps.whatsapp.net/v/i.jpg'}, now=(tg.NOW + dt.timedelta(days=1, hours=1)).isoformat())
        self.assertEqual(len(self.asked), 2)
        self.assertEqual(self.saved(), {'wa:3255711'})

    def test_someone_with_a_photo_or_deleted_is_not_asked(self):
        self.add(tg.chat(1, '3255801', 'Eve Ray'), tg.chat(1, '3255802', 'Flo Day'))
        self.build()
        with self.store.connect() as db:
            db.execute("INSERT INTO person_photos(identifier,key,type,data,saved_at) VALUES('wa:3255801','k1','image/jpeg',x'ffd8ff',?)", (NOW,))
        with mock.patch.object(graph.forgotten_people, 'check', return_value=lambda identifier: identifier == 'wa:3255802'):
            self.step({'id': '1', 'url': 'https://pps.whatsapp.net/v/x.jpg'})
        self.assertEqual(self.asked, [])

    def test_when_the_mirror_cant_answer_it_waits_and_spends_nothing(self):
        self.add(tg.chat(1, '3255901', 'Gil Moe'), tg.chat(1, '3255902', 'Hal Poe'))
        self.build()
        self.assertEqual(self.step(None), 0)
        self.assertEqual(len(self.asked), 1)  # stops at the first refusal
        self.step({'id': '1', 'url': 'https://pps.whatsapp.net/v/x.jpg'}, now=(tg.NOW + dt.timedelta(hours=1)).isoformat())
        self.assertEqual(len(self.asked), 1)  # paused for a while
        self.assertEqual(self.step({'id': '1', 'url': 'https://pps.whatsapp.net/v/x.jpg'}, now=(tg.NOW + dt.timedelta(hours=7)).isoformat()), 2)
        with self.store.connect() as db:  # the refusal didn't count against the day
            self.assertEqual(db.execute('SELECT count(*) FROM whatsapp_photo_asks').fetchone()[0], 2)


class PictureRead(unittest.TestCase):
    ACCOUNT = {'id': 'chat', 'service': 'whatsapp', 'store': '/tmp/wa-store'}

    def run_with(self, stdout, returncode=0, jid='3255501@s.whatsapp.net'):
        result = subprocess.CompletedProcess([], returncode, stdout=json.dumps(stdout), stderr='')
        with mock.patch.object(subprocess, 'run', return_value=result) as run:
            try:
                return machine_sources_whatsapp.WhatsApp({}, self.ACCOUNT).picture(jid), run
            except sources.SourceError as error:
                return error, run

    def test_the_picture_is_asked_read_only(self):
        for jid in ('3255501@s.whatsapp.net', GROUP, '15550100000-1234567890@g.us'):
            with self.subTest(jid=jid):
                got, run = self.run_with({'success': True, 'data': {'jid': jid, 'id': '77', 'url': 'https://pps.whatsapp.net/v/p.jpg'}, 'error': None}, jid=jid)
                self.assertEqual(got, {'id': '77', 'url': 'https://pps.whatsapp.net/v/p.jpg'})
                args, kwargs = run.call_args
                self.assertIn('--read-only', args[0])
                self.assertEqual(args[0][-4:], ['profile', 'picture-info', '--jid', jid])
                self.assertEqual(kwargs['env']['WACLI_READONLY'], '1')

    def test_none_hidden_or_refused(self):
        self.assertEqual(self.run_with({'success': True, 'data': {'jid': GROUP, 'none': True}, 'error': None}, jid=GROUP)[0], {})
        self.assertIsInstance(self.run_with({'success': False, 'data': None, 'error': 'read-only mode'}, returncode=1)[0], sources.SourceError)
        for jid in ('bad@g.us', 'status@broadcast', '123@newsletter', '--store=/x'):
            with self.assertRaises(sources.SourceError):
                machine_sources_whatsapp.WhatsApp({}, self.ACCOUNT).picture(jid)
        with self.assertRaises(sources.SourceError):
            machine_sources_whatsapp.WhatsApp({}, self.ACCOUNT).read(['profile', 'get-about', '--jid', '3255501@s.whatsapp.net'])

    def test_only_the_owners_own_accounts_are_asked(self):
        accounts, ask = machine_sources_whatsapp.whatsapp_photo_asker({'accounts': [self.ACCOUNT, {'id': 'team', 'service': 'whatsapp', 'store': '/x', 'shared': True}]})
        self.assertEqual(accounts, ['chat'])
        self.assertIsNone(ask('team', '3255501@s.whatsapp.net'))


if __name__ == '__main__':
    unittest.main()
