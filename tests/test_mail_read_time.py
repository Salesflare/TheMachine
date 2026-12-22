"""Mails with very long words or wide gaps are read fast: the time to read one grows with its size, not faster. Compared by
CPU time for a text and one 16 times as long, so a slow or busy computer gives the same answer."""
import base64
from pathlib import Path
import sys
import time
import unittest

sys.path.insert(0, str(Path(__file__).parent.parent))
from machine import mail_quotes  # noqa: E402
from machine.sources import gmail  # noqa: E402

ACCOUNT = {'id': 'work', 'service': 'gmail', 'email': 'owner@example.com', 'boundary': 'work:Example'}
SMALL, TIMES, MOST = 1500, 16, 80  # characters, how much longer the second text is, and how much longer reading it may take


def mail(text):
    headers = [{'name': 'Subject', 'value': 'Re: numbers'}, {'name': 'From', 'value': 'Sam <sam@example.org>'}, {'name': 'To', 'value': 'owner@example.com'}]
    return {'id': 'm1', 'threadId': 't1', 'internalDate': '1767225600000', 'labelIds': ['INBOX'],
            'payload': {'mimeType': 'text/plain', 'headers': headers, 'body': {'data': base64.urlsafe_b64encode(text.encode()).decode()}}}


def took(text):
    """The least of three CPU times, at least a millisecond."""
    found = []
    for _ in range(3):
        began = time.thread_time()
        gmail.message_event(ACCOUNT, mail(text))
        found.append(time.thread_time() - began)
    return max(min(found), .001)


class ReadTime(unittest.TestCase):
    def grows_with_size(self, shape, small=SMALL):
        self.assertLess(took(shape(small * TIMES)) / took(shape(small)), MOST)

    def test_a_long_word_in_a_quoted_header(self):
        self.grows_with_size(lambda n: 'From: ' + 'a' * n + '\nSent: 12 May 2026 10:00\nTo: x\nSubject: y\n\nhi')

    def test_many_at_signs_in_a_quoted_header(self):
        self.grows_with_size(lambda n: 'From: ' + 'a@' * (n // 2) + '\nSent: 12 May 2026 10:00\nTo: x\nSubject: y\n\nhi', 200)

    def test_a_wide_gap(self):
        self.grows_with_size(lambda n: 'a' + ' ' * n + 'b')

    def test_ordinary_text(self):
        self.grows_with_size(lambda n: 'The numbers are in. ' * (n // 20))


class SameText(unittest.TestCase):
    def test_addresses_are_found_as_before(self):
        long = 'reply+' + 'a1b2' * 40 + '@reply.example.com'
        for text, found in (('Sam <sam@example.org>', ['sam@example.org']), ('a.b+c@mail.example.co.uk, x@y.de', ['a.b+c@mail.example.co.uk', 'x@y.de']),
                            (long, [long]), ('via=sam@example.org.', ['via=sam@example.org']), ('sam=example.org@lists.example.net', ['sam=example.org@lists.example.net']),
                            ('a@b', []), ('@example.org', []), ('sam@example.c0m', []), ('no address', [])):
            self.assertEqual(mail_quotes.ADDRESS.findall(text), found, text)

    def test_spaces_before_a_line_end_go_and_others_become_one(self):
        self.assertEqual(gmail.message_event(ACCOUNT, mail('one  \t\ntwo \t three\n \t \n\n\nfour'))['body'], 'one\ntwo three\n\nfour')


if __name__ == '__main__':
    unittest.main()
