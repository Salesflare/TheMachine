"""Recurring work sorted into kinds (machine/routines/takeover.py, machine/app/takeover.py): one kind for many people, what plain code leaves out,
a kind that stays when a time is judged again, and nothing asked without room. All made up, no model."""
import contextlib
import datetime as dt
import json
import re
import unittest
from unittest import mock

import test_time_drains as base
import timeutil
from machine import apart
from machine.app import takeover as takeover_app
from machine.routines import drains, takeover, work_only
from machine.store import findings

ACCOUNTS = [{'id': 'w', 'email': base.ME, 'scope': 'work'}, {'id': 'home', 'email': 'sam@home.example', 'scope': 'personal'},
            {'id': 'wa', 'scope': 'personal'}, {'id': 'sl', 'scope': 'work'}]
CONFIG = {'takeover': True, 'accounts': ACCOUNTS}
WORK = ['sl', 'w']
ALL = '2026-01-01T00:00:00+00:00'


class App(takeover_app.TakeoverApp):
    """The App as far as the step needs it."""

    def __init__(self, store, model):
        self.store, self.config, self.takeover_model = store, CONFIG, model
        self.pause, self.started = None, 0

    def background_pause(self, job=None):
        return self.pause

    def background_spaced(self):
        return True

    def background_started(self):
        self.started += 1

    def routines_lock(self):
        return contextlib.nullcontext()

    def routines_now(self):
        return base.NOW


def sorts(prompt, usage=None):
    """A small model that knows quotes and invoices, and nothing else."""
    if 'helper' in prompt and '"same"' in prompt:
        return '{"same": []}'
    kinds = re.findall(r'^\d+\. (.+)$', prompt, re.M)
    out = []
    for line in re.findall(r'^\{"n".*$', prompt, re.M):
        one = json.loads(line)
        label = 'Following up on a quote' if 'quote' in line.lower() else 'Passing invoices on' if 'invoice' in line.lower() else None
        out.append({'n': one['n'], **({'kind': kinds.index(label) + 1} if label in kinds else {'new': label} if label else {'kind': 0})})
    return json.dumps({'things': out})


class Base(base.Base):
    def setUp(self):
        super().setUp()
        timeutil.pin(base.NOW)
        self.addCleanup(timeutil.pin, None)
        here = mock.patch.object(apart, 'readable', lambda store: None)  # the reading stays in this process
        here.start()
        self.addCleanup(here.stop)
        self.store.accounts = ACCOUNTS

    def chased(self, n, days_ago, what='Your quote', **meta):
        """A mail to a person of their own, and the one a week later that nobody answered in between."""
        to, thread = f'Person {n} <p{n}@firm{n}.example>', f'q{n}'
        self.sent(days_ago + 7, what, to=to, thread=thread, hour=9 + n, **meta)
        return self.sent(days_ago, f'Re: {what}', to=to, thread=thread, hour=9 + n, **meta)

    def waiting(self, most=300):
        with self.store.connect() as db:
            return takeover.waiting(db, work_only.accounts(ACCOUNTS), ALL, most)

    def group(self, model=sorts, left=1.0):
        app = App(self.store, model)
        with mock.patch.object(findings, 'left', return_value=left):
            return app.takeover_group()

    def counted(self):
        with self.store.connect() as db:
            return takeover.counted(db, base.NOW, base.TZ, WORK)

    def items(self):
        with self.store.connect() as db:
            return {r['ref']: r['kind_id'] for r in db.execute("SELECT ref,kind_id FROM work_kind_items WHERE substr(ref,1,2) IN ('e:','t:')")}


class Kept(Base):
    def test_a_time_judged_again_keeps_its_kind_and_is_not_asked_about_twice(self):
        second = self.chased(1, 10)
        self.step(config=CONFIG)
        self.group()
        before = self.items()
        self.assertNotEqual(before[f'e:{second}'], takeover.NONE)
        late = self.sent(14, 'Re: Your quote', to='Person 1 <p1@firm1.example>', thread='q1')  # older mail comes in: the one after it is judged again
        self.step(now=base.NOW + dt.timedelta(days=1), config=CONFIG)
        self.assertEqual({r: k for r, k in self.items().items() if r in before}, before)
        self.assertEqual([i['ref'] for i in self.waiting()['items']], [f'e:{late}'])

    def test_one_that_is_nothing_any_more_lets_go_of_its_kind(self):
        self.sent(20, 'Lunch', thread='c')
        chase = self.sent(12, 'Re: Lunch', thread='c')
        self.step(config=CONFIG)
        with self.store.connect() as db:
            self.assertEqual(takeover.keep(db, {f'e:{chase}': ('new', 'Lunch')}), (1, 1))
            drains.keep(db, {'judged': {f'e:{chase}': None}, 'mark': {'event_id': 9, 'move_id': 0, 'use_id': 0}, 'done': True}, '2026-12-21', base.NOW)
        self.assertNotIn(f'e:{chase}', self.items())


class LeftOut(Base):
    def test_what_plain_code_can_tell_never_reaches_a_model(self):
        ours = self.sent(3, 'Your quote', **{'message-id': '<sent-by-us@x>'})
        kept = self.sent(4, 'Your offer')
        auto = self.sent(5, 'Away', auto_submitted='auto-replied')
        blast = [self.sent(8, 'We moved', to=f'P{n} <p{n}@f{n}.example>') for n in range(6)]
        with self.store.connect() as db:
            db.execute("INSERT INTO action_effects(job_id,suggestion_id,at,kind,rfc_message_id) VALUES('j','s',?,'email','<sent-by-us@x>')", ((base.NOW - dt.timedelta(days=3)).isoformat(),))
        self.step(config=CONFIG)
        found = self.waiting()
        self.assertEqual({i['ref'] for i in found['items']}, {f'e:{kept}'})
        self.assertLessEqual({f'e:{i}' for i in (ours, *blast)}, set(found['out']))
        self.assertNotIn(f'e:{auto}', found['out'])  # never counted to begin with

    def test_a_question_says_what_was_asked(self):
        self.got(9, 'VAT number', 'v')
        self.sent(8, 'Re: VAT number', thread='v')
        self.step(config=CONFIG)
        asked = []
        self.group(lambda prompt, usage=None: asked.append(prompt) or sorts(prompt))
        self.assertEqual(len(asked), 1)
        self.assertIn('"before": "secret words"', asked[0])


class WorkOnly(Base):
    """Nothing of a Personal, mixed or unplaced side is read, sorted, kept, counted or offered."""
    BOTH = {'takeover': True, 'time_drains': True, 'accounts': ACCOUNTS}

    def todos(self):
        """{what: a to-do done four weeks in a row, by the sides it has}, the newest of each."""
        out = {}
        for name, accounts, area in (('work', ['w', 'sl'], None), ('personal', ['home'], None), ('mixed', ['w', 'home'], None), ('mixed the other way', ['home', 'w'], None),
                                     ('pinned', ['w'], 'personal'), ('gone', ['w', 'no-such-connection'], None), ('none', [], None)):
            for d in (29, 22, 15, 8):
                out[name] = self.done(d, f'Invoices {name}')
                with self.store.connect() as db:
                    db.execute('UPDATE suggestions SET account_ids=?,area=? WHERE id=?', (json.dumps(accounts), area, out[name]))
        return out

    def everything(self):
        for account in ('w', 'home', 'wa', 'unplaced'):
            for d in (28, 21, 14, 7):
                self.sent(d, f'Invoices of {account}', to=f'Desk <desk@{account}.example>', account=account)
        return self.todos()

    def test_only_work_is_counted_when_this_alone_is_on(self):
        todos = self.everything()
        self.step(config=CONFIG)
        self.assertEqual({r['account_id'] for r in self.rows()}, {'w'})
        self.assertEqual([r['suggestion_id'] for r in self.rows() if r['suggestion_id'] in todos.values()], [todos['work']])

    def test_what_is_counted_for_both_sides_is_read_from_work_only(self):
        todos = self.everything()
        self.step(config=self.BOTH)
        self.assertEqual({r['account_id'] for r in self.rows()}, {'w', 'home', 'wa', 'unplaced', ''})
        found = self.waiting()
        self.assertEqual((len(found['items']), found['out']), (8, []))  # four mails, four to-dos
        self.assertIn(f"t:{todos['work']}", [i['ref'] for i in found['items']])
        asked = []
        self.group(lambda prompt, usage=None: asked.append(prompt) or sorts(prompt))
        said = '\n'.join(line for p in asked for line in re.findall(r'^\{"n".*$', p, re.M))
        self.assertIn('Invoices work', said)
        for other in ('home', 'of wa', 'unplaced', 'personal', 'mixed', 'pinned', 'gone', 'Invoices none'):
            self.assertNotIn(other, said)
        self.assertEqual(len(self.items()), 8)  # the rest isn't even noted as looked at
        with self.store.connect() as db:
            self.assertEqual({r[0] for r in db.execute('SELECT area FROM work_kinds')}, {'work'})
            self.assertEqual(takeover.report(db, base.NOW, base.TZ, WORK)['waiting'], 0)
        self.assertEqual(sum(k['over'] for k in self.counted()), 8)

    def test_a_to_do_out_of_a_personal_message_is_no_work_after_a_move(self):
        todo, message = self.done(5, 'Invoices'), self.sent(6, 'Invoices', account='home')
        with self.store.connect() as db:
            self.assertTrue(work_only.todo(db, todo))
            db.execute('UPDATE suggestions SET event_ids=? WHERE id=?', (json.dumps([message]), todo))
            self.assertFalse(work_only.todo(db, todo))

    def test_a_kind_an_older_version_sorted_as_personal_is_left_alone(self):
        ids = [self.sent(d, 'Hours') for d in (21, 14, 7)]
        self.step(config=CONFIG)
        with self.store.connect() as db:
            takeover.keep(db, {f'e:{i}': ('new', 'Hours') for i in ids})
            db.execute("UPDATE work_kinds SET area='personal'")
            was = dict(db.execute('SELECT * FROM work_kinds').fetchone())
        asked = []
        self.group(lambda prompt, usage=None: asked.append(prompt) or sorts(prompt))
        self.assertEqual((asked, self.counted()), ([], []))
        with self.store.connect() as db:
            self.assertEqual(dict(db.execute('SELECT * FROM work_kinds').fetchone()), was)

    def test_a_connection_that_becomes_personal_takes_its_kinds_out_of_sight(self):
        ids = [self.sent(d, 'Hours') for d in (21, 14, 7)]
        self.step(config=CONFIG)
        with self.store.connect() as db:
            takeover.keep(db, {f'e:{i}': ('new', 'Hours') for i in ids})
            self.assertEqual(len(takeover.shown_kinds(db, WORK)), 1)
            self.assertEqual(takeover.shown_kinds(db, ['sl']), [])  # its name came from there
            self.assertEqual(takeover.counted(db, base.NOW, base.TZ, ['sl']), [])
            self.assertEqual(takeover.counted(db, base.NOW, base.TZ, []), [])

    def test_a_connection_that_becomes_work_is_counted_from_then_on(self):
        self.sent(7, 'Hours', account='home')
        self.step(config=CONFIG)
        self.assertEqual(self.rows(), [])
        self.step(config={**CONFIG, 'accounts': [{**a, 'scope': 'work'} for a in ACCOUNTS]}, now=base.NOW + dt.timedelta(days=1))
        self.assertEqual([r['account_id'] for r in self.rows()], ['home'])

    def test_the_count_for_both_sides_gets_all_of_it_when_it_goes_on_later(self):
        self.sent(7, 'Hours', account='home')
        self.step(config=CONFIG)
        self.step(config={'time_drains': True, 'accounts': ACCOUNTS}, now=base.NOW + dt.timedelta(days=1))
        self.assertEqual([r['account_id'] for r in self.rows()], ['home'])


class Kinds(Base):
    def test_the_same_work_for_many_people_is_one_kind(self):
        for n in range(8):
            self.chased(n, 3 + 5 * n)
        self.sent(4, 'Holiday plans')
        self.step(config=CONFIG)
        self.group()
        found = self.counted()
        self.assertEqual([(k['label'], k['times'] >= 8, k['people'], k['way']) for k in found], [('Following up on a quote', True, 8, {'how': 'comes'})])
        self.assertEqual(self.waiting(), {'items': [], 'out': []})

    def way(self, *days, kind='sent', who=None, about=None, at=lambda n: (10, n * 7)):
        """The way work comes back that was done so many days ago, and why not."""
        times = [(base.NOW.replace(hour=at(n)[0], minute=at(n)[1] % 60) - dt.timedelta(days=d), who or f'p{n}', about or f'thread_id:{n}', kind) for n, d in enumerate(days)]
        return takeover.way(times, base.NOW)

    def test_each_limit_says_why_it_stays_silent(self):  # the 21st is a Monday
        self.assertEqual(self.way(3, 8, 20, 29), ({'how': 'comes'}, None))  # four times in three weeks
        self.assertEqual(self.way(3, 8, 20), (None, 'few'))
        self.assertEqual(self.way(3, 4, 5, 5), (None, 'few'))  # one busy week
        self.assertEqual(self.way(40, 48, 60, 69), (None, 'ended'))
        self.assertEqual(self.way(3, 8, 20, 29, at=lambda n: (9, 0)), ({'how': 'comes'}, None))  # always at nine sharp: a person who schedules it
        self.assertEqual(self.way(3, 8, 20, 29, kind='reply', who='a', about='thread_id:1'), (None, 'talk'))  # one mail conversation that goes on
        self.assertEqual(self.way(3, 8, 20, 29, kind='reply', who='a', about='chat_id:1'), ({'how': 'comes'}, None))  # asked again and again in a chat
        self.assertEqual(self.way(3, 8, 20, 29, kind='forward', who='a')[1], None)  # each invoice to one accountant

    def mails(self, *texts, hour=18, minutes=(0, 0, 0, 0), **meta):
        """One mail a week, sent at these minutes; what becomes of them as one kind."""
        ids = [self.sent(7 + 7 * n, 'The plan', thread=f'p{n}', hour=hour, **meta) for n in range(len(texts))]
        with self.store.connect() as db:
            for i, text, minute in zip(ids, texts, minutes):
                db.execute("UPDATE events SET body=?,occurred_at=replace(occurred_at,':00:00',?) WHERE id=?", (text, f':{minute:02}:00', i))
        self.step(config=CONFIG)
        with self.store.connect() as db:
            takeover.keep(db, {f'e:{i}': ('new', 'The plan') for i in ids})
        return [(k['way'] and k['way']['how'], k['silent']) for k in self.counted()]

    def test_scheduled_mail_is_a_persons(self):
        self.assertEqual(self.mails(*(f'Hi Ann, {n} boxes on Thursday. Sam' for n in range(4))), [('rhythm', None)])

    def test_the_same_words_at_the_same_minute_are_a_programs(self):
        self.assertEqual(self.mails(*['The backup is done.'] * 4), [(None, 'program')])

    def test_the_same_words_at_other_minutes_are_a_persons(self):
        self.assertEqual(self.mails(*['The sheet is attached. Sam'] * 4, minutes=(3, 11, 26, 40)), [('rhythm', None)])

    def test_what_a_mailing_tool_sent_is_left_out(self):
        self.sent(3, 'News', list_unsubscribe=True)
        self.step(config=CONFIG)
        self.assertEqual((self.waiting()['items'], len(self.waiting()['out'])), ([], 1))

    def test_the_log_says_why_it_stays_silent_in_numbers_only(self):
        for n in range(3):
            self.sent(40 + 9 * n, 'Quote for the kitchen', to=f'P{n} <p{n}@f{n}.example>', hour=9 + n)
        self.sent(50, 'Dinner')
        self.step(config=CONFIG)
        with self.assertLogs('personal-assistant', 'INFO') as log:
            self.group()
        said = '\n'.join(log.output)
        self.assertIn('takeover sort asked=4 known=0 new=3 names=1 none=1 unread=0', said)
        self.assertIn("takeover round {'kinds': 1, 'few': 1}", said)
        for word in ('kitchen', 'Dinner', 'Following', 'example'):
            self.assertNotIn(word, said)

    def test_a_fixed_weekly_rhythm_needs_three_times(self):
        found, _ = self.way(4, 11, 18)  # three Thursdays
        self.assertEqual(found, {'how': 'rhythm', 'rule': {'unit': 'week', 'n': 1}, 'next': '2026-12-24', 'at': '09:07'})
        self.assertEqual(self.way(4, 12, 18)[0]['next'], '2026-12-24')  # once on a Wednesday
        self.assertEqual(self.way(4, 11)[1], 'few')
        self.assertEqual(self.way(4, 11, 15, 18)[0], {'how': 'comes'})  # something in between: no fixed rhythm
        self.assertEqual(self.way(4, 18, 32)[1], 'few')  # every two weeks: four times
        self.assertEqual(self.way(4, 18, 32, 46)[0]['rule'], {'unit': 'week', 'n': 2})
        self.assertEqual(self.way(25, 32, 39)[1], 'few')  # it ended
        self.assertEqual(self.way(8, 15, 22)[0]['next'], '2026-12-20')  # left out yesterday: still time to make it up
        self.assertEqual(self.way(0, 7, 14)[0]['next'], '2026-12-28')  # done by hand today

    def test_answers_wait_for_what_they_answer_also_when_it_came_each_week(self):
        self.assertEqual(self.way(4, 11, 18, kind='reply'), ({'how': 'comes'}, None))
        self.assertEqual(self.way(4, 11, 18, kind='forward', who='a')[0], {'how': 'comes'})
        self.assertEqual(self.way(4, 11, 18, kind='reply', about='thread_id:1'), (None, 'talk'))

    def test_each_month_four_times(self):
        self.assertEqual(self.way(20, 50, 81)[1], 'few')
        found = self.way(20, 50, 81, 111)[0]  # the 1st of December, 1 November, 1 October and 1 September
        self.assertEqual((found['rule'], found['next']), ({'unit': 'month', 'n': 1}, '2027-01-01'))
        self.assertEqual(self.way(21, 51, 82, 112)[0]['next'], '2026-12-31')  # its last day, each time

    def test_a_machine_that_counted_before_looks_a_year_back_once(self):
        long_ago = self.sent(300, 'Hours')
        with self.store.connect() as db:
            db.execute("INSERT INTO time_drain_mark(id,event_id,move_id,use_id,day) VALUES(1,?,0,0,'2026-01-01')", (long_ago + 1000,))
        self.step(config={**base.CONFIG, **CONFIG})
        with self.store.connect() as db:
            self.assertTrue(db.execute('SELECT 1 FROM time_drain_times WHERE ref=?', (f'e:{long_ago}',)).fetchone())

    def test_four_months_in_a_row_come_back_too(self):
        month = lambda *days: takeover.monthly([base.NOW - dt.timedelta(days=d) for d in days], base.NOW)  # noqa: E731
        self.assertTrue(month(5, 36, 66, 97))
        self.assertTrue(month(5, 7, 36, 38, 40, 66, 97))  # a month's work in more than one mail
        self.assertFalse(month(5, 36, 66))  # three times
        self.assertFalse(month(5, 23, 41, 59))  # every two and a half weeks
        self.assertFalse(month(5, 66, 97, 127))  # a month left out
        self.assertFalse(month(50, 81, 111, 142))  # it ended
        self.assertFalse(month(3, 5, 8, 11))  # one busy week

    def test_every_two_or_three_weeks_comes_back_too_while_it_goes_on(self):
        on = lambda *days: takeover.still_on([base.NOW - dt.timedelta(days=d) for d in days], base.NOW)  # noqa: E731
        self.assertTrue(on(30, 47, 65, 82, 100, 118))  # every two and a half weeks: 30 days ago is once left out
        self.assertFalse(on(40, 57, 75, 92, 110, 128))
        self.assertTrue(on(14, 15, 16, 17))
        self.assertFalse(on(15, 16, 17, 18))
        for n in range(6):
            self.sent(4 + 21 * n, 'Your quote', to=f'P{n} <p{n}@f{n}.example>', hour=9 + n)
        self.step(config=CONFIG)
        self.group()
        found, = self.counted()
        self.assertEqual((found['way'], found['over'], found['times']), ({**found['way'], 'how': 'rhythm', 'rule': {'unit': 'week', 'n': 3}}, 6, 3))  # drains goes on showing 56 days

    def test_a_busy_spell_that_ended_does_not(self):
        for n in range(7):
            self.chased(n, 60 + 4 * n)
        self.step(config=CONFIG)
        self.group()
        self.assertEqual([k for k in self.counted() if k['way']], [])

    def test_a_to_do_ticked_off_after_its_mail_is_no_second_time(self):
        asked = self.got(3, 'Invoice 7', 'i')
        mail = self.sent(3, 'Re: Invoice 7', thread='i')
        todo = self.done(3, 'Send invoice 7')
        with self.store.connect() as db:
            db.execute('INSERT INTO ref_suggestion_events(suggestion_id,ref) VALUES(?,?)', (todo, asked))
        self.step(config=CONFIG)
        with self.store.connect() as db:
            takeover.keep(db, {f'e:{mail}': ('new', 'Invoices'), f't:{todo}': ('new', 'Invoices')})
        self.assertEqual([k['times'] for k in self.counted()], [1])

    def test_two_names_for_one_work_are_joined_but_never_one_already_prepared(self):
        refs = [f'e:{self.sent(n, f"Thing {n}")}' for n in range(1, 4)]
        self.step(config=CONFIG)
        with self.store.connect() as db:
            takeover.keep(db, {ref: ('new', f'Kind {n}') for n, ref in enumerate(refs)})
            kinds = takeover.shown_kinds(db, WORK)
            db.execute("UPDATE work_kinds SET procedure='{}' WHERE id=?", (kinds[2][0],))
            groups = takeover.join_parse('{"same": [[1, 2, 3], [2, 9], ["x"]]}', kinds)
            self.assertEqual(groups, [[k for k, _ in kinds]])
            self.assertEqual(takeover.join(db, groups), 1)
            self.assertEqual({k for k, _ in takeover.shown_kinds(db, WORK)}, {kinds[0][0], kinds[2][0]})
        self.assertEqual(sorted(self.items().values()).count(kinds[0][0]), 2)


class Rounds(Base):
    def test_the_first_round_then_a_week_of_rest(self):
        self.chased(1, 3)
        self.step(config=CONFIG)
        self.assertEqual(self.group(), 2)
        with self.store.connect() as db:
            self.assertEqual(takeover.turn(db, base.NOW + dt.timedelta(days=6)), 0)
            self.assertEqual(takeover.turn(db, base.NOW + dt.timedelta(days=7)), takeover.WEEKLY)

    def test_an_answer_nobody_can_read_leaves_everything_waiting(self):
        self.chased(1, 3)
        self.step(config=CONFIG)
        self.assertEqual(self.group(lambda prompt, usage=None: 'sorry'), 0)
        self.assertEqual(len(self.waiting()['items']), 2)
        with self.store.connect() as db:
            self.assertEqual([takeover.parse(r, [{'ref': 'a'}], [('k', 'Quotes')]) for r in (
                '{"things":[{"n":1,"new":" quotes "}]}', '{"things":[{"n":2,"kind":1}]}', '{"things":[{"n":1,"kind":5}]}')], [{'a': 'k'}, {}, {}])

    def test_nothing_goes_without_money_or_while_other_work_goes_first(self):
        self.chased(1, 3)
        app = App(self.store, sorts)
        with mock.patch.object(findings, 'left', return_value=1.0), mock.patch.object(app, 'takeover_group') as group:
            self.assertFalse(app.takeover_step())  # not counted yet
            self.step(config=CONFIG)
            app.pause = {'window': 'week'}
            self.assertFalse(app.takeover_step())
            app.pause = None
            with mock.patch.object(findings, 'left', return_value=0.0):
                self.assertFalse(app.takeover_step())
            self.assertTrue(app.takeover_step())
            app._takeover_thread.join(5)
        group.assert_called_once_with()

    def test_what_a_question_took_leaves_the_purse(self):
        self.chased(1, 3)
        self.step(config=CONFIG)

        def model(prompt, usage):
            usage.append({'model': 'small', 'input': 900, 'cached': 100, 'output': 50})
            return sorts(prompt)
        with mock.patch.object(findings, 'spend') as spend:
            self.group(model)
        self.assertEqual(spend.call_args.args[2:], (1000, 50, 'small'))


class Again(Base):
    """What was set aside is looked at once more, together (takeover.set_aside)."""

    def test_what_was_missed_lands_in_its_kind_and_three_alike_become_one(self):
        quotes = [self.chased(n, 3 + 5 * n) for n in range(7)]
        keys = [self.sent(3 + n, 'Lending the key', to=f'Q{n} <q{n}@other{n}.example>') for n in range(3)]
        odd = [self.sent(9, 'Holiday plans'), self.sent(12, 'The dog')]
        self.step(config=CONFIG)
        seen = []

        def model(prompt, usage=None):
            if 'looked at before' not in prompt:
                found = json.loads(sorts(prompt))
                for one in found.get('things', []) if len(re.findall(r'^\{"n"', prompt, re.M)) else []:
                    if one['n'] == 2 and not seen:
                        one.clear()
                        one.update(n=2, kind=0)  # missed in between the others
                return json.dumps(found)
            seen.append(prompt)
            kinds, lines = re.findall(r'^\d+\. (.+)$', prompt, re.M), [json.loads(x) for x in re.findall(r'^\{"n".*$', prompt, re.M)]
            return json.dumps({'things': [{'n': x['n'], **({'new': 'Lending the key'} if 'key' in x['subject'] else {'kind': kinds.index('Following up on a quote') + 1} if 'quote' in x['subject'] else {'new': 'A one-off'})} for x in lines]})
        self.group(model)
        items = self.items()
        self.assertEqual(len(seen), 1)
        self.assertEqual(len({items[f'e:{i}'] for i in quotes}), 1)
        self.assertEqual(len({items[f'e:{i}'] for i in keys}), 1)
        self.assertEqual({items[f'e:{i}'] for i in odd}, {takeover.NONE})  # two names of one each are no kind


class Check(unittest.TestCase):
    """A kind's times looked at together (takeover.check)."""
    kind = {'id': 'k', 'label': 'Telling where a bicycle is', 'items': [{'ref': f'e:{n}', 'what': 'reply', 'subject': 's', 'words': 'w'} for n in range(1, 6)]}

    def read(self, *kinds):
        return takeover.check_parse(json.dumps({'things': [{'n': n, **k} for n, k in enumerate(kinds, 1)]}), self.kind)

    def test_what_is_not_that_work_goes_and_the_rest_stays(self):
        way = {'new': 'Giving directions to the workshop'}
        found = self.read(way, way, way, {'kind': 1}, {'kind': 0})
        self.assertEqual(found, {**{f'e:{n}': ('new', way['new']) for n in (1, 2, 3)}, 'e:5': takeover.NONE})
        self.assertEqual(self.read(*[{'kind': 1}] * 5), {})

    def test_first_messages_and_their_reminders_are_two_kinds(self):
        items = [{'ref': f'e:{n}', 'what': 'chase' if n % 2 else 'sent', 'subject': 's', 'words': 'w'} for n in range(1, 7)]
        kind = {**self.kind, 'label': 'Planning a service', 'items': items, 'again': ['e:1', 'e:3', 'e:5', 'e:99']}
        self.assertEqual([i['ref'] for i in takeover.reminders(kind)], ['e:1', 'e:3', 'e:5'])
        self.assertEqual(takeover.reminders({**kind, 'items': items[:5]}), [])
        answer = lambda label: json.dumps({'things': [{'n': n, 'new': label} for n in (1, 2, 3)]})  # noqa: E731
        self.assertEqual(takeover.remind_parse(answer('Following up on a service'), kind), {ref: ('new', 'Following up on a service') for ref in kind['again']})
        self.assertEqual(takeover.remind_parse(answer('planning a service'), kind), {})

    def test_an_answer_that_throws_everything_out_says_nothing(self):
        self.assertEqual(self.read(*[{'kind': 0}] * 5), {})


class Gone(Base):
    """A name and what was learned go with the message they came from, whether its time is still counted or not."""

    def made(self):
        asked = self.got(4, 'The Falcon tender', 'i')
        mails = [self.sent(3, 'Re: The Falcon tender', thread='i'), self.sent(9, 'Another tender')]
        self.step(config=CONFIG)
        with self.store.connect() as db:
            takeover.keep(db, {f'e:{mails[0]}': ('new', 'Falcon tenders')}, [{'ref': f'e:{mails[0]}', 'after': asked}])
            kind = db.execute('SELECT id FROM work_kinds').fetchone()[0]
            takeover.keep(db, {f'e:{mails[1]}': kind})
            db.execute("UPDATE work_kinds SET procedure='{}',state='declined'")
        return kind, asked, mails

    def row(self):
        with self.store.connect() as db:
            r = db.execute('SELECT label,procedure,state FROM work_kinds').fetchone()
            return tuple(r) if r else None

    def delete(self, event):
        with self.store.connect() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (event,))

    def age(self, event):
        with self.store.connect() as db:
            db.execute('DELETE FROM time_drain_times WHERE ref=?', (f'e:{event}',))

    def test_deleted_while_it_is_counted(self):
        self.delete(self.made()[2][0])
        self.assertEqual(self.row(), (None, None, 'declined'))  # a no stays a no

    def test_grown_old_first_and_deleted_later(self):
        first = self.made()[2][0]
        self.age(first)
        self.assertEqual(self.row(), ('Falcon tenders', '{}', 'declined'))
        self.delete(first)
        self.assertEqual(self.row(), (None, None, 'declined'))

    def test_deleted_first_and_its_time_gone_later(self):
        first = self.made()[2][0]
        self.delete(first)
        self.age(first)
        self.assertEqual(self.row(), (None, None, 'declined'))

    def test_the_question_it_answered_counts_too_and_another_time_does_not(self):
        _, asked, mails = self.made()
        self.delete(mails[1])
        self.assertEqual(self.row()[0], 'Falcon tenders')
        self.delete(asked)
        self.assertIsNone(self.row()[0])

    def test_it_is_named_again_from_what_is_left(self):
        kind, _, mails = self.made()
        self.delete(mails[0])
        self.group(lambda prompt, usage=None: '{"things": [{"n": 1, "new": "Tenders"}]}' if 'Another tender' in prompt else '{"same": []}')
        self.assertEqual(self.row()[0], 'Tenders')
        self.delete(mails[1])
        self.assertIsNone((self.row() or (None,))[0])


class Protected(Kinds):
    protect = True


class ProtectedWorkOnly(WorkOnly):
    protect = True


class Shown(Base):
    def test_assistant_drains_lists_the_kinds_first(self):
        for n in range(8):
            self.chased(n, 3 + 5 * n)
        self.step(config=CONFIG)
        self.group()
        with self.store.connect() as db:
            said = takeover.lines(takeover.report(db, base.NOW, base.TZ, WORK))
        self.assertRegex(said[1], r'^\* +\d+ times in \d weeks, 8 people, last 2026-12-18  Following up on a quote: when something starts it$')
        self.assertEqual(takeover.lines({'kinds': [], 'waiting': 0, 'none': 0}), [])


if __name__ == '__main__':
    unittest.main()
