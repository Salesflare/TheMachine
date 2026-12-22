"""A very long mail is read by its start and its end."""
import base64
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from machine import text  # noqa: E402
from machine.sources import gmail  # noqa: E402

WHOLE = text.PART_START + text.PART_END


def part(body, kind='text/plain'):
    return {'mimeType': kind, 'body': {'data': base64.urlsafe_b64encode(body.encode()).decode()}}


class VeryLongMail(unittest.TestCase):
    def test_up_to_the_size_nothing_changes(self):
        body = 'é' * WHOLE
        self.assertEqual(text._part_text(part(body)), ('text/plain', body))

    def test_the_start_and_the_end_are_kept(self):
        kind, found = text._part_text(part('First. ' + 'word ' * WHOLE + 'My reply is here.'))
        self.assertTrue(found.startswith('First. ') and found.endswith('My reply is here.'))
        self.assertIn('\n[…]\n', found)
        self.assertLess(len(found), WHOLE + 10)

    def test_a_reply_under_a_long_quote_is_read(self):
        found = text.message_body(part('On 12 May 2026 Sam wrote:\n' + '> an old line\n' * 100_000 + '\nYes, Tuesday works.'))
        self.assertIn('Yes, Tuesday works.', found)
        self.assertIn('> […]', found)

    def test_what_is_stored_says_that_something_is_left_out(self):
        for body in ('On 12 May 2026 Sam wrote:\n' + '> an old line\n' * 100_000 + '\nYes, Tuesday works.', 'word ' * WHOLE):
            raw = {'id': 'm', 'threadId': 't', 'internalDate': '1767225600000', 'payload': {**part(body), 'headers': []}}
            event = gmail.message_event({'id': 'work', 'service': 'gmail', 'email': 'owner@example.com'}, raw)
            self.assertTrue('[…]' in event['body'] or event['metadata']['truncated'])

    def test_html_is_cut_between_tags(self):
        page = '<p>Hello</p><img src="data:image/png;base64,' + 'A' * WHOLE + '"><p>Goodbye</p>'
        kind, found = text._part_text(part(page, 'text/html'))
        self.assertEqual(found, '<p>Hello</p><p>[…]</p><p>Goodbye</p>')
        self.assertEqual(text.message_body(part(page, 'text/html')).split(), ['Hello', '[…]', 'Goodbye'])


if __name__ == '__main__':
    unittest.main()
