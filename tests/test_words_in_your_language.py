"""What is kept in English or as a computer writes it, said in the owner's language: a chat nobody named, and a date in a to-do."""
import datetime as dt
import unittest
from unittest import mock

import i18n
import next_actions
from machine import locale_prefs, mail_senders
from machine.store.views import chat_view
from zoneinfo import ZoneInfo

NOW = dt.datetime(2026, 12, 28, 9, tzinfo=ZoneInfo('Europe/Brussels'))


class Words(unittest.TestCase):
    def test_a_chat_nobody_named(self):
        with mock.patch.object(i18n, 't', lambda text, *a: 'de:' + text.format(*a)):
            for name, said in (('WhatsApp group', 'de:WhatsApp group'), ('WhatsApp group: Ana, Yuri', 'de:WhatsApp group: Ana, Yuri'),
                               ('Teams chat', 'de:Teams chat'), ('X conversation', 'de:X chat'), ('Our group: Ana', 'Our group: Ana'), ('', '')):
                self.assertEqual(mail_senders.chat_said(name), said)
            self.assertEqual(mail_senders.chat_shown({'chat_name': 'Signal group: Ana'}), 'de:Signal group: Ana')
            self.assertEqual(mail_senders.chat_shown({'chat_name': 'Signal group'}), '')
            self.assertEqual(chat_view('whatsapp.message', {'chat_name': 'WhatsApp group'}, '', None)['chat'], 'de:WhatsApp group')

    def test_a_date_as_a_computer_writes_it(self):
        self.assertEqual(locale_prefs.spelled_days('by 2026-12-29 or 2027-01-04.', NOW), 'by Tue, Dec 29 or Mon, Jan 4, 2027.')
        clock = locale_prefs.clock_text
        for text, day, at in (('2026-12-29T17:00', 'Tue, Dec 29', dt.time(17)), ('2026-12-29T23:30:00Z', 'Wed, Dec 30', dt.time(0, 30)),
                              ('2026-12-29T17:00:00.000+01:00', 'Tue, Dec 29', dt.time(17))):
            self.assertEqual(locale_prefs.spelled_days(f'call at {text}, please', NOW), f'call at {day}, {clock(at)}, please')
        for text in ('`2026-12-29T17:00`', 'log-2026-12-29T17:00', '"2026-12-29T17:00"', '2026-12-29T17:00/PT1H', '2026-13-40T17:00'):
            self.assertEqual(locale_prefs.spelled_days(text, NOW), text)


if __name__ == '__main__':
    unittest.main()
