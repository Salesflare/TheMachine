"""Documents exchanged in messages (machine/sources/doc_shared.py, machine/graph/doc_links.py): what one message carries,
by its real name or its subject and never a bare address; whose it is (the sender's, whom the owner sent it to, never a
Cc's or a mailing's); one row a file; on the record's side only; gone with its message; sealed. Made-up people and files."""
import datetime as dt
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import machine.main as machine_main
from machine.app.review import metadata_page
from machine.graph import core as graph, doc_links
from machine.shared_graph import core as shared_graph
from machine.sources import doc_shared
from machine.store.review import review_view

NOW = dt.datetime.now(dt.timezone.utc)
DOC, SHEET, DECK = 'D' * 40, 'S' * 40, 'P' * 40
NOTION = '0123456789abcdef0123456789abcdef'
ANN, LEE, ME = 'ann@client.example', 'lee@client.example', 'sam@acme.example'
WMAIL = {'id': 'wmail', 'service': 'gmail', 'boundary': 'work:acme', 'email': ME}
HMAIL = {'id': 'hmail', 'service': 'gmail', 'boundary': 'personal:home', 'email': 'sam@home.example'}
CONFIG = {'accounts': [WMAIL, HMAIL], 'owner_name': 'Sam Example'}


def gdoc(file_id, kind='document'):
    return f'https://docs.google.com/{kind}/d/{file_id}/edit?usp=sharing'


def mail(n, title='Hello', body='', days=1, account='wmail', sender=f'Ann Example <{ANN}>', to=ME, cc='', sent=False, **meta):
    return {'account_id': account, 'source_id': f'm{n}', 'kind': 'gmail.message', 'occurred_at': (NOW - dt.timedelta(days=days)).isoformat(), 'title': title,
            'body': body, 'deleted': False, 'metadata': {'from': f'Sam <{ME}>' if sent else sender, 'to': to, 'cc': cc, 'labels': ['SENT'] if sent else ['INBOX'],
                                                         'message-id': f'<m{n}@x>', 'thread_id': f't{n}', **meta}}


def files(*names):
    return [{'name': n, 'type': 'application/octet-stream'} for n in names]


class OneMessage(unittest.TestCase):
    def found(self, kind='gmail.message', title='', body='', **meta):
        return doc_shared.found(sqlite3.connect(':memory:'), kind, title, body, {'from': f'Ann <{ANN}>', 'to': ME, **meta})

    def test_a_file_has_one_id_however_it_is_linked_and_its_name_from_the_address(self):
        for url, title, source in (
                (f'https://www.notion.so/acme/Launch-plan-{NOTION}?pvs=4', 'Launch plan', 'notion'),
                ('https://www.figma.com/design/AbC123/Booth-sketches?node-id=1', 'Booth sketches', 'figma'),
                ('https://www.dropbox.com/scl/fi/k1/Price%20list.pdf?rlkey=x', 'Price list.pdf', 'dropbox'),
                ('https://acme.sharepoint.com/sites/x/Shared%20Documents/Budget%202027.xlsx?web=1', 'Budget 2027.xlsx', 'sheet_file'),
                ('https://acme.sharepoint.com/:w:/s/x/EabcDEF?e=1', None, 'word_page'),
                (gdoc(SHEET, 'spreadsheets'), None, 'sheet_file')):
            with self.subTest(url):
                (row,) = self.found(body=f'See {url}, thanks')
                self.assertEqual((row[1], row[3], row[4]), (title, source, None))
        self.assertEqual(len(self.found(body=f'{gdoc(DOC)} and again https://docs.google.com/document/u/0/d/{DOC}/edit')), 1)

    def test_a_folder_a_home_page_and_a_pasted_word_are_no_document(self):
        for url in ('https://acme.sharepoint.com/:f:/s/x/Eabc?e=1', 'https://www.notion.so/product', 'https://www.figma.com/files/recent',
                    'https://www.dropbox.com/home', 'https://drive.google.com/drive/folders/' + 'F' * 33, 'https://client.example/plan.html'):
            self.assertEqual(self.found(body=url), [], url)

    def test_googles_and_microsofts_own_mails_name_the_file_and_who_shared_it(self):
        google = self.found(title='Document shared with you: "Pilot "A" plan"', body=f'Ann shared {gdoc(DOC)}', to=ME, precedence='bulk',
                            **{'from': '"Ann Example (via Google Docs)" <drive-shares-dm-noreply@google.com>', 'reply-to': f'Ann Example <{ANN}>'})
        self.assertEqual([(r[0], r[1], r[4]) for r in google], [(DOC, 'Pilot "A" plan', 'email:' + ANN)])
        word = self.found(title='Lee Park shared "Budget" with you', body='https://acme.sharepoint.com/:x:/p/lee/Exyz?e=1',
                          **{'from': 'Lee Park <no-reply@sharepointonline.com>', 'reply-to': LEE})
        self.assertEqual([(r[1], r[3], r[4]) for r in word], [('Budget', 'sheet_file', 'email:' + LEE)])

    def test_chips_previews_and_invites_give_the_name_the_words_around_a_link_never(self):
        page = f'<a href="{gdoc(DOC)}"><img src="x"> Pilot plan</a> <a href="{gdoc(SHEET, "spreadsheets")}">here</a>'
        self.assertEqual([(d['title']) for d in doc_shared.chips(page)], ['Pilot plan'])
        rows = {r[0]: r[1] for r in self.found(body=f'{gdoc(DOC)} {gdoc(SHEET, "spreadsheets")}', documents=doc_shared.chips(page))}
        self.assertEqual(rows, {DOC: 'Pilot plan', SHEET: None})
        slack = doc_shared.slack_named({'attachments': [{'from_url': gdoc(DECK, 'presentation'), 'title': 'Kickoff'}, {'title': 'A bot card'}],
                                        'files': [{'name': 'quote.pdf', 'url_private': 'https://files.slack.com/x'}, {'name': 'team.png'}]})
        self.assertEqual([d['title'] for d in slack], ['Kickoff', 'quote.pdf'])
        invite = self.found('calendar.event', attachments=[{'title': 'Agenda', 'url': gdoc(DOC), 'type': 'x'}])
        self.assertEqual([r[1] for r in invite], ['Agenda'])

    def test_attachments_are_documents_pictures_and_invites_are_not(self):
        rows = self.found(attachments=files('Offer 2027.docx', 'logo.png', 'invite.ics', 'smime.p7s', 'Offer 2027.docx'))
        self.assertEqual([(r[0], r[1], r[3]) for r in rows], [('file:0', 'Offer 2027.docx', 'word_page')])

    def test_a_mailing_an_automatic_sender_and_a_crowd_carry_nobodys_document(self):
        link = {'body': gdoc(DOC), 'attachments': files('Invoice 12 Acme.pdf')}
        self.assertTrue(self.found(**link))
        many = ', '.join(f'p{n}@x.example' for n in range(21))
        for meta in ({'list_unsubscribe': '<https://x.example>'}, {'list_id': '<news.x.example>'}, {'bcc': many}, {'precedence': 'bulk'}, {'from': 'Billing <no-reply@shop.example>'}, {'to': many}, {'labels': ['SPAM']}):
            self.assertEqual(self.found(**link, **meta), [], meta)

    def test_a_crms_copy_of_a_mail_goes_by_the_same_rules(self):
        body = '\n'.join(['From: Ann Example <ann@client.example>', *(f'To: p{n}@x.example' for n in range(21))])
        self.assertTrue(self.found('salesflare.email', body=f'From: <{ANN}>\nTo: lee@x.example\n\n{gdoc(DOC)}', **{'from': ANN}))
        self.assertEqual(self.found('salesflare.email', body=f'{body}\n\n{gdoc(DOC)}', **{'from': ANN}), [])
        self.assertEqual(self.found('salesflare.email', body=f'From: x\n\n{gdoc(DOC)}', **{'from': 'no-reply@shop.example'}), [])

    def test_which_file_names_say_something(self):
        for name in ('Offer.pdf', 'Q1 renewal.xlsx', 'invoice Client Co.pdf'):
            self.assertTrue(doc_shared.named(name), name)
        for name in ('image001.pdf', 'scan.pdf', 'document(1).pdf', 'Untitled.docx', '20261224_1130.pdf', 'Scan 2026-12-01.pdf', ''):
            self.assertFalse(doc_shared.named(name), name)


class OnAPage(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'events.sqlite'
        self.store = machine_main.Store(self.path, protect=True)

    def keep(self, *events):
        for account in {e['account_id'] for e in events}:
            self.store.commit_page(account, {}, [e for e in events if e['account_id'] == account])
        with self.store.connect() as db:
            while doc_links.scan(db):
                pass
        with self.store.connect() as db:
            graph.build(db, CONFIG, NOW.isoformat())

    def listed(self, node):
        with self.store.connect() as db:
            return doc_links.for_record(db, node, CONFIG)

    def titles(self, email):
        return [d['title'] or 'In: ' + d['in'] for d in self.listed('email:' + email)]

    def test_theirs_is_what_they_sent_and_what_the_owner_sent_to_them_never_a_cc(self):
        self.keep(mail(1, 'Plan', attachments=files('Plan.docx'), cc=LEE), mail(2, 'Offer', sent=True, to=ANN, cc=LEE, attachments=files('Offer.pdf'), days=2),
                  mail(3, 'Hi', sender=f'Lee Park <{LEE}>'),
                  mail(4, 'All', sent=True, to=', '.join([ANN, LEE, *(f'x{n}@client.example' for n in range(4))]), attachments=files('Handbook.pdf')))
        self.assertEqual(self.titles(ANN), ['Plan.docx', 'Offer.pdf'])
        self.assertEqual([d['by'] for d in self.listed('email:' + ANN)], ['Ann Example', ''])
        self.assertEqual(self.titles(LEE), [])

    def test_one_row_a_file_at_its_latest_named_by_whichever_message_knows_and_else_by_its_subject(self):
        self.keep(mail(1, 'Re: Q1 renewal', gdoc(DOC), days=1), mail(2, 'Re: Q1 renewal', gdoc(SHEET, 'spreadsheets'), days=2),
                  mail(3, 'Slides', gdoc(DECK, 'presentation'), days=3), mail(4, 'Again', documents=[{'title': 'Kickoff', 'url': gdoc(DECK, 'presentation')}], days=9),
                  mail(5, '(no subject)', gdoc('X' * 40), days=4), mail(6, 'Re: Scans', attachments=files('scan.pdf'), days=5),
                  mail(7, 'Offer', attachments=files('Offer.pdf'), days=6), mail(8, 'Offer again', attachments=files('offer.pdf'), days=7))
        self.assertEqual(self.titles(ANN), ['In: Q1 renewal', 'Kickoff', 'In: Scans', 'Offer.pdf'])

    def test_a_share_by_mail_is_on_the_person_who_shared_it(self):
        self.keep(mail(1, 'Hi'), mail(2, 'Document shared with you: "Pilot plan"', gdoc(DOC), sender='"Ann Example (via Google Docs)" <drive-shares-dm-noreply@google.com>',
                                      **{'reply-to': f'Ann Example <{ANN}>'}))
        (row,) = self.listed('email:' + ANN)
        self.assertEqual((row['title'], row['by'], row['source']), ('Pilot plan', 'Ann Example', 'google_doc_page'))
        self.assertTrue(row['url'].startswith('https://docs.google.com/document/d/'))

    def test_a_personal_document_is_never_on_a_work_page(self):
        self.keep(*(mail(n, 'Work', to=ME) for n in range(1, 4)), mail(9, 'Home', account='hmail', to='sam@home.example', attachments=files('House.pdf')))
        with self.store.connect() as db:
            self.assertEqual(json.loads(graph.resolve(db, 'email:' + ANN)['info']).get('side'), 'work')
        self.assertEqual(self.titles(ANN), [])

    def test_a_project_and_an_organization_list_theirs(self):
        self.keep(mail(1, 'Pilot', attachments=files('Plan.docx')))
        with self.store.connect() as db:
            pid = graph.label(db, [db.execute("SELECT id FROM events WHERE source_id='m1'").fetchone()[0]], 'Pilot', 'review', NOW.isoformat())
        with self.store.connect() as db:
            graph.build(db, CONFIG, NOW.isoformat())
            org = db.execute("SELECT b FROM graph_links WHERE a=? AND kind='member'", ('email:' + ANN,)).fetchone()[0]
        self.assertEqual([(d['title'], d['by']) for d in self.listed(f'project:{pid}')], [('Plan.docx', 'Ann Example')])
        self.assertEqual([d['title'] for d in self.listed(org)], ['Plan.docx'])

    def test_a_deleted_message_takes_its_documents_along_and_a_changed_one_is_read_again(self):
        self.keep(mail(1, 'Plan', attachments=files('Plan.docx')), mail(2, 'Offer', attachments=files('Offer.pdf')))
        gone = {**mail(1), 'deleted': True}
        changed = mail(2, 'Offer', 'New text', attachments=files('Offer v2.pdf'))
        self.keep(gone, changed)
        self.assertEqual(self.titles(ANN), ['Offer v2.pdf'])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM doc_mentions').fetchone()[0], 1)

    def test_names_and_links_are_sealed(self):
        self.keep(mail(1, 'Plan', documents=[{'title': 'Secret pilot', 'url': gdoc(DOC)}]))
        raw = sqlite3.connect(self.path)
        self.addCleanup(raw.close)
        for value in raw.execute('SELECT title,url FROM doc_mentions').fetchone():
            self.assertNotIn(b'pilot', value if isinstance(value, bytes) else str(value).encode())
            self.assertNotIn(b'docs.google', value if isinstance(value, bytes) else str(value).encode())

    def test_the_documents_named_on_a_message_never_make_it_new(self):
        self.keep(mail(1, 'Plan', gdoc(DOC)))
        self.keep(mail(1, 'Plan', gdoc(DOC), documents=[{'title': 'Pilot plan', 'url': gdoc(DOC)}]))
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT version FROM events WHERE source_id='m1'").fetchone()[0], 1)
        self.assertEqual(self.titles(ANN), ['Pilot plan'])  # yet its page has the name

    def test_a_review_never_gets_the_documents_named_on_a_message(self):
        self.keep(mail(1, 'Plan', gdoc(DOC), documents=[{'title': 'Pilot plan', 'url': 'https://www.figma.com/design/Abc/Mockup'}]))
        (row,) = [r for r in self.store.events(['wmail']) if r['source_id'] == 'm1']
        self.assertIn('documents', row['metadata'])
        for shown in (review_view(row), metadata_page(row, 0)):
            self.assertNotIn('Pilot plan', json.dumps(shown))
            self.assertNotIn('figma', json.dumps(shown))

    def test_a_thread_read_as_the_other_sides_keeps_its_documents_off_the_page(self):
        self.keep(*(mail(n, 'Work') for n in range(3, 6)), mail(1, 'Trip', gdoc(DOC), documents=[{'title': 'Packing list', 'url': gdoc(DOC)}]),
                  mail(2, 'Budget', gdoc(DOC), days=2))
        self.assertEqual(self.titles(ANN), ['Packing list'])

        def call(verdict):
            with self.store.connect() as db:
                shared_graph.ensure(db)
                r = db.execute("SELECT id,kind,metadata FROM events WHERE source_id='m1'").fetchone()
                thread = shared_graph.thread_of(r['kind'], json.loads(r['metadata']), r['id'])
                db.execute("INSERT OR REPLACE INTO share_threads(thread,verdict,event_id,at) VALUES(?,?,?,'')", (thread, verdict, r['id']))
        call('personal')
        self.assertEqual(self.titles(ANN), ['In: Budget'])  # nor its name on the other message's row
        call('client')
        self.assertEqual(self.titles(ANN), ['Packing list'])
        with self.store.connect() as db:
            row = db.execute("SELECT id,kind,account_id,metadata FROM events WHERE source_id='m1'").fetchone()
            self.assertFalse(doc_links.on_side(db, {'wmail': 'personal'}, 'personal')(row))

    def test_a_message_deleted_or_changed_while_it_is_read_leaves_nothing_of_the_old_text(self):
        self.store.commit_page('wmail', {}, [mail(1, 'Plan', attachments=files('Plan.docx')), mail(2, 'Offer', attachments=files('Offer.pdf'))])
        carried = doc_links._carried

        def meanwhile(db, r):
            if r['title'] == 'Plan':
                self.store.commit_page('wmail', {}, [{**mail(1), 'deleted': True}, mail(2, 'Offer', 'New', attachments=files('Offer v2.pdf'))])
            return carried(db, r)
        with mock.patch.object(doc_links, '_carried', meanwhile), self.store.connect() as db:
            doc_links.scan(db)
        with self.store.connect() as db:
            self.assertEqual([tuple(r) for r in db.execute('SELECT file_id,title FROM doc_mentions')], [('', None)])
            doc_links.scan(db)
            self.assertEqual([r[0] for r in db.execute('SELECT title FROM doc_mentions')], ['Offer v2.pdf'])

    def test_older_messages_wait_while_a_do_it_or_a_review_runs(self):
        self.store.commit_page('wmail', {}, [mail(1, 'Plan', attachments=files('Plan.docx'))])
        with mock.patch.object(doc_links.apart, 'running', return_value=True):
            self.assertEqual(doc_links.walk(self.store, CONFIG, .1), 0)
        self.assertGreater(doc_links.walk(self.store, CONFIG, .1), 0)

    def test_a_database_from_before_is_read_again_from_the_newest_back(self):
        self.keep(mail(1, 'Plan', attachments=files('Plan.docx')), mail(2, 'Offer', attachments=files('Offer.pdf')))
        with self.store.connect() as db:
            top = db.execute('SELECT max(id) FROM events').fetchone()[0]
            db.execute('DROP TABLE doc_mentions')
            db.execute('DROP TABLE doc_mention_mark')
            db.execute('CREATE TABLE doc_mentions(event_id INTEGER NOT NULL,file_id TEXT NOT NULL,PRIMARY KEY(event_id,file_id))')
            db.execute('CREATE TABLE doc_mention_mark(id INTEGER PRIMARY KEY CHECK(id=1),event_id INTEGER NOT NULL)')
            db.execute('INSERT INTO doc_mention_mark VALUES(1,?)', (top,))
            doc_links.ensure(db)
            self.assertEqual(doc_links.scan(db, 1), 1)
            self.assertEqual([r[0] for r in db.execute('SELECT event_id FROM doc_mentions')], [top])
            while doc_links.scan(db, 1):
                pass
        self.assertEqual(len(self.titles(ANN)), 2)

    def test_the_page_reads_by_index(self):
        self.keep(mail(1, 'Plan', attachments=files('Plan.docx')))
        with self.store.connect() as db:
            for sql, given in ((doc_links.CARRYING, {'nodes': '["a"]', 'names': '["a"]', 'project': 1, 'most': 9}), (doc_links.CARRIED, ('[1]',))):
                plan = [r['detail'] for r in db.execute('EXPLAIN QUERY PLAN ' + sql, given)]
                self.assertEqual([p for p in plan if p.startswith('SCAN') and not any(k in p for k in ('json_each', 'subquery', '('))], [], plan)


if __name__ == '__main__':
    unittest.main()
