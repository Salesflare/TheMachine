"""An answer to OpenClaw's agent arrives whole whatever its model's context, and a review closes only what it was given."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

from machine import answer_size, main
from machine.runs import preparation_state
from seams import flag_off  # noqa: E402


SESSION = 'agent:main:assistant-review-signals-'


def config(*models, main='x/a', fallbacks=(), **defaults):
    providers = {}
    for ref, size in models:
        provider, _, name = ref.partition('/')
        providers.setdefault(provider, {'models': []})['models'].append({'id': name, **size})
    return {'agents': {'defaults': {'model': {'primary': main, 'fallbacks': list(fallbacks)}, **defaults}}, 'models': {'providers': providers}}


# These reviews end without a word on each message: review_who_next has its own tests (test_review_no_todo.py)
setUpModule, tearDownModule = flag_off('review_who_next')


class Cut(unittest.TestCase):
    def test_the_cut_follows_the_main_agents_model(self):
        big, small = {'contextWindow': 1_050_000, 'contextTokens': 500_000}, {'contextWindow': 40_000}
        self.assertEqual(answer_size.cut_for(config(('x/a', big))), 64_000)
        self.assertEqual(answer_size.cut_for(config(('x/a', {}))), 32_000)  # no size written, as Included AI had
        self.assertEqual(answer_size.cut_for(config()), 32_000)
        self.assertEqual(answer_size.cut_for({}), 32_000)
        self.assertEqual(answer_size.cut_for(config(('x/a', {'contextWindow': 199_999}))), 32_000)
        self.assertEqual(answer_size.cut_for(config(('x/a', small))), 16_000)
        self.assertEqual(answer_size.cut_for(config(('x/a', {'contextWindow': 8_000}))), 9_600)
        self.assertEqual(answer_size.cut_for(config(('x/a', big), ('y/b', small), fallbacks=['y/b'])), 64_000)  # a run on it says so itself
        self.assertEqual(answer_size.cut_for(config(('x/a', big), contextTokens=120_000)), 32_000)
        self.assertEqual(answer_size.cut_for(config(main='claude-cli/claude-opus-5-5', fallbacks=['x/a'])), 64_000)  # cuts nothing

    def test_what_else_the_config_lists_makes_no_answer_shorter(self):
        # as on a Machine with a long list: a big main model and first fallback, a small last one, small helpers, allowed ones without a size
        given = config(('x/main', {'contextWindow': 1_050_000, 'contextTokens': 500_000}), ('y/twin', {'contextWindow': 272_000}),
                       *((f'z/helper{n}', {'contextWindow': 32_768}) for n in range(3)), main='x/main', fallbacks=['y/twin', 'z/helper0'],
                       models={'x/main': {}, 'y/twin': {}, 'z/helper0': {}, 'w/unsized': {}, 'w/other': {}, 'v/*': {}})
        given['agents']['entries'] = {'summary': {'model': 'z/helper1'}, 'old': {'model': {'primary': 'w/unsized', 'fallbacks': ['z/helper2']}, 'contextTokens': 20_000}}
        self.assertEqual(answer_size.cut_for(given), 64_000)
        with Bound(answer_size.cut_for(given)):
            self.assertEqual(answer_size.batch(120), 120)
        for own, cut in (({'model': 'z/helper1'}, 16_000), ({'model': {'primary': 'y/twin', 'fallbacks': []}}, 64_000), ({'contextTokens': 120_000}, 32_000)):
            given['agents']['entries']['main'] = own  # the main agent's own word goes before the defaults
            self.assertEqual(answer_size.cut_for(given), cut, own)
        del given['agents']['entries']
        given['agents']['list'] = [{'id': 'summary', 'model': 'z/helper1'}, {'id': 'main', 'model': 'y/twin'}]
        self.assertEqual(answer_size.cut_for(given), 64_000)

    def test_a_model_without_a_written_size_has_the_one_openclaw_knows(self):
        with tempfile.TemporaryDirectory() as folder:
            of = Path(folder) / 'dist/extensions/x'
            of.mkdir(parents=True)
            (of / 'openclaw.plugin.json').write_text(json.dumps({'modelCatalog': {'providers': {'x': {'models': [
                {'id': 'a', 'contextWindow': 1_050_000, 'contextTokens': 272_000}, {'id': 'b', 'contextWindow': 64_000}, {'id': 'c'}]}}}}))
            for name, written, cut in (('a', {}, 64_000), ('b', {}, 16_000), ('c', {}, 32_000), ('d', {}, 32_000), ('b', {'contextWindow': 400_000}, 64_000)):
                self.assertEqual(answer_size.cut_for(config((f'x/{name}', written), main=f'x/{name}'), folder), cut, name)
            self.assertEqual(answer_size.cut_for(config(main='../x/a'), folder), 32_000)

    def test_the_size_the_run_has_now_goes_before_the_config(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'openclaw.json'
            path.write_text(json.dumps(config(('x/a', {'contextWindow': 40_000}))))
            own = {'openclaw_config': str(path)}
            for context, batch in ((500_000, 120), (200_000, 120), (128_000, 60), (None, 30), ('big', 30), (True, 30), (0, 30)):
                args = {'limit': 120, **({} if context is None else {'_context': context})}
                with self.subTest(context=context), answer_size.passed_on(own, args):
                    self.assertEqual(args, {'limit': 120})  # never an argument of the action
                    self.assertEqual(answer_size.batch(120), batch)

    def test_the_config_is_read_again_when_it_changes_and_a_missing_one_is_the_safe_size(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'openclaw.json'
            own = {'openclaw_config': str(path)}
            self.assertEqual(answer_size.cut(own), 32_000)
            path.write_text(json.dumps(config(('x/a', {'contextWindow': 300_000}))))
            self.assertEqual(answer_size.cut(own), 64_000)
            path.write_text(json.dumps(config(('x/a', {'contextWindow': 50_000}))))
            self.assertEqual(answer_size.cut(own), 16_000)
            path.write_text('{"agents": ')
            self.assertEqual(answer_size.cut(own), 32_000)

    def test_counted_as_openclaw_counts(self):
        # measured with OpenClaw 2026.11.33's own truncateToolResultMessage: 32,000 lets 8,000 of these through
        for text, length in (('a', 1), ('é', 1), ('Ж', 1), ('ع', 1), ('😀', 2), ('日', 4), ('한', 4), ('あ', 4), ('，', 4), ('ㄅ', 4), ('𠀀', 16)):
            self.assertEqual(answer_size.counted(text * 10), length * 10, text)

    def test_nothing_changes_outside_a_call_of_the_plugin(self):
        self.assertEqual(answer_size.room(48_000), 48_000)
        self.assertEqual(answer_size.size({'a': '"日'}), len(answer_size.encoded({'a': '"日'})))


class Bound:
    """The limit of a model without a size, without a config file."""

    def __init__(self, cut=32_000):
        self.cut = cut

    def __enter__(self):
        self.token = answer_size._cut.set(self.cut)

    def __exit__(self, *_):
        answer_size._cut.reset(self.token)


def arrives(answer, cut=32_000):
    """As through a tool called by another one: OpenClaw's own count of the whole text."""
    text = json.dumps({'tool': {'id': 'openclaw:personal-assistant-bridge:assistant_signals', 'name': 'assistant_signals', 'source': 'openclaw'},
                       'result': {'content': [{'type': 'text', 'text': answer_size.encoded(answer)}]}}, ensure_ascii=False, separators=(',', ':'))
    return answer_size.counted(text) <= cut



def mail(number, body, title='Minutes'):
    return {'account_id': 'work', 'source_id': str(number), 'kind': 'gmail.message', 'occurred_at': f'2026-11-09T10:{number % 60:02}:00+00:00', 'title': title,
            'body': body, 'deleted': False, 'metadata': {'from': f'person{number}@made-up.example', 'to': 'robin@made-up.example', 'thread_id': f't{number}'}}


class Reviews(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = main.Store(Path(temp.name) / 'events.sqlite')
        self.app = object.__new__(main.App)
        self.app.store, self.app.config, self.app.fleet = self.store, {'accounts': [{'id': 'work'}]}, None

    def call(self, action, cut=32_000, **args):
        with Bound(cut):
            answer = self.app.action(action, args)
        self.assertTrue(arrives(answer, cut), (action, args))
        return answer

    def begin(self, cut=32_000):
        self.run = f'{getattr(self, "run_number", 0):032x}'
        self.run_number = getattr(self, 'run_number', 0) + 1
        return self.call('begin_analysis', cut, account_ids=['work'], limit=120, _review_session=SESSION + self.run, _review_run=self.run)

    def finish(self, claim, **args):
        return self.app.action('finish_analysis', {'analysis_id': claim['analysis_id'], 'summary': 'Read', '_review_session': SESSION + self.run, '_review_run': self.run, **args})

    def waiting(self):
        return {r['id'] for r in self.store.events(['work'], pending=True, limit=200)}

    def test_a_long_mail_is_read_to_the_last_character_at_every_cut(self):
        for number, (word, cut) in enumerate((w, c) for w in ('plain words, "quoted"\\ ', '図面を確認してください。', '도면을 확인해 주세요. ', 'Чертёж ')
                                             for c in (16_000, 32_000, 64_000)):
            body = (word * 40_000)[:39_000].strip()
            self.store.commit_page('work', {}, [mail(number, body)])
            event_id, parts, offset = number + 1, [], 0
            while offset is not None:
                view = self.call('events', cut, account_ids=['work'], event_ids=[event_id], body_offset=offset)['events'][0]
                parts.append(view['body'])
                offset = view.get('body_next_offset')
            self.assertEqual(''.join(parts), ' '.join(body.split()), (word, cut))

    def test_a_claim_and_its_pages_arrive_whole_and_hold_every_message_once(self):
        for cut in (16_000, 32_000, 64_000):
            for word in ('Evidence "quoted" ', '確認してください。'):
                self.store.commit_page('work', {}, [mail(n, word * 300 + str(cut)) for n in range(min(60, 120 * cut // 64_000))])
                claim = self.begin(cut)
                seen = [e['id'] for e in claim['events']]
                for page in range(1, claim['pages']):
                    offset = 0
                    while offset is not None:
                        got = self.call('analysis_page', cut, analysis_id=claim['analysis_id'], page=page, row_offset=offset)
                        seen += [e['id'] for e in got['events']]
                        offset = got['next_row_offset']
                self.assertEqual(sorted(seen), sorted(self.waiting()), (cut, word))
                self.finish(claim)
                self.assertEqual(self.waiting(), set())

    def test_messages_on_a_page_never_asked_for_are_asked_about_once_and_then_stay_unread(self):
        self.store.commit_page('work', {}, [mail(n, 'Evidence ' * 300) for n in range(60)])
        claim = self.begin()
        given = {e['id'] for e in claim['events']}
        self.assertGreater(claim['pages'], 1)
        with self.assertRaisesRegex(ValueError, 'never read.*analysis_page'):
            self.finish(claim)
        self.assertEqual(len(self.waiting()), 60)
        self.finish(claim)
        self.assertEqual(self.waiting(), set(range(1, 61)) - given)
        with self.store.connect() as db:  # not the review's choice to wait: it never sets a message aside
            self.assertEqual(db.execute('SELECT max(deferrals) FROM events').fetchone()[0], 0)

    def test_reading_the_page_it_was_asked_about_finishes_the_review(self):
        self.store.commit_page('work', {}, [mail(n, 'Evidence ' * 300) for n in range(60)])
        claim = self.begin()
        with self.assertRaises(ValueError):
            self.finish(claim)
        for page in range(1, claim['pages']):
            self.call('analysis_page', analysis_id=claim['analysis_id'], page=page)
        self.finish(claim)
        self.assertEqual(self.waiting(), set())

    def test_an_answer_that_came_back_cut_makes_its_messages_unread_once(self):
        self.store.commit_page('work', {}, [mail(1, 'Long ' * 5000), mail(2, 'Short')])
        for left in ({1}, set()):  # the second time it stays read: never review after review for one message
            claim = self.begin()
            self.app.action('events', {'account_ids': ['work'], 'event_ids': [1], 'body_offset': 1500, '_review_read': True})
            self.finish(claim)
            self.assertEqual(self.waiting(), set())
            self.app.action('answers_cut', {'owner_session': SESSION + self.run, 'owner_run': self.run, 'kept': 16_000})
            self.assertEqual(self.waiting(), left)

    def test_many_long_messages_asked_for_together_are_read_in_a_few_calls(self):
        ids = list(range(1, 49))
        self.store.commit_page('work', {}, [mail(n, f'Start {n} ' + 'word ' * 600 + f'end {n}') for n in ids])
        texts, waiting, calls = dict.fromkeys(ids, ''), [(ids, 1500, 0)], 0
        while waiting:
            asked, offset, row = waiting.pop()
            page, calls = self.call('events', account_ids=['work'], event_ids=asked, body_offset=offset, row_offset=row), calls + 1
            for e in page['events']:
                texts[e['id']] += e['body']
                self.assertTrue(len(e['body']) >= 1500 or not e['body_next_offset'], len(e['body']))
            if page['next_row_offset']:
                waiting.append((asked, offset, page['next_row_offset']))
            for more in {e['body_next_offset'] for e in page['events']} - {None}:
                waiting.append(([e['id'] for e in page['events'] if e['body_next_offset'] == more], more, 0))
        self.assertTrue(all(text.endswith(f'end {n}') for n, text in texts.items()))
        self.assertLess(calls, 10)

    def test_a_model_with_less_room_gets_a_smaller_batch_and_the_rest_waits(self):
        self.store.commit_page('work', {}, [mail(n, 'Evidence ' * 30) for n in range(130)])

        def claimed(claim):
            with self.store.connect() as db:
                return len(json.loads(db.execute('SELECT items FROM analyses WHERE id=?', (claim['analysis_id'],)).fetchone()[0]))
        self.assertEqual(claimed(self.begin(64_000)), 120)
        for cut, most in ((32_000, 60), (16_000, 30)):  # the same claim, taken up by a run whose model has less room
            with self.store.connect() as db:
                db.execute("UPDATE analyses SET status='retryable',owner_session=? WHERE status='running'", (SESSION + f'{self.run_number:032x}',))
            claim = self.begin(cut)
            self.assertEqual(claimed(claim), most)
        for page in range(1, claim['pages']):
            self.call('analysis_page', 16_000, analysis_id=claim['analysis_id'], page=page)
        self.finish(claim)
        self.assertEqual(len(self.waiting()), 100)

    def test_a_run_that_falls_back_to_a_small_model_halfway_loses_nothing(self):
        self.store.commit_page('work', {}, [mail(n, f'Start {n}. ' + 'Evidence ' * 150 + f'end {n}') for n in range(120)])
        claim = self.begin(64_000)
        seen = {e['id'] for e in claim['events']}
        self.assertGreater(claim['pages'], 2)
        page, offset, small = 1, 0, answer_size.cut_at(32_768)
        for _ in range(3):  # its first answers on the small model: each arrives whole there (call checks it)
            part = self.call('analysis_page', small, analysis_id=claim['analysis_id'], page=page, row_offset=offset)
            seen |= {e['id'] for e in part['events'] if not e.get('body_clipped')}
            offset = part['next_row_offset'] or 0
            page += not offset
        every = [r['id'] for r in self.store.events(['work'], pending=True, limit=200)]
        with self.assertRaises(ValueError):  # asked once about what it never read, though it says it judged all
            self.finish(claim, reviewed_ids=every)
        self.assertEqual(self.finish(claim, reviewed_ids=every)['status'], 'complete')
        left = self.waiting()
        self.assertEqual(left & seen, set())
        self.assertEqual(left | seen, set(every))  # what it didn't see waits
        again = self.begin(small)  # and the next review, still on the small model, takes a small batch of it
        with self.store.connect() as db:
            batch = {i['id'] for i in json.loads(db.execute('SELECT items FROM analyses WHERE id=?', (again['analysis_id'],)).fetchone()[0])}
        self.assertEqual(len(batch), 30)
        self.assertLessEqual(batch, left)

    def test_a_row_offset_of_another_answer_says_where_it_belongs(self):
        self.store.commit_page('work', {}, [mail(1, 'Short')])
        claim = self.begin()
        with self.assertRaisesRegex(ValueError, 'has 1 messages.*events again'):
            self.call('analysis_page', analysis_id=claim['analysis_id'], page=0, row_offset=44)

    def test_the_apps_own_one_shot_review_reads_full_pages_and_finishes_as_before(self):
        self.store.commit_page('work', {}, [mail(n, 'Evidence ' * 300) for n in range(60)])
        self.run = 'a' * 32
        claim = self.app.action('begin_analysis', {'account_ids': ['work'], 'limit': 120, '_review_session': SESSION + self.run, '_review_run': self.run})
        self.assertGreater(len(answer_size.encoded(claim)), 32_000)
        self.finish(claim, reviewed_ids=list(range(1, 61)), _released_ids=[])
        self.assertEqual(self.waiting(), set())


class History(unittest.TestCase):
    def test_a_page_full_of_quotes_fits_and_the_pages_join_to_the_whole(self):
        text = json.dumps([{'n': n, 'said': 'He said "yes" to the "new" plan\\n'} for n in range(900)])
        with patch.object(preparation_state, 'summary', lambda call: call):
            db = Mock()
            db.execute.side_effect = lambda sql, args=(): Mock(fetchone=lambda: {'suggestion_id': 's'}) if 'SELECT suggestion_id' in sql else [{'text': text}]
            whole = json.dumps([{'text': text}])
            for cut in (16_000, 32_000, 64_000):
                bound, got, offset, starts = answer_size._cut.set(cut), '', 0, []
                try:
                    while offset is not None:
                        page = preparation_state.history(db, 'job', offset, mark=False)
                        self.assertLessEqual(answer_size.size(page) + answer_size.WRAPPED, cut)
                        starts += [offset]
                        others = page.get('other_pages', []) if not offset else others
                        self.assertEqual('other_pages' in page, not offset and len(others) > 1)
                        got, offset = got + page['history'], page['next_offset']
                    self.assertEqual(others or starts[1:], starts[1:])  # the first page says where all the others start
                finally:
                    answer_size._cut.reset(bound)
                self.assertEqual(got, whole)


if __name__ == '__main__':
    unittest.main()
