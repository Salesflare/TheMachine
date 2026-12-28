"""Files on an Intercom reply: the ones on the draft the owner saw and sent, exactly, in the one request with the text.
Nothing half, nothing twice, never a web address. No live calls: Intercom is the fake of test_intercom_replies."""
import base64
import copy
import datetime as dt
import hashlib
import json
from pathlib import Path
import unittest

from connectors import intercom
from machine.owner_error import OwnerError
from machine.people import follow_ups
import machine.cards as machine_cards
import machine.main as machine_main
from machine.store import decisions
import next_actions as n
from machine.sources import reading as sources
import test_intercom_replies as replies

PDF, CSV = b'%PDF-1.4 made-up list', b'name,amount\nexample,1\n'


def record(name, data, mime='application/pdf'):
    return {'name': name, 'sha256': hashlib.sha256(data).hexdigest(), 'size': len(data), 'type': mime}


def sent(name, data, mime='application/pdf'):
    return {'name': name, 'content_type': mime, 'data': base64.b64encode(data).decode()}


class Guard(unittest.TestCase):
    """repliable with files: exactly the approved ones, inline."""

    def ok(self, files, approved, **extra):
        payload = {'type': 'admin', 'admin_id': '42', 'message_type': 'comment', 'body': '<p>Hi</p>', **extra}
        if files is not None:
            payload['attachment_files'] = files
        return intercom.repliable('POST', '/conversations/7/reply', payload, replies.ACCOUNT, approved)

    def test_exactly_the_approved_files_and_nothing_else(self):
        a, b = record('list.pdf', PDF), record('list.csv', CSV, 'text/csv')
        fa, fb = sent('list.pdf', PDF), sent('list.csv', CSV, 'text/csv')
        self.assertTrue(self.ok([fa], [a]))
        self.assertTrue(self.ok([fa, fb], [a, b]))
        self.assertTrue(self.ok(None, []))
        for why, files, approved in [
                ('a file on a draft without any', [fa], []), ('an empty list on a draft without any', [], []),
                ('the reply without its file', None, [a]), ('one of two left out', [fa], [a, b]), ('one more', [fa, fb], [a]),
                ('the same one twice', [fa, fa], [a]), ('another order', [fb, fa], [a, b]),
                ('other bytes', [sent('list.pdf', PDF + b' ')], [a]), ('another name', [sent('other.pdf', PDF)], [a]),
                ('another type', [sent('list.pdf', PDF, 'text/html')], [a]), ('another field', [{**fa, 'url': 'https://x.invalid/a'}], [a]),
                ('a field missing', [{'name': 'list.pdf', 'data': fa['data']}], [a]), ('not base64', [{**fa, 'data': '%%%'}], [a]),
                ('base64 with more in it', [{**fa, 'data': fa['data'] + '\n!'}], [a]), ('data as a list', [{**fa, 'data': [1]}], [a]),
                ('not a list', {'0': fa}, [a]), ('not a file', ['list.pdf'], [a]),
                ('eleven', [sent(f'{i}.pdf', PDF) for i in range(11)], [record(f'{i}.pdf', PDF) for i in range(11)])]:
            self.assertFalse(self.ok(files, approved), why)

    def test_a_web_address_a_note_and_every_other_field_stay_refused_with_files(self):
        a, fa = record('list.pdf', PDF), sent('list.pdf', PDF)
        for extra in ({'attachment_urls': ['https://x.invalid/a.pdf']}, {'message_type': 'note'}, {'admin_id': '43'}, {'assignee_id': '43'},
                      {'type': 'user'}, {'body': ''}):
            self.assertFalse(self.ok([fa], [a], **extra), extra)
        self.assertFalse(self.ok(None, [a], attachment_urls=['https://x.invalid/a.pdf']))


class Fake(replies.Fake):
    """As Intercom keeps a reply: its files listed on the part. drop: it takes the reply and loses the files."""
    drop = lost = False

    def respond(self, request, timeout):
        if request.get_method() == 'POST':
            self.timeout = timeout
        answer = super().respond(request, timeout)
        if request.get_method() == 'POST' and request.selector.endswith('/reply'):
            files = json.loads(request.data).get('attachment_files') or []
            self.parts[-1]['attachments'] = [] if self.drop else [
                {'type': 'upload', 'name': f['name'], 'content_type': f['content_type'], 'filesize': len(base64.b64decode(f['data']))} for f in files]
            if self.lost:
                raise TimeoutError('the answer never came')
            return replies.Response(json.dumps(replies.conversation(self.parts)).encode())
        return answer


class Files(replies.Send):
    def setUp(self):
        super().setUp()
        replies.patch.stopall()
        self.fake = Fake(self)
        replies.patch('urllib.request.OpenerDirector.open', side_effect=self.fake.respond).start()
        root = Path(self.temp.name)
        self.src, self.files = root / 'job-files', root / 'attachment-store'
        self.src.mkdir()
        for name, data in {'list.pdf': PDF, 'list.csv': CSV, 'setup.exe': b'MZ', 'other.pdf': b'%PDF-1.4 other'}.items():
            (self.src / name).write_bytes(data)

    def app(self):
        app = super().app()
        app.config.update(attachment_sources=[str(self.src)], attachment_dir=str(self.files))
        return app

    def path(self, *names):
        return [str(self.src / name) for name in names]

    def approved(self, *names):
        action = self.ready(attachments=self.path(*(names or ['list.pdf'])))
        self.confirm()
        return action

    def step(self):
        self.app().action_step(self.transport())
        return self.job()

    def due(self):
        """The check of an unconfirmed send is due now, and it has been a while (SEND_RETRY_AFTER)."""
        with self.store.connect() as db:
            db.execute('UPDATE action_jobs SET retry_at=NULL,updated_at=?', ((dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=1)).isoformat(),))

    def test_the_owner_sees_the_file_before_send_and_it_is_part_of_what_they_approve(self):
        plain = self.ready()['revision']
        action = self.ready(attachments=self.path('list.pdf'))
        self.assertEqual(action['attachments'], [record('list.pdf', PDF)])
        self.assertNotEqual(action['revision'], plain)
        self.assertTrue(n.preview(action).endswith('Yes, under Settings > Export.\n\nAttachments: list.pdf (21 B)'))
        self.assertEqual(machine_main.App.draft_attachment(self.app(), self.sid, action['attachments'][0]['sha256'])[1:], ('application/pdf', 'list.pdf'))
        self.assertIn('Attachments: list\\.pdf', machine_cards.card_draft(self.row())['text'])
        self.step_without_send()

    def step_without_send(self):
        self.app().action_step(self.transport())
        self.assertEqual(self.fake.writes(), [])

    def test_text_and_files_go_once_in_one_request(self):
        self.approved('list.pdf', 'list.csv')
        self.confirm(key='second-click')
        self.assertEqual(self.step()['status'], 'sent')
        self.step()
        (_, path, token, payload), = self.fake.writes()
        self.assertEqual((path, token), ('/conversations/7/reply', replies.REPLY))
        self.assertEqual(payload, {'type': 'admin', 'admin_id': '42', 'message_type': 'comment', 'body': '<p>Yes, under Settings &gt; Export.</p>',
                                   'attachment_files': [sent('list.pdf', PDF), sent('list.csv', CSV, 'text/csv')]})
        self.assertEqual(self.fake.timeout, intercom.FILE_TIMEOUT)
        self.assertGreaterEqual(n.IntercomTransport.FILE_WAIT, 3 * intercom.FILE_TIMEOUT)

    def test_a_file_changed_or_gone_after_the_send_button_stops_it_before_intercom(self):
        action = self.approved()
        kept = self.files / action['attachments'][0]['sha256']
        kept.write_bytes(b'something else')
        job = self.step()
        self.assertEqual((job['status'], job['error']), ('blocked', 'An attachment changed after you reviewed it. Nothing was sent.'))
        kept.unlink()
        self.confirm(key='again')
        job = self.step()
        self.assertEqual((job['status'], job['error']), ('blocked', 'The attachment list.pdf is missing. Nothing was sent.'))
        self.assertEqual(self.fake.writes(), [])

    def test_another_file_slipped_into_the_approved_job_never_goes(self):
        # The stored copy and its checksum agree, but the owner never saw it: the draft no longer is its revision
        self.approved()
        other = n.store_attachments(self.path('other.pdf'), self.app().config)
        with self.store.connect() as db:
            payload = json.loads(db.execute('SELECT payload FROM action_jobs').fetchone()[0])
            db.execute('UPDATE action_jobs SET payload=?', (json.dumps({**payload, 'attachments': other}),))
        job = self.step()
        self.assertEqual((job['status'], job['error']), ('blocked', n.IntercomTransport.CHANGED))
        # and changed between the check and the send itself
        transport = n.IntercomTransport(self.app().config, intercom, self.helpers)
        action = copy.deepcopy(self.row()['next_action'])
        transport.preflight(action)
        action['attachments'] = other
        self.assertEqual(transport.send(action, {'id': 'J'}), {'rejected': 'refused', 'reason': n.IntercomTransport.CHANGED})
        self.assertEqual(self.fake.writes(), [])

    def test_a_file_intercom_refuses_is_said_and_nothing_goes_half(self):
        self.approved()
        for status, words in ((413, 'too big'), (422, 'didn’t take this reply with its file (error 422)'), (400, '(error 400)')):
            self.fake.fail = status
            self.confirm(key=f'try-{status}')
            job = self.step()
            self.assertEqual(job['status'], 'failed')
            self.assertIn(words, job['error'])
            self.assertIn('Nothing was sent.', job['error'])
            self.assertEqual([p['id'] for p in self.fake.parts], ['p1'])
        self.assertTrue(all(len(w[3]['attachment_files']) == 1 for w in self.fake.writes()))  # never the text alone
        self.assertEqual(self.row()['next_action']['kind'], 'intercom')  # and no switch to email

    def test_too_many_too_big_or_a_blocked_type_is_refused_when_drafted(self):
        self.decide('accept')
        for names, words in ((['setup.exe'], 'doesn’t take files like setup.exe'), (['list.pdf'] * 11, 'one to ten'), (['list.pdf', 'list.pdf'], 'distinct')):
            with self.assertRaisesRegex(ValueError, words):
                self.save(attachments=self.path(*names))
        with replies.patch.object(n, 'MAX_ATTACHMENT_BYTES', 10), self.assertRaisesRegex(OwnerError, '18 MB'):
            self.save(attachments=self.path('list.pdf'))
        with self.assertRaisesRegex(ValueError, 'Attach only files you saved'):
            self.save(attachments=['/etc/hostname'])
        with self.assertRaisesRegex(ValueError, 'Unsupported'):
            self.save(attachment_urls=['https://x.invalid/a.pdf'])
        with self.assertRaisesRegex(ValueError, 'mentions an attachment but has none'):
            self.save(body='I have attached the list.')
        self.save(body='I have attached the list.', attachments=self.path('list.pdf'))

    def test_a_reply_with_a_file_that_had_to_wait_goes_out_after(self):
        self.approved()
        self.fake.fail = 429
        self.assertEqual(self.step()['status'], 'queued')
        self.fake.fail = None
        self.due()
        self.assertEqual(self.step()['status'], 'sent')

    def test_an_answer_that_never_came_is_found_with_its_file_and_not_sent_again(self):
        self.approved()
        self.fake.lost = True
        self.assertEqual(self.step()['status'], 'uncertain')
        self.due()
        job = self.step()
        self.assertEqual((job['status'], job['message_id']), ('sent', 'intercom:7:p2'))
        self.assertEqual(len(self.fake.writes()), 1)

    def test_a_reply_there_without_its_file_is_said_and_never_sent_again(self):
        self.approved()
        self.fake.drop = True
        job = self.step()
        self.assertEqual((job['status'], job['error']), ('uncertain', n.IntercomTransport.WITHOUT_FILES))
        self.assertEqual(job['message_id'], 'intercom:7:p2')  # its receipt: it arrived
        self.due()
        self.assertEqual(self.step()['error'], n.IntercomTransport.WITHOUT_FILES)  # the later check says the same
        for fail in (502, None):  # and a read that fails, or shows nothing, takes none of it back
            self.fake.fail, self.fake.parts[1:] = fail, [] if fail is None else self.fake.parts[1:]
            self.due()
            job = self.step()
            self.assertEqual((job['status'], job['error'], job['message_id']), ('uncertain', n.IntercomTransport.WITHOUT_FILES, 'intercom:7:p2'))
            self.due()
            self.assertFalse(decisions.send_retry_ok(self.job(), 'intercom'))
            with self.store.connect() as db:
                self.assertEqual(decisions.send_lock(db, self.sid, job['revision'], 'intercom'), n.IntercomTransport.WITHOUT_FILES)
            self.confirm(key=f'try-again-{fail}')
            self.step()
        self.assertEqual(len(self.fake.writes()), 1)

    def test_the_owners_later_try_first_looks_for_the_attempt_that_stayed_unclear(self):
        self.approved()
        self.fake.lost = True
        self.step()
        self.fake.lost = False
        self.due()  # nobody could check it meanwhile (Intercom out of reach), and the owner tries again
        self.confirm(key='try-again')
        job = self.step()  # found: its receipt, and no way to send it again
        self.assertEqual((job['status'], job['error'], job['message_id']), ('uncertain', n.IntercomTransport.THERE, 'intercom:7:p2'))
        self.assertFalse(decisions.send_retry_ok({**job, 'updated_at': '2000-01-01T00:00:00+00:00'}, 'intercom'))
        self.confirm(key='third')
        self.assertEqual(self.step()['status'], 'sent')  # settled as any send found afterwards
        self.assertEqual(len(self.fake.writes()), 1)

    def test_a_later_try_that_finds_the_reply_without_its_file_says_so_and_stops(self):
        self.approved()
        self.fake.lost = self.fake.drop = True
        self.step()
        self.fake.lost = False
        self.due()
        self.confirm(key='try-again')
        for key in ('third', 'fourth'):
            job = self.step()
            self.assertEqual((job['status'], job['error'], job['message_id']), ('uncertain', n.IntercomTransport.WITHOUT_FILES, 'intercom:7:p2'))
            self.due()
            self.confirm(key=key)
        self.assertEqual(len(self.fake.writes()), 1)

    def test_a_later_try_goes_when_the_first_never_arrived(self):
        self.approved()
        self.fake.fail = 502
        self.step()
        self.fake.fail = None
        self.due()
        self.confirm(key='try-again')
        self.assertEqual(self.step()['status'], 'sent')
        self.assertEqual([p['id'] for p in self.fake.parts], ['p1', 'p2'])

    def test_the_inbox_reply_carries_its_files_the_same_way(self):
        app = self.app()
        self.store.accounts = self.accounts
        app.config.update(database=str(self.store.path), open_attachment_dir=str(Path(self.temp.name) / 'open'))
        with self.store.connect() as db:
            event = db.execute("SELECT id FROM events WHERE account_id='intercom'").fetchone()[0]
        draft = '0123456789abcdef'  # the reply window's own id for its uploads
        file = app.action('chat_upload', {'draft': draft, 'name': 'list.pdf', 'data': base64.b64encode(PDF).decode()}, owner_dashboard=True)['id']
        with self.assertRaisesRegex(OwnerError, 'Write the message first'):  # the file alone is not a reply
            app.action('message_reply_send', {'event': event, 'body': '', 'draft': draft, 'files': [file]}, owner_dashboard=True)
        kept = app.action('message_reply_send', {'event': event, 'body': 'Here is the list.', 'draft': draft, 'files': [file]}, owner_dashboard=True)
        app.action('confirm_action', {'suggestion_id': kept['suggestion_id'], 'revision': kept['revision'], 'approval_id': 'send-tap'}, owner_dashboard=True)
        transport = n.ActionTransport(None, None, intercom=n.IntercomTransport(app.config, intercom, self.helpers))
        for _ in range(2):
            app.action_step(transport)
            app.action_step(transport, replies=True)
        (_, path, _, payload), = self.fake.writes()
        self.assertEqual((path, payload['body'], payload['attachment_files']), ('/conversations/7/reply', '<p>Here is the list.</p>', [sent('list.pdf', PDF)]))
        self.assertEqual(self.job()['status'], 'sent')

    def test_send_without_asking_never_sends_files(self):
        text, files = self.ready(), self.ready(attachments=self.path('list.pdf'))
        alone = lambda draft: follow_ups.may_send_alone({'auto': True}, False, draft, 'intercom', None, False)
        self.assertEqual((alone(text), alone(files)), (True, False))

    def test_the_email_refusal_says_files_go_there_too(self):
        action = {'kind': 'email', 'to': ['casey@example.org'], 'cc': [], 'bcc': []}
        talks = {'7': {'account_id': 'intercom', 'contact': 'casey@example.org'}}
        with self.assertRaisesRegex(ValueError, r'attachments:\[<paths>\].*calling the reply an email is not that'):
            n.intercom_channel({}, action, {'accounts': self.accounts}, talks)


class EmailInstead(unittest.TestCase):
    """An email never reaches the customer of an Intercom conversation this Machine can reply in, by any field or pick."""
    MAIL = {'id': 'mail', 'service': 'gmail', 'transport': 'gog', 'email': 'alex@example.com', 'boundary': 'work:Example Support'}
    TALKS = {'7': {'account_id': 'intercom', 'contact': 'casey@example.org'}}

    def email(self, offered=(), account=replies.ACCOUNT, **fields):
        config = {'accounts': [dict(account), dict(self.MAIL)]}
        value = {'kind': 'email', 'account_id': 'mail', 'subject': 'Export question', 'body': 'Here it is.', 'label': 'Send', **fields}
        return n.validate(value, config, ['mail', 'intercom'], list(offered), intercom_conversations=self.TALKS)

    def test_to_cc_bcc_and_the_picks_at_send_all_count(self):
        for fields in ({'to': ['casey@example.org']}, {'to': ['sam@example.com'], 'cc': ['casey@example.org']},
                       {'to': ['sam@example.com'], 'bcc': ['casey@example.org']}, {'to': ['sam@example.com'], 'bcc': ['Casey@Example.org']}):
            with self.assertRaisesRegex(ValueError, 'conversation is in Intercom: reply there', msg=fields):
                self.email(**fields)
            self.assertEqual(self.email(**fields, by_email=True)['kind'], 'email')
        # nobody verified: the owner picks at Send, and the customer is not among the choices
        self.assertEqual(self.email(['casey@example.org', 'sam@example.com'])['to_options'], ['sam@example.com'])
        with self.assertRaisesRegex(ValueError, 'conversation is in Intercom: reply there'):
            self.email(['casey@example.org'])
        self.assertEqual(self.email(['casey@example.org', 'sam@example.com'], by_email=True)['to_options'], ['casey@example.org', 'sam@example.com'])

    def test_where_intercom_only_reads_a_pick_at_send_still_says_why(self):
        reads = {k: v for k, v in replies.ACCOUNT.items() if not k.startswith('reply_')}
        for fields, offered in (({'to': ['sam@example.com'], 'bcc': ['casey@example.org']}, ()), ({}, ['casey@example.org'])):
            action = self.email(offered, reads, **fields)
            self.assertEqual((action['intercom_fallback'], action['label']), ('off', 'Send by email'))


if __name__ == '__main__':
    unittest.main()
