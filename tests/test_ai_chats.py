"""ChatGPT and Claude chats from the browser extension (machine/sources/ai_chats.py, extension/ai-chats/). Made-up
conversations only."""
import datetime as dt
import email.message
import io
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import types
import unittest

from assistant import Store
from machine.app.search_ask import SearchAskApp
from machine.app.ai_access import AiApp
from machine.sources import ai_chats, coding_chats
from machine.store import message_view
from machine.web.handler import make_handler
from machine.web.serving import ai_chats_key, tasks_key
from pinned import pinned

ROOT = Path(__file__).resolve().parent.parent
HERE = ROOT / 'extension' / 'ai-chats'
SID = '77777777-1111-4222-8333-444444444444'
NOW = dt.datetime(2026, 12, 20, 12, tzinfo=dt.timezone.utc)
OWNER = 'owner@example.com'
EXTENSION = 'chrome-extension://abcdefghijklmnopabcdefghijklmnop'


def chat(*said, start=NOW - dt.timedelta(hours=2), step=60, sid=SID, title='Garden shed'):
    """Turns by the person and the AI, one after the other."""
    return {'id': sid, 'title': title, 'messages': [
        [(start + dt.timedelta(seconds=n * step)).isoformat(), 'ai' if n % 2 else 'owner', text] for n, text in enumerate(said)]}


class AiChats(unittest.TestCase):
    def setUp(self):
        self.enterContext(pinned(NOW))
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.config = {'database': str(Path(self.temp.name) / 'events.sqlite'), 'ai_chats': True, 'accounts': [], 'tailscale_owner': OWNER}
        self.store = Store(self.config['database'])
        self.store.config = self.config

    def take(self, value, service='chatgpt', at=NOW):
        return ai_chats.take(self.store, self.config, service, value, at)

    def rows(self, tool='chatgpt'):
        with self.store.connect() as db:
            ids = [r[0] for r in db.execute('SELECT id FROM events WHERE account_id=?', ('coding-' + tool,))]
        return [r for n in range(0, len(ids), 50) for r in self.store.events(['coding-' + tool], event_ids=ids[n:n + 50])]

    def turns(self, tool='chatgpt'):
        """All that was kept, oldest first, without what a later note repeats."""
        return sorted({tuple(t) for r in self.rows(tool) for t in r['metadata']['coding_turns']})

    def test_off_by_default(self):
        self.config.pop('ai_chats')
        self.assertEqual(self.take(chat('Which roof?', 'A flat one.')), 'off')
        self.assertEqual(coding_chats.accounts(self.config, self.store), [])

    def test_a_chat_becomes_a_private_note_with_both_sides_apart(self):
        self.assertEqual(self.take(chat('Which roof fits a shed?', 'A sloped one.')), 'stored')
        row, = self.rows()
        self.assertEqual((row['kind'], row['title'], row['source_id']), ('chatgpt.chat', 'Garden shed', SID))
        self.assertEqual(row['body'], 'AI: A sloped one.\n\nOwner: Which roof fits a shed?')
        self.assertTrue(coding_chats.owner_quote(row['metadata'], 'Which roof fits a shed?'))
        self.assertFalse(coding_chats.owner_quote(row['metadata'], 'A sloped one.'))
        self.assertIn(row['account_id'], coding_chats.ACCOUNT_IDS)  # the gates of coding chats hold for it
        with self.store.connect() as db:
            self.assertTrue(coding_chats.private_evidence(db, [row['id']]))
            self.assertTrue(coding_chats.private_card(db, {'account_ids': json.dumps([row['account_id']]), 'event_ids': '[]'}))
        app = AiApp()
        app.store, app.config = self.store, self.config
        self.assertNotIn(row['account_id'], {a['id'] for a in self.config['accounts']})
        found = SearchAskApp()
        found.store, found.config = self.store, self.config
        self.assertEqual([r['id'] for r in found.search_ask_rows('sloped roof shed', None)], [row['id']])
        self.assertEqual(found.search_ask_rows('sloped roof shed', 'work'), [])

    def test_it_opens_as_a_conversation_oldest_first(self):
        self.take(chat('Which roof fits a shed?', 'A sloped one. ' * 340))  # longer than one piece, still one note
        row, = self.rows()
        self.assertEqual(len(row['metadata']['coding_turns']), 3)
        turns = message_view.session_turns(row['metadata'], 'ChatGPT')
        self.assertEqual([(t['from'], ' '.join(t['body'].split())) for t in turns], [('You', 'Which roof fits a shed?'), ('ChatGPT', ('A sloped one. ' * 340).strip())])
        self.assertEqual(message_view.session_turns({**row['metadata'], 'coding_remote': True}, 'Codex'), [])

    def test_no_query_counts_on_a_number_of_accounts(self):
        """A connected AI's to-do list and the notes on hand read every private account, however many there are."""
        from machine.app import ai_todos
        self.take(chat('Which roof fits a shed?', 'A sloped one.'))
        self.take(chat('Why is my bread flat?', 'It needs rest.'), 'claude')
        with self.store.connect() as db:
            self.assertEqual(len(coding_chats.accounts(self.config, self.store)), 2)
            for path in (ROOT / 'machine').rglob('*.py'):
                self.assertNotRegex(path.read_text(), r'\(\?,\?\)[^\n]*\n?[^\n]*ACCOUNT_IDS', path.name)
        self.assertTrue(ai_todos.ACCOUNT_IDS >= {'coding-chatgpt', 'coding-claude_ai'})

    def test_only_what_is_new_is_kept_again(self):
        first = ('Which roof fits a shed?', 'A sloped one.')  # an hour apart, as in the later answers
        self.assertEqual(self.take(chat(*first, step=3600), 'claude'), 'stored')
        self.assertEqual(self.take(chat(*first, step=3600), 'claude'), 'nothing')
        later = NOW + dt.timedelta(hours=5)
        self.assertEqual(self.take(chat(*first, 'And the walls?', 'Wood.', step=3600), 'claude', later), 'later')  # reviewed first
        with self.store.connect() as db:
            db.execute('UPDATE events SET analyzed_version=version')
        self.assertEqual(self.take(chat(*first, 'And the walls?', 'Wood.', step=3600), 'claude', later), 'stored')
        self.assertEqual([t[3] for t in self.turns('claude_ai')], [*first, 'And the walls?', 'Wood.'])

    def test_a_chat_without_its_beginning_says_so(self):
        said = ['Question 8', 'Answer 8', 'Question 9', 'Answer 9']
        start = NOW - dt.timedelta(days=9)
        self.assertEqual(self.take({**chat(*said, start=start), 'partial': True}), 'stored')
        row, = self.rows()
        self.assertTrue(row['body'].startswith('Earlier parts were shortened.'), row['body'])
        # Its newest messages again and more: nothing is missing in between, so the note of the rest is whole
        other = SID.replace('7777', '8888', 1)
        self.assertEqual(self.take(chat(*said, start=start, sid=other)), 'stored')
        self.assertEqual(self.take({**chat(*said, 'Question 10', 'Answer 10', start=start, sid=other), 'partial': True}), 'stored')
        self.assertFalse([r for r in self.rows() if r['source_id'].startswith(other) and 'shortened' in r['body']])

    def test_a_chat_that_goes_on_waits(self):
        self.assertEqual(self.take(chat('Which roof?', 'A flat one.', start=NOW - dt.timedelta(minutes=10))), 'later')
        self.assertEqual(self.rows(), [])

    def test_a_long_old_chat_comes_in_whole_for_search_only(self):
        said = [f'{"Question" if n % 2 == 0 else "Answer"} number {n}: ' + ' '.join(f'word{n}x{i}' for i in range(900 if n % 7 == 1 else 40)) for n in range(120)]
        self.assertEqual(self.take(chat(*said, start=NOW - dt.timedelta(days=400))), 'stored')
        kept = {}
        for place, at, role, text in self.turns():
            kept.setdefault((at, role), []).append(text)
        self.assertEqual([' '.join(' '.join(v).split()) for v in kept.values()], [' '.join(s.split()) for s in said])
        rows = self.rows()
        self.assertGreater(len(rows), 10)
        self.assertTrue(all(r['history'] and len(r['body'].encode()) <= coding_chats.NOTE_BYTES and 'shortened.' not in r['body'] for r in rows))
        self.assertEqual(self.store.begin_analysis(['coding-chatgpt'])['events'], [])

    def test_a_long_fresh_chat_comes_in_whole_too(self):
        said = [f'Part {n}. ' + 'one more sentence about the shed. ' * 60 for n in range(30)]
        self.assertEqual(self.take(chat(*said, start=NOW - dt.timedelta(hours=3))), 'stored')
        self.assertEqual({t[1] for t in self.turns()}, {m[0] for m in chat(*said, start=NOW - dt.timedelta(hours=3))['messages']})

    def test_secrets_go_before_anything_is_kept(self):
        self.take(chat('My key is\nAPI_KEY=sk-made-up-0123456789abcdef0123456789abcdef', 'Never share it.'))
        self.assertNotIn('0123456789abcdef', json.dumps([dict(r) for r in self.rows()], default=str))

    def test_deleted_there_or_forgotten_here_never_comes_back(self):
        self.take(chat(*['Which roof fits a shed? ' + 'More words. ' * 200, 'A sloped one.'] * 8, start=NOW - dt.timedelta(days=9)))
        self.assertGreater(len(self.rows()), 1)
        ai_chats.gone(self.store, 'chatgpt', SID.upper())
        self.assertEqual(self.rows(), [])
        self.assertEqual(self.take(chat('Which roof?', 'A flat one.')), 'erased')
        other = SID.replace('7', '8')
        self.assertEqual(self.take(chat('Which roof?', 'A flat one.', sid=other)), 'stored')
        self.store.clear_coding_chats('coding-chatgpt', at=NOW.isoformat())
        self.assertEqual(self.rows(), [])
        self.assertEqual(self.take(chat('Which roof?', 'A flat one.', sid=other)), 'erased')

    def test_a_chat_not_seen_before_can_be_deleted_too(self):
        ai_chats.gone(self.store, 'claude', SID)
        self.assertEqual(self.take(chat('Which roof?', 'A flat one.'), 'claude'), 'erased')

    def test_what_is_not_as_expected_is_refused_whole(self):
        good = chat('Which roof?', 'A flat one.')
        for bad in (None, [], {}, {**good, 'id': 'x'}, {**good, 'title': None}, {**good, 'messages': []}, {**good, 'messages': [['soon', 'owner', 'x']]},
                    {**good, 'messages': [[NOW.isoformat(), 'system', 'x']]}, {**good, 'messages': [[NOW.isoformat(), 'owner']]}):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                self.take(bad)
        with self.assertRaises(ValueError):
            self.take(good, 'gemini')
        with self.assertRaises(ValueError):  # the uploader of coding chats can't bring one in
            coding_chats.unpack(json.dumps({'version': 1, 'tool': 'chatgpt'}).encode(), NOW)
        self.assertEqual(self.rows(), [])

    def test_the_local_reader_and_the_uploader_leave_them_alone(self):
        self.assertEqual(set(coding_chats.SERVICES), {'claude', 'codex'})
        self.assertEqual(set(coding_chats.policy(self.store, self.config, NOW)['on']), {'claude', 'codex'})

    def test_older_chats_have_a_flag_of_their_own_and_stay_out_after_a_deletion(self):
        app = types.SimpleNamespace(store=self.store, config=self.config)
        ask = lambda service='chatgpt': ai_chats.answer(app, {'op': 'older', 'service': service}, NOW)
        self.assertEqual(ask(), {'on': False, 'cleared': False})
        self.config['ai_chats_older'] = True
        self.assertEqual(ask(), {'on': True, 'cleared': False})
        ai_chats.answer(app, {'op': 'forget', 'service': 'chatgpt'}, NOW)
        self.assertEqual((ask(), ask('claude')), ({'on': True, 'cleared': True}, {'on': True, 'cleared': False}))
        self.config['ai_chats'] = False
        self.assertFalse(ask('claude')['on'])

    def post(self, body, owner=True, origin=EXTENSION, key=None):
        raw = body if isinstance(body, bytes) else json.dumps(body).encode()
        got, headers = [], email.message.Message()
        for name, value in (('Content-Length', str(len(raw))), ('Origin', origin), ('X-Ai-Chats-Key', key)):
            if value:
                headers[name] = value
        request = types.SimpleNamespace(owner=lambda: owner, rfile=io.BytesIO(raw), close_connection=False, headers=headers,
                                        output=lambda status, data: got.append((status, data)))
        app = types.SimpleNamespace(store=self.store, config=self.config, token='machine-token-fixture')
        make_handler(app).ai_chats_post(request)
        return got[0]

    def test_only_a_paired_extension_over_the_owners_sign_in_gets_in(self):
        key = ai_chats_key('machine-token-fixture', OWNER)
        self.assertNotEqual(key[6:], tasks_key('machine-token-fixture', OWNER)[6:])
        self.assertEqual(self.post({'op': 'pair'}), (200, {'key': key}))
        for origin in ('https://chatgpt.com', 'https://claude.ai', 'null', None):
            self.assertEqual(self.post({'op': 'pair'}, origin=origin)[0], 403)
        self.assertEqual(self.post({'op': 'pair'}, owner=False)[0], 403)
        body = {'op': 'chat', 'service': 'chatgpt', 'chat': chat('Which roof?', 'A flat one.')}
        self.assertEqual(self.post(body), (401, {'error': 'unknown_key'}))
        self.assertEqual(self.post(body, key=key), (200, {'outcome': 'stored'}))
        self.assertEqual(self.post({'op': 'forget', 'service': 'chatgpt'}, key=key), (200, {'removed': 1}))
        for bad in (b'x', ['op'], {'op': 'read', 'service': 'chatgpt'}, {'op': 'forget', 'service': 'codex'}, {'op': 'gone', 'service': 'claude', 'id': 1}):
            self.assertEqual(self.post(bad, key=key)[0], 400, bad)
        self.config['ai_chats'] = False
        self.assertEqual(self.post({'op': 'pair'}), (409, {'error': 'off'}))


class Extension(unittest.TestCase):
    @unittest.skipUnless(shutil.which('node'), 'needs node')
    def test_its_own_tests_pass(self):
        files = sorted(str(p.relative_to(HERE)) for p in (HERE / 'tests').glob('*.test.js'))
        self.assertTrue(files)
        run = subprocess.run(['node', '--test', *files], cwd=HERE, capture_output=True, text=True, timeout=120)
        self.assertEqual(run.returncode, 0, run.stdout[-3000:] + run.stderr[-2000:])

    def test_it_asks_for_the_least(self):
        manifest = json.loads((HERE / 'manifest.json').read_text())
        self.assertEqual(manifest['permissions'], ['storage', 'scripting', 'alarms'])
        self.assertEqual(manifest['host_permissions'], ['https://*.app.themachine.computer/*'])  # neither site before its switch
        self.assertEqual(manifest['optional_host_permissions'], ['https://*/*'])
        for absent in ('content_scripts', 'externally_connectable', 'web_accessible_resources', 'optional_permissions'):
            self.assertNotIn(absent, manifest)
        self.assertEqual(manifest['incognito'], 'not_allowed')

    def test_it_only_watches(self):
        """No request, tab, click, scroll, cookie or sign-in of its own in the sites' pages."""
        page, relay, sites = ((HERE / f).read_text() for f in ('page.js', 'relay.js', 'sites.js'))
        for text in (page, relay, sites):
            code = '\n'.join(line for line in text.splitlines() if not line.lstrip().startswith('//'))
            self.assertNotRegex(code, r'(?<![.\w])fetch\(|XMLHttpRequest|WebSocket|EventSource|sendBeacon|cookie|[Aa]uthorization|localStorage|indexedDB|\.click\(|scroll|'
                                      r'innerHTML|eval\(|new Function|location\s*=|\.open\(|history\.')
        self.assertEqual(page.count('Reflect.apply(own'), 1)
        self.assertEqual(re.findall(r'headers\.get\(([^)]*)\)', page), ["'content-length'"])
        self.assertEqual(re.findall(r"\.get\('([\w-]+)'\)", page), ['x-organization-uuid', 'before', 'content-length'])  # which account, which part, how large
        background = (HERE / 'background.js').read_text()
        self.assertEqual(background.count('fetch('), 2)
        self.assertIn("fetch(machine + '_machine/upload-host'", background)
        self.assertIn("fetch(machine + 'api/ai-chats/extension'", background)
        self.assertEqual(set(re.findall(r'chrome\.tabs\.(\w+)', background)), {'query', 'sendMessage'})  # tells open pages it is off
        self.assertNotRegex(background, r'chrome\.(?:cookies|debugger|webRequest|windows)\b')

    def test_only_the_older_chats_part_opens_a_tab_and_it_only_reads(self):
        code = {f: '\n'.join(line for line in (HERE / f).read_text().splitlines() if not line.lstrip().startswith('//')) for f in ('older.js', 'older-page.js')}
        for text in code.values():
            self.assertNotRegex(text, r'fetch\(|XMLHttpRequest|WebSocket|sendBeacon|cookie|[Aa]uthorization|localStorage|indexedDB|\.click\(|\.focus\(|dispatchEvent|'
                                      r'\.submit\(|\.value\s*=|innerHTML|eval\(|location\s*=|\.open\(|history\.|Math\.random|navigator\.(?!onLine)')
        self.assertEqual(set(re.findall(r'chrome\.tabs\.(\w+)', code['older.js'])), {'get', 'create', 'remove'})
        self.assertNotIn('chrome.tabs', code['older-page.js'])

    def test_the_zip_holds_what_it_runs(self):
        import zipfile
        with TemporaryDirectory() as out:
            subprocess.run([sys.executable, str(HERE / 'package.py'), out], check=True, capture_output=True)
            path, = Path(out).glob('*.zip')
            with zipfile.ZipFile(path) as box:
                names = set(box.namelist())
        self.assertEqual({n for n in names if '/' not in n}, {'manifest.json', 'background.js', 'older.js', 'older-page.js', 'page.js', 'sites.js', 'relay.js', 'address.js',
                                                              'options.html', 'options.js', 'options.css', 'page.css'})


if __name__ == '__main__':
    unittest.main()
