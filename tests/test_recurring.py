"""Recurring to-dos (machine/todos/recurring.py, machine/app/recurring.py): rhythms and their dates, plain words, one open occurrence at a
time that comes on its date in the owner's timezone, missed ones that don't stack, Skip this one, change and stop, the
previous occurrence's result in the next preparation, the one-time offer, and a database from before this change."""
import datetime as dt
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import machine.main as machine_main

from machine.todos import recurring as r  # noqa: E402

D = dt.date
ACCOUNTS = [{'id': 'w', 'boundary': 'work:acme.example'}, {'id': 'p', 'boundary': 'personal:pat@home.example'}]


class Dates(unittest.TestCase):
    def test_monthly_keeps_its_day_and_clamps_at_month_end(self):
        rule = {'unit': 'month', 'n': 1}
        self.assertEqual([r.occurrence(rule, D(2026, 1, 31), k) for k in range(4)], [D(2026, 1, 31), D(2026, 2, 28), D(2026, 3, 31), D(2026, 4, 30)])

    def test_first_and_last_weekday_of_the_month(self):
        first = {'unit': 'month', 'n': 1, 'nth': 1}
        self.assertEqual(r.next_after(first, D(2026, 11, 2), D(2026, 11, 2)), D(2026, 12, 7))
        last = {'unit': 'month', 'n': 1, 'nth': -1}
        self.assertEqual(r.next_after(last, D(2026, 10, 30), D(2026, 10, 30)), D(2026, 11, 27))

    def test_weekdays_skip_the_weekend_and_custom_steps(self):
        self.assertEqual(r.next_after({'unit': 'weekday', 'n': 1}, D(2026, 10, 30), D(2026, 10, 30)), D(2026, 11, 2))
        self.assertEqual(r.next_after({'unit': 'week', 'n': 2}, D(2026, 10, 5), D(2026, 10, 19)), D(2026, 11, 2))
        self.assertEqual(r.next_after({'unit': 'day', 'n': 3}, D(2026, 10, 1), D(2026, 10, 2)), D(2026, 10, 4))
        self.assertEqual(r.occurrence({'unit': 'year', 'n': 1}, D(2024, 2, 29), 1), D(2025, 2, 28))

    def test_missed_counts_the_dates_that_passed(self):
        rule = {'unit': 'week', 'n': 1}
        self.assertEqual(r.missed(rule, D(2026, 10, 5), D(2026, 10, 5), D(2026, 10, 11)), 0)
        self.assertEqual(r.missed(rule, D(2026, 10, 5), D(2026, 10, 5), D(2026, 10, 20)), 2)

    def test_rules_are_checked(self):
        for bad in ({'unit': 'hour'}, {'unit': 'week', 'n': 0}, {'unit': 'month', 'nth': 5}, 'sometimes', None):
            with self.assertRaises(ValueError):
                r.clean_rule(bad)
        self.assertEqual(r.clean_rule('weekly'), {'unit': 'week', 'n': 1})


class Words(unittest.TestCase):
    today = D(2026, 10, 31)  # a Saturday

    def read(self, text):
        got = r.parse(text, self.today)
        return got and (got['rule'], got['anchor'], got['rest'])

    def test_plain_words(self):
        self.assertEqual(self.read('every first Monday of the month do payroll'), ({'unit': 'month', 'n': 1, 'nth': 1}, D(2026, 11, 2), 'Do payroll'))
        self.assertEqual(self.read('Water the plants every 3 days'), ({'unit': 'day', 'n': 3}, self.today, 'Water the plants'))
        self.assertEqual(self.read('every Friday send invoices'), ({'unit': 'week', 'n': 1}, D(2026, 11, 6), 'Send invoices'))
        self.assertEqual(self.read('Pay rent on the 1st of every month'), ({'unit': 'month', 'n': 1}, D(2026, 11, 1), 'Pay rent'))
        self.assertEqual(self.read('standup every weekday'), ({'unit': 'weekday', 'n': 1}, D(2026, 11, 2), 'Standup'))
        self.assertEqual(self.read('Board update monthly'), ({'unit': 'month', 'n': 1}, self.today, 'Board update'))
        self.assertEqual(self.read('every last Friday review the pipeline')[0], {'unit': 'month', 'n': 1, 'nth': -1})
        self.assertEqual(self.read('Elke maand facturen sturen')[0], {'unit': 'month', 'n': 1})

    def test_plain_words_in_every_app_language(self):
        """The rhythms the translated Custom… hint suggests ("every 2 weeks or every last Friday") read in each language."""
        two_weeks = {'unit': 'week', 'n': 2}
        last_friday = {'unit': 'month', 'n': 1, 'nth': -1}
        for every_2_weeks, every_last_friday in (
                ('elke 2 weken', 'elke laatste vrijdag'), ('toutes les 2 semaines', 'chaque dernier vendredi'),
                ('alle 2 Wochen', 'jeden letzten Freitag'), ('cada 2 semanas', 'cada último viernes'),
                ('ogni 2 settimane', 'ogni ultimo venerdì'), ('a cada 2 semanas', 'toda última sexta'),
                ('каждые 2 недели', 'каждую последнюю пятницу'), ('2週間ごと', '毎月最終金曜日'),
                ('2주마다', '매달 마지막 금요일'), ('每2周', '每月最后一个星期五')):
            self.assertEqual(self.read(every_2_weeks)[0], two_weeks, every_2_weeks)
            self.assertEqual(self.read(every_last_friday)[:2], (last_friday, D(2026, 11, 27)), every_last_friday)
        self.assertEqual(self.read('Buste paga il primo lunedì del mese'), ({'unit': 'month', 'n': 1, 'nth': 1}, D(2026, 11, 2), 'Buste paga'))
        self.assertEqual(self.read('Fatture ogni venerdì'), ({'unit': 'week', 'n': 1}, D(2026, 11, 6), 'Fatture'))
        self.assertEqual(self.read('毎週金曜日にゴミ出し'), ({'unit': 'week', 'n': 1}, D(2026, 11, 6), 'ゴミ出し'))
        for text in ('Giovedì chiama Sam', 'la prima domenica', 'cada segunda semana'):
            self.assertIsNone(r.parse(text, self.today), text)
        for text in ('smetti di ripetere', 'stop met herhalen', 'arrête de répéter', 'nicht mehr wiederholen',
                     'deja de repetir', 'pare de repetir', 'не повторяй', '繰り返しを止めて', '반복 중지', '不要重复'):
            self.assertTrue(r.STOP.search(text), text)

    def test_no_rhythm_no_repeat(self):
        for text in ('Send the weekly report', 'Monthly numbers to Sam by Friday', 'Call Sam about every detail', 'Book the trip'):
            self.assertIsNone(r.parse(text, self.today), text)

    def test_workday_of_the_month(self):
        today = D(2026, 11, 10)
        got = r.parse('Send the supplier report every second workday of the month', today, 'BE')
        self.assertEqual((got['rule'], got['anchor'], got['rest']),
                         ({'unit': 'month', 'n': 1, 'workday': 2, 'region': 'BE'}, D(2026, 12, 2), 'Send the supplier report'))
        # Belgium: 1 January is off, so January's 2nd workday is Tuesday the 5th; without known holidays, Monday the 4th
        self.assertEqual(r.next_after(got['rule'], got['anchor'], got['anchor']), D(2027, 1, 5))
        self.assertEqual(r.next_after({'unit': 'month', 'n': 1, 'workday': 2}, D(2026, 12, 2), D(2026, 12, 2)), D(2027, 1, 4))
        self.assertEqual(r.parse('Close the books last workday of the month', today)['rule'], {'unit': 'month', 'n': 1, 'workday': -1})
        self.assertEqual(r.parse('Close the books last workday of the month', today)['anchor'], D(2026, 11, 30))
        self.assertEqual(r.parse('every month on the 2nd business day send invoices', today)['rest'], 'Send invoices')
        self.assertEqual(r.parse('Facturen sturen elke tweede werkdag van de maand', today)['rule']['workday'], 2)
        self.assertEqual(r.describe(got['rule'], got['anchor']), 'monthly on the 2nd workday')

    def test_unsure_words_keep_the_whole_text_and_never_guess(self):
        today = D(2026, 11, 10)
        # "every 2nd business day": the 2nd of the month, or every other workday? Neither is guessed
        for text in ('Invoices every 2nd business day', 'Invoices every second workday', 'Invoices every 2nd workday',
                     'Send invoices on the second workday'):
            self.assertIsNone(r.parse(text, today), text)

    def test_every_second_week_and_plain_steps(self):
        today = D(2026, 11, 10)
        self.assertEqual(r.parse('Team review every second week', today)['rule'], {'unit': 'week', 'n': 2})
        self.assertEqual(r.parse('Water the plants every 2 days', today)['rule'], {'unit': 'day', 'n': 2})
        got = r.parse('Pay rent every month on day 2', today)
        self.assertEqual((got['rule'], got['anchor'], got['rest']), ({'unit': 'month', 'n': 1}, D(2026, 12, 2), 'Pay rent'))
        self.assertEqual(r.parse('Report every 2nd day of the month', today)['anchor'], D(2026, 12, 2))

    def test_describe(self):
        self.assertEqual(r.describe({'unit': 'month', 'n': 1, 'nth': 1}, D(2026, 11, 2)), 'monthly on the first Monday')
        self.assertEqual(r.describe({'unit': 'week', 'n': 2}, D(2026, 11, 6)), 'every 2 weeks on Friday')


class Today:
    """The owner's day, moved by the test."""
    day = D(2026, 11, 2)


class Series(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = {'accounts': [dict(x) for x in ACCOUNTS], 'timezone': 'Europe/Brussels'}
        Today.day = D(2026, 11, 2)
        patcher = patch.object(type(self.app), 'recurring_today', lambda self: Today.day)
        patcher.start(); self.addCleanup(patcher.stop)

    def act(self, name, **args):
        return self.app.action(name, args, owner_dashboard=True)

    def row(self, sid):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone())

    def series(self):
        with self.store.connect() as db:
            return [dict(x) for x in db.execute('SELECT * FROM recurring_series')]

    def open_cards(self):
        with self.store.connect() as db:
            return [dict(x) for x in db.execute("SELECT * FROM suggestions WHERE status NOT IN ('completed','rejected') ORDER BY created_at")]

    def done(self, sid, choice='complete'):
        self.store.decide(sid, choice, '', 'd-' + sid + choice, 'dashboard')

    def test_new_todo_with_repeats_comes_back_on_its_next_date_and_never_stacks(self):
        made = self.act('card_new', text='Do payroll', scope='work', repeat={'unit': 'month', 'n': 1, 'nth': 1})
        self.assertEqual(made['repeats']['anchor'], '2026-11-02')
        s = self.series()[0]
        self.assertEqual((s['current_id'], s['due'], s['work'], s['account_id']), (made['id'], '2026-11-02', 1, 'w'))
        # Still open: no second one, whatever the date
        Today.day = D(2026, 12, 20)
        self.assertEqual(self.app.recurring_step(), 0)
        self.assertEqual(len(self.open_cards()), 1)
        # It shows what it missed: December's first Monday passed
        with self.store.connect() as db:
            view = {'id': made['id']}
            r.annotate(db, [view], Today.day)
        self.assertEqual((view['repeats']['missed'], view['repeats']['next']), (1, '2027-01-04'))
        # Done late: the next is January's, not the missed December one
        self.done(made['id'])
        self.assertEqual(self.app.recurring_step(), 0)
        self.assertEqual(self.series()[0]['next_due'], '2027-01-04')
        Today.day = D(2027, 1, 4)
        self.assertEqual(self.app.recurring_step(), 1)
        cards = self.open_cards()
        self.assertEqual(len(cards), 1)
        nxt = cards[0]
        self.assertEqual((nxt['title'], nxt['due'], nxt['origin'], json.loads(nxt['account_ids'])), ('Do payroll', '2027-01-04', 'owner', ['w']))
        # Made by itself, sent nowhere: like New to-do, it is only on the screen
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM deliveries WHERE suggestion_id=?', (nxt['id'],)).fetchone()[0], 'not_sent')

    def test_plain_words_in_new_todo_talk_and_voice(self):
        made = self.act('card_new', text='every Friday send invoices', scope='personal')
        card = self.row(made['id'])
        self.assertEqual((card['title'], card['due'], json.loads(card['account_ids'])), ('Send invoices', '2026-11-06', ['p']))
        self.assertEqual(json.loads(self.series()[0]['rule']), {'unit': 'week', 'n': 1})
        # repeat: false keeps the words as typed
        plain = self.act('card_new', text='every Friday send invoices', repeat=False)
        self.assertEqual(self.row(plain['id'])['title'], 'every Friday send invoices')
        self.assertEqual(len(self.series()), 1)

    def test_new_todo_on_a_workday_of_the_month(self):
        Today.day = D(2026, 11, 10)
        made = self.act('card_new', text='Send the supplier report every second workday of the month', scope='work')
        card = self.row(made['id'])
        self.assertEqual((card['title'], card['due']), ('Send the supplier report', '2026-12-02'))
        self.assertEqual(json.loads(self.series()[0]['rule']), {'unit': 'month', 'n': 1, 'workday': 2, 'region': 'BE'})
        # Unsure words: the whole text stays the title and nothing repeats
        plain = self.act('card_new', text='Send the supplier report every 2nd business day', scope='work')
        self.assertEqual((self.row(plain['id'])['title'], self.row(plain['id'])['due']), ('Send the supplier report every 2nd business day', None))
        self.assertEqual(len(self.series()), 1)
        # Custom… in Repeats reads it too, with the owner's holidays
        self.assertEqual(self.act('repeat_read', text='every last workday of the month')['rule'], {'unit': 'month', 'n': 1, 'workday': -1, 'region': 'BE'})
        # ... as typed in any language; English may leave out its "every"
        self.assertEqual(self.act('repeat_read', text='ogni 2 settimane')['rule'], {'unit': 'week', 'n': 2})
        self.assertEqual(self.act('repeat_read', text='last Friday')['rule'], {'unit': 'month', 'n': 1, 'nth': -1})

    def test_a_day_named_in_the_words_is_the_day_it_repeats_on(self):
        monday = self.act('card_new', text='Send the numbers', due='2026-11-02')
        read = self.act('repeat_read', text='every Friday')
        self.assertTrue(read['day'])
        got = self.act('card_repeat', suggestion_id=monday['id'], repeat=read['rule'], anchor=read['anchor'])['repeats']
        self.assertEqual(D.fromisoformat(got['anchor']).weekday(), 4)
        got = self.act('card_repeat', suggestion_id=monday['id'], words='repeat this every Wednesday')['repeats']  # changed in its chat
        self.assertEqual(D.fromisoformat(got['anchor']).weekday(), 2)
        self.assertFalse(self.act('repeat_read', text='every 2 weeks')['day'])  # no day named: from the to-do's own date

    def test_more_repeat_change_skip_and_stop(self):
        made = self.act('card_new', text='Water the plants', due='2026-11-02')
        got = self.act('card_repeat', suggestion_id=made['id'], repeat='weekly')
        self.assertEqual(got['repeats']['rule'], {'unit': 'week', 'n': 1})
        got = self.act('card_repeat', suggestion_id=made['id'], words='repeat this every 3 days')
        self.assertEqual(got['repeats']['rule'], {'unit': 'day', 'n': 3})
        self.assertEqual(len(self.series()), 1)
        # Skip this one: not needed, and the next comes on its date
        skipped = self.act('card_repeat_skip', suggestion_id=made['id'])
        self.assertEqual((self.row(made['id'])['status'], skipped['next']), ('rejected', '2026-11-05'))
        Today.day = D(2026, 11, 5)
        self.app.recurring_step()
        second = self.open_cards()[0]
        # Snooze moves only this one; the series keeps its dates
        self.store.decide(second['id'], 'snooze', '', 'd-snz', 'dashboard', snooze_option='1w')
        self.assertEqual(self.series()[0]['due'], '2026-11-05')
        # Stop: this one stays an ordinary to-do, no next one
        self.assertIsNone(self.act('card_repeat', suggestion_id=second['id'], words='stop repeating')['repeats'])
        self.done(second['id'])
        Today.day = D(2026, 12, 1)
        self.assertEqual(self.app.recurring_step(), 0)
        self.assertEqual(self.open_cards(), [])
        with self.assertRaises(ValueError):
            self.act('card_repeat_skip', suggestion_id=second['id'])

    def test_a_day_named_with_the_rhythm_is_the_day_it_repeats_on(self):
        """Today is Monday November 2: the words' own day counts, in the chat, in Custom… and in an offer."""
        def repeats(sid):
            with self.store.connect() as db:
                view = {'id': sid}
                r.annotate(db, [view], Today.day)
            return view['repeats']['anchor'], view['repeats']['next']
        for due in (None, '2026-11-02'):  # one that doesn't repeat yet
            for words, first, then in (('repeat this every Friday', '2026-11-06', '2026-11-13'), ('repeat this every first Thursday', '2026-11-05', '2026-12-03'),
                                       ('repeat this every month on the 15th', '2026-11-15', '2026-12-15')):
                made = self.act('card_new', text='Water the plants', due=due, repeat=False)
                self.act('card_repeat', suggestion_id=made['id'], words=words)
                self.assertEqual(repeats(made['id']), (first, then), words)
        # One that repeats on Mondays: the named day from now on; without a day named it keeps its own
        made = self.act('card_new', text='Water the plants', due='2026-11-02', repeat='weekly')
        self.act('card_repeat', suggestion_id=made['id'], words='repeat this every 2 weeks')
        self.assertEqual(repeats(made['id']), ('2026-11-02', '2026-11-16'))
        self.act('card_repeat', suggestion_id=made['id'], words='repeat this every Friday')
        self.assertEqual(repeats(made['id']), ('2026-11-06', '2026-11-06'))
        # Custom…: what it read, from the to-do's own date, is what it sets
        later = self.act('card_new', text='Send the report', due='2026-12-28', repeat=False)
        got = self.act('repeat_read', text='every Friday', **{'from': '2026-12-28'})
        self.assertEqual((got['anchor'], got['day']), ('2027-01-01', True))
        self.act('card_repeat', suggestion_id=later['id'], repeat=got['rule'], anchor=got['anchor'])
        self.assertEqual(repeats(later['id']), ('2027-01-01', '2027-01-08'))
        self.assertFalse(self.act('repeat_read', text='every 2 weeks')['day'])

    def test_the_31st_said_in_a_shorter_month_stays_the_31st(self):
        """Today is Monday November 2: November has no 31st, so its last day, and then the 31st again."""
        found = r.parse('every month on the 31st', Today.day)
        rule, anchor = found['rule'], found['anchor']
        self.assertEqual((rule, anchor.isoformat()), ({'unit': 'month', 'n': 1, 'day': 31}, '2026-11-30'))
        dates = [r.occurrence(rule, anchor, k).isoformat() for k in range(5)]
        self.assertEqual(dates, ['2026-11-30', '2026-12-31', '2027-01-31', '2027-02-28', '2027-03-31'])
        self.assertEqual(r.clean_rule(rule), rule)
        self.assertIn('day 31', r.describe(rule, anchor))
        self.assertEqual(r.parse('every month on the 15th', Today.day)['rule'], {'unit': 'month', 'n': 1})
        for day in (0, 28, 32, '31', True):
            with self.assertRaises(ValueError):
                r.clean_rule({'unit': 'month', 'n': 1, 'day': day})
        made = self.act('card_new', text='Close the month', due='2026-11-02', repeat=False)
        self.act('card_repeat', suggestion_id=made['id'], words='repeat this every month on the 31st')
        with self.store.connect() as db:
            view = {'id': made['id']}
            r.annotate(db, [view], Today.day)
        self.assertEqual((view['repeats']['rule'].get('day'), view['repeats']['anchor'], view['repeats']['next']), (31, '2026-11-30', '2026-12-31'))

    def test_only_the_owner_sets_repeats(self):
        made = self.act('card_new', text='Water the plants')
        for name in ('card_repeat', 'card_repeat_skip', 'recurring_offer'):
            with self.assertRaises(ValueError):
                self.app.action(name, {'suggestion_id': made['id'], 'repeat': 'daily'}, owner_dashboard=False)
        self.assertEqual(self.series(), [])

    def test_the_preparation_gets_the_previous_result(self):
        made = self.act('card_new', text='Do payroll', repeat='monthly')
        with self.store.connect() as db:
            self.assertIn('It is the first one', r.prep_lines(db, made['id']))
            db.execute("UPDATE suggestions SET body='Paid 4 people, 18,200 EUR in total. Sam joined.' WHERE id=?", (made['id'],))
        self.store.decide(made['id'], 'complete', 'Use the new bank template next time', 'd-1', 'dashboard')
        Today.day = D(2026, 12, 2)
        self.app.recurring_step()
        nxt = self.open_cards()[0]
        with self.store.connect() as db:
            lines = r.prep_lines(db, nxt['id'])
        self.assertIn('monthly on day 2', lines)
        self.assertIn('18,200 EUR', lines)
        self.assertIn('2026-11-02, done', lines)
        self.assertIn('Use the new bank template', lines)

    def test_done_before_its_date_keeps_that_date_and_knows_its_period(self):
        # A new monthly to-do on the 10th: its first date is next month's 2nd, but the owner does it now for the
        # period that is due. That date still comes; the run works out the period from the dates instead of asking.
        Today.day = D(2026, 11, 10)
        made = self.act('card_new', text='Send the monthly report', due='2026-12-02', repeat='monthly')
        self.assertEqual(self.series()[0]['due'], '2026-12-02')
        with self.store.connect() as db:
            early = r.prep_lines(db, made['id'], today=Today.day)
        self.assertIn('this one is for 2026-12-02. It is being done before that date, today (2026-11-10)', early)
        self.assertIn("don't ask which one", early)
        self.done(made['id'])
        self.app.recurring_step()
        self.assertEqual(self.series()[0]['next_due'], '2026-12-02')  # not 2027-01-02: that date still comes
        Today.day = D(2026, 12, 1)
        self.assertEqual(self.app.recurring_step(), 0)
        Today.day = D(2026, 12, 2)
        self.assertEqual(self.app.recurring_step(), 1)
        nxt = self.open_cards()[0]
        self.assertEqual(nxt['due'], '2026-12-02')
        with self.store.connect() as db:
            lines = r.prep_lines(db, nxt['id'], today=Today.day)
        self.assertIn('The previous one (2026-12-02, done)', lines)  # the early one is its previous, not "the first one"
        self.assertNotIn('before that date', lines)
        # Done on its date: the next is the month after
        self.done(nxt['id'])
        self.app.recurring_step()
        self.assertEqual(self.series()[0]['next_due'], '2027-01-02')

    def test_skipped_before_its_date_passes_that_date_over(self):
        Today.day = D(2026, 11, 10)
        made = self.act('card_new', text='Send the monthly report', due='2026-12-02', repeat='monthly')
        self.act('card_repeat_skip', suggestion_id=made['id'])
        self.app.recurring_step()
        self.assertEqual(self.series()[0]['next_due'], '2027-01-02')

    def test_offer_from_a_learned_note_is_asked_once_and_makes_nothing_by_itself(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO facts(text,decision_id,created_at) VALUES('Sends the board update every first Monday','x','2026-10-01T00:00:00+00:00')")
            db.execute("INSERT INTO facts(text,decision_id,created_at) VALUES('Lives in Ghent','y','2026-10-01T00:00:00+00:00')")
        asked = []
        self.app.recurring_judge = lambda prompt: asked.append(prompt) or '{"1": "Send the board update"}'
        self.assertEqual(self.app.recurring_offers_step(), 1)
        self.assertEqual(len(asked), 1)
        self.assertIn('1. Sends the board update every first Monday', asked[0])
        self.assertNotIn('Ghent', asked[0])  # no rhythm in it: never asked about
        self.assertEqual(self.app.recurring_offers_step(), 0)  # once
        self.assertEqual(len(asked), 1)  # and judged once
        with self.store.connect() as db:
            offer = r.offer_view(db)
        self.assertEqual((offer['title'], offer['rule']), ('Send the board update', {'unit': 'month', 'n': 1, 'nth': 1}))
        self.assertEqual(self.open_cards(), [])
        self.act('recurring_offer', key=offer['key'], choice='no')
        with self.store.connect() as db:
            self.assertIsNone(r.offer_view(db))
        self.assertEqual((self.open_cards(), self.series()), ([], []))

    def test_offer_skips_rules_and_ended_notes(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO facts(text,decision_id,created_at,fact_kind) VALUES('Runs payroll every first Monday','b','2026-10-01T00:00:00+00:00','commitment')")
            db.execute("INSERT INTO facts(text,decision_id,created_at,fact_kind,valid_until) VALUES('Sends the pilot recap every week','c','2026-10-01T00:00:00+00:00','commitment','2026-10-01')")
            db.execute("INSERT INTO facts(text,decision_id,created_at,kind) VALUES('Checks the backups every Monday','d','2026-10-01T00:00:00+00:00','draft')")
        self.app.recurring_judge = lambda prompt: '{"1": "Run payroll"}'
        self.assertEqual(self.app.recurring_offers_step(), 1)
        with self.store.connect() as db:
            self.assertEqual(r.offer_view(db)['title'], 'Run payroll')

    def test_note_candidates_keep_only_holding_learned_notes(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO facts(text,decision_id,created_at,valid_until) VALUES('Sends the board update every first Monday','e','2026-10-01T00:00:00+00:00','2026-12-31')")
            db.execute("INSERT INTO facts(text,decision_id,created_at,valid_until) VALUES('Waters the plants every Friday','f','2026-10-01T00:00:00+00:00','2026-11-30')")
            db.execute("INSERT INTO facts(text,decision_id,created_at,merged_into) VALUES('Calls the bank every Monday','g','2026-10-01T00:00:00+00:00','1')")
            db.execute("INSERT INTO facts(text,decision_id,created_at,removed_at) VALUES('Books the gym every Tuesday','h','2026-10-01T00:00:00+00:00','2026-10-02')")
            texts = [c['text'] for c in r.note_candidates(db, dt.date(2026, 12, 1))]
        self.assertEqual(texts, ['Sends the board update every first Monday'])

    # A rhythm in a note's words is not a task: terms of a deal, a charge that renews by itself and someone else's duty
    # read as "each month" too. Only a task the owner could forget is offered, in the small model's words for it.
    NOTES = ('A partner gets 30% of what the company is paid, for life, credited to their partner account each month in which charges succeed.',
             'Your design tool subscription renews by itself every month.',
             'Your accountant files the VAT return every month.',
             'You pay the cleaner on the 1st of each month.')

    def add_notes(self):
        with self.store.connect() as db:
            for n, text in enumerate(self.NOTES):
                db.execute("INSERT INTO facts(text,decision_id,created_at,fact_kind) VALUES(?,?,'2026-10-01T00:00:00+00:00','fact')", (text, f'n{n}'))

    def test_only_what_the_owner_does_is_offered(self):
        self.add_notes()
        asked = []
        # newest first: the cleaner is 1, the accountant 2, the subscription 3, the partner's commission 4
        self.app.recurring_judge = lambda prompt: asked.append(prompt) or '{"1": "Pay the cleaner"}'
        self.assertEqual(self.app.recurring_offers_step(), 1)
        for text in self.NOTES:
            self.assertIn(text, asked[0])
        for words in ('owner themselves', 'renews by itself', 'commission', 'another person', 'could forget', 'tick off', 'a habit', 'an appointment', 'in the language "en"', 'no suggestion is better than a wrong one'):
            self.assertIn(words, asked[0])
        with self.store.connect() as db:
            offer = r.offer_view(db)
            skipped = db.execute("SELECT count(*) FROM recurring_offers WHERE status='skipped' AND decided_at IS NOT NULL").fetchone()[0]
        self.assertEqual((offer['title'], offer['rule']), ('Pay the cleaner', {'unit': 'month', 'n': 1}))
        self.assertEqual(skipped, 3)
        self.act('recurring_offer', key=offer['key'], choice='no')
        self.assertEqual(self.app.recurring_offers_step(), 0)
        self.assertEqual(len(asked), 1)  # the skipped ones are never judged again, nor shown
        with self.store.connect() as db:
            self.assertIsNone(r.offer_view(db))

    def test_the_offer_makes_the_task_and_not_the_notes_sentence(self):
        self.add_notes()
        self.app.recurring_judge = lambda prompt: '{"1": "Betaal de poetshulp"}'
        self.app.recurring_offers_step()
        with self.store.connect() as db:
            self.assertEqual([c[0] for c in db.execute("SELECT text FROM recurring_offers WHERE status='open'")], ['Betaal de poetshulp'])
            key = r.offer_view(db)['key']
        self.act('recurring_offer', key=key, choice='yes')
        self.assertEqual([s['text'] for s in self.series()], ['Betaal de poetshulp'])

    def test_a_task_said_no_to_is_not_asked_again_from_another_note(self):
        self.add_notes()
        self.app.recurring_judge = lambda prompt: '{"1": "Pay the cleaner"}'
        self.app.recurring_offers_step()
        with self.store.connect() as db:
            key = r.offer_view(db)['key']
        self.act('recurring_offer', key=key, choice='no')
        with self.store.connect() as db:
            db.execute("INSERT INTO facts(text,decision_id,created_at) VALUES('The cleaner is paid by you every month.','z','2026-10-02T00:00:00+00:00')")
        self.assertEqual(self.app.recurring_offers_step(), 0)
        with self.store.connect() as db:
            self.assertIsNone(r.offer_view(db))

    def test_no_answer_offers_nothing_and_asks_again_later(self):
        self.add_notes()
        for reply in ('Sure, the cleaner one.', '1', RuntimeError('model down')):
            def judge(prompt, reply=reply):
                if isinstance(reply, Exception):
                    raise reply
                return reply
            self.app.recurring_judge = judge
            self.assertEqual(self.app.recurring_offers_step(), 0)
            with self.store.connect() as db:
                self.assertEqual(db.execute('SELECT count(*) FROM recurring_offers').fetchone()[0], 0)
        self.app.recurring_judge = lambda prompt: '{}'
        self.assertEqual(self.app.recurring_offers_step(), 0)
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM recurring_offers WHERE status='skipped'").fetchone()[0], 4)
            self.assertIsNone(r.offer_view(db))

    def test_an_open_offer_from_before_the_judgment_is_judged_and_cleared(self):
        self.add_notes()
        with self.store.connect() as db:
            fid = db.execute("SELECT id FROM facts WHERE text LIKE 'A partner%'").fetchone()[0]
            db.execute("INSERT INTO recurring_offers(key,source,title,text,rule,anchor,created_at) VALUES(?,'fact','A partner gets 30%','A partner gets 30%','{\"unit\": \"month\", \"n\": 1}','2026-11-10','2026-11-01T00:00:00+00:00')",
                       (f'fact:{fid}',))
            self.assertEqual(r.offer_view(db)['title'], 'A partner gets 30%')
        self.app.recurring_judge = lambda prompt: '{"1": "Pay the cleaner"}'
        self.app.recurring_offers_step()
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM recurring_offers WHERE key=?', (f'fact:{fid}',)).fetchone()[0], 'skipped')
            self.assertEqual(r.offer_view(db)['title'], 'Pay the cleaner')

    def test_answer_reading(self):
        self.assertEqual(r.owner_tasks_answer(' {"1": "Pay the cleaner.", "3": "Send  the report"} ', 3), {0: 'Pay the cleaner', 2: 'Send the report'})
        self.assertEqual(r.owner_tasks_answer('```json\n{"2": "給与を支払う"}\n```', 3), {1: '給与を支払う'})
        self.assertEqual(r.owner_tasks_answer('{}', 3), {})
        # no such note, no task in it, or a whole sentence instead of one
        self.assertEqual(r.owner_tasks_answer(json.dumps({'7': 'Pay', '1': '', '2': None, '3': 'You travel between two towns ' * 4}), 3), {})
        for none in ('', '0', '1 and 3', '[1]', '{"1": '):
            self.assertIsNone(r.owner_tasks_answer(none, 3))

    def test_offer_from_a_rhythm_repeats_the_open_one(self):
        with self.store.connect() as db:
            for n, (day, status) in enumerate([('2026-08-03', 'completed'), ('2026-09-01', 'completed'), ('2026-10-01', 'completed'), ('2026-11-02', 'pending')]):
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES(?,?,?,?,?,?,?,?)",
                           (f'c{n}', f'k{n}', f'Send the {day[5:7]} invoices to Acme', '', '[]', '["w"]', status, day + 'T08:00:00+00:00'))
        self.app.recurring_offers_step()
        with self.store.connect() as db:
            offer = r.offer_view(db)
        self.assertEqual((offer['source'], offer['rule'], offer['card_id']), ('rhythm', {'unit': 'month', 'n': 1}, 'c3'))
        self.act('recurring_offer', key=offer['key'], choice='yes')
        self.assertEqual(self.series()[0]['current_id'], 'c3')
        self.assertEqual(len(self.open_cards()), 1)


class OldDatabase(unittest.TestCase):
    def test_a_database_from_before_recurring_to_dos_upgrades(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'e.sqlite'
            machine_main.Store(path)
            with sqlite3.connect(path) as db:  # the schema before this change: no recurring tables
                db.executescript('DROP TABLE recurring_series; DROP TABLE recurring_cards; DROP TABLE recurring_offers;')
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES('old','k','Old one','','[]','[\"w\"]','pending','2026-10-01T00:00:00+00:00')")
                cards = [{'id': 'old'}]
                db.row_factory = sqlite3.Row
                r.annotate(db, cards, D(2026, 11, 2))  # before the upgrade: nothing, no error
                self.assertEqual(r.offer_view(db), None)
            store = machine_main.Store(path)
            with store.connect() as db:
                self.assertEqual({x[0] for x in db.execute("SELECT name FROM sqlite_master WHERE name LIKE 'recurring_%' AND type='table'")},
                                 {'recurring_series', 'recurring_cards', 'recurring_offers'})
                self.assertEqual(db.execute("SELECT title FROM suggestions WHERE id='old'").fetchone()[0], 'Old one')


if __name__ == '__main__':
    unittest.main()
