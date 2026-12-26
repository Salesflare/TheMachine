"""The day's prepared-ahead room (machine/store/ahead_budget.py): pressing work may take all of it, other work a part
by how often the owner uses drafts ahead of its kind of signal, more for a person asking directly. Data stored as the
Machine stores it (Store.suggest, decisions), no model."""
import datetime as dt
import io
from pathlib import Path
import tempfile
import time
import unittest
from unittest.mock import patch

import machine.app.ahead_hold as app_hold
import machine.config as machine_config
import machine.main as machine_main
from machine.store import ahead_budget
from machine import timeutil


class Cap(unittest.TestCase):
    def test_room_by_pressing_use_and_asks(self):
        cases = {  # (per_day, pressing, share, asked): cap
            (24, True, None, False): 24,   # pressing: all of it
            (24, True, 0.0, False): 24,    # whatever its kind's use
            (24, False, None, False): 10,  # no history yet: the room before the cap was raised
            (24, False, None, True): 15,
            (24, False, 0.9, False): 16,   # a kind the owner uses
            (24, False, 0.9, True): 18,    # never into the held part
            (24, False, 0.2, False): 4,    # a kind whose drafts mostly go unused
            (24, False, 0.0, False): 0,
            (10, False, None, False): 4,   # a smaller cap keeps its quarter for pressing work
            (1, False, None, False): 1,    # a small cap holds nothing back
            (0, True, None, False): 0,
        }
        for (per_day, pressing, share, asked), want in cases.items():
            self.assertEqual(ahead_budget.cap(per_day, pressing, share, asked), want, (per_day, pressing, share, asked))

    def test_room_from_the_config(self):
        self.assertEqual(ahead_budget.day_room({}), 24)
        self.assertEqual(ahead_budget.day_room({'prepare_ahead_per_day': 5}), 5)
        self.assertEqual(ahead_budget.day_room({'prepare_ahead': False, 'prepare_ahead_per_day': 5}), 0)


class IncludedRoom(unittest.TestCase):
    NOW = 1_000_000_000.0

    def budget(self, used, drafts_used=0.0, cap=10.0, days=20):
        return {'used': used, 'drafts_used': drafts_used, 'cap': cap, 'resets_at': self.NOW + days * 86400}

    def test_paced_from_what_is_left_of_the_month(self):
        room = lambda budget, drafts=0, idle=0.0, pending=0: ahead_budget.included_room(budget, drafts, pending, idle, self.NOW)
        self.assertEqual(room(self.budget(0, days=2)), 2)               # $4 for drafts over 2 days at $0.75: 2 a day
        self.assertEqual(room(self.budget(0, 2.0, days=2), drafts=20), 20)  # measured $0.10 a draft: 20
        self.assertEqual(room(self.budget(7.0, days=20)), 0)           # one every 12.5 days, and one just started
        self.assertEqual(room(self.budget(7.0, days=20), idle=13), 1)  # ... after that long one more
        self.assertEqual(room(self.budget(9.0, days=20), idle=99), 0)  # near the cap: one would take more than the share
        self.assertEqual(room(self.budget(10.0)), 0)                   # used up
        self.assertEqual(room(self.budget(12.0)), 0)
        self.assertEqual(room(None), 0)                                # not known: none
        self.assertEqual(room(self.budget(0.0, cap=0)), 0)             # a cap of 0: the control plane lets nothing through
        self.assertEqual(room(self.budget(0, days=0.5)), 5)            # the last day counts as one
        self.assertEqual(room(self.budget(0, days=0)), 0)              # a month that reset since it was asked: none
        self.assertEqual(room(self.budget(2.0, days=1)), 4)            # $8 left, $3.20 for drafts at $0.75
        self.assertEqual(room(self.budget(2.0, days=1), pending=4), 2)  # four started since it was asked: their cost kept aside

    def test_drafts_ahead_never_use_up_the_month(self):
        """A month of drafts ahead at the paced room, each costing what was assumed: a day's drafts never take more than
        their share of what is left, so the rest of the month always stays for everything else."""
        for other_per_day in (0.0, 0.1, 0.3):
            used, idle = 0.0, float('inf')
            for day in range(30):
                budget = {'used': used, 'drafts_used': 0, 'cap': 10.0, 'resets_at': self.NOW + 30 * 86400}
                n = ahead_budget.included_room(budget, 0, 0, idle, self.NOW + day * 86400)
                self.assertLessEqual(n * ahead_budget.DRAFT_USD, max(0, 10.0 - used) * ahead_budget.INCLUDED_SHARE, (other_per_day, day))
                idle = 1 if n else idle + 1
                used += n * ahead_budget.DRAFT_USD + other_per_day


class Stored(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        self.events = {}
        for n, (kind, title, metadata) in enumerate((('gmail.message', 'Invoice', {}), ('whatsapp.message', 'Lunch', {}),
                                                     ('whatsapp.message', 'Can you send me the deck?', {}),
                                                     ('whatsapp.message', 'Can you send me the deck?', {'from_me': True}))):
            self.store.commit_page('acct', {}, [{'account_id': 'acct', 'source_id': f's{n}', 'kind': kind, 'occurred_at': timeutil.now(),
                                                 'title': title, 'body': title, 'metadata': metadata, 'deleted': False}])
            with self.store.connect() as db:
                self.events[n] = db.execute('SELECT max(id) FROM events').fetchone()[0]
        self.made = 0

    def ahead(self, event, used, days_ago=2):
        """A to-do from this signal prepared ahead days_ago, Do it tapped on it or not."""
        self.made += 1
        sid = self.store.suggest(f'k{self.made}', f'Task {self.made}', 'B', [self.events[event]])['id']
        at = (dt.datetime.fromisoformat(timeutil.now()) - dt.timedelta(days=days_ago)).isoformat()
        with self.store.connect() as db:
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES(?,?,?,?,?,?)",
                       (f'ahead-{self.made}', sid, 'prepare_ahead', '', 'assistant', at))
        if used:
            self.store.decide(sid, 'accept', '', f'do-{self.made}', 'dashboard')
        return sid

    def started(self, count):
        """count drafts ahead started in the last 24 hours (too new to count in a kind's use)."""
        sid = self.store.suggest('today', 'Today', 'B', [self.events[3]])['id']
        with self.store.connect() as db:
            for n in range(count):
                db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES(?,?,?,?,?,?)",
                           (f'today-{n}', sid, 'prepare_ahead', '', 'assistant', timeutil.now()))

    def share(self, event):
        with self.store.connect() as db:
            return ahead_budget.share(db, db.execute('SELECT kind FROM events WHERE id=?', (self.events[event],)).fetchone()[0])

    def test_do_it_rate_per_kind_over_the_window(self):
        for n in range(4):
            self.ahead(0, used=True)
        self.assertIsNone(self.share(0))  # under SEEN
        self.ahead(0, used=False)
        self.assertEqual(self.share(0), 0.8)
        self.ahead(0, used=False, days_ago=40)  # outside the window
        self.ahead(0, used=False, days_ago=0)   # too new to judge
        self.assertEqual(self.share(0), 0.8)
        self.assertIsNone(self.share(1))  # another kind has its own

    def test_the_room_goes_to_the_kinds_the_owner_uses(self):
        for n in range(5):
            self.ahead(0, used=True)
            self.ahead(1, used=False)
        self.started(12)  # the two above were days ago: 12 in the last 24 hours
        self.assertTrue(self.store.ahead_room(24, event_ids=[self.events[0]]))       # used every time: 18
        self.assertFalse(self.store.ahead_room(24, event_ids=[self.events[1]]))      # never used: none
        self.assertTrue(self.store.ahead_room(24, urgent=True, event_ids=[self.events[1]]))  # pressing still goes

    def test_a_direct_ask_weighs_more(self):
        with self.store.connect() as db:
            self.assertTrue(ahead_budget.asked(self.store, db, ahead_budget.evidence(db, [self.events[2]])))
            self.assertFalse(ahead_budget.asked(self.store, db, ahead_budget.evidence(db, [self.events[3]])))  # the owner's own
            self.assertFalse(ahead_budget.asked(self.store, db, ahead_budget.evidence(db, [self.events[1]])))  # no ask in it
        self.started(12)  # no history: 10 a day, 15 with a direct ask
        self.assertFalse(self.store.ahead_room(24, event_ids=[self.events[1]]))
        self.assertTrue(self.store.ahead_room(24, event_ids=[self.events[2]]))

    def app(self, included, budget=None):
        app = object.__new__(machine_main.App)
        app.store, app.config = self.store, {'accounts': []}
        self.seen(app, budget)
        on = patch.object(app_hold.models, 'included', return_value=included)
        on.start()
        self.addCleanup(on.stop)
        return app

    def seen(self, app, budget, hours_ago=0):
        """As asked of the control plane hours_ago (App.included_budget)."""
        at = (dt.datetime.fromisoformat(timeutil.now()) - dt.timedelta(hours=hours_ago)).isoformat()
        app.included_budget_seen = (time.monotonic(), budget and {**budget, 'at': at})

    def save(self, app, key, **extra):
        return app.action('suggest', {'dedupe_key': key, 'title': 'Task ' + key, 'body': 'B', 'event_ids': [self.events[0]],
                                      'prepare_ahead': True, **extra})['status']

    def test_included_ai_near_its_budget_drafts_few_or_none(self):
        month_end = time.time() + 10 * 86400
        app = self.app(True, {'used': 9.5, 'drafts_used': 0, 'cap': 10.0, 'resets_at': month_end})
        self.assertEqual(app.ahead_per_day(), (0, 'included_budget'))
        with self.assertLogs(machine_config.LOG, 'INFO') as logs:
            self.assertEqual(self.save(app, 'near', urgent=True), 'pending')  # not even pressing work
        self.assertIn('draft ahead refused reason=included_budget started=0 cap=0 per_day=0', logs.output[-1])
        last_day = {'used': 2.0, 'drafts_used': 0, 'cap': 10.0, 'resets_at': time.time() + 86400}
        self.seen(app, last_day, hours_ago=2)
        self.assertEqual(app.ahead_per_day(), (4, 'included_budget'))  # $8 left on the last day: $3.20 for drafts at $0.75
        self.assertEqual([self.save(app, f'urgent{n}', urgent=True) for n in range(3)], ['accepted'] * 3)
        # Started after the control plane was asked, so not in its spend yet: their cost is kept aside, the room shrinks
        self.assertEqual(app.ahead_per_day(), (3, 'included_budget'))  # $5.75 left after them
        self.assertEqual(self.save(app, 'urgent3', urgent=True), 'pending')
        self.seen(app, last_day, hours_ago=25)  # the control plane unreachable for over a day: none
        self.assertEqual(app.ahead_per_day(), (0, 'included_budget'))
        self.seen(app, {**last_day, 'resets_at': time.time() - 60})  # the month reset since: none until asked again
        self.assertEqual(app.ahead_per_day(), (0, 'included_budget'))
        self.seen(app, None)  # never reached the control plane: none
        self.assertEqual(app.ahead_per_day(), (0, 'included_budget'))

    def test_the_month_comes_from_its_own_control_plane(self):
        app = self.app(True)
        del app.included_budget_seen
        key = Path(self.store.path).parent / 'broker'
        key.write_text('app-token\n')
        app.config.update({'google_broker': {'url': 'https://app.example.test/api/google/token'}, 'credentials': {'google-broker': str(key)}})
        asked, answers = [], [b'{"used": 1, "drafts_used": 0, "cap": 10, "resets_at": 0}', OSError('down'),
                              b'{"used": 2, "drafts_used": 0, "cap": 10, "resets_at": "soon"}',
                              b'{"used": 9.96, "drafts_used": 0, "cap": 10, "resets_at": 9999999999, "used_up": true}']

        class Opener:
            def open(self, request, timeout):
                asked.append((request.full_url, request.get_header('Authorization')))
                answer = answers.pop(0)
                if isinstance(answer, Exception):
                    raise answer
                return io.BytesIO(answer)
        with patch.object(app_hold.urllib.request, 'build_opener', return_value=Opener()):
            self.assertEqual(app.included_budget()['used'], 1)
            self.assertEqual(app.included_budget()['used'], 1)  # asked once per BUDGET_SECONDS
            app.included_budget_seen = (time.monotonic() - app_hold.BUDGET_SECONDS, app.included_budget_seen[1])
            self.assertEqual(app.included_budget()['used'], 1)  # unreachable: the last answer
            app.included_budget_seen = (time.monotonic() - app_hold.BUDGET_SECONDS, app.included_budget_seen[1])
            self.assertEqual(app.included_budget()['used'], 1)  # an answer that isn't numbers: the last answer
            # a refusal for the cap asks again right away; the account's word that the month is used up is kept, and
            # no drafts ahead go on it, whatever the cents left
            kept = app.included_budget(fresh=True)
            self.assertEqual((kept['used'], kept['used_up']), (9.96, True))
            self.assertEqual(ahead_budget.included_room(kept, 0, 0, 9.0, time.time()), 0)
        self.assertEqual(asked, [('https://app.example.test/api/included-ai/budget', 'Bearer app-token')] * 4)

    def test_a_question_that_got_no_answer_finds_the_month_used_up(self):
        """Help and the chats ask the model without a run, so no receipt says the limit: the banner stayed away (December 2026)."""
        app = self.app(True, {'used': 1.0, 'drafts_used': 0, 'cap': 10.0, 'resets_at': 9999999999, 'used_up': False})
        app.config['prepare_ahead'] = False
        asked = []

        def account(fresh=False):
            asked.append(fresh)
            if fresh:
                app.included_budget_seen = (time.monotonic(), {**app.included_budget_seen[1], 'used_up': True})
        with patch.object(app, 'included_budget', account), patch.object(app_hold.model_service, 'failed_at', 0.0), \
                patch.object(app_hold.models, 'included_beside', return_value=False), \
                patch('machine.app.model_pacing.models_included', return_value=True), \
                patch.object(app, 'model_name', return_value='Included AI', create=True):
            app.ahead_hold_step()
            with patch.object(app_hold.model_service, '_turn', side_effect=OSError), self.assertRaises(OSError):
                app_hold.model_service.run({}, 'made up')
            app.ahead_hold_step()  # asked under a minute ago
            self.assertEqual((asked, app.model_pause()), ([False, False], None))
            app.included_budget_seen = (time.monotonic() - 61, app.included_budget_seen[1])
            app_hold.model_service.failed_at -= 1
            app.ahead_hold_step()
            app.ahead_hold_step()  # nothing failed since: not again
            self.assertEqual(asked, [False, False, True, False])
            self.assertEqual(app.model_pause(), {'window': 'limit', 'until': 9999999999, 'name': 'Included AI'})
            self.assertIsNone(app.background_pause(owner=True))  # said, not held
            app.included_budget_seen = (time.monotonic() - 61, app.included_budget_seen[1])
            app.ahead_hold_step()  # used up: asked each minute, so room the account gives again shows as soon
            self.assertIs(asked[-1], True)
            app.included_budget_seen[1]['over'] = True  # their own AI does the work meanwhile
            self.assertIsNone(app.model_pause())

    def test_own_keys_are_unaffected(self):
        app = self.app(False, {'used': 10.0, 'drafts_used': 0, 'cap': 10.0, 'resets_at': time.time() + 86400})
        self.assertEqual(app.ahead_per_day(), (24, 'cap'))
        self.assertEqual(self.save(app, 'own'), 'accepted')
        app.config['prepare_ahead'] = False
        self.assertEqual(app.ahead_per_day(), (0, 'off'))


if __name__ == '__main__':
    unittest.main()
