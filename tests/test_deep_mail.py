"""A mail nested thousands of parts deep (a mail loop's bounces) is read as far as it goes, from every kind of mailbox."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from machine.sources import imap_mail  # noqa: E402
from machine.sources import ms_graph  # noqa: E402
from machine.sources import gmail  # noqa: E402

HEAD = 'Subject: Numbers\r\nFrom: Sam <sam@example.org>\r\nTo: owner@example.com\r\nMessage-ID: <one@example.org>\r\nMIME-Version: 1.0\r\n'


def nested(depth):
    """Each level: a line of text, then a multipart with the next level."""
    out = [HEAD]
    for n in range(depth):
        out.append(f'Content-Type: multipart/mixed; boundary="b{n}"\r\n\r\n--b{n}\r\nContent-Type: text/plain\r\n\r\nLevel {n}.\r\n--b{n}\r\n')
    out.append('Content-Type: text/plain\r\n\r\nThe end.\r\n')
    return ''.join(out + [f'--b{n}--\r\n' for n in reversed(range(depth))]).encode()


def forwarded(depth):
    return (HEAD + 'Content-Type: message/rfc822\r\n\r\n').encode() * depth + (HEAD + '\r\nThe first one.\r\n').encode()


def event(mime):
    return gmail.message_event({'id': 'work', 'service': 'imap', 'email': 'owner@example.com'},
                               {'id': 'm1', 'threadId': 't1', 'internalDate': '1767225600000', 'payload': ms_graph.payload(mime)})


class DeepMail(unittest.TestCase):
    def test_an_ordinary_depth_is_read_whole(self):
        body = event(nested(20))['body']
        self.assertIn('Level 0.', body)
        self.assertIn('The end.', body)
        self.assertIn('The first one.', event(forwarded(3))['body'])

    def test_deeper_than_python_follows_is_read_as_far_as_it_goes(self):
        for depth in (1500, 6000):
            found = event(nested(depth))
            self.assertEqual(found['title'], 'Numbers')
            self.assertIn('Level 0.', found['body'])
            self.assertIn('Level 50.', found['body'])

    def test_thousands_of_forwards_in_each_other_still_come_in(self):
        self.assertEqual(event(forwarded(3000))['title'], 'Numbers')

    def test_a_conversation_is_known_by_the_headers_alone(self):
        self.assertEqual(imap_mail._headers(nested(6000))['message-id'], '<one@example.org>')


if __name__ == '__main__':
    unittest.main()
