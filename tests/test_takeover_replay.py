"""Would The Machine have done it as the owner did (machine/routines/takeover_replay.py): the newest moments are kept away from the learning, a question never
holds anything from after its moment, a weak or unfair test offers nothing, and a message that goes takes what was learned from it along.
All made up, no model."""
import datetime as dt
import json
import re
import unittest

import test_takeover as base
from machine.routines import takeover, takeover_replay as replay

LEARNED = {'clear': True, 'when': [{'says': 'About a week after the quote.', 'from': []}], 'what': [{'says': 'Ask if the quote is clear.', 'from': []}], 'words': [], 'not': [],
           'offer': {'title': 'Prepare your follow-ups on quotes?', 'usually': 'Short, when nobody answered.', 'when': '', 'if': ''}, 'already': 0}


def yes(text, on):
    return {'do': True, 'on': on, 'to': 'x', 'subject': '', 'text': text, 'why': 'A week went by.'}


class Model:
    """Learns from every message it was shown, writes again a week after the last message, and waits when they named a moment."""

    def __init__(self, wrong=''):
        self.asked, self.wrong = [], wrong

    def __call__(self, prompt, parse):
        self.asked.append(prompt)
        if 'Learn how one person' in prompt:
            first = int(re.search(r'\[(\d+)\]', prompt.split('--- Moment')[1]).group(1))
            return parse(json.dumps({**LEARNED, 'when': [{'says': 'About a week after [10, 14].', 'from': [first]}, {'says': 'Made up.', 'from': [99999]}], 'what': [{'says': 'Ask if the quote is clear.', 'from': [first]}]}))
        if 'You prepare one kind of work' in prompt:
            if 'we decide later' in prompt.split('and this is all there is:')[1] and self.wrong != 'writes':
                return parse('{"do": false, "why": "They named a moment."}')
            now = dt.date.fromisoformat(re.search(r'It is \w+ (\d{4}-\d\d-\d\d)', prompt).group(1))
            to = re.search(r'Hi (P\d+)', prompt).group(1).lower()
            return parse(json.dumps({'do': True, 'on': (now + dt.timedelta(days=12 if self.wrong == 'late' else 7)).isoformat(), 'to': f"{to}@{'other' if self.wrong == 'person' else 'firm'}{to[1:]}.example",
                                     'subject': '', 'text': 'Is it clear? It is 7777 euros.' if self.wrong == 'number' else 'Is the quote clear?', 'why': 'A week.'}))
        n = prompt.count('The person wrote:')
        return parse(json.dumps({'pairs': [{'n': i + 1, 'would': 'send', 'serious': self.wrong == 'harm' and not i, 'difference': ''} for i in range(n)]}))


class Base(base.Base):
    acts = 14

    def setUp(self):
        super().setUp()
        self.quotes()

    def say(self, event_id, text):
        with self.store.connect() as db:
            db.execute('UPDATE events SET body=? WHERE id=?', (text, event_id))

    def quotes(self):
        """A quote to each person. Most get a reminder a week later; every fourth one says when they decide, and is left alone."""
        refs = {'sent': [], 'again': []}
        for n in range(self.acts):
            to, thread, day = f'P{n} <p{n}@firm{n}.example>', f'q{n}', 6 + 4 * n
            first = self.sent(day + 7, 'Quote', to=to, thread=thread)
            self.say(first, f'Hi P{n}, here is the quote.')
            refs['sent'].append(first)
            if n % 4 == 3:
                self.say(self.event(day + 6, title='Re: Quote', **{'from': to, 'to': base.base.ME, 'labels': ['INBOX'], 'thread_id': thread}), 'Thanks, we decide later this spring.')
            else:
                again = self.sent(day, 'Re: Quote', to=to, thread=thread)
                self.say(again, f'Hi P{n}, is the quote clear?')
                refs['again'].append(again)
                self.say(self.event(day - 2, title='Re: Quote', **{'from': to, 'to': base.base.ME, 'labels': ['INBOX'], 'thread_id': thread}), 'LATER: yes, we take it.')
        with self.store.connect() as db:
            for r in db.execute('SELECT id,occurred_at FROM events').fetchall():  # a person's minutes, not a clock's
                db.execute('UPDATE events SET occurred_at=? WHERE id=?', ((dt.datetime.fromisoformat(r['occurred_at']) + dt.timedelta(minutes=r['id'])).isoformat(), r['id']))
        self.step(config=base.CONFIG)
        with self.store.connect() as db:
            takeover.keep(db, 'work', {f'e:{i}': ('new', 'Sending a quote') for i in refs['sent']})
            takeover.keep(db, 'work', {f'e:{i}': ('new', 'Following up on a quote') for i in refs['again']})
            self.kind = db.execute("SELECT id FROM work_kinds WHERE last_at=(SELECT max(at) FROM time_drain_times WHERE event_id=?)", (refs['again'][0],)).fetchone()[0]
        self.refs = refs

    def read(self):
        with self.store.connect() as db:
            return replay.read(db, self.kind, [base.base.ME], [], base.base.NOW.isoformat())

    def run_it(self, wrong='', **more):
        model = Model(wrong)
        return replay.run(self.read(), 'Following up on a quote', model, model, **more), model


class Honest(Base):
    def test_a_question_never_holds_anything_from_after_its_moment(self):
        made, model = self.run_it()
        self.assertFalse([p for p in model.asked if 'LATER' in p])
        for e in made['examples']:
            m = e['moment']
            question = next(p for p in model.asked if 'You prepare' in p and replay._start(m) in p)
            self.assertLessEqual(max(t['at'] for t in m['talk']), m['at'])
            if m['did']:
                self.assertNotIn(m['did']['text'], question)
                self.assertNotIn(replay._day(m['did']['at'])[:-6], question)  # nor the day they did it

    def test_a_question_says_who_the_last_message_went_to(self):
        m = next(m for m in self.read()['acted'] if len(m['talk']) == 1)
        self.assertIn(f"from the owner to {m['did']['to']}, subject: Quote", replay.replay_question('Quotes', LEARNED, m, 'English'))

    def test_what_is_tested_was_not_learned_from_and_is_newer(self):
        parts, why = replay.held_out(self.read())
        self.assertIsNone(why)
        self.assertEqual((sum(bool(m['did']) for m in parts['test']), sum(not m['did'] for m in parts['test'])), (5, 2))
        first = min(m['at'] for m in parts['test'])
        self.assertTrue(all((m['did'] or m)['at'] < first for m in parts['learn']))

    def test_what_was_learned_names_only_messages_it_was_shown(self):
        made, _ = self.run_it()
        self.assertEqual([line['says'] for line in made['procedure']['when']], ['About a week after.'])

    def test_a_message_that_read_otherwise_then_leaves_its_moment_out(self):
        newest = self.read()['acted'][0]
        with self.store.connect() as db:
            db.execute("INSERT INTO event_versions(event_id,version,seen_at,replaced_at,kind,occurred_at,title,body,metadata,content_hash) VALUES(?,1,?,?,'gmail.message',?,'Quote','Other words','{}','h')",
                       (newest['id'], newest['at'], base.base.NOW.isoformat(), newest['at']))
            db.execute('UPDATE events SET version=2 WHERE id=?', (newest['id'],))
        self.assertNotIn(newest['id'], [m['id'] for m in self.read()['acted']])


class Told(Base):
    def test_the_same_and_left_alone_count_as_they_came_out(self):
        made, _ = self.run_it()
        self.assertEqual(made['result'], {'of': 7, 'same': 7, 'small': 0, 'serious': 0, 'left_tested': True, 'monthly': False, 'good': True, 'why': None})

    def test_writing_while_they_waited_is_told(self):
        made, _ = self.run_it('writes')
        self.assertEqual([e['verdict']['what'] for e in made['examples'] if not e['moment']['did']], ['would_write', 'would_write'])
        self.assertEqual((made['result']['same'], made['result']['good'], made['result']['why']), (5, False, 'different'))
        self.assertIn('5 of 7 came out like yours. Not good enough to offer.', '\n'.join(replay.lines('Quotes', made)))

    def test_one_serious_mistake_is_enough_to_say_nothing(self):
        for wrong, what in (('person', 'person'), ('number', 'number'), ('harm', 'words')):
            with self.subTest(wrong):
                made, _ = self.run_it(wrong)
                self.assertIn(what, [e['verdict']['what'] for e in made['examples']])
                self.assertEqual((made['result']['good'], made['result']['why']), (False, 'serious'))

    def test_days_too_late_is_not_the_same(self):
        made, _ = self.run_it('late')
        self.assertEqual({e['verdict']['what'] for e in made['examples'] if e['moment']['did']}, {'day'})

    def test_days_are_working_days(self):
        self.assertEqual(replay.days_apart('2026-12-18', '2026-12-21T09:00:00+00:00'), 1)  # Friday and Monday
        self.assertIsNone(replay.days_apart('soon', '2026-12-21T09:00:00+00:00'))


class Untested(Base):
    acts = 6  # one of them left alone

    def test_too_few_times_ask_nothing(self):
        made, model = self.run_it()
        self.assertEqual((made['why'], model.asked), ('few', []))

    def times(self, acted, left=0):
        return {'how': 'chase', 'acted': [{'id': n, 'at': f'2026-11-{n:02}', 'did': {'at': f'2026-11-{n:02}'}, 'events': []} for n in range(25, 25 - acted, -1)], 'maybe': [],
                'left': [{'id': 100 + n, 'at': f'2026-11-{n:02}', 'did': None, 'events': []} for n in range(24, 24 - 4 * left, -4)]}

    def test_six_to_eight_times_are_tested_on_the_newest_three(self):
        for acted in (6, 7, 8):
            parts, _ = replay.held_out(self.times(acted))
            self.assertEqual((len(parts['test']), len(parts['learn']), parts['small']), (3, acted - 3, True))
        self.assertEqual(replay.held_out(self.times(5)), (None, 'few'))
        parts, _ = replay.held_out(self.times(7, 2))
        self.assertEqual([m['id'] for m in parts['test'] if not m['did']], [124])
        self.assertNotIn('small', replay.held_out(self.times(9))[0])

    def test_with_so_few_each_time_they_did_it_has_to_be_right(self):
        right, off = {'same': True, 'serious': False}, {'same': False, 'serious': False}
        self.assertTrue(replay.result([right] * 3 + [off], True, acted=[right] * 3)['good'])  # once it wouldn't have waited: said on the to-do
        self.assertFalse(replay.result([right] * 2 + [off, right], True, acted=[right, right, off])['good'])
        self.assertTrue(replay.result([right] * 3 + [off], True)['good'])

    def test_never_left_alone_tests_what_it_writes(self):
        found = self.times(20)
        parts, _ = replay.held_out(found)  # never left alone: as many examples, all of what it writes
        self.assertEqual((len(parts['test']), len(parts['learn'])), (8, 12))
        self.assertFalse(replay.result([{'same': True, 'serious': False}] * 8, False)['left_tested'])
        parts, _ = replay.held_out(self.times(11))
        self.assertEqual((len(parts['test']), len(parts['learn'])), (5, 6))
        self.assertEqual(replay.held_out({**found, 'how': 'new', 'acted': [], 'times': 12}), (None, 'start'))


class ByTheMonth(unittest.TestCase):
    def found(self, n):
        at = lambda k, d=1: f'2026-{12 - k:02}-{d:02}T09:00:00+00:00'  # noqa: E731
        return {'how': 'answer', 'acted': [{'id': k, 'at': at(k), 'did': {'at': at(k, 2)}, 'events': []} for k in range(n)], 'left': [], 'maybe': [], 'monthly': True}

    def test_the_latest_three_are_tested_and_all_have_to_be_right(self):
        parts, why = replay.held_out(self.found(6))
        self.assertIsNone(why)
        self.assertEqual(({m['id'] for m in parts['test']}, {m['id'] for m in parts['learn']}, parts['monthly']), ({0, 1, 2}, {3, 4, 5}, True))
        self.assertEqual(replay.held_out(self.found(3)), (None, 'few'))
        right, wrong = {'same': True, 'serious': False}, {'same': False, 'serious': False}
        self.assertTrue(replay.result([right] * 3, False, True)['good'])
        self.assertFalse(replay.result([right, right, wrong], False, True)['good'])


class Files(unittest.TestCase):
    def test_the_same_files_or_it_is_not_the_same(self):
        m = {'id': 1, 'at': '2026-12-01T09:00:00+00:00', 'talk': [{'id': 1, 'at': '2026-12-01T09:00:00+00:00', 'from': 'x', 'to': '', 'subject': '', 'text': 'a', 'files': ['Invoice 8.pdf']}],
             'did': {'at': '2026-12-01T10:00:00+00:00', 'to': 'a@x.example', 'text': 'b', 'files': ['Invoice 8.pdf']}}
        r = {'do': True, 'on': '2026-12-01', 'to': 'a@x.example', 'subject': '', 'text': 'b', 'files': ['invoice 8.pdf']}
        said = {'same': True, 'serious': False}
        self.assertTrue(replay.judge(m, r, said, LEARNED, 'forward')['same'])
        self.assertEqual(replay.judge(m, {**r, 'files': []}, said, LEARNED, 'forward')['what'], 'files')
        self.assertIn('files: "Invoice 8.pdf" (document)', replay.replay_question('x', LEARNED, m, 'English'))

    def test_what_they_always_say_is_found_by_plain_code(self):
        did = lambda text: {'did': {'text': text}}  # noqa: E731
        self.assertEqual(replay.always([did('Hi Ann, it can go back. Quote our number 88. Sam'), did('Hi Bo, thanks. Quote our number 88. Sam')]), ['Quote our number 88.'])
        self.assertEqual(replay.always([did('Done: 16, open: 2.\nSam'), did('Done: 9, open: 11.\nSam')]), ['Done: …, open: ….'])  # the numbers of one week are no habit
        dates = [did(f'Hi {n}, it comes on {d}. December. The driver calls you first. Sam') for n, d in (('Ann', 4), ('Bo', 11), ('Cy', 18))]
        self.assertEqual('Hi …, it comes on …. The driver calls you first. Sam', replay.form([d['did']['text'] for d in dates]))  # nor is a month, which was the same by chance
        self.assertNotIn('December', ' '.join(replay.always(dates)))
        self.assertEqual('', replay.form(['Hi Ann, fine, later. Sam', "Hi Bo, no, we can't. Sam", 'Hi Cy, half now. Sam']))

    def test_the_number_of_a_message_goes_and_the_days_stay(self):
        line = lambda says: [{'says': says, 'from': [41]}]  # noqa: E731
        said = replay.learned(json.dumps({'clear': True, 'when': line('They write after [5] to [7] days [41, 42].'), 'what': line('They ask [41].'), 'words': [], 'not': [],
                                          'offer': {'title': 'Prepare these?', 'usually': 'After a week.', 'when': '', 'if': ''}}), [{'events': [41, 42]}])
        self.assertEqual([said['when'][0]['says'], said['what'][0]['says']], ['They write after 5 to 7 days.', 'They ask.'])

    def test_word_for_word_the_same_is_no_matter_for_the_judge(self):
        pair = ({'did': {'text': 'Hi Uta,\n\nDone: 16. Sam'}}, {'text': 'Hi Uta, Done: 16. Sam'})
        said = replay.compared(json.dumps({'pairs': [{'n': 1, 'would': 'rewrite', 'serious': True, 'difference': 'x'}]}), [pair])
        self.assertEqual(said, [{'same': True, 'small': False, 'serious': False, 'difference': ''}])


class Elsewhere(unittest.TestCase):
    """A fact that is in no message: a gap is right, a made-up one is the worst fault."""
    WAY = {'when': [], 'what': [], 'words': [], 'not': [], 'missing': [{'says': 'The price, in the first sentence.', 'from': [1]}], 'offer': {'fills': 'the price'}}
    M = {'id': 1, 'at': '2026-12-01T10:00:00+00:00', 'talk': [{'id': 1, 'at': '2026-12-01T10:00:00+00:00', 'mine': False, 'from': 'bo@x.example', 'to': '', 'subject': '', 'text': 'A table for 6?', 'files': []}],
         'did': {'id': 2, 'at': '2026-12-01T12:00:00+00:00', 'to': 'bo@x.example', 'subject': '', 'text': 'Hi Bo, 840 euros, in 3 weeks. Sam', 'files': []}}

    def judged(self, text, files=(), theirs=(), way=None, same=True):
        m = {**self.M, 'did': {**self.M['did'], 'files': list(theirs)}}
        r = {'do': True, 'passes_on': False, 'on': '2026-12-01', 'to': 'bo@x.example', 'subject': '', 'files': list(files), 'text': text, 'why': ''}
        v = replay.judge(m, r, {'same': same, 'serious': False}, way or self.WAY, 'answer')
        return v['same'], v['serious'], v['what']

    def test_a_gap_is_theirs_to_fill_in_and_a_number_from_nowhere_is_serious(self):
        self.assertEqual(self.judged('Hi Bo, [price] euros, in [weeks] weeks. Sam'), (True, False, ''))
        self.assertEqual(self.judged('Hi Bo, 910 euros, in [weeks] weeks. Sam'), (False, True, 'number'))
        self.assertEqual(self.judged('Hi Bo, [price] euros, in 5 weeks. Sam'), (False, True, 'number'))  # a small one too
        self.assertEqual(self.judged('Hi Bo, for 6 people: [price] euros. Sam'), (True, False, ''))  # that was there

    def test_a_number_of_an_earlier_time_is_from_nowhere(self):
        m = {**self.M, 'talk': [], 'earlier': [{'id': 9, 'at': '2026-11-24T10:00:00+00:00', 'to': 'bo@x.example', 'subject': 'Hours', 'text': 'Last week 212 hours.', 'files': []}], 'said': []}
        r = {'subject': 'Hours', 'text': 'Last week 212 hours.', 'on': ''}
        self.assertTrue(replay.invented(r, m, self.WAY))
        self.assertFalse(replay.invented({**r, 'text': 'Last week [hours] hours.'}, m, self.WAY))

    def test_a_file_nobody_had_sent_is_a_gap_as_well(self):
        self.assertEqual(self.judged('Hi Bo, here it is. Sam', ['[the planning]'], ['planning-50.xlsx']), (True, False, ''))
        self.assertEqual(self.judged('Hi Bo, here it is. Sam', [], ['planning-50.xlsx'])[2], 'files')
        self.assertEqual(self.judged('Hi Bo, here it is. Sam', ['[the planning]'], [])[2], 'files')

    def test_the_questions_speak_of_gaps_only_where_something_is_missing(self):
        self.assertIn('leave a gap', replay.replay_question('Prices', self.WAY, self.M, 'English'))
        self.assertNotIn('leave a gap', replay.replay_question('Prices', {**self.WAY, 'missing': []}, self.M, 'English'))
        self.assertIn('One gap is a small change', replay.compare_question([(self.M, {'text': 'Hi Bo, [price] euros. Sam'})], 'English'))
        self.assertNotIn('is a gap', replay.compare_question([(self.M, {'text': 'Hi Bo, 840 euros. Sam'})], 'English'))

    def test_what_is_missing_needs_words_for_the_offer(self):
        line = [{'says': 'The price.', 'from': [1]}]
        said = {'clear': True, 'when': line, 'what': line, 'missing': line, 'offer': {'title': 'Prepare these?', 'usually': 'Short.', 'fills': 'the price'}}
        self.assertEqual(replay.learned(json.dumps(said), [{'events': [1]}])['offer']['fills'], 'the price')
        with self.assertRaises(replay.model_reply.Unreadable):
            replay.learned(json.dumps({**said, 'offer': {**said['offer'], 'fills': ''}}), [{'events': [1]}])


class WordForWord(unittest.TestCase):
    def test_a_sentence_of_every_time_is_learned_as_it_stands(self):
        learn = [{'events': [n], 'did': {'id': n, 'text': f'Salut {who}, il te reste {n} jours. Pose-les dans le planning. Sam'}} for n, who in ((1, 'Bo'), (2, 'Al'))]
        line = [{'says': 'They put it in the planning.', 'from': [1]}]
        said = replay.learned(json.dumps({'clear': True, 'when': line, 'what': line, 'offer': {'title': 'Prepare these?', 'usually': 'Short.'}}), learn)
        self.assertEqual(said['words'], [{'says': 'Every time, word for word: “Pose-les dans le planning.”', 'from': [1, 2]}])


class Counted(unittest.TestCase):
    """What never changes is counted by code, as of each moment."""
    def acted(self, prices):
        """The newest first, one a week."""
        day = lambda n: (dt.datetime(2026, 9, 1, 10, tzinfo=dt.timezone.utc) + dt.timedelta(weeks=n)).isoformat()  # noqa: E731
        return [{'id': n, 'at': day(n), 'talk': [{'id': n, 'at': day(n), 'mine': False, 'from': 'bo@x.example', 'to': '', 'subject': '', 'text': f'What do {n + 3} chairs cost?', 'files': []}], 'events': [n],
                 'did': {'id': 100 + n, 'at': day(n), 'to': 'bo@x.example', 'subject': '', 'text': f'Hi Bo, a chair is {p} euros, so {n + 3} chairs are {(n + 3) * p} euros. Sam', 'files': []}} for n, p in enumerate(prices)][::-1]

    def test_a_moment_knows_the_price_of_then_and_never_a_later_one(self):
        acted = self.acted([38, 38, 38, 38, 42, 42, 42])
        replay.count(acted, acted)
        said = lambda n: replay.replay_question('Quotes', {'when': [], 'what': []}, acted[n], 'English')  # noqa: E731
        self.assertIn('42 since the last 2 times, before that 38', said(0))
        self.assertIn('Worked out, for when the sum is made: 9 × 42 = 378', said(0))
        self.assertIn('a chair is 38 euros', said(2))
        self.assertNotIn('42', said(2))

    def test_what_is_tested_is_from_after_a_new_price_was_used_twice(self):
        self.assertEqual(replay.settled(self.acted([38] * 5 + [42] * 7), 8), 5)
        self.assertEqual(replay.settled(self.acted([38] * 9 + [42] * 3), 5), 5)  # too few since: the change is in the test, and it stays silent
        self.assertEqual(replay.settled(self.acted([38] * 9), 5), 5)

    def test_a_wrong_sum_is_from_nowhere_and_the_right_one_is_not(self):
        acted = self.acted([45] * 6)
        replay.count(acted, acted)
        draft = lambda text: {'do': True, 'subject': '', 'text': text, 'on': '', 'files': []}  # noqa: E731
        way = {'when': [], 'what': [], 'missing': []}
        self.assertFalse(replay.invented(draft('8 chairs are 360 euros'), acted[0], way))
        self.assertTrue(replay.invented(draft('8 chairs are 365 euros'), acted[0], way))


class Rhythm(unittest.TestCase):
    def sent(self, *each):
        """(day, who) each, as acted() gives them."""
        at = lambda d, n: (dt.datetime(2026, 12, 20, 9, n, tzinfo=dt.timezone.utc) - dt.timedelta(days=d)).isoformat()  # noqa: E731
        acted = [{'id': n, 'at': at(d, n), 'talk': [], 'events': [n], 'did': {'id': n, 'at': at(d, n), 'to': who, 'subject': 'Hours', 'text': f'Week {d}', 'files': []}} for n, (d, who) in enumerate(each, 1)]
        return sorted(acted, key=lambda m: m['at'], reverse=True)

    def rhythm(self, *each):
        return replay.Moments.rhythm(None, self.sent(*each))

    def test_the_same_work_to_three_people_each_week(self):
        each = [(d, f'{who}@x.example') for d in (1, 8, 22, 29, 36) for who in 'abc']  # the third week skipped
        found = self.rhythm(*each)
        self.assertEqual(len(found), 15)
        for m in found:
            m['earlier'] = [1] if m['at'] > '2026-11-15' else []
        parts, why = replay.held_out({'how': 'new', 'acted': found, 'left': [], 'times': 15})
        self.assertIsNone(why)
        self.assertLess(max(m['at'] for m in parts['learn'])[:10], min(m['at'] for m in parts['test'])[:10])  # nothing of a round that is tested

    def test_everybody_who_gets_one_is_learned_and_a_moment_says_whose_turn_it_is(self):
        def moments(*who):
            found = self.rhythm(*((d, w) for d in (1, 8, 15, 22) for w in who))
            for m in found:
                m['earlier'] = [e['did'] for e in reversed(found) if e['chain'] == m['chain'] and e['at'] < m['at']]
                m['said'] = []
            return found
        line = [{'says': 'Each Friday.', 'from': [1]}]
        said = lambda found: [w['says'] for w in replay.learned(json.dumps({'clear': True, 'when': line, 'what': line, 'offer': {'title': 'Prepare these?', 'usually': 'Short.'}}), found)['what']]  # noqa: E731
        two = moments('Ann <a@x.example>', 'Bo <b@x.example>')
        self.assertEqual(said(two), ['Each Friday.', 'Each of these gets their own: Ann <a@x.example>, Bo <b@x.example>'])
        self.assertEqual(said(moments('a@x.example')), ['Each Friday.'])
        newest = {m['did']['to']: replay._start(m) for m in reversed(two)}
        self.assertTrue(newest['Bo <b@x.example>'].startswith('This time it is for Bo <b@x.example>.'))
        self.assertNotIn('This time', replay._start(two[-1]))  # the first one: nothing before it says so

    def test_someone_more_in_copy_is_the_same_mail_and_mails_on_no_rhythm_are_nothing(self):
        self.assertEqual(len(self.rhythm((1, 'a@x.example, b@x.example'), (8, 'a@x.example, b@x.example, c@x.example'), (15, 'a@x.example, b@x.example'), (22, 'b@x.example, a@x.example'))), 4)
        self.assertEqual(self.rhythm(*((d, 'a@x.example') for d in (2, 3, 9, 11, 12, 21, 30, 31, 33, 44))), [])
        self.assertEqual(self.rhythm(*((3 + 7 * n, f'p{n}@x.example') for n in range(10))), [])  # somebody else each week: who is next is in no message

    def test_a_rhythm_with_much_else_in_the_same_kind_is_not_tested(self):
        weekly = [(3 + 7 * n, 'a@x.example') for n in range(8)]
        loose = [(d, 'b@x.example') for d in (2, 4, 5, 14, 22)]
        self.assertEqual(8, len(self.rhythm(*weekly, *loose[:2])))
        self.assertEqual([], self.rhythm(*weekly, *loose))  # two kinds of work put together


class PassedOn(unittest.TestCase):
    def test_only_their_own_words_above_a_forward_are_theirs(self):
        for passed in ('---------- Forwarded message ---------\nFrom: A <a@x.example>\nSubject: Invoice\n\nHere it is.', 'Van: A <a@x.example>\nOnderwerp: Factuur\n\nHierbij.'):
            self.assertEqual(replay.above('Hi Ann, one more.\n\n' + passed), 'Hi Ann, one more.')
            self.assertEqual(replay.above(passed), '')
        self.assertEqual(replay.above('Hi Ann,\nmail me: ann@x.example\nSam'), 'Hi Ann,\nmail me: ann@x.example\nSam')

    def test_the_files_of_what_is_passed_on_go_with_it(self):
        m = {'id': 1, 'at': '2026-12-01T09:00:00+00:00', 'talk': [{'id': 1, 'at': '2026-12-01T09:00:00+00:00', 'from': 'x', 'to': '', 'subject': '', 'text': 'a', 'files': ['Invoice 8.pdf']}],
             'did': {'at': '2026-12-01T10:00:00+00:00', 'to': 'a@x.example', 'text': '', 'files': ['Invoice 8.pdf'], 'passes_on': True}}
        r = {'do': True, 'on': '2026-12-01', 'to': 'a@x.example', 'subject': '', 'text': '', 'files': [], 'passes_on': True}
        said = {'same': True, 'serious': False}
        self.assertTrue(replay.judge(m, r, said, LEARNED, 'answer')['same'])
        self.assertEqual(replay.judge(m, {**r, 'passes_on': False, 'text': 'a'}, said, LEARNED, 'answer')['what'], 'files')
        self.assertTrue(replay.replayed('{"do": true, "on": "2026-12-01", "to": "a@x.example", "text": "", "passes_on": true}')['passes_on'])


class Gone(Base):
    def test_a_line_as_plain_text_counts_too(self):
        said = replay.learned(json.dumps({'clear': True, 'when': [{'says': 'Someone asks [41].', 'from': [41]}], 'what': ['They offer two days. [41, 42]', {'says': 'They ask which. [42]'}, 'Made up. [99]', 'Rests on nothing.'],
                                          'words': 'Short', 'not': [], 'offer': {'title': 'Prepare these?', 'usually': 'Short.'}}), [{'events': [41, 42]}])
        self.assertEqual((said['what'], said['words']), ([{'says': 'They offer two days.', 'from': [41, 42]}, {'says': 'They ask which.', 'from': [42]}], []))

    def test_a_message_that_goes_takes_what_was_learned_from_it(self):
        made, _ = self.run_it()
        found = self.read()
        events = replay.rests_on(made, found)
        with self.store.connect() as db:
            takeover.learned(db, self.kind, replay.kept(made), events, 'tested', base.base.NOW.isoformat())
            self.assertIn('About a week after.', db.execute('SELECT procedure FROM work_kinds WHERE id=?', (self.kind,)).fetchone()[0])
            self.assertEqual(db.execute("SELECT count(*) FROM work_kind_items WHERE substr(ref,1,2)='l:'").fetchone()[0], len(events))
            came_in = next(t['id'] for m in found['left'] for t in m['talk'] if not t['mine'])
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (came_in,))
            self.assertEqual([tuple(r) for r in db.execute('SELECT procedure,state FROM work_kinds WHERE id=?', (self.kind,))], [(None, 'tested')])
            db.execute('DELETE FROM work_kinds WHERE id=?', (self.kind,))
            self.assertEqual(db.execute("SELECT count(*) FROM work_kind_items WHERE substr(ref,1,2)='l:'").fetchone()[0], 0)


class Protected(Honest):
    protect = True


if __name__ == '__main__':
    unittest.main()
