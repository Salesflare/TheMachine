"""Passages (machine/search/passages.py): documents and notes split by their own structure, each part with where it is, kept current
with their events in the same transaction, gone with them whatever path removes them, sealed with message protection,
and found by words (BM25) with the part that answers, without a model."""
import json
import sqlite3
import sys
import tempfile
import unicodedata
import unittest
from pathlib import Path

from machine import message_seal
from machine.sources import doc_pages
import machine.main as machine_main
from machine.search import passages
import timeutil

LONG = 40_000  # characters before the part asked about: past what a document's event body keeps (doc_pages.TEXT_KEEP)


def note(source_id, title, body, account='work', kind='obsidian.note', passages_=None, deleted=False):
    event = {'account_id': account, 'source_id': source_id, 'kind': kind, 'occurred_at': timeutil.now(), 'title': title,
             'body': body, 'metadata': {}, 'deleted': deleted, 'reviewed': True}
    if passages_ is not None:
        event['passages'] = passages_
    return event


def filler(chars, words='the quarterly planning meeting covered hiring budgets and office moves'):
    out = []
    while sum(len(s) + 1 for s in out) < chars:
        out.append(f'{words.capitalize()} item {len(out)}.')
    return ' '.join(out)


class Words(unittest.TestCase):
    def test_folding_is_as_it_was_for_every_character(self):
        """The index's words made before stay findable: the quick way gives what going over every character gave."""
        slow = lambda text: ''.join(c for c in unicodedata.normalize('NFKD', text) if not unicodedata.combining(c)).casefold()
        letters = [chr(i) for i in range(sys.maxunicode + 1) if not 0xD800 <= i < 0xE000]
        for start in range(0, len(letters), 5000):
            text = ' '.join(letters[start:start + 5000])
            self.assertEqual(message_seal.folded(text), slow(text))
        for text in ('', 'Plain ASCII, 42 THINGS_here', 'Crème Brûlée Straße İstanbul ﬁn', 'e\u0301A\u0308 \u1100\u1161\u11a8', 'x' * 100 + 'É'):
            self.assertEqual(message_seal.folded(text), slow(text))


class Ahead(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite3', protect=True)

    def test_only_what_changed_is_split_and_only_for_the_text_it_was_made_of(self):
        a, b, gone = note('a', 'Plan', 'One line.'), note('b', 'Trip', 'Two lines.'), note('c', 'Old', '', deleted=True)
        self.store.commit_page('work', {}, [a, b])
        changed = {**a, 'body': 'Another line.'}
        with self.store.connect() as db:
            made = passages.ahead(db, 'work', [changed, b, gone], self.store.sealer)
        self.assertEqual(list(made), ['a'])
        for other, sealer in (({**changed, 'title': 'Plans'}, self.store.sealer), ({**changed, 'body': 'x'}, self.store.sealer), (changed, None)):
            self.assertIsNone(passages.ready(dict(made), other, None, sealer))
        self.assertTrue(passages.ready(made, changed, None, self.store.sealer))


class Split(unittest.TestCase):
    def test_headings_name_the_section_and_start_a_part(self):
        parts = passages.split(passages.text_blocks('# Handbook\n\nIntro text.\n\n## Travel\n\nBook trains first.\n\n## Expenses\n\nReceipts within 30 days.'))
        self.assertEqual([(p['ref'].get('section'), p['text']) for p in parts],
                         [('Handbook', 'Intro text.'), ('Handbook › Travel', 'Book trains first.'), ('Handbook › Expenses', 'Receipts within 30 days.')])

    def test_pdf_pages_are_never_mixed_and_say_their_number(self):
        parts = passages.split(passages.text_blocks('First page words.\fSecond page words.\fThird.'))
        self.assertEqual([p['ref'] for p in parts], [{'page': 1}, {'page': 2}, {'page': 3}])
        self.assertEqual(passages.where(parts[1]['ref']), 'p. 2')

    def test_sheet_rows_keep_their_range_and_header(self):
        rows = 'Name,Plan,Seats\n' + '\n'.join(f'Org {i},Pro,{i}' for i in range(1, 200))
        parts = passages.split(passages.csv_blocks(rows, tab='Customers'))
        self.assertEqual(parts[0]['ref']['range'][:12], 'Customers!A1')
        self.assertTrue(all(p['ref']['range'].startswith('Customers!A') and p['ref']['range'].count(':') == 1 for p in parts))
        self.assertIn('Name | Plan | Seats', parts[1]['head'])
        last = parts[-1]['ref']['range']
        self.assertTrue(last.endswith(':C200'), last)

    def test_a_long_paragraph_is_cut_at_sentences_and_nothing_is_longer_than_a_part(self):
        parts = passages.split(passages.text_blocks(filler(10_000)))
        self.assertGreater(len(parts), 10)
        self.assertTrue(all(len(p['text']) <= passages.PASSAGE_CHARS for p in parts))
        self.assertTrue(all(p['text'].endswith('.') for p in parts))

    def test_a_document_is_split_up_to_its_limit(self):
        parts = passages.split(passages.text_blocks(filler(passages.DOC_CHARS * 2)))
        self.assertLessEqual(sum(len(p['text']) for p in parts), passages.DOC_CHARS)

    def test_words_match_in_their_plain_form(self):
        self.assertEqual(passages.stems('Invoices invoiced booking'), passages.stems('invoice invoice book'))

    def test_an_excerpt_carries_the_sentence_asked_about_not_the_parts_start(self):
        text = filler(600) + ' The Lisbon lease notice period is 90 days. ' + filler(600)
        cut = passages.excerpt(text, 'lisbon lease notice', 200)
        self.assertIn('notice period is 90 days', cut)
        self.assertLessEqual(len(cut), 202)
        self.assertTrue(cut.startswith('…') and cut.endswith('…'))
        self.assertEqual(passages.excerpt('Short text.', 'anything', 200), 'Short text.')

    def test_rewording_runs_the_written_out_statements_of_the_index_it_is_given(self):
        from machine.search import result_search
        db = sqlite3.connect(':memory:')
        db.execute('CREATE TABLE result_passages(id INTEGER PRIMARY KEY, head TEXT, text TEXT, hwords TEXT, words TEXT)')
        db.execute("CREATE VIRTUAL TABLE result_passage_search USING fts5(hwords,words,content='result_passages',content_rowid='id')")
        db.execute("INSERT INTO result_passages(head,text) VALUES('Renewal plan','The renewal plan for the lease')")
        passages.reword(db, None, result_search.REWORD)
        self.assertEqual(db.execute('SELECT words FROM result_passages').fetchone()[0], passages.index_words('The renewal plan for the lease'))
        self.assertTrue(all('result_passage' in sql for sql in result_search.REWORD))
        self.assertTrue(all('passage_search' in sql or 'doc_passages' in sql for sql in passages.REWORD))


class Readers(unittest.TestCase):
    """Each kept format hands its own structure: Word and Google Docs headings, a PDF's pages, a CSV's or Sheet's rows."""

    def setUp(self):
        import machine.sources.connectors as connectors  # noqa: PLC0415
        self.docs = connectors.load_connector('docs')

    def test_heading_levels_from_paragraph_styles(self):
        self.assertEqual([passages.heading(s) for s in ('Title', 'h1', 'HEADING_2', 'Heading3', 'heading_9', 'p', 'NORMAL_TEXT', None)],
                         [1, 2, 3, 4, 10, 0, 0, 0])

    def test_a_word_file_keeps_its_headings_as_sections(self):
        import io  # noqa: PLC0415
        import zipfile  # noqa: PLC0415
        w = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
        def para(text, style=''):
            look = '<w:pPr><w:pStyle w:val="%s"/></w:pPr>' % style if style else ''
            return f'<w:p>{look}<w:r><w:t>{text}</w:t></w:r></w:p>'
        data = io.BytesIO()
        with zipfile.ZipFile(data, 'w') as z:
            z.writestr('word/document.xml', f'<w:document xmlns:w="{w}"><w:body>{para("Renewal terms", "Heading1")}'
                       f'{para("Notice is due 60 days ahead.")}{para("Prices", "Heading2")}{para("Fixed for a year.")}</w:body></w:document>')
        text, blocks, form = self.docs.kept_text('Contract.docx', data.getvalue())
        self.assertEqual((text.splitlines()[1], form), ('Notice is due 60 days ahead.', None))
        self.assertEqual([(p['ref'].get('section'), p['text']) for p in passages.split(blocks)],
                         [('Renewal terms', 'Notice is due 60 days ahead.'), ('Renewal terms › Prices', 'Fixed for a year.')])

    def test_a_pdf_keeps_its_page_numbers(self):
        import importlib.util  # noqa: PLC0415
        spec = importlib.util.spec_from_file_location('pdf_helpers', Path(__file__).parent / 'test_file_text.py')
        helpers = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(helpers)
        text, blocks, form = self.docs.kept_text('Invoice.pdf', helpers.two_pages())
        self.assertEqual(form, 'pdf')
        self.assertIn('Please pay by 20 November 2026.', text)
        self.assertEqual([p['ref'].get('page') for p in passages.split(blocks)], [1, 2])

    def test_a_csv_keeps_its_ranges_and_an_empty_pdf_is_no_document(self):
        text, blocks, form = self.docs.kept_text('budget.csv', b'Item,Cost\nTrains,120\nHotel,300\n')
        self.assertEqual(form, 'sheet')
        self.assertEqual(passages.split(blocks)[0]['ref']['range'], 'A1:B3')
        item = {'name': 'Scan.pdf', 'webUrl': 'https://example.com/scan'}
        self.assertIsNone(doc_pages.word_page(self.docs._parts(), {'id': 'work'}, 'b!x!1', item, b'%PDF-1.4 no text', timeutil.now()))

    def test_google_sheets_and_slides_are_kept_only_with_drive_readonly(self):
        parts = self.docs._parts()
        source = type('Source', (), {'granted': lambda self: {parts.READ_SCOPE}})()
        self.assertEqual(doc_pages.kinds_read(parts, source), parts.KEPT_MIMES)
        source.granted = lambda: set()
        self.assertEqual(doc_pages.kinds_read(parts, source), (parts.DOC_MIME,))
        blocks, form = doc_pages.google_blocks(parts, {'mimeType': parts.SHEET_MIME}, 'Name,Owner\nLaunch,Ops\n')
        self.assertEqual((form, passages.split(blocks)[0]['ref']['range']), ('sheet', 'A1:B2'))


class Stored(unittest.TestCase):
    protect = None

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / 'events.sqlite'
        self.store = machine_main.Store(self.path, protect=self.protect)

    def ids(self, source_id, account='work'):
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE account_id=? AND source_id=?', (account, source_id)).fetchone()[0]

    def find(self, query, accounts=('work',), **more):
        with self.store.connect() as db:
            return passages.search(db, list(accounts), query, **more)

    def count(self, event_id=None):
        with self.store.connect() as db:
            if event_id is None:
                return passages.count(db), db.execute("SELECT count(*) FROM passage_search").fetchone()[0]
            return db.execute('SELECT count(*) FROM doc_passages WHERE event_id=?', (event_id,)).fetchone()[0]

    def long_doc(self, source='page:f1', late='The Lisbon office lease ends in March and renews for 5 years at the same rent.'):
        text = filler(LONG) + '\n\n# Lease\n\n' + late + '\n\n' + filler(5000, 'closing remarks about the newsletter design')
        event = doc_pages.page({'id': 'work'}, 'google', source[5:], 'Office handbook', '2026-12-01T10:00:00+00:00', text, 'https://docs.google.com/d/x', True)
        return event


class Index(Stored):
    def test_a_document_is_found_by_the_part_past_its_kept_text_with_where_it_is(self):
        self.store.commit_page('work', {}, [self.long_doc()])
        found = self.find('when does the lisbon lease end')
        self.assertTrue(found)
        self.assertIn('Lisbon office lease ends in March', found[0]['text'])
        self.assertEqual(found[0]['ref'].get('section'), 'Lease')
        self.assertEqual(found[0]['event_id'], self.ids('page:f1'))
        with self.store.connect() as db:  # the event body keeps what it kept: the part asked about is in the passages only
            body = db.execute('SELECT body FROM events WHERE id=?', (found[0]['event_id'],)).fetchone()[0]
        self.assertNotIn('Lisbon', body)

    def test_an_edit_replaces_the_parts_and_a_read_with_no_change_keeps_them(self):
        self.store.commit_page('work', {}, [self.long_doc()])
        event_id = self.ids('page:f1')
        before = self.count(event_id)
        self.store.commit_page('work', {}, [self.long_doc()])
        self.assertEqual(self.count(event_id), before)
        self.store.commit_page('work', {}, [self.long_doc(late='The Porto office lease ends in June.')])
        self.assertFalse([p for p in self.find('lisbon lease') if 'Lisbon' in p['text']])
        self.assertIn('Porto', self.find('porto lease')[0]['text'])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT version FROM events WHERE id=?', (event_id,)).fetchone()[0], 2)

    def test_a_document_deleted_or_unshared_leaves_the_index(self):
        self.store.commit_page('work', {}, [self.long_doc()])
        self.assertTrue(self.find('lisbon lease'))
        doc_pages.purge(self.store, {'id': 'work'}, ['f1'], timeutil.now())
        self.assertFalse(self.find('lisbon lease'))
        self.assertEqual(self.count(), (0, 0))

    def test_an_event_removed_by_any_path_takes_its_parts(self):
        self.store.commit_page('work', {}, [note('n1', 'Garden', 'Plant the tulip bulbs in October.')])
        self.assertTrue(self.find('tulip bulbs'))
        with self.store.connect() as db:
            db.execute('DELETE FROM events WHERE source_id=?', ('n1',))
        self.assertFalse(self.find('tulip bulbs'))
        self.assertEqual(self.count(), (0, 0))

    def test_an_obsidian_note_is_split_from_its_own_text_and_its_headings(self):
        self.store.commit_page('work', {}, [note('n1', 'Trips', '# Japan\n\nRyokan in Kyoto booked for April.\n\n# Iceland\n\nRing road in July.')])
        found = self.find('kyoto ryokan')
        self.assertEqual((found[0]['ref'], found[0]['title']), ({'section': 'Japan'}, 'Trips'))

    def test_only_the_accounts_asked_and_the_callers_gate(self):
        self.store.commit_page('work', {}, [note('n1', 'Plan', 'The zeppelin launch is on Friday.')])
        self.store.commit_page('home', {}, [note('n2', 'Plan', 'The zeppelin model kit arrives.', account='home')])
        self.assertEqual({p['account_id'] for p in self.find('zeppelin')}, {'work'})
        self.assertEqual({p['account_id'] for p in self.find('zeppelin', accounts=('work', 'home'))}, {'work', 'home'})
        self.assertEqual(self.find('zeppelin', accounts=('work', 'home'), visible=lambda r: r['account_id'] == 'home')[0]['account_id'], 'home')
        with self.assertRaises(ValueError):
            self.find('zeppelin', accounts=())

    def test_one_document_never_fills_the_answer(self):
        body = '\n\n'.join(f'# Part {i}\n\nThe zeppelin hangar note number {i}.' for i in range(10))
        self.store.commit_page('work', {}, [note('n1', 'Hangar', body), note('n2', 'Other', 'A zeppelin hangar elsewhere.')])
        found = self.find('zeppelin hangar', limit=6)
        self.assertLessEqual(sum(p['event_id'] == self.ids('n1') for p in found), passages.PER_DOC)
        self.assertIn(self.ids('n2'), {p['event_id'] for p in found})

    def test_the_words_together_in_one_sentence_and_a_rare_name_rank_first(self):
        scattered = 'The lease was signed. Parking is busy. The notice board moved. Lisbon is sunny.'
        together = 'The notice period on the Lisbon lease is 90 days.'
        self.store.commit_page('work', {}, [note('n1', 'Scattered', scattered), note('n2', 'Together', together)])
        self.assertEqual(self.find('lisbon lease notice')[0]['event_id'], self.ids('n2'))
        rows = [note(f'c{i}', f'Contacts {i}', f'Payments are handled by the finance team, row {i}.') for i in range(6)]
        self.store.commit_page('work', {}, rows + [note('k', 'Suppliers', 'Kartonhuis: Freya Vos, accounts payable.')])
        self.assertEqual(self.find('handles payments Kartonhuis')[0]['event_id'], self.ids('k'))

    def test_records_asked_about_and_meaning_lift_their_documents(self):
        self.store.commit_page('work', {}, [note('n1', 'A', 'Renewal terms for the contract.'), note('n2', 'B', 'Renewal terms for the contract.')])
        second = self.ids('n2')
        self.assertEqual(self.find('renewal terms', linked=[second])[0]['event_id'], second)
        self.assertEqual(self.find('renewal terms', near={second: 0.8})[0]['event_id'], second)

    def test_backfill_splits_what_was_kept_before_a_batch_at_a_time(self):
        self.store.commit_page('work', {}, [note(f'n{i}', f'Note {i}', f'Saffron recipe number {i}.') for i in range(5)])
        with self.store.connect() as db:  # as before this: kept, never split
            db.execute('DELETE FROM doc_passages')
            db.execute('DELETE FROM doc_passage_state')
        self.assertFalse(self.find('saffron'))
        self.assertEqual(passages.backfill(self.store, batch=3), 3)
        self.assertEqual(passages.backfill(self.store, batch=3), 2)
        self.assertEqual(passages.backfill(self.store, batch=3), 0)
        self.assertEqual(len(self.find('saffron recipe', limit=10)), 5)

    def test_kinds_that_are_not_notes_are_never_split(self):
        self.store.commit_page('work', {}, [note('m1', 'Invoice', 'The invoice is unpaid.', kind='gmail.message')])
        self.assertEqual(self.count(), (0, 0))
        self.assertEqual(passages.backfill(self.store), 0)


class Sealed(Index):
    protect = True

    def test_text_is_sealed_and_the_index_holds_no_word_in_the_clear(self):
        self.store.commit_page('work', {}, [self.long_doc()])
        raw = sqlite3.connect(self.path)
        try:
            rows = raw.execute('SELECT head,spot,text,hwords,words FROM doc_passages').fetchall()
        finally:
            raw.close()
        self.assertTrue(rows)
        for head, ref, text, hwords, words in rows:
            self.assertTrue(all(type(v) is bytes for v in (head, ref, text)))
            self.assertNotIn('lisbon', (hwords + words).casefold())
            self.assertNotIn('handbook', (hwords + words).casefold())

    def test_turning_protection_off_and_on_keeps_search_working(self):
        self.store.commit_page('work', {}, [self.long_doc()])
        plain = machine_main.Store(self.path, protect=False)
        with plain.connect() as db:
            self.assertTrue(passages.search(db, ['work'], 'lisbon lease'))
            self.assertIn('lisbon', db.execute('SELECT group_concat(words) FROM doc_passages').fetchone()[0])
        sealed = machine_main.Store(self.path, protect=True)
        with sealed.connect() as db:
            self.assertTrue(passages.search(db, ['work'], 'lisbon lease'))
            self.assertNotIn('lisbon', db.execute('SELECT group_concat(words) FROM doc_passages').fetchone()[0])


if __name__ == '__main__':
    unittest.main()
