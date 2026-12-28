import datetime as dt
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from machine import message_seal
from machine.app import inbox, inbox_search, unspaced_step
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

    def test_the_newest_conversations_without_reading_the_older_ones(self):
        """The same heads as grouping every message by its conversation; four times the history is not more work."""
        def heads(store, most):
            with store.connect() as db, patch.object(inbox_search, 'NAME_HEADS', most):
                steps = [0]

                def tick():
                    steps[0] += 1
                    return 0
                db.set_progress_handler(tick, 10)
                got = [r['id'] for r in inbox_search.newest_heads(db, ['work', 'home'], list(inbox_search.KINDS))]
                db.set_progress_handler(None, 0)
                newest = {}
                for r in db.execute('SELECT * FROM events ORDER BY occurred_at,id'):
                    newest[r['account_id'], str(inbox._key(r, json.loads(r['metadata'])))] = r['occurred_at'], r['id']
                self.assertEqual(got, [i for _, i in sorted(newest.values(), reverse=True)[:most]])
            return steps[0]
        work = []
        for count in (300, 1200):
            store = a.Store(self.path.with_name(f'{count}.sqlite'))
            for account, rows in (('work', [mail('Quill Forge <quill@example.invalid>', f'Kiln {n}', f't{n * 7 % (count // 4)}', n) for n in range(count)]),
                                  ('home', [chat('The kiln is cold.', f'c{n * 5 % 40}', n * 3) for n in range(count)])):
                store.commit_page(account, {}, rows)
            work.append(heads(store, 30))
            heads(store, 10 ** 6)
        self.assertLess(work[1], 1.5 * work[0])

    def test_a_busy_chat_leaves_room_for_the_others(self):
        store = a.Store(self.path, protect=True)
        app, (_, old, last, garden, later, *_) = setup(store)
        store.commit_page('home', {}, [chat(f'Another jujube, number {n}.', 'busy@g.us', 1, chat_name='Busy Crew') for n in range(12)])
        with patch.object(inbox_search, 'WORD_HITS', 10):
            got = app.inbox_page({'q': 'jujube'})['messages']
        self.assertEqual([r['id'] for r in got][1:], [garden, last, later])
        self.assertEqual(got[0]['who'], 'Busy Crew')

    def test_words_in_other_scripts(self):
        """What the word index finds shows with the word marked: inside a sentence without spaces, and with marks in it."""
        store = a.Store(self.path, protect=True)
        app, _ = setup(store)
        said = {'会議': '明日の会議は三時からです。', '预算': '季度预算会议改到星期四下午', 'Zoom招待': 'Zoom招待のリンクです', 'नमस्ते': 'नमस्ते, कल मिलते हैं',
                'السلام': 'السَّلام عليكم', '회의': '내일 회의 시간이 바뀌었어요'}
        store.commit_page('home', {}, [chat(text, f'other{n}') for n, text in enumerate(said.values())])
        with patch.object(unspaced_step, 'free_disk', return_value=True), patch.object(unspaced_step, 'NIGHT', ('', '')):
            while unspaced_step.step(store):
                pass
        for query, text in said.items():
            with self.subTest(query):
                got = app.inbox_page({'q': query})['messages']
                self.assertEqual([''.join(r['match']['parts']) for r in got], [text])
                marked = ''.join(got[0]['match']['parts'][1::2])
                self.assertEqual(inbox_search.fold(marked), inbox_search.fold(query))


def browser_fixture(folder):
    from test_message_context import asked
    with patch('timeutil.clock', return_value=NOW):
        app, ids = setup(a.Store(Path(folder) / 'events.sqlite'))
        full = object.__new__(a.App)
        full.store, full.config = app.store, app.config
        return json.dumps({'page': app.inbox_page({'show': 'all'}), 'search': {q: app.inbox_page({'q': q}) for q in ('jujube', 'evo', 'cobalt', 'nope')},
                           'ids': ids, 'originals': {i: asked(full, f'event={i}')[1] for i in ids}})
