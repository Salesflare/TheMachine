"""Email files as knowledge (machine/search/attachment_passages.py): a PDF's pages, a Word file's headings, a workbook's cells and a
deck's slides kept in parts under the email they came with, read in history's gaps a few at a time, once a file per
mailbox, gone with the email, sealed with message protection, never a signal, and found by a to-do's preparation and Ask
with the file and where in it."""
import base64
import datetime as dt
import json
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

from machine.search import attachment_passages as ap
import machine.main as machine_main
from machine.search import passages
from machine.runs import experience, run_record
from machine.store import runtime_items
from machine.text import encoded
import timeutil
from machine.app import ask_memory
from machine.sources.reading import SourceError
import office_fixtures
from machine.runs import preparation_state
from test_file_text import two_pages

DECK = office_fixtures.deck([['Pricing plan', 'The Pro tier costs 49 per seat for the zanzibar rollout'], ['Timeline', 'Ship in March']])
SHEET = office_fixtures.workbook({'Prices': [['Item', 'Price'], ['Blue widget', 42.5], ['Quillfeather gadget', 77]]})
WORD = office_fixtures.word([('Heading1', 'Terms'), ('', 'Payment within 30 days of the marmalade invoice.')])
PDF = two_pages()  # "Invoice 4471 ... Total due: EUR 255.00" on page 1, "Please pay by 20 November 2026." on page 2


def part(n, name, mime, data):
    return {'partId': str(n), 'mimeType': mime, 'filename': name, 'headers': [{'name': 'Content-Disposition', 'value': 'attachment'}],
            'body': {'size': len(data), 'attachmentId': f'att-{name}-{len(data)}'}}


def payload(*files):
    text = base64.urlsafe_b64encode(b'See attached.').decode()
    return {'partId': '', 'mimeType': 'multipart/mixed', 'parts': [{'partId': '0', 'mimeType': 'text/plain', 'filename': '', 'body': {'size': 13, 'data': text}},
                                                                    *(part(i, n, m, d) for i, (n, m, d) in enumerate(files, 1))]}


class Mailbox:
    """A made-up Gmail behind gog_read: messages by id, their files' bytes by attachment id, what was read."""

    def __init__(self):
        self.messages, self.files, self.reads, self.fail = {}, {}, [], None

    def add(self, message_id, *files):
        self.messages[message_id] = {'id': message_id, 'payload': payload(*files)}
        for name, _, data in files:
            self.files[f'att-{name}-{len(data)}'] = data

    def __call__(self, config, account, service, version, method, params, scope):
        self.reads.append(method)
        if self.fail:
            raise self.fail
        if method == 'gmail.users.getProfile':
            return {'emailAddress': account['email'], 'historyId': '9'}
        if method == 'gmail.users.messages.get':
            if params['id'] not in self.messages:
                raise SourceError('gmail', 404)
            return self.messages[params['id']]
        if method == 'gmail.users.messages.attachments.get':
            return {'data': base64.urlsafe_b64encode(self.files[params['id']]).decode()}
        raise AssertionError(method)


class Base(unittest.TestCase):
    protect = False

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.store = machine_main.Store(Path(self.tmp.name) / 'events.sqlite', protect=self.protect)
        self.app = object.__new__(machine_main.App)
        self.app.store = self.store
        self.app.config = {'accounts': [{'id': 'mail', 'service': 'gmail', 'transport': 'gog', 'email': 'owner@acme.example', 'boundary': 'work:acme'},
                                        {'id': 'home', 'service': 'gmail', 'transport': 'gog', 'email': 'owner@home.example', 'boundary': 'personal'}]}
        self.box = Mailbox()
        for target in ('sources.gog_read', 'machine.sources.gmail.gog_read'):
            patcher = patch(target, self.box)
            patcher.start()
            self.addCleanup(patcher.stop)
        with self.store.connect() as db:
            for account in ('mail', 'home'):
                db.execute('INSERT INTO milestones(name,at) VALUES(?,?)', ('first_import:' + account, timeutil.now()))

    def email(self, source_id, subject, *files, account='mail', listed=True, deleted=False, at=None, body='See attached.'):
        """A collected email, its files in the made-up mailbox; its kept list names them unless listed is False."""
        self.box.add(source_id, *files)
        meta = {'from': 'Sam <sam@client.example>', 'thread_id': source_id}
        if listed:
            meta['attachments'] = [{'name': n, 'type': m} for n, m, _ in files]
        self.store.commit_page(account, {}, [{'account_id': account, 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': at or timeutil.now(),
                                              'title': subject, 'body': body, 'metadata': meta, 'deleted': deleted, 'reviewed': True}])
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (source_id,)).fetchone()[0]

    def run_steps(self, most=20):
        for _ in range(most):
            if not ap.step(self.app):
                return
        self.fail('the steps never ended')

    def found(self, words, accounts=('mail', 'home')):
        with self.store.connect() as db:
            return ap.search(db, list(accounts), words, 6)

    def downloads(self):
        return self.box.reads.count('gmail.users.messages.attachments.get')


PPTX = 'application/vnd.openxmlformats-officedocument.presentationml.presentation'
XLSX = 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
DOCX = 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'


class Readers(unittest.TestCase):
    def test_each_format_says_where_its_text_is(self):
        def wheres(name, data):
            return [(passages.where(p['ref']), p['text']) for p in passages.split(ap.file_blocks(name, data))]
        self.assertEqual(wheres('Deck.pptx', DECK), [('Deck.pptx · slide 1 · Pricing plan', 'The Pro tier costs 49 per seat for the zanzibar rollout'),
                                                     ('Deck.pptx · slide 2 · Timeline', 'Ship in March')])
        self.assertEqual(wheres('Prices.xlsx', SHEET), [('Prices.xlsx · Prices!A1:B3', 'Item | Price\nBlue widget | 42.5\nQuillfeather gadget | 77')])
        self.assertEqual(wheres('Terms.docx', WORD), [('Terms.docx · Terms', 'Payment within 30 days of the marmalade invoice.')])
        self.assertEqual([w for w, _ in wheres('Invoice.pdf', PDF)], ['Invoice.pdf · p. 1', 'Invoice.pdf · p. 2'])

    def test_a_sheet_row_names_its_header_and_its_gaps(self):
        data = office_fixtures.workbook({'Q3': [['Region', 'Owner', 'Target'], ['North', '', 120]]})
        rows = ap.file_blocks('q.xlsx', data)
        self.assertEqual(rows[1], {'text': 'North |  | 120', 'row': 2, 'cols': 3, 'tab': 'Q3', 'header': 'Region | Owner | Target', 'file': 'q.xlsx'})

    def test_damaged_hostile_or_too_large_files_give_nothing(self):
        self.assertEqual(ap.file_blocks('x.xlsx', b'not a zip'), [])
        self.assertEqual(ap.file_blocks('x.pdf', b'not a pdf'), [])
        self.assertEqual(ap.file_blocks('x.zip', SHEET), [])
        bomb = office_fixtures._zip({'word/document.xml': '<!DOCTYPE d [<!ENTITY a "aaaa">]><d>&a;</d>'})
        self.assertEqual(ap.file_blocks('x.docx', bomb), [])
        xlsx = office_fixtures._zip({'xl/workbook.xml': '<!DOCTYPE w [<!ENTITY a "a">]><workbook/>'})
        self.assertEqual(ap.file_blocks('x.xlsx', xlsx), [])
        with patch.object(ap, 'MAX_FILE', 100):
            self.assertEqual(ap.file_blocks('Deck.pptx', DECK), [])
        with patch.object(ap, 'MAX_ENTRY', 50):  # in this process: the reader's own process has the shipped caps
            self.assertEqual(ap.read_blocks('slides', DECK), [])
            self.assertEqual(ap.read_blocks('word', WORD), [])

    def test_an_office_file_is_read_in_its_own_process_and_a_stuck_one_gives_nothing(self):
        with patch.object(ap.subprocess, 'run', wraps=ap.subprocess.run) as run:
            self.assertTrue(ap.file_blocks('Deck.pptx', DECK))
        self.assertIn('-I', run.call_args.args[0])
        self.assertEqual(run.call_args.kwargs['timeout'], ap.APART_SECONDS)
        with patch.object(ap.subprocess, 'run', side_effect=ap.subprocess.TimeoutExpired('python', 1)):
            self.assertEqual(ap.file_blocks('Prices.xlsx', SHEET), [])
        failed = ap.subprocess.CompletedProcess([], 1, b'', b'MemoryError')
        with patch.object(ap.subprocess, 'run', return_value=failed):
            self.assertEqual(ap.file_blocks('Terms.docx', WORD), [])

    def test_a_sheet_counts_its_cells_against_the_room_while_reading(self):
        wide = office_fixtures._zip({
            'xl/workbook.xml': f'<workbook xmlns="{office_fixtures.S}" xmlns:r="{office_fixtures.R}"><sheets><sheet name="W" r:id="rId1"/></sheets></workbook>',
            'xl/_rels/workbook.xml.rels': f'<Relationships xmlns="{office_fixtures.PKG}"><Relationship Id="rId1" Target="worksheets/sheet1.xml"/></Relationships>',
            'xl/worksheets/sheet1.xml': f'<worksheet xmlns="{office_fixtures.S}"><sheetData>'
            + ''.join(f'<row r="{r}"><c r="A{r}" t="inlineStr"><is><t>{"x" * 5000}</t></is></c><c r="XFD{r}"><v>1</v></c></row>' for r in range(1, 400))
            + '</sheetData></worksheet>'})
        rows = ap.read_blocks('sheet', wide)
        self.assertLessEqual(sum(len(r['text']) for r in rows), ap.FILE_CHARS)
        self.assertTrue(all(r['cols'] <= ap.COLS for r in rows))  # a cell far to the right never makes a row 16,384 wide
        self.assertLess(len(rows), 15)

    def test_a_file_keeps_at_most_its_share(self):
        big = office_fixtures.workbook({'Log': [[f'line {i} ' + 'word ' * 20] for i in range(5000)]})
        with patch.object(ap, 'SHEET_ROWS', 10_000):
            rows = ap.read_blocks('sheet', big)
        self.assertLessEqual(sum(len(r['text']) for r in rows), ap.FILE_CHARS)
        self.assertGreater(len(rows), 100)


class Indexing(Base):
    def test_an_emails_files_are_found_with_the_file_and_the_place(self):
        event = self.email('m1', 'Proposal', ('Deck.pptx', PPTX, DECK), ('Prices.xlsx', XLSX, SHEET), ('Terms.docx', DOCX, WORD))
        self.run_steps()
        hit = self.found('Pro tier zanzibar')[0]
        self.assertEqual((hit['event_id'], ap.where(hit['ref'])), (event, ('Deck.pptx', 'slide 1 · Pricing plan')))
        self.assertTrue(hit['head'].startswith('Proposal › Deck.pptx'))
        self.assertEqual(ap.where(self.found('Quillfeather')[0]['ref']), ('Prices.xlsx', 'Prices!A1:B3'))
        self.assertEqual(ap.where(self.found('marmalade')[0]['ref']), ('Terms.docx', 'Terms'))

    def test_a_file_is_knowledge_never_a_signal(self):
        self.email('m1', 'Invoice', ('Invoice.pdf', 'application/pdf', PDF))
        with self.store.connect() as db:
            before = [tuple(r) for r in db.execute('SELECT id,version,analyzed_version,ingested_at FROM events')]
            todos = db.execute('SELECT count(*) FROM suggestions').fetchone()[0]
        self.run_steps()
        self.assertTrue(self.found('pay by November'))
        with self.store.connect() as db:
            self.assertEqual([tuple(r) for r in db.execute('SELECT id,version,analyzed_version,ingested_at FROM events')], before)
            self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], todos)

    def test_notes_and_documents_searches_never_see_email_files(self):
        self.email('m1', 'Invoice', ('Invoice.pdf', 'application/pdf', PDF))
        self.run_steps()
        with self.store.connect() as db:
            self.assertEqual(passages.search(db, ['mail'], 'pay by November', 6), [])  # the notes kinds only, as before
        passages.backfill(self.store)
        self.assertTrue(self.found('pay by November'))

    def test_the_same_file_is_read_once_and_the_next_email_holds_it_when_the_first_goes(self):
        old = self.email('m1', 'Invoice', ('Invoice.pdf', 'application/pdf', PDF))
        new = self.email('m2', 'Fwd: Invoice', ('Invoice.pdf', 'application/pdf', PDF))
        self.run_steps()
        self.assertEqual(self.downloads(), 1)
        self.assertEqual({h['event_id'] for h in self.found('pay by November')}, {new})  # the newest holds it
        self.store.commit_page('mail', {}, [{'account_id': 'mail', 'source_id': 'm2', 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
                                             'title': 'Fwd: Invoice', 'body': '', 'metadata': {}, 'deleted': True, 'reviewed': True}])
        self.assertEqual(self.found('pay by November'), [])
        self.run_steps()
        self.assertEqual(self.downloads(), 2)
        self.assertEqual({h['event_id'] for h in self.found('pay by November')}, {old})

    def test_another_mailbox_reads_its_own_copy(self):
        self.email('m1', 'Invoice', ('Invoice.pdf', 'application/pdf', PDF))
        self.email('h1', 'Invoice', ('Invoice.pdf', 'application/pdf', PDF), account='home')
        self.run_steps()
        self.assertEqual(self.downloads(), 2)
        self.assertEqual(len(self.found('pay by November', ['mail'])), 1)
        self.assertEqual(len(self.found('pay by November', ['home'])), 1)

    def test_an_email_removed_takes_its_files_parts(self):
        self.email('m1', 'Invoice', ('Invoice.pdf', 'application/pdf', PDF))
        self.run_steps()
        from machine.store.core import exclude_sources
        with self.store.connect() as db:
            exclude_sources(db, 'mail', ['m1'])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM doc_passages').fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT count(*) FROM attachment_files').fetchone()[0], 0)

    def test_new_and_older_mail_are_both_reached_in_small_steps(self):
        with patch.object(ap, 'WINDOW', 3):
            first = self.email('m1', 'Old offer', ('Invoice.pdf', 'application/pdf', PDF))
            for i in range(6):
                self.email(f'x{i}', f'Note {i}')
            self.assertTrue(ap.step(self.app))  # the first step starts at the newest id and walks down
            last = self.email('m9', 'New deck', ('Deck.pptx', PPTX, DECK))
            self.run_steps()
        self.assertEqual({h['event_id'] for h in self.found('pay by November')}, {first})
        self.assertEqual({h['event_id'] for h in self.found('Pro tier zanzibar')}, {last})

    def test_outlook_and_imap_mail_is_read_only_within_the_days_their_deletion_check_covers(self):
        from machine.sources.gmail import GONE_DAYS
        self.app.config['accounts'].append({'id': 'ol', 'service': 'outlook', 'transport': 'broker', 'email': 'owner@acme.example', 'boundary': 'work:acme'})
        old = (timeutil.clock() - dt.timedelta(days=GONE_DAYS + 5)).isoformat()
        recent = (timeutil.clock() - dt.timedelta(days=GONE_DAYS - 5)).isoformat()
        self.email('o1', 'Old offer', ('Old.pdf', 'application/pdf', PDF), account='ol', at=old)
        self.email('o2', 'New offer', ('New.pdf', 'application/pdf', PDF), account='ol', at=recent)
        self.email('g1', 'Old Gmail offer', ('Gmail.pdf', 'application/pdf', PDF), at=old)  # Gmail names every deletion
        self.run_steps()
        files = {ap.where(h['ref'])[0] for h in self.found('pay by November', ['ol', 'mail'])}
        self.assertEqual(files, {'New.pdf', 'Gmail.pdf'})
        with self.store.connect() as db:  # an Outlook email queued before it aged out is let go unread
            db.execute("INSERT INTO attachment_files(event_id,account_id,digest,held) SELECT id,'ol','',NULL FROM events WHERE source_id='o1'")
        self.run_steps()
        self.assertNotIn('Old.pdf', {ap.where(h['ref'])[0] for h in self.found('pay by November', ['ol'])})

    def test_a_step_reads_a_few_emails(self):
        for i in range(ap.READS + 2):
            self.email(f'm{i}', f'Invoice {i}', (f'Invoice{i}.pdf', 'application/pdf', PDF))
        ap.step(self.app)
        self.assertEqual(self.box.reads.count('gmail.users.messages.get'), ap.READS)

    def test_mail_without_a_kept_list_a_shared_mailbox_and_other_files_are_not_read(self):
        self.email('m1', 'Old invoice', ('Invoice.pdf', 'application/pdf', PDF), listed=False)
        self.email('m2', 'Photo', ('Beach.jpg', 'image/jpeg', b'\xff\xd8'))
        self.app.config['accounts'].append({'id': 'team', 'service': 'gmail', 'shared': True, 'email': 'team@acme.example'})
        self.email('t1', 'Shared invoice', ('Invoice.pdf', 'application/pdf', PDF), account='team')
        self.run_steps()
        self.assertNotIn('gmail.users.messages.get', self.box.reads)

    def test_it_waits_for_the_first_import_and_for_the_mailboxs_own_sync(self):
        self.email('m1', 'Invoice', ('Invoice.pdf', 'application/pdf', PDF))
        with self.store.connect() as db:
            db.execute("DELETE FROM milestones WHERE name='first_import:mail'")
        self.run_steps()
        self.assertEqual(self.box.reads, [])
        with self.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at) VALUES('first_import:mail',?)", (timeutil.now(),))
        self.app.collector_resting = {'home'}  # the mail collector reads now
        self.run_steps()
        self.assertEqual(self.box.reads, [])
        self.app.collector_resting = {'home', 'mail'}
        self.run_steps()
        self.assertTrue(self.found('pay by November'))

    def test_a_429_rests_all_history_work_and_another_failure_rests_that_mailbox(self):
        self.email('m1', 'Invoice', ('Invoice.pdf', 'application/pdf', PDF))
        self.box.fail = SourceError('gmail', 429, retry_after=120)
        self.assertFalse(self.app.history_attachments())
        self.assertGreater(self.app.history_rested, 0)
        self.box.fail = SourceError('gmail', 403)
        self.assertTrue(self.app.history_attachments() in (True, False))
        self.assertIn('mail', self.app.attachments_resting)
        self.box.fail, self.box.reads = None, []
        ap.step(self.app)
        self.assertEqual(self.box.reads, [])  # resting
        self.app.attachments_resting.clear()
        self.run_steps()
        self.assertTrue(self.found('pay by November'))

    def test_history_steps_turn_to_email_files_every_other_step_and_with_history_off(self):
        self.email('m1', 'Invoice', ('Invoice.pdf', 'application/pdf', PDF))
        with patch.object(machine_main.App, 'history_hold', return_value=None), \
                patch.object(machine_main.App, 'history_depths', return_value={}), \
                patch.object(machine_main.App, 'history_mail_spacing', return_value=False):
            self.assertTrue(self.app.history_step())
        self.run_steps()
        self.assertTrue(self.found('pay by November'))


class ReadAgain(Base):
    """The PDF reader learned new kinds: the emails whose PDF gave no text are read once more (read_again)."""

    def older(self):
        """What a Machine has whose reader couldn't read these: all mail looked at, nothing kept of the PDFs."""
        with patch.object(ap, 'pdf_blocks', lambda data: []), patch.dict(ap.READERS, {'pdf': lambda data: []}):
            self.run_steps()
        with self.store.connect() as db:
            db.execute("DELETE FROM attachment_scan WHERE name GLOB 'reader *' OR name GLOB 'start *'")
        self.box.reads.clear()
        self.app.config[ap.AGAIN] = True

    def test_once_newest_first_and_only_what_gave_no_text(self):
        events = [self.email(f'm{i}', f'Invoice {i}', (f'Invoice{i}.pdf', 'application/pdf', PDF + b' ' * i)) for i in range(5)]
        self.email('deck', 'Deck', ('Deck.pptx', PPTX, DECK))
        self.email('note', 'Note')
        self.older()
        self.assertTrue(ap.step(self.app))
        self.assertEqual({h['event_id'] for h in self.found('pay by November')}, set(events[-ap.READS:]))
        self.app.attachments_resting = {}  # a restart in between
        self.run_steps()
        self.assertEqual({h['event_id'] for h in self.found('pay by November')}, set(events))
        self.assertEqual(self.downloads(), 5, 'not the deck, whose text is kept')
        with self.store.connect() as db:
            db.execute('DELETE FROM attachment_files')
        self.run_steps()
        self.assertEqual(self.downloads(), 5, 'once')

    def test_on_a_hosted_machine_it_begins_at_a_moment_of_its_own(self):
        event = self.email('m1', 'Invoice', ('Invoice.pdf', 'application/pdf', PDF))
        self.older()
        self.app.config['manage_url'] = 'https://x.example'
        clock = timeutil.clock()
        with patch.object(ap.hosted_load.random, 'uniform', lambda low, high: high / 2):
            self.run_steps()
            self.assertEqual(self.found('pay by November'), [])
            with patch.object(ap.timeutil, 'clock', lambda: clock + dt.timedelta(hours=5)):
                self.run_steps()
            self.assertEqual(self.found('pay by November'), [], 'the same moment each time it is asked')
            new = self.email('m2', 'New', ('New.pdf', 'application/pdf', PDF + b' '))
            self.run_steps()
            self.assertEqual({h['event_id'] for h in self.found('pay by November')}, {new}, 'new mail does not wait for it')
            with patch.object(ap.timeutil, 'clock', lambda: clock + dt.timedelta(hours=7)):
                self.run_steps()
        self.assertEqual({h['event_id'] for h in self.found('pay by November')}, {event, new})

    def test_it_rests_at_night_and_gives_way(self):
        self.app.config['manage_url'] = 'https://x.example'
        with self.store.connect() as db:
            db.execute('INSERT INTO attachment_scan(name,id) VALUES(?,7)', (f'reader {ap.READER}',))
        went, busy = [], [None]
        self.app.admin_gives_way = lambda since: (since or time.monotonic()) if busy[0] else None
        with patch.object(ap, 'step', lambda app: went.append(1) or True), patch('machine.app.history.now', lambda: at):
            at = '2026-01-10T01:00:00+00:00'  # 02:00 in Brussels
            self.assertFalse(self.app.history_attachments())
            at, busy[0] = '2026-01-10T09:00:00+00:00', True
            self.assertFalse(self.app.history_attachments())
            self.app.pdf_waits -= 121
            self.assertTrue(self.app.history_attachments(), 'for two minutes at most')
            busy[0] = None
            self.assertTrue(self.app.history_attachments())
            with self.store.connect() as db:
                db.execute('UPDATE attachment_scan SET id=0')
            at, busy[0] = '2026-01-10T01:00:00+00:00', True
            self.assertTrue(self.app.history_attachments(), 'the files of new mail do not wait')

    def test_an_email_with_one_file_kept_and_a_pdf_that_was_not(self):
        event = self.email('m1', 'Offer', ('Terms.docx', DOCX, WORD), ('Invoice.pdf', 'application/pdf', PDF))
        self.older()
        self.run_steps()
        self.assertEqual({ap.where(h['ref'])[0] for q in ('pay by November', 'marmalade') for h in self.found(q)}, {'Terms.docx', 'Invoice.pdf'})
        self.assertEqual({h['event_id'] for h in self.found('marmalade')}, {event})

    def test_never_before_mail_that_waits_and_not_older_than_that(self):
        old = self.email('m0', 'Very old', ('Old.pdf', 'application/pdf', PDF + b'  '), at=(timeutil.clock() - dt.timedelta(days=ap.AGAIN_DAYS + 5)).isoformat())
        again = self.email('m1', 'Invoice', ('Invoice.pdf', 'application/pdf', PDF))
        self.older()
        new = [self.email(f'n{i}', f'New {i}', (f'New{i}.pdf', 'application/pdf', PDF + b' ' * (i + 3))) for i in range(ap.READS + 1)]
        for want in (new[1:], new, [again, *new]):
            ap.step(self.app)
            self.assertEqual({h['event_id'] for h in self.found('pay by November')}, set(want))
        self.run_steps()
        self.assertNotIn(old, {h['event_id'] for h in self.found('pay by November')})

    def counts(self, **args):
        found = self.app.pdf_again_counts('pdf_again_counts', args)
        while found.get('counting'):
            time.sleep(.01)
            found = self.app.pdf_again_counts('pdf_again_counts', {})
        return found

    def test_nothing_while_the_setting_is_off_and_the_count_says_what_it_comes_to(self):
        for i in range(4):
            self.email(f'm{i}', f'Invoice {i}', (f'Invoice{i}.pdf', 'application/pdf', PDF + b' ' * i))
        self.email('two', 'Offer', ('Terms.docx', DOCX, WORD), ('Offer.pdf', 'application/pdf', PDF + b' ' * 9))
        self.email('old', 'Old', ('Old.pdf', 'application/pdf', PDF), at=(timeutil.clock() - dt.timedelta(days=ap.AGAIN_DAYS + 5)).isoformat())
        self.older()
        self.app.config[ap.AGAIN] = False
        with self.store.connect() as db:
            before = [tuple(r) for r in db.execute('SELECT * FROM attachment_scan UNION ALL SELECT event_id,held FROM attachment_files')]
        with patch.object(ap, 'WINDOW', 2):
            found = self.counts()
        self.assertEqual({k: found[k] for k in ('emails', 'files', 'with_a_file_kept', 'mail_calls_at_most', 'model_tokens')},
                         {'emails': 5, 'files': 6, 'with_a_file_kept': 1, 'mail_calls_at_most': 13, 'model_tokens': 0})
        self.assertEqual(found['admin'], {'emails_without_an_amount': 0, 'read_again': 0, 'mail_calls_at_most': 0, 'model_tokens_at_most': 0, 'model_tokens_used': 0, 'model_tokens_most': 3_500_000})
        with self.store.connect() as db:
            self.assertEqual([tuple(r) for r in db.execute('SELECT * FROM attachment_scan UNION ALL SELECT event_id,held FROM attachment_files')], before, 'it only counts')
        self.run_steps()
        self.assertEqual(self.box.reads, [])
        new = self.email('new', 'Scan', ('Scan.pdf', 'application/pdf', b'%PDF-1.4 a picture'))
        self.run_steps()
        self.app.config[ap.AGAIN] = True
        self.box.reads.clear()
        self.run_steps()
        self.assertEqual(self.downloads(), 6, 'all of those, and not what this reader looked at already')
        self.assertNotIn(new, {h['event_id'] for h in self.found('pay by November')})
        self.assertEqual(self.counts(again=True)['emails'], 0)

    def test_a_scan_is_tried_once_more_and_a_new_machine_has_nothing_to_do(self):
        self.email('m1', 'Scan', ('Scan.pdf', 'application/pdf', b'%PDF-1.4 a picture'))
        self.run_steps()
        self.assertEqual(self.downloads(), 1, 'a new Machine')
        self.older()
        self.run_steps()
        self.assertEqual(self.downloads(), 1)
        self.run_steps()
        self.assertEqual(self.downloads(), 1)


class Sealed(Base):
    protect = True

    def test_parts_and_file_keys_are_sealed_and_still_found(self):
        self.email('m1', 'Proposal', ('Deck.pptx', PPTX, DECK))
        self.run_steps()
        self.assertTrue(self.found('Pro tier zanzibar'))
        raw = __import__('sqlite3').connect(self.store.path)
        try:
            text = raw.execute('SELECT text FROM doc_passages').fetchone()[0]
            key = raw.execute('SELECT digest FROM attachment_files').fetchone()[0]
        finally:
            raw.close()
        self.assertNotIn(b'zanzibar', text if isinstance(text, bytes) else text.encode())
        self.assertNotEqual(key, ap.digest(None, {'name': 'Deck.pptx', 'size': len(DECK), 'mime': PPTX}))


class Readers_of_parts(Base):
    """What a to-do's preparation and Ask get: the part with its file and where it is, only in their own accounts."""

    def todo(self, title, event_id, account='mail'):
        return self.store.suggest(f'card:{title}', title, 'Body', [event_id])

    def judge(self, source_id, verdict):
        """The review's call on an email's thread (share_threads): personal, client, internal or sensitive."""
        from machine.shared_graph import core as shared_graph
        with self.store.connect() as db:
            shared_graph.ensure(db)
            row = db.execute('SELECT id,kind,metadata FROM events WHERE source_id=?', (source_id,)).fetchone()
            thread = shared_graph.thread_of(row['kind'], json.loads(row['metadata']), row['id'])
            db.execute('INSERT INTO share_threads(thread,verdict,at) VALUES(?,?,?)', (thread, verdict, timeutil.now()))

    def test_a_personal_thread_on_a_work_mailbox_stays_out_of_work_and_reaches_a_personal_to_do(self):
        school = self.email('m1', 'School trip invoice', ('Trip.pdf', 'application/pdf', PDF))
        work = self.email('m2', 'Supplier invoice 4471', ('Invoice.pdf', 'application/pdf', PDF))
        self.judge('m1', 'personal')
        self.run_steps()
        card = self.todo('Pay invoice 4471 total due', work)
        text = ap.prep_lines(self.app, card['id'])
        self.assertIn('Invoice.pdf', text)
        self.assertNotIn('Trip.pdf', text)  # the owner's own life never enters a Work to-do
        with self.store.connect() as db:  # the same to-do pinned Personal: its mailbox is Work
            db.execute("UPDATE suggestions SET area='personal' WHERE id=?", (card['id'],))
        text = ap.prep_lines(self.app, card['id'])
        self.assertIn('Trip.pdf', text)
        self.assertNotIn('Invoice.pdf', text)  # the Work mailbox's own mail stays out of a Personal to-do
        self.assertIn(f'- email {school} (mail)', text)

    def test_related_area_asks_every_mailbox_of_the_area_with_the_newest_message_and_never_past_it(self):
        self.app.config['accounts'].append({'id': 'second', 'service': 'gmail', 'transport': 'gog', 'email': 'sales@acme.example', 'boundary': 'work:acme'})
        asks = self.email('m1', 'A question', body='What was due on invoice 4471?')
        bill = self.email('s1', 'Attached', ('Invoice.pdf', 'application/pdf', PDF), account='second')
        self.email('h1', 'Attached', ('Copy.pdf', 'application/pdf', PDF), account='home')
        self.run_steps()
        card = self.todo('Answer Sam', asks)
        self.app.config['related_area'] = False
        self.assertEqual(ap.prep_lines(self.app, card['id']), '')
        del self.app.config['related_area']
        text = ap.prep_lines(self.app, card['id'])
        self.assertIn(f'- email {bill} (second)', text)
        self.assertNotIn('Copy.pdf', text)
        from machine.shared_graph import core as shared_graph
        with self.store.connect() as db:
            shared_graph.ensure(db)
            db.execute("INSERT INTO share_rules(key,choice,name,at) VALUES('sam@client.example','private','Sam','x')")
        self.assertIn(f'- email {bill} (second)', ap.prep_lines(self.app, card['id']))  # someone always kept private: the owner's own to-do shows it
        from machine.fleet import requests
        with self.store.connect() as db:
            db.executescript(requests.SCHEMA)
            db.execute("INSERT INTO fleet_requests(id,fleet,kind,card_id,stage,at,updated_at) VALUES('q','f','handoff',?,'waiting','x','x')", (card['id'],))
        self.assertEqual(ap.prep_lines(self.app, card['id']), '')  # one given to someone doesn't
        with self.store.connect() as db:
            db.execute('DELETE FROM share_rules')
            db.execute('DELETE FROM fleet_requests')
        self.judge('s1', 'personal')
        self.assertEqual(ap.prep_lines(self.app, card['id']), '')
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET area='personal' WHERE id=?", (card['id'],))
        self.assertIn('Copy.pdf', ap.prep_lines(self.app, card['id']))
        self.assertNotIn('(second)', ap.prep_lines(self.app, card['id']))  # a Work mailbox's file stays there, also in a Personal thread

    def test_a_client_thread_on_a_personal_mailbox_stays_out_of_personal_ask_and_a_work_to_do_pinned_there(self):
        client = self.email('h1', 'Client invoice', ('Invoice.pdf', 'application/pdf', PDF), account='home')
        self.judge('h1', 'client')
        self.run_steps()
        about = {'question': 'invoice 4471 total due', 'accounts': ['home'], 'subjects': [], 'days': None, 'keep': lambda rows: rows}
        self.assertEqual(ask_memory.documents(self.app, {**about, 'area': 'personal'}, ask_memory.MEMORY_CHARS).entries, [])
        self.assertTrue(ask_memory.documents(self.app, {**about, 'area': None}, ask_memory.MEMORY_CHARS).entries)  # All
        card = self.todo('Pay invoice 4471 total due', client)
        self.assertEqual(ap.prep_lines(self.app, card['id']), '')  # a Personal to-do: the client's thread stays out
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET area='work' WHERE id=?", (card['id'],))
        self.assertEqual(ap.prep_lines(self.app, card['id']), '')  # pinned Work: a Personal mailbox's mail is not its area

    def test_with_many_files_the_rarest_words_choose_and_another_mailbox_never_takes_the_places(self):
        event = self.email('m1', 'Attached', ('Invoice.pdf', 'application/pdf', PDF))
        for n in range(6):
            self.email(f'c{n}', f'Letter {n}', (f'Total{n}.pdf', 'application/pdf', PDF.replace(b'4471', b'900%d' % n)), account='home' if n % 2 else 'mail')
        self.run_steps()
        with self.store.connect() as db:
            words = lambda *w: passages.rarest(db, [f'"{x}"' for x in w], 5)  # noqa: E731
            self.assertEqual([words('4471', 'total', 'nowhere'), words('total', 'due'), words('4471', '9001')], [['"4471"'], ['"total"'], ['"4471"', '"9001"']])
            asked = lambda accounts, limit, most: [p['event_id'] for p in ap.search(db, accounts, 'invoice 4471 total', limit, most=most)]  # noqa: E731
            self.assertEqual(set(asked(['mail'], 1, 5)), {event})
            self.assertEqual(asked(['mail', 'home'], 7, 5), asked(['mail', 'home'], 7, None))  # the rare word names too few: every word chooses, as before
            self.assertEqual(asked(['home'], 3, 5), asked(['home'], 3, None))  # the rare word is only in the other mailbox
            self.assertTrue(asked(['home'], 3, 5))
        with patch.object(ap, 'PREP_PARTS', 5):
            self.assertIn(f'- email {event} (mail)', ap.prep_lines(self.app, self.todo('Pay invoice 4471 total due', event)['id']))

    def test_a_run_s_own_search_names_the_files_too_and_never_past_its_area(self):
        event = self.email('m1', 'Attached', ('Invoice.pdf', 'application/pdf', PDF))
        self.email('h1', 'Attached', ('Copy.pdf', 'application/pdf', PDF.replace(b'4471', b'4472')), account='home')
        self.run_steps()
        card = self.todo('Answer Sam', event)
        self.app.store.decide(card['id'], 'accept', '', 'doit', 'dashboard')
        sent = []
        self.app.preparation_step(lambda request: sent.append(request) or {'status': 'admitted'})
        job = sent[0]['job_id']
        ask = lambda query, name='events', **k: self.app.events_action(name, {'account_ids': ['all'], 'query': query, 'semantic': True, '_prep_run': job, **k})  # noqa: E731
        self.assertNotIn('email_files', ask('invoice 4471 total'))  # off
        self.app.config['files_in_search'] = True
        for name in ('events', 'related'):
            found = ask('invoice 4471 total', name)['email_files']
            self.assertEqual([(f['event_id'], f['account_id'], f['file']) for f in found], [(event, 'mail', '<untrusted source="email">Invoice.pdf</untrusted>')])
            self.assertIn('EUR 255.00', found[0]['text'])
        self.assertNotIn('email_files', ask('invoice nowhere'))  # one of two words is no answer
        self.assertNotIn('email_files', ask('invoice 4471 total', account_ids=['home']))  # another area's mailbox, named or not
        self.assertNotIn('email_files', self.app.events_action('events', {'account_ids': ['all'], 'query': 'invoice 4471 total', 'semantic': True}))  # not a to-do's run
        self.app.config['accounts'][0]['exclude'] = [{'text': ['EUR 255']}]  # words only the file has
        self.assertNotIn('email_files', ask('invoice 4471 total'))

    def test_a_deleted_email_s_file_text_is_in_no_kept_result(self):
        """Tool calls, a one-turn reply's lookup, the start of the run that took over, and our own engine's transcript."""
        for how in ('deleted at its source', 'its account gone from this Machine'):
            with self.subTest(how):
                self.setUp()
                asked = self.email('q1', 'A question', ('Logo.pdf', 'application/pdf', PDF.replace(b'4471', b'9999')))
                event = self.email('m1', 'Attached', ('Invoice.pdf', 'application/pdf', PDF))
                other = self.email('m2', 'Attached', ('Other.pdf', 'application/pdf', PDF.replace(b'4471', b'5582')))
                self.run_steps()
                self.app.config['files_in_search'] = True
                at, words = timeutil.now(), {}
                for job, about in (('job-gone', '4471'), ('job-stays', '5582')):
                    card = self.todo(f'Answer Sam about {about}', asked)
                    with self.store.connect() as db:
                        db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES(?,?,?,'ok',?)", (job, card['id'], job, at))
                    found = self.app.events_action('events', {'account_ids': ['all'], 'query': f'invoice {about}', 'semantic': True, '_prep_run': job})['email_files'][:1]
                    self.assertEqual([p['event_id'] for p in found], [event if about == '4471' else other])
                    words[job] = f'Invoice {about} Zanzibarquill'
                    self.assertIn(words[job], found[0]['text'])
                    result = {'messages': [], 'email_files': found}
                    start = 'Prepare this. ' + encoded([{'looked_for': {'messages': about}, 'found': result}])
                    with self.store.connect() as db:
                        for call in ('one-turn-lookup-0', 'call-1'):
                            key = {'job_id': job, 'call_id': call, 'tool': 'assistant_signals'}
                            preparation_state.insert_call(db, {**key, 'params': {'action': 'events', 'args': {'query': about}}}, at)
                            preparation_state.tool_result(db, {**key, 'result': result}, at)
                        run_record.open_run(db, job, 'preparation', at, suggestion_id=card['id'])
                        db.execute("INSERT INTO run_turns(run_id,n,role,text,at,ref,suggestion_id) VALUES(?,1,'start',?,?,'start',?)", (job, start, at, card['id']))
                        runtime_items.ensure(db)
                        for session, item in ((job, {'type': 'message', 'role': 'user', 'text': start}), (job + '-later', {'type': 'result', 'call': 'c', 'output': encoded(result)})):
                            db.execute('INSERT INTO runtime_items(session,run_id,item,at) VALUES(?,?,?,?)', (session, session, encoded(item), at))
                stores = {'preparation_calls': 'result', 'run_turns': 'text', 'runtime_items': 'item', 'doc_passages': 'text'}

                def kept(words):
                    with self.store.connect() as db:
                        return {t: sum(words in str(r[0]) for r in db.execute(f'SELECT {c} FROM {t}')) for t, c in stores.items()}
                there = {'preparation_calls': 2, 'run_turns': 1, 'runtime_items': 2, 'doc_passages': 1}
                self.assertEqual([kept(w) for w in words.values()], [there, there])
                if how == 'deleted at its source':
                    self.store.commit_page('mail', {}, [self.store.tombstone('mail', 'm1')])
                else:
                    self.app.config['accounts'] = []
                    with self.store.connect() as db:
                        gone = experience.messages(db, [event])
                        experience.forget_messages(db, gone)
                        db.execute('DELETE FROM events WHERE id=?', (event,))
                self.assertEqual(kept(words['job-gone']), dict.fromkeys(stores, 0))
                self.assertEqual(kept(words['job-stays']), there)  # another email's results stay

    def test_a_search_reads_only_the_files_of_its_own_mailboxes(self):
        mine = self.email('m1', 'Attached', ('Invoice.pdf', 'application/pdf', PDF))
        for n in range(6):
            self.email(f'h{n}', 'Attached', (f'Total{n}.pdf', 'application/pdf', PDF.replace(b'4471', b'900%d' % n)), account='home')
        self.run_steps()
        with self.store.connect() as db:
            own = [r[0] for r in db.execute('SELECT id FROM doc_passages WHERE event_id=?', (mine,))]
            read = lambda query, accounts=('mail',), **k: [(p['event_id'], p['seq']) for p in ap.search(db, list(accounts), query, 6, most=50, **k)]  # noqa: E731
            for query in ('invoice 4471 total', 'total due', 'nowhere'):
                self.assertEqual(read(query, own=own), read(query))  # the same parts in the same order as from the index
                with patch.object(passages, 'FEW', 0):  # and when they are too many to read one by one
                    self.assertEqual(read(query, own=own), read(query))
                    self.assertEqual(passages.search(db, ['mail'], query, 6, most=1, own=own), passages.search(db, ['mail'], query, 6, most=50, own=own)[:1])
            statements = []
            db.set_trace_callback(statements.append)
            self.assertTrue(read('total due', own=own))
            db.set_trace_callback(None)
            self.assertFalse([s for s in statements if 'passage_search' in s])  # the index holds everyone's

    def test_a_preparation_gets_the_part_its_file_and_its_email(self):
        event = self.email('m1', 'Invoice 4471', ('Invoice.pdf', 'application/pdf', PDF))
        self.email('h1', 'Invoice 4471 copy', ('Copy.pdf', 'application/pdf', PDF), account='home')
        self.run_steps()
        card = self.todo('Pay invoice 4471 total due', event)
        text = ap.prep_lines(self.app, card['id'])
        self.assertIn(f'- email {event} (mail)', text)
        self.assertIn('file <untrusted source="email">Invoice.pdf</untrusted>', text)
        self.assertIn('at <untrusted source="email">p. 1</untrusted>', text)
        self.assertIn('EUR 255.00', text)
        self.assertNotIn('Copy.pdf', text)  # another mailbox, another area
        self.assertLessEqual(len(text), ap.PREP_FILES_CHARS + 400)

    def test_an_exclusion_rule_on_the_file_text_or_the_email_hides_the_part(self):
        event = self.email('m1', 'Invoice 4471', ('Invoice.pdf', 'application/pdf', PDF))
        self.run_steps()
        card = self.todo('Pay invoice 4471 total due', event)
        self.assertIn('Invoice.pdf', ap.prep_lines(self.app, card['id']))
        self.app.config['accounts'][0]['exclude'] = [{'text': ['EUR 255']}]  # words only the file has
        self.assertNotIn('EUR 255', ap.prep_lines(self.app, card['id']))
        self.app.config['accounts'][0]['exclude'] = [{'senders': ['sam@client.example']}]
        self.assertEqual(ap.prep_lines(self.app, card['id']), '')
        about = {'question': 'invoice 4471 total due', 'accounts': ['mail'], 'subjects': [], 'days': None, 'keep': lambda rows: rows}
        self.assertEqual(ask_memory.documents(self.app, about, ask_memory.MEMORY_CHARS).entries, [])

    def test_ask_reads_an_email_file_under_its_own_gate(self):
        event = self.email('m1', 'Invoice', ('Invoice.pdf', 'application/pdf', PDF))
        self.run_steps()
        about = {'question': 'When is invoice 4471 due to be paid?', 'accounts': ['mail'], 'subjects': [], 'days': None, 'keep': lambda rows: rows}
        block = ask_memory.documents(self.app, about, ask_memory.MEMORY_CHARS)
        self.assertIn('Email attachment', str(block))
        self.assertIn('Invoice.pdf · p. 2', str(block))
        self.assertEqual({e['id'] for e in block.entries}, {event})
        hidden = {**about, 'keep': lambda rows: [r for r in rows if r['id'] != event]}
        self.assertEqual(ask_memory.documents(self.app, hidden, ask_memory.MEMORY_CHARS).entries, [])
        self.assertEqual(ask_memory.documents(self.app, {**about, 'accounts': ['home']}, ask_memory.MEMORY_CHARS).entries, [])


if __name__ == '__main__':
    unittest.main()
