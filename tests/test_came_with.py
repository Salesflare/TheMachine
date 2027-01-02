"""What files a message came with, in words for a model (machine/store/came_with.py)."""
import unittest

from machine.store import came_with


class CameWith(unittest.TestCase):
    def note(self, *attachments, kind='gmail.message', **more):
        return came_with.note(kind, {'attachments': list(attachments), **more})

    def test_names_and_kinds_at_most_three_and_short(self):
        pdf, photo = {'name': 'Contract v2.pdf', 'type': 'application/pdf'}, {'name': 'kitchen plan.jpg', 'type': 'image/jpeg'}
        self.assertEqual(self.note(pdf, photo), 'document "Contract v2.pdf", photo "kitchen plan.jpg"')
        self.assertEqual(self.note(pdf, pdf, pdf, photo, photo).count('"'), 6)
        self.assertTrue(self.note(pdf, pdf, pdf, photo, photo).endswith(', and 2 more'))
        self.assertEqual(len(self.note({'name': 'x' * 300 + '.pdf', 'type': 'application/pdf'})), len('document ""') + came_with.NAME)
        self.assertEqual(self.note({'name': 'talk.m4a'}), 'voice message "talk.m4a"')  # no type: by its name

    def test_a_name_that_says_nothing_is_only_its_kind(self):
        for name in ('IMG_2231.jpg', 'image0.jpeg', 'Screenshot 2026-12-01 at 10.11.12.png', 'WhatsApp Image 2026-12-01 at 10.11.12.jpeg'):
            self.assertEqual(self.note({'name': name, 'type': 'image/jpeg'}), 'photo', name)
        for name in ('Scan_20261201.pdf', '9f86d081884c7d659a2feaa0c55ad015.pdf'):
            self.assertEqual(self.note({'name': name, 'type': 'application/pdf'}), 'document', name)
        for name in ('New date May 12.pdf', 'Invoice 2231.pdf', 'Scan contract.pdf', '4月15日.pdf', 'facade.pdf'):
            self.assertIn(name, self.note({'name': name, 'type': 'application/pdf'}))

    def test_chats_that_keep_no_names(self):
        kind = lambda sent: came_with.note('whatsapp.message', {'media_type': sent})  # noqa: E731
        self.assertEqual([kind(x) for x in ('image', 'voice_note', 'ptt', 'document', 'vcard', 'sticker', 'other', 'reaction', '', None)],
                         ['photo', 'voice message', 'voice message', 'document', 'contact', '', '', '', '', ''])
        self.assertEqual(came_with.note('linkedin.message', {'attachments': [{'kind': 'file', 'name': 'Offer.pdf'}, {'kind': 'voice'}, {'kind': 'new'}]}), 'document "Offer.pdf", voice message')

    def test_a_name_can_not_break_out_and_odd_metadata_is_no_error(self):
        self.assertEqual(self.note({'name': 'a\n"b"\u202e.pdf', 'type': 'application/pdf'}), 'document "a \'b\' .pdf"')
        self.assertEqual([came_with.note('gmail.message', m) for m in (None, [], {}, {'attachments': 'x'}, {'attachments': [None, 3, {}]})], [''] * 5)
        self.assertEqual(came_with.note('slack.message', {}), '')


if __name__ == '__main__':
    unittest.main()
