"""Coverage spans (machine/store/coverage_spans.py): each successful read extends its account's span, taken from the
checkpoint before it is overwritten; a pause longer than `quiet` starts a new one, so a connection off for a week is a
gap; what was set aside or excluded is counted by its cause as (kind, ref_id, version) rows, numbers only; Work Fleet
removal takes an account's spans; the experience reader labels the gaps. Temporary stores with made-up data."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path

import test_graph  # noqa: F401  (puts the app on the path)
import experience_fixtures as fx
import machine.main as machine_main
from machine import timeutil
from machine import work_removal
from machine.export import experience_inspector as experience
from machine.sources.exclusions import ANDROID_STATUS_NOTICES
from machine.store import coverage_spans
from pinned import pinned

START = '2026-11-02T09:00:00+00:00'
CANARY = 'quartzzebra'  # in every message's title, text and sender: never in a span


def chat(source, at, chat_id='c1', package=None):
    meta = {'chat_id': chat_id, 'from': 'Sam ' + CANARY}
    if package:
        meta['package_name'] = package
    return {'account_id': 'home', 'source_id': source, 'kind': 'telegram.message', 'occurred_at': at, 'title': 'Sam ' + CANARY,
            'body': 'Text ' + CANARY, 'metadata': meta, 'deleted': False}


class Base(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        self.store.config = {'accounts': [{'id': 'home', 'service': 'telegram'}, {'id': 'other', 'service': 'gmail'}]}
        self.store.exclusions = {}
        clock = pinned(START)
        self.pin = clock.__enter__()
        self.addCleanup(clock.__exit__, None, None, None)
        self.n = 0

    def read(self, *events, account='home', state=None, **more):
        """One successful sync read of `events`, then the clock moves five minutes."""
        self.n += 1
        self.store.commit_page(account, state if state is not None else {'cursor': str(self.n)}, list(events), **more)
        self.pin.move(minutes=5)

    def spans(self, account='home', mode='live'):
        with self.store.connect() as db:
            return coverage_spans.spans(db, account, mode)

    def dump(self):
        with self.store.connect() as db:
            return json.dumps([[list(map(str, r)) for r in db.execute(f'SELECT * FROM {t}')] for t in ('coverage_spans', 'coverage_span_counts')])


class Spans(Base):
    def test_reads_that_follow_each_other_make_one_span(self):
        for i in range(12):
            self.read(chat(f'm{i}', timeutil.now()))
        span, = self.spans()
        self.assertEqual((span['reads'], span['signals'], span['started_at'], span['oldest_at']), (12, 12, START, START))
        self.assertEqual(span['ended_at'], '2026-11-02T09:55:00+00:00')
        self.assertEqual(span['newest_at'], '2026-11-02T09:55:00+00:00')

    def test_a_connection_off_for_a_week_is_a_gap(self):
        self.read(chat('m1', START))
        self.pin.move(days=7)
        self.read(chat('m2', timeutil.now()))
        first, second = self.spans()
        self.assertEqual((first['reads'], second['reads']), (1, 1))
        gaps = coverage_spans.gaps(self.spans(), coverage_spans.when(START), timeutil.clock(), coverage_spans.QUIET_MIN)
        self.assertEqual([(round((b - a).total_seconds() / 86400), where) for a, b, where in gaps], [(7, 'between')])

    def test_a_pause_shorter_than_quiet_is_no_gap_and_a_slow_poll_waits_longer(self):
        self.read(chat('m1', START))
        self.pin.move(hours=5)
        self.read()
        self.assertEqual(len(self.spans()), 1)
        self.store.config['accounts'][0]['poll_seconds'] = 4 * 3600  # three polls: 12 hours
        self.pin.move(hours=11)
        self.read()
        self.assertEqual(len(self.spans()), 1)
        self.pin.move(hours=13)
        self.read()
        self.assertEqual(len(self.spans()), 2)

    def test_the_first_span_starts_at_the_checkpoints_last_read(self):
        with self.store.connect() as db:  # a Machine from before spans: the checkpoint's last read, ten minutes ago
            db.execute("INSERT INTO checkpoints(account_id,state,last_success) VALUES('home','{}','2026-11-02T08:50:00+00:00')")
        self.read()
        self.assertEqual(self.spans()[0]['started_at'], '2026-11-02T08:50:00+00:00')

    def test_only_successful_reads_count(self):
        self.store.commit_page('home', {'cursor': 'x'}, [chat('m1', START)], record_sync=False)  # a cursor or retry step
        self.store.keep_found('home', [chat('m2', START)])  # a mailbox search
        self.assertEqual(self.spans(), [])

    def test_a_history_page_has_its_own_span(self):
        self.read(chat('m1', START))
        self.store.commit_page('home', None, [chat('h1', '2024-03-01T10:00:00+00:00')], record_sync=False, history=True)
        live, = self.spans()
        old, = self.spans(mode='history')
        self.assertEqual((live['oldest_at'], old['oldest_at'], old['reads']), (START, '2024-03-01T10:00:00+00:00', 1))


class Counts(Base):
    def counts(self):
        return {(c['tally_kind'], c['kind'], c['ref_id'], c['version']): c['count'] for s in self.spans() for c in s['counts']}

    def test_set_aside_is_what_the_checkpoints_count_grew_by(self):
        self.read(state={'skipped_rows': {'slack_invalid_message': 2}})
        self.read(state={'skipped_rows': {'slack_invalid_message': 5, 'no_date': 1}})
        self.read(state={'skipped_rows': {'slack_invalid_message': 5, 'no_date': 1}})
        self.assertEqual(self.counts(), {('set_aside', 'skip_reason', 'slack_invalid_message', ''): 5, ('set_aside', 'skip_reason', 'no_date', ''): 1})
        self.assertEqual(self.spans()[0]['set_aside'], 6)

    def test_excluded_by_which_rule_and_how_many_and_never_the_words(self):
        own = {'chats': ['c9']}
        self.store.exclusions = {'home': [{'chats': ['c7']}, own, ANDROID_STATUS_NOTICES]}
        notice = {**chat('c', START, package='android'), 'title': 'USB debugging connected'}
        self.read(chat('a', START, 'c9'), chat('b', START, 'c9'), notice, chat('d', START),
                  excluded_source_ids=['e', 'f'])
        found = self.counts()
        version = next(v for (_, kind, ref, v) in found if kind == 'owner_rule')
        self.assertEqual(found, {('excluded', 'owner_rule', '1', version): 2, ('excluded', 'default_rule', 'android_status_notices', ''): 1,
                                 ('excluded', 'source_filter', 'telegram', ''): 2})
        self.assertEqual((self.spans()[0]['excluded'], self.spans()[0]['signals']), (5, 1))
        self.store.exclusions = {'home': [{'chats': ['c7']}, {'chats': ['c9', 'c10']}]}  # the owner widens the rule: counted apart
        self.read(chat('g', START, 'c9'))
        self.assertEqual(len([k for k in self.counts() if k[1] == 'owner_rule']), 2)
        # an owner's rule that happens to carry a `default` key is still the owner's
        self.assertEqual(coverage_spans.rule_ref([{'chats': ['c1'], 'default': 'routine_calendar'}], 0)[0], 'owner_rule')
        self.assertNotIn(CANARY, self.dump())
        self.assertNotIn('chats', self.dump())


class Deletion(Base):
    def test_work_fleet_removal_takes_the_accounts_spans_and_counts(self):
        self.store.exclusions = {'home': [{'chats': ['c9']}], 'other': [{'chats': ['c9']}]}
        self.read(chat('a', START), chat('b', START, 'c9'))
        self.read({**chat('o', START), 'account_id': 'other'}, {**chat('p', START, 'c9'), 'account_id': 'other'}, account='other')
        config = {'database': str(self.store.path), 'accounts': [{'id': 'home'}, {'id': 'other'}]}
        work_removal.purge(config, ['home'], self.store)
        with self.store.connect() as db:
            left = {t: [r[0] for r in db.execute(f'SELECT DISTINCT account_id FROM {t}')] for t in ('coverage_spans', 'coverage_span_counts')}
        self.assertEqual(left, {'coverage_spans': ['other'], 'coverage_span_counts': ['other']})

    def test_a_deleted_span_takes_its_counts(self):
        self.store.exclusions = {'home': [{'chats': ['c9']}]}
        self.read(chat('b', START, 'c9'))
        with self.store.connect() as db:
            db.execute('DELETE FROM coverage_spans')
            self.assertEqual(db.execute('SELECT count(*) FROM coverage_span_counts').fetchone()[0], 0)

    def test_a_covered_shares_spans_stay_its_own(self):
        self.read(chat('a', START))
        self.store.merge_account('home', 'other', ('coverage_spans', 'coverage_span_counts'))
        self.assertEqual(len(self.spans('home')), 1)
        from machine.fleet import shared_connectors
        self.assertLessEqual({'coverage_spans', 'coverage_span_counts'}, set(shared_connectors.OWN_HISTORY))


class Inspector(unittest.TestCase):
    """The experience reader labels what the spans do not cover, as of a time without looking past it."""

    def build(self, build):
        world, todo = fx.world(build)
        self.addCleanup(world.keep.cleanup)
        db = experience.connect(world.path)
        self.addCleanup(db.close)
        return world, todo, db

    def gaps(self, world, todo, db, as_of=None):
        with pinned(world.read_at):
            found = experience.experience(db, todo, as_of, world.config)
        return {(g['what'], g['kind']) for g in found['gaps'] if g['what'].startswith('coverage')}

    def test_off_for_a_week_while_a_to_do_waits(self):
        def build(w):
            first, = w.arrive(fx.mail('m1', fx.START, 'Can we talk about the pilot?'))
            sid = w.todo('pilot', 'Answer about the pilot', 'Asked once.', [first])
            w.tick(days=3)
            w.cut()
            w.tick(days=4)
            w.arrive(fx.mail('m2', timeutil.now(), 'Anything new?', thread='z9'))
            return sid
        world, todo, db = self.build(build)
        self.assertEqual(self.gaps(world, todo, db), {('coverage.pause', 'never_recorded')})
        # as of the third day: not read so far, and nothing of the read that came after
        self.assertEqual(self.gaps(world, todo, db, world.as_of), {('coverage.since_last_read', 'not_yet')})

    def test_before_spans_were_kept(self):
        def build(w):
            first, = w.arrive(fx.mail('m1', fx.START, 'Can we talk about the pilot?'))
            w.sql('DELETE FROM coverage_spans')  # a Machine from before this change
            w.tick(days=2)
            w.store.commit_page('own', {'cursor': '2'}, [])
            return w.todo('pilot', 'Answer about the pilot', 'Asked once.', [first])
        world, todo, db = self.build(build)
        self.assertEqual(self.gaps(world, todo, db), {('coverage.before_kept', 'never_recorded')})

    def test_a_database_without_the_table_reads_as_before(self):
        def build(w):
            first, = w.arrive(fx.mail('m1', fx.START, 'Can we talk about the pilot?'))
            w.sql('DROP TABLE coverage_spans')
            return w.todo('pilot', 'Answer about the pilot', 'Asked once.', [first])
        world, todo, db = self.build(build)
        self.assertEqual(self.gaps(world, todo, db), set())


if __name__ == '__main__':
    unittest.main()
