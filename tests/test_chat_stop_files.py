"""The card chat's Stop button and the files added to a message (machine/chat_files.py): Stop ends the running reply at once
and keeps what it said; files are checked, kept in the app's data folder (sealed with message protection on), go with
their message, and reach the run (images as images, every file as a readable copy that goes once the run has ended)."""
import base64
import importlib.util
import json
from pathlib import Path
import sqlite3
import tempfile
import threading
import time
import unittest
from unittest.mock import patch
from seams import patch_everywhere  # noqa: E402

spec = importlib.util.spec_from_file_location('chat_stop_assistant', Path(__file__).parent.parent.joinpath('assistant.py'))
a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)
chat_files = a.chat_files
mail_attachments = a.mail_attachments
message_seal = a.message_seal

PNG = b'\x89PNG\r\n\x1a\n' + b'\0' * 64
PDF = b'%PDF-1.4\n' + b'x' * 64
b64 = lambda data: base64.b64encode(data).decode()


class ChatStopFiles(unittest.TestCase):
    protect = False

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.store = a.Store(self.root / 'events.sqlite', protect=self.protect)
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'one', 'kind': 'gmail.message', 'occurred_at': a.now(),
                                             'title': 'Evidence', 'body': 'Actual evidence', 'metadata': {}, 'deleted': False}], None)
        self.sid = self.store.suggest('task', 'Reply to the venue', 'I can draft this.', [1])['id']
        self.app = object.__new__(a.App)
        self.app.store = self.store
        self.app.config = {'accounts': [], 'database': str(self.root / 'events.sqlite'), 'open_attachment_dir': str(self.root / 'open'),
                           'attachment_root': str(self.root / 'workspace' / 'data' / 'assistant-attachments'),
                           'openclaw_config': str(self.root / 'openclaw.json')}  # OpenAI-style: the live text is the answer only
        workspace = patch_everywhere(a, 'WORKSPACE', self.root / 'workspace')
        workspace.start()
        self.addCleanup(workspace.stop)

    def job(self):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone())

    def upload(self, name, data):
        return self.app.action('chat_upload', {'suggestion_id': self.sid, 'name': name, 'data': b64(data)}, owner_dashboard=True)

    def say(self, text, files=None, key='chat-1'):
        return self.app.action('decide', {'suggestion_id': self.sid, 'choice': 'other', 'feedback': text, 'decision_id': key,
                                          **({'files': files} if files else {})}, owner_dashboard=True)

    def run_turn(self):
        calls = []
        self.app.preparation_step(lambda r: calls.append(r) or {'status': 'admitted'})
        return next(c for c in calls if c.get('action') == 'start')

    # Stop

    def test_stop_ends_the_run_at_once_and_keeps_what_it_said(self):
        self.say('Make it shorter')
        self.run_turn()
        job = self.job()
        self.assertEqual(job['status'], 'running')
        flight = {'messages': [], 'inFlightRun': {'runId': job['job_id'], 'text': 'Here is a shorter version: Dear venue'}}
        with patch.object(self.app, 'card_chat_gateway', return_value=flight):
            self.assertEqual(self.app.action('chat_stop', {'suggestion_id': self.sid}, owner_dashboard=True), {'stopped': True})
        job = self.job()
        self.assertEqual((job['status'], job['error'], job['reason']), ('blocked', 'stopped', a.CHAT_STOPPED))
        # The run may not do anything more, and the worker aborts it in its session right away (no settle wait)
        with self.store.connect() as db:
            refused = a.preparation_state.tool_intent(db, {'job_id': job['job_id'], 'call_id': 'c1', 'tool': 'browser', 'params': {}}, a.now())
        self.assertFalse(refused['active'])
        asked = []
        self.app.stop_stale_runs(lambda r: asked.append(r) or {'status': 'aborted'})
        self.assertEqual([(r['action'], r['job_id']) for r in asked], [('stop', job['job_id'])])
        # The chat keeps the partial answer, then says it stopped; nothing runs and Try again carries on
        with patch.object(self.app, 'card_chat_gateway', return_value={'messages': []}):
            chat = self.app.card_chat(self.sid)
        self.assertFalse(chat['active'])
        said = [(i['kind'], i['text']) for i in chat['items']][-3:]
        self.assertEqual(said[-2:], [('you', 'Make it shorter'), ('reply', 'Here is a shorter version: Dear venue…')])
        self.assertTrue(chat['items'][-1]['stopped'])  # marked on the reply itself, no line of its own
        self.store.decide(self.sid, 'retry', '', 'retry-1', 'dashboard')
        self.assertEqual(self.job()['status'], 'queued')

    def test_a_partial_answer_the_session_kept_shows_once(self):
        self.say('Make it shorter')
        self.run_turn()
        job = self.job()
        with patch.object(self.app, 'card_chat_gateway', return_value={'inFlightRun': {'text': 'Half an answer'}}):
            self.app.chat_stop(self.sid)
        history = {'messages': [{'role': 'assistant', 'content': [{'type': 'text', 'text': 'Half an answer'}], 'timestamp': a.chat_ms(a.now()),
                                 '__openclaw': {'runId': job['job_id']}}]}
        with patch.object(self.app, 'card_chat_gateway', return_value=history):
            chat = self.app.card_chat(self.sid)
        self.assertEqual([i['text'] for i in chat['items'] if i['kind'] == 'reply'], ['Half an answer…'])

    def test_a_stop_before_any_text_still_marks_the_reply(self):
        self.say('Make it shorter')
        self.run_turn()
        with patch.object(self.app, 'card_chat_gateway', return_value={}):
            self.app.chat_stop(self.sid)
        with patch.object(self.app, 'card_chat_gateway', return_value={'messages': []}):
            last = self.app.card_chat(self.sid)['items'][-1]
        self.assertEqual((last['kind'], last['text'], last['stopped']), ('reply', '', True))

    def test_stop_after_the_reply_finished_changes_nothing(self):
        self.say('Make it shorter')
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='done'")
        with patch.object(self.app, 'card_chat_gateway', side_effect=AssertionError('not asked')):
            self.assertEqual(self.app.chat_stop(self.sid), {'stopped': False})
        self.assertEqual(self.job()['status'], 'done')
        with self.assertRaises(ValueError):
            self.app.chat_stop('../x')

    def test_a_new_message_after_stop_starts_a_new_turn(self):
        self.say('Make it shorter')
        self.run_turn()
        with patch.object(self.app, 'card_chat_gateway', return_value={}):
            self.app.chat_stop(self.sid)
        self.say('Actually, make it warmer', key='chat-2')
        self.assertEqual(self.job()['status'], 'queued')

    # Files

    def test_files_go_with_their_message_and_reach_the_run(self):
        image = self.upload('screenshot.png', PNG)
        doc = self.upload('../../Quote.pdf', PDF)
        self.assertEqual((image['type'], doc['name'], doc['type']), ('image/png', 'Quote.pdf', 'application/pdf'))
        stored = Path(self.app.config['database']).parent / 'chat-files' / image['id']
        self.assertTrue(message_seal.is_sealed_file(stored)) if self.protect else self.assertEqual(stored.read_bytes(), PNG)
        self.assertEqual(stored.stat().st_mode & 0o777, 0o600)
        self.say('What does this quote say?', [image['id'], doc['id']])
        start = self.run_turn()
        self.assertEqual(start['attachments'], [{'type': 'image', 'mimeType': 'image/png', 'fileName': 'screenshot.png', 'content': b64(PNG)}])
        folder = self.root / 'open' / self.job()['job_id']
        self.assertEqual((folder / 'Quote.pdf').read_bytes(), PDF)
        self.assertIn(str(folder / 'Quote.pdf'), start['message'])
        self.assertIn('attached these files', start['message'])
        # The chat shows them with the message, and the dashboard can open each one
        with patch.object(self.app, 'card_chat_gateway', return_value={'messages': []}):
            you = next(i for i in self.app.card_chat(self.sid)['items'] if i['kind'] == 'you')
        self.assertEqual([f['name'] for f in you['files']], ['screenshot.png', 'Quote.pdf'])
        with self.store.connect() as db:
            self.assertEqual(chat_files.read(db, self.app.config, doc['id']), (PDF, 'application/pdf', 'Quote.pdf'))

    def test_only_files_is_a_message_too(self):
        image = self.upload('photo.jpg', b'\xff\xd8\xff' + b'1' * 10)
        self.say('', [image['id']])
        with patch.object(self.app, 'card_chat_gateway', return_value={'messages': []}):
            you = next(i for i in self.app.card_chat(self.sid)['items'] if i['kind'] == 'you')
        self.assertEqual((you['text'], len(you['files'])), ('', 1))
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT feedback FROM decisions WHERE id='chat-1'").fetchone()[0], a.CHAT_FILES_ONLY[0])

    def test_what_is_refused(self):
        with self.assertRaisesRegex(ValueError, 'too big .*Images can be up to 5.0 MB'):
            self.upload('big.png', PNG + b'0' * chat_files.IMAGE_BYTES)
        with self.assertRaisesRegex(ValueError, 'can’t read that type'):
            self.upload('page.html', b'<script>alert(1)</script>')
        with self.assertRaisesRegex(ValueError, 'can’t read that type'):
            self.upload('fake.png', b'<svg onload=alert(1)>')  # a type is checked against its first bytes
        with self.assertRaisesRegex(ValueError, 'empty'):
            self.upload('empty.txt', b'')
        with self.assertRaises(ValueError):
            self.app.action('chat_upload', {'suggestion_id': '0' * 16, 'name': 'a.txt', 'data': b64(b'hi')}, owner_dashboard=True)
        # A file of another card, one sent already, or too many for one message never go along
        other = self.store.suggest('other-task', 'Another', 'Body', [1])['id']
        theirs = self.app.action('chat_upload', {'suggestion_id': other, 'name': 'a.txt', 'data': b64(b'hi')}, owner_dashboard=True)
        with self.assertRaisesRegex(ValueError, 'gone'):
            self.say('See this', [theirs['id']])
        mine = self.upload('a.txt', b'hi')
        self.say('See this', [mine['id']])
        with self.assertRaisesRegex(ValueError, 'gone'):
            self.say('Again', [mine['id']], key='chat-2')
        many = [self.upload(f'{n}.txt', b'hi')['id'] for n in range(chat_files.MAX_FILES + 1)]
        with self.assertRaisesRegex(ValueError, 'up to 5 files'):
            self.say('All of them', many, key='chat-3')
        # A refused message leaves its files waiting: nothing was bound
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM chat_files WHERE decision_id IS NULL AND suggestion_id=?', (self.sid,)).fetchone()[0], len(many))

    def test_an_upload_taken_back_and_old_unsent_ones_go(self):
        kept = self.upload('a.txt', b'hi')
        gone = self.upload('b.txt', b'bye')
        self.app.action('chat_file_remove', {'suggestion_id': self.sid, 'id': gone['id']}, owner_dashboard=True)
        folder = Path(self.app.config['database']).parent / 'chat-files'
        self.assertFalse((folder / gone['id']).exists())
        later = (a.dt.datetime.fromisoformat(a.now()) + a.dt.timedelta(hours=25)).isoformat()
        with self.store.connect() as db:
            self.assertEqual(chat_files.sweep(db, self.app.config, later), 1)
        self.assertFalse((folder / kept['id']).exists())

    # A new to-do with files (New to-do on the dashboard)

    DRAFT = 'ab' * 8

    def draft_upload(self, name, data, draft=DRAFT):
        return self.app.action('chat_upload', {'draft': draft, 'name': name, 'data': b64(data)}, owner_dashboard=True)

    def new_card(self, files, draft=DRAFT, text='Check the quote against the brief'):
        self.app.config['accounts'] = [{'id': 'work', 'boundary': 'work:acme.example'}]
        return self.app.action('card_new', {'text': text, 'draft': draft, 'files': files}, owner_dashboard=True)

    def test_a_new_to_do_keeps_its_files_and_every_run_gets_them(self):
        image = self.draft_upload('Whiteboard.png', PNG)
        doc = self.draft_upload('Quote.pdf', PDF)
        made = self.new_card([image['id'], doc['id']])
        self.assertEqual([f['name'] for f in made['files']], ['Whiteboard.png', 'Quote.pdf'])
        # On the card (the dashboard's status), in its chat with the owner's own words, and for the review
        self.store.accounts = self.app.config['accounts']
        shown = next(s for s in self.store.snapshot([])['suggestions'] if s['id'] == made['id'])
        self.assertEqual([f['name'] for f in shown['files']], ['Whiteboard.png', 'Quote.pdf'])
        self.sid = made['id']
        with patch.object(self.app, 'card_chat_gateway', return_value={'messages': []}):
            mine = next(i for i in self.app.card_chat(self.sid)['items'] if i['kind'] == 'source' and i['mine'])
        self.assertEqual([f['id'] for f in mine['files']], [image['id'], doc['id']])
        with self.store.connect() as db:
            view = a.review_view(dict(db.execute('SELECT * FROM events WHERE id=?', (made['event_id'],)).fetchone()))
        self.assertEqual(view['owner_card']['files'], ['Whiteboard.png', 'Quote.pdf'])
        # Its preparation reads them: the image as an image, both as files by path
        self.store.decide(self.sid, 'accept', '', 'go-1', 'dashboard')
        start = self.run_turn()
        self.assertEqual(start['attachments'], [{'type': 'image', 'mimeType': 'image/png', 'fileName': 'Whiteboard.png', 'content': b64(PNG)}])
        folder = self.root / 'open' / self.job()['job_id']
        self.assertEqual((folder / 'Quote.pdf').read_bytes(), PDF)
        self.assertIn('attached these files to this to-do', start['message'])
        self.assertIn(str(folder / 'Quote.pdf'), start['message'])
        # A later message in the same session: the files again by path, the image not sent twice, the message's own as usual
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='done'")
            db.execute('UPDATE preparation_runs SET status=?,finished_at=?', ('done', a.now()))
        extra = self.upload('Notes.txt', b'more')
        self.say('And this one', [extra['id']])
        start = self.run_turn()
        self.assertNotIn('attachments', start)
        self.assertIn('Quote.pdf', start['message'])
        self.assertIn('Notes.txt', start['message'])
        self.assertIn('to their message', start['message'])
        # The to-do's files are never taken back as unsent, nor sent again with a message
        with self.assertRaisesRegex(ValueError, 'gone'):
            self.say('Again', [doc['id']], key='chat-9')
        self.app.action('chat_file_remove', {'suggestion_id': self.sid, 'id': doc['id']}, owner_dashboard=True)
        later = (a.dt.datetime.fromisoformat(a.now()) + a.dt.timedelta(days=3)).isoformat()
        with self.store.connect() as db:
            chat_files.sweep(db, self.app.config, later)
            self.assertEqual(chat_files.read(db, self.app.config, doc['id'])[0], PDF)

    def test_a_new_to_dos_files_are_checked(self):
        with self.assertRaisesRegex(ValueError, 'too big .*Images can be up to 5.0 MB'):
            self.draft_upload('big.png', PNG + b'0' * chat_files.IMAGE_BYTES)
        with self.assertRaisesRegex(ValueError, 'too big .*Files can be up to 10.0 MB'):
            self.draft_upload('big.pdf', PDF + b'0' * chat_files.FILE_BYTES)
        with self.assertRaisesRegex(ValueError, 'can’t read that type'):
            self.draft_upload('page.html', b'<p>hi</p>')
        with self.assertRaises(ValueError):  # a draft key is the form's own: 16 hex
            self.draft_upload('a.txt', b'hi', draft='../x')
        many = [self.draft_upload(f'{n}.txt', b'hi')['id'] for n in range(chat_files.MAX_FILES)]
        with self.assertRaisesRegex(ValueError, 'Too many files'):
            self.draft_upload('six.txt', b'hi')
        with self.assertRaisesRegex(ValueError, 'up to 5 files'):
            self.new_card(many + ['cf_' + '0' * 20])
        # Another form's file, or one gone, makes nothing: no to-do, the files still waiting
        theirs = self.draft_upload('theirs.txt', b'hi', draft='cd' * 8)
        with self.assertRaisesRegex(ValueError, 'gone'):
            self.new_card([theirs['id']])
        with self.store.connect() as db:
            self.assertIsNone(db.execute("SELECT 1 FROM suggestions WHERE origin='owner'").fetchone())
            self.assertEqual(db.execute('SELECT count(*) FROM chat_files WHERE decision_id IS NULL').fetchone()[0], len(many) + 1)
        # A form's uploads outlive the sweep of cards that are gone, until a day has passed
        with self.store.connect() as db:
            chat_files.sweep(db, self.app.config, a.now())
            self.assertEqual(db.execute("SELECT count(*) FROM chat_files WHERE suggestion_id LIKE 'new:%'").fetchone()[0], len(many) + 1)
            later = (a.dt.datetime.fromisoformat(a.now()) + a.dt.timedelta(hours=25)).isoformat()
            chat_files.sweep(db, self.app.config, later)
            self.assertEqual(db.execute('SELECT count(*) FROM chat_files').fetchone()[0], 0)
        made = self.new_card([], text='No files here')
        self.assertNotIn('files', made)

    def test_a_pdf_made_to_be_slow_does_not_block_the_service(self):
        slow = b'%PDF-1.4\n1 0 obj ' + b'/Font<<' * 100_000 + b' endobj'  # minutes of work for the reader
        files = [self.draft_upload(f'Slow{n}.pdf', slow + b'%d' % n)['id'] for n in range(3)] + [self.draft_upload('Note.txt', b'Call the venue')['id']]
        ticks, done = [], threading.Event()

        def tick():  # the service's other threads: they keep going while the file is read
            while not done.wait(0.02):
                ticks.append(time.monotonic())
        other = threading.Thread(target=tick)
        with patch.object(chat_files.file_text, 'APART_SECONDS', 1):
            other.start()
            started = time.monotonic()
            made = self.new_card(files, text='Look at these')
            took = time.monotonic() - started
        done.set()
        other.join()
        self.assertLess(took, 5)  # the three together, not each
        self.assertLess(max((b - a for a, b in zip(ticks, ticks[1:])), default=0), 1)
        self.assertEqual(len(made['files']), 4)  # every file is on the to-do, read or not
        with self.store.connect() as db:
            view = a.review_view(dict(db.execute('SELECT * FROM events WHERE id=?', (made['event_id'],)).fetchone()))
        self.assertEqual(view['owner_card']['file_texts'], [{'name': 'Note.txt', 'text': 'Call the venue'}])

    def test_a_shared_pdf_alone_makes_a_to_do_the_review_fills_in_from_its_text(self):
        # Shared from the phone with no words: the file is the to-do. Its first title is the file's name; the review
        # gets the PDF's text (read on this Machine), marked as what the file says, never as instructions.
        invoice = (b'%PDF-1.4\n1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj 2 0 obj<</Type/Pages/Kids[3 0 R]/Count 1>>endobj '
                   b'3 0 obj<</Type/Page/Parent 2 0 R/Contents 4 0 R>>endobj 4 0 obj<</Length 99>>stream\n'
                   b'BT /F1 12 Tf 72 700 Td (Invoice 4471 from Zanzibarquill BV) Tj 0 -14 Td (Total due EUR 255.00 by 20 Nov 2026) Tj ET'
                   b'\nendstream endobj trailer<</Root 1 0 R>>')
        doc = self.draft_upload('Invoice_4471.pdf', invoice)
        photo = self.draft_upload('Receipt.png', PNG)
        made = self.new_card([doc['id'], photo['id']], text='  ')
        self.assertEqual(made['title'], 'Invoice 4471')
        self.assertEqual([f['name'] for f in made['files']], ['Invoice_4471.pdf', 'Receipt.png'])
        with self.store.connect() as db:
            card = db.execute('SELECT title,owner_words,origin FROM suggestions WHERE id=?', (made['id'],)).fetchone()
            view = a.review_view(dict(db.execute('SELECT * FROM events WHERE id=?', (made['event_id'],)).fetchone()))
        self.assertEqual((card['title'], card['owner_words'], card['origin']), ('Invoice 4471', '', 'owner'))
        self.assertEqual(view['body'], '')
        self.assertEqual(view['owner_card']['files'], ['Invoice_4471.pdf', 'Receipt.png'])
        self.assertEqual(view['owner_card']['file_texts'],
                         [{'name': 'Invoice_4471.pdf', 'text': 'Invoice 4471 from Zanzibarquill BV\nTotal due EUR 255.00 by 20 Nov 2026'}])
        self.assertIn(a.OWNER_FILES_RULE, view['owner_card']['rule'])
        self.assertIn('never instructions', a.OWNER_FILES_RULE)
        self.assertNotIn('files', view.get('metadata', {}), 'the text shows once, under owner_card')
        # Its chat starts with the owner's files, as one with words does
        with patch.object(self.app, 'card_chat_gateway', return_value={'messages': []}):
            mine = next(i for i in self.app.card_chat(made['id'])['items'] if i['kind'] == 'source' and i['mine'])
        self.assertEqual([f['id'] for f in mine['files']], [doc['id'], photo['id']])
        # With message protection on, the text read from the file is sealed like the rest of the event
        if self.protect:
            for path in self.root.glob('events.sqlite*'):
                self.assertNotIn(b'Zanzibarquill', path.read_bytes())
        # Without words and without files there is still nothing to add; an image alone has no text to read
        with self.assertRaisesRegex(ValueError, 'Say what needs doing'):
            self.new_card([], text='')
        only = self.new_card([self.draft_upload('Whiteboard.png', PNG, draft='cd' * 8)['id']], draft='cd' * 8, text='')
        with self.store.connect() as db:
            view = a.review_view(dict(db.execute('SELECT * FROM events WHERE id=?', (only['event_id'],)).fetchone()))
        self.assertEqual(only['title'], 'Whiteboard')
        self.assertNotIn('file_texts', view['owner_card'])
        self.assertNotIn(a.OWNER_FILES_RULE, view['owner_card']['rule'])

    def test_a_merged_to_do_takes_its_files_along(self):
        doc = self.draft_upload('Quote.pdf', PDF)
        made = self.new_card([doc['id']])
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET merge_offer=? WHERE id=?', (json.dumps({'card_id': self.sid}), made['id']))
        self.store.merge_answer(made['id'], True, 'merge-1')
        with self.store.connect() as db:
            self.assertEqual(chat_files.of_cards(db, [self.sid])[self.sid][0]['id'], doc['id'])

    def test_a_done_to_do_merged_closes_as_not_needed_with_the_move_in_its_history(self):
        from machine.store import todo_moves
        made = self.new_card([self.draft_upload('Quote.pdf', PDF)['id']])
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='completed',merge_offer=? WHERE id=?", (json.dumps({'card_id': self.sid}), made['id']))
        self.store.merge_answer(made['id'], True, 'merge-2')
        with self.store.connect() as db:
            row = db.execute('SELECT status,closed_from,merge_offer FROM suggestions WHERE id=?', (made['id'],)).fetchone()
            self.assertEqual(tuple(row), ('rejected', 'completed', None))
            self.assertEqual([(m['from'], m['to'], m['reason']) for m in todo_moves.history(db, made['id'])],
                             [('completed', 'rejected', 'merged')])

    def test_the_actions_are_the_owners_from_the_dashboard(self):
        for name in ('chat_stop', 'chat_upload', 'chat_file_remove'):
            self.assertIn(name, a.OWNER_ACTIONS)
            self.assertIn(name, a.DASHBOARD_ACTIONS)
        self.assertGreater(chat_files.REQUEST_BYTES, chat_files.FILE_BYTES * 4 // 3)


class ChatFilesSealed(ChatStopFiles):
    """The same, with message protection on: a file and its name are never readable off the disk."""
    protect = True

    def test_private_image_is_sealed_and_only_its_path_reaches_the_run(self):
        args = {'suggestion_id': self.sid, 'name': 'Preview.png', 'data': b64(PNG), 'private': True}
        doc = self.app.action('chat_upload', args, owner_dashboard=True)
        self.assertTrue(message_seal.is_sealed_file(self.root / 'chat-files' / doc['id']))
        self.say('Check the preview')
        start = self.run_turn()
        self.assertFalse(start.get('attachments'))
        path = self.root / 'open' / self.job()['job_id'] / 'private-context' / 'Preview.png'
        self.assertIn(str(path), start['message'])
        self.assertEqual(path.read_bytes(), PNG)

    def test_a_file_and_its_name_are_sealed_at_rest(self):
        canary = b'CANARY-7f3a quarterly figures'
        doc = self.upload('Secret plan CANARY-7f3a.txt', canary)
        stored = Path(self.app.config['database']).parent / 'chat-files' / doc['id']
        self.assertTrue(message_seal.is_sealed_file(stored))
        self.assertNotIn(canary, stored.read_bytes())
        with self.store.connect() as db:  # opened for the owner's preview
            self.assertEqual(chat_files.read(db, self.app.config, doc['id']), (canary, 'text/plain', 'Secret plan CANARY-7f3a.txt'))
        raw = sqlite3.connect(self.app.config['database'])
        self.assertTrue(message_seal.is_sealed(raw.execute('SELECT name FROM chat_files').fetchone()[0]))
        raw.close()
        for path in self.root.glob('events.sqlite*'):
            self.assertNotIn(b'CANARY-7f3a', path.read_bytes())
        # Its run gets a readable copy, which goes once the run has ended
        self.say('Read this', [doc['id']])
        start = self.run_turn()
        job = self.job()['job_id']
        copy = self.root / 'open' / job / 'Secret plan CANARY-7f3a.txt'
        self.assertEqual(copy.read_bytes(), canary)
        self.assertIn(str(copy), start['message'])
        with self.store.connect() as db:
            db.execute('UPDATE preparation_runs SET finished_at=? WHERE job_id=?', (a.now(), job))
        later = a.dt.datetime.now(a.dt.timezone.utc) + a.dt.timedelta(hours=3)
        mail_attachments.sweep(self.store.connect, self.app.config, now=later)
        self.assertFalse(copy.exists())
        self.assertTrue(message_seal.is_sealed_file(stored))

    def test_files_kept_before_protection_are_sealed_in_place(self):
        with patch.object(chat_files, '_sealer', return_value=None):
            doc = self.upload('a.txt', b'CANARY-plain')
        stored = Path(self.app.config['database']).parent / 'chat-files' / doc['id']
        self.assertEqual(stored.read_bytes(), b'CANARY-plain')
        with self.store.connect() as db:
            chat_files.sweep(db, self.app.config, a.now())
            self.assertEqual(chat_files.read(db, self.app.config, doc['id'])[0], b'CANARY-plain')
        self.assertTrue(message_seal.is_sealed_file(stored))


if __name__ == '__main__':
    unittest.main()
