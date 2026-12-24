"""Messenger and Instagram chats from the phone's notifications (machine/sources/phone_threads.py) and their answers
through the notification (machine/sending/phone_reply.py): off without the flag; each message once however often its
notification shows; the owner's own as theirs; a code never kept; an answer only while the notification shows, handed
to the phone once, and sent only when the phone says the app took it."""
import json
from pathlib import Path
import tempfile
import threading
import time
import unittest

import machine.main as machine_main
import next_actions
from machine.graph import card_lead, core as graph
from machine.owner_error import OwnerError
from machine.sending import phone_reply
from machine.shared_graph import private
from machine.sources import phone_app, phone_chats, phone_threads
from pinned import pinned
import test_todo_about

NOW = '2026-11-30T12:00:00+00:00'
AT = 1_796_040_000_000  # 2026-11-30T11:20:00Z
ACCOUNT = {'id': 'phone', 'service': 'android', 'transport': phone_app.TRANSPORT, 'boundary': 'personal:phone'}
ON = {'accounts': [ACCOUNT], phone_threads.FLAG: True}
OFF = {'accounts': [ACCOUNT]}
MESSENGER, INSTAGRAM = phone_threads.APPS


def said(text, at=AT, sender='Sam Lee', mine=False, **extra):
    return {'text': text, 'at_ms': at, 'mine': mine, **({} if mine else {'sender': sender}), **extra}


def note(*messages, package=MESSENGER, key='k1', at=AT, name='Sam Lee', conversation='t_1', group=False, can_reply=True, **extra):
    return {'key': key, 'package': package, 'posted_at_ms': at, 'change': 'posted', 'title': name, 'text': messages[-1]['text'] if messages else '',
            'category': 'msg', 'chat': {**({'id': conversation} if conversation else {}), 'name': name, 'group': group,
                                        'can_reply': can_reply, 'messages': list(messages)}, **extra}


def gone(key='k1', at=AT + 60_000, package=MESSENGER):
    return {'key': key, 'package': package, 'posted_at_ms': at, 'change': 'removed', 'category': 'msg'}


class People(unittest.TestCase):
    def test_a_chat_is_the_person_a_plain_notification_of_the_app_is(self):
        """Both ways in give one person in the Graph, never two."""
        plain = phone_chats.chat({'package_name': MESSENGER, 'category': 'msg'}, 'Sam Lee', 'see you at 8')
        them = {'chat_id': 'pn:1', 'chat_kind': 'dm', 'chat_name': 'Sam Lee', 'from': 'Sam Lee', 'from_me': False}
        mine, group = {**them, 'from': 'You', 'from_me': True}, {**them, 'chat_kind': 'group', 'chat_name': 'Team Lunch'}
        touches = lambda m: graph.touches('messenger.message', m, graph.Owner({}), ())  # noqa: E731
        self.assertEqual(touches(them), [('app:messenger:sam-lee', 'Sam Lee', graph.WEIGHTS['them'], 'them')])
        self.assertEqual(touches(them)[0][0], phone_chats.identifier(plain))
        self.assertEqual(touches(mine), [('app:messenger:sam-lee', 'Sam Lee', graph.WEIGHTS['owner'], 'owner')])
        self.assertEqual(touches(group), [('app:messenger:sam-lee', 'Sam Lee', 0.1, 'seen')])
        self.assertEqual(touches({**group, 'from': 'You', 'from_me': True}), [], 'their own message in a group is about nobody')
        self.assertEqual(touches({**them, 'from': 'Sam', 'chat_name': 'Sam'}), [], 'a first name is anyone')
        self.assertEqual(card_lead.lead_identifiers('messenger.message', mine), ['app:messenger:sam-lee'])


class SameName(test_todo_about.Base):
    def chat(self, n, key='', name='Sam Lee', mine=False):
        return {'account_id': 'phone', 'source_id': f'chat:{n}', 'kind': 'messenger.message', 'occurred_at': test_todo_about.tg.at(n), 'title': name, 'body': 'Hi',
                'deleted': False, 'metadata': {'chat_id': f'pn:{key or n}', 'chat_name': name, 'chat_kind': 'dm', 'from': 'You' if mine else name, 'from_me': mine,
                                               **({'chat_with': key} if key else {}), **({'sender_key': key} if key and not mine else {})}}

    def test_two_people_of_one_name_stay_two_when_the_app_tells_them_apart(self):
        one, two = 'a' * 32, 'b' * 32
        self.add(self.chat(1, one), self.chat(2, one, mine=True), test_todo_about.note(3, 'Sam Lee', 'hello there'))
        self.build()
        sam = [ids for ids in self.people().values() if any('sam-lee' in i for i in ids)]
        self.assertEqual([sorted(ids) for ids in sam], [['app:messenger:sam-lee', 'app:messenger:sam-lee~' + 'a' * 12]], 'one id, and a plain notification: one person')
        self.add(self.chat(4, two))
        self.build()
        apart = [ids for ids in self.people().values() if any('~' in i for i in ids)]
        self.assertEqual(sorted(i for ids in apart for i in ids if '~' in i), ['app:messenger:sam-lee~' + 'a' * 12, 'app:messenger:sam-lee~' + 'b' * 12])
        self.assertEqual(len(apart), 2)

    def test_without_ids_one_name_is_one_person(self):
        self.add(self.chat(1), self.chat(2))
        self.build()
        self.assertEqual(len([ids for ids in self.people().values() if any('sam-lee' in i for i in ids)]), 1)


class Phone(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite3', protect=True)
        self.limits = phone_app.Limits()
        self.device, self.token = phone_app.register(self.store, 'Moto G')
        self.outbox = phone_reply.PhoneOutbox()
        before = phone_reply.OUTBOX
        phone_reply.OUTBOX = self.outbox
        self.addCleanup(setattr, phone_reply, 'OUTBOX', before)

    def upload(self, *notes, config=ON, **more):
        more.setdefault('replies', 'on')  # the owner said yes to chats on this phone
        with pinned(NOW):
            answer = phone_app.accept(self.store, config, self.token, json.dumps({'notifications': list(notes), **more}).encode(), self.limits)
            phone_app.sync_android_app(self.store, config, ACCOUNT)
        return answer

    def kept(self):
        return sorted(self.store.events([ACCOUNT['id']]), key=lambda e: (e['occurred_at'], e['id']))

    def bodies(self):
        return [e['body'] for e in self.kept()]


class Chats(Phone):
    def test_without_the_flag_a_chat_is_the_plain_notification_it_always_was(self):
        self.upload(note(said('Lunch?')), config=OFF, replies='on')
        with pinned('2026-11-30T12:05:00+00:00'):
            phone_app.sync_android_app(self.store, OFF, ACCOUNT)
        self.assertEqual([(e['kind'], e['body']) for e in self.kept()], [('android.notification', 'Sam Lee - Lunch?')])

    def test_each_message_comes_in_once_with_who_wrote_it(self):
        self.upload(note(said('Lunch?')))
        self.upload(note(said('Lunch?'), said('At noon', at=AT + 1000, mine=True), said('Great', at=AT + 2000), at=AT + 2000))
        rows = self.kept()
        self.assertEqual([(e['body'], e['metadata']['from'], e['metadata']['from_me']) for e in rows],
                         [('Lunch?', 'Sam Lee', False), ('At noon', 'You', True), ('Great', 'Sam Lee', False)])
        self.assertEqual({e['kind'] for e in rows}, {'messenger.message'})
        self.assertEqual(len({e['metadata']['chat_id'] for e in rows}), 1)
        self.assertEqual({e['version'] for e in rows}, {1})

    def test_a_phone_that_says_off_has_no_messages_taken(self):
        """Also when its queue still held them: off means off."""
        for replies in ('off', None):
            with self.subTest(replies=replies):
                self.upload(note(said('Lunch?')), replies=replies)
                with pinned('2026-11-30T12:05:00+00:00'):
                    phone_app.sync_android_app(self.store, ON, ACCOUNT)
                self.assertEqual([e['kind'] for e in self.kept()], ['android.notification'])

    def test_the_answer_says_whether_chats_are_wanted(self):
        self.assertEqual(self.upload().get('chats'), 'on')
        self.assertNotIn('chats', self.upload(config=OFF))  # the phone stops sending lists until it says so again

    def test_instagram_and_a_group(self):
        self.upload(note(said('Photos soon', sender='Ana Diaz'), said('Yes!', sender='Sam Lee', at=AT + 1), package=INSTAGRAM, name='Trip', group=True))
        rows = self.kept()
        self.assertEqual([(e['kind'], e['title'], e['metadata']['from'], e['metadata']['chat_kind']) for e in rows],
                         [('instagram.message', 'Trip', 'Ana Diaz', 'group'), ('instagram.message', 'Trip', 'Sam Lee', 'group')])

    def test_its_words_wait_sealed(self):
        body = json.dumps({'notifications': [note(said('Lunch?', sender_key='user:77'))], 'replies': 'on'}).encode()
        phone_app.accept(self.store, ON, self.token, body, self.limits)
        with self.store.connect() as db:
            raw = db.execute('SELECT payload FROM android_inbox').fetchone()[0]
        self.assertTrue(json.loads(raw)['chat'].startswith('mci1:'))
        self.assertNotIn('Lunch', raw)
        self.assertNotIn('user:77', raw)

    def test_a_code_in_a_chat_is_never_kept(self):
        self.upload(note(said('Your verification code is 482913'), said('Got it?', at=AT + 1)))
        self.assertEqual(self.bodies(), ['Got it?'])

    def test_a_message_kept_as_a_plain_notification_is_not_kept_twice(self):
        for n, line in enumerate(('', 'sam.account')):
            with self.subTest(account_line=line):
                first, second = f'Lunch {n}?', f'Or dinner {n}?'
                at = AT + n * 10_000
                plain = {k: v for k, v in note(said(first), key=f'k{n}', at=at).items() if k != 'chat'}
                self.upload({**plain, **({'sub_text': line} if line else {})}, config=OFF)
                with pinned('2026-11-30T12:05:00+00:00'):
                    phone_app.sync_android_app(self.store, OFF, ACCOUNT)
                before = self.bodies()
                self.assertTrue(any(first in b for b in before))
                self.upload(note(said(first, at=at), said(second, at=at + 1000), key=f'k{n}', at=at + 1000))
                self.assertEqual(sorted(self.bodies()), sorted([*before, second]))

    def test_a_malformed_chat_comes_in_as_a_plain_notification(self):
        for chat in ({'messages': 'x'}, {'messages': [{'text': 'x', 'at_ms': 'soon', 'mine': False}]}, [1]):
            with self.subTest(chat=chat):
                entry = phone_app.envelope(self.device, {**note(said('Hi')), 'chat': chat}, chats=True)
                self.assertNotIn('chat', entry)

    def test_one_notification_key_for_two_people_stays_two_chats(self):
        self.upload(note(said('From Sam'), conversation=None))
        self.upload(note(said('From Ana', sender='Ana Diaz', at=AT + 5), conversation=None, name='Ana Diaz', at=AT + 5))
        self.assertEqual(len({e['metadata']['chat_id'] for e in self.kept()}), 2)

    def test_the_ids_the_phone_works_out_too(self):
        # PhoneChatsTest.java has the same two
        self.assertEqual(phone_threads.chat_id(MESSENGER, 'ph_0123456789abcdef', '0|k', 't_1', 'Sam Lee'), IDS[0])
        self.assertEqual(phone_threads.chat_id(MESSENGER, 'ph_0123456789abcdef', '0|k', '', 'Zoë 🙂'), IDS[1])

    def test_never_in_what_a_work_fleet_is_shared(self):
        self.assertFalse(set(phone_threads.KINDS) & set(private.ITEM_KINDS))


class Replies(Phone):
    def setUp(self):
        super().setUp()
        self.upload(note(said('Lunch?')), replies='on')
        self.chat = self.kept()[0]['metadata']['chat_id']
        self.action = {'kind': 'messenger', 'account_id': 'phone', 'chat_id': self.chat, 'body': 'Noon works', 'to_name': 'Sam Lee',
                       'answers': {'at_ms': AT, 'sender': ''}}
        self.woken = 0

    def wake(self):
        self.woken += 1

    def transport(self, config=ON):
        return phone_reply.PhoneReplyTransport(config, self.store, self.wake, self.outbox)

    def blocked(self, config=ON):
        with self.assertRaises(OwnerError) as caught:
            self.transport(config).preflight(self.action)
        return str(caught.exception)

    def sent(self, outcome):
        """The send's result, with a phone that takes the reply and says `outcome` (None: it never answers)."""
        transport, got = self.transport(), {}
        transport.preflight(self.action)
        transport.WAIT = 5 if outcome else 0.6
        run = threading.Thread(target=lambda: got.update(result=transport.send(self.action, {'id': 'job-1'})))
        run.start()
        reply = None
        for _ in range(100):
            if reply := self.upload(replies='on').get('reply'):
                break
            time.sleep(0.01)
        self.assertEqual(reply, {'id': 'job-1', 'chat': self.chat, 'body': 'Noon works', 'at_ms': AT, 'sender': ''})
        self.assertNotIn('reply', self.upload(replies='on'))  # handed over once
        if outcome:
            self.upload(replies='on', replied=[{'id': 'job-1', 'outcome': outcome}])
        run.join(10)
        return got['result']

    def test_sent_only_once_the_app_took_it(self):
        self.assertEqual(self.sent('accepted'), {'message_id': 'messenger:job-1'})
        self.assertEqual(self.woken, 1)

    def test_gone_while_it_was_on_its_way(self):
        self.assertEqual(self.sent('gone'), {'rejected': 'gone'})
        self.assertIn('gone from your phone, so this answer can’t go out from here. Nothing was sent.', phone_reply.said('messenger', 'gone'))

    def test_a_phone_that_never_answers_leaves_it_unconfirmed(self):
        self.assertEqual(self.sent(None), {})
        self.assertEqual(self.sent_unsure('unknown'), {})

    def sent_unsure(self, outcome):
        return self.sent(outcome)

    def test_a_phone_that_doesnt_come_is_never_sent(self):
        transport = self.transport()
        transport.WAIT = 0.1
        self.assertEqual(transport.send(self.action, {'id': 'job-2'}), {'rejected': 'offline'})
        self.assertNotIn('reply', self.upload(replies='on'))

    def test_stopped_before_it_goes(self):
        self.assertIsNone(self.transport().preflight(self.action))
        self.assertIn('is off on your phone', self.blocked(OFF))
        self.upload(replies='off')
        self.assertIn('is off on your phone', self.blocked())
        self.upload(replies='on')
        self.upload(gone())
        self.assertIn('is gone from your phone', self.blocked())
        self.assertEqual([e['version'] for e in self.kept()], [1])  # the same message: nothing to review again
        self.upload(note(said('Lunch?'), said('Hello?', at=AT + 90_000), at=AT + 90_000, can_reply=False))
        self.assertIn('can’t be answered from here', self.blocked())
        self.store.phone_revoke(self.device)
        self.assertIn('didn’t respond', self.blocked())

    def test_never_through_another_way_to_send(self):
        self.assertIsInstance(next_actions.ActionTransport('email', 'linkedin', phone=self.transport()).pick(self.action), phone_reply.PhoneReplyTransport)
        for kind in phone_reply.SENDS:
            with self.assertRaises(OwnerError):
                next_actions.ActionTransport('email', 'linkedin').pick({**self.action, 'kind': kind})

    def test_another_phone_never_gets_it(self):
        self.outbox.put(self.device, 'job-3', self.chat, 'Noon works')
        _, token = phone_app.register(self.store, 'Pixel')
        with pinned(NOW):
            answer = phone_app.accept(self.store, ON, token, b'{"notifications":[],"replies":"on"}', self.limits)
        self.assertNotIn('reply', answer)
        self.assertFalse(self.outbox.answer('ph_other', 'job-3', 'accepted'))

    def test_a_reply_says_which_message_it_answers(self):
        """So the phone never puts it in the chat of someone else by that name who took the notification over."""
        self.upload(note(said('And dinner?', at=AT + 1000, sender_key='user:77'), said('Maybe', at=AT + 2000, mine=True), at=AT + 2000), replies='on')
        rows = self.kept()
        with self.store.connect() as db:
            chats = phone_reply.chats(db, json.dumps([e['id'] for e in rows]), lambda kind, m: False)
        action = phone_reply.check({'kind': 'messenger', 'account_id': 'phone', 'chat_id': self.chat, 'body': 'Noon works'}, ON, chats)
        self.assertEqual(action['answers'], {'at_ms': AT + 1000, 'sender': '38a96052046ffe8fc32ef53bdba2d5b3'})  # PhoneChatsTest.java has the same one
        self.assertEqual(action['app_url'], 'https://www.messenger.com/')

    def test_a_draft_answers_only_its_own_chat(self):
        with self.store.connect() as db:
            chats = phone_reply.chats(db, json.dumps([self.kept()[0]['id']]), lambda kind, m: False)
        value = {'kind': 'messenger', 'account_id': 'phone', 'chat_id': self.chat, 'body': ' Noon works '}
        self.assertEqual(phone_reply.check(value, ON, chats)['body'], 'Noon works')
        self.assertEqual(phone_reply.check(value, ON, chats)['to_name'], 'Sam Lee')
        for wrong in ({'chat_id': 'pn:' + '0' * 32}, {'kind': 'instagram'}, {'account_id': 'other'}, {'body': 'x' * 2001}, {'media': 'x'}):
            with self.subTest(wrong=wrong), self.assertRaises(ValueError):
                phone_reply.check({**value, **wrong}, ON, chats)
        with self.assertRaises(ValueError):
            phone_reply.check(value, OFF, chats)


IDS = ('pn:46420d35782728e047c7482d6a5b5a84', 'pn:9c53cc5ad0cadbcced5918642d3201ba')

if __name__ == '__main__':
    unittest.main()
