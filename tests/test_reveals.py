"""Reveals (machine/store/reveals.py, flag `reveals`): which Subscriptions to-dos may unroll as a receipt or show a saving, which of their rows count, and how often. Plain code over
made-up names and amounts; the page's side is tests/test_reveals_dashboard.mjs."""
import datetime as dt
import json
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch

import machine.main as machine_main
import timeutil
from machine import actions, feature_flags
from machine.admin import payers
from machine.admin.rows import A_YEAR
from machine.owner_error import OwnerError
from machine.routines import subscriptions, unused
from machine.store import reveals

NOW = dt.datetime(2031, 3, 12, 10, 0, tzinfo=dt.timezone.utc)


class Reveals(unittest.TestCase):
    protect = False

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite', protect=self.protect)
        self.n = 0
        self.at(NOW)

    def at(self, when):
        """The time it is from here on."""
        self.now = when
        p = patch.object(timeutil, 'clock', lambda tz=dt.timezone.utc: when.astimezone(tz))
        p.start()
        self.addCleanup(p.stop)

    def row(self, amount='10.00', period='month', currency='USD', days=5, says=None, **more):
        """A row as the routine makes it, with the mail it came from: days old, saying says (or the row's own amount)."""
        self.n += 1
        body = f'Your plan. Total {currency} {amount}' if says is None else says
        with self.store.connect() as db:
            event = self.event(db, body, days)
        return {'key': f'service{self.n}', 'name': f'Service {self.n}', 'amount': amount, 'currency': currency, 'period': period, 'next': '2031-04-01', 'change': None, 'area': 'personal', 'plain': True,
                'event': event, 'link': None, 'reply': True, **more}

    def event(self, db, body, days):
        when = (self.now - dt.timedelta(days=days)).isoformat()
        return db.execute("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at,version) VALUES('p',?,'email',?,?,?,'{}',?,?,1)",
                          (f'm{self.n}', when, 'Your receipt', body, f'h{self.n}', when)).lastrowid

    def todo(self, rows, unopened=None, status='pending'):
        """A Subscriptions to-do made with these rows, and how the status has it."""
        self.n += 1
        sid, stamp = f'{self.n:016x}', self.now.isoformat()
        with self.store.connect() as db:
            subscriptions.ensure(db)
            event = db.execute("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at,version) VALUES('p',?,'routine',?,?,'',?,?,?,1)",
                               (f'r{self.n}', stamp, 'Subscriptions to review', json.dumps({'subs': True, 'rows': rows}), f'h{self.n}', stamp)).lastrowid
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES(?,?,?,'',?,'[\"p\"]',?,?)",
                       (sid, f'k{self.n}', 'Subscriptions to review', json.dumps([event]), status, stamp))
            subscriptions.record(db, sid, rows, stamp)
        return self.card(sid, unopened, status)

    def card(self, sid, unopened=None, status='pending'):
        with self.store.connect() as db:
            subs = subscriptions.view(db, sid, subscriptions_metas(db, sid))
        return {'id': sid, 'status': status, 'subs': {**subs, **({'unopened': unopened} if unopened else {})}}

    def of(self, card):
        return self.store.reveals([card]).get(card['id'])

    def test_a_receipt_from_five_rows(self):
        self.assertIsNone(self.of(self.todo([self.row() for _ in range(4)])))
        self.assertEqual(self.of(self.todo([self.row() for _ in range(5)])), {'kind': 'receipt', 'rows': [0, 1, 2, 3, 4], 'more': [], 'play': True})

    def test_twelve_rows_and_four_hundred(self):
        self.assertEqual(self.of(self.todo([self.row() for _ in range(12)]))['rows'], list(range(12)))
        rows = [self.row(amount=f'{n}.00') for n in range(1, 401)]
        rows[7] = self.row(amount='40000.00')  # a hundred times the rest: on the receipt, in its own place
        found = self.of(self.todo(rows))
        self.assertEqual(found['rows'], [7, *range(389, 400)])
        self.assertEqual(sorted(found['rows'] + found['more']), list(range(400)))

    def test_only_amounts_that_are_certain(self):
        """Left out: a trial, an old amount, a yearly one whose mail says something else, no mail, no amount, a private matter and one nobody judged."""
        good = [self.row() for _ in range(5)] + [self.row('99.00', 'year')]
        bad = [self.row(change={'kind': 'trial'}), self.row(days=61), self.row('99.00', 'year', says='It renews soon. Last year: USD 89.00'), self.row(event=None), self.row(amount=None),
               self.row(plain=False), self.row(plain=False, area='work'), {k: v for k, v in self.row().items() if k != 'plain'}, self.row(currency='XAU')]
        found = self.of(self.todo([*bad, *good]))
        self.assertEqual(found['rows'], list(range(len(bad), len(bad) + 6)))
        self.assertEqual(found['more'], [])

    def test_currencies_stay_apart(self):
        rows = [self.row(currency='JPY', amount='900') for _ in range(13)] + [self.row(currency='EUR')]
        found = self.of(self.todo(rows))
        self.assertIn(13, found['rows'])  # the whole of its own total, however small next to the yen
        self.assertIsNone(self.of(self.todo([self.row(currency=c) for c in ('USD', 'EUR', 'GBP', 'CHF', 'USD')])))  # four totals is no sum

    def test_a_saving_from_a_hundred_a_year(self):
        said = '2030-12-01'
        self.assertEqual(self.of(self.todo([self.row('8.34')], unopened=said)), {'kind': 'saving', 'rows': [0], 'more': [], 'play': True})
        self.assertIsNone(self.of(self.todo([self.row('8.33')], unopened=said)))           # $99.96
        self.assertIsNone(self.of(self.todo([self.row('900', currency='JPY')], unopened=said)))  # no hundred dollars, however many yen
        self.assertIsNone(self.of(self.todo([self.row('40.00')])))                         # a list of one is no saving
        self.assertIsNone(self.of(self.todo([self.row('40.00', days=61)], unopened=said)))
        self.assertIsNone(self.of(self.todo([self.row('40.00', plain=False)], unopened=said)))

    def test_private_closed_and_picked(self):
        card = self.todo([self.row() for _ in range(5)])
        with self.store.connect() as db:
            db.execute("UPDATE subs_items SET choice='keep' WHERE suggestion_id=? AND item=2", (card['id'],))
        self.assertIs(self.of(self.card(card['id']))['play'], False)  # somebody is at work on it: only its total
        self.assertEqual(self.store.reveals([{**card, 'status': 'completed'}]), {})
        with patch.object(reveals.private_apart, 'apart', lambda db: {card['id']}):
            self.assertIsNone(self.of(card))

    def test_once_a_day_and_three_a_week(self):
        cards = [self.todo([self.row() for _ in range(5)]) for _ in range(5)]
        plays = lambda: [x['play'] for x in self.store.reveals(cards).values()]  # noqa: E731
        for n in range(3):
            self.assertIs(plays()[n], True)
            self.assertEqual(self.store.reveal_seen(cards[n]['id']), {'seen': True})
            self.assertEqual(plays(), [False] * 5)
            self.at(NOW + dt.timedelta(days=n + 1))
        self.assertEqual(plays(), [False] * 5)  # three this week
        self.at(NOW + dt.timedelta(days=8))
        self.assertEqual(plays(), [False] * 3 + [True] * 2)  # never the same one again
        self.store.reveal_seen(cards[3]['id'])
        self.store.reveal_seen(cards[3]['id'])
        self.at(NOW + dt.timedelta(days=70))
        self.store.reveal_seen(cards[4]['id'])
        with self.store.connect() as db:
            self.assertEqual(list(reveals._shown(db)), [cards[4]['id']])  # what is kept doesn't grow

    def test_an_empty_database(self):
        self.assertEqual(self.store.reveals([]), {})
        self.assertRaises(OwnerError, self.store.reveal_seen, 'no-such-todo')

    def test_the_action_is_the_owners(self):
        app = object.__new__(machine_main.App)
        app.store, app.config = self.store, {'accounts': []}
        card = self.todo([self.row() for _ in range(5)])
        self.assertIn('reveal_seen', actions.DASHBOARD_ACTIONS)
        self.assertRaises(OwnerError, app.action, 'reveal_seen', {'suggestion_id': card['id']}, owner_dashboard=False)
        self.assertEqual(app.action('reveal_seen', {'suggestion_id': card['id']}, owner_dashboard=True), {'seen': True})

    def test_off_changes_nothing(self):
        """Off by default; the two prompts are the ones they were, and no row gets a judgment."""
        self.assertFalse(feature_flags.on({}, reveals.FLAG))
        found = [{'id': 1, 'sender': 'Notely <billing@notely.example>', 'name': 'Notely', 'amount': '12.00', 'currency': 'USD', 'period': 'month', 'next': '2031-04-01', 'change': None,
                  'snippet': 'Total USD 12.00', 'title': 'Receipt', 'event': 1, 'link': None, 'reply': True, 'account': 'p', 'key': 'notely'}]
        row = {'name': 'Notely', 'site': 'notely.example', 'amount': '12.00', 'currency': 'USD', 'period': 'month'}
        for ask in (lambda *a: subscriptions.prompt(found, {1: 'personal'}, *a), lambda *a: unused.prompt([(row, 'Total USD 12.00')], *a)):
            self.assertNotIn('"private"', ask())
            self.assertIn(subscriptions.PRIVATE, ask(True))


def subscriptions_metas(db, sid):
    return [r[0] for r in db.execute('SELECT e.metadata FROM suggestions s JOIN json_each(s.event_ids) j JOIN events e ON e.id=j.value WHERE s.id=?', (sid,))]


class Admin(unittest.TestCase):
    """The same on Admin's Subscriptions tab: reveals.admin over the page as Admin gives it, and its own total."""
    protect = False

    def setUp(self):
        Reveals.setUp(self)
        self.held = {}

    at = Reveals.at

    def line(self, n, amount='10.00', payer='personal', currency='EUR', period='month', **more):
        """A line as it is kept, and as the page has it."""
        row = {'price': amount, 'currency': currency, 'period': period, 'yearly': {'total': str(Decimal(amount) * {'month': 12, 'year': 1}[period]), 'currency': currency, 'how': 'worked out'}, **more}
        self.held[f'c:{payer}{n}'] = (payer, row)

    def page(self, rates={'EUR': '1', 'USD': '1.25'}, months=(), **more):  # noqa: B006
        costs, groups = {i: payers.cost(row, A_YEAR, 'EUR', rates) for i, (_, row) in self.held.items()}, []
        for of in dict.fromkeys(payer for payer, _ in self.held.values()):
            groups.append({'id': of, 'name': '', 'currency': 'EUR', 'months': list(months), 'yearly': payers.total([{'row': row} for payer, row in self.held.values() if payer == of], A_YEAR, 'EUR', rates), **payers.spent(months)})
        rows = [{'id': i, 'payer': payer, **{k: row[k] for k in ('price', 'canceled', 'trial', 'waits') if k in row}} for i, (payer, row) in self.held.items()]
        return {'reading': None, 'subs': {'rows': rows, 'groups': groups}, **more}, costs

    def admin(self, **more):
        page, costs = self.page(**more)
        with self.store.connect() as db:
            return reveals.admin(db, page, costs)

    def seen(self):
        with self.store.connect() as db:
            reveals.admin_seen(db, self.page()[0]['subs']['groups'])

    def test_the_dearest_first_up_to_the_tabs_own_total(self):
        for n in range(4):
            self.line(n, f'{n + 1}.00')
        self.assertIsNone(self.admin())
        self.line(4, '12.50', currency='USD')  # 10.00 in euros: the tab's conversion
        found = self.admin()
        self.assertEqual(found, {'payer': 'personal', 'rows': [f'c:personal{n}' for n in (4, 3, 2, 1, 0)], 'more': 0, 'rest': 0, 'past': False, 'steps': ['120.00', '168.00', '204.00', '228.00', '240.00']})
        self.assertEqual(found['steps'][-1], self.page()[0]['subs']['groups'][0]['yearly'])

    def test_four_hundred(self):
        for n in range(400):
            self.line(n, f'{n + 1}.33')
        found = self.admin()
        self.assertEqual((found['rows'][0], len(found['rows']), found['more'], len(found['steps'])), ('c:personal399', 12, 388, 13))
        self.assertEqual(found['steps'][-1], self.page()[0]['subs']['groups'][0]['yearly'])

    def test_what_was_paid_where_the_tab_has_that(self):
        for n in range(6):
            self.line(n)
        months = [[f'2030-{m:02d}', f'{50 + m}.10'] for m in range(1, 13)]
        found = self.admin(months=months)
        self.assertEqual((found['past'], len(found['steps']), found['steps'][0], found['steps'][-1]), (True, 12, '51.10', payers.spent(months)['past']))

    def test_one_payer_only(self):
        for n in range(6):
            self.line(n)
            self.line(n, '99.00', payer='work:acme.example')
        found = self.admin()
        self.assertEqual((found['payer'], found['steps'][-1]), ('work:acme.example', '7128.00'))
        self.assertTrue(all('work' in i for i in found['rows']))

    def test_not_while_the_total_isnt_sure(self):
        for n in range(8):
            self.line(n)
        for more in ({'reading': {'to': '2031-01-01'}}, {'reading': {}}, {'reading': {'sorts': True}}, {'offer': {}}):
            self.assertIsNone(self.admin(**more), more)
        self.line(8, yearly=None, price=None)
        self.assertEqual(self.admin()['rest'], 1)
        self.line(9, trial=True)
        self.line(10, canceled=True)
        self.assertEqual((len(self.admin()['rows']), self.admin()['rest']), (8, 1))  # neither runs on
        self.line(11, waits=True)
        self.assertIsNone(self.admin())  # its file is still to be read
        del self.held['c:personal11']
        self.line(12, currency='XAF')
        self.assertIsNone(self.admin())  # no rate: it would miss from the total
        del self.held['c:personal12']
        for n in range(20, 22):
            self.line(n, yearly=None, price=None)
        self.assertIsNone(self.admin())  # three of eleven unknown

    def test_once_then_only_for_news_and_after_ninety_days(self):
        for n in range(6):
            self.line(n)  # 720 a year
        self.assertTrue(self.admin())
        self.seen()
        self.assertIsNone(self.admin())
        self.line(7, '20.00')  # 960: a third more
        self.at(NOW + dt.timedelta(days=89))
        self.assertIsNone(self.admin())
        self.at(NOW + dt.timedelta(days=91))
        self.assertTrue(self.admin())
        del self.held['c:personal7']
        self.line(7, '10.00')  # 840: no news
        self.assertIsNone(self.admin())

    def test_it_counts_with_the_to_dos(self):
        for n in range(6):
            self.line(n)
        with self.store.connect() as db:
            self.assertTrue(reveals._room(db, NOW))
        self.seen()
        with self.store.connect() as db:
            self.assertFalse(reveals._room(db, NOW))
            self.assertTrue(reveals._room(db, NOW + dt.timedelta(days=1)))

    def test_nothing_at_all(self):
        self.assertIsNone(self.admin())
        with self.store.connect() as db:
            self.assertIsNone(reveals.admin(db, {'reading': None, 'subs': {'rows': [], 'groups': [{'id': 'personal', 'n': 0, 'yearly': None}]}}, {}))

    def test_the_company_is_kept_as_a_hash(self):
        for n in range(6):
            self.line(n, payer='work:acme.example')
        self.seen()
        with self.store.connect() as db:
            self.assertNotIn('acme', json.dumps(reveals._held(db, reveals.ADMIN)))


class SealedAdmin(Admin):
    protect = True


class Sealed(Reveals):
    """The same with the database's texts sealed."""
    protect = True


if __name__ == '__main__':
    unittest.main()
