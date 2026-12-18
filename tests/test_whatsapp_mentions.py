"""WhatsApp mentions read as names: the text keeps "@<number or LID>", the sync names each from wacli's local map
(contacts resolve), the viewer shows "@Name" as a mention and every reader (to-dos, search, the AI) gets the name."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import machine.main as machine_main
import machine.sources.whatsapp as wa
from machine.store import message_view
import sources

ACCOUNT = {'id': 'personal-whatsapp', 'store': '/nonexistent'}
GROUP = '120363000000000001@g.us'
LID_SAM, LID_NONAME, LID_UNKNOWN = '111122223333444', '555566667777888', '999900001111222'
PHONE_SAM, PHONE_NONAME = '15555550101', '15555550102'


def raw(text, **more):
    return {'ChatJID': GROUP, 'ChatName': 'Book club', 'MsgID': 'M' + str(abs(hash(text)) % 10**8), 'Timestamp': '2026-12-18T19:03:25Z',
            'FromMe': True, 'SenderJID': '15555550100@s.whatsapp.net', 'Text': text, 'DisplayText': text, **more}


class Source:
    """wacli as the sync reads it: `contacts resolve` from its local LID and number map, every call kept."""

    def __init__(self):
        self.calls = []

    def read(self, command):
        self.calls.append(command)
        known = {f'{LID_SAM}@lid': {'phone': PHONE_SAM, 'name': 'Sam Rivera'}, f'{LID_NONAME}@lid': {'phone': PHONE_NONAME, 'name': ''},
                 f'{PHONE_SAM}@s.whatsapp.net': {'phone': PHONE_SAM, 'name': 'Sam Rivera'}}
        return [{'input': i, 'resolved': True, **known[i]} if i in known else {'input': i, 'resolved': False} for i in command[2:]]


class Mentions(unittest.TestCase):
    def test_a_mention_reads_as_the_name_never_the_lid(self):
        # as the owner's phone sent it: two people tagged, the text holding their LIDs
        rows = [raw(f'@{LID_SAM} @{LID_NONAME} ?')]
        source = Source()
        named = wa.mention_names(source, rows)
        self.assertEqual([c[:2] for c in source.calls], [['contacts', 'resolve']], 'one local read for the page')
        event = wa.whatsapp_event(ACCOUNT, rows[0], named)
        self.assertEqual(event['body'], f'@Sam Rivera @+{PHONE_NONAME} ?', 'no name: their number, never the LID')
        self.assertEqual(event['metadata']['mentions'], [{'name': 'Sam Rivera', 'id': 'wa:' + PHONE_SAM},
                                                       {'name': '+' + PHONE_NONAME, 'id': 'wa:' + PHONE_NONAME}])

    def test_a_number_mention_is_named_too_and_unknown_or_plain_text_stays(self):
        rows = [raw(f'@{PHONE_SAM} see sam@example.com, @{LID_UNKNOWN} and @12')]
        event = wa.whatsapp_event(ACCOUNT, rows[0], wa.mention_names(Source(), rows))
        self.assertEqual(event['body'], f'@Sam Rivera see sam@example.com, @{LID_UNKNOWN} and @12')
        self.assertEqual(len(event['metadata']['mentions']), 1)
        self.assertNotIn('mentions', wa.whatsapp_event(ACCOUNT, raw('No tags here'), {})['metadata'])

    def test_no_mentions_no_read_and_a_failed_read_keeps_the_text(self):
        source = Source()
        self.assertEqual(wa.mention_names(source, [raw('Hello')]), {})
        self.assertEqual(source.calls, [])

        class Down:
            def read(self, command):
                raise sources.SourceError('whatsapp_source_unavailable')
        self.assertEqual(wa.mention_names(Down(), [raw(f'@{LID_SAM}')]), {})

    def test_resolve_is_a_read_only_local_read(self):
        source = wa.WhatsApp({'wacli': 'wacli'}, ACCOUNT)
        seen = []

        def run(args, env=None, **_):
            seen.append((args, env.get('WACLI_READONLY')))
            return subprocess.CompletedProcess(args, 0, json.dumps({'success': True, 'data': [{'input': 'x', 'resolved': False}], 'error': None}), '')
        with patch.object(wa.subprocess, 'run', run):
            self.assertEqual(source.read(['contacts', 'resolve', f'{LID_SAM}@lid']), [{'input': 'x', 'resolved': False}])
            with self.assertRaises(sources.SourceError):
                source.read(['contacts', 'save', f'{LID_SAM}@lid'])
        self.assertIn('--read-only', seen[0][0])
        self.assertEqual(seen[0][1], '1')

    def test_the_viewer_shows_each_mention_and_links_a_known_person(self):
        nodes = {'wa:' + PHONE_SAM: 'person:sam'}
        mentions = [{'name': 'Sam Rivera', 'id': 'wa:' + PHONE_SAM}, {'name': '+' + PHONE_NONAME, 'id': 'wa:' + PHONE_NONAME}]
        view = message_view.whatsapp_mention_view(f'@Sam Rivera @+{PHONE_NONAME} ?', mentions, nodes)
        self.assertEqual(view['mention_body'], '0 1 ?')
        self.assertEqual(view['mentions'], [{'label': '@Sam Rivera', 'mention': True, 'node': 'person:sam'},
                                            {'label': '@+' + PHONE_NONAME, 'mention': True}])
        self.assertEqual(message_view.whatsapp_mention_view('Hi all', mentions, nodes), {})


class Stored(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.store = machine_main.Store(Path(self.tmp.name) / 'a.sqlite')

    def test_the_stored_message_and_its_view_name_the_people(self):
        rows = [raw(f'@{LID_SAM} @{LID_NONAME} ?')]
        event = wa.whatsapp_event(ACCOUNT, rows[0], wa.mention_names(Source(), rows))
        self.store.commit_page(ACCOUNT['id'], {}, [event])
        with self.store.connect() as db:
            db.execute('CREATE TABLE IF NOT EXISTS graph_nodes(id TEXT PRIMARY KEY,kind TEXT NOT NULL,name TEXT NOT NULL,strength REAL NOT NULL,'
                       'last_at TEXT,signals INTEGER NOT NULL,gap_days REAL,quiet INTEGER NOT NULL DEFAULT 0,trend REAL,info TEXT NOT NULL)')
            db.execute('CREATE TABLE IF NOT EXISTS graph_identifiers(identifier TEXT NOT NULL,node_id TEXT NOT NULL,PRIMARY KEY(identifier,node_id))')
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('person:sam','person','Sam Rivera',1,1,'{}')")
            db.execute("INSERT INTO graph_identifiers VALUES(?,'person:sam')", ('wa:' + PHONE_SAM,))
            [(event_id,)] = db.execute("SELECT id FROM events WHERE kind='whatsapp.message'").fetchall()
        [shown] = self.store.event_views([event_id])
        self.assertEqual(shown['body'], f'@Sam Rivera @+{PHONE_NONAME} ?', 'what to-dos, search and the AI read')
        self.assertNotIn(LID_SAM, json.dumps(shown))
        self.assertNotIn(LID_NONAME, json.dumps(shown))
        self.assertEqual(shown['mentions'][0], {'label': '@Sam Rivera', 'mention': True, 'node': 'person:sam'})
        self.assertEqual(shown['mentions'][1]['label'], '@+' + PHONE_NONAME)


if __name__ == '__main__':
    unittest.main()
