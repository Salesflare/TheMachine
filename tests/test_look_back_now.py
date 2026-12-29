"""The look back as the first look's last part (App.first_dig, App.look_back_step, App.history_month): a week that gave
fewer than three to-dos goes on at once with the month before it. A made-up mailbox that answers like Gmail or Graph, no
model, nothing is sent."""
import base64, datetime as dt, json, re, tempfile, time, unittest
from pathlib import Path
from unittest import mock

from machine.app import history as app_history
from machine.sources import ms_graph
from machine.sources.gmail import Gmail, message_event
from machine.sources.reading import SourceError
from machine.store import look_back
from pinned import pinned
from seams import flag_off
from test_first_look import a, patch_everywhere

NOW = dt.datetime(2026, 12, 28, 10, tzinfo=dt.timezone.utc)
setUpModule, tearDownModule = flag_off('review_who_next')


class Mailbox:
    """Gmail's list and reads over made-up mail; `slow_down`: the read (counted from 1) it answers with a 429."""
    def __init__(self, *mails, slow_down=None):
        self.mails, self.slow_down, self.lists, self.reads, self.delay = {m['id']: m for m in mails}, slow_down, [], [], 0

    def __call__(self, config, account):
        return self

    def profile(self):
        time.sleep(self.delay)
        return {'emailAddress': 'pat@home.example', 'historyId': '1'}

    def get(self, resource, params=None):
        time.sleep(self.delay)
        if resource == 'messages':
            self.lists.append(params['q'])
            after, before = (int(re.search(word + r':(\d+)', params['q'])[1]) * 1000 for word in ('after', 'before'))
            aside = {'CATEGORY_' + c.upper() for c in re.findall(r'-category:(\w+)', params['q'])}
            found = sorted((m for m in self.mails.values() if after <= int(m['internalDate']) < before and not aside & set(m['labelIds'])),
                           key=lambda m: -int(m['internalDate']))
            start = int(params.get('pageToken') or 0)
            stop = start + params['maxResults']
            return {'messages': [{'id': m['id']} for m in found[start:stop]], **({'nextPageToken': str(stop)} if len(found) > stop else {})}
        self.reads.append(resource.split('/')[1])
        if len(self.reads) == self.slow_down:
            raise SourceError('gmail', 429, 60)
        return self.mails[self.reads[-1]]


def raw(key, days, who='Lee Moss <lee@friends.example>', title='The form', body='Can you send me the signed form?', labels=('INBOX',), thread=None):
    at = NOW - dt.timedelta(days=days)
    return {'id': key, 'threadId': thread or 't-' + key, 'internalDate': str(int(at.timestamp() * 1000)), 'labelIds': list(labels), 'snippet': '',
            'payload': {'mimeType': 'text/plain', 'headers': [{'name': n, 'value': v} for n, v in (('From', who), ('To', 'Pat <pat@home.example>'), ('Subject', title))],
                        'body': {'data': base64.urlsafe_b64encode(body.encode()).decode()}}}


MONTH = (raw('ask', 16), raw('answered', 12, title='Dinner?', body='Are you coming?'),
         raw('answer', 11, 'Pat <pat@home.example>', 'Re: Dinner?', 'Yes', ('SENT',), 't-answered'),
         raw('bill', 14, 'Energy <no-reply@energy.example>', 'Invoice 2026-88121', 'Please pay EUR 84.20 by January 12, 2027.'),
         raw('offer', 9, 'Offers <news@shop.example>', 'Sale until January 5, 2027', 'Now EUR 19.99', ('INBOX', 'CATEGORY_PROMOTIONS')))


class LookBackNow(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        clock = pinned(NOW); self.clock = clock.__enter__(); self.addCleanup(clock.__exit__, None, None, None)
        for name, value in (('has_model', True), ('openclaw_model', 'claude-cli/claude-opus-5-5')):
            p = patch_everywhere(a, name, return_value=value); p.start(); self.addCleanup(p.stop)
        self.account = {'id': 'work', 'service': 'gmail', 'email': 'pat@home.example', 'transport': 'gog'}
        a.Store.accounts = [self.account]; self.addCleanup(setattr, a.Store, 'accounts', [])
        self.path, self.asked = Path(temp.name) / 'events.sqlite', []
        self.start(Mailbox(*MONTH))

    def start(self, mailbox):
        """The service, also after a restart: a new App on the same database."""
        self.mailbox, self.store = mailbox, a.Store(self.path)
        self.app = object.__new__(a.App); self.app.store, self.app.model_usage = self.store, None
        self.app.batch_review_on = lambda: False
        self.app.config = {'accounts': [self.account], 'review_worker': {'enabled': True}, 'delivery_enabled': True, 'database': str(self.path)}
        self.app.HISTORY_SOURCES = {'mail': (mailbox, message_event)}

    def week(self, count=2):
        with self.store.connect() as db:
            db.execute("INSERT OR REPLACE INTO milestones(name,at) VALUES('tracking_since',?)", (NOW.isoformat(),))
        self.store.commit_page('work', {'mode': 'incremental'}, [message_event(self.account, raw(f'w{n}', 1 + n / 10, title='Hello', body='Hi')) for n in range(count)])

    def step(self, answer='admitted'):
        self.clock.move(seconds=4)
        return self.app.review_step(lambda request: self.asked.append(request) or {'status': answer})

    def rows(self, sql, *args):
        with self.store.connect() as db:
            return db.execute(sql, args).fetchall()

    def runs(self):
        return self.rows('SELECT * FROM review_runs ORDER BY started_at')

    def review(self, todos=0):
        """The running review reads its batch, saves this many to-dos and ends: the mails it read."""
        run = self.runs()[-1]['run_id']
        claim = self.store.begin_analysis(['work'], 120, a.REVIEW_SESSION_PREFIX + run, run)
        for n in range(todos):
            self.store.suggest(f'{run}-{n}', f'Reply {n}', 'Asked.', [claim['events'][0]['id']])
        self.store.finish_analysis(claim['analysis_id'], '', a.REVIEW_SESSION_PREFIX + run, run)
        self.assertEqual(self.step('ok'), 'ok')
        return {self.rows('SELECT source_id FROM events WHERE id=?', e['id'])[0][0] for e in claim['events']}

    def first_week(self, todos=0, count=2):
        self.week(max(count, todos))
        self.assertEqual(self.step(), 'admitted')
        self.review(todos)

    def dig(self):
        with self.store.connect() as db:
            return self.app.first_dig(db)

    def mark(self):
        with self.store.connect() as db:
            return look_back.kept(db)

    def test_a_week_with_nothing_goes_on_with_the_month_at_once(self):
        self.first_week()
        live = self.app.review_live()['first_dig']  # the page keeps the first look, now over the month
        self.assertEqual((live['days'], live['month']), (30, 'ahead'))
        self.assertIsNone(self.app.first_look_done())
        self.assertEqual(self.step(), 'admitted')  # read, chosen and its review started in one round
        self.assertNotIn('offer', self.mailbox.reads)
        self.assertEqual(self.app.review_live()['first_dig']['month'], 'on')
        self.assertEqual(self.runs()[-1]['promising'], 1)
        self.assertEqual(self.review(), {'ask', 'bill'})
        self.assertEqual(self.dig(), {'done': 'covered'})
        done = self.app.first_look_done()
        self.assertEqual((done['kinds'], done['todos'], done['month']), ({'email': 2}, 0, True))
        self.assertEqual({r[0] for r in self.rows('SELECT source_id FROM events WHERE history=1')}, {'answered', 'answer'})
        lists = len(self.mailbox.lists)
        self.clock.move(hours=25)
        self.assertIsNone(self.step())  # once, and no mail twice
        self.assertEqual((len(self.runs()), len(self.mailbox.lists)), (2, lists))

    def test_two_to_dos_still_look_back_and_five_do_not(self):
        self.first_week(todos=2)
        self.assertEqual(self.step(), 'admitted')
        self.assertEqual(self.review(todos=1), {'ask', 'bill'})
        self.assertEqual(self.dig(), {'done': 'cards'})

    def test_five_to_dos_need_no_look_back(self):
        self.first_week(todos=5)
        self.assertEqual(self.dig(), {'done': 'cards'})
        self.assertIsNone(self.step())
        self.assertEqual((self.mailbox.lists, self.mark()), ([], None))

    def test_a_month_with_nothing_ends_the_first_look_without_another_review(self):
        self.start(Mailbox())
        self.first_week()
        self.assertIsNone(self.step())
        self.assertEqual((self.dig(), len(self.runs())), ({'done': 'covered'}, 1))
        self.assertTrue(self.app.first_look_done()['month'])

    def test_a_week_without_any_mail_looks_back_too(self):
        self.week(0)
        with self.store.connect() as db:
            db.execute("UPDATE checkpoints SET last_success=? WHERE account_id='work'", (NOW.isoformat(),))
            self.assertEqual(self.app.first_look(db, wait=False)['why'], 'mail')  # not "nothing came in" yet
        self.assertEqual(self.step(), 'admitted')
        self.assertEqual(self.review(), {'ask', 'bill'})
        self.assertEqual(self.dig(), {'done': 'covered'})

    def test_a_429_stops_the_reading_and_the_slow_way_comes_once_after(self):
        self.start(Mailbox(*MONTH, slow_down=2))
        self.first_week()
        self.assertIsNone(self.step())  # nothing to choose from in what came in
        self.assertEqual(len(self.mailbox.reads), 2)  # not one read more
        self.assertGreater(self.app.history_rested, time.monotonic())
        self.assertEqual((self.dig(), self.mark()['again']), ({'done': 'covered'}, True))
        self.assertNotIn('month', self.app.first_look_done())  # it didn't look through the month
        self.assertIsNone(self.step())
        self.app.history_rested = 0
        with self.store.connect() as db:  # the ordinary history came by
            self.assertTrue(self.app.history_month(self.app.look_back_boxes(db), NOW))
        self.clock.move(hours=24)
        self.step()
        self.assertEqual(self.review(), {'ask', 'bill'})
        self.assertTrue(self.app.first_look_done()['month'])
        self.assertNotIn('again', self.mark())

    def test_a_restart_halfway_goes_on_and_reads_nothing_twice(self):
        self.first_week()
        read = self.mailbox.get

        def dies(resource, params=None):
            if len(self.mailbox.reads) == 2:
                raise KeyboardInterrupt
            return read(resource, params)
        with mock.patch.object(app_history, 'MAIL_PAGE', 2), mock.patch.object(self.mailbox, 'get', dies), self.assertRaises(KeyboardInterrupt):
            self.step()
        before = set(self.mailbox.reads)
        self.assertIsNone(self.mark())
        self.start(Mailbox(*MONTH))
        self.assertEqual(self.app.review_live()['first_dig']['month'], 'ahead')
        self.assertEqual(self.step(), 'admitted')
        self.assertEqual(before & set(self.mailbox.reads), set())
        self.start(self.mailbox)  # and once more, with its review running
        self.assertEqual(self.review(), {'ask', 'bill'})
        self.assertEqual(self.dig(), {'done': 'covered'})

    def test_it_stops_at_its_number_of_messages_and_at_its_time(self):
        self.start(Mailbox(*(raw(f'm{n}', 8 + n / 10) for n in range(60))))
        with self.store.connect() as db:
            boxes = self.app.look_back_boxes(db)
        with mock.patch.object(app_history, 'MONTH_MAIL', 40):
            self.assertFalse(self.app.history_month(boxes, NOW))
        self.assertEqual(self.mailbox.reads, [f'm{n}' for n in range(40)])  # the newest
        self.mailbox.delay = 0.01
        with mock.patch.object(app_history, 'MONTH_SECONDS', 0.08):
            self.assertFalse(self.app.history_month(boxes, NOW))
        self.assertLess(len(self.mailbox.reads), 60)

    def test_history_turned_off_reads_no_month(self):
        self.app.config['history_days'] = 0
        self.first_week()
        self.assertEqual(self.dig(), {'done': 'covered'})
        self.step()
        self.assertEqual(self.mailbox.lists, [])

    def test_who_signed_up_this_week_gets_it_once_and_who_did_before_never(self):
        for days, reads in ((8, False), (3, True)):
            with self.subTest(days=days):
                with self.store.connect() as db:
                    db.execute("INSERT OR REPLACE INTO milestones(name,at,detail) VALUES('first_dig_done',?,'covered')", ((NOW - dt.timedelta(days=days)).isoformat(),))
                self.step()
                self.assertEqual((bool(self.mailbox.reads), self.mark() is not None), (reads, reads))
        count = len(self.mailbox.lists)
        self.step()
        self.assertEqual(len(self.mailbox.lists), count)

    def test_outlook(self):
        self.account.update(service='outlook', transport='broker')
        filters, reads = [], []

        def graph(config, credential, account, method, params=None, *more, **named):
            self.assertEqual(method, 'messages.list')
            filters.append(params['$filter'])
            return {'value': [{'id': m['id'], 'conversationId': m['threadId']} for m in MONTH[:4]]}

        def message(config, credential, account, key, *more, **named):
            reads.append(key)
            return next(m for m in MONTH if m['id'] == key)
        with mock.patch.object(ms_graph, 'call', graph), mock.patch.object(ms_graph, 'gmail_message', message), \
                mock.patch.object(Gmail, 'profile', return_value={}):
            self.app.HISTORY_SOURCES = {'mail': (Gmail, message_event)}
            self.first_week()
            self.assertEqual(self.step(), 'admitted')
        self.assertEqual((len(filters), len(reads)), (1, 4))
        self.assertRegex(filters[0], r'^receivedDateTime ge 2026-11-28T\S+ and receivedDateTime lt 2026-12-21T\S+$')
        self.assertEqual(self.review(), {'ask', 'bill'})


if __name__ == '__main__':
    unittest.main()
