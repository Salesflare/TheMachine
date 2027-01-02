"""Browser history from The Machine's browser extension (machine/sources/browser_history.py): the Machine checks every
address again with the extension's own rules and cases; a browser pairs with a one-time code from the owner's
dashboard and its token is kept hashed; a batch is sealed, bounded and comes in as reviewed context, one event for one
visit whichever browser sent it; removals and Disconnect reach the Machine; browsing never reaches a Fleet, the
Shared Graph or a connected AI."""
import datetime as dt
import email.message
import io
import json
from pathlib import Path
import re
import tempfile
import types
import time
import unittest
import unittest.mock

import machine.main as machine_main
from machine.owner_error import OwnerError
from machine.sources import browser_history as bh
from machine.web.handler import make_handler
import retention

ROOT = Path(__file__).resolve().parent.parent
CASES = json.loads((ROOT / 'extension/tests/sanitize-cases.json').read_text())
ACCOUNT = {'id': 'browser', 'service': 'browser', 'transport': 'extension', 'boundary': 'personal:browser'}
CONFIG = {'accounts': [ACCOUNT]}
AT_MS = 1_796_040_000_000  # 2026-11-30T11:20:00Z


OP_IDS = iter(range(1, 10 ** 9))


def visit(url='https://www.example.com/articles/42', title='Forty-two', at=AT_MS, **extra):
    return {'id': f'o{next(OP_IDS)}', 'op': 'visit', 'url': url, 'title': title, 'at_ms': at, 'transition': 'link', 'synced': False, **extra}


def removal(url='https://www.example.com/articles/42', at=AT_MS + 60_000):
    return {'id': f'o{next(OP_IDS)}', 'op': 'remove', 'url': url, 'at_ms': at}


def clear(at=AT_MS + 60_000):
    return {'id': f'o{next(OP_IDS)}', 'op': 'clear', 'at_ms': at}


def batch(*ops, **extra):
    return json.dumps({'ops': list(ops), **extra}).encode()


class Rules(unittest.TestCase):
    def test_every_shared_case_gives_what_the_extension_gives(self):
        options = CASES['options']
        for case in CASES['cases']:
            with self.subTest(url=case['url']):
                got = bh.clean(case['url'], options['exclusions'], options['machineHosts'])
                if 'drop' in case:
                    self.assertEqual(got, {'drop': case['drop']})
                else:
                    self.assertEqual((got.get('url'), got.get('search')), (case['clean'], case['search']))

    def test_a_visits_deletion_key_is_the_extensions(self):
        for case in CASES['deletion_keys']:
            with self.subTest(url=case['url']):
                self.assertEqual(bh.clean(case['url'], rules=1)['url'], case['rules_1'])
                self.assertEqual(bh.original_key(case['url'], bh.clean(case['url'])), case['sha256'])

    def test_cleaning_is_idempotent_so_a_removals_key_is_the_visits(self):
        options = CASES['options']
        for case in CASES['cases']:
            if 'drop' in case:
                continue
            with self.subTest(url=case['url']):
                once = bh.clean(case['url'], options['exclusions'], options['machineHosts'])
                twice = bh.clean(once['url'], options['exclusions'], options['machineHosts'])
                self.assertEqual((twice['url'], twice['search']), (once['url'], once['search']))
                self.assertEqual(bh.url_key(twice['url']), bh.url_key(once['url']))

    def test_every_shared_title_gives_what_the_extension_gives(self):
        options = CASES['options']
        for case in CASES['titles']:
            with self.subTest(title=case['title'][:40]):
                self.assertEqual(bh.title_of(case['title'], bh.clean(case['url'], options['exclusions'], options['machineHosts'])), case['out'])

    def test_the_lists_are_the_extensions_own(self):
        source = (ROOT / 'extension/sanitize.js').read_text()
        for name in ('SENSITIVE_DOMAINS', 'SIGNIN_LABELS', 'SENSITIVE_PATHS', 'TOKEN_PARAMS', 'PRIVATE_SUFFIXES', 'ORIGIN_ROUTES'):
            with self.subTest(name):
                listed = re.search(rf'const {name} = \[(.*?)\];', source, re.S).group(1)
                self.assertEqual(tuple(re.findall(r"'([^']*)'", listed)), getattr(bh, name))


class Machine(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite3', protect=True)
        self.limits = bh.Limits(bh.REQUESTS_PER_MINUTE, bh.PER_HOUR)
        self.device, self.token = self.paired('Chrome on Linux')

    def paired(self, label):
        code = bh.new_code(self.store, 'browser')
        device, token, account, _ = bh.pair(self.store, CONFIG, code, label)
        self.assertEqual(account, 'browser')
        return device, token

    now_ms = AT_MS + 60_000  # the clock a batch comes in by

    def send(self, body, token=None, config=CONFIG):
        token = self.token if token is None else token
        device = bh.admit(self.store, config, token, self.limits, bh.Limits(5, 1))
        return bh.accept(self.store, config, token, body, device, self.limits, clock=lambda: self.now_ms / 1000)

    def refused(self, body, token=None, config=CONFIG):
        with self.assertRaises(bh.Refused) as caught:
            self.send(body, token, config)
        return caught.exception.status, caught.exception.reason

    def events(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT source_id,kind,occurred_at,title,body,metadata,deleted,analyzed_version,version '
                                                'FROM events WHERE account_id=? ORDER BY occurred_at,id', ('browser',))]

    def sync(self):
        return bh.sync(self.store, CONFIG, ACCOUNT)

    def test_site_exclusion_removes_old_subdomains_and_searches_beyond_the_recent_list(self):
        old = visit('https://shop.example.com/catalog', 'Old catalog', at=AT_MS - 70_000)
        search = visit('https://www.google.com/search?q=porcelain', at=AT_MS - 69_000)
        escaped = visit('https://notexample.com/catalog', 'Unrelated catalog', at=AT_MS - 68_000)
        recent = [visit(f'https://example.net/{i}', f'Recent page {i}', at=AT_MS + i * 1000) for i in range(55)]
        self.send(batch(old, search, escaped, *recent))
        self.sync()
        self.assertTrue(all(not e['deleted'] for e in self.events()))

        queued = visit('https://www.example.com/waiting', 'Waiting catalog')
        self.send(batch(queued))
        ops = [{'id': 'site1', 'op': 'remove_site', 'key': bh.url_key('example.com'), 'at_ms': self.now_ms},
               {'id': 'site2', 'op': 'remove_site', 'key': bh.url_key('google.com'), 'at_ms': self.now_ms}]
        result = self.send(batch(*ops))
        self.assertEqual(result['removed'], ['site1', 'site2'])
        self.assertIs(result['site_removals'], True)
        with self.store.connect() as db:
            rows = [dict(r) for r in db.execute('SELECT * FROM events WHERE account_id=? ORDER BY id', ('browser',))]
            for row in rows:
                row['metadata'] = json.loads(row['metadata'])
            self.assertEqual([r['title'] for r in rows if not bh.not_removed(db, r)], ['Old catalog', 'porcelain'])
        with unittest.mock.patch.object(bh, 'FORGET_ROWS', 10):
            for _ in range(20):
                if not self.sync()['more']:
                    break
            else:
                self.fail('the site purge did not finish')
        self.assertEqual({e['title'] for e in self.events() if not e['deleted']},
                         {'Unrelated catalog', *(f'Recent page {i}' for i in range(55))})
        self.send(batch(old, search, queued, *ops, visit('https://example.com/new', 'Later visit', at=self.now_ms + 1000)))
        self.sync()
        self.assertEqual({e['title'] for e in self.events() if not e['deleted']} -
                         {'Unrelated catalog', *(f'Recent page {i}' for i in range(55))}, {'Later visit'})

    def test_a_code_pairs_once_within_its_time_and_only_the_tokens_hash_is_kept(self):
        self.assertRegex(self.token, r'\Atmbr1_[A-Za-z0-9_-]{43}\Z')
        self.assertRegex(self.device, bh.DEVICE_ID)
        code = bh.new_code(self.store, 'browser')
        self.assertRegex(code, r'\A[A-HJ-NP-Z2-9]{4}-[A-HJ-NP-Z2-9]{4}\Z')
        bh.pair(self.store, CONFIG, code.lower(), 'Edge')
        with self.assertRaises(bh.Refused) as caught:
            bh.pair(self.store, CONFIG, code, 'Edge')  # single use
        self.assertEqual(caught.exception.status, 401)
        stale = bh.new_code(self.store, 'browser')
        with self.store.connect() as db:
            db.execute("UPDATE browser_devices SET code_until='2000-01-01T00:00:00+00:00' WHERE paired_at IS NULL")
        with self.assertRaises(bh.Refused):
            bh.pair(self.store, CONFIG, stale, 'Edge')
        with self.store.connect() as db:
            rows = [dict(r) for r in db.execute('SELECT * FROM browser_devices')]
        self.assertNotIn(self.token, json.dumps(rows))
        self.assertIn(bh.token_hash(self.token), {r['token_hash'] for r in rows})

    def test_two_browsers_with_one_code_at_once_pair_one(self):
        import threading
        code = bh.new_code(self.store, 'browser')
        start, got = threading.Barrier(6), []
        def take():
            start.wait()
            try:
                got.append(bh.pair(self.store, CONFIG, code, 'Edge'))
            except bh.Refused as e:
                got.append(e.status)
        runs = [threading.Thread(target=take) for _ in range(6)]
        for run in runs:
            run.start()
        for run in runs:
            run.join()
        self.assertEqual(sorted(g if isinstance(g, int) else 0 for g in got), [0, 401, 401, 401, 401, 401])
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM browser_devices WHERE label='Edge' AND paired_at IS NOT NULL").fetchone()[0], 1)

    def test_a_batch_is_sealed_and_comes_in_as_reviewed_context(self):
        self.assertEqual(self.send(batch(visit(), visit('https://www.google.com/search?q=hiking+boots&ei=x', title='hiking boots - Google'),
                                         visit('https://accounts.google.com/signin'))), {'accepted': 2, 'left_out': 1, 'removed': [], 'others': False,
                                                                                        'site_removals': True})
        with self.store.connect() as db:
            raw = ' '.join(r[0] for r in db.execute('SELECT payload FROM browser_inbox'))
        self.assertNotIn('example.com', raw)
        self.assertNotIn('Forty-two', raw)
        self.sync()
        events = self.events()
        self.assertEqual([(e['kind'], e['title']) for e in events], [('browser.visit', 'Forty-two'), ('browser.search', 'hiking boots')])
        self.assertTrue(all(e['analyzed_version'] >= e['version'] for e in events))  # never a review
        for e in events:
            self.assertNotIn('example', e['source_id'])
            self.assertNotIn('google', e['source_id'])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM browser_inbox').fetchone()[0], 0)
            self.assertNotIn('example.com', json.dumps(self.store.checkpoint('browser')))

    def test_one_synced_visit_from_two_browsers_is_one_event(self):
        _, other = self.paired('Edge on Windows')
        self.send(batch(visit(synced=True)))
        self.send(batch(visit(synced=True)), token=other)
        self.sync()
        self.assertEqual(len(self.events()), 1)

    def test_removals_and_a_cleared_history_reach_the_machine(self):
        self.send(batch(visit(), visit(at=AT_MS + 5000), visit('https://www.example.org/b', at=AT_MS + 9000)))
        self.sync()
        self.send(batch(removal('https://www.example.com/articles/42?utm_source=x')))
        self.sync()
        self.assertEqual([e['deleted'] for e in self.events()], [1, 1, 0])
        self.send(batch(clear()))
        self.sync()
        self.assertEqual([e['deleted'] for e in self.events()], [1, 1, 1])

    def test_every_answer_says_whether_another_browser_may_still_have_shared_history_stored(self):
        self.assertIs(self.send(batch())['others'], False)
        device, other = self.paired('Edge on Windows')
        self.assertIs(self.send(batch())['others'], True)  # paired
        self.send(batch(visit()), token=other)
        self.sync()
        bh.revoke(self.store, device, 'disconnected_in_browser')
        self.assertIs(self.send(batch())['others'], True)  # ended, its history still stored
        bh.forget_all(self.store, 'browser', AT_MS + 10 ** 7)
        while self.sync()['more']:
            pass
        self.assertIs(self.send(batch())['others'], False)

    def test_a_removal_by_its_key_alone_reaches_the_machine_and_is_named_taken(self):
        self.send(batch(visit(), visit('https://www.example.org/b', at=AT_MS + 9000)))
        self.sync()
        key = bh.url_key(bh.clean(visit()['url'])['url'])
        got = self.send(batch({'id': 'k1', 'op': 'remove', 'key': key, 'at_ms': AT_MS + 1}, {'id': 'k2', 'op': 'remove', 'key': 'nothex', 'at_ms': AT_MS},
                              {'id': 'c0', 'op': 'clear', 'at_ms': AT_MS - 10 ** 6}))
        # a bad key is left out, and not named; the clear's time is before visits taken already (a clock set back): partial
        self.assertEqual(got, {'accepted': 2, 'left_out': 1, 'removed': ['k1', 'c0'], 'partial': ['c0'], 'others': False, 'site_removals': True})
        self.sync()
        self.assertEqual([e['deleted'] for e in self.events()], [1, 0])

    def test_the_extensions_contract_a_remove_then_disconnect_gets_the_answers_it_waits_for(self):
        # extension/tests/sync.test.js plays these answers: without `removed` its removals and the ending never leave
        contract = json.loads((ROOT / 'extension/tests/history-contract.json').read_text())
        for exchange in contract['exchanges']:
            with self.subTest(send=exchange['send']):
                self.assertEqual(self.send(json.dumps(exchange['send']).encode()), exchange['answer'])
        self.assertEqual(self.refused(batch(visit())), (401, 'unknown_browser'))  # the ending landed

    def test_delete_shared_history_on_the_machine_forgets_it_all_and_a_backfill_never_brings_it_back(self):
        # what a person deleted in Chrome while sharing was off: the extension never saw it, so the Machine's card deletes
        self.send(batch(visit(), visit('https://www.example.org/b', at=AT_MS + 9000)))
        self.sync()
        self.send(batch(visit('https://www.example.org/c', at=AT_MS + 9500)))  # sent, not read yet
        bh.forget_all(self.store, 'browser', AT_MS + 10_000)
        self.sync()
        self.assertEqual([e['deleted'] for e in self.events()], [1, 1])
        self.assertTrue(all(e['title'] == '' for e in self.events()))
        self.send(batch(visit(), visit('https://www.example.org/later', at=AT_MS + 10_001)))  # a backfill, and a visit just after
        self.sync()
        self.assertEqual([(e['deleted'], bool(e['title'])) for e in self.events()], [(1, False), (1, False), (0, True)])

    def test_delete_shared_history_holds_for_visits_stamped_ahead_and_times_never_move(self):
        # the review's case: a clock 09:55, the delete 10:00, a backfill 10:20; a visit's own time is kept as sent
        minute, base = 60_000, AT_MS  # base: 09:55
        self.now_ms = base
        self.send(batch(visit('https://www.example.org/soon', at=base + 55 * minute),  # 10:50: within the skew
                        visit('https://www.example.org/far', at=base + 80 * minute)))  # 11:15: too far ahead, left out
        self.sync()
        self.assertEqual([e['occurred_at'] for e in self.events()], [bh._iso(base + 55 * minute)])
        self.now_ms = base + 5 * minute
        bh.forget_all(self.store, 'browser', self.now_ms)  # 10:00
        self.sync()
        self.now_ms = base + 25 * minute  # 10:20: a backfill sends both again, and a visit made right after the delete
        self.send(batch(visit('https://www.example.org/soon', at=base + 55 * minute),
                        visit('https://www.example.org/far', at=base + 80 * minute),
                        visit('https://www.example.org/after', at=base + 5 * minute + 1000)))
        self.sync()
        kept = {e['source_id'].split(':')[0]: (e['deleted'], e['occurred_at']) for e in self.events()}
        self.assertEqual(kept[bh.url_key('https://www.example.org/soon')], (1, bh._iso(base + 55 * minute)))  # stays deleted
        self.assertEqual(kept[bh.url_key('https://www.example.org/far')], (0, bh._iso(base + 80 * minute)))  # its own time
        self.assertEqual(kept[bh.url_key('https://www.example.org/after')], (0, bh._iso(base + 5 * minute + 1000)))

    def test_a_search_after_delete_shared_history_comes_in_though_its_ten_minutes_began_before(self):
        search = 'https://www.google.com/search?q=lamps'
        self.send(batch(visit(search, title='lamps - Google Search', at=AT_MS)))
        self.sync()
        bh.forget_all(self.store, 'browser', AT_MS + 30_000)
        self.sync()
        self.send(batch(visit(search, title='lamps - Google Search', at=AT_MS),  # the same search again: stays out
                        visit(search, title='lamps - Google Search', at=AT_MS + 40_000)))  # searched again after
        self.sync()
        self.assertEqual([(e['deleted'], e['title']) for e in self.events()], [(0, 'lamps')])

    def test_delete_shared_history_tombstones_each_search_its_ten_minutes_stood_for(self):
        self.lamps_deleted_and_replayed()

    def synced(self):
        while self.sync()['more']:
            pass
        return self.owners_app().search_browsing('report')

    KEYED = 'https://files.example/get/Zx3-Qp9_Lm2Kd7-Rt4_Vb8w/report.pdf'  # the shared fixture's: /get under the rules now

    def test_an_upgrade_drops_what_a_machine_from_before_collected_and_the_backfill_refills_it(self):
        # a v22 Machine (origin/main's collector: key rules 1, browser_devices, browser_inbox and browser_forgotten only)
        # took a fast Chrome's file page stamped ahead (moved to its clock), another page, then the clear, and drained
        # them together: the file page's address and a '*' tombstone kept. Upgraded with its clock put back a day: none
        # of it is read again, the purge deletes it, no removal or browser from before stays, and after pairing again
        # another browser's backfill at the page's own time comes in, by the rules now
        minute = 60_000
        old_at = lambda value, clock, visit=False: min(value, int(clock() * 1000) + bh.AHEAD_MS)  # the old clamp
        self.now_ms = AT_MS
        with unittest.mock.patch.object(bh, '_at', old_at), unittest.mock.patch.object(bh, 'RULES', 1):
            self.send(batch(visit(self.KEYED, title='Quarterly report', at=AT_MS + 80 * minute),
                            visit('https://shop.example/report', title='Shop report', at=AT_MS - minute), clear(at=AT_MS - 2 * minute)))
            while self.sync()['more']:
                pass
        self.assertEqual([r['title'] for r in self.owners_app().search_browsing('report')], ['Shop report'])  # the clear took the file page
        with self.store.connect() as db:  # its schema as v22 had it
            for table in ('browser_seen', 'browser_hidden', 'browser_retired', 'browser_generation', 'browser_rules', 'browser_dkey', 'browser_reach', 'browser_removals',
                          'browser_ahead'):
                db.execute(f'DROP TABLE {table}')
            self.assertEqual({r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name LIKE 'browser%'")},
                             {'browser_devices', 'browser_inbox', 'browser_forgotten'})
            self.assertIn('*', {r[0] for r in db.execute('SELECT key FROM browser_forgotten')})
        back = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=1)).isoformat()
        with self.store.connect() as db, unittest.mock.patch.object(bh, 'now', lambda: back):
            bh.ensure(db)  # its first start
        self.assertEqual(self.owners_app().search_browsing('report'), [])  # at once, before any purge
        self.assertEqual(self.refused(batch(visit())), (401, 'unknown_browser'))  # the browser from before pairs again
        self.synced()
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM events WHERE account_id='browser' AND (deleted=0 OR title<>'')").fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT count(*) FROM browser_forgotten').fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT rules FROM browser_rules').fetchone()[0], bh.RULES)
        with self.store.connect() as db:
            bh.ensure(db)  # every start after: nothing dropped again
        token = self.paired('Edge on Windows')[1]
        self.now_ms = AT_MS + 30 * minute
        self.send(batch(visit(self.KEYED, title='Quarterly report', at=AT_MS + 80 * minute),
                        visit('https://shop.example/report', title='Shop report', at=AT_MS - minute)), token=token)
        self.assertEqual(sorted(r['title'] for r in self.synced()), ['Quarterly report', 'Shop report'])

    def test_new_key_rules_drop_what_was_kept_and_the_backfill_refills_it(self):
        # kept under key rules 1 (the file page by its long address, another page, a removal by its key, a visit still
        # queued); the rules go to 2 (refill, as every later change of url_keys.RULES does): none of it is read again,
        # the purge deletes it, the removal stays, the browser pairs again, and its backfill refills it by the rules now, once
        with self.store.connect() as db:
            db.execute('UPDATE browser_rules SET rules=1')
        with unittest.mock.patch.object(bh, 'RULES', 1):
            self.send(batch(visit(self.KEYED, title='Quarterly report', at=AT_MS), visit('https://shop.example/report', title='Shop report', at=AT_MS + 1000),
                            removal('https://shop.example/gone', at=AT_MS + 2000)))
            self.synced()
            self.send(batch(visit('https://shop.example/later', title='Later report', at=AT_MS + 3000)))  # still queued
            with self.store.connect() as db:
                bh.ensure(db)  # the same rules: nothing dropped
            self.assertEqual(sorted(r['title'] for r in self.owners_app().search_browsing('report')), ['Quarterly report', 'Shop report'])
        with self.store.connect() as db:
            bh.ensure(db)  # its first start with the rules now
        self.assertEqual(self.owners_app().search_browsing('report'), [])  # at once, before any purge
        self.assertEqual(self.refused(batch(visit())), (401, 'unknown_browser'))
        self.synced()
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM events WHERE account_id='browser' AND (deleted=0 OR title<>'')").fetchone()[0], 0)
            for table in ('browser_inbox', 'browser_dkey'):
                self.assertEqual(db.execute(f'SELECT count(*) FROM {table}').fetchone()[0], 0, table)
            self.assertEqual([r[0] for r in db.execute('SELECT key FROM browser_forgotten')], [bh.url_key('https://shop.example/gone')])  # kept
            self.assertEqual(db.execute('SELECT rules FROM browser_rules').fetchone()[0], bh.RULES)
        token = self.paired('Edge on Windows')[1]
        self.send(batch(visit(self.KEYED, title='Quarterly report', at=AT_MS), visit('https://shop.example/report', title='Shop report', at=AT_MS + 1000),
                        visit('https://shop.example/later', title='Later report', at=AT_MS + 3000)), token=token)
        self.assertEqual(sorted(r['title'] for r in self.synced()), ['Later report', 'Quarterly report', 'Shop report'])
        self.assertIn(bh.url_key('https://files.example/get'), {e['source_id'].split(':')[0] for e in self.events() if not e['deleted']})
        with self.store.connect() as db:
            bh.ensure(db)  # every start after: nothing dropped again
        self.assertEqual(len(self.owners_app().search_browsing('report')), 3)
        self.send(batch(visit('https://shop.example/next', title='Next report', at=AT_MS + 4000)), token=token)  # still paired
        self.assertEqual(len(self.synced()), 4)

    def test_what_delete_shared_history_took_stays_out_after_new_key_rules_and_a_backfill(self):
        # the review's case: under key rules 1 the file page (its own address then, /get now) and a search are shared,
        # Delete shared history takes them, then a page is shared after it; the rules go to 2 (refill), the browser
        # pairs again and its backfill sends all three: the deleted two stay out, by their deletion keys, the later one comes in
        search = 'https://www.google.com/search?q=lamps'
        with self.store.connect() as db:
            db.execute('UPDATE browser_rules SET rules=1')
        with unittest.mock.patch.object(bh, 'RULES', 1):
            self.send(batch(visit(self.KEYED, title='Quarterly report', at=AT_MS), visit(search, title='lamps - Google Search', at=AT_MS + 1000)))
            self.synced()
            bh.forget_all(self.store, 'browser', AT_MS + 60_000)
            self.synced()
            self.send(batch(visit('https://shop.example/report', title='Shop report', at=AT_MS + 120_000)))
            self.synced()
            self.assertEqual([r['title'] for r in self.owners_app().search_browsing('report')], ['Shop report'])
        with self.store.connect() as db:
            bh.ensure(db)  # the rules now
        self.synced()
        token = self.paired('Edge on Windows')[1]
        self.send(batch(visit(self.KEYED, title='Quarterly report', at=AT_MS), visit(search, title='lamps - Google Search', at=AT_MS + 1000),
                        visit('https://shop.example/report', title='Shop report', at=AT_MS + 120_000)), token=token)
        self.assertEqual([r['title'] for r in self.synced()], ['Shop report'])
        self.assertEqual(self.owners_app().search_browsing('lamps'), [])
        self.assertEqual([e['title'] for e in self.events() if not e['deleted']], ['Shop report'])

    def test_delete_shared_history_after_new_key_rules_keeps_out_what_the_refill_retired(self):
        # the review's case: under key rules 1 the file page (its own address then, /get now) and a search are stored,
        # another page still queued; the rules go to 2 (refill) and Delete shared history comes before the purge ran,
        # or after it; the browser pairs again and its backfill sends all of them, and a page made after the delete:
        # only that one comes in, by the retired visits' deletion keys (browser_retired)
        search = 'https://www.google.com/search?q=lamps'
        for when in ('before the purge', 'after it'):
            with self.subTest(when):
                self.setUp()
                with self.store.connect() as db:
                    db.execute('UPDATE browser_rules SET rules=1')
                with unittest.mock.patch.object(bh, 'RULES', 1):
                    self.send(batch(visit(self.KEYED, title='Quarterly report', at=AT_MS), visit(search, title='lamps - Google Search', at=AT_MS + 1000)))
                    self.synced()
                    self.send(batch(visit('https://shop.example/queued', title='Queued report', at=AT_MS + 2000)))
                with self.store.connect() as db:
                    bh.ensure(db)  # the rules now
                if when == 'after it':
                    self.synced()
                    self.assertEqual([e for e in self.events() if not e['deleted']], [])
                bh.forget_all(self.store, 'browser', AT_MS + 60_000)
                self.synced()
                token = self.paired('Edge on Windows')[1]
                self.send(batch(visit(self.KEYED, title='Quarterly report', at=AT_MS), visit(search, title='lamps - Google Search', at=AT_MS + 1000),
                                visit('https://shop.example/queued', title='Queued report', at=AT_MS + 2000),
                                visit('https://shop.example/report', title='Shop report', at=AT_MS + 120_000)), token=token)
                self.assertEqual([r['title'] for r in self.synced()], ['Shop report'], when)
                self.assertEqual(self.owners_app().search_browsing('lamps'), [], when)
                self.assertEqual([e['title'] for e in self.events() if not e['deleted']], ['Shop report'], when)

    def test_retired_visits_are_kept_only_as_long_as_a_backfill_may_send_them(self):
        with self.store.connect() as db:
            db.execute('UPDATE browser_rules SET rules=1')
        with unittest.mock.patch.object(bh, 'RULES', 1):
            self.send(batch(visit(self.KEYED, title='Quarterly report', at=AT_MS)))
            self.synced()
        with self.store.connect() as db:
            bh.ensure(db)
            self.assertEqual([r[0] for r in db.execute('SELECT dkey FROM browser_retired')], [bh.url_key(self.KEYED)])
        late = AT_MS + bh.RETIRED_DAYS * 86_400_000 + bh.AHEAD_MS + 1
        bh.forget_all(self.store, 'browser', late - 2)  # still within: kept
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM browser_retired').fetchone()[0], 1)
        bh.forget_all(self.store, 'browser', late)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM browser_retired').fetchone()[0], 0)

    def test_a_backfill_in_the_same_drain_as_a_refills_purge_stands(self):
        # the review's case: after new key rules the same browser pairs again and uploads its visits unchanged before
        # the purge has run; one drain reads both: the purge first, on its own, then the visits, each shown again
        with self.store.connect() as db:
            db.execute('UPDATE browser_rules SET rules=1')
        with unittest.mock.patch.object(bh, 'RULES', 1):
            self.send(batch(visit('https://shop.example/report', title='Shop report', at=AT_MS),
                            visit('https://www.google.com/search?q=lamps', title='lamps - Google Search', at=AT_MS + 1000)))
            self.synced()
        with self.store.connect() as db:
            bh.ensure(db)
        token = self.paired('Chrome on Linux')[1]
        self.send(batch(visit('https://shop.example/report', title='Shop report', at=AT_MS),
                        visit('https://www.google.com/search?q=lamps', title='lamps - Google Search', at=AT_MS + 1000)), token=token)
        self.assertEqual([r['title'] for r in self.synced()], ['Shop report'])
        self.assertEqual([r['title'] for r in self.owners_app().search_browsing('lamps')], ['lamps'])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM browser_hidden').fetchone()[0], 0)

    def test_a_clear_read_before_delete_shared_history_never_brings_a_search_back(self):
        # the review's case: a clear queued alone (no visit waiting) straddles a stored search's ten minutes, so its read
        # moves that event to its search left; Delete shared history commits between that read and its write: the read
        # is void (browser_generation) and read again, and the search stays hidden until its purge deletes it
        search = 'https://www.google.com/search?q=lamps'
        self.now_ms = AT_MS + 400_000
        self.send(batch(*[visit(search, title='lamps - Google Search', at=AT_MS + s * 1000) for s in (60, 200, 300)]))
        self.synced()
        self.send(batch(clear(at=AT_MS + 120_000)))  # the event (at 300 s) moves to 200 s: a new version
        commit, pressed = self.store.commit_page, []

        def racing(*args, **kwargs):  # after the read, before its write
            if not pressed:
                pressed.append(True)
                bh.forget_all(self.store, 'browser', AT_MS + 500_000)
            return commit(*args, **kwargs)
        with unittest.mock.patch.object(self.store, 'commit_page', racing):
            self.sync()
        self.assertTrue(pressed)
        self.assertEqual(self.owners_app().search_browsing('lamps'), [])
        self.synced()
        self.assertEqual(self.owners_app().search_browsing('lamps'), [])
        self.assertTrue(all(e['deleted'] for e in self.events()))

    def test_after_a_refill_a_browser_paired_again_backfills_as_far_as_any_browser_keeps_history(self):
        self.assertIsNone(bh.backfill_days(self.store, 'browser'))
        self.send(batch(visit()))
        self.synced()
        with self.store.connect() as db:
            db.execute('UPDATE browser_rules SET rules=1')
            bh.ensure(db)
        self.assertEqual(bh.backfill_days(self.store, 'browser'), bh.RETIRED_DAYS)
        self.now_ms = AT_MS + bh.RETIRED_DAYS * 86_400_000 + bh.AHEAD_MS + 1
        self.paired('Edge on Windows')
        self.send(batch(), token=self.paired('Chrome on Linux')[1])  # a batch past the window prunes what it kept
        self.assertIsNone(bh.backfill_days(self.store, 'browser'))

    def test_a_removal_deletes_only_the_page_it_names_not_others_its_shortened_address_shares(self):
        # the review's case: first.pdf, report.pdf and /get itself are three addresses and one shortened address;
        # removing first.pdf (the extension's own deletion key) leaves report.pdf and a direct /get, and a backfill of
        # /get still comes in
        minute = 60_000
        first, report, plain = self.KEYED.replace('report.pdf', 'first.pdf'), self.KEYED, 'https://files.example/get'
        pages = [(first, 'Quarterly report first', AT_MS), (report, 'Quarterly report full', AT_MS + minute),
                 (plain, 'Quarterly report index', AT_MS + 2 * minute)]
        self.send(batch(*[visit(url, title=title, at=at, **{'del': bh.original_key(url, bh.clean(url))}) for url, title, at in pages]))
        self.synced()
        self.now_ms = AT_MS + 10 * minute
        self.send(batch({**removal(first, at=AT_MS + 5 * minute), 'del': bh.original_key(first, bh.clean(first))}))
        self.assertEqual(sorted(r['title'] for r in self.synced()), ['Quarterly report full', 'Quarterly report index'])
        self.assertEqual({e['source_id'].split(':')[0] for e in self.events() if not e['deleted']}, {bh.url_key(plain)})
        self.send(batch(visit(plain, title='Quarterly report index again', at=AT_MS + 3 * minute)))  # a backfill of /get
        self.assertIn('Quarterly report index again', [r['title'] for r in self.synced()])
        self.send(batch(visit(first, title='Quarterly report first', at=AT_MS)))  # first.pdf itself: still out
        self.assertNotIn('Quarterly report first', [r['title'] for r in self.synced()])

    def test_two_pages_that_shorten_to_one_address_in_the_same_second_stay_two_and_go_alone(self):
        # the review's case: first.pdf and report.pdf opened in one second both shorten to /get; removing first.pdf
        # leaves report.pdf
        first, report = self.KEYED.replace('report.pdf', 'first.pdf'), self.KEYED
        pages = [(first, 'Quarterly report first', AT_MS), (report, 'Quarterly report full', AT_MS + 400)]
        self.send(batch(*[visit(url, title=title, at=at, **{'del': bh.original_key(url, bh.clean(url))}) for url, title, at in pages]))
        self.assertEqual(sorted(r['title'] for r in self.synced()), ['Quarterly report first', 'Quarterly report full'])
        self.now_ms = AT_MS + 600_000
        self.send(batch({**removal(first, at=AT_MS + 300_000), 'del': bh.original_key(first, bh.clean(first))}))
        self.assertEqual([r['title'] for r in self.synced()], ['Quarterly report full'])
        self.send(batch(visit(report, title='Quarterly report full', at=AT_MS + 400)))  # sent again: still one
        self.assertEqual(len([e for e in self.events() if not e['deleted']]), 1)

    def test_a_removal_from_a_clock_set_back_still_reaches_its_page_and_its_backfill_but_not_another(self):
        # the review's case: Chrome's clock ran ahead (within the skew the Machine takes) when first.pdf and report.pdf
        # were visited, then was set back; Remove on first.pdf comes stamped before its visit. It goes, stays out when
        # sent again, and report.pdf (the same shortened address) stays
        ahead = 50 * 60_000
        first, report = self.KEYED.replace('report.pdf', 'first.pdf'), self.KEYED
        dels = {u: bh.original_key(u, bh.clean(u)) for u in (first, report)}
        self.now_ms = AT_MS + 60_000  # the Machine's clock, right all along
        self.send(batch(visit(first, title='Quarterly report first', at=AT_MS + ahead, **{'del': dels[first]}),
                        visit(report, title='Quarterly report full', at=AT_MS + ahead + 5000, **{'del': dels[report]})))
        self.synced()
        self.now_ms = AT_MS + 10 * 60_000
        self.send(batch({**removal(first, at=AT_MS + 9 * 60_000), 'del': dels[first]}))
        self.assertEqual([r['title'] for r in self.synced()], ['Quarterly report full'])
        self.send(batch(visit(first, title='Quarterly report first', at=AT_MS + ahead, **{'del': dels[first]})))  # a backfill
        self.assertEqual([r['title'] for r in self.synced()], ['Quarterly report full'])

    def test_a_removal_sent_again_after_its_answer_was_lost_never_reaches_a_later_visit(self):
        # the review's case: removed at 10:00 offline, revisited at 10:02; the batch lands but its answer is lost, and
        # the same batch (the same ids) comes again: taken as done, as far as it reached the first time
        minute = 60_000
        page = 'https://www.example.com/report'
        self.send(batch(visit(page, title='Report', at=AT_MS - 30 * minute)))
        self.synced()
        self.now_ms = AT_MS + 3 * minute
        body = batch(removal(page, at=AT_MS), visit(page, title='Report again', at=AT_MS + 2 * minute))
        first, again = self.send(body), self.send(body)
        self.assertEqual(first['removed'], again['removed'])  # acknowledged both times
        self.assertEqual([r['title'] for r in self.synced()], ['Report again'])

    def test_a_search_deleted_after_the_clock_was_set_back_stays_out_though_an_older_copy_came_last(self):
        # the review's case: a search stamped 12:48 comes in, then a late sync's 12:42 copy of it (one ten minutes'
        # event, its time now 12:42); deleted at 12:05 once the clock is right, another browser's 12:48 stays out
        minute = 60_000
        search = 'https://www.google.com/search?q=clinic+opening+hours'
        _, other = self.paired('Edge on Windows')
        self.now_ms = AT_MS
        self.send(batch(visit(search, title='', at=AT_MS + 48 * minute)))
        self.synced()
        self.send(batch(visit(search, title='', at=AT_MS + 42 * minute, synced=True)))
        self.synced()
        self.send(batch(removal(search, at=AT_MS + 5 * minute)))
        self.synced()
        self.send(batch(visit(search, title='', at=AT_MS + 48 * minute)), token=other)
        with self.store.connect() as db:  # its tombstone reaches the 12:48 the Machine took, not the event's 12:42
            self.assertEqual(db.execute('SELECT until_ms FROM browser_forgotten WHERE key=?', (bh.original_key(search, bh.clean(search)),)).fetchone()[0],
                             AT_MS + 48 * minute)
        self.assertEqual([e for e in self.events() if not e['deleted']], [])

    def test_a_clear_from_a_clock_set_back_reaches_what_was_shared_but_not_a_later_visit_nor_on_a_retry(self):
        # the review's case: /clinic shared 45 minutes ahead (within the skew taken); the clock is put right and all
        # Chrome history cleared at 12:05; its backfill stays out; the same page visited at 12:07, in this Chrome and
        # in another, stays, also when the clear is sent again
        minute = 60_000
        page = 'https://www.example.com/clinic'
        _, other = self.paired('Edge on Windows')
        self.now_ms = AT_MS
        self.send(batch(visit(page, title='Clinic report', at=AT_MS + 45 * minute)))
        self.assertEqual([r['title'] for r in self.synced()], ['Clinic report'])
        self.now_ms = AT_MS + 5 * minute
        cleared = clear(at=AT_MS + 5 * minute)
        # (partial: another browser is paired, and may still send a visit its clock stamps past the clear)
        self.assertEqual(self.send(batch(cleared)).get('partial'), [cleared['id']])
        self.assertEqual([r['title'] for r in self.synced()], [])
        self.send(batch(visit(page, title='Clinic report', at=AT_MS + 45 * minute)))  # a backfill of it
        self.assertEqual([r['title'] for r in self.synced()], [])
        self.now_ms = AT_MS + 8 * minute
        self.send(batch(visit(page, title='Clinic report', at=AT_MS + 7 * minute)))
        self.send(batch(visit(page, title='Clinic report', at=AT_MS + 7 * minute + 2000)), token=other)
        self.send(batch(cleared))  # sent again, its answer lost
        self.assertEqual([r['title'] for r in self.synced()], ['Clinic report'])  # one page in search
        self.assertEqual([e['occurred_at'] for e in self.events() if not e['deleted']],
                         [bh._iso(AT_MS + 7 * minute), bh._iso(AT_MS + 7 * minute + 2000)])

    def test_a_clear_reaching_a_fast_clocks_search_keeps_another_browsers_later_search_of_the_same_words(self):
        # the review's case: Chrome A searches stamped 12:09 (its clock fast), Chrome B the same words at 12:07, one
        # event's ten minutes; A, its clock put right, clears at 12:05: B's search stays
        minute = 60_000
        search = 'https://www.google.com/search?q=report+headache+diary'
        _, other = self.paired('Edge on Windows')
        self.now_ms = AT_MS
        self.send(batch(visit(search, title='', at=AT_MS + 9 * minute)))
        self.synced()
        self.now_ms = AT_MS + 7 * minute
        self.send(batch(visit(search, title='', at=AT_MS + 7 * minute)), token=other)
        self.synced()
        self.now_ms = AT_MS + 8 * minute
        self.send(batch(clear(at=AT_MS + 5 * minute)))
        self.assertEqual([r['title'] for r in self.synced()], ['report headache diary'])
        self.assertEqual(len([e for e in self.events() if not e['deleted']]), 1)
        with self.store.connect() as db:  # A's own search stays out: its own key, never the event's
            self.assertEqual(db.execute('SELECT until_ms FROM browser_forgotten WHERE key=?',
                                        (bh.seen_key(self.events()[0]['source_id'], AT_MS + 9 * minute),)).fetchone()[0], AT_MS + 9 * minute)

    def test_a_clear_decides_a_search_by_each_search_never_by_the_events_own_time(self):
        # the review's cases, one event's ten minutes of "report headache diary": (removed) B searches at 12:06 and
        # removes it at 12:06:30, A's fast clock sends 12:09, A clears at 12:05: both are gone, so is the event.
        # (backfill) B searches at 12:08, then a backfill brings its 12:04; A's clear at 12:05 comes in at 12:09:
        # B's 12:08 stays, the event at its time
        minute = 60_000
        search = 'https://www.google.com/search?q=report+headache+diary'
        for case in ('removed', 'backfill'):
            with self.subTest(case):
                self.setUp()
                _, b = self.paired('Edge on Windows')
                if case == 'removed':
                    self.now_ms = AT_MS + 6 * minute + 30_000
                    self.send(batch(visit(search, title='', at=AT_MS + 6 * minute)), token=b)
                    self.synced()
                    self.send(batch(removal(search, at=AT_MS + 6 * minute + 30_000)), token=b)
                    self.synced()
                    self.now_ms = AT_MS + 7 * minute
                    self.send(batch(visit(search, title='', at=AT_MS + 9 * minute)))
                    self.synced()
                    self.send(batch(clear(at=AT_MS + 5 * minute)))
                    self.assertEqual([r['title'] for r in self.synced()], [])
                else:
                    self.now_ms = AT_MS + 8 * minute
                    self.send(batch(visit(search, title='', at=AT_MS + 8 * minute)), token=b)
                    self.synced()
                    self.send(batch(visit(search, title='', at=AT_MS + 4 * minute, synced=True)), token=b)
                    self.synced()
                    self.now_ms = AT_MS + 9 * minute
                    self.send(batch(clear(at=AT_MS + 5 * minute)))
                    self.assertEqual([r['title'] for r in self.synced()], ['report headache diary'])
                    self.assertEqual([e['occurred_at'] for e in self.events() if not e['deleted']], [bh._iso(AT_MS + 8 * minute)])

    def test_a_clear_from_a_browser_paired_again_says_it_is_partial_for_what_it_sent_before(self):
        # the review's case: /clinic stamped 12:45 by a fast clock; Disconnect, the same Chrome paired again, its clock
        # put right, all history cleared at 12:05: which browser sent it can't be told, so the clear is partial
        minute = 60_000
        self.now_ms = AT_MS
        self.send(batch(visit('https://www.example.com/clinic', title='Clinic report', at=AT_MS + 45 * minute)))
        self.synced()
        bh.revoke(self.store, self.device, 'disconnected_in_browser')
        self.device, self.token = self.paired('Chrome on Linux')
        self.now_ms = AT_MS + 5 * minute
        cleared = clear(at=AT_MS + 5 * minute)
        self.assertEqual(self.send(batch(cleared)).get('partial'), [cleared['id']])

    def test_a_clear_while_another_browser_is_paired_says_it_is_partial_its_visit_queued_there_may_come_later(self):
        # the review's case: browser A clears all at 12:05; B, paired, still holds a visit its fast clock stamped 12:20,
        # sent after the clear: it comes in past A's clear, so the clear said it was partial (also to a retry). A's own
        # visit stamped ahead still goes exactly.
        minute = 60_000
        self.now_ms = AT_MS
        self.send(batch(visit('https://www.example.com/mine', title='Mine', at=AT_MS + 10 * minute)))
        self.synced()
        _, b = self.paired('Edge on Windows')
        self.now_ms = AT_MS + 5 * minute
        cleared = clear(at=AT_MS + 5 * minute)
        self.assertEqual(self.send(batch(cleared)).get('partial'), [cleared['id']])
        self.assertEqual(self.send(batch(cleared)).get('partial'), [cleared['id']])
        self.assertEqual(self.synced(), [])
        self.send(batch(visit('https://www.example.com/clinic', title='Clinic report', at=AT_MS + 20 * minute)), token=b)
        self.assertEqual([r['title'] for r in self.synced()], ['Clinic report'])

    def test_a_clear_says_it_is_partial_for_a_search_its_event_groups_after_the_clear_from_a_clock_set_back(self):
        # the review's case: the same words searched at 12:00 and 12:08 (one event, its ten minutes, its time 12:00); the
        # clock set back, all history cleared at 12:05: the 12:08 search stays (the purge decides by each search), so partial
        minute = 60_000
        words = 'https://www.google.com/search?q=clinic+results'
        self.now_ms = AT_MS + 8 * minute
        self.send(batch(visit(words, title='clinic results - Google', at=AT_MS + 8 * minute)))
        self.synced()
        self.send(batch(visit(words, title='clinic results - Google', at=AT_MS)))  # (a backfill after: the event's time is 12:00)
        self.synced()
        self.assertEqual(len([e for e in self.events() if e['kind'] == 'browser.search' and not e['deleted']]), 1)
        cleared = clear(at=AT_MS + 5 * minute)
        self.assertEqual(self.send(batch(cleared)).get('partial'), [cleared['id']])
        self.assertEqual(self.send(batch(cleared)).get('partial'), [cleared['id']])
        self.synced()
        self.assertEqual([e['occurred_at'] for e in self.events() if e['kind'] == 'browser.search' and not e['deleted']],
                         [bh._iso(AT_MS + 8 * minute)])

    def test_a_clear_says_it_is_partial_for_a_stored_visit_past_the_skew_after_the_machines_clock_was_put_back(self):
        # the review's case: a visit taken at 13:00; the Machine's own clock put back to 11:00 since; a clear at 12:00
        # from the browser's clock set back too: the visit stays, so partial (the skew only limits what comes in)
        hour = 3_600_000
        self.now_ms = AT_MS + 2 * hour
        self.send(batch(visit(at=AT_MS + 2 * hour)))
        self.synced()
        self.now_ms = AT_MS
        cleared = clear(at=AT_MS + hour - 1)
        self.assertEqual(self.send(batch(cleared)).get('partial'), [cleared['id']])
        self.synced()
        self.assertEqual([e['occurred_at'] for e in self.events() if not e['deleted']], [bh._iso(AT_MS + 2 * hour)])

    def test_a_removal_reaches_a_stored_visit_past_the_skew_after_the_machines_clock_was_put_back(self):
        # a visit taken at 13:00; the Machine's own clock put back to 11:00 since; the page removed at 11:30 by a browser
        # clock set back too: the visit goes (the skew only limits what comes in), and a backfill of it stays out
        hour = 3_600_000
        self.now_ms = AT_MS + 2 * hour
        self.send(batch(visit(at=AT_MS + 2 * hour)))
        self.synced()
        self.now_ms = AT_MS
        self.send(batch(removal(at=AT_MS + hour // 2)))
        self.synced()
        self.assertEqual([e for e in self.events() if not e['deleted']], [])
        self.send(batch(visit(at=AT_MS + 2 * hour)))
        self.synced()
        self.assertEqual([e for e in self.events() if not e['deleted']], [])

    def clear_from_a_slow_clock(self, stored, lone):
        # the clearing browser's clock is slow (or set back since): a visit taken before its clear, stamped after the
        # clear's time by a right clock (another browser's) or by its own before it was set back, stays: the answer says
        # partial, also to a retry, whether that visit is stored or still in the inbox
        minute = 60_000
        token = None if lone else self.paired('Edge on Windows')[1]
        self.now_ms = AT_MS
        self.send(batch(visit('https://www.example.com/clinic', title='Clinic report', at=AT_MS - minute)), token=token)
        if stored:
            self.synced()
        cleared = clear(at=AT_MS - 5 * minute)  # its clock 5 minutes slow
        self.assertEqual(self.send(batch(cleared)).get('partial'), [cleared['id']])
        self.assertEqual(self.send(batch(cleared)).get('partial'), [cleared['id']])
        self.assertEqual([r['title'] for r in self.synced()], ['Clinic report'])

    def test_a_clear_from_a_slow_clock_says_it_is_partial_for_another_browsers_stored_visit(self):
        self.clear_from_a_slow_clock(stored=True, lone=False)

    def test_a_clear_from_a_slow_clock_says_it_is_partial_for_another_browsers_queued_visit(self):
        self.clear_from_a_slow_clock(stored=False, lone=False)

    def test_a_clear_from_a_clock_set_back_says_it_is_partial_for_its_own_stored_visit(self):
        self.clear_from_a_slow_clock(stored=True, lone=True)

    def test_a_clear_from_a_clock_set_back_says_it_is_partial_for_its_own_queued_visit(self):
        self.clear_from_a_slow_clock(stored=False, lone=True)

    def test_a_clear_from_a_clock_set_back_says_it_is_partial_for_its_own_visit_earlier_in_the_same_batch(self):
        minute = 60_000
        self.now_ms = AT_MS
        cleared = clear(at=AT_MS - 5 * minute)
        self.assertEqual(self.send(batch(visit(at=AT_MS - minute), cleared)).get('partial'), [cleared['id']])

    def clear_after_another_browsers_visit_stamped_ahead(self, stored):
        # Chrome B's fast clock stamps /clinic 12:20 (taken at 12:00); Chrome A clears at 12:05: B's visit stays, and
        # the answer says the clear is partial, also to a retry
        minute = 60_000
        _, b = self.paired('Edge on Windows')
        self.now_ms = AT_MS
        self.send(batch(visit('https://www.example.com/clinic', title='Clinic report', at=AT_MS + 20 * minute)), token=b)
        if stored:
            self.synced()
        self.now_ms = AT_MS + 5 * minute
        cleared = clear(at=AT_MS + 5 * minute)
        self.assertEqual(self.send(batch(cleared)).get('partial'), [cleared['id']])
        self.assertEqual(self.send(batch(cleared)).get('partial'), [cleared['id']])
        self.assertEqual([r['title'] for r in self.synced()], ['Clinic report'])

    def test_a_clear_that_leaves_another_browsers_visit_stamped_after_it_says_it_is_partial(self):
        self.clear_after_another_browsers_visit_stamped_ahead(stored=True)

    def test_a_clear_that_leaves_another_browsers_visit_stamped_after_it_still_in_the_inbox_says_it_is_partial(self):
        self.clear_after_another_browsers_visit_stamped_ahead(stored=False)

    def test_delete_shared_history_on_a_new_machine_keeps_a_later_visit_of_another_page(self):
        # the review's case: no history from before the rules; a fast Chrome queues /one stamped 40 minutes ahead,
        # Delete shared history at ten, then /two at ten past on a correct clock: only /one's own key stays out
        minute = 60_000
        for synced_first in (False, True):
            with self.subTest(synced_first=synced_first):
                self.setUp()
                ten = AT_MS - AT_MS % (10 * minute) + 10 * minute
                self.now_ms = ten - minute
                if synced_first:
                    self.send(batch(visit('https://shop.example/start', title='Start page', at=ten - 2 * minute)))
                    self.synced()
                self.send(batch(visit('https://shop.example/one', title='Quarterly report one', at=ten + 40 * minute)))
                self.now_ms = ten
                bh.forget_all(self.store, 'browser', ten)
                self.synced()
                self.now_ms = ten + 10 * minute
                self.send(batch(visit('https://shop.example/two', title='Quarterly report two', at=ten + 10 * minute)))
                self.assertEqual([r['title'] for r in self.synced()], ['Quarterly report two'])
                self.send(batch(visit('https://shop.example/one', title='Quarterly report one', at=ten + 40 * minute)))
                self.assertEqual([r['title'] for r in self.synced()], ['Quarterly report two'], 'the deleted one stays out')

    def lamps_deleted_and_replayed(self):
        # the review's case: "lamps" sent stamped 10:04, then again stamped 10:01 (one event, the later upload's time),
        # both ahead of a clock at 09:55; the delete at 10:00; a backfill at 10:20 sends the 10:04 one again.
        minute = 60_000
        ten = AT_MS - AT_MS % (10 * minute) + 10 * minute  # 10:00, a ten-minute boundary
        search = 'https://www.google.com/search?q=lamps'
        self.now_ms = ten - 5 * minute
        self.send(batch(visit(search, at=ten + 4 * minute)))
        self.sync()
        self.send(batch(visit(search, at=ten + minute)))
        self.sync()
        self.assertEqual([e['occurred_at'] for e in self.events()], [bh._iso(ten + minute)])  # one event, its time 10:01
        self.now_ms = ten
        bh.forget_all(self.store, 'browser', ten)
        self.sync()
        self.now_ms = ten + 20 * minute
        self.send(batch(visit(search, at=ten + 4 * minute), visit(search, at=ten + minute)))
        self.sync()
        self.assertEqual([e['deleted'] for e in self.events()], [1])  # neither comes back
        self.assertEqual(self.owners_app().search_browsing('lamps'), [])
        again = ten + 21 * minute  # searched again after: its own
        self.send(batch(visit(search, at=again)))
        self.sync()
        self.assertEqual([(e['deleted'], e['title']) for e in self.events()], [(1, ''), (0, 'lamps')])

    def test_delete_shared_history_hides_everything_at_once_while_the_purge_runs_in_batches(self):
        self.limits = bh.Limits(100, 20_000)
        entries = [{'kind': 'visit', 'url': f'https://shop.example.com/kettles/{i}', 'title': f'Kettle model {i}',
                    'at_ms': AT_MS - i * 1000, 'transition': 'link', 'synced': False} for i in range(12_000)]
        for start in range(0, len(entries), 4000):
            bh.inbox_add(self.store, 'browser', self.device, entries[start:start + 4000])
        while self.sync()['more']:
            pass
        app = self.owners_app()
        days = ('2026-11-01T00:00:00+00:00', '2026-12-01T00:00:00+00:00')
        self.assertTrue(app.search_browsing('kettle'))
        with self.store.connect() as db:
            ids = [r[0] for r in db.execute("SELECT id FROM events WHERE account_id='browser' ORDER BY id")]
        self.assertEqual(len(self.store.event_views(ids[-3:])), 3)  # the Originals viewer, by id
        bh.forget_all(self.store, 'browser', AT_MS + 60_000)  # the click; no purge has run yet
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM events WHERE account_id='browser' AND deleted=0").fetchone()[0], 12_000)
        self.assertEqual(self.store.event_views(ids[-3:]), [])  # Originals, by id: nothing before any purge
        self.assertEqual(self.store.event_views(ids[:50]), [])
        self.assertEqual(self.store.events(['browser'], limit=40), [])
        self.assertEqual(self.store.events(['browser'], event_ids=list(range(1, 200))), [])
        self.assertEqual(app.search_browsing('kettle'), [])  # the palette
        self.assertEqual(app.search_ask_browsing('kettle', ['browser'], days), [])  # Ask and Talk
        self.assertEqual(app.search_ask_browsing('what did I look at', ['browser'], days), [])
        self.assertEqual(app.search_ask_web('pages', '', ['browser'], days), ([], False))
        self.sync()  # one purge pass: most still waits, all still hidden
        with self.store.connect() as db:
            self.assertGreater(db.execute("SELECT count(*) FROM events WHERE account_id='browser' AND deleted=0").fetchone()[0], 10_000)
        self.assertEqual(app.search_browsing('kettle'), [])
        self.send(batch(visit('https://shop.example.com/kettles/new', title='Kettle bought after', at=AT_MS + 120_000)))
        while self.sync()['more']:
            pass
        self.assertEqual([r['title'] for r in app.search_browsing('kettle')], ['Kettle bought after'])  # made after: shown
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM events WHERE account_id='browser' AND deleted=0").fetchone()[0], 1)

    def test_delete_shared_history_after_the_machines_clock_was_put_back_hides_and_purges_all_that_was_stored(self):
        # visits and a search taken at 13:00 and 14:00; the Machine's clock put back to 11:00 since; Delete shared
        # history then: none of it is shown at once, and the purge deletes it all, whatever its time; a visit after stands
        hour = 3_600_000
        self.now_ms = AT_MS + 2 * hour
        self.send(batch(visit('https://www.example.org/lamp', title='Lamp review', at=AT_MS + 2 * hour),
                        visit('https://www.google.com/search?q=lamps', at=AT_MS + 2 * hour + 60_000)))
        self.synced()
        self.now_ms = AT_MS + 3 * hour
        self.send(batch(visit('https://www.example.org/lamp-shop', title='Lamp shop', at=AT_MS + 3 * hour)))
        self.synced()
        app = self.owners_app()
        self.assertEqual(sorted(r['title'] for r in app.search_browsing('lamp')), ['Lamp review', 'Lamp shop'])
        self.assertEqual(len(self.store.events(['browser'], limit=40)), 3)  # and the search
        self.now_ms = AT_MS
        bh.forget_all(self.store, 'browser', AT_MS)
        self.assertEqual(app.search_browsing('lamp'), [])  # hidden before any purge
        self.assertEqual(self.store.events(['browser'], limit=40), [])
        while self.sync()['more']:
            pass
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM events WHERE account_id='browser' AND (deleted=0 OR title<>'')").fetchone()[0], 0)
        self.send(batch(visit('https://www.example.org/lamp-after', title='Lamp after', at=AT_MS + 60_000)))
        self.synced()
        self.assertEqual([r['title'] for r in app.search_browsing('lamp')], ['Lamp after'])

    def test_a_read_delete_shared_history_overtook_keeps_nothing(self):
        self.send(batch(visit()))
        real = bh._apply

        def overtaken(*args):  # the delete lands between the read and its write
            got = real(*args)
            bh.forget_all(self.store, 'browser', AT_MS + 60_000)
            return got
        with unittest.mock.patch.object(bh, "_apply", overtaken):
            self.assertTrue(self.sync()['more'])
        self.assertEqual(self.events(), [])
        self.sync()
        self.send(batch(visit()))  # sent again by a backfill: stays out
        self.sync()
        self.assertEqual(self.events(), [])

    def test_one_bad_operation_is_left_out_alone(self):
        long = 'https://www.example.com/' + 'a' * bh.URL_MAX
        got = self.send(batch(visit(), visit(at='soon'), removal(long), {'op': 'clear', 'at_ms': AT_MS}, ['x'],
                              visit('https://www.example.org/b', at=AT_MS + 1)))
        self.assertEqual(got, {'accepted': 2, 'left_out': 4, 'removed': [], 'others': False, 'site_removals': True})
        self.sync()
        self.assertEqual(len(self.events()), 2)

    def test_malformed_too_big_and_unknown_are_refused_whole(self):
        self.assertEqual(self.refused(b'[1]'), (400, 'invalid_batch'))
        self.assertEqual(self.refused(batch(*[visit(at=AT_MS + i) for i in range(bh.OPS_MAX + 1)])), (400, 'invalid_batch'))
        self.assertEqual(self.refused(batch(visit(), end='yes')), (400, 'invalid_batch'))
        self.assertEqual(self.refused(b' ' * (bh.BATCH_BYTES + 1)), (413, 'too_big'))
        self.assertEqual(self.refused(batch(visit()), token='tmbr1_' + 'x' * 43), (401, 'unknown_browser'))
        self.assertEqual(self.refused(batch(visit()), config={}), (410, 'turned_off'))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM browser_inbox').fetchone()[0], 0)

    def test_disconnect_in_the_extension_and_remove_end_the_token_and_drop_what_was_not_read(self):
        self.send(batch(visit()))
        self.send(batch(end=True))
        self.assertEqual(self.refused(batch(visit())), (401, 'unknown_browser'))
        device, token = self.paired('Firefox on Linux')
        self.send(batch(visit()), token=token)
        bh.revoke(self.store, device)
        self.assertEqual(self.refused(batch(visit()), token=token), (401, 'unknown_browser'))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM browser_inbox').fetchone()[0], 0)  # what it sent and wasn't read goes with it
            self.assertEqual(bh.browsers(db), [])

    def test_a_title_with_a_code_and_the_machines_own_pages_stay_out(self):
        self.send(batch(visit(title='Your verification code - Example'), visit('https://desk.example.app.themachine.computer/', at=AT_MS + 1)))
        self.sync()
        self.assertEqual([e['title'] for e in self.events()], ['example.com'])


    def removed(self, *urls, at=AT_MS + 60_000):
        return batch(*[removal(u, at) for u in urls])

    def never_reviewed(self):
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM events WHERE kind LIKE 'browser.%' AND analyzed_version<version").fetchone()[0], 0)

    def test_a_visit_then_its_removal_in_one_read_keeps_nothing_of_it(self):
        self.send(batch(visit()))
        self.send(self.removed('https://www.example.com/articles/42', at=AT_MS + 1000))
        self.sync()
        self.assertEqual(self.events(), [])
        self.send(batch(visit(at=AT_MS + 2000)))
        self.sync()
        self.send(batch(visit(at=AT_MS + 3000)))
        self.send(self.removed('https://www.example.com/articles/42', at=AT_MS + 4000))
        self.sync()
        events = self.events()
        self.assertEqual([e['deleted'] for e in events], [1])  # the one kept before is deleted, the new one never kept
        self.assertEqual((events[0]['title'], events[0]['body'], json.loads(events[0]['metadata'])), ('', '', {}))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM browser_inbox').fetchone()[0], 0)
            versions = ' '.join(str(tuple(r)) for r in db.execute('SELECT * FROM event_versions'))
        self.assertNotIn('example.com', versions)
        self.assertNotIn('Forty-two', versions)
        self.never_reviewed()

    def test_a_removal_then_a_visit_in_one_read_keeps_the_visit(self):
        self.send(batch(visit()))
        self.sync()
        self.send(self.removed('https://www.example.com/articles/42', at=AT_MS + 1000))
        self.send(batch(visit(at=AT_MS + 7000)))
        self.sync()
        self.assertEqual([e['deleted'] for e in self.events()], [1, 0])
        self.never_reviewed()

    def test_a_removed_visit_never_comes_back_in_any_order_but_a_later_one_does(self):
        self.send(self.removed('https://www.example.com/articles/42', at=AT_MS + 1000))
        self.send(batch(visit(), visit(at=AT_MS + 2000)))  # one from before it arrives after it; a revisit
        self.sync()
        self.assertEqual([(e['deleted'], e['source_id'].split(':')[1]) for e in self.events()], [(0, str(AT_MS // 1000 + 2))])
        bh.revoke(self.store, self.device, 'disconnected_in_browser')
        _, again = self.paired('Chrome on Linux')  # paired again: its backfill sends the week again
        self.send(batch(visit(), visit(at=AT_MS + 2000)), token=again)
        self.send(batch(visit(synced=True)), token=self.paired('Edge')[1])  # another browser's copy of it
        self.sync()
        self.assertEqual(len(self.events()), 1)
        self.send(batch(clear(AT_MS + 3000)), token=again)
        self.send(batch(visit('https://www.example.org/b', at=AT_MS + 2500), visit('https://www.example.org/c', at=AT_MS + 4000)), token=again)
        self.sync()
        self.assertEqual([e['deleted'] for e in self.events()], [1, 0])

    def test_a_removal_the_machine_counted_outlives_the_token(self):
        self.send(batch(visit()))
        self.sync()
        self.send(batch(visit('https://www.example.org/b', at=AT_MS + 5)))
        self.send(self.removed('https://www.example.com/articles/42'))
        bh.revoke(self.store, self.device, 'removed')  # before the next read
        self.sync()
        self.assertEqual([e['deleted'] for e in self.events()], [1])  # the removal read; the visit never
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM browser_inbox').fetchone()[0], 0)

    def test_a_cleared_history_deletes_what_came_before_it_only(self):
        self.send(batch(visit(), visit('https://www.example.org/b', at=AT_MS + 1000)))
        self.sync()
        self.send(batch(visit('https://www.example.org/c', at=AT_MS + 2000)))
        self.send(batch(clear()))  # cleared at AT_MS + 60 s
        self.send(batch(visit('https://www.example.org/d', at=AT_MS + 120_000)))
        self.sync()
        self.assertEqual([e['deleted'] for e in self.events()], [1, 1, 0])
        self.never_reviewed()

    def test_old_visits_stay_until_removed_and_remove_and_clear_still_delete(self):
        old = AT_MS - 2 * 365 * 86400 * 1000  # two years back
        self.send(batch(visit(at=old), visit('https://www.example.org/b', at=old + 1000), visit('https://www.example.org/c')))
        self.sync()
        retention.run(self.store.connect, str(self.store.path), rotate=False)  # the nightly retention keeps them
        bh.revoke(self.store, why='turned_off')  # Disconnect ends the token; what it brought in stays
        self.assertEqual([(e['deleted'], e['title']) for e in self.events()], [(0, 'Forty-two')] * 3)
        token = self.paired('Edge')[1]
        self.send(self.removed('https://www.example.com/articles/42'), token=token)
        self.sync()
        self.assertEqual([e['deleted'] for e in self.events()], [1, 0, 0])
        self.send(batch(visit(at=old)), token=token)  # the removed page sent again, as a backfill: never back
        self.sync()
        self.assertEqual([e['deleted'] for e in self.events()], [1, 0, 0])
        self.send(batch(clear()), token=token)
        self.sync()
        self.assertEqual([(e['deleted'], e['title'], e['body']) for e in self.events()], [(1, '', '')] * 3)
        self.never_reviewed()

    def test_the_nightly_retention_leaves_browser_history_alone(self):
        source = (ROOT / 'machine/app/workers.py').read_text()
        self.assertNotIn('browser_history', source.split('def retention_worker', 1)[1].split('def ', 1)[0])
        self.assertFalse(hasattr(bh, 'expire'))

    def test_the_inbox_leaves_only_with_its_events(self):
        self.send(batch(visit()))
        def fail(*args):
            raise RuntimeError('cut off')
        self.store.note_first_import = fail  # inside commit_page's transaction, after the events
        with self.assertRaises(RuntimeError):
            self.sync()
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM browser_inbox').fetchone()[0], 1)
        self.assertEqual(self.events(), [])
        del self.store.note_first_import
        self.sync()
        self.assertEqual(len(self.events()), 1)

    def test_the_owners_ask_reads_a_few_pages_and_only_from_browser_history(self):
        from machine.app.search_ask import BROWSING, SearchAskApp
        self.send(batch(*[visit(f'https://www.example.com/trails/{i}', title=f'Hiking trail {i}', at=AT_MS + i * 1000) for i in range(8)]))
        self.sync()
        app = types.SimpleNamespace(config=CONFIG, store=self.store)
        rows = SearchAskApp.search_ask_browsing(app, 'hiking trail', ['browser'])
        self.assertEqual(len(rows), BROWSING)
        self.assertEqual({r['kind'] for r in rows}, {'browser.visit'})
        self.assertEqual(SearchAskApp.search_ask_browsing(app, 'hiking trail', ['mail']), [])  # not in the area asked about

    def owners_app(self):
        """The owner's own Search, Ask and Talk over this sealed database; the events action (connected AIs, the agent)
        finds nothing here, as it never reads Browser history."""
        from machine.app.search_ask import SearchAskApp
        from machine.app.talk import TalkApp

        class App(SearchAskApp, TalkApp):
            def action(self, name, args, owner_dashboard=False):
                return []

            def graph_fleet_marks(self, db):
                return {}
        app = object.__new__(App)
        app.config, app.store = CONFIG, self.store
        return app

    def test_a_sealed_visit_is_found_by_the_owners_search_ask_and_talk(self):
        import contextlib
        import sqlite3
        from machine.app import search_ask as app_ask
        self.send(batch(visit('https://shop.example.com/trail-shoes', title='Trail running shoes compared'),
                        visit('https://www.google.com/search?q=best+trail+running+shoes', at=AT_MS + 1000)))
        self.sync()
        with contextlib.closing(sqlite3.connect(self.store.path)) as raw:  # at rest: blobs, never the words
            stored = raw.execute("SELECT title,body,metadata FROM events WHERE kind='browser.visit'").fetchone()
        self.assertTrue(isinstance(stored[0], bytes) and isinstance(stored[1], bytes))
        self.assertNotIn('trail', json.dumps(stored[2]).lower())
        app = self.owners_app()
        found = app.search_browsing('running shoes')  # the palette and the results page (api/events with every account)
        self.assertEqual({(r['kind'], r['title']) for r in found},
                         {('browser.visit', 'Trail running shoes compared'), ('browser.search', 'best trail running shoes')})
        self.assertLessEqual(len(app.search_browsing('trail')), app_ask.SEARCH_BROWSING)
        rows = app.search_ask_rows('running shoes', None)  # Ask: no message matches, the pages still go in
        self.assertEqual({r['kind'] for r in rows}, {'browser.visit', 'browser.search'})
        said = app.talk_machine_tool('search', {'words': 'running shoes', 'kind': 'message'})  # Talk
        self.assertEqual(sorted(f['kind'] for f in said['found']), ['web page', 'web search'])
        self.assertIn('Trail running shoes compared', [f['title'] for f in said['found']])

    def test_a_question_about_some_days_reads_their_browsing_without_its_words(self):
        self.send(batch(*[visit(f'https://shop.example.com/kettles/{i}', title=f'Kettle model {i}', at=AT_MS + i * 1000) for i in range(6)],
                        visit('https://www.google.com/search?q=quiet+kettle', at=AT_MS + 9000),
                        visit('https://news.example.com/old', title='An older page', at=AT_MS - 5 * 86_400_000)))
        self.sync()
        app = self.owners_app()
        days = ('2026-11-30T00:00:00+00:00', '2026-12-01T00:00:00+00:00')
        rows = app.search_ask_browsing('what did I research before buying', ['browser'], days)  # none of its words in a title
        from machine.app.search_ask import BROWSING
        self.assertEqual(len(rows), BROWSING)
        self.assertEqual(rows[0]['kind'], 'browser.search')  # what they searched first
        self.assertTrue(all(r['title'] != 'An older page' for r in rows))  # only those days
        self.assertEqual(app.search_ask_browsing('what did I research before buying', ['browser']), [])  # no days: only by its words
        self.assertTrue(all('kettle' in r['title'].lower() for r in app.search_ask_browsing('kettle', ['browser'], days)))  # its words first
        self.assertEqual(app.search_ask_browsing('kettle', ['mail'], days), [])

    def test_a_question_about_their_searches_reads_the_sealed_searches_and_the_pages_after_them(self):
        from machine.search import ask as search_ask
        self.send(batch(visit('https://www.google.com/search?q=quiet+kettle', at=AT_MS),
                        visit('https://shop.example.com/kettles/1', title='Quiet kettle review', at=AT_MS + 60_000),
                        *[visit('https://cloud.example.com/cli/done', title='Example Cloud: signed in to the CLI', at=AT_MS - 3_600_000 - n * 3_600_000)
                          for n in range(3)]))
        self.sync()
        app = self.owners_app()
        days = ('2026-11-30T00:00:00+00:00', '2026-12-04T00:00:00+00:00')
        rows, nomatch = app.search_ask_web('searches', 'Google', ['browser'], days)  # the engine kept as the subject: still the searches
        self.assertTrue(nomatch)
        self.assertEqual([(r['kind'], r['title']) for r in rows], [('browser.search', 'quiet kettle'), ('browser.visit', 'Quiet kettle review')])
        self.assertEqual(search_ask.sources(rows, browsing=search_ask.WEB_SOURCES)[0]['engine'], 'Google')
        self.assertEqual(app.search_ask_web('searches', '', ['mail'], days), ([], False))  # only Browser history's
        pages, _ = app.search_ask_web('pages', '', ['browser'], days)
        self.assertEqual([len(r.get('times', [1])) for r in pages if 'CLI' in r['title']], [3])  # one, with each time
        self.assertEqual([r['title'] for r in app.search_browsing('signed in CLI')], ['Example Cloud: signed in to the CLI'])  # the palette too


    def test_browsing_reaches_no_model_outside_search_ask_and_talk(self):
        from machine.search import embeddings
        from machine.app.review import ReviewApp
        self.send(batch(visit(title='Hiking trail')))
        self.sync()
        with self.store.connect() as db:
            embeddings.ensure(db)
            self.assertEqual(embeddings.pending(db, {'model': 'm', 'dims': 8}, 50), [])  # never embedded
            self.assertEqual(embeddings.pending(db, {'model': 'm', 'dims': 8}, 50, history=True), [])
        config = {'accounts': [ACCOUNT, {'id': 'mail', 'service': 'gmail', 'boundary': 'personal:mail'}]}
        asked = []
        app = types.SimpleNamespace(config=config, store=types.SimpleNamespace(connect=self.store.connect, events=lambda accounts, *a, **kw: asked.append(accounts) or []))
        app.signals_action = lambda *a: ReviewApp.signals_action(app, *a)  # what events_action reads through
        app.takeover_scope = lambda args: None  # no run that prepares work that comes back
        for selected in (['all'], ['browser', 'mail']):
            try:
                ReviewApp.events_action(app, 'events', {'account_ids': selected, 'query': 'hiking'})
            except Exception:  # noqa: BLE001 - only what it asked the store for matters here
                pass
        self.assertTrue(asked)
        self.assertNotIn('browser', [a for accounts in asked for a in accounts])
        with self.assertRaises(ValueError):
            ReviewApp.events_action(app, 'events', {'account_ids': ['browser'], 'query': 'hiking'})

class Upgrade(unittest.TestCase):
    # browser_devices as the Machine had it before browsing (origin/main when this came): no control columns
    BEFORE = ('CREATE TABLE browser_devices(id TEXT PRIMARY KEY,account_id TEXT NOT NULL,token_hash TEXT NOT NULL,'
              'code_hash TEXT,code_until TEXT,label TEXT NOT NULL,created_at TEXT NOT NULL,paired_at TEXT,last_seen TEXT,'
              'received INTEGER NOT NULL DEFAULT 0,synced INTEGER,ended_at TEXT,ended_why TEXT)',
              'CREATE INDEX browser_devices_token ON browser_devices(token_hash)')

    def test_a_machine_from_before_browsing_starts_and_keeps_its_browsers(self):
        import sqlite3
        db = sqlite3.connect(':memory:')
        for statement in self.BEFORE:
            db.execute(statement)
        db.execute("INSERT INTO browser_devices(id,account_id,token_hash,label,created_at) VALUES('br_00000000000000aa','a','h','Chrome','2026-12-01')")
        bh.ensure(db)
        bh.ensure(db)  # and every start after
        columns = {r[1] for r in db.execute('PRAGMA table_info(browser_devices)')}
        self.assertLessEqual({'control', 'control_hash'}, columns)
        self.assertEqual(db.execute('SELECT id,control,control_hash FROM browser_devices').fetchall(), [('br_00000000000000aa', 0, '')])
        self.assertIn('browser_devices_control', {r[1] for r in db.execute("SELECT * FROM sqlite_master WHERE type='index'")})


class Dispatch(unittest.TestCase):
    def test_every_android_transport_and_the_browser_reach_their_own_sync(self):
        from unittest import mock
        import machine.app.sync as app_sync
        names = {'phone': 'machine.sources.phone_app.sync_android_app', 'openclaw': 'machine.app.sync.sync_android_preferred',
                 'legacy': 'machine.app.sync.sync_android', 'browser': 'machine.sources.browser_history.sync'}
        for transport, called in (('machine-app', 'phone'), ('openclaw-feed', 'openclaw'), ('openclaw', 'legacy'), ('extension', 'browser')):
            with self.subTest(transport), mock.patch(names['phone'], return_value='phone'), \
                    mock.patch(names['openclaw'], return_value='openclaw'), mock.patch(names['legacy'], return_value='legacy'), \
                    mock.patch(names['browser'], return_value='browser'):
                service = 'browser' if called == 'browser' else 'android'
                if called == 'phone':
                    transport = app_sync.phone_app.TRANSPORT
                self.assertEqual(app_sync.sync_source(None, {}, {'id': 'a', 'service': service, 'transport': transport}), called)


class Upload(unittest.TestCase):
    """POST /api/browser/history and /api/browser/pair."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.woken = []
        self.app = types.SimpleNamespace(store=machine_main.Store(Path(temp.name) / 'events.sqlite3', protect=True), config=CONFIG,
                                         collector_wake=self.woken.append)
        bh.LIMITS.seen.clear()
        bh.UNKNOWN.seen.clear()
        self.addCleanup(bh.UNKNOWN.seen.clear)

    def post(self, body, pairing=False, owner=True, token='', origin=None, route=None, tokens=None):
        got = []
        headers = email.message.Message()  # as http.server's: a header may come more than once
        for name, value in [('Content-Length', str(len(body))), *[('X-Browser-Token', t) for t in (tokens or [token])],
                            *([('Origin', origin)] if origin else []), *([('X-Machine-Route', route)] if route else [])]:
            headers[name] = value
        request = types.SimpleNamespace(owner=lambda: owner, rfile=io.BytesIO(body), close_connection=False, client_address=('127.0.0.1', 1),
                                        connection=types.SimpleNamespace(settimeout=lambda seconds: None), headers=headers,
                                        output=lambda status, data: got.append((status, data)))
        make_handler(self.app).browser_upload(request, pairing)
        return got[0] if got else None

    def test_pairing_needs_the_owner_and_never_a_web_page(self):
        code = bh.new_code(self.app.store, 'browser')
        pair = json.dumps({'code': code, 'label': 'Chrome'}).encode()
        self.assertEqual(self.post(pair, pairing=True, owner=False), (403, {'error': 'Unauthorized'}))
        self.assertEqual(self.post(pair, pairing=True, origin='https://evil.example'), (403, {'error': 'Unauthorized'}))
        self.assertEqual(self.post(b'{"code": "AAAA-AAAA"}', pairing=True), (401, {'error': 'unknown_code'}))
        status, answer = self.post(pair, pairing=True, origin='chrome-extension://abcdefghijklmnopabcdefghijklmnop')
        self.assertEqual((status, set(answer)), (200, {'id', 'token', 'account', 'batch_max', 'heartbeat_seconds'}))
        self.assertEqual(self.post(batch(visit()), token=answer['token']),
                         (200, {'accepted': 1, 'left_out': 0, 'removed': [], 'others': False, 'site_removals': True}))
        self.assertEqual(self.woken, ['browser'])
        self.assertEqual(self.post(batch(visit()), owner=False, token=answer['token'], route='browser'), (403, {'error': 'Unauthorized'}))  # not hosted
        self.app.config = {**CONFIG, 'manage_url': 'https://themachine.computer'}
        self.assertEqual(self.post(batch(visit(at=AT_MS + 1)), owner=False, token=answer['token'], route='browser'),
                         (200, {'accepted': 1, 'left_out': 0, 'removed': [], 'others': False, 'site_removals': True}))
        self.assertEqual(self.post(pair, pairing=True, owner=False, token=answer['token'], route='browser'), (403, {'error': 'Unauthorized'}))
        with self.app.store.connect() as db:  # after a refill: the pairing says how far back to send
            db.execute("INSERT INTO browser_retired(account_id,dkey,at_ms) VALUES('browser',?,?)", ('0' * 32, AT_MS))
        status, again = self.post(json.dumps({'code': bh.new_code(self.app.store, 'browser'), 'label': 'Edge'}).encode(), pairing=True,
                                  origin='chrome-extension://abcdefghijklmnopabcdefghijklmnop')
        self.assertEqual((status, again.get('backfill_days')), (200, bh.RETIRED_DAYS))

    def test_pairing_with_a_yes_to_browsing_gives_its_own_key_and_later_only_with_a_new_code(self):
        status, answer = self.post(json.dumps({'code': bh.new_code(self.app.store, 'browser'), 'control': True}).encode(), pairing=True)
        self.assertEqual(status, 200)
        self.assertTrue(bh.TOKEN.fullmatch(answer['control']))
        self.assertNotEqual(answer['control'], answer['token'])
        self.assertEqual(self.post(batch(visit()), token=answer['control'])[0], 401)  # browsing's key sends no history
        history = self.post(json.dumps({'code': bh.new_code(self.app.store, 'browser')}).encode(), pairing=True)[1]
        self.assertNotIn('control', history)
        later = json.dumps({'code': bh.new_code(self.app.store, 'browser'), 'control': True, 'token': history['token']}).encode()
        self.assertEqual(self.post(later, pairing=True, owner=False), (403, {'error': 'Unauthorized'}))  # the owner's yes, signed in
        status, turned = self.post(later, pairing=True)
        self.assertEqual((status, turned['id'], turned['token']), (200, history['id'], history['token']))
        self.assertTrue(bh.TOKEN.fullmatch(turned['control']))

    def test_one_token_header_only(self):
        code = bh.new_code(self.app.store, 'browser')
        token = self.post(json.dumps({'code': code}).encode(), pairing=True)[1]['token']
        self.app.config = {**CONFIG, 'manage_url': 'https://themachine.computer'}
        for twice in ([token, token], [token, 'tmbr1_' + 'y' * 43]):
            self.assertEqual(self.post(batch(visit()), tokens=twice), (400, {'error': 'one_token'}))  # signed in
            self.assertEqual(self.post(batch(visit()), owner=False, route='browser', tokens=twice), (403, {'error': 'Unauthorized'}))  # the gate's way
        self.assertEqual(self.post(batch(visit()), owner=False, route='browser', token=token),
                         (200, {'accepted': 1, 'left_out': 0, 'removed': [], 'others': False, 'site_removals': True}))
        self.assertEqual(self.woken, ['browser'])

    def test_wrong_codes_and_unknown_tokens_share_a_small_allowance(self):
        for _ in range(bh.UNKNOWN_PER_MINUTE):
            self.assertEqual(self.post(b'{"code": "AAAA-AAAA"}', pairing=True), (401, {'error': 'unknown_code'}))
        self.assertEqual(self.post(batch(), token='tmbr1_' + 'y' * 43)[0], 429)


class Privacy(unittest.TestCase):
    def test_browsing_never_goes_to_a_fleet_the_shared_graph_or_a_connected_ai(self):
        from machine.app import ai_access as ai_app
        from machine.fleet import core as fleet
        work = {**ACCOUNT, 'boundary': 'work:acme'}
        config = {'accounts': [work, {'id': 'mail', 'service': 'gmail', 'boundary': 'work:acme'}]}
        self.assertEqual(fleet.work_accounts(config), ['mail'])
        app = types.SimpleNamespace(config=config)
        self.assertEqual(ai_app.AiApp.ai_accounts(app, {'area': 'both'})[0], {'mail'})
        self.assertEqual(ai_app.AiApp.ai_accounts(app, {'area': 'work'})[0], {'mail'})


class Actions(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        folder = Path(temp.name)
        self.config_path = folder / 'config.json'
        self.config_path.write_text(json.dumps({'accounts': [{'id': 'browser', 'service': 'gmail'}]}))
        self.app = object.__new__(machine_main.App)
        self.app.config, self.app.config_path = {'accounts': [{'id': 'browser', 'service': 'gmail'}]}, self.config_path
        self.app.config_stamp = self.config_path.stat().st_mtime_ns
        self.app.store = machine_main.Store(folder / 'events.sqlite3')
        self.act = lambda name, args, dashboard=True: self.app.browser_history_action(name, args, dashboard)

    def test_pair_makes_the_account_once_and_remove_ends_one_browser(self):
        with self.assertRaises(OwnerError):
            self.act('browser_history_pair', {}, dashboard=False)
        first = self.act('browser_history_pair', {})
        self.assertEqual(first['account'], 'browser-2')  # 'browser' was taken
        self.assertEqual(self.act('browser_history_pair', {})['account'], 'browser-2')
        self.assertEqual([a['id'] for a in self.app.config['accounts']], ['browser', 'browser-2'])
        config = self.app.config
        device, _, _, _ = bh.pair(self.app.store, config, self.act('browser_history_pair', {})['code'], 'Chrome')
        self.act('browser_history_remove', {'id': device})
        with self.app.store.connect() as db:
            self.assertEqual(bh.browsers(db), [])
        with self.assertRaises(ValueError):
            self.act('browser_history_remove', {'id': '../x'})

    def test_delete_shared_history_is_the_owners_and_needs_browser_history(self):
        with self.assertRaises(OwnerError):
            self.act('browser_history_forget', {})  # not connected yet
        self.act('browser_history_pair', {})
        with self.assertRaises(OwnerError):
            self.act('browser_history_forget', {}, dashboard=False)
        self.assertEqual(self.act('browser_history_forget', {}), {'deleted': True})
        with self.app.store.connect() as db:
            self.assertEqual(db.execute("SELECT kind FROM browser_inbox").fetchall()[0]['kind'], 'removed_all')


if __name__ == '__main__':
    unittest.main()
