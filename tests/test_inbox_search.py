import datetime as dt
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import message_seal
from machine.app import inbox, inbox_search
from test_inbox import ACCOUNTS, NOW, OWNER, a, chat, mail


def fixture(store):
    quiet = mail('Évora Córvale <evora@example.invalid>', 'Jújube tasting', 'quiet', 6000)
    quiet['body'] = "Let's plan the jujube tasting."
    old = mail('Quill Forge <quill@example.invalid>', 'Kiln plan', 'forge', 60)
    old['body'] = 'We put the jujube samples beside the cobalt glaze.'
    last = mail('Quill Forge <quill@example.invalid>', 'Re: Kiln plan', 'forge', 10)
    last['body'] = 'The kiln is cold now.'
    garden = chat('The jujube is in the greenhouse.', 'sheds@g.us', 40, chat_name='Glass Sheds', sender_name='Vesper Loom')
    later = chat('We found the jujube crate.', 'outbuilding', 90, sender_name='Aster Hollow')
    alert = mail('Robot <no-reply@example.invalid>', 'Jujube monitor', 'bot', 5)
    alert['body'] = 'jujube automatron'
    bounce = mail('Robot <no-reply@example.invalid>', 'Jujube monitor', 'forge', 2)
    bounce['body'] = 'jujube automatron'
    old_unread = mail('Sable Vale <sable@example.invalid>', 'Room plans', 'sable', 400)
    old_unread['body'] = 'A folding screen fits under the window.'
    for row in (quiet, old, last, garden, later, alert, bounce, old_unread):
        store.commit_page(row['account_id'], {}, [row])
    with store.connect() as db:
        found = {r[0]: r[1] for r in db.execute('SELECT source_id,id FROM events')}
    return [found[x['source_id']] for x in (quiet, old, last, garden, later, alert, bounce, old_unread)]


def setup(store):
    store.config = {'accounts': ACCOUNTS}
    app = inbox.InboxApp()
    app.store = store
    app.config = store.config
    app.owner_emails = lambda: [OWNER]
    app.after_decision = lambda *_: None
    ids = fixture(store)
    app.inbox_change('inbox_change', {'event': ids[2], 'choice': 'done'}, True)
    app.inbox_change('inbox_change', {'event': ids[4], 'choice': 'snooze', 'snoozed_until': (NOW + dt.timedelta(days=2)).isoformat()}, True)
    return app, ids


class Search(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / 'events.sqlite'
        clock = patch('timeutil.clock', return_value=NOW)
        clock.start()
        self.addCleanup(clock.stop)

    def expectations(self, protected):
        store = a.Store(self.path, protect=protected)
        app, (quiet, old, last, garden, later, _, _, dormant) = setup(store)
        find = lambda q, **kw: app.inbox_page({'q': q, **kw})
        self.assertEqual([r['id'] for r in find('EVO cor')['names']], [quiet])
        self.assertEqual([r['id'] for r in find('sable va')['names']], [dormant])
        self.assertEqual([r['id'] for r in find('gl sh')['names']], [garden])
        self.assertEqual([r['id'] for r in find('juj')['names']], [quiet])
        got = find('JUJUBE', show='done')
        self.assertEqual([r['id'] for r in got['names']], [quiet])
        self.assertEqual([r['id'] for r in got['messages']], [garden, last, later])
        hit = got['messages'][1]
        self.assertEqual(hit['conversation_state'], 'done')
        self.assertEqual(got['messages'][-1]['conversation_state'], 'snoozed')
        self.assertEqual(hit['match']['event'], old)
        self.assertEqual(hit['match']['parts'][1], 'jujube')
        self.assertIn('Quill', hit['match']['by'])
        self.assertLess(hit['match']['at'], hit['at'])
        self.assertTrue(find('cobalt', channel='whatsapp', area='personal')['elsewhere'])
        self.assertEqual([r['id'] for r in find('jujube', area='personal')['messages']], [garden, later])
        self.assertEqual([r['id'] for r in find('jujube', channel='email')['messages']], [last])
        self.assertEqual(find('automatron'), {'names': [], 'messages': [], 'elsewhere': False})
        self.assertFalse(find('"* OR \n ;')['messages'])
        with sqlite3.connect(self.path) as raw:
            self.assertEqual(message_seal.is_sealed(raw.execute('SELECT body FROM events WHERE id=?', (old,)).fetchone()[0]), protected)

    def test_plain(self):
        self.expectations(False)

    def test_sealed(self):
        self.expectations(True)

    def test_candidate_and_result_bounds(self):
        app, _ = setup(a.Store(self.path, protect=True))
        with patch.object(inbox_search, 'NAME_EVENTS', 2), patch.object(inbox_search, 'NAME_HEADS', 1):
            self.assertFalse(app.inbox_page({'q': 'Evora'})['names'])
        with patch.object(inbox_search, 'WORD_HITS', 1):
            self.assertFalse(app.inbox_page({'q': 'jujube'})['messages'])  # latest match was automated
        with patch.object(inbox_search, 'RESULTS', 1):
            self.assertEqual(len(app.inbox_page({'q': 'jujube'})['messages']), 1)

    def test_a_busy_chat_leaves_room_for_the_others(self):
        store = a.Store(self.path, protect=True)
        app, (_, old, last, garden, later, *_) = setup(store)
        store.commit_page('home', {}, [chat(f'Another jujube, number {n}.', 'busy@g.us', 1, chat_name='Busy Crew') for n in range(12)])
        with patch.object(inbox_search, 'WORD_HITS', 10):
            got = app.inbox_page({'q': 'jujube'})['messages']
        self.assertEqual([r['id'] for r in got][1:], [garden, last, later])
        self.assertEqual(got[0]['who'], 'Busy Crew')


def browser_fixture(folder):
    from test_message_context import asked
    with patch('timeutil.clock', return_value=NOW):
        app, ids = setup(a.Store(Path(folder) / 'events.sqlite'))
        full = object.__new__(a.App)
        full.store, full.config = app.store, app.config
        return json.dumps({'page': app.inbox_page({'show': 'all'}), 'search': {q: app.inbox_page({'q': q}) for q in ('jujube', 'evo', 'cobalt', 'nope')},
                           'ids': ids, 'originals': {i: asked(full, f'event={i}')[1] for i in ids}})
