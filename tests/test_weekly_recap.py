"""The weekly recap's delivery and choices: one message a week, its choices on the dashboard's page, and the messages of
recaps sent before keep their buttons. What it says is test_recap_week.py. No live calls: Telegram and pushes are stubbed."""
import io
import json
import re
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest.mock import patch
from zoneinfo import ZoneInfo
import test_ux as ux
import timeutil
from seams import patch_everywhere  # noqa: E402
import datetime as dt  # noqa: E402
import sqlite3
from machine.routines import goals
import machine.actions as machine_actions
import machine.app.recap as machine_app_recap
import machine.delivery.push as machine_delivery_push
import machine.delivery.telegram as machine_delivery_telegram
import machine.main as machine_main
from machine import notify
from machine import security_levels
import threading

FRIDAY = '2026-10-23T14:05:00+00:00'  # 16:05 in Brussels
WA = {'id': 'wa', 'service': 'whatsapp', 'display_name': 'Phone WhatsApp', 'boundary': 'personal:Owner'}
MAIL = {'id': 'work', 'service': 'gmail', 'email': 'owner@example.com', 'boundary': 'work:Example'}
CAL = {'id': 'cal', 'service': 'calendar', 'email': 'owner@example.com', 'boundary': 'work:Example'}


def ago(hours):
    return (dt.datetime.fromisoformat(FRIDAY) - dt.timedelta(hours=hours)).isoformat()


class WeeklyRecap(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        for p in (patch.object(timeutil, 'LOCAL_TZ', ZoneInfo('Europe/Brussels')), patch_everywhere(timeutil, 'now', return_value=FRIDAY)):
            p.start()
            self.addCleanup(p.stop)
        self.path = Path(self.tmp.name) / 'config.json'
        self.config = {'accounts': [WA, MAIL, CAL], 'dashboard_host': 'm.example', 'dashboard_path': '/assistant/', 'telegram_owner': '1',
                       'weekly_recap': {'enabled': True}, 'database': str(Path(self.tmp.name) / 'events.sqlite')}
        self.path.write_text(json.dumps(self.config))
        self.store = machine_main.Store(self.config['database'])
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.config, self.app.config_path = self.store, json.loads(self.path.read_text()), self.path
        self.store.exclusions = {}
        # A busy WhatsApp group that never led to a card, and a person's own chat that is never a filter candidate.
        self.store.commit_page('wa', {}, [{'account_id': 'wa', 'source_id': f'g{i}', 'kind': 'whatsapp.message', 'occurred_at': ago(5), 'title': 'x', 'body': 'y',
                                           'metadata': {'chat_id': '123@g.us', 'chat_name': 'School parents', 'sender_id': f'3247{i % 15}@s.whatsapp.net'},
                                           'deleted': False} for i in range(30)]
                               + [{'account_id': 'wa', 'source_id': f'p{i}', 'kind': 'whatsapp.message', 'occurred_at': ago(5), 'title': 'x', 'body': 'y',
                                   'metadata': {'chat_id': '32470@s.whatsapp.net', 'chat_name': 'Ann'}, 'deleted': False} for i in range(30)])
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'm1', 'kind': 'gmail.message', 'occurred_at': ago(30), 'title': 'Contract',
                                             'body': 'I will send it.', 'metadata': {'from': 'sam@client.example'}, 'deleted': False}])
        with self.store.connect() as db:
            db.execute("UPDATE milestones SET at=? WHERE name='tracking_since'", (ago(24 * 20),))  # not the day it was set up
            notify.ensure(db)  # they looked in yesterday, and there were to-dos before this week
            db.execute("INSERT INTO notify_prefs(key,value) VALUES('_visit_last',?)", (str(dt.datetime.fromisoformat(ago(24)).timestamp()),))
            self.mail_event = db.execute("SELECT id FROM events WHERE source_id='m1'").fetchone()[0]

    def promise(self, direction, who, what, due=None, made=ago(30), check_at=None, card=None, status='open'):
        source = f'p{direction}{who}'
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': source, 'kind': 'gmail.message', 'occurred_at': made, 'title': 'Re',
                                             'body': 'Will do.', 'metadata': {'from': 'sam@client.example'}, 'deleted': False}])
        with self.store.connect() as db:
            event = db.execute('SELECT id FROM events WHERE source_id=?', (source,)).fetchone()[0]
            db.execute('INSERT INTO promises(direction,who,what,due,check_at,event_id,account_id,status,suggestion_id,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?,?,?)',
                       (direction, who, what, due, check_at or (due or '2026-10-30') + 'T07:30:00+00:00', event, 'work', status, card, made, made))

    def snoozed_card(self, title, times=2):
        sid = self.store.suggest('s-' + title, title, 'Body.', [self.mail_event])['id']
        for i in range(times):
            self.store.decide(sid, 'snooze', '', f'{sid}-snooze-{i}', 'telegram')
            if i < times - 1:
                self.store.decide(sid, 'accept', '', f'{sid}-back-{i}', 'telegram')  # Unsnooze, then snoozed again
        return sid

    def send(self):
        """The recap as sent to Telegram: one message (555)."""
        sent = []
        with patch_everywhere(machine_delivery_telegram, 'telegram_request', side_effect=lambda config, args: sent.append(args) or {'messageId': str(555 + len(sent) - 1)}):
            self.assertEqual(self.app.recap_step(current=dt.datetime.fromisoformat(FRIDAY)), 'sent')
        self.assertEqual([m['action'] for m in sent], ['send'])
        return sent

    def test_no_recap_on_the_day_it_was_set_up_nor_at_night(self):
        friday = dt.datetime.fromisoformat(FRIDAY)
        none = lambda *a: self.fail('nothing to tell yet')
        with self.store.connect() as db:
            db.execute("UPDATE milestones SET at=? WHERE name='tracking_since'", ((friday - dt.timedelta(hours=1)).isoformat(),))
        self.assertIsNone(self.app.recap_step(current=friday, sender=none))
        with self.store.connect() as db:
            db.execute("UPDATE milestones SET at=? WHERE name='tracking_since'", ((friday - dt.timedelta(days=2)).isoformat(),))
        night = friday.astimezone(timeutil.local_tz()).replace(hour=23, minute=30)
        self.assertIsNone(self.app.recap_step(current=night.astimezone(dt.timezone.utc), sender=none))
        self.send()

    def send_before(self):
        """A recap as sent before the page: each choice was its own message (556, 557, ...) with its own buttons."""
        self.send()
        with self.store.connect() as db:
            db.execute('UPDATE recaps SET page=NULL')
            db.execute('UPDATE recap_items SET message_id=CAST(555+n AS TEXT)')

    def decide(self, item, choice, decision='dashboard:1'):
        with patch_everywhere(machine_delivery_telegram, 'telegram_request', side_effect=AssertionError('the message stays as it went')), \
                patch.object(threading, 'Thread', side_effect=lambda target, args, daemon: type('T', (), {'start': lambda s: target(*args)})()):
            return self.app.action('recap_decide', {'id': item, 'choice': choice, 'decision_id': decision}, owner_dashboard=True)

    def page(self):
        return self.app.action('recap_page', {}, owner_dashboard=True)

    @staticmethod
    def labels(message):
        return [[b['label'] for b in r['buttons']] for r in message['presentation']['blocks'] if r['buttons']]

    def tap(self, item, choice, message_id=None, decision='telegram:1'):
        message_id = message_id or next(i['message_id'] for i in self.items() if i['id'] == item)
        with patch_everywhere(machine_delivery_telegram, 'telegram_request', side_effect=lambda config, args: self.edits.append(args) or {'messageId': args.get('messageId')}), \
                patch.object(threading, 'Thread', side_effect=lambda target, args, daemon: type('T', (), {'start': lambda s: target(*args)})()):
            return self.app.action('recap_decide', {'id': item, 'choice': choice, 'source': 'telegram', 'message_id': message_id, 'decision_id': decision})

    def items(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT * FROM recap_items ORDER BY n')]

    def test_week_ahead_has_meetings_with_people_and_their_prep(self):
        def meeting(source_id, title, at, **meta):
            return {'account_id': 'cal', 'source_id': source_id, 'kind': 'calendar.event', 'occurred_at': at, 'title': title, 'body': '', 'deleted': False,
                    'metadata': {'attendees': [{'email': 'owner@example.com', 'self': True, 'responseStatus': meta.pop('me', 'accepted')}, {'email': 'pat@acme.example'}], **meta}}
        self.store.commit_page('cal', {}, [meeting('b', 'Board meeting', '2026-10-28T08:00:00+00:00'),
                                           meeting('w', 'Weekly one-on-one', '2026-10-27T08:00:00+00:00', recurring_event_id='r1'),
                                           meeting('d', 'Declined lunch', '2026-10-27T11:00:00+00:00', me='declined'),
                                           meeting('n', 'Next month', '2026-11-20T08:00:00+00:00'),
                                           meeting('t', 'Team offsite', '2026-10-29T08:00:00+00:00', ical_uid='u1')])
        # A partner's calendar shared with the owner: there 'self' is the partner. Their own appointments aren't the owner's;
        # one the owner is invited to is, and shows once next to the owner's own copy.
        shared = lambda source_id, title, at, guests, **meta: {'account_id': 'cal', 'source_id': source_id, 'kind': 'calendar.event', 'occurred_at': at,
            'title': title, 'body': '', 'deleted': False, 'metadata': {'access': 'shared_read_only', 'credential_account': 'owner@example.com',
            'attendees': [{'email': 'partner@example.com', 'self': True, 'responseStatus': 'accepted'}, *guests], **meta}}
        self.store.commit_page('cal', {}, [shared('s1', 'Dentist with Robin', '2026-10-27T13:00:00+00:00', [{'email': 'dentist@example.com'}]),
                                           shared('s2', 'Team offsite', '2026-10-29T08:00:00+00:00', [{'email': 'owner@example.com', 'responseStatus': 'accepted'}, {'email': 'pat@acme.example'}], ical_uid='u1'),
                                           shared('s3', 'Parents evening', '2026-10-30T16:00:00+00:00', [{'email': 'owner@example.com', 'responseStatus': 'needsAction'}, {'email': 'school@example.com'}])])
        with self.store.connect() as db:
            board = db.execute("SELECT id FROM events WHERE source_id='b'").fetchone()[0]
        prep = self.store.suggest('prep', 'Prep notes for the board', 'Body.', [board])['id']
        text = machine_app_recap.weekly_recap(self.store, self.config, dt.datetime.fromisoformat(FRIDAY))
        self.assertIn(f'**Next week**\n• Wed 09:00: [Board meeting](https://m.example/assistant/#recap:meeting:card={prep})', text)
        self.assertEqual(text.count('Team offsite'), 1)
        self.assertIn('• Fri 17:00: [Parents evening](https://m.example/assistant/#recap:meeting:calendar)', text)
        for routine in ('Weekly one-on-one', 'Declined lunch', 'Next month', 'Dentist with Robin'):
            self.assertNotIn(routine, text)

    def test_new_people_by_name_only(self):
        with self.store.connect() as db:
            for node, name, org in (('email:lena@aliru.example', 'Lena Zwick', 'org:aliru.example'), ('email:support@codehubsupport.example', 'CodeHub', 'org:codehubsupport.example'),
                                    ('email:dana@bounce.example', 'dana@bounce.example', 'org:bounce.example'), ('email:zeb@clickup.example', 'Zeb', 'org:clickup.example')):
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,gap_days,quiet,trend,info) VALUES(?,'person',?,1,?,2,NULL,0,0,?)",
                           (node, name, ago(2), json.dumps({'org': org})))
            db.execute("INSERT OR REPLACE INTO graph_state(id,built_at,signals,took_ms) VALUES(1,?,10,1)", (FRIDAY,))
        rows = machine_app_recap.weekly_recap_message(self.store, self.config, dt.datetime.fromisoformat(FRIDAY))['view']['rows']
        self.assertEqual([(r['title'], [i['text'] for i in r['items']]) for r in rows], [('New people', ['Lena Zwick', 'Zeb'])])  # no address, no company desk

    def test_no_brief_ever_shows_a_cost(self):
        # The recap may go to anyone with a Machine: what it reviewed, never an API price estimate, on Telegram or the push.
        self.snoozed_card('Pay the painter', 3)
        self.assertNotRegex(machine_app_recap.weekly_recap(self.store, self.config, dt.datetime.fromisoformat(FRIDAY)), r'[$€]|list price|subscription')
        self.assertNotIn('assistant_token_usage', (Path(__file__).resolve().parent.parent / 'assistant.py').read_text())  # gone, not just unused
        sent = self.send()
        self.assertFalse([m for m in sent if '$' in m['message'] or 'price' in m['message']])

    def test_group_chats_of_friends_and_family_are_never_offered_as_noise(self):
        def chat(chat_id, name, n, senders, mine=0):
            return [{'account_id': 'wa', 'source_id': f'{chat_id}-{i}', 'kind': 'whatsapp.message', 'occurred_at': ago(5), 'title': 'x', 'body': 'y',
                     'metadata': {'chat_id': chat_id, 'chat_name': name, **({'from_me': True} if i < mine else {'sender_id': f'{chat_id}-s{i % senders}'})},
                     'deleted': False} for i in range(n)]
        self.store.commit_page('wa', {}, chat('9@g.us', 'Weekend crew', 40, 12, mine=3)  # the owner writes in it: their own chat
                               + chat('8@g.us', 'Cousins', 40, 5)  # a handful of people: a circle, even when the owner only reads
                               + chat('7@g.us', 'Street announcements', 25, 20))  # many people, the owner never writes: a feed
        items = machine_app_recap.weekly_recap_message(self.store, self.config, dt.datetime.fromisoformat(FRIDAY))['items']
        self.assertEqual([i['line'] for i in items], ['School parents (Phone WhatsApp): 30 messages, no to-dos', 'Street announcements (Phone WhatsApp): 25 messages, no to-dos'])

    def test_cards_snoozed_again_and_again_drop_do_it_now_or_keep(self):
        self.edits = []
        drop, now, keep = (self.snoozed_card(t, n) for t, n in (('Share the tow-bar cost', 4), ('Pay the painter', 3), ('Book the dentist', 2)))
        with self.store.connect() as db:  # no busy source in the way: three choices at most
            db.execute("DELETE FROM events WHERE account_id='wa'")
        self.send_before()
        items = {i['ref']: i for i in self.items() if i['kind'] == 'snoozed'}
        self.assertEqual([items[x]['message_id'] for x in (drop, now, keep)], ['556', '557', '558'])
        with self.store.connect() as db:
            status = lambda sid: db.execute('SELECT status FROM suggestions WHERE id=?', (sid,)).fetchone()[0]
            self.assertEqual([status(x) for x in (drop, now, keep)], ['snoozed'] * 3)  # nothing changed by sending it
        self.assertEqual(self.tap(items[drop]['id'], 'drop')['status'], 'dropped')
        self.assertEqual(self.tap(items[now]['id'], 'now', decision='telegram:2')['status'], 'started')
        self.assertEqual(self.tap(items[keep]['id'], 'keep', decision='telegram:3')['status'], 'kept')
        with self.store.connect() as db:
            status = lambda sid: db.execute('SELECT status FROM suggestions WHERE id=?', (sid,)).fetchone()[0]
            self.assertEqual([status(x) for x in (drop, now, keep)], ['rejected', 'accepted', 'snoozed'])
            self.assertEqual(db.execute('SELECT count(*) FROM action_jobs').fetchone()[0], 0)  # Do it prepares; nothing is sent
        self.assertEqual([(e['messageId'], e['message'].split(' · ')[-1], self.labels(e)) for e in self.edits],
                         [('556', '**Not needed**', []), ('557', '**Started**', []), ('558', '**Kept**', [])])  # each edit on its own message
        with self.assertRaisesRegex(ValueError, 'not the recap'):
            self.tap(items[now]['id'], 'keep', message_id='556', decision='telegram:5')  # another choice's message
        with self.store.connect() as db:
            db.execute('DELETE FROM recaps')
        self.assertEqual(machine_app_recap.weekly_recap_message(self.store, self.config, dt.datetime.fromisoformat(FRIDAY))['items'], [])  # kept until snoozed again

    def test_taps_come_only_from_telegram_on_that_message(self):
        self.edits = []
        self.send_before()
        item = self.items()[0]
        with self.assertRaisesRegex(ValueError, 'come from the recap message'):
            self.app.action('recap_decide', {'id': item['id'], 'choice': 'filter', 'source': 'assistant'})
        with self.assertRaisesRegex(ValueError, 'Unknown choice'):
            self.tap(item['id'], 'drop')
        self.assertIn('recap_decide', machine_actions.OWNER_ACTIONS)  # the plugin's owner key, never the API token alone

    def test_without_telegram_the_push_leads_with_what_needs_the_owner(self):
        self.promise('mine', 'Alex', 'send the Q3 deck', due='2026-10-20')
        self.app.config['telegram_owner'] = ''
        pushed = []
        with self.store.connect() as db:
            db.execute("INSERT INTO push_subscriptions(endpoint,p256dh,auth,created_at) VALUES('https://push.example/1','k','a',?)", (FRIDAY,))
        with patch_everywhere(machine_delivery_push, 'push_node', side_effect=lambda config, request: pushed.append(request) or {'results': []}), \
                patch_everywhere(machine_delivery_telegram, 'telegram_request', side_effect=AssertionError('no Telegram')):
            self.assertEqual(self.app.recap_step(current=dt.datetime.fromisoformat(FRIDAY)), 'sent')
        self.assertEqual(pushed[0]['payload']['body'], 'No to-dos done this week.\n• Promised Alex: send the Q3 deck, promised for Tue, Oct 20')
        self.assertEqual(pushed[0]['payload']['url'], 'https://m.example/assistant/#recap')
        self.assertEqual([c['title'] for c in self.page()['choices']], ['School parents'])  # its choices are on the page, without Telegram too

    def test_careful_keeps_the_week_out_of_the_push(self):
        self.promise('mine', 'Alex', 'send the Q3 deck', due='2026-10-20')
        self.app.config['telegram_owner'], pushed = '', []
        with self.store.connect() as db:
            security_levels.set_pref(db, 'notify_text', 'off')
            db.execute("INSERT INTO push_subscriptions(endpoint,p256dh,auth,created_at) VALUES('https://push.example/1','k','a',?)", (FRIDAY,))
        with patch_everywhere(machine_delivery_push, 'push_node', side_effect=lambda config, request: pushed.append(request) or {'results': []}):
            self.assertEqual(self.app.recap_step(current=dt.datetime.fromisoformat(FRIDAY)), 'sent')
        self.assertEqual((pushed[0]['payload']['title'], pushed[0]['payload']['body']), ('Your week', 'Tap to open.'))

    def test_the_page_has_the_week_and_its_choices_and_the_message_none(self):
        card = self.snoozed_card('Order new business cards', 3)
        [message] = self.send()
        self.assertEqual(self.labels(message), [])
        for text in ('School parents', 'business cards'):
            self.assertNotIn(text, message['message'])
        page = self.page()
        self.assertEqual((page['week'], page['lead'], page['span']), ('2026-W43', 'Your first week: I found 1 to-do for you.', 'Oct 16–23'))
        self.assertEqual([(c['kind'], c['title'], c['said'], c['status'], c.get('card')) for c in page['choices']],
                         [('noise', 'School parents', '30 messages, no to-dos', 'open', None), ('snoozed', 'Order new business cards', 'snoozed 3 times', 'open', card)])
        noise, snoozed = (c['id'] for c in page['choices'])
        self.assertEqual(self.decide(noise, 'filter')['status'], 'filtered')
        self.assertEqual(json.loads(self.path.read_text())['accounts'][0]['exclude'], [{'chats': ['123@g.us']}])
        self.assertEqual(self.store.exclusions['wa'], [{'chats': ['123@g.us']}])  # new messages from it are skipped from now on
        self.assertEqual(self.decide(noise, 'keep', 'dashboard:2').get('reason'), 'Already done: no longer checked.')
        self.assertTrue(self.decide(noise, 'filter')['duplicate'])  # a replayed press
        self.assertEqual(self.decide(noise, 'undo', 'dashboard:3')['status'], 'open')
        self.assertEqual(json.loads(self.path.read_text())['accounts'][0]['exclude'], [])
        self.assertEqual(self.decide(noise, 'keep', 'dashboard:4')['status'], 'kept')
        self.assertEqual(self.decide(snoozed, 'drop', 'dashboard:5')['status'], 'dropped')
        self.assertEqual([c['status'] for c in self.page()['choices']], ['kept', 'dropped'])
        with self.store.connect() as db:
            self.assertEqual([r[0] for r in db.execute("SELECT text FROM rule_changes WHERE kind='filter' ORDER BY id")],
                             ['Filter: School parents (Phone WhatsApp)', 'Removed filter: School parents (Phone WhatsApp)'])
            db.execute('DELETE FROM recaps')
        self.assertEqual(machine_app_recap.weekly_recap_message(self.store, self.config, dt.datetime.fromisoformat(FRIDAY))['items'], [])  # kept: not asked again
        self.assertEqual(self.page(), {})

    def test_only_the_dashboard_reads_the_page_and_counts_taps(self):
        for action, args in (('recap_page', {}), ('recap_tap', {'kind': 'late'})):
            self.assertIn(action, machine_actions.OWNER_ACTIONS)
            self.assertIn(action, machine_actions.DASHBOARD_ACTIONS)
            with self.assertRaisesRegex(ValueError, 'read in the dashboard'):
                self.app.action(action, args)

    def test_a_mail_systems_sender_says_that_bounces_still_count(self):
        self.store.commit_page('work', {}, [
            {'account_id': 'work', 'source_id': f'dsn{i}', 'kind': 'gmail.message', 'occurred_at': ago(1), 'title': 'Delivery report', 'body': 'Delivery status.',
             'metadata': {'from': 'postmaster@example.com'}, 'deleted': False} for i in range(20)])
        self.send()
        self.assertEqual({c['title']: c['note'] for c in self.page()['choices']},
                         {'School parents': '', 'postmaster@example.com': 'Delivery failures are still noticed.'})

    def test_it_comes_by_default_and_not_once_the_owner_turned_it_off(self):
        # Every install wrote enabled: false before (config.example.json): no choice, so it comes, and the recaps table fills
        for written in (None, {'enabled': False, 'weekday': 5, 'at': '16:00'}):
            self.app.config['weekly_recap'] = written
            if written is None:
                del self.app.config['weekly_recap']
            with self.store.connect() as db:
                db.execute('DELETE FROM recaps')
            self.send()
            with self.store.connect() as db:
                self.assertEqual([tuple(r) for r in db.execute('SELECT week,status FROM recaps')], [('2026-W43', 'sent')])
        self.assertFalse(self.app.recap_set_action('recap_set', {'on': False}, True)['on'])  # the owner's own choice
        with self.store.connect() as db:
            db.execute('DELETE FROM recaps')
        self.assertIsNone(self.app.recap_step(current=dt.datetime.fromisoformat(FRIDAY), sender=lambda *a: self.fail('turned off')))
        self.assertFalse(json.loads(self.path.read_text())['weekly_recap']['enabled'])

    def mailed(self, prefs=None, careful=False, flag=True):
        """recap_step without Telegram, with a stand-in for the control plane's mailer: what it was handed."""
        if not self.store.promises(7):
            self.promise('mine', 'Alex', 'send the Q3 deck', due='2026-10-26')
        self.app.config.update(telegram_owner='', recap_email=flag)
        with self.store.connect() as db:
            for kind_channel, on in (prefs or {}).items():
                notify.set_pref(db, *kind_channel, on)
            if careful:
                security_levels.set_pref(db, 'notify_text', 'off')
        mails = []
        self.app.notify_mail_target = lambda: ('https://cloud.example/api', 'token')
        with patch_everywhere(machine_delivery_push, 'push_node', side_effect=lambda config, request: {'results': []}), \
                patch_everywhere(machine_delivery_telegram, 'telegram_request', side_effect=AssertionError('no Telegram')):
            status = self.app.recap_step(current=dt.datetime.fromisoformat(FRIDAY),
                                         mail=lambda url, token, subject, text, delivery=None: mails.append((subject, text, delivery)) or True)
        self.assertEqual(status, 'sent')
        return mails

    def test_it_comes_by_email_too_when_the_owners_email_notifications_are_on(self):
        [(subject, text, delivery)] = self.mailed()
        self.assertEqual((subject, delivery), ('A quiet week, and nothing is due or late.', machine_app_recap.recap_delivery('2026-W43')))
        self.assertTrue(text.startswith(subject + '\n\nNext week: [Promised Alex: send the Q3 deck](https://m.example/assistant/#recap:promised:promise/'), text)
        self.assertTrue(text.endswith('\n\nSee the whole week: https://m.example/assistant/#recap'), text)  # its button
        self.assertNotIn('**', text)

    def test_no_email_for_a_week_with_nothing_to_tell(self):
        self.app.config['recap_email'] = True
        self.app.notify_mail_target = lambda: ('https://cloud.example/api', 'token')
        view = machine_app_recap.weekly_recap_message(self.store, self.config, dt.datetime.fromisoformat(FRIDAY))['view']
        self.assertTrue(view['empty'])
        self.assertFalse(self.app.recap_mail(view, '2026-W43', mail=lambda *args, **kw: self.fail('only a button')))

    def test_no_email_when_email_is_off_or_careful(self):
        self.assertEqual(self.mailed({('digest', 'email'): False}), [])
        with self.store.connect() as db:
            db.execute('DELETE FROM recaps')
        self.assertEqual(self.mailed({('digest', 'email'): True}, careful=True), [])  # the text would pass the mailer in the clear

    def test_the_email_counts_when_telegram_did_not_take_it(self):
        mails = []
        self.promise('mine', 'Alex', 'send the Q3 deck', due='2026-10-26')
        self.app.config['recap_email'] = True
        self.app.notify_mail_target = lambda: ('https://cloud.example/api', 'token')
        with patch_everywhere(machine_delivery_telegram, 'telegram_request', side_effect=machine_delivery_telegram.DeliveryNotSent('delivery_not_admitted')):
            self.assertEqual(self.app.recap_step(current=dt.datetime.fromisoformat(FRIDAY), mail=lambda *args, **kw: mails.append(args) or True), 'sent')
        self.assertEqual(len(mails), 1)
        self.assertIsNone(self.app.recap_step(current=dt.datetime.fromisoformat(FRIDAY), mail=lambda *args, **kw: self.fail('once a week')))

    def test_the_mailer_takes_its_id_and_one_week_has_one(self):
        week = machine_app_recap.recap_delivery('2026-W43')
        self.assertTrue(re.fullmatch(r'[0-9a-f]{32}', week))  # the control plane's own check (its notify_mail.send)
        self.assertEqual(week, machine_app_recap.recap_delivery('2026-W43'))
        self.assertNotEqual(week, machine_app_recap.recap_delivery('2026-W44'))
        self.assertNotEqual(week, notify.digest_delivery('2026-W43'))

    def test_no_email_without_the_flag(self):
        self.assertEqual(self.mailed(flag=False), [])
        with self.store.connect() as db:
            db.execute('DELETE FROM recaps')
        del self.app.config['recap_email']
        self.app.notify_mail_target = lambda: self.fail('off by default')
        self.assertFalse(self.app.recap_mail({'empty': False, 'lead': 'x'}, '2026-W43', mail=lambda *args, **kw: self.fail('off by default')))

    def test_one_email_a_week_also_when_the_mailer_refused_the_first_try(self):
        self.promise('mine', 'Alex', 'send the Q3 deck', due='2026-10-26')
        self.app.config['recap_email'] = True
        self.app.notify_mail_target = lambda: ('https://cloud.example/api', 'token')
        ids, answers = [], [False, True]
        with patch_everywhere(machine_delivery_telegram, 'telegram_request', side_effect=machine_delivery_telegram.DeliveryNotSent('delivery_not_admitted')):
            step = lambda: self.app.recap_step(current=dt.datetime.fromisoformat(FRIDAY), mail=lambda *args, delivery: ids.append(delivery) or answers.pop(0))
            self.assertEqual([step(), step(), step()], ['not_sent', 'sent', None])
        self.assertEqual(ids, [machine_app_recap.recap_delivery('2026-W43')] * 2)

    def test_a_refused_email_says_why_in_the_log(self):
        self.app.config['recap_email'] = True
        self.app.notify_mail_target = lambda: ('https://cloud.example/api', 'token')
        refused = urllib.error.HTTPError('https://cloud.example/api/notify-mail', 400, 'Bad Request', {}, io.BytesIO(b'{"error":"delivery is not valid"}'))
        with patch.object(notify.urllib.request, 'urlopen', side_effect=refused) as opened, self.assertLogs('personal-assistant', 'WARNING') as log:
            post = lambda *args, **kw: notify.mail(*args, **kw, opener=opened)
            view = {'empty': False, 'quiet': True, 'lead': 'One', 'needs': [], 'next': []}
            self.assertFalse(self.app.recap_mail(view, '2026-W43', mail=post))
        self.assertIn('notify mail status=400 reason=delivery_is_not_valid', '\n'.join(log.output))
        self.assertIn('recap email not sent week=2026-W43', '\n'.join(log.output))

    def test_a_recap_sent_before_keeps_its_numbered_buttons(self):
        # Sent by an older version: the choices are lines in the recap, their buttons under it. A tap still works there.
        self.edits = []
        with self.store.connect() as db:
            db.execute("INSERT INTO recaps(week,status,created_at,text,message_id) VALUES('2026-W43','sent',?,?,'444')",
                       (FRIDAY, '**Busy without results**\n1. School parents (Phone WhatsApp): 30 this week, no to-dos\nNothing changes until you tap.'))
            db.execute("INSERT INTO recap_items(id,week,n,kind,ref,line,data,status) VALUES('r_0123456789ab','2026-W43',1,'noise','wa',?,?,'open')",
                       ('1. School parents (Phone WhatsApp): 30 this week, no to-dos', json.dumps({'account': 'wa', 'rule': {'chats': ['123@g.us']}, 'label': 'School parents'})))
        self.assertEqual(self.tap('r_0123456789ab', 'filter', message_id='444')['status'], 'filtered')
        edit = self.edits.pop()
        self.assertEqual(edit['messageId'], '444')
        self.assertIn('1. School parents (Phone WhatsApp): 30 this week, no to-dos · **Filtered**', edit['message'])
        self.assertEqual(self.labels(edit), [['Undo 1']])

    def test_a_failed_goal_read_leaves_the_recap_and_choices_alone(self):
        with patch.object(goals, 'neglected', side_effect=sqlite3.OperationalError), self.assertLogs('personal-assistant', 'WARNING') as log:
            sent = self.send()
        self.assertNotIn('on your goal:', sent[0]['message'])
        self.assertEqual(self.page()['choices'][0]['title'], 'School parents')
        self.assertIn('goals recap read error=OperationalError', '\n'.join(log.output))

    def test_a_failed_goal_nudge_write_leaves_the_recap_sent(self):
        with patch.object(goals, 'neglected', return_value={'id': 1, 'text': 'Run a marathon'}), \
                patch.object(goals, 'nudged', side_effect=sqlite3.OperationalError), self.assertLogs('personal-assistant', 'WARNING') as log:
            sent = self.send()
        self.assertIn('Run a marathon', sent[0]['message'])
        self.assertEqual(self.page()['choices'][0]['title'], 'School parents')
        self.assertIn('goals recap write error=OperationalError', '\n'.join(log.output))
        with self.store.connect() as db:
            self.assertEqual(tuple(db.execute('SELECT status,message_id FROM recaps').fetchone()), ('sent', '555'))

if __name__ == '__main__':
    unittest.main()
