"""A chat by its name, never its address (machine/sources/chat_names.py), and votes in a poll (whatsapp_polls.py): a name
learned later goes on the older messages of that chat, without a new version or a second review; without one a group is
its members, a person their number; a vote is what was voted, or nothing. Fake names and numbers only."""
import json
from pathlib import Path
import tempfile
import unittest

import machine.main as machine_main
from machine import mail_senders, reactions
from machine.graph import core as graph
from machine.people import follow_ups
from machine.sources import chat_groups, chat_names, signal_chats, whatsapp
from pinned import pinned

ACCOUNT = {'id': 'wa', 'service': 'whatsapp'}
GROUP, OTHER, LID = '120363000000000001@g.us', '120363000000000002@g.us', '90000000000001@lid'
DAN = '32470123456@s.whatsapp.net'
# A group's name in six languages, and a question with its options
NAMES = ('Our street', 'Onze straat', 'Notre rue', 'Unsere Straße', 'Nuestra calle', 'A nossa rua')
POLLS = (('Where do we eat?', 'Pizza'), ('Waar eten we?', 'Frietjes'), ('On mange où ?', 'Crêpes'), ('Wo essen wir?', 'Käsespätzle'),
         ('¿Dónde comemos?', 'Paella'), ('Onde comemos?', 'Bacalhau à Brás'))


def row(mid, chat=GROUP, name=GROUP, text='Hello', at='2026-12-26T10:00:00Z', sender='32470000001@s.whatsapp.net', who='Ana', **extra):
    return {'ChatJID': chat, 'MsgID': mid, 'Timestamp': at, 'FromMe': False, 'SenderJID': sender, 'SenderName': who, 'Text': text, 'ChatName': name, **extra}


class Source:
    """wacli as the sync asks it: its messages, its chat list, its contacts and its polls."""
    def __init__(self):
        self.rows, self.chats, self.contacts, self.polls, self.asked = [], {}, {}, {}, []

    def profile(self):
        return {}

    def read(self, command):
        self.asked.append(command[:2])
        if command[:2] == ['messages', 'list']:
            return {'messages': self.rows}
        if command[:2] == ['chats', 'list']:
            return [{'jid': j, 'name': n} for j, n in self.chats.items()]
        if command[:2] == ['contacts', 'resolve']:
            return [{'input': j, 'resolved': True, **self.contacts[j]} for j in command[2:] if j in self.contacts]
        if command[:2] == ['polls', 'list']:
            return {'polls': [{'msg_id': i} for i in self.polls]}
        if command[:2] == ['poll', 'show']:
            return self.polls[command[-1]]
        raise whatsapp.SourceError('whatsapp_source_unavailable')


class Case(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite3', protect=True)
        self.store.config = {'accounts': [ACCOUNT]}
        self.source = Source()

    def sync(self, at='2026-12-26T12:00:00+00:00'):
        with pinned(at):
            return whatsapp.sync_whatsapp(self.store, self.store.config, ACCOUNT, self.source)

    def events(self):
        with self.store.connect() as db:
            return [{**dict(r), 'metadata': json.loads(r['metadata'])} for r in db.execute('SELECT * FROM events ORDER BY id')]


class Names(Case):
    def test_a_name_learned_later_goes_on_the_older_messages(self):
        for i, name in enumerate(NAMES):
            chat = f'12036300000000010{i}@g.us'
            self.source.rows = [row(f'A{i}', chat, chat), row(f'B{i}', chat, chat, at='2026-12-26T10:01:00Z')]
            self.sync()
            with self.store.connect() as db:
                db.execute('UPDATE events SET analyzed_version=version')
            self.source.rows = [row(f'C{i}', chat, name, at='2026-12-26T12:01:00Z')]
            self.sync('2026-12-26T12:02:00+00:00')
            mine = [e for e in self.events() if e['metadata']['chat_id'] == chat]
            self.assertEqual([(e['title'], e['metadata']['chat_name'], e['version']) for e in mine], [(name, name, 1)] * 3)
            self.assertEqual([e['analyzed_version'] for e in mine], [1, 1, 0])  # only the new one waits for a review
            self.assertEqual({e['metadata']['from'] for e in mine}, {'Ana'})

    def test_messages_from_before_this_are_looked_back_over(self):
        self.source.rows = []
        old = whatsapp.whatsapp_event(ACCOUNT, row('OLD', at='2026-11-12T10:00:00Z'))
        old['title'] = old['metadata']['chat_name'] = GROUP  # as an older version kept it
        quiet = whatsapp.whatsapp_event(ACCOUNT, row('QUIET', OTHER, OTHER, at='2026-11-12T11:00:00Z'))
        quiet['title'] = quiet['metadata']['chat_name'] = OTHER
        with pinned('2026-11-12T12:00:00+00:00'):
            self.store.commit_page('wa', {}, [old, quiet])
        with self.store.connect() as db:
            ids = [r[0] for r in db.execute('SELECT id FROM events ORDER BY id')]
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,status,created_at,event_ids,account_ids,source_line) VALUES('s1','s1','Bring cake','','suggested','2026-11-12',?,'[\"wa\"]',?)",
                       (json.dumps(ids[:1]), f'Source: WhatsApp message to {GROUP} · Thu 12 Nov'))
        self.source.chats = {GROUP: 'Our street'}
        self.sync()
        self.assertEqual([e['title'] for e in self.events()], ['Our street', 'WhatsApp group: Ana'])
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT source_line FROM suggestions WHERE id='s1'").fetchone()[0], 'Source: WhatsApp message to Our street · Thu 12 Nov')
            chat_groups.save(db, 'wa', OTHER, '2026-12-26T12:00:00+00:00', [{'name': n, 'identifier': f'wa:3247000000{i}'} for i, n in enumerate(('Ana', 'Yuri', 'Ivo', 'Lea'))])
        self.assertEqual(list(self.store.checkpoint('wa')['unnamed']), [OTHER])
        self.sync('2026-12-27T12:00:00+00:00')  # once a day the ones left are asked again
        shown = self.events()[1]
        self.assertEqual(shown['title'], 'WhatsApp group: Ana, Yuri, Ivo')
        self.assertEqual((mail_senders.chat_named(shown['metadata']), mail_senders.chat_shown(shown['metadata'])), ('', 'WhatsApp group: Ana, Yuri, Ivo'))
        self.source.chats[OTHER] = 'Book club'
        self.sync('2026-12-28T12:00:00+00:00')
        self.assertEqual(self.events()[1]['title'], 'Book club')
        self.assertEqual(self.store.checkpoint('wa')['unnamed'], {})
        self.assertEqual({e['version'] for e in self.events()}, {1})

    def test_a_reread_with_another_name_is_the_same_message(self):
        self.source.rows = [row('A', name='Our street')]
        self.sync()
        with self.store.connect() as db:
            db.execute('UPDATE events SET analyzed_version=version')
        self.source.rows = [row('A', name='Our street 🎄')]  # renamed on the phone, and the day's replay reads it again
        self.sync('2026-12-27T13:00:00+00:00')
        self.source.rows = [row('A')]  # and a store that lost the name takes nothing away
        self.sync('2026-12-28T14:00:00+00:00')
        e, = self.events()
        self.assertEqual((e['title'], e['version'], e['analyzed_version']), ('Our street 🎄', 1, 1))
        self.source.rows = [row('A', text='Hello all', Edited=True)]  # an edit is still a new reading, with the name it has
        self.sync('2026-12-28T15:00:00+00:00')
        e, = self.events()
        self.assertEqual((e['title'], e['body'], e['version']), ('Our street 🎄', 'Hello all', 2))

    def test_a_chat_with_one_person_is_their_name_or_number(self):
        self.source.rows = [row('A', DAN, DAN, sender=DAN, who=''), row('B', LID, LID, sender=LID, who=''), row('C', DAN, DAN, sender='', who='', FromMe=True)]
        self.sync()
        dan, hidden, sent = self.events()
        self.assertEqual((dan['title'], dan['metadata']['from'], sent['title'], sent['metadata']['from']), ('+32470123456', '+32470123456', '+32470123456', 'You'))
        self.assertEqual((hidden['title'], hidden['metadata']['from']), ('WhatsApp chat', 'Unknown sender'))
        self.assertEqual(graph.their_name(dan['metadata'], False), None)  # a number is no name to know them by
        self.source.chats, self.source.contacts = {DAN: 'Dan Moss'}, {LID: {'phone': '32470999888', 'name': ''}}
        self.sync('2026-12-27T13:00:00+00:00')
        dan, hidden, sent = self.events()
        self.assertEqual((dan['title'], dan['metadata']['from'], sent['title'], sent['metadata']['from']), ('Dan Moss', 'Dan Moss', 'Dan Moss', 'You'))
        self.assertEqual((hidden['title'], hidden['metadata']['from']), ('+32470999888', '+32470999888'))

    def test_no_id_is_ever_a_name(self):
        for jid in (GROUP, DAN, LID, '1203@newsletter', '1700@broadcast', '', None):
            self.assertEqual(chat_names.rank(jid), chat_names.NOTHING)
        for name in ('Our street', 'ana@work', '🎄', '9A parents'):
            self.assertEqual(chat_names.rank(name), chat_names.NAMED)

    def test_a_signal_group_and_person_get_their_name_when_it_arrives(self):
        account, uuid = {'id': 'sig', 'service': 'signal'}, '11111111-2222-3333-4444-555555555555'
        base = {'author': 'me', 'from_me': 1, 'text': 'Hi', 'sender_name': 'You', 'occurred_at': '2026-12-26T10:00:00+00:00'}
        rows = [{**base, 'chat_id': 'g:abcdefgh1234', 'sent_at': 1, 'chat_name': 'Signal group'}, {**base, 'chat_id': uuid, 'sent_at': 2, 'chat_name': ''}]

        class Mirror:
            named = []
            profile = lambda self: {}
            messages = lambda self, after, before='9': rows
            chats = lambda self, query=None, limit=100: self.named
        mirror = Mirror()
        def sync(at):
            with pinned(at):
                signal_chats.sync_signal(self.store, self.store.config, account, mirror)
        sync('2026-12-26T12:00:00+00:00')
        self.assertEqual([e['title'] for e in self.events()], ['Signal group', 'Signal chat'])
        mirror.named = [{'id': 'g:abcdefgh1234', 'kind': 'group', 'name': 'Notre rue'}, {'id': uuid, 'kind': 'dm', 'name': 'Ivo Lund'}]
        rows = []
        sync('2026-12-27T12:00:00+00:00')
        self.assertEqual([(e['title'], e['version']) for e in self.events()], [('Notre rue', 1), ('Ivo Lund', 1)])


class Votes(Case):
    VOTER = '32470000001@s.whatsapp.net'

    def vote(self, mid='V', at='2026-12-26T10:00:00Z', **extra):
        return row(mid, name='Our street', text='', DisplayText='Poll vote', at=at, **extra)

    def poll(self, question, choice, at='2026-12-26T10:00:00.400Z', jid=VOTER):
        return {'question': question, 'voters': [{'jid': jid, 'name': 'Ana', 'selected': choice, 'voted_at': at},
                                                 {'jid': '32470000002@s.whatsapp.net', 'selected': ['Other'], 'voted_at': '2026-12-26T09:00:00Z'}]}

    def test_a_vote_says_what_was_voted(self):
        for i, (question, option) in enumerate(POLLS):
            self.source.polls = {'P': self.poll(question, [option], at=f'2026-12-26T10:0{i}:00Z')}
            self.source.rows = [self.vote(f'V{i}', at=f'2026-12-26T10:0{i}:00Z')]
            self.sync()
            e = self.events()[-1]
            self.assertEqual((e['body'], e['deleted'], e['analyzed_version']), (f'Voted: {option}\n{question}', 0, e['version']))
            self.assertEqual(e['metadata'][reactions.VOTE], {'question': question, 'choice': [option]})
            self.assertTrue(reactions.silent('whatsapp.message', e['metadata'], e['body']))
            self.assertTrue(follow_ups.automated(e['metadata']))  # never who wrote last, unread or waiting for an answer
            self.assertIsNone(reactions.of('whatsapp.message', e['metadata'], e['body']))  # and no badge

    def test_a_hidden_voter_is_found_by_the_moment_and_never_guessed(self):
        self.source.polls = {'P': self.poll('Where?', ['Pizza', 'Sushi'], jid=LID)}
        self.source.rows = [self.vote()]
        self.sync()
        self.assertEqual(self.events()[0]['body'], 'Voted: Pizza, Sushi\nWhere?')
        two = self.poll('Where?', ['Pizza'], jid=LID)
        two['voters'].append({'jid': '90000000000002@lid', 'selected': ['Sushi'], 'voted_at': '2026-12-26T10:00:01Z'})
        self.source.polls, self.source.rows = {'P': two}, [self.vote('W')]
        self.sync()
        self.assertEqual((self.events()[1]['body'], self.events()[1]['deleted']), ('', 1))

    def test_a_vote_nobody_can_read_or_taken_back_is_left_out(self):
        self.source.rows = [self.vote(), row('T', name='Our street', text='Poll vote')]  # the second one typed those words
        self.sync()
        vote, typed = self.events()
        self.assertEqual((vote['deleted'], vote['body'], vote['metadata'][reactions.VOTE]), (1, '', {}))
        self.assertEqual((typed['deleted'], typed['body'], typed['analyzed_version']), (0, 'Poll vote', 0))
        self.assertFalse(reactions.silent('whatsapp.message', typed['metadata'], typed['body']))

    def test_a_vote_once_read_keeps_its_choice(self):
        self.source.polls, self.source.rows = {'P': self.poll('Where?', ['Pizza'])}, [self.vote()]
        self.sync()
        self.source.polls = {'P': self.poll('Where?', ['Sushi'], at='2026-12-26T11:00:00Z')}  # they voted again: another row
        self.source.rows = [self.vote(), self.vote('V2', at='2026-12-26T11:00:00Z')]
        self.sync('2026-12-27T13:00:00+00:00')
        self.assertEqual([(e['body'].split('\n')[0], e['version'], e['deleted']) for e in self.events()], [('Voted: Pizza', 1, 0), ('Voted: Sushi', 1, 0)])

    def test_votes_from_before_this_are_read_or_left_out(self):
        old = [whatsapp.whatsapp_event(ACCOUNT, self.vote(f'V{i}', at=f'2026-11-12T10:0{i}:00Z')) for i in range(2)]
        with pinned('2026-11-12T12:00:00+00:00'):
            self.store.commit_page('wa', {}, old)
        with self.store.connect() as db:
            db.execute('UPDATE events SET analyzed_version=0')
        self.source.polls = {'P': self.poll('Where?', ['Pizza'], at='2026-11-12T10:01:00Z')}
        self.sync()  # finds them
        self.sync('2026-12-26T12:01:00+00:00')  # reads them
        self.assertEqual([(e['body'], e['deleted'], e['version'], e['analyzed_version']) for e in self.events()], [('', 1, 1, 1), ('Voted: Pizza\nWhere?', 0, 1, 1)])
        self.assertNotIn('votes', self.store.checkpoint('wa'))


if __name__ == '__main__':
    unittest.main()
