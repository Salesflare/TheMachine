"""What the weekly recap says (machine/app/recap_week.py), on five made-up weeks (recap_weeks.py): something to read in 20
seconds, the same shape on Telegram, in a push, in an email and on the dashboard's page."""
import datetime as dt
import json
import re
import tempfile
import unittest
from unittest.mock import patch
from zoneinfo import ZoneInfo

import recap_weeks as weeks
import timeutil
from machine import notify
from machine.app import recap, recap_week
from seams import patch_everywhere

ROOT = 'https://robin.themachine.example/'


class RecapWeek(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        for p in (patch.object(timeutil, 'LOCAL_TZ', ZoneInfo('Europe/Brussels')), patch_everywhere(timeutil, 'now', return_value=weeks.NOW),
                  patch_everywhere(timeutil, 'clock', side_effect=lambda *a: weeks.at), patch.object(notify, 'last_seen', return_value=0)):
            p.start()
            self.addCleanup(p.stop)

    def week(self, make=None):
        w = weeks.Week(self.tmp.name, make.__name__ if make else 'own')
        if make:
            make(w)
        return w

    def view(self, w):
        return recap_week.compose(w.store, w.config, weeks.at)

    def test_every_week_is_short_everywhere(self):
        for make in weeks.WEEKS:
            with self.subTest(make.__name__):
                view = self.view(self.week(make))
                text = recap_week.telegram_text(view, ROOT)
                read = re.sub(r'\]\([^)]*\)', ']', text)  # as it reads, without the addresses behind the words
                self.assertLessEqual(len(read), 520, read)
                self.assertLessEqual(sum(l.startswith('• ') for l in text.split('\n')), 6)
                self.assertLessEqual(len(view['next']), 3)
                self.assertNotIn('\n', view['lead'])
                self.assertLessEqual(len(recap_week.push_text(view).split('\n')), 4)
                subject, mail = recap_week.mail(view, ROOT)
                self.assertTrue(mail.startswith(view['lead']) and mail.endswith(ROOT + '#recap'))
                self.assertNotIn('**', mail)
                self.assertLessEqual(len(mail), notify.MAIL_TEXT)
                self.assertFalse(re.search(r'signals|worth it|gone quiet|quieter|[$€]', json.dumps([view, text, mail], ensure_ascii=False), re.I))

    def test_a_busy_week_says_so_and_puts_the_own_late_promise_first(self):
        view = self.view(self.week(weeks.busy))
        self.assertEqual(view['lead'], 'A busy week: 31 to-dos done, 9 more than usual. 4 promises kept.')
        self.assertEqual([(x['kind'], x['text'], x['tail']) for x in view['needs']][:3], [
            ('late', 'Send Alex the revised quote for the lobby', 'promised for Tue, Jan 12'), ('due', 'Answer Noor about the opening date', 'due today'),
            ('waiting', 'Still waiting on Dana Holt: confirm the paint colors', 'was due Mon, Jan 11')])
        self.assertEqual([(x['when'], x['tail']) for x in view['next']], [('Mon 10:00', 'prep ready'), ('Tue', ''), ('Thu', '')])
        text = recap_week.telegram_text(view, ROOT)
        self.assertTrue(text.endswith(f'[See the whole week]({ROOT}#recap) · 2 more need you'), text)
        page = recap_week.page(view)
        self.assertEqual((len(page['needs']), len(page['also']), page['left']), (3, 2, 0))
        self.assertEqual([(r['title'], len(r['items'])) for r in page['rows']], [('Busier projects', 3), ('New people', 3)])

    def test_a_quiet_week_is_two_lines(self):
        view = self.view(self.week(weeks.quiet))
        first, second = recap_week.telegram_text(view, ROOT).split('\n')
        self.assertEqual(first, 'A quiet week: 3 to-dos done, and nothing is due or late.')
        self.assertTrue(second.startswith('Next week: [Coffee with Ines]') and ', Tue 10:00 [See the whole week]' in second, second)
        self.assertEqual(recap_week.push_text(view), first + '\nNext week: Coffee with Ines, Tue 10:00')

    def test_a_week_away_says_what_can_wait_and_what_cannot(self):
        w = self.week(weeks.vacation)
        self.assertEqual(self.view(w)['lead'], 'You were away: 8 to-dos can wait until Monday, 1 can’t.')
        self.assertIn(('Approve the lamp order for Juniper Bakery', 'ready for your OK, due Sat, Jan 16'), [(x['text'], x['tail']) for x in self.view(w)['needs']])  # the one that can't
        w.visited(2)  # someone who looked in was not away
        self.assertNotIn('away', self.view(w)['lead'])

    def test_away_needs_someone_who_was_there_before(self):
        w = self.week()
        with w.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at) VALUES('x',?)", (weeks.ago(30),))
        self.assertNotIn('away', self.view(w)['lead'])

    def test_the_first_week(self):
        view = self.view(self.week(weeks.first))
        self.assertEqual(view['lead'], 'Your first week: I found 14 to-dos for you. 6 to-dos done.')
        self.assertEqual(view['rows'], [])  # everyone is new

    def test_a_source_that_stopped_comes_first_and_opens_its_reconnect(self):
        view = self.view(self.week(weeks.trouble))
        self.assertEqual(view['lead'], 'Nothing new came in from Gmail since Tue, Jan 12, so I may have missed things. 8 to-dos done.')
        self.assertEqual((view['needs'][0]['kind'], view['needs'][0]['text']), ('source', 'Gmail (robin@vale.example) needs you to sign in again'))
        self.assertRegex(view['needs'][0]['to'], r'^reconnect=[0-9a-f]{12}$')

    def test_promises_kept_only_when_seen(self):
        w = self.week()
        w.promise('mine', 'Alex Hart', 'send the quote', '2027-01-12', 9, None, 'kept')  # closed with its to-do: nobody saw it kept
        self.assertNotIn('kept', self.view(w)['lead'])
        w.promise('mine', 'Sam Lee', 'send the plan', '2027-01-12', 9, None, 'kept', None, 2)
        self.assertIn('1 promise kept.', self.view(w)['lead'])

    def test_a_promise_from_both_sides_shows_once(self):
        w = self.week()
        w.promise('mine', 'Alex', 'send the deck', '2027-01-19')
        w.promise('theirs', 'Alex', 'Send the deck', '2027-01-19')
        w.promise('theirs', 'Bo', 'call back', '2027-01-20')
        view = self.view(w)
        self.assertEqual([(x['when'], x['text']) for x in view['next']], [('Tue', 'Promised Alex: send the deck'), ('Wed', 'Bo said they’d call back')])

    def test_what_the_owner_wrote_never_breaks_the_markup(self):
        w = self.week()
        w.todo('Fix [urgent] a_b *now*', due='2027-01-15')
        view = self.view(w)
        self.assertIn('[Fix (urgent) a_b *now*](' + ROOT + '#recap:due:card=', recap_week.mail(view, ROOT)[1])
        self.assertIn('[' + recap.recap_escape('Fix [urgent] a_b *now*') + '](', recap_week.telegram_text(view, ROOT))

    def test_without_an_address_there_are_no_links(self):
        view = self.view(self.week(weeks.busy))
        self.assertNotIn('](', recap_week.telegram_text(view, ''))
        self.assertNotIn('](', recap_week.mail(view, '')[1])

    def test_opened_lines_are_counted_by_kind_for_four_weeks(self):
        w = self.week()
        with w.store.connect() as db:
            for week in range(6):
                recap_week.tap(db, 'late', weeks.at + dt.timedelta(weeks=week))
            counts = recap_week.tap(db, 'meeting', weeks.at + dt.timedelta(weeks=5))
            self.assertEqual((len(counts), list(counts.values())[-1]), (4, {'late': 1, 'meeting': 1}))
            self.assertEqual(json.loads(db.execute("SELECT detail FROM milestones WHERE name='recap_taps'").fetchone()[0]), counts)
            with self.assertRaises(ValueError):
                recap_week.tap(db, 'who opened it')

    def test_every_link_names_a_counted_kind(self):
        for make in weeks.WEEKS:
            view = self.view(self.week(make))
            for x in [*view['needs'], *view['next'], *view['later'], *(i for r in view['rows'] for i in r['items'])]:
                self.assertIn(x['kind'], recap_week.KINDS)
                self.assertRegex(x['to'], r'^[\w=/%.-]+$')


if __name__ == '__main__':
    unittest.main()
